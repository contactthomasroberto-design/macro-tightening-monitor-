/* Live flow map: every component of the fund and every message between them, drawn on a canvas.
   Packets are real events of the fund's logs (window.fundEvents); the faint background drift on the
   backbone is scaled by real volumes (news count, view sizes, target weights). */
'use strict';
(() => {
  const box = document.getElementById('fbox'), cv = document.getElementById('fcanvas'), ctx = cv.getContext('2d');
  const $ = (id) => document.getElementById(id);
  const LABELS = {
    s_fred: 'FRED (Fed St. Louis)', s_px: 'Cours de marché', s_sec: 'SEC EDGAR', s_cftc: 'CFTC (positions)', s_gmd: 'Global Macro DB', s_rss: 'Fils d’actualité', s_banks: 'Recherche des banques', s_web: 'Recherche web du soir',
    refresh: 'Mise à jour des modèles', monitor: 'Moniteur du livre', quant: 'Laboratoire quant', finbert: 'Notation FinBERT', desk: 'Desk GitHub', agenda: 'Ordre du jour',
    f_trend: 'Tendance', f_macro: 'Macro', f_regime: 'Régime', f_value: 'Valeur', f_carry: 'Portage', f_micro: 'Micro', f_news: 'News', f_house: 'Vues publiées', f_committee: 'Comité',
    bl: 'Black-Litterman', risk: 'Risque et stress', o_book: 'Livre papier', o_bets: 'Paris et décisions', o_note: 'Note du soir',
  };
  window.FLOW_LABELS = LABELS;
  const DESC = {
    refresh: 'Télécharge les données publiques, recalcule les modèles, les vues, le portefeuille cible, le risque, les notes du desk et l’ordre du jour. Aucune IA.',
    monitor: 'Valorise le livre papier toutes les 2 heures et surveille pertes et risque.',
    quant: 'Backtests longs et tests de robustesse, deux fois par semaine.',
    finbert: 'Modèle de langue financier : note le ton de chaque titre de −1 à +1 et sa nouveauté.',
    desk: 'Une note chiffrée par analyste à chaque calcul : la matière première de la séance du soir.',
    agenda: 'Choisit qui siège ce soir selon les signaux, les paris à échéance et le temps depuis le dernier passage.',
    bl: 'Part de l’équilibre de marché et y ajoute les neuf familles de vues, pondérées par leur confiance, puis optimise sous contraintes de risque.',
    risk: 'VaR, perte attendue, stress historiques et prospectifs, liquidité, bande de rééquilibrage.',
    o_bets: 'Chaque pari est daté, probabilisé et noté à l’échéance ; les décisions deviennent la famille de vues « Comité ».',
    o_note: 'La note quotidienne du CIO, publiée dans docs/research/daily/.',
    f_house: 'Vues datées et sourcées des banques et gérants, vérifiées par le bibliothécaire.',
    f_committee: 'Vues issues des décisions du comité, pondérées par son score de Brier passé.',
    f_news: 'Ton moyen des news par instrument ; n’entre dans le modèle que si le test de signal est ouvert.',
  };
  const AFFINITY = {
    'macro-strategist': ['f_macro', 'f_regime'], 'us-economist': ['f_macro'], 'central-bank-watcher': ['f_macro'], 'cta-trend-strategist': ['f_trend'], 'signals-researcher': ['f_trend', 'f_value'],
    'rates-credit-analyst': ['f_carry'], 'fx-strategist': ['f_carry'], 'us-equity-analyst': ['f_value'], 'semis-tech-analyst': ['f_micro'], 'news-desk-analyst': ['f_news'],
    'research-librarian': ['f_house'], 'portfolio-construction-quant': ['bl'], 'risk-manager': ['risk'], 'stress-testing-analyst': ['risk'], 'quant-researcher': ['quant'], 'volatility-tail-strategist': ['risk'],
  };
  const C = {};
  const readColors = () => { const s = getComputedStyle(document.documentElement); for (const k of ['bg', 'panel', 'panel2', 'line', 'line2', 'ink', 'ink2', 'muted', 'dim', 'accent', 'amber', 'violet', 'pos', 'neg', 'teal']) C[k] = s.getPropertyValue('--' + k).trim(); };
  readColors();
  const GROUP_COLOR = {'Direction': '#f2b84b', 'Macro et stratégie': '#3aa8ff', 'Actions par zone': '#2fd3b5', 'Secteurs': '#9b87ff', 'Taux, crédit et changes': '#5fc6d8', 'Stratégies alternatives': '#ff7a9c', 'Quant et risque': '#7aa7ff', 'Données et veille': '#c9a66b', 'Ingénierie': '#8d9aab'};

  let W = 1200, H = 860, dpr = 1, nodes = {}, edges = [], heads = [];
  const F = () => window.FUND || {};
  function short(t, n) { return t && t.length > n ? t.slice(0, n - 1) + '…' : t; }

  /* ---------------- layout */
  function layout() {
    W = Math.max(1180, box.clientWidth); const top = 340; H = top + 520;
    dpr = window.devicePixelRatio || 1; cv.width = W * dpr; cv.height = H * dpr; cv.style.width = W + 'px'; cv.style.height = H + 'px';
    nodes = {}; edges = []; heads = [];
    const col = (ids, x, y0, y1, w, h = 28) => ids.forEach((id, i) => { const y = ids.length === 1 ? (y0 + y1) / 2 : y0 + i * (y1 - y0) / (ids.length - 1); nodes[id] = {id, x, y, w, h, kind: 'box', label: LABELS[id] || id}; });
    const bw = Math.min(170, W * 0.125);
    const X = {src: W * 0.075, calc: W * 0.225, fam: W * 0.395, bl: W * 0.555, pf: W * 0.73, out: W * 0.91};
    heads.push([X.src, 'Sources publiques'], [X.calc, 'Calculs GitHub'], [X.fam, 'Familles de signaux'], [X.bl, 'Optimiseur'], [X.pf, 'Portefeuille cible'], [X.out, 'Sorties']);
    col(['s_fred', 's_px', 's_sec', 's_cftc', 's_gmd', 's_rss', 's_banks'], X.src, 52, top - 20, bw);
    col(['refresh', 'monitor', 'quant', 'finbert', 'desk', 'agenda'], X.calc, 60, top - 30, bw);
    col(['f_trend', 'f_macro', 'f_regime', 'f_value', 'f_carry', 'f_micro', 'f_news', 'f_house', 'f_committee'], X.fam, 48, top - 14, bw * 0.82, 24);
    col(['bl', 'risk'], X.bl, 110, 230, bw, 34);
    const slv = (F().slv || []).filter((s) => Math.abs(s.net) > 1e-4);
    const mxw = Math.max(...slv.map((s) => Math.abs(s.net)), 0.01);
    slv.forEach((s, i) => { const id = 'p:' + s.sleeve; const y = slv.length === 1 ? 170 : 48 + i * (top - 62) / (slv.length - 1); nodes[id] = {id, x: X.pf, y, w: bw, h: 24, kind: 'sleeve', label: (window.SLEEVE_NAME || {})[s.sleeve] || s.sleeve, weight: s.net, frac: Math.abs(s.net) / mxw}; });
    col(['o_book'], X.out, 170, 170, bw * 0.9, 30);
    // the committee room: CIO in the middle, analysts on the two sides, labels outward
    const cx = W * 0.44, cy = top + 262, rx = Math.min(W * 0.25, 420), ry = 215;
    const agents = (F().groups || []).flatMap((g) => g.ids.filter((id) => id !== 'chief-investment-officer').map((id) => ({id, g: g.g})));
    nodes['a:chief-investment-officer'] = {id: 'a:chief-investment-officer', agent: 'chief-investment-officer', x: cx, y: cy, r: 30, kind: 'agent', group: 'Direction', label: 'CIO / gérant'};
    const half = Math.ceil(agents.length / 2), span = 1.25; // radians each side of the horizontal
    agents.forEach((a, i) => { const ag = (F().agents || {})[a.id] || {}; nodes['a:' + a.id] = {id: 'a:' + a.id, agent: a.id, x: 0, y: 0, r: 14, kind: 'agent', group: a.g, label: ag.title || a.id, side: i < half ? -1 : 1}; });
    // left column runs top to bottom, right column top to bottom as well
    const L = agents.slice(0, half), R = agents.slice(half);
    const place = (list, side) => list.forEach((a, k) => { const u = list.length === 1 ? 0.5 : k / (list.length - 1); const v = 2 * u - 1; const nd = nodes['a:' + a.id]; nd.x = cx + side * rx * Math.sqrt(1 - 0.82 * v * v); nd.y = cy + ry * v; });
    place(L, -1); place(R, 1);
    nodes.groupLabels = [];
    nodes.room = {cx, cy, rx, ry, top};
    nodes.o_bets = {id: 'o_bets', x: W * 0.9, y: top + 120, w: bw * 0.85, h: 30, kind: 'box', label: LABELS.o_bets};
    nodes.o_note = {id: 'o_note', x: W * 0.9, y: top + 400, w: bw * 0.85, h: 30, kind: 'box', label: LABELS.o_note};
    // structural edges
    const E = (a, b, w = 0.25, kind = 'data') => { if (nodes[a] && nodes[b]) edges.push({a, b, w, kind}); };
    for (const s of ['s_fred', 's_px', 's_sec', 's_cftc', 's_gmd', 's_rss']) E(s, 'refresh', 0.35);
    E('s_px', 'monitor', 0.3); E('s_px', 'quant', 0.2); E('s_rss', 'finbert', newsRate()); E('s_banks', 'a:research-librarian', 0.25, 'research');
    E('refresh', 'finbert'); E('refresh', 'desk'); E('desk', 'agenda'); E('finbert', 'f_news', newsRate(), 'news');
    const drive = famStrength();
    for (const f of ['f_trend', 'f_macro', 'f_regime', 'f_value', 'f_carry', 'f_micro']) E('refresh', f, 0.3);
    for (const f of ['f_trend', 'f_macro', 'f_regime', 'f_value', 'f_carry', 'f_micro', 'f_news', 'f_house', 'f_committee']) E(f, 'bl', drive[f] ?? 0.08, 'view');
    E('risk', 'bl', 0.3); E('bl', 'risk', 0.3); E('monitor', 'o_book', 0.25); E('quant', 'a:quant-researcher', 0.12);
    slv.forEach((s) => { E('bl', 'p:' + s.sleeve, 0.15 + 0.85 * Math.abs(s.net) / mxw, 'weight'); E('p:' + s.sleeve, 'o_book', 0.15 + 0.6 * Math.abs(s.net) / mxw, 'weight'); });
    for (const a of agents) { E('desk', 'a:' + a.id, 0.05, 'desk'); E('a:' + a.id, 'a:chief-investment-officer', 0.06, 'note'); for (const f of AFFINITY[a.id] || []) E('a:' + a.id, f, 0.05, 'aff'); }
    E('a:chief-investment-officer', 'o_bets', 0.1, 'note'); E('o_bets', 'f_committee', 0.1, 'note'); E('a:chief-investment-officer', 'o_note', 0.1, 'note'); E('finbert', 'a:news-desk-analyst', 0.08, 'news'); E('a:research-librarian', 'f_house', 0.1, 'research');
  }
  function newsRate() { const n = (F().news || []).filter((r) => Date.now() - toDate(r.first_seen) < 864e5).length; return Math.min(1, 0.1 + n / 120); }
  function famStrength() {
    const v = F().panels && F().panels.pf_views || [], w = Object.fromEntries((F().pos || []).map((p) => [p.asset, Math.abs(+p.target)]));
    const out = {}; for (const f of ['trend', 'macro', 'regime', 'value', 'carry', 'micro', 'news', 'house', 'committee']) { let s = 0; for (const r of v) if (ok(r[f]) && w[r.instrument]) s += w[r.instrument] * Math.abs(r[f]); out['f_' + f] = s; }
    const mx = Math.max(...Object.values(out), 1e-9); for (const k in out) out[k] = out[k] ? 0.12 + 0.88 * out[k] / mx : 0.04; return out;
  }

  /* ---------------- geometry */
  const anchor = (n, toward) => {
    if (n.kind === 'agent') { const dx = toward.x - n.x, dy = toward.y - n.y, d = Math.hypot(dx, dy) || 1; return {x: n.x + dx / d * n.r, y: n.y + dy / d * n.r}; }
    const dx = toward.x - n.x, dy = toward.y - n.y;
    if (Math.abs(dx) * n.h > Math.abs(dy) * n.w) return {x: n.x + Math.sign(dx) * n.w / 2, y: n.y};
    return {x: n.x, y: n.y + Math.sign(dy) * n.h / 2};
  };
  function curve(a, b) {
    const A = nodes[a], B = nodes[b]; if (!A || !B) return null;
    const p0 = anchor(A, B), p3 = anchor(B, A), dx = p3.x - p0.x, dy = p3.y - p0.y;
    let p1, p2;
    if (Math.abs(dx) > Math.abs(dy) * 0.8) { p1 = {x: p0.x + dx * 0.5, y: p0.y}; p2 = {x: p3.x - dx * 0.5, y: p3.y}; } else { p1 = {x: p0.x, y: p0.y + dy * 0.5}; p2 = {x: p3.x, y: p3.y - dy * 0.5}; }
    if (A.kind === 'agent' && B.kind === 'agent') { const m = {x: (p0.x + p3.x) / 2, y: (p0.y + p3.y) / 2}; p1 = m; p2 = m; }
    return [p0, p1, p2, p3];
  }
  const bez = (c, t) => { const u = 1 - t; return {x: u * u * u * c[0].x + 3 * u * u * t * c[1].x + 3 * u * t * t * c[2].x + t * t * t * c[3].x, y: u * u * u * c[0].y + 3 * u * u * t * c[1].y + 3 * u * t * t * c[2].y + t * t * t * c[3].y}; };
  const curves = new Map();
  const getCurve = (a, b) => { const k = a + '>' + b; if (!curves.has(k)) curves.set(k, curve(a, b)); return curves.get(k); };

  /* ---------------- state */
  const S = window.FLOWSTATE = {mode: 'replay', hours: 24, playing: true, t0: 0, t1: 0, now: 0, speed: 1, events: [], idx: 0, last: performance.now(), lastLiveTs: 0, sel: null, hover: null};
  const packets = [], flashes = {};
  const MAXP = 700;
  function colorOf(e) {
    if (e.kind === 'news') return e.sign > 0.05 ? C.pos : e.sign < -0.05 ? C.neg : C.muted;
    if (e.kind === 'note' || e.kind === 'decision') return C.amber;
    if (e.kind === 'desk') return C.accent;
    if (e.kind === 'research') return C.violet;
    if (e.kind === 'weight') return e.sign < 0 ? C.neg : C.teal;
    if (e.kind === 'view') return C.teal;
    return C.accent;
  }
  function emit(e, ambient = false) {
    if (e.path.length < 2) { flashes[e.path[0]] = 1; if (!ambient) pushMsg(e); return; }
    if (packets.length > MAXP) packets.splice(0, packets.length - MAXP);
    const labelled = !ambient && (['note', 'decision', 'desk'].includes(e.kind) || e.kind === 'research' && e.strong) || (!ambient && e.kind === 'news' && Math.abs(e.sign) >= 0.5);
    packets.push({e, seg: 0, s: 0, v: ambient ? 0.00045 + Math.random() * 0.0002 : 0.0007, col: colorOf(e), r: ambient ? 2 : labelled ? 3.8 : 2.8, ambient, labelled, alpha: ambient ? 0.6 : 1});
    if (!ambient) pushMsg(e);
  }
  const msgs = $('fmsgs');
  function pushMsg(e) {
    if (!['note', 'decision', 'research', 'news', 'weight', 'desk'].includes(e.kind) || e.kind === 'news' && Math.abs(e.sign) < 0.3 || e.kind === 'research' && !e.strong) return;
    if (typeof msgItem !== 'function') return;
    msgs.prepend(msgItem(e));
    while (msgs.children.length > 80) msgs.lastChild.remove();
  }

  /* ---------------- data → events */
  function loadEvents() {
    if (typeof window.fundEvents !== 'function') return;
    S.all = window.fundEvents();
    if (S.mode === 'replay') startReplay(false);
  }
  function startReplay(keepPos) {
    const end = Date.now(), start = end - S.hours * 3600e3;
    S.events = S.all.filter((e) => +e.t >= start && +e.t <= end);
    S.t0 = start; S.t1 = end;
    if (!keepPos) { queue.length = 0; S.now = S.events.length ? Math.max(start, +S.events[0].t - 60e3) : start; S.idx = 0; msgs.replaceChildren(); }
    S.speed = Math.max(60, (S.t1 - (S.events.length ? Math.max(start, +S.events[0].t - 60e3) : start)) / 90000); // from the first event to now in about 90 seconds
    $('fsub').textContent = `${S.events.length} événements réels sur ${S.hours === 168 ? '7 jours' : S.hours + ' h'}, rejoués en 90 secondes environ. « ~ » : heure approximative (le journal ne donne que la date).`;
  }
  function autoWindow() {
    if (!S.all) return;
    const n = (h) => S.all.filter((e) => +e.t >= Date.now() - h * 3600e3 && +e.t <= Date.now() && ['note', 'decision', 'desk'].includes(e.kind)).length;
    S.hours = n(24) >= 6 ? 24 : n(72) >= 6 ? 72 : 168;
    $('fwin').querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(+b.dataset.h === S.hours)));
  }

  /* ---------------- controls */
  $('fmode').onclick = (ev) => {
    const m = ev.target.dataset.m; if (!m) return; S.mode = m;
    $('fmode').querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.m === m)));
    $('fwin').style.visibility = $('fscrub').style.visibility = m === 'replay' ? 'visible' : 'hidden';
    msgs.replaceChildren();
    if (m === 'replay') startReplay(false);
    else { S.lastLiveTs = Date.now() - 30 * 60e3; $('fsub').textContent = 'Direct : chaque nouvel événement des journaux apparaît dès que GitHub l’écrit (relecture toutes les 2 minutes). Les 30 dernières minutes sont rejouées à l’ouverture.'; }
  };
  $('fwin').onclick = (ev) => { const h = +ev.target.dataset.h; if (!h) return; S.hours = h; $('fwin').querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(+b.dataset.h === h))); startReplay(false); };
  $('fplay').onclick = () => { S.playing = !S.playing; $('fplay').textContent = S.playing ? 'Pause' : 'Lecture'; };
  $('fscrub').oninput = (ev) => { queue.length = 0; const t = S.t0 + (S.t1 - S.t0) * ev.target.value / 1000; S.now = t; S.idx = S.events.findIndex((e) => +e.t >= t); if (S.idx < 0) S.idx = S.events.length; packets.length = 0; };

  /* ---------------- picking */
  function pick(mx, my) {
    for (const n of Object.values(nodes)) {
      if (!n || !n.id) continue;
      if (n.kind === 'agent' ? Math.hypot(mx - n.x, my - n.y) <= n.r + 4 : Math.abs(mx - n.x) <= n.w / 2 && Math.abs(my - n.y) <= n.h / 2) return n.id;
    }
    return null;
  }
  const pos = (ev) => { const r = cv.getBoundingClientRect(); return [ev.clientX - r.left, ev.clientY - r.top]; };
  cv.addEventListener('mousemove', (ev) => { S.hover = pick(...pos(ev)); cv.style.cursor = S.hover ? 'pointer' : 'default'; });
  cv.addEventListener('mouseleave', () => { S.hover = null; });
  cv.addEventListener('click', (ev) => { const id = pick(...pos(ev)); S.sel = id === S.sel ? null : id; detail(); });
  function detail() {
    const d = $('fdetail'); const id = S.sel;
    if (!id) { d.replaceChildren(el('h2', {text: 'Cliquez sur un nœud'}), el('p', {class: 'sub', text: 'Vous verrez avec qui il échange, ce qu’il reçoit et ce qu’il envoie.'})); return; }
    const n = nodes[id], all = S.all || [];
    const mine = all.filter((e) => e.path.includes(id));
    const partners = new Map();
    for (const e of mine) { const i = e.path.indexOf(id); if (i > 0) partners.set(e.path[i - 1], (partners.get(e.path[i - 1]) || {in: 0, out: 0})), partners.get(e.path[i - 1]).in++; if (i < e.path.length - 1) partners.set(e.path[i + 1], (partners.get(e.path[i + 1]) || {in: 0, out: 0})), partners.get(e.path[i + 1]).out++; }
    const ag = n.agent && (F().agents || {})[n.agent];
    const kids = [el('h2', {text: n.label}), el('p', {class: 'sub', text: ag ? `${ag.group} · ${ag.mandate}` : DESC[id] || ''})];
    if (n.kind === 'sleeve') kids.push(el('p', {class: 'mono', text: `Poids cible : ${fr.pct(n.weight)}`}));
    const pl = [...partners.entries()].sort((a, b) => (b[1].in + b[1].out) - (a[1].in + a[1].out)).slice(0, 10);
    if (pl.length) kids.push(el('div', {class: 'alloc', style: {margin: '8px 0'}}, el('div', {class: 'r', style: {gridTemplateColumns: 'minmax(0,1fr) 54px 54px', color: 'var(--dim)', fontSize: '11px'}}, el('span', {text: 'Échange avec'}), el('span', {class: 'n', text: 'reçu'}), el('span', {class: 'n', text: 'envoyé'})),
      ...pl.map(([p, c]) => el('div', {class: 'r', style: {gridTemplateColumns: 'minmax(0,1fr) 54px 54px'}}, el('span', {text: NODE_LABEL(p)}), el('span', {class: 'n mono', text: String(c.in)}), el('span', {class: 'n mono', text: String(c.out)})))));
    const ul = el('ul', {class: 'feed', style: {maxHeight: '320px', overflow: 'auto'}});
    mine.filter((e) => e.kind !== 'data' || e.path.length > 1).slice(-12).reverse().forEach((e) => ul.append(msgItem(e)));
    kids.push(mine.length ? ul : el('p', {class: 'empty', text: 'Aucun échange dans les journaux pour l’instant.'}));
    d.replaceChildren(...kids);
  }

  /* ---------------- drawing */
  function rr(x, y, w, h, r) { ctx.beginPath(); ctx.roundRect ? ctx.roundRect(x, y, w, h, r) : ctx.rect(x, y, w, h); }
  function agentState(n) {
    if (!n.agent || typeof window.agentStateOf !== 'function') return 'idle';
    return window.agentStateOf(n.agent);
  }
  function drawStatic(t) {
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    const room = nodes.room;
    // bands
    ctx.fillStyle = C.panel2; rr(10, room.top - 2, W - 20, H - room.top - 10, 14); ctx.fill();
    ctx.font = '600 10.5px Inter, sans-serif'; ctx.fillStyle = C.dim; ctx.textAlign = 'left';
    ctx.fillText('SALLE DU COMITÉ · ÉQUIPE DE RECHERCHE (CLAUDE), SÉANCE CHAQUE SOIR', 26, room.top + 20);
    ctx.textAlign = 'center';
    for (const [x, h] of heads) ctx.fillText(h.toUpperCase(), x, 22);
    ctx.font = '500 10.5px Inter, sans-serif';
    ctx.textAlign = 'left'; let gx = 26;
    for (const g of (F().groups || [])) { const c = GROUP_COLOR[g.g] || C.muted; ctx.fillStyle = c; ctx.beginPath(); ctx.arc(gx + 4, H - 24, 4, 0, 7); ctx.fill(); ctx.fillStyle = C.muted; ctx.fillText(g.g, gx + 12, H - 20); gx += ctx.measureText(g.g).width + 30; }
    ctx.textAlign = 'center';
    // edges
    const sel = S.sel;
    for (const e of edges) {
      const c = getCurve(e.a, e.b); if (!c) continue;
      const on = sel && (e.a === sel || e.b === sel);
      if ((e.kind === 'desk' || e.kind === 'aff') && !on) continue;
      ctx.beginPath(); ctx.moveTo(c[0].x, c[0].y); ctx.bezierCurveTo(c[1].x, c[1].y, c[2].x, c[2].y, c[3].x, c[3].y);
      ctx.strokeStyle = on ? C.accent : C.line2;
      ctx.globalAlpha = sel ? (on ? 0.9 : 0.12) : (e.kind === 'note' ? 0.3 : 0.8);
      ctx.lineWidth = e.kind === 'weight' || e.kind === 'view' ? 0.8 + 5 * e.w : 1;
      ctx.stroke(); ctx.globalAlpha = 1;
    }
    // nodes
    for (const n of Object.values(nodes)) {
      if (!n || !n.id) continue;
      const fl = flashes[n.id] || 0; const dim = sel && sel !== n.id && !edges.some((e) => (e.a === sel && e.b === n.id) || (e.b === sel && e.a === n.id));
      ctx.globalAlpha = dim ? 0.3 : 1;
      if (n.kind === 'agent') {
        const st = agentState(n); const col = GROUP_COLOR[n.group] || C.muted;
        if (fl > 0.02 || st === 'live') { ctx.beginPath(); ctx.arc(n.x, n.y, n.r + 4 + 10 * (st === 'live' ? (Math.sin(t / 220) + 1) / 2 : fl), 0, 7); ctx.fillStyle = (st === 'live' ? C.accent : C.amber) + '33'; ctx.fill(); }
        ctx.beginPath(); ctx.arc(n.x, n.y, n.r, 0, 7); ctx.fillStyle = C.panel; ctx.fill();
        ctx.lineWidth = st === 'idle' ? 1.5 : 2.5; ctx.strokeStyle = st === 'live' ? C.accent : st === 'sit' ? C.amber : st === 'done' ? C.pos : col; ctx.stroke();
        ctx.fillStyle = col; ctx.font = `600 ${n.r > 20 ? 13 : 10}px "IBM Plex Mono", monospace`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(n.r > 20 ? 'CIO' : (typeof initials === 'function' ? initials(n.label) : n.label.slice(0, 2)), n.x, n.y + 0.5);
        ctx.textBaseline = 'alphabetic'; ctx.font = '500 10.5px Inter, sans-serif'; ctx.fillStyle = n.id === S.hover || n.id === sel ? C.ink : C.ink2;
        if (n.r > 20) ctx.fillText('CIO / gérant', n.x, n.y + n.r + 15);
        else { ctx.textAlign = n.side < 0 ? 'right' : 'left'; ctx.textBaseline = 'middle'; ctx.fillText(short(n.label.replace(/\s*\(.*\)/, ''), 30), n.x + n.side * (n.r + 8), n.y); ctx.textBaseline = 'alphabetic'; }
      } else {
        const x = n.x - n.w / 2, y = n.y - n.h / 2;
        rr(x, y, n.w, n.h, 7); ctx.fillStyle = C.panel; ctx.fill();
        if (n.kind === 'sleeve') { rr(x + 1, y + 1, Math.max(3, (n.w - 2) * n.frac), n.h - 2, 6); ctx.fillStyle = (n.weight < 0 ? C.neg : C.teal) + '30'; ctx.fill(); }
        ctx.lineWidth = n.id === sel ? 2 : 1; ctx.strokeStyle = fl > 0.05 ? mix(C.accent, fl) : n.id === S.hover ? C.muted : C.line2; if (fl > 0.05) ctx.lineWidth = 1 + 2 * fl; ctx.stroke();
        ctx.font = `500 ${n.h < 26 ? 11 : 11.5}px Inter, sans-serif`; ctx.fillStyle = C.ink; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
        const live = runLive(n.id);
        if (live) { ctx.beginPath(); ctx.arc(x + 10, n.y, 3.5 + Math.sin(t / 180), 0, 7); ctx.fillStyle = C.accent; ctx.fill(); }
        ctx.fillText(short(n.label, Math.floor((n.w - (n.kind === 'sleeve' ? 54 : 20)) / 6.2)), x + (live ? 19 : 9), n.y + 0.5);
        if (n.kind === 'sleeve') { ctx.textAlign = 'right'; ctx.font = '500 11px "IBM Plex Mono", monospace'; ctx.fillStyle = n.weight < 0 ? C.neg : C.ink2; ctx.fillText(fr.pct(n.weight), x + n.w - 7, n.y + 0.5); }
        ctx.textBaseline = 'alphabetic';
      }
      ctx.globalAlpha = 1;
      if (flashes[n.id]) flashes[n.id] *= 0.95;
    }
  }
  const mix = (hex, a) => hex + Math.round(80 + 175 * a).toString(16).padStart(2, '0');
  function runLive(id) { const f = {refresh: 'refresh.yml', monitor: 'portfolio-monitor.yml', quant: 'quant-lab.yml'}[id]; if (!f) return false; const r = (F().runs || []).find((x) => x.file === f); return r && r.status !== 'completed'; }

  function drawPackets(dt) {
    const labels = [];
    for (let i = packets.length - 1; i >= 0; i--) {
      const p = packets[i]; const path = p.e.path;
      const c = getCurve(path[p.seg], path[p.seg + 1]);
      if (!c) { packets.splice(i, 1); continue; }
      p.s += p.v * dt * (p.ambient ? 1 : 1.25);
      if (p.s >= 1) { flashes[path[p.seg + 1]] = Math.max(flashes[path[p.seg + 1]] || 0, p.ambient ? 0.25 : 1); p.seg += 1; p.s = 0; if (p.seg >= path.length - 1) { packets.splice(i, 1); continue; } }
      const q = bez(c, p.s);
      const dimmed = S.sel && !path.includes(S.sel);
      ctx.globalAlpha = (dimmed ? 0.12 : p.alpha);
      // tail
      for (let k = 1; k <= 4; k++) { const tq = bez(c, Math.max(0, p.s - k * 0.025)); ctx.beginPath(); ctx.arc(tq.x, tq.y, p.r * (1 - k * 0.18), 0, 7); ctx.fillStyle = p.col + '55'; ctx.fill(); }
      if (!p.ambient) { ctx.beginPath(); ctx.arc(q.x, q.y, p.r + 5, 0, 7); ctx.fillStyle = p.col + '22'; ctx.fill(); }
      ctx.beginPath(); ctx.arc(q.x, q.y, p.r, 0, 7); ctx.fillStyle = p.col; ctx.fill();
      ctx.globalAlpha = 1;
      if (p.labelled && !dimmed) labels.push({q, p});
    }
    // labels of the freshest messages, at most 7, non overlapping
    const placed = [];
    ctx.font = '500 11px Inter, sans-serif';
    for (const {q, p} of labels.slice(0, 14)) {
      if (placed.length >= 7) break;
      const txt = short(`${NODE_LABEL(p.e.path[0])} → ${NODE_LABEL(p.e.path[p.e.path.length - 1])} : ${p.e.label}`, 64);
      const w = ctx.measureText(txt).width + 14, h = 20; let x = Math.min(Math.max(8, q.x + 10), W - w - 8), y = q.y - 26;
      if (placed.some((b) => Math.abs(b.y - y) < h + 2 && x < b.x + b.w && b.x < x + w)) continue;
      placed.push({x, y, w});
      rr(x, y, w, h, 6); ctx.fillStyle = C.panel; ctx.globalAlpha = 0.94; ctx.fill(); ctx.globalAlpha = 1; ctx.strokeStyle = p.col; ctx.lineWidth = 1; ctx.stroke();
      ctx.fillStyle = C.ink; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(txt, x + 7, y + h / 2 + 0.5); ctx.textBaseline = 'alphabetic';
    }
  }

  /* ---------------- ambient drift, scaled by real volumes */
  function ambient(dt) {
    for (const e of edges) {
      if (e.kind === 'desk' || e.kind === 'aff' || e.kind === 'note') continue;
      if (Math.random() < e.w * dt / 900) emit({path: [e.a, e.b], kind: e.kind === 'weight' || e.kind === 'view' ? e.kind : e.kind === 'news' ? 'news' : 'data', sign: e.kind === 'news' ? (Math.random() - 0.45) : 1, label: ''}, true);
    }
    for (const id of ['refresh', 'monitor', 'quant']) if (runLive(id) && Math.random() < dt / 500) { const srcs = id === 'refresh' ? ['s_fred', 's_px', 's_sec', 's_cftc', 's_gmd', 's_rss'] : ['s_px']; emit({path: [srcs[Math.floor(Math.random() * srcs.length)], id], kind: 'data', label: 'téléchargement'}); }
  }

  /* ---------------- pacing: bursts (a whole news batch lands in the same minute) are spread out,
     the messages list still gets every event */
  const queue = []; let credit = 0;
  function drain(dt) {
    credit += dt / 140;
    while (queue.length > 40) { const i = queue.findIndex((e) => !['note', 'decision', 'desk'].includes(e.kind)); if (i < 0) break; pushMsg(queue.splice(i, 1)[0]); }
    while (credit >= 1 && queue.length) { credit -= 1; emit(queue.shift()); }
    if (!queue.length) credit = Math.min(credit, 1);
  }

  /* ---------------- loop */
  function frame(t) {
    requestAnimationFrame(frame);
    try { step(t); } catch (e) { console.error(e); }
  }
  function step(t) {
    const dt = Math.min(64, t - S.last); S.last = t;
    if ((F().view || '') !== 'flux' || !nodes.room || !S.all) return;
    // The OS "reduce motion" setting (often off-by-default animations on Windows PCs) used to freeze
    // the whole flow; the real events keep moving, only the decorative drift is dropped.
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (S.playing) {
      if (S.mode === 'replay' && S.events.length) {
        S.now += dt * S.speed * 1000 / 1000 * 1;
        while (S.idx < S.events.length && +S.events[S.idx].t <= S.now) queue.push(S.events[S.idx++]);
        // skip quiet stretches: jump to just before the next event when nothing is travelling
        const next = S.events[S.idx];
        if (next && !queue.length && !packets.some((p) => !p.ambient) && +next.t - S.now > S.speed * 1500) S.now = +next.t - S.speed * 400;
        if (S.now > S.t1 + 4000 * S.speed) { S.now = S.t0; S.idx = 0; }
        $('fscrub').value = Math.round(1000 * (S.now - S.t0) / (S.t1 - S.t0));
        $('fclock').textContent = 'Rejeu · ' + new Date(Math.min(S.now, S.t1)).toLocaleString('fr-CH', {weekday: 'short', hour: '2-digit', minute: '2-digit'});
      } else if (S.mode === 'live') {
        $('fclock').textContent = 'Direct · ' + new Date().toLocaleTimeString('fr-CH', {hour: '2-digit', minute: '2-digit', second: '2-digit'});
        const fresh = (S.all || []).filter((e) => +e.t > S.lastLiveTs && +e.t <= Date.now());
        if (fresh.length) { S.lastLiveTs = Math.max(...fresh.map((e) => +e.t)); queue.push(...fresh); }
      }
      drain(dt);
      if (!reduce) ambient(dt);
    }
    drawStatic(t); drawPackets(S.playing ? dt : 0);
  }

  function rebuild() { readColors(); curves.clear(); layout(); detail(); }
  window.addEventListener('fund:data', () => { const first = !S.all; rebuild(); if (first) { loadEventsFirst(); } else { S.all = window.fundEvents(); if (S.mode === 'replay') startReplay(true); } });
  function loadEventsFirst() { S.all = window.fundEvents(); autoWindow(); startReplay(false); }
  window.addEventListener('fund:theme', () => { readColors(); });
  window.addEventListener('fund:view', (e) => { if (e.detail === 'flux') rebuild(); });
  let rt; window.addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(rebuild, 150); });
  requestAnimationFrame(frame);
})();
