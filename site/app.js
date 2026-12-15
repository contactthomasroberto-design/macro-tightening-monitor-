/* The fund terminal: one page, seven views, everything read from the repo's main branch. */
'use strict';
const D = {panels: {}, man: null, runs: [], commits: [], updated: null, status: [], team: [], desk: [], dec: [], news: [], research: [], book: []};
window.FUND = D;
document.getElementById('repo').href = GH;

const SLEEVE = {equity: 'Actions', semis: 'Semi-conducteurs', bond: 'Obligations', credit: 'Crédit', cash: 'Liquidités', commodity: 'Matières premières', real: 'Actifs réels', fx: 'Devises', alt: 'Alternatifs', style: 'Styles', sector: 'Secteurs', em_debt: 'Dette émergente', hedge: 'Couverture', strategy: 'Stratégies maison'};
const sl = (s) => SLEEVE[s] || s || '—';
const SLEEVE_COLOR = {equity: '#3aa8ff', bond: '#2fd3b5', sector: '#7aa7ff', semis: '#9b87ff', fx: '#f2b84b', commodity: '#e08a4c', real: '#c9a66b', alt: '#ff7a9c', credit: '#5fc6d8', em_debt: '#8fd18a', cash: '#8d9aab', style: '#b58cff', hedge: '#ff5d5d', strategy: '#ffd166'};
const FAMILY = {trend: 'Tendance', macro: 'Macro', regime: 'Régime', value: 'Valeur', carry: 'Portage', micro: 'Micro', house: 'Vues publiées', committee: 'Comité', news: 'News'};
const GROUP_COLOR = {'Direction': '#f2b84b', 'Macro et stratégie': '#3aa8ff', 'Actions par zone': '#2fd3b5', 'Secteurs': '#9b87ff', 'Taux, crédit et changes': '#5fc6d8', 'Stratégies alternatives': '#ff7a9c', 'Quant et risque': '#7aa7ff', 'Données et veille': '#c9a66b', 'Ingénierie': '#8d9aab'};
const initials = (t) => (t || '?').replace(/\(.*?\)/g, '').split(/[\s/-]+/).filter((w) => w.length > 2 || /^[A-Z]/.test(w)).slice(0, 2).map((w) => w[0].toUpperCase()).join('');
const today = () => new Date().toISOString().slice(0, 10);
const iso = (v) => { const d = toDate(v); return d ? d.toISOString().slice(0, 10) : String(v || ''); };
const signCls = (v) => (ok(v) ? (+v > 0 ? 'pos' : +v < 0 ? 'neg' : '') : '');
const agentName = (id) => (D.agents && D.agents[id] && D.agents[id].title) || id;

/* ------------------------------------------------------------ routing */
const VIEWS = {cockpit: 'Cockpit', portefeuille: 'Portefeuille', signaux: 'Signaux et news', equipe: 'Équipe de recherche', flux: 'Flux en direct', macro: 'Macro', marches: 'Marchés', univers: 'Univers', limites: 'Limites et contrôles'};
function route() {
  let v = location.hash.slice(1);
  if (!VIEWS[v]) v = 'cockpit';
  document.querySelectorAll('.view').forEach((s) => s.classList.toggle('on', s.id === 'v-' + v));
  document.querySelectorAll('.nav a.item').forEach((a) => { if (a.getAttribute('href') === '#' + v) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  document.getElementById('title').textContent = VIEWS[v];
  D.view = v;
  requestAnimationFrame(() => { redrawAll(); window.dispatchEvent(new CustomEvent('fund:view', {detail: v})); });
}
window.addEventListener('hashchange', route);
document.getElementById('theme').addEventListener('click', () => {
  const cur = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
  document.documentElement.dataset.theme = cur;
  try { localStorage.setItem('theme', cur); } catch (e) { /* private mode */ }
  redrawAll(); window.dispatchEvent(new Event('fund:theme'));
});

/* ------------------------------------------------------------ charts */
const draws = new Map();
function redrawAll() { draws.forEach((f, box) => { if (box.isConnected && box.offsetParent !== null) f(); }); }
let rz; window.addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(redrawAll, 120); });
const css = (v) => getComputedStyle(document.documentElement).getPropertyValue(v).trim();

function lineChart(box, rows, series, {log = false, fmt = (v) => fr.num(v, 1), area = false, zero = false} = {}) {
  const draw = () => {
    box.replaceChildren();
    const W = box.clientWidth, H = box.clientHeight; if (!W || !H) return;
    const m = {t: 8, r: 10, b: 22, l: 46};
    const data = rows.map((r) => ({...r, date: toDate(r.date)})).filter((r) => r.date);
    const vals = data.flatMap((r) => series.map((s) => r[s.key])).filter((v) => ok(v) && (!log || v > 0)).map(Number);
    if (!data.length || !vals.length) { box.append(el('p', {class: 'empty', text: 'Pas encore de données.'})); return; }
    const x = d3.scaleUtc().domain(d3.extent(data, (r) => r.date)).range([m.l, W - m.r]);
    let [lo, hi] = d3.extent(vals); if (zero) { lo = Math.min(lo, 0); hi = Math.max(hi, 0); }
    const y = log ? d3.scaleLog().domain([lo * 0.97, hi * 1.03]).range([H - m.b, m.t]) : d3.scaleLinear().domain([lo, hi]).nice().range([H - m.b, m.t]);
    const svg = d3.select(box).append('svg').attr('role', 'img').attr('aria-label', series.map((s) => s.label).join(', '));
    const defs = svg.append('defs');
    svg.append('g').attr('transform', `translate(0,${H - m.b})`).call(d3.axisBottom(x).ticks(Math.max(2, Math.floor(W / 110))).tickSizeOuter(0)).call((g) => g.selectAll('line').remove());
    svg.append('g').attr('transform', `translate(${m.l},0)`).call(d3.axisLeft(y).ticks(5, log ? '~s' : undefined).tickSize(-(W - m.l - m.r)))
      .call((g) => g.select('.domain').remove()).call((g) => g.selectAll('line').attr('stroke', css('--line')));
    if (zero && !log) svg.append('line').attr('x1', m.l).attr('x2', W - m.r).attr('y1', y(0)).attr('y2', y(0)).attr('stroke', css('--line2'));
    series.forEach((s, i) => {
      const pts = data.filter((r) => ok(r[s.key]) && (!log || r[s.key] > 0));
      const col = s.color || css('--s' + ((i % 6) + 1));
      if (area && i === 0) {
        const id = 'g' + Math.random().toString(36).slice(2);
        const gr = defs.append('linearGradient').attr('id', id).attr('x1', 0).attr('x2', 0).attr('y1', 0).attr('y2', 1);
        gr.append('stop').attr('offset', 0).attr('stop-color', col).attr('stop-opacity', 0.28);
        gr.append('stop').attr('offset', 1).attr('stop-color', col).attr('stop-opacity', 0);
        svg.append('path').datum(pts).attr('fill', `url(#${id})`).attr('d', d3.area().x((r) => x(r.date)).y0(H - m.b).y1((r) => y(r[s.key])));
      }
      svg.append('path').datum(pts).attr('fill', 'none').attr('stroke', col).attr('stroke-width', i ? 1.4 : 2).attr('stroke-dasharray', s.dash || null).attr('d', d3.line().x((r) => x(r.date)).y((r) => y(r[s.key])));
    });
    const tip = el('div', {class: 'tip'}); tip.hidden = true; box.append(tip);
    const rule = svg.append('line').attr('y1', m.t).attr('y2', H - m.b).attr('stroke', css('--muted')).attr('stroke-dasharray', '2 3').attr('visibility', 'hidden');
    const bis = d3.bisector((r) => r.date).center;
    svg.on('pointermove', (ev) => {
      const r = data[bis(data, x.invert(d3.pointer(ev)[0]))]; if (!r) return;
      rule.attr('x1', x(r.date)).attr('x2', x(r.date)).attr('visibility', 'visible');
      tip.replaceChildren(el('div', {class: 'd', text: fr.date(r.date)}), ...series.map((s, i) => el('div', {}, el('span', {class: 'dot', style: {background: s.color || css('--s' + ((i % 6) + 1)), marginRight: '6px'}}), `${s.label} `, el('b', {class: 'mono', text: fmt(r[s.key])}))));
      tip.hidden = false; tip.style.left = Math.max(0, Math.min(x(r.date) + 12, W - tip.offsetWidth - 4)) + 'px'; tip.style.top = m.t + 'px';
    }).on('pointerleave', () => { tip.hidden = true; rule.attr('visibility', 'hidden'); });
  };
  draws.set(box, draw); draw();
}
function legend(box, series) { box.replaceChildren(...series.map((s, i) => el('span', {}, el('i', {style: {background: s.color || css('--s' + ((i % 6) + 1))}}), s.label))); }
function bars(box, rows, {label, value, fmt = (v) => fr.pct(v), color} = {}) {
  box.replaceChildren();
  if (!rows || !rows.length) { box.append(el('p', {class: 'empty', text: 'Rien pour l’instant.'})); return; }
  const mx = d3.max(rows, (r) => Math.abs(+value(r))) || 1;
  const neg = rows.some((r) => +value(r) < 0);
  rows.forEach((r) => {
    const v = +value(r), w = (neg ? 50 : 100) * Math.abs(v) / mx;
    const left = neg ? (v >= 0 ? 50 : 50 - w) : 0;
    const c = color ? color(r, v) : (v >= 0 ? css('--accent') : css('--neg'));
    box.append(el('div', {class: 'b'}, el('span', {text: label(r), title: label(r)}), el('div', {class: 'track'}, neg ? el('div', {class: 'z'}) : null, el('div', {class: 'f', style: {width: w + '%', left: left + '%', background: c}})), el('span', {class: 'v ' + signCls(v), text: fmt(v)})));
  });
}
function smart(v, fmt) {
  if (v == null || v === '') return '—';
  if (v instanceof Date) return fr.date(v);
  if (typeof v === 'boolean') return v ? 'oui' : 'non';
  if (typeof v !== 'number') return String(v);
  if (fmt === 'pct') return fr.pct(v, 1);
  const a = Math.abs(v);
  return fr.num(v, a >= 1000 ? 0 : a >= 10 ? 1 : a >= 1 ? 2 : 3);
}
function table(box, rows, {cols, heads = {}, fmt = {}, defFmt, cls = {}, wrap = []} = {}) {
  box.replaceChildren();
  if (!rows || !rows.length) { box.append(el('p', {class: 'empty', text: 'Rien pour l’instant.'})); return; }
  cols = cols || Object.keys(rows[0]);
  const num = (c) => c !== cols[0] && rows.some((r) => typeof r[c] === 'number') && !fmt[c];
  const t = el('table', {}, el('thead', {}, el('tr', {}, cols.map((c) => el('th', {class: num(c) || cls[c] === 'n' ? 'n' : null, text: heads[c] ?? c})))));
  const tb = el('tbody'); t.append(tb);
  rows.forEach((r) => tb.append(el('tr', {}, cols.map((c) => {
    const v = r[c];
    const extra = typeof cls[c] === 'function' ? cls[c](v, r) : cls[c] || '';
    const td = el('td', {class: [num(c) ? 'n' : '', extra, wrap.includes(c) ? 'wrap' : ''].join(' ').trim() || null});
    const out = fmt[c] ? fmt[c](v, r) : c === cols[0] && !(v instanceof Date) ? String(v ?? '—') : smart(v, defFmt);
    if (out instanceof Node) td.append(out); else td.textContent = out;
    if (defFmt === 'pct' && typeof v === 'number' && !fmt[c] && c !== cols[0]) td.classList.add(signCls(v) || 'x');
    return td;
  }))));
  box.append(t);
}
function heatColor(v, scale = 0.6) {
  if (!ok(v)) return null;
  const a = Math.min(1, Math.abs(v) / scale) * 0.75;
  return `color-mix(in srgb, ${v >= 0 ? 'var(--pos)' : 'var(--neg)'} ${Math.round(a * 100)}%, transparent)`;
}
function wbar(target, current, mx) {
  const b = el('div', {class: 'wbar'}, el('div', {class: 'z'}));
  const w = 50 * Math.abs(target) / mx;
  b.append(el('div', {class: 'f', style: {width: w + '%', left: (target >= 0 ? 50 : 50 - w) + '%', background: target >= 0 ? 'var(--accent)' : 'var(--neg)'}}));
  if (ok(current)) b.append(el('div', {class: 'm', style: {left: `calc(${50 + 50 * current / mx}% - 1px)`}}));
  return b;
}

/* ------------------------------------------------------------ loading */
const DASH = 'docs/dashboard/';
async function loadCore() {
  const csv = (p) => safe(rawCsv(p));
  const [head, pos, slv, bt, pap, met, scn, str, man, news, research, dec, team, desk, status, agenda, health, book, record, teamYaml, famIc, scan, scanDiv, brief, board, betsLive, attr, regStress, famClass, prepJ, whyJ, whyT, modelsJ, ablation, consensus, propCheck, lvb] = await Promise.all([
    csv(DASH + 'headline.csv'), csv(DASH + 'positions.csv'), csv(DASH + 'sleeves.csv'), csv(DASH + 'backtest.csv'), csv(DASH + 'paper.csv'),
    csv(DASH + 'metrics.csv'), csv(DASH + 'scenarios.csv'), csv(DASH + 'strategies.csv'), safe(rawJson(DASH + 'panels.json')),
    csv(DASH + 'news_recent.csv'), csv(DASH + 'research_recent.csv'),
    csv('archive/decisions.csv'), csv('archive/team_log.csv'), csv('archive/desk_log.csv'), csv('archive/committee_status.csv'),
    safe(rawJson('archive/agenda.json')), safe(rawJson('archive/health.json')), csv('archive/portfolio_book.csv'), csv('archive/strategy_metrics.csv'),
    safe(rawText('config/team.yaml')), csv('archive/quant_lab/family_scorecard.csv'),
    csv(DASH + 'scan_universe.csv'), csv(DASH + 'scan_diversification.csv'), safe(rawJson(DASH + 'macro_brief.json')),
    csv(DASH + 'analyst_scoreboard.csv'), csv(DASH + 'bets_live.csv'), csv(DASH + 'attribution.csv'),
    csv(DASH + 'regime_stress.csv'), csv('archive/quant_lab/family_by_class.csv'), safe(rawJson(DASH + 'evening_prep.json')),
    safe(rawJson(DASH + 'why.json')), csv(DASH + 'why.csv'), safe(rawJson('archive/quant_lab/models.json')), csv('archive/quant_lab/family_ablation.csv'),
    csv(DASH + 'consensus_check.csv'), csv(DASH + 'proposals_check.csv'), csv(DASH + 'live_vs_backtest.csv'),
  ]);
  Object.assign(D, {head: head && head[0], pos, slv, bt, pap, met, scn, str, man, news: news || [], research: research || [], dec: dec || [], team: team || [], desk: desk || [], status: status || [], agenda, health, book: book || [], record: record || [], famIc: famIc || [], scan: scan || [], scanDiv: scanDiv || [], brief, board: board || [], betsLive: betsLive || [], attr: attr || [], regStress: regStress || [], famClass: famClass || [], prep: prepJ, why: whyJ, whyT: whyT || [], models: modelsJ, ablation: ablation || [], consensus: consensus || [], propCheck: propCheck || [], lvb: lvb || []});
  if (teamYaml) {
    try {
      const y = jsyaml.load(teamYaml);
      D.agents = {}; D.groups = [];
      for (const [g, members] of Object.entries(y.teams)) {
        D.groups.push({g, ids: Object.keys(members)});
        for (const [id, m] of Object.entries(members)) D.agents[id] = {id, group: g, title: m.title, mandate: m.mandate};
      }
    } catch (e) { console.warn(e); }
  }
  if (man) {
    const got = await Promise.all(man.panels.map((p) => csv(DASH + p.id + '.csv')));
    man.panels.forEach((p, i) => { D.panels[p.id] = got[i]; });
  }
}
async function loadApi() {
  const [runs, commits] = await Promise.all([safe(workflowRuns(40)), safe(api('commits?per_page=20'))]);
  if (runs) D.runs = runs; if (commits) D.commits = commits;
}

/* ------------------------------------------------------------ events: who sends what to whom */
// Every event is a real row of the fund's logs. Rows that only carry a date are placed at the
// evening session (desk notes at 21:40 UTC, analyst notes from 22:45 UTC) and flagged approx.
function buildEvents() {
  const ev = [];
  const add = (t, path, kind, label, extra = {}) => { const d = toDate(t); if (d && path.every(Boolean)) ev.push({t: d, path, kind, label, ...extra}); };
  const at = (date, hhmm, plusSec = 0) => { const d = toDate(iso(date) + 'T' + hhmm + ':00Z'); return d ? new Date(+d + plusSec * 1000) : null; };
  const A = (id) => 'a:' + id;
  const famOf = {trend: 'f_trend', macro: 'f_macro', regime: 'f_regime', value: 'f_value', carry: 'f_carry', micro: 'f_micro'};
  // GitHub runs
  for (const r of D.runs) {
    if (r.file === 'refresh.yml') {
      for (const s of ['s_fred', 's_px', 's_sec', 's_cftc', 's_rss', 's_gmd']) add(r.started, [s, 'refresh'], 'data', 'téléchargement', {who: 'GitHub'});
      if (r.status === 'completed' && r.conclusion === 'success') {
        const t = r.updated;
        for (const f of Object.values(famOf)) add(t, ['refresh', f, 'bl'], 'view', 'vues recalculées', {who: 'Mise à jour'});
        add(t, ['refresh', 'desk'], 'data', 'notes du desk', {who: 'Mise à jour'});
        add(t, ['refresh', 'finbert'], 'data', 'titres à noter', {who: 'Mise à jour'});
        add(t, ['bl', 'risk'], 'data', 'portefeuille cible', {who: 'Optimiseur'});
        for (const s of (D.slv || [])) add(new Date(+toDate(t) + 4000), ['bl', 'p:' + s.sleeve], 'weight', `${sl(s.sleeve)} ${fr.pct(s.net)}`, {who: 'Optimiseur', sign: s.net});
      }
    } else if (r.file === 'portfolio-monitor.yml') {
      add(r.started, ['s_px', 'monitor', 'o_book'], 'data', 'valorisation du livre', {who: 'Moniteur'});
    } else if (r.file === 'quant-lab.yml') {
      add(r.started, ['s_px', 'quant'], 'data', 'backtests longs', {who: 'Labo quant'});
      if (r.status === 'completed') add(r.updated, ['quant', A('quant-researcher')], 'note', 'résultats du labo', {who: 'Labo quant'});
    }
  }
  // news and research
  for (const n of D.news) {
    const s = +n.sentiment;
    add(n.first_seen, ['s_rss', 'finbert', 'f_news', 'bl'], 'news', n.title, {who: n.source, sign: s, text: n.title, href: n.link});
    if (Math.abs(s) >= 0.6) add(new Date(+toDate(n.first_seen) + 2000), ['finbert', A('news-desk-analyst')], 'news', 'titre à fort impact : ' + n.title, {who: 'FinBERT', sign: s});
  }
  for (const r of D.research) {
    add(r.first_seen, ['s_banks', A('research-librarian')], 'research', `${r.institution} : ${r.title}`, {who: r.institution, href: r.link, strong: !!(r.stances && String(r.stances).length > 2)});
    if (r.stances && String(r.stances).length > 2) add(new Date(+toDate(r.first_seen) + 3000), [A('research-librarian'), 'f_house'], 'research', `vue à vérifier (${r.institution})`, {who: 'Bibliothécaire'});
  }
  // desk notes computed by GitHub, one per analyst
  // the desk is written by the refresh run: place each day's notes at that day's last successful refresh when known
  const refreshEnd = {};
  for (const r of D.runs) if (r.file === 'refresh.yml' && r.conclusion === 'success') { const d = iso(r.updated); if (!refreshEnd[d] || toDate(r.updated) > refreshEnd[d]) refreshEnd[d] = toDate(r.updated); }
  const deskByDate = d3.group(D.desk, (r) => iso(r.date));
  for (const [date, rows] of deskByDate) rows.forEach((r, i) => add(refreshEnd[date] ? new Date(+refreshEnd[date] + 5000 + i * 3000) : at(date, '21:40', i * 20), ['desk', A(r.agent)], 'desk', r.summary || r.task, {who: 'Desk GitHub', approx: !refreshEnd[date]}));
  // agenda: who sits tonight
  if (D.agenda) for (const [i, a] of [...(D.agenda.always || []), ...(D.agenda.analysts || []), ...(D.agenda.quants || [])].entries()) add(refreshEnd[iso(D.agenda.date)] ? new Date(+refreshEnd[iso(D.agenda.date)] + 2000 + i * 1000) : at(D.agenda.date, '21:41', i * 5), ['desk', 'agenda', A(a)], 'note', 'convoqué ce soir', {who: 'Ordre du jour', approx: !refreshEnd[iso(D.agenda.date)]});
  // committee session, live
  for (const r of D.status) {
    if (r.agent === 'chief-investment-officer') { add(r.time, [A('chief-investment-officer')], 'note', `${r.stage} : ${r.task}`, {who: 'CIO'}); continue; }
    if (r.status === 'terminé') add(r.time, [A(r.agent), A('chief-investment-officer')], 'note', r.task, {who: agentName(r.agent)});
    else add(r.time, [A('chief-investment-officer'), A(r.agent)], 'note', 'mission : ' + r.task, {who: 'CIO'});
  }
  // research notes and the CIO's daily note
  const teamByDate = d3.group(D.team, (r) => iso(r.date));
  for (const [date, rows] of teamByDate) rows.forEach((r, i) => {
    if (r.agent === 'chief-investment-officer') add(at(date, '23:20', i * 30), [A(r.agent), 'o_note'], 'note', r.summary || r.task, {who: 'CIO', approx: true, href: r.link ? GH + 'blob/main/' + r.link : null});
    else add(at(date, '22:45', i * 90), [A(r.agent), A('chief-investment-officer')], 'note', r.summary || r.task, {who: agentName(r.agent), approx: true, href: r.link ? GH + 'blob/main/' + r.link : null});
  });
  // bets and committee decisions
  const decByDate = d3.group(D.dec, (r) => iso(r.date));
  for (const [date, rows] of decByDate) rows.forEach((r, i) => {
    add(at(date, '23:05', i * 40), [A(r.agent), 'o_bets'], 'decision', `${r.claim} (${fr.pct(r.probability, 0)})`, {who: agentName(r.agent), approx: true});
    add(at(date, '23:06', i * 40), ['o_bets', 'f_committee', 'bl'], 'decision', 'vue du comité', {who: 'Comité', approx: true});
  });
  // paper-book rebalances
  const books = d3.group(D.book, (r) => iso(r.date));
  for (const [date, rows] of books) add(at(date, '13:30'), ['bl', 'o_book'], 'weight', `rééquilibrage du livre : ${rows.length} lignes`, {who: 'Optimiseur', approx: true});
  const lim = Date.now() + 60e3;
  return ev.filter((e) => +e.t <= lim).sort((a, b) => a.t - b.t);
}
window.fundEvents = buildEvents;

/* ------------------------------------------------------------ renderers */
function renderShell() {
  const h = D.head || {};
  document.getElementById('asof').textContent = fr.date(h.as_of);
  document.getElementById('ver').textContent = h.version || '—';
  D.updated = new Date();
  document.getElementById('updated').textContent = 'En direct · ' + fr.hm(D.updated);
  const sys = document.getElementById('sys'); sys.replaceChildren(el('div', {class: 'h', text: 'Calculs GitHub'}));
  for (const f of ['refresh.yml', 'portfolio-monitor.yml', 'quant-lab.yml', 'ci.yml', 'pages.yml']) {
    const r = D.runs.find((x) => x.file === f), s = runState(r);
    sys.append(el('a', {href: r ? r.url : GH + 'actions', title: s.label}, el('span', {class: 'dot ' + s.cls}), WORKFLOWS[f], el('span', {class: 't', text: r ? (s.cls === 'live' ? 'en cours' : fr.ago(r.updated).replace('il y a ', '')) : '—'})));
  }
  // news tape
  const tape = document.getElementById('tape'); tape.replaceChildren();
  D.news.slice(0, 60).forEach((n) => tape.append(el('span', {class: 'it'}, el('b', {class: signCls(n.sentiment), text: (n.sentiment > 0 ? '▲ ' : n.sentiment < 0 ? '▼ ' : '• ') + fr.num(n.sentiment, 2)}), el('span', {text: n.title}), el('span', {class: 'src', text: n.source}))));
  if (!D.news.length) tape.append(el('span', {class: 'it', text: 'Le fil des news notées apparaît après le prochain calcul GitHub.'}));
  const nb = document.getElementById('nb-news'); const fresh = D.news.filter((n) => Date.now() - toDate(n.first_seen) < 864e5).length; nb.hidden = !fresh; nb.textContent = fresh;
  const sit = sittingSet(); const nt = document.getElementById('nb-team'); nt.hidden = !sit.size; nt.textContent = sit.size;
}
function sittingSet() {
  const a = D.agenda; if (!a || iso(a.date) !== today()) return new Set();
  return new Set([...(a.always || []), ...(a.analysts || []), ...(a.quants || [])]);
}
function agentState(id) {
  const st = D.status.filter((r) => r.agent === id && iso(r.time) === today());
  const last = st[st.length - 1];
  if (last && last.status === 'en cours') return 'live';
  if (D.team.some((r) => r.agent === id && iso(r.date) === today())) return 'done';
  if (sittingSet().has(id)) return 'sit';
  return 'idle';
}

function kpiTiles(box, items) {
  box.replaceChildren(...items.map(([l, v, s, c]) => el('div', {class: 'kpi'}, el('div', {class: 'l', text: l}), el('div', {class: 'v ' + (c || ''), text: v}), el('div', {class: 's', text: s instanceof Date ? fr.date(s) : (s ?? ' ')}))));
}
const famDrive = () => {
  const views = D.panels.pf_views || [], pos = D.pos || [];
  const w = Object.fromEntries(pos.map((p) => [p.asset, +p.target]));
  return Object.keys(FAMILY).map((f) => {
    let s = 0, n = 0; for (const v of views) if (ok(v[f]) && w[v.instrument]) { s += w[v.instrument] * v[f]; n += 1; }
    return {f, v: s, n};
  }).filter((r) => r.n);
};

function renderCockpit() {
  const h = D.head || {};
  const trades = (D.pos || []).filter((p) => Math.abs(p.trade) >= 5e-4);
  kpiTiles(document.getElementById('kpis'), [
    ['Livre papier', fr.spct(h.paper_return, 2), `depuis le ${fr.date(h.paper_start)}`, signCls(h.paper_return)],
    ['Repli depuis le plus haut', fr.pct(h.paper_drawdown, 2), 'livre papier', signCls(h.paper_drawdown)],
    ['Volatilité ex ante', fr.pct(h.volatility), `60/40 : ${fr.pct(h.benchmark_volatility)} · TE ${fr.pct(h.tracking_error)}`],
    ['VaR 95 % · 1 semaine', fr.pct(h.var95_1w, 2), `perte moyenne au-delà : ${fr.pct(h.es95_1w, 2)}`],
    ['Exposition brute / nette', `${fr.pct(h.gross, 0)} / ${fr.pct(h.net_equity, 0)}`, 'nette = actions'],
    ['Ordres en attente', String(trades.length), !trades.length ? 'livre aligné sur la cible' : h.rebalance_due ? 'rééquilibrage dû' : 'dans la bande de tolérance', trades.length && h.rebalance_due ? 'neg' : ''],
  ]);
  // pipeline of the last 24h
  const day = (r, k) => Date.now() - toDate(r[k]) < 864e5;
  const views = D.panels.pf_views || [];
  const nViews = views.reduce((a, r) => a + Object.keys(FAMILY).filter((f) => ok(r[f])).length, 0);
  const runs24 = D.runs.filter((r) => r.file === 'refresh.yml' && day(r, 'updated')).length;
  const notes = D.team.filter((r) => iso(r.date) >= iso(new Date(Date.now() - 864e5))).length + D.desk.filter((r) => iso(r.date) >= iso(new Date(Date.now() - 864e5))).length;
  const pipe = document.getElementById('pipe'); pipe.replaceChildren();
  [[D.news.filter((r) => day(r, 'first_seen')).length, 'news notées par FinBERT'], [runs24, 'calculs complets des modèles'], [notes, 'notes du desk et des analystes'], [nViews, 'vues dans Black-Litterman'], [(D.pos || []).length, 'positions cibles'], [trades.length, 'ordres à passer']]
    .forEach(([k, l]) => pipe.append(el('div', {class: 'st'}, el('div', {class: 'k', text: String(k)}), el('div', {class: 'l', text: l}), el('div', {class: 'flow'}))));
  // NAV
  const seg = document.getElementById('navseg');
  const drawNav = (k) => {
    seg.querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.k === k)));
    const box = document.getElementById('nav');
    if (k === 'paper') {
      const S = [{key: 'nav', label: 'Livre papier', color: css('--accent')}];
      legend(document.getElementById('navleg'), S);
      document.getElementById('navsub').textContent = 'Poids réellement enregistrés, valorisés chaque jour, base 100 au premier rééquilibrage.';
      lineChart(box, D.pap || [], S, {area: true, fmt: (v) => fr.num(v, 2)});
    } else {
      const S = [{key: 'model', label: 'Modèle', color: css('--accent')}, {key: 'benchmark', label: '60/40', color: css('--muted'), dash: '4 3'}];
      legend(document.getElementById('navleg'), S);
      document.getElementById('navsub').textContent = 'Walk-forward hebdomadaire, net de frais, échelle logarithmique, base 100.';
      lineChart(box, D.bt || [], S, {log: true, area: true});
    }
  };
  seg.onclick = (e) => { if (e.target.dataset.k) drawNav(e.target.dataset.k); };
  drawNav(seg.querySelector('[aria-pressed="true"]').dataset.k);
  // allocation
  const slv = (D.slv || []).filter((s) => Math.abs(s.net) > 1e-4);
  const tot = d3.sum(slv, (s) => Math.abs(s.net)) || 1;
  document.getElementById('stack').replaceChildren(...slv.map((s) => el('div', {title: `${sl(s.sleeve)} ${fr.pct(s.net)}`, style: {flex: Math.abs(s.net) / tot, background: s.net < 0 ? 'var(--neg)' : SLEEVE_COLOR[s.sleeve] || 'var(--s6)'}})));
  document.getElementById('alloc').replaceChildren(el('div', {class: 'r', style: {color: 'var(--dim)', fontSize: '11px'}}, el('i'), el('span', {text: 'Poche'}), el('span', {class: 'n', text: 'Net'}), el('span', {class: 'n', text: 'Court'})),
    ...slv.map((s) => el('div', {class: 'r'}, el('i', {style: {background: SLEEVE_COLOR[s.sleeve] || 'var(--s6)'}}), el('span', {text: sl(s.sleeve)}), el('span', {class: 'n mono ' + signCls(s.net), text: fr.pct(s.net)}), el('span', {class: 'n mono', style: {color: 'var(--muted)'}, text: s.short ? fr.pct(s.short) : '—'}))));
  document.getElementById('grossnet').textContent = `brut ${fr.pct(h.gross, 0)}`;
  // top positions
  const pos = (D.pos || []).slice(0, 14); const mx = d3.max(D.pos || [], (p) => Math.max(Math.abs(p.target), Math.abs(p.current))) || 1;
  table(document.getElementById('toppos'), pos, {cols: ['asset', 'name', 'bar', 'target', 'trade'], heads: {asset: 'Code', name: 'Instrument', bar: 'Cible / actuel', target: 'Cible', trade: 'Ordre'},
    fmt: {asset: (v) => el('b', {class: 'mono', text: v}), name: (v, r) => el('span', {}, v, ' ', el('span', {class: 'tag', text: sl(r.sleeve)})), bar: (v, r) => wbar(r.target, r.current, mx), target: (v) => fr.pct(v), trade: (v) => Math.abs(v) < 5e-4 ? '—' : fr.spct(v)},
    cls: {target: 'n', trade: (v) => 'n ' + signCls(v)}});
  // conversations
  renderMsgs(document.getElementById('cmsgs'), buildEvents().filter((e) => (['note', 'decision', 'desk'].includes(e.kind) || e.kind === 'research' && e.strong) && e.path.length > 1).slice(-40).reverse());
  const ic52 = Object.fromEntries((D.famIc || []).map((r) => [r.family, r['IC 52w']]));
  bars(document.getElementById('famdrive'), famDrive().sort((a, b) => b.v - a.v), {label: (r) => `${FAMILY[r.f]} (${r.n})` + (ok(ic52[r.f]) ? ` · IC 52 sem. ${ic52[r.f] > 0 ? '+' : ''}${fr.num(ic52[r.f], 3)}` : ''), value: (r) => r.v, fmt: (v) => (v > 0 ? '+' : '') + fr.num(v, 3), color: (r, v) => v >= 0 ? css('--pos') : css('--neg')});
  bars(document.getElementById('riskb'), (D.panels.pf_risk_budget || []).slice().sort((a, b) => b['ex-ante share'] - a['ex-ante share']), {label: (r) => r.classe, value: (r) => r['ex-ante share']});
  bars(document.getElementById('cstress'), (D.scn || []).slice(0, 8), {label: (r) => r.scenario, value: (r) => r.pnl / 100, fmt: (v) => fr.spct(v)});
  betsTable(document.getElementById('cbets'), D.dec.filter((r) => r.status === 'open'));
  table(document.getElementById('cperf'), D.panels.pf_performance || [], {defFmt: 'pct'});
}
function renderMsgs(ul, events) {
  ul.replaceChildren();
  if (!events.length) { ul.append(el('li', {}, el('span'), el('span', {class: 'empty', text: 'Aucun échange enregistré pour l’instant : la séance du soir les écrit dans les journaux.'}))); return; }
  events.forEach((e) => ul.append(msgItem(e)));
}
const NODE_LABEL = (id) => {
  if (id.startsWith('a:')) return agentName(id.slice(2));
  if (id.startsWith('p:')) return sl(id.slice(2));
  return (window.FLOW_LABELS && window.FLOW_LABELS[id]) || id;
};
function msgItem(e) {
  const from = NODE_LABEL(e.path[0]), to = e.path.length > 1 ? NODE_LABEL(e.path[e.path.length - 1]) : null;
  const col = e.kind === 'desk' ? 'var(--accent)' : e.kind === 'news' ? (e.sign > 0 ? 'var(--pos)' : e.sign < 0 ? 'var(--neg)' : 'var(--muted)') : e.kind === 'note' || e.kind === 'decision' ? 'var(--amber)' : e.kind === 'research' ? 'var(--violet)' : 'var(--accent)';
  const what = e.href ? el('a', {href: e.href, target: '_blank', rel: 'noopener', text: e.label}) : el('span', {text: e.label});
  return el('li', {}, el('span', {class: 't', text: (e.approx ? '~' : '') + fr.hm(e.t)}),
    el('div', {}, el('span', {class: 'dot', style: {background: col, marginRight: '6px'}}), el('span', {class: 'who', text: from}), to ? el('span', {class: 'arrow', text: '→'}) : null, to ? el('span', {class: 'who', text: to}) : null,
      el('div', {class: 'what'}, what)));
}
function betsTable(box, rows) {
  const STATUS = (r) => r.status === 'open' ? el('span', {class: 'tag acc', text: 'en cours'}) : (String(r.outcome) === '1' || r.outcome === true || r.outcome === 'True') ? el('span', {class: 'tag pos', text: 'juste'}) : (String(r.outcome) === '0' || r.outcome === false || r.outcome === 'False') ? el('span', {class: 'tag neg', text: 'faux'}) : el('span', {class: 'tag', text: r.status});
  if (!rows.length) { box.replaceChildren(el('p', {class: 'empty', text: 'Aucun pari pour l’instant.'})); return; }
  table(box, [...rows].sort((a, b) => iso(b.date).localeCompare(iso(a.date))), {cols: ['date', 'agent', 'claim', 'probability', 'horizon', 'status'], heads: {date: 'Date', agent: 'Auteur', claim: 'Pari', probability: 'Proba.', horizon: 'Échéance', status: 'Statut'},
    fmt: {date: fr.date, agent: (v) => agentName(v), probability: (v) => fr.pct(v, 0), horizon: fr.date, status: (v, r) => STATUS(r)}, wrap: ['claim', 'agent'], cls: {probability: 'n'}});
}

function renderPortfolio() {
  const h = D.head || {};
  const m = Object.fromEntries((D.met || []).map((r) => [r.metric, r]));
  kpiTiles(document.getElementById('pkpis'), [
    ['Rendement annuel (backtest)', fr.pct(m['annual return']?.model), `60/40 : ${fr.pct(m['annual return']?.benchmark)}`],
    ['Sharpe (backtest)', fr.num(m.Sharpe?.model, 2), `60/40 : ${fr.num(m.Sharpe?.benchmark, 2)}`],
    ['Perte maximale', fr.pct(m['max drawdown']?.model), `60/40 : ${fr.pct(m['max drawdown']?.benchmark)}`, 'neg'],
    ['Sharpe dégonflé', fr.pct(h.deflated_sharpe, 0), 'probabilité que le Sharpe soit réel'],
    ['Écart de suivi', fr.pct(h.tracking_error), 'contre le 60/40'],
    ['Statut de la cible', h.target_status === 'optimal' ? 'optimale' : (h.target_status || '—'), h.overlay_state ? 'overlay de protection actif' : 'pas d’overlay actif'],
  ]);
  const views = Object.fromEntries((D.panels.pf_views || []).map((r) => [r.instrument, r]));
  const fams = Object.keys(FAMILY).filter((f) => (D.panels.pf_views || []).some((r) => ok(r[f])));
  const mx = d3.max(D.pos || [], (p) => Math.max(Math.abs(p.target), Math.abs(p.current))) || 1;
  const rows = (D.pos || []).map((p) => ({...p, ...Object.fromEntries(fams.map((f) => ['f_' + f, views[p.asset] ? views[p.asset][f] : null]))}));
  document.getElementById('poscount').textContent = `${rows.length} lignes`;
  table(document.getElementById('positions'), rows, {cols: ['asset', 'name', 'sleeve', 'bar', 'target', 'current', 'trade', 'd1', 'ytd', ...fams.map((f) => 'f_' + f)],
    heads: {asset: 'Code', name: 'Instrument', sleeve: 'Poche', bar: 'Cible / actuel', target: 'Cible', current: 'Actuel', trade: 'Ordre', d1: 'Jour', ytd: 'Depuis le 1er janv.', ...Object.fromEntries(fams.map((f) => ['f_' + f, FAMILY[f]]))},
    fmt: {asset: (v) => el('b', {class: 'mono', text: v}), name: (v, r) => el('span', {}, v, r.in_house === true || r.in_house === 'True' ? el('span', {class: 'tag acc', style: {marginLeft: '6px'}, text: 'maison'}) : null), sleeve: sl, bar: (v, r) => wbar(r.target, r.current, mx),
      target: (v) => fr.pct(v), current: (v) => fr.pct(v), trade: (v) => Math.abs(v) < 5e-4 ? '—' : fr.spct(v), d1: (v, r) => ok(v) ? el('span', {title: r.price_date ? 'cours du ' + r.price_date : ''}, fr.spct(+v)) : '—', ytd: (v) => ok(v) ? fr.spct(+v) : '—', ...Object.fromEntries(fams.map((f) => ['f_' + f, (v) => ok(v) ? fr.num(v, 2) : '']))},
    cls: {target: 'n', current: 'n', trade: (v) => 'n ' + signCls(v), d1: (v) => 'n ' + (ok(v) ? signCls(+v) : ''), ytd: (v) => 'n ' + (ok(v) ? signCls(+v) : ''), ...Object.fromEntries(fams.map((f) => ['f_' + f, () => 'heat']))}});
  document.querySelectorAll('#positions td.heat').forEach((td) => { const v = parseFloat(td.textContent.replace(',', '.').replace('−', '-')); const c = heatColor(v); if (c) td.style.background = c; });
  const g = document.getElementById('pfgrid'); g.replaceChildren();
  const card = (cls, title, sub, body) => { const c = el('div', {class: 'card ' + cls}, el('h2', {text: title}), sub ? el('p', {class: 'sub', text: sub}) : null, body); g.append(c); return body; };
  const perf = card('c6', 'Performance par période', 'Modèle (backtest), 60/40 et livre papier.', el('div', {class: 'scroll'})); table(perf, D.panels.pf_performance, {defFmt: 'pct'});
  const st = card('c6', 'Stress sur la cible', 'Scénarios historiques et hypothétiques, en % de l’actif.', el('div', {class: 'bars'})); bars(st, D.scn || [], {label: (r) => r.scenario, value: (r) => r.pnl / 100, fmt: (v) => fr.spct(v)});
  const cal = card('c12', 'Rendements mensuels du modèle', 'Backtest walk-forward, net de frais.', el('div', {class: 'scroll'}));
  const calRows = D.panels.pf_calendar || [];
  table(cal, calRows, {defFmt: 'pct', fmt: {'année': (v) => String(v)}, cls: Object.fromEntries(Object.keys(calRows[0] || {}).filter((k) => k !== 'année').map((k) => [k, () => 'heat']))});
  cal.querySelectorAll('td.heat').forEach((td) => { const v = parseFloat(td.textContent.replace(/\s/g, '').replace(',', '.').replace('−', '-')) / 100; const c = heatColor(v, 0.08); if (c) td.style.background = c; });
  const tr = card('c6', 'Ordres au prochain rééquilibrage', (D.panels.pf_trades || []).length ? '' : 'Aucun ordre : le livre est aligné sur la cible.', el('div', {class: 'scroll'})); if ((D.panels.pf_trades || []).length) table(tr, D.panels.pf_trades, {heads: {instrument: 'Instrument', current: 'Actuel', target: 'Cible', trade: 'Ordre', action: 'Sens'}, fmt: {current: (v) => fr.pct(v), target: (v) => fr.pct(v), trade: (v) => fr.spct(v), action: (v) => el('span', {class: 'tag ' + (v === 'buy' ? 'pos' : 'neg'), text: v === 'buy' ? 'achat' : 'vente'})}, cls: {trade: (v) => 'n ' + signCls(v), current: 'n', target: 'n'}});
  const rb = card('c6', 'Budget de risque', 'Part du risque ex ante et réalisée sur 3 ans, poids net et brut.', el('div', {class: 'scroll'})); table(rb, D.panels.pf_risk_budget, {defFmt: 'pct'});
  const stl = card('c4', 'Expositions de style', 'Régression des rendements sur les facteurs.', el('div', {class: 'bars'})); bars(stl, D.panels.pf_style || [], {label: (r) => r.facteur, value: (r) => r.loading, fmt: (v) => fr.num(v, 2)});
  const hd = card('c4', 'Couverture optionnelle', '', el('div', {class: 'alloc'})); (D.panels.pf_hedge || []).forEach((r) => hd.append(el('div', {class: 'r', style: {gridTemplateColumns: 'minmax(0,1fr) auto'}}, el('span', {text: r.label}), el('b', {class: 'mono', text: r.fmt === 'pct' ? fr.pct(r.value, 2) : r.fmt === 'text' ? String(r.value) : fr.num(r.value, 2)}))));
  const strat = card('c4', 'Stratégies maison, base 100', 'TREND : CTA sur 17 marchés. CRISIS : protection en baisse.', el('div', {class: 'fig short'}));
  if (D.str && D.str.length) { const ks = Object.keys(D.str[0]).filter((c) => c !== 'date'); lineChart(strat, D.str, ks.map((k) => ({key: k, label: k})), {log: true}); }
  for (const [id, cls] of [['pf_episodes', 'c12'], ['pf_forward_stress', 'c6'], ['pf_fund_benchmarks', 'c6'], ['pf_liquidity', 'c6'], ['pf_tests', 'c6']]) {
    const p = D.man && D.man.panels.find((x) => x.id === id); if (!p || !D.panels[id]) continue;
    table(card(cls, p.title, p.note, el('div', {class: 'scroll'})), D.panels[id], {defFmt: p.fmt});
  }
  const met = card('c12', 'Mesures du backtest', '', el('div', {class: 'scroll'}));
  const RATIO = new Set(['Sharpe', 'Calmar', 'information ratio', 'beta to benchmark', 'Sortino']);
  table(met, D.met, {heads: {metric: 'Mesure', model: 'Modèle', benchmark: '60/40'}, fmt: {model: (v, r) => RATIO.has(r.metric) ? fr.num(v, 2) : fr.pct(v), benchmark: (v, r) => RATIO.has(r.metric) ? fr.num(v, 2) : fr.pct(v)}, cls: {model: 'n', benchmark: 'n'}});
}

function renderSignals() {
  const views = D.panels.pf_views || [];
  const w = Object.fromEntries((D.pos || []).map((p) => [p.asset, p.target]));
  const fams = Object.keys(FAMILY).filter((f) => views.some((r) => ok(r[f])));
  const rows = [...views].sort((a, b) => Math.abs(w[b.instrument] || 0) - Math.abs(w[a.instrument] || 0)).map((r) => ({...r, poids: w[r.instrument] ?? null}));
  table(document.getElementById('heat'), rows, {cols: ['instrument', 'poids', ...fams], heads: {instrument: 'Instrument', poids: 'Poids cible', ...FAMILY},
    fmt: {instrument: (v) => el('b', {class: 'mono', text: v}), poids: (v) => ok(v) ? fr.pct(v) : '—', ...Object.fromEntries(fams.map((f) => [f, (v) => ok(v) ? fr.num(v, 2) : '']))},
    cls: {poids: 'n', ...Object.fromEntries(fams.map((f) => [f, () => 'heat']))}});
  document.querySelectorAll('#heat td.heat').forEach((td) => { const v = parseFloat(td.textContent.replace(',', '.').replace('−', '-')); const c = heatColor(v); if (c) td.style.background = c; });
  // family scorecard (scripts/model_lab.py, quant-lab workflow)
  const sc = D.famIc || [];
  const scBox = document.getElementById('famic');
  if (scBox) {
    if (!sc.length) scBox.replaceChildren(el('p', {class: 'empty', text: 'Publié par le prochain laboratoire quant (mercredi et samedi).'}));
    else {
      document.getElementById('famicdate').textContent = 'au ' + fr.date(sc[0].date);
      table(scBox, sc, {cols: ['family', 'IC 13w', 'IC 52w', 't 52w', 'IC full', 't full', 'hit rate', 'weeks', 'confidence (set)', 'confidence (IC rule)'],
        heads: {family: 'Famille', 'IC 13w': 'IC 13 sem.', 'IC 52w': 'IC 52 sem.', 't 52w': 't 52 sem.', 'IC full': 'IC historique', 't full': 't historique', 'hit rate': 'Semaines > 0', weeks: 'Semaines', 'confidence (set)': 'Confiance fixée', 'confidence (IC rule)': 'Confiance règle H60'},
        fmt: {family: (v) => el('b', {text: FAMILY[v] || v}), 'IC 13w': (v) => fr.num(v, 3), 'IC 52w': (v) => fr.num(v, 3), 't 52w': (v) => fr.num(v, 1), 'IC full': (v) => fr.num(v, 3), 't full': (v) => fr.num(v, 1), 'hit rate': (v) => fr.pct(v), weeks: (v) => String(v), 'confidence (set)': (v) => fr.num(v, 2), 'confidence (IC rule)': (v) => fr.num(v, 2)},
        cls: {'IC 13w': 'n', 'IC 52w': 'n', 't 52w': 'n', 'IC full': 'n', 't full': 'n', 'hit rate': 'n', weeks: 'n', 'confidence (set)': 'n', 'confidence (IC rule)': 'n'}});
    }
  }
  // news
  const tags = d3.rollups(D.news.flatMap((n) => String(n.tags || '').split(/[;|]/).map((t) => t.trim()).filter(Boolean).map((t) => ({t, s: +n.sentiment}))), (v) => ({n: v.length, s: d3.mean(v, (d) => d.s)}), (d) => d.t).sort((a, b) => b[1].n - a[1].n);
  const seg = document.getElementById('newsseg'); const cur = seg.dataset.cur || '';
  seg.replaceChildren(...['', ...tags.slice(0, 6).map((t) => t[0])].map((t) => el('button', {'aria-pressed': String(t === cur), 'data-t': t, text: t || 'Toutes'})));
  seg.onclick = (e) => { if (e.target.dataset.t != null) { seg.dataset.cur = e.target.dataset.t; renderSignals(); } };
  const list = D.news.filter((n) => !cur || String(n.tags || '').includes(cur)).slice(0, 150);
  document.getElementById('newscount').textContent = `${D.news.length} titres sur 72 h`;
  const ul = document.getElementById('news'); ul.replaceChildren();
  if (!list.length) ul.append(el('li', {}, el('span'), el('span', {class: 'empty', text: 'Le fil apparaît après le prochain calcul GitHub (fichier news_recent.csv).'})));
  list.forEach((n) => ul.append(el('li', {}, el('span', {class: 't', text: fr.hm(n.first_seen)}), el('div', {}, el('span', {class: 'sent ' + signCls(n.sentiment), text: fr.num(n.sentiment, 2)}), ' ', el('a', {href: n.link, target: '_blank', rel: 'noopener', text: n.title}), el('div', {class: 'what'}, `${n.source} · ${n.tags || 'sans thème'} · nouveauté ${fr.num(n.novelty, 2)}`)))));
  bars(document.getElementById('tone'), tags.slice(0, 12).map(([t, v]) => ({t, ...v})), {label: (r) => `${r.t} (${r.n})`, value: (r) => r.s, fmt: (v) => fr.num(v, 2), color: (r, v) => v >= 0 ? css('--pos') : css('--neg')});
  const rs = document.getElementById('research'); rs.replaceChildren();
  D.research.slice(0, 80).forEach((r) => rs.append(el('li', {}, el('span', {class: 't', text: fr.hm(r.first_seen)}), el('div', {}, el('span', {class: 'who', text: r.institution}), el('div', {class: 'what'}, el('a', {href: r.link, target: '_blank', rel: 'noopener', text: r.title}))))));
  if (!D.research.length) rs.append(el('li', {}, el('span'), el('span', {class: 'empty', text: 'Après le prochain calcul GitHub.'})));
  const last = d3.rollups(D.desk, (v) => v[v.length - 1], (r) => r.agent).map((d) => d[1]).sort((a, b) => iso(b.date).localeCompare(iso(a.date)));
  table(document.getElementById('desk'), last, {cols: ['date', 'agent', 'task', 'summary', 'link'], heads: {date: 'Date', agent: 'Analyste', task: 'Sujet', summary: 'Ce que disent les chiffres', link: 'Note'}, wrap: ['summary'],
    fmt: {date: fr.date, agent: (v) => agentName(v), link: (v) => v ? el('a', {href: GH + 'blob/main/' + v, target: '_blank', rel: 'noopener', text: 'ouvrir'}) : '—'}});
}

async function renderTeam() {
  const sit = sittingSet();
  const st = (id) => agentState(id);
  const ids = Object.keys(D.agents || {});
  const todayNotes = D.team.filter((r) => iso(r.date) === today()).length;
  const brier = D.dec.filter((r) => r.status !== 'open' && ok(r.outcome)).map((r) => (r.probability - (String(r.outcome) === '1' || r.outcome === true ? 1 : 0)) ** 2);
  kpiTiles(document.getElementById('tkpis'), [
    ['Membres', String(ids.length), `${(D.groups || []).length} desks`],
    ['Au comité ce soir', sit.size ? String(sit.size) : '—', D.agenda ? `${D.agenda.mode || ''} · ${fr.date(D.agenda.date)}` : 'ordre du jour pas encore publié'],
    ['En séance maintenant', String(ids.filter((i) => st(i) === 'live').length), 'membres qui travaillent'],
    ['Notes rendues aujourd’hui', String(todayNotes), `${D.desk.filter((r) => iso(r.date) === today()).length} notes du desk GitHub`],
    ['Paris en cours', String(D.dec.filter((r) => r.status === 'open').length), `${D.dec.length} au total`],
    ['Score de Brier', brier.length ? fr.num(d3.mean(brier), 3) : '—', brier.length ? `${brier.length} paris notés (0 = parfait)` : 'aucun pari échu'],
  ]);
  const box = document.getElementById('team'); box.replaceChildren();
  for (const {g, ids: members} of D.groups || []) {
    box.append(el('div', {class: 'groupttl', text: g}));
    for (const id of members) {
      const a = D.agents[id], s = st(id);
      const work = [...D.team.filter((r) => r.agent === id).map((r) => ({...r, src: 'note'})), ...D.desk.filter((r) => r.agent === id).map((r) => ({...r, src: 'desk'}))].sort((x, y) => iso(y.date).localeCompare(iso(x.date)) || (x.src === 'note' ? -1 : 1));
      const w = work[0];
      const live = D.status.filter((r) => r.agent === id).slice(-1)[0];
      const bets = D.dec.filter((r) => r.agent === id);
      const label = {live: 'travaille en ce moment', done: 'a rendu sa note aujourd’hui', sit: 'convoqué ce soir', idle: 'au repos'}[s];
      box.append(el('div', {class: 'agent ' + s},
        el('div', {class: 'top'}, el('div', {class: 'av', style: {background: GROUP_COLOR[g] || 'var(--s6)'}, text: initials(a.title)}), el('div', {}, el('div', {class: 'nm', text: a.title}), el('div', {class: 'gp', text: label}))),
        el('div', {class: 'txt', title: a.mandate, text: s === 'live' && live ? `${live.stage} : ${live.task}` : w ? (w.summary || w.task) : a.mandate}),
        el('div', {class: 'ft'}, w ? el('span', {class: 'tag', text: `${w.src === 'note' ? 'note' : 'desk'} · ${fr.date(w.date)}`}) : el('span', {class: 'tag', text: 'pas encore de note'}), bets.length ? el('span', {class: 'tag amb', text: `${bets.length} pari${bets.length > 1 ? 's' : ''}`}) : null, w && w.link ? el('a', {href: GH + 'blob/main/' + w.link, target: '_blank', rel: 'noopener', text: 'lire'}) : null)));
    }
  }
  const j = document.getElementById('journal');
  renderMsgs(j, buildEvents().filter((e) => ['note', 'decision', 'desk'].includes(e.kind)).slice(-80).reverse());
  betsTable(document.getElementById('bets'), D.dec);
  if (!D.noteLoaded) {
    D.noteLoaded = true;
    const last = [...D.team].filter((r) => r.agent === 'chief-investment-officer' && r.link).sort((a, b) => iso(b.date).localeCompare(iso(a.date)))[0];
    if (last) {
      const md = await safe(rawText(last.link));
      document.getElementById('notelink').replaceChildren(el('a', {href: GH + 'blob/main/' + last.link, target: '_blank', rel: 'noopener', text: fr.date(last.date)}));
      if (md) { const div = el('div'); div.innerHTML = purify(marked.parse(md)); document.getElementById('note').replaceChildren(div); }
    } else document.getElementById('note').replaceChildren(el('p', {class: 'empty', text: 'Pas encore de note.'}));
  }
}
function purify(html) {
  const t = document.createElement('template'); t.innerHTML = html;
  t.content.querySelectorAll('script,iframe,object,style,embed,form').forEach((n) => n.remove());
  t.content.querySelectorAll('*').forEach((n) => [...n.attributes].forEach((a) => { if (/^on/i.test(a.name) || /^\s*javascript:/i.test(a.value)) n.removeAttribute(a.name); }));
  return t.innerHTML;
}

function renderSections() {
  if (!D.man) return;
  for (const sec of ['Macro', 'Marchés']) {
    const box = document.getElementById('sec-' + sec); box.replaceChildren();
    const ps = D.man.panels.filter((p) => p.section === sec && D.panels[p.id] && D.panels[p.id].length);
    const kp = ps.filter((p) => p.kind === 'kpis');
    for (const p of kp) {
      const k = el('div', {class: 'kpis c12', style: {gridColumn: 'span 12'}});
      kpiTiles(k, D.panels[p.id].slice(0, 6).map((r) => [r.label, r.fmt === 'pct' ? fr.pct(r.value) : r.fmt === 'text' ? String(r.value ?? '—') : fr.num(r.value, 2), r.note]));
      box.append(k);
    }
    for (const p of ps.filter((x) => x.kind !== 'kpis')) {
      const rows = D.panels[p.id];
      const wide = p.kind === 'table' && Object.keys(rows[0]).length > 6;
      const card = el('div', {class: 'card ' + (wide ? 'c12' : 'c6')}, el('h2', {text: p.title}), p.note ? el('p', {class: 'sub', text: p.note}) : null);
      box.append(card);
      if (p.kind === 'line') {
        const keys = Object.keys(rows[0]).filter((k) => k !== 'date').slice(0, 6);
        const S = keys.map((k) => ({key: k, label: k}));
        const lg = el('div', {class: 'legend'}), f = el('div', {class: 'fig'}); card.append(lg, f);
        legend(lg, S); requestAnimationFrame(() => lineChart(f, rows, S, {zero: rows.some((r) => keys.some((k) => r[k] < 0))}));
      } else {
        const s = el('div', {class: 'scroll'}); card.append(s);
        table(s, rows, {defFmt: p.fmt});
      }
    }
  }
}

/* ------------------------------------------------------------ macro bulletin and whole-market scanner (GitHub, no AI) */
function renderBrief() {
  const box = document.getElementById('brief'); box.replaceChildren();
  const b = D.brief; if (!b) return;
  const card = (cls, title, sub) => { const s = el('div', {class: 'scroll'}); box.append(el('div', {class: 'card ' + cls}, el('h2', {}, title, el('span', {class: 'r'}, el('a', {href: GH + 'blob/main/docs/research/macro/latest.md', target: '_blank', rel: 'noopener', text: 'bulletin complet'}))), sub ? el('p', {class: 'sub', text: sub}) : null, s)); return s; };
  const mv = (v, r) => !ok(v) ? '—' : r.unit === 'pct' ? fr.spct(v / 1) : r.unit === 'pt' ? (v >= 0 ? '+' : '') + fr.num(v / 100, 2) + ' pt' : (v >= 0 ? '+' : '') + fr.num(v, 0) + ' pb';
  const sg = (v) => 'n ' + signCls(v);
  table(card('c12', `Bulletin macro du ${fr.date(b.date)}`, 'Calculé chaque jour par GitHub sans IA à partir des séries publiques du dépôt (FRED, BCE, BoJ, NY Fed, Yahoo). Des faits et leurs sources, aucune prévision.'), b.markets,
    {cols: ['label', 'value', 'date', 'd1', 'w1', 'm1'], heads: {label: 'Indicateur', value: 'Dernier', date: 'Date', d1: '1 jour', w1: '1 semaine', m1: '1 mois'},
      fmt: {value: (v) => fr.num(v, 2), date: (v) => fr.date(v), d1: mv, w1: mv, m1: mv}, cls: {value: 'n', d1: sg, w1: sg, m1: sg}});
  if ((b.conditions || []).length) table(card('c12', 'Conditions financières et spreads dans leur histoire', 'Percentile et écart z du dernier point sur 20 ans (ou toute l’histoire disponible). 100 = plus haut de la fenêtre. Une position statistique, pas une prévision.'), b.conditions,
    {cols: ['label', 'value', 'date', 'pct', 'z', 'start'], heads: {label: 'Indicateur', value: 'Dernier', date: 'Date', pct: 'Percentile', z: 'Écart z', start: 'Depuis'},
      fmt: {value: (v, r) => r.unit === 'prob' ? fr.pct(v, 0) : fr.num(v, 2), date: (v) => fr.date(v), pct: (v) => fr.num(100 * v, 0), z: (v) => ok(v) ? (v >= 0 ? '+' : '') + fr.num(v, 1) : '—', start: (v) => String(v).slice(0, 4)},
      cls: {value: 'n', pct: 'n', z: 'n'}, wrap: ['label']});
  const pc = (v) => ok(v) ? fr.spct(+v) : '—', z2 = (v) => ok(v) ? (v >= 0 ? '+' : '') + fr.num(+v, 2) : '—';
  const P = D.prep || {};
  if ((P.alerts || []).length) table(card('c6', 'Mouvements inhabituels du jour', 'Variation du jour contre l’écart-type des variations quotidiennes de l’année précédente (|z| ≥ 2). À traiter en priorité par le desk concerné.'), P.alerts,
    {cols: ['label', 'date', 'change', 'z'], heads: {label: 'Série', date: 'Date', change: 'Variation', z: 'z'}, fmt: {date: (v) => fr.date(v), change: (v, r) => r.pct ? fr.spct(+v, 2) : (v >= 0 ? '+' : '') + fr.num(100 * v, 0) + ' pb', z: (v) => (v >= 0 ? '+' : '') + fr.num(+v, 1)}, cls: {change: sg, z: sg}, wrap: ['label']});
  if ((P.analogs || []).length) table(card('c6', 'Dates comparables', 'Les 5 mois passés dont la situation macro ressemblait le plus à aujourd’hui (taux, pente, crédit, conditions financières, inflation, chômage, Fed), et ce qui a suivi. 5 cas ne font pas une loi.'), P.analogs,
    {cols: ['date', 'spx_3m', 'spx_12m', 'ust10_12m_bp', 'baa_12m_bp', 'recession_12m'], heads: {date: 'Mois', spx_3m: 'S&P 3 m', spx_12m: 'S&P 12 m', ust10_12m_bp: '10 ans 12 m (pb)', baa_12m_bp: 'Baa 12 m (pb)', recession_12m: 'Récession 12 m'},
      fmt: {date: (v) => String(v).slice(5, 7) + '/' + String(v).slice(0, 4), spx_3m: (v) => ok(v) ? fr.spct(+v) : '—', spx_12m: (v) => ok(v) ? fr.spct(+v) : '—', ust10_12m_bp: (v) => ok(v) ? (v >= 0 ? '+' : '') + fr.num(+v, 0) : '—', baa_12m_bp: (v) => ok(v) ? (v >= 0 ? '+' : '') + fr.num(+v, 0) : '—'},
      cls: {spx_3m: sg, spx_12m: sg, ust10_12m_bp: 'n', baa_12m_bp: 'n'}});
  if ((b.surprises || []).length) table(card('c6', 'Indice de surprises économiques', 'Publications comparées à leur propre tendance (pas au consensus, payant), en écarts-types robustes, 90 jours pondérés. Positif = données plus fortes que leur tendance.'), b.surprises,
    {cols: ['basket', 'now', 'm1', 'm3', 'n'], heads: {basket: 'Panier', now: 'Aujourd’hui', m1: 'Il y a 1 mois', m3: 'Il y a 3 mois', n: 'Publications'}, fmt: {now: z2, m1: z2, m3: z2, n: (v) => String(v)}, cls: {now: sg, m1: sg, m3: sg, n: 'n'}});
  if ((b.calendar || []).length) table(card('c6', 'Calendrier officiel (FRED, 14 jours)', 'Dates publiées par la Réserve fédérale de Saint-Louis.'), b.calendar, {cols: ['date', 'name'], heads: {date: 'Date', name: 'Publication'}, fmt: {date: (v) => fr.date(v)}});
  if ((b.cli || []).length) table(card('c6', 'Indicateurs avancés de l’OCDE', '100 = tendance de long terme. Au-dessus et en hausse : croissance au-dessus de sa tendance qui accélère.'), b.cli,
    {cols: ['country', 'value', 'month', 'd1', 'd3'], heads: {country: 'Pays', value: 'Dernier', month: 'Mois', d1: '1 mois', d3: '3 mois'}, fmt: {value: (v) => fr.num(v, 2), d1: z2, d3: z2}, cls: {value: 'n', d1: sg, d3: sg}});
  if ((b.cb_other || []).length) table(card('c6', 'Autres banques centrales', 'BNS et Banque d’Angleterre.'), b.cb_other, {cols: ['label', 'value', 'date', 'prev'], heads: {label: 'Banque', value: 'Taux', date: 'Au', prev: 'Précédent'}, fmt: {value: (v) => fr.num(v, 2), date: (v) => fr.date(v), prev: (v) => ok(v) ? fr.num(v, 2) : '—'}, cls: {value: 'n', prev: 'n'}});
  if ((b.energy || []).length) table(card('c6', 'Stocks d’énergie aux États-Unis (EIA)', 'Écart à la moyenne de la même semaine des 5 années précédentes.'), b.energy,
    {cols: ['label', 'value', 'date', 'd1w', 'gap'], heads: {label: 'Stock', value: 'Niveau', date: 'Semaine du', d1w: 'Semaine', gap: 'Écart 5 ans'}, fmt: {value: (v) => fr.num(v, 0), date: (v) => fr.date(v), d1w: (v) => (v >= 0 ? '+' : '') + fr.num(v, 0), gap: pc}, cls: {value: 'n', d1w: sg, gap: sg}, wrap: ['label']});
  if ((b.cftc || []).length) table(card('c6', 'Gérants spéculatifs sur les matières premières (CFTC)', 'Position nette managed money, part de l’intérêt ouvert, percentile sur 3 ans (0 = la plus vendeuse).'), b.cftc,
    {cols: ['commodity', 'net', 'd1w', 'share_oi', 'pct'], heads: {commodity: 'Marché', net: 'Net', d1w: 'Semaine', share_oi: 'Part de l’OI', pct: 'Percentile'}, fmt: {net: (v) => fr.num(v, 0), d1w: (v) => (v >= 0 ? '+' : '') + fr.num(v, 0), share_oi: pc, pct: (v) => fr.num(100 * v, 0)}, cls: {net: sg, d1w: sg, share_oi: sg, pct: 'n'}});
  if ((b.auctions || []).length) table(card('c12', 'Adjudications du Trésor américain', 'Couverture et parts des indirects (souvent étrangers) et des dealers, contre la moyenne des 6 précédentes du même titre.'), b.auctions,
    {cols: ['date', 'type', 'term', 'amount_bn', 'rate', 'btc', 'btc_prev', 'indirect', 'indirect_prev', 'dealer', 'dealer_prev'], heads: {date: 'Date', type: 'Type', term: 'Durée', amount_bn: 'Md$', rate: 'Taux', btc: 'Couverture', btc_prev: 'moy. 6', indirect: 'Indirects', indirect_prev: 'moy. 6', dealer: 'Dealers', dealer_prev: 'moy. 6'},
      fmt: {date: (v) => fr.date(v), amount_bn: (v) => fr.num(v, 0), rate: (v) => ok(v) ? fr.num(v, 3) : '—', btc: (v) => fr.num(v, 2), btc_prev: (v) => ok(v) ? fr.num(v, 2) : '—', indirect: (v) => fr.pct(v, 0), indirect_prev: (v) => ok(v) ? fr.pct(v, 0) : '—', dealer: (v) => fr.pct(v, 0), dealer_prev: (v) => ok(v) ? fr.pct(v, 0) : '—'},
      cls: {amount_bn: 'n', rate: 'n', btc: 'n', btc_prev: 'n', indirect: 'n', indirect_prev: 'n', dealer: 'n', dealer_prev: 'n'}});
  if ((b.releases || []).length) table(card('c6', 'Nouvelles publications', 'Depuis le bulletin précédent.'), b.releases, {cols: ['description', 'period', 'kind', 'value', 'prev'], heads: {description: 'Série', period: 'Période', kind: 'Lecture', value: 'Dernier', prev: 'Précédent'}, wrap: ['description']});
  table(card('c6', 'Croissance et inflation', 'Dernière lecture publiée de chaque série.'), b.glance, {cols: ['description', 'period', 'kind', 'value', 'prev'], heads: {description: 'Série', period: 'Période', kind: 'Lecture', value: 'Dernier', prev: 'Précédent'}, wrap: ['description']});
  table(card('c6', 'Prochaines publications estimées', 'Dernière période publiée plus le délai habituel : pas un calendrier officiel.'), b.next, {cols: ['description', 'period', 'eta'], heads: {description: 'Série', period: 'Période attendue', eta: 'Vers le'}, fmt: {eta: (v) => fr.date(v), period: (v) => String(v).slice(0, 7)}, wrap: ['description']});
}

const U = {cls: '', sort: 'm1'};
function renderUniverse() {
  const rows = D.scan || [];
  const sel = document.getElementById('uclass'), srt = document.getElementById('usort');
  const classes = [...new Set(rows.map((r) => r.classe))].sort();
  if (sel.options.length !== classes.length + 1) {
    sel.replaceChildren(el('option', {value: '', text: 'Toutes les classes'}), ...classes.map((c) => el('option', {value: c, text: c})));
    sel.value = U.cls; srt.value = U.sort;
    sel.onchange = () => { U.cls = sel.value; renderUniverse(); };
    srt.onchange = () => { U.sort = srt.value; renderUniverse(); };
  }
  const tag = (v) => el('span', {class: 'tag ' + (v === 'détenu' ? 'acc' : v === 'hors univers' ? 'amb' : ''), text: v});
  const pc = (v) => ok(v) ? fr.spct(+v) : '—', nm = (v) => ok(v) ? fr.num(+v, 2) : '—', sg = (v) => 'n ' + (ok(v) ? signCls(+v) : '');
  const shown = rows.filter((r) => !U.cls || r.classe === U.cls).sort((a, b) => (ok(b[U.sort]) ? b[U.sort] : -1e9) - (ok(a[U.sort]) ? a[U.sort] : -1e9));
  table(document.getElementById('utable'), shown, {cols: ['ticker', 'classe', 'statut', 'd1', 'w1', 'm1', 'ytd', 'y1', 'vol', 'dd_1y', 'trend', 'z_m1', 'corr_book'],
    heads: {ticker: 'Code', classe: 'Classe', statut: 'Statut', d1: 'Jour', w1: '1 sem.', m1: '1 mois', ytd: 'Depuis le 1er janv.', y1: '1 an', vol: 'Volatilité', dd_1y: 'Depuis le plus haut 1 an', trend: 'Tendance', z_m1: 'Écart z 1 mois', corr_book: 'Corr. au livre'},
    fmt: {ticker: (v) => el('b', {class: 'mono', text: v}), statut: tag, d1: pc, w1: pc, m1: pc, ytd: pc, y1: pc, vol: (v) => ok(v) ? fr.pct(+v, 0) : '—', dd_1y: pc, trend: nm, z_m1: nm, corr_book: nm},
    cls: {d1: sg, w1: sg, m1: sg, ytd: sg, y1: sg, vol: 'n', dd_1y: sg, trend: sg, z_m1: sg, corr_book: 'n'}});
  const g = d3.rollups(rows, (v) => ({n: v.length, w1: d3.median(v, (r) => r.w1), m1: d3.median(v, (r) => r.m1), ytd: d3.median(v, (r) => r.ytd), y1: d3.median(v, (r) => r.y1)}), (r) => r.classe)
    .map(([classe, x]) => ({classe, ...x})).sort((a, b) => b.m1 - a.m1);
  table(document.getElementById('uclasses'), g, {cols: ['classe', 'n', 'w1', 'm1', 'ytd', 'y1'], heads: {classe: 'Classe', n: 'Nombre', w1: '1 sem.', m1: '1 mois', ytd: 'Depuis le 1er janv.', y1: '1 an'},
    fmt: {n: (v) => String(v), w1: pc, m1: pc, ytd: pc, y1: pc}, cls: {n: 'n', w1: sg, m1: sg, ytd: sg, y1: sg}});
  const cl = Object.fromEntries(rows.map((r) => [r.ticker, r.classe]));
  table(document.getElementById('udiv'), (D.scanDiv || []).slice(0, 15).map((r) => ({...r, classe: cl[r.ticker] || ''})), {cols: ['ticker', 'classe', 'd_sharpe', 'd_dd', 'corr_book', 'sharpe_alone'],
    heads: {ticker: 'Code', classe: 'Classe', d_sharpe: 'Δ Sharpe du livre', d_dd: 'Δ perte max.', corr_book: 'Corr. au livre', sharpe_alone: 'Sharpe seul'},
    fmt: {ticker: (v) => el('b', {class: 'mono', text: v}), d_sharpe: (v) => ok(v) ? (v >= 0 ? '+' : '') + fr.num(+v, 2) : '—', d_dd: pc, corr_book: nm, sharpe_alone: nm},
    cls: {d_sharpe: sg, d_dd: sg, corr_book: 'n', sharpe_alone: sg}});
}

/* ------------------------------------------------------------ analyst scoreboard and paper-book attribution */
function renderMeetings() {
  const box = document.getElementById('meetings'); if (!box) return;
  const P = D.prep || {};
  const link = (p, t) => el('a', {href: GH + 'blob/main/' + p, target: '_blank', rel: 'noopener', text: t});
  table(box, P.dossiers || [], {cols: ['desk', 'members', 'path', 'synthese'], heads: {desk: 'Desk', members: 'Membres', path: 'Dossier (GitHub)', synthese: 'Synthèse (réunion de 19h)'},
    fmt: {desk: (v) => el('b', {text: v}), members: (v) => (v || []).map(agentName).join(', '), path: (v) => link(v, 'ouvrir'), synthese: (v) => link(v, 'ouvrir')}, wrap: ['members']});
}
function renderBoard() {
  const nm = (v, d = 3) => ok(v) ? fr.num(+v, d) : '—';
  const rows = [...(D.board || [])].sort((a, b) => (a.agent === 'team') - (b.agent === 'team') || (ok(a.Brier) ? a.Brier : 9) - (ok(b.Brier) ? b.Brier : 9));
  table(document.getElementById('board'), rows, {cols: ['agent', 'resolved', 'open', 'Brier', 'skill', 'Brier naive', 'skill vs naive', 'mean abs edge', 'mean probability', 'hit rate', 'on_side_now'],
    heads: {agent: 'Analyste', resolved: 'Échus', open: 'En cours', Brier: 'Brier', skill: 'Compétence', 'Brier naive': 'Brier naïf', 'skill vs naive': 'Compétence contre le naïf', 'mean abs edge': 'Écart moyen au naïf', 'mean probability': 'Probabilité moyenne', 'hit rate': 'Réussite', on_side_now: 'Du bon côté aujourd’hui'},
    fmt: {agent: (v) => el('b', {text: v === 'team' ? 'Équipe' : agentName(v)}), resolved: (v) => String(v ?? 0), open: (v) => String(v ?? 0), Brier: (v) => nm(v), skill: (v) => nm(v, 2), 'Brier naive': (v) => nm(v), 'skill vs naive': (v) => nm(v, 2), 'mean abs edge': (v) => ok(v) ? fr.pct(+v, 0) : '—', 'mean probability': (v) => ok(v) ? fr.pct(+v, 0) : '—', 'hit rate': (v) => ok(v) ? fr.pct(+v, 0) : '—', on_side_now: (v) => ok(v) ? fr.pct(+v, 0) : '—'},
    cls: {resolved: 'n', open: 'n', Brier: 'n', skill: (v) => 'n ' + (ok(v) ? signCls(+v) : ''), 'Brier naive': 'n', 'skill vs naive': (v) => 'n ' + (ok(v) ? signCls(+v) : ''), 'mean abs edge': 'n', 'mean probability': 'n', 'hit rate': 'n', on_side_now: 'n'}});
  const lv = [...(D.betsLive || [])].sort((a, b) => a.days_left - b.days_left);
  const val = (v, r) => !ok(v) ? '—' : r.metric === 'return' ? fr.spct(+v) : fr.num(+v, 2);
  table(document.getElementById('betslive'), lv, {cols: ['agent', 'claim', 'probability', 'naive', 'edge', 'threshold', 'now', 'on_side', 'days_left'],
    heads: {agent: 'Auteur', claim: 'Pari', probability: 'Probabilité', naive: 'Naïf (histoire)', edge: 'Opinion réelle', threshold: 'Seuil', now: 'Aujourd’hui', on_side: 'Côté', days_left: 'Jours restants'},
    fmt: {agent: (v) => agentName(v), probability: (v) => fr.pct(+v, 0), naive: (v) => ok(v) ? fr.pct(+v, 0) : '—', edge: (v) => ok(v) ? (+v >= 0 ? '+' : '−') + fr.num(Math.abs(100 * v), 0) + ' pts' : '—', threshold: (v, r) => (r.direction === 'above' ? '> ' : '< ') + val(v, r), now: val,
      on_side: (v) => { const b = v === true || v === 'True' ? true : v === false || v === 'False' ? false : null; return el('span', {class: 'tag ' + (b === true ? 'pos' : b === false ? 'neg' : ''), text: b === true ? 'du bon côté' : b === false ? 'contre' : 'n.d.'}); }, days_left: (v) => String(v)},
    cls: {probability: 'n', naive: 'n', edge: (v) => 'n ' + (ok(v) ? signCls(+v) : ''), threshold: 'n', now: 'n', days_left: 'n'}, wrap: ['claim']});
}
function renderFamClass() {
  const box = document.getElementById('famclass'); if (!box) return;
  const nm = (v, d = 3) => ok(v) ? fr.num(+v, d) : '—', sg = (v) => 'n ' + (ok(v) ? signCls(+v) : '');
  table(box, D.famClass || [], {cols: ['family', 'group', 'weeks', 'assets', 'IC full', 't full', 'IC 52w', 't 52w'],
    heads: {family: 'Famille', group: 'Poche', weeks: 'Semaines', assets: 'Instruments', 'IC full': 'IC (tout)', 't full': 't', 'IC 52w': 'IC 52 sem.', 't 52w': 't'},
    fmt: {family: (v) => FAMILY[v] || v, group: (v) => sl(v), weeks: (v) => String(v), assets: (v) => nm(v, 1), 'IC full': (v) => nm(v), 't full': (v) => nm(v, 1), 'IC 52w': (v) => nm(v), 't 52w': (v) => nm(v, 1)},
    cls: {weeks: 'n', assets: 'n', 'IC full': sg, 't full': 'n', 'IC 52w': sg, 't 52w': 'n'}});
}
function renderRegimeStress() {
  const pc = (v) => ok(v) ? fr.spct(+v, 2) : '—', p0 = (v) => ok(v) ? fr.pct(+v, 0) : '—', sg = (v) => 'n ' + (ok(v) ? signCls(+v) : '');
  const cur = (v) => v === true || v === 'True';
  table(document.getElementById('regstress'), D.regStress || [], {cols: ['regime', 'months', 'mean', 'bench_mean', 'vol', 'worst', 'bench_worst', 'hit', 'cover'],
    heads: {regime: 'Régime', months: 'Mois', mean: 'Moyenne mensuelle', bench_mean: '60/40', vol: 'Volatilité annuelle', worst: 'Pire mois', bench_worst: '60/40', hit: 'Mois positifs', cover: 'Couverture'},
    fmt: {regime: (v, r) => el('span', {}, v, cur(r.current) ? el('span', {class: 'tag acc', style: {marginLeft: '6px'}, text: 'régime actuel'}) : null), months: (v) => String(v), mean: pc, bench_mean: pc, vol: p0, worst: pc, bench_worst: pc, hit: p0, cover: p0},
    cls: {months: 'n', mean: sg, bench_mean: sg, vol: 'n', worst: sg, bench_worst: sg, hit: 'n', cover: 'n'}, wrap: ['regime']});
}
function renderAttribution() {
  const rows = D.attr || [];
  const tot = rows.find((r) => r.asset === 'TOTAL');
  document.getElementById('attrtotal').textContent = tot ? `${fr.spct(tot.since_start)} depuis le début` : '';
  const pc = (v) => ok(v) ? fr.spct(+v, 2) : '—', sg = (v) => 'n ' + (ok(v) ? signCls(+v) : '');
  table(document.getElementById('attr'), rows, {cols: ['asset', 'name', 'sleeve', 'since_start', 'm1', 'w1'],
    heads: {asset: 'Code', name: 'Instrument', sleeve: 'Poche', since_start: 'Depuis le début', m1: '1 mois', w1: '1 semaine'},
    fmt: {asset: (v) => el('b', {class: 'mono', text: v}), sleeve: (v) => v ? sl(v) : '', since_start: pc, m1: pc, w1: pc}, cls: {since_start: sg, m1: sg, w1: sg}});
}

/* ------------------------------------------------------------ why the book, simple models, consensus, limits */
const FAMLOW = (f) => (FAMILY[f] || f).toLowerCase();
function renderWhy() {
  const W = D.why || {};
  const box = document.getElementById('why'); if (!box) return;
  document.getElementById('whydate').textContent = W.as_of ? 'au ' + fr.date(W.as_of) : '';
  box.replaceChildren(...(W.sentences || ['Calculé au prochain passage du modèle.']).map((t) => el('p', {text: t})));
  const sh = Object.entries(W.family_shares || {}).map(([f, v]) => ({f, v}));
  const TESTED = new Set(['trend', 'macro', 'regime', 'value', 'carry', 'micro']);
  bars(document.getElementById('whyfam'), sh, {label: (r) => (FAMILY[r.f] || r.f) + (TESTED.has(r.f) ? '' : ' (non testée)'), value: (r) => r.v, fmt: (v) => fr.pct(v, 0)});
  document.getElementById('whytested').textContent = ok(W.tested_share) ? `${fr.pct(W.tested_share, 0)} testé depuis 2005` : '';
  const fams = Object.keys(D.whyT[0] || {}).filter((k) => k.startsWith('pour_')).map((k) => k.slice(5));
  const pushed = (r) => fams.map((f) => [f, +r['pour_' + f]]).filter(([, v]) => v >= 0.1).sort((a, b) => b[1] - a[1]).map(([f, v]) => `${FAMLOW(f)} ${fr.pct(v, 0)}`).join(', ');
  table(document.getElementById('whytable'), D.whyT, {cols: ['asset', 'name', 'target', 'benchmark', 'active', 'pushed', 'against'],
    heads: {asset: 'Code', name: 'Instrument', target: 'Cible', benchmark: '60/40', active: 'Écart', pushed: 'Porté par', against: 'Freiné par'},
    fmt: {asset: (v) => el('b', {class: 'mono', text: v}), target: (v) => fr.pct(+v), benchmark: (v) => fr.pct(+v), active: (v) => fr.spct(+v), pushed: (v, r) => pushed(r) || 'contraintes et budget de risque', against: (v) => v || '—'},
    cls: {target: 'n', benchmark: 'n', active: (v) => 'n ' + signCls(+v)}, wrap: ['name', 'pushed']});
  const L = (D.lvb || []).map((r) => ({...r, date: toDate(r.date)}));
  const box2 = document.getElementById('lvb');
  if (L.length > 1) {
    lineChart(box2, L, [{key: 'paper book', label: 'Livre papier'}, {key: 'backtested model', label: 'Modèle testé (backtest)'}, {key: 'benchmark 60/40', label: '60/40'}], {fmt: (v) => fr.num(v, 3)});
    const last = L[L.length - 1];
    document.getElementById('lvbtotal').textContent = `livre ${fr.spct(last['paper book'] - 1)} · modèle testé ${fr.spct(last['backtested model'] - 1)} · 60/40 ${fr.spct(last['benchmark 60/40'] - 1)}`;
  } else box2.replaceChildren(el('p', {class: 'sub', text: 'Calculé au prochain passage de GitHub.'}));
}
function renderSimple() {
  const M = D.models || {};
  const box = document.getElementById('simple'); if (!box) return;
  document.getElementById('simpledate').textContent = M.date ? 'au ' + fr.date(M.date) : '';
  const LBL = {'Sans sélection : modèle complet': 'Modèle complet, sans la sélection 2026', 'Sans sélection : tendance seule': 'Tendance seule, sans la sélection', 'Sans sélection : tendance + macro': 'Tendance + macro, sans la sélection',
    'H62 parité de risque (ERC)': 'Parité de risque, sans vue', '60/40': '60/40 (référence)',
    'Modèle actuel': 'Modèle complet, avec la sélection 2026 du propriétaire', 'H62 tendance seule': 'Tendance seule, avec la sélection', 'H62 tendance + macro': 'Tendance + macro, avec la sélection'};
  // models.json stores one record per measure (index = measure, one key per model): turn it to one row per model
  const byMeasure = Object.fromEntries((M.models || []).map((r) => [r.index, r]));
  const rows = Object.keys(LBL).filter((k) => Object.values(byMeasure).some((r) => k in r))
    .map((k) => ({index: LBL[k], ...Object.fromEntries(Object.entries(byMeasure).map(([m, r]) => [m, r[k]]))}));
  table(box, rows, {cols: ['index', 'annual return', 'volatility', 'Sharpe', 'Sharpe since 2019', 'max drawdown', '2022'],
    heads: {index: 'Modèle', 'annual return': 'Rendement annuel', volatility: 'Volatilité', Sharpe: 'Sharpe', 'Sharpe since 2019': 'Sharpe depuis 2019', 'max drawdown': 'Perte maximale', '2022': '2022'},
    fmt: {index: (v) => el('b', {text: v}), 'annual return': (v) => fr.pct(+v), volatility: (v) => fr.pct(+v), Sharpe: (v) => fr.num(+v, 2), 'Sharpe since 2019': (v) => fr.num(+v, 2), 'max drawdown': (v) => fr.pct(+v), '2022': (v) => fr.spct(+v)},
    cls: {'annual return': 'n', volatility: 'n', Sharpe: 'n', 'Sharpe since 2019': 'n', 'max drawdown': 'n neg', '2022': (v) => 'n ' + signCls(+v)}});
  const ab = D.ablation || [];
  const sg = (v) => 'n ' + (ok(v) ? signCls(+v) : '');
  if (!ab.length) { document.getElementById('ablation').replaceChildren(el('p', {class: 'sub', text: 'Premier résultat au prochain laboratoire du modèle (mercredi et samedi matin).'})); return; }
  table(document.getElementById('ablation'), ab, {cols: ['family', 'd_sharpe', 'd_sharpe_recent', 'd_max_drawdown', 'verdict'],
    heads: {family: 'Sans la famille', d_sharpe: 'Δ Sharpe', d_sharpe_recent: 'Δ depuis 2019', d_max_drawdown: 'Δ perte max.', verdict: 'Verdict'},
    fmt: {family: (v) => FAMILY[v] || v, d_sharpe: (v) => fr.num(+v, 3), d_sharpe_recent: (v) => fr.num(+v, 3), d_max_drawdown: (v) => fr.spct(+v), verdict: (v) => el('span', {class: 'tag ' + (v === 'à couper' ? 'neg' : 'pos'), text: v})},
    cls: {d_sharpe: sg, d_sharpe_recent: sg, d_max_drawdown: sg}});
}
function renderConsensus() {
  const box = document.getElementById('consensus'); if (!box) return;
  const rows = [...(D.consensus || [])].reverse();
  if (!rows.length) { box.replaceChildren(el('p', {class: 'sub', text: 'Calculé au prochain passage de GitHub.'})); return; }
  table(box, rows, {cols: ['date', 'bets', 'risk_on', 'risk_off', 'share_same', 'flag'],
    heads: {date: 'Séance', bets: 'Paris comptés', risk_on: 'Pro-risque', risk_off: 'Anti-risque', share_same: 'Même côté', flag: 'Alerte'},
    fmt: {date: (v) => fr.date(v), bets: (v) => String(v), risk_on: (v) => String(v), risk_off: (v) => String(v), share_same: (v) => ok(v) ? fr.pct(+v, 0) : '—', flag: (v) => { const b = v === true || v === 'True'; return el('span', {class: 'tag ' + (b ? 'neg' : 'pos'), text: b ? 'consensus suspect' : 'opinions partagées'}); }},
    cls: {bets: 'n', risk_on: 'n', risk_off: 'n', share_same: 'n'}});
}
function renderLimits() {
  const box = document.getElementById('limits'); if (!box) return;
  const h = D.head || {}, W = D.why || {}, M = D.models || {};
  const team = (D.board || []).find((r) => r.agent === 'team') || {};
  const resolved = (D.dec || []).filter((d) => d.status === 'resolved').length;
  const first = (D.book || []).map((r) => iso(r.date)).filter(Boolean).sort()[0];
  const lastC = (D.consensus || []).slice(-1)[0];
  const flagged = lastC && (lastC.flag === true || lastC.flag === 'True');
  kpiTiles(document.getElementById('lkpis'), [
    ['Livre papier depuis', first ? fr.date(first) : '—', 'un historique réel se juge sur 6 à 12 mois au moins'],
    ['Paris notés', String(resolved), 'le score de Brier devient fiable vers 30 paris'],
    ['Sharpe dégonflé', fr.pct(h.deflated_sharpe, 0), 'probabilité que le Sharpe du backtest soit réel'],
    ['Poids du comité', fr.pct(W.committee_weight, 0), 'dans Black-Litterman ; 0 % si son score devient négatif'],
    ['Compétence contre le naïf', ok(team['skill vs naive']) ? fr.num(+team['skill vs naive'], 2) : 'pas encore', 'équipe, paris échus'],
    ['Dernière séance', lastC ? (flagged ? 'consensus suspect' : 'opinions partagées') : '—', lastC ? `${lastC.risk_on} pro-risque, ${lastC.risk_off} anti-risque` : ''],
  ]);
  const P = (t) => el('p', {text: t});
  const H = (t) => el('h3', {text: t});
  const cut = (M.H63_cut || []).map(FAMLOW);
  box.replaceChildren(
    H('Un seul cerveau, plusieurs rôles'),
    P('Tous les analystes et le CIO sont un même modèle d’IA (Claude) à qui l’on donne des rôles différents. Ils partagent les mêmes biais, les mêmes lectures et les mêmes angles morts : leur débat structure la réflexion, il ne vaut pas trente avis indépendants. Contre-mesures : chaque proposition doit se situer contre trois voix qui ne sont pas l’IA (ce que les prix de marché intègrent, les maisons publiées, les signaux du modèle) ; un membre défend toujours le scénario baissier et un autre le statu quo ; GitHub signale les séances où presque tous les paris penchent du même côté ; et chaque pari est comparé à la prévision naïve (la fréquence historique de l’événement), qui ne vient pas de l’IA.'),
    H('Le comité pèse peu, et doit le mériter'),
    P(`Les décisions du comité entrent dans le modèle comme une famille de signaux parmi ${W.families_active || 8}, avec un poids de ${fr.pct(W.committee_weight, 0)} aujourd’hui. Après 20 décisions notées, ce poids suit son score de Brier, plafonné à 15 %, et tombe à zéro si le comité fait moins bien qu’un taux de base (règle H52, fixée le 18/11/2026, que le comité ne peut pas modifier).`),
    H('Une partie discrétionnaire, et des familles sans historique'),
    P(`Le propriétaire a choisi en 2026 six valeurs de semi-conducteurs (SK Hynix, Samsung, Micron, TSMC, NVIDIA, ASML) et une poche minimale de 5 %. Un backtest qui les tient depuis 2005 sait déjà qu’elles ont monté : le site montre donc d’abord le modèle sans cette sélection (semi-conducteurs par l’ETF SOXX seul). Seules six familles (tendance, macro, régime, valeur, portage, micro) sont testées depuis 2005 ; ${ok(W.tested_share) ? fr.pct(W.tested_share, 0) : '—'} des écarts actuels du livre viennent d’elles. Le comité est mesuré en direct seulement ; les vues publiées des banques et gérants ne sont plus une famille de signaux depuis le 15/12/2026 (décision du propriétaire) : elles nourrissent les analyses et le comité, sans bouger le livre. La carte « Le livre réel contre le modèle testé » suit l’écart semaine après semaine.`),
    H('Pas encore d’historique'),
    P(`Le livre papier existe depuis ${first ? fr.date(first) : 'peu'} et ${resolved} pari(s) seulement sont notés. Les chiffres longs du site sont des backtests : hypothétiques, ils ne prouvent rien sur l’avenir. Le Sharpe dégonflé (${fr.pct(h.deflated_sharpe, 0)}) dit à quel point le Sharpe du backtest survit au nombre de variantes essayées.`),
    H('La complexité doit se payer'),
    P(`Le modèle combine ${W.families_active || '—'} familles de signaux pour un budget fixé à ${W.families_budget || '—'} : une nouvelle famille doit en remplacer une. Deux fois par semaine, le laboratoire compare le modèle complet à des modèles simples (tendance seule, tendance et macro, parité de risque sans vue, 60/40) et retire chaque famille à tour de rôle. ${M.H62 ? 'Un modèle simple fait aussi bien : il est préféré par défaut, le propriétaire décide.' : 'Au dernier test, aucun modèle simple n’atteint les deux seuils fixés d’avance, mais l’écart est faible : à surveiller.'} ${cut.length ? 'Familles signalées à couper : ' + cut.join(', ') + '.' : ''}`),
    H('Ce que le site n’est pas'),
    P('Un projet d’étudiant : un portefeuille modèle sur papier, sans argent réel, sans client et sans conseil en investissement. Les données sont gratuites et publiques, chaque chiffre vient d’une source citée, et rien n’est une recommandation pour quiconque.'),
  );
  const rows = [...(D.propCheck || [])].reverse();
  const v = (x) => x && String(x).trim() ? String(x) : el('span', {class: 'tag neg', text: 'manque'});
  if (!rows.length) { document.getElementById('propcheck').replaceChildren(el('p', {class: 'sub', text: 'Aucune proposition sur 30 jours, ou calcul au prochain passage de GitHub.'})); return; }
  table(document.getElementById('propcheck'), rows, {cols: ['date', 'agent', 'ticker', 'direction', 'probability', 'voices', 'market', 'houses', 'model'],
    heads: {date: 'Date', agent: 'Auteur', ticker: 'Code', direction: 'Sens', probability: 'Probabilité', voices: 'Voix', market: 'Marché', houses: 'Maisons', model: 'Modèle'},
    fmt: {date: (x) => fr.date(x), agent: (x) => agentName(String(x).replace('synthese-', 'desk ')), ticker: (x) => el('b', {class: 'mono', text: x}), direction: (x) => x === 'above' ? 'au-dessus' : x === 'below' ? 'en dessous' : x, probability: (x) => ok(x) ? fr.pct(+x, 0) : '—', voices: (x) => `${x}/3`, market: v, houses: v, model: v},
    cls: {probability: 'n', voices: (x) => 'n ' + (+x >= 3 ? 'pos' : 'neg')}, wrap: ['market', 'houses', 'model']});
}

/* ------------------------------------------------------------ main loop */
async function refresh(withApi) {
  await Promise.all([loadCore(), withApi ? loadApi() : null]);
  renderShell();
  for (const f of [renderCockpit, renderPortfolio, renderSignals, renderTeam, renderSections, renderBrief, renderUniverse, renderBoard, renderAttribution, renderRegimeStress, renderFamClass, renderMeetings, renderWhy, renderSimple, renderConsensus, renderLimits]) { try { await f(); } catch (e) { console.error(f.name, e); } }
  window.dispatchEvent(new Event('fund:data'));
}
route();
(async () => {
  await refresh(true);
  let n = 0;
  setInterval(() => { n += 1; refresh(n % 2 === 0); }, 2 * 60 * 1000); // repo files every 2 min, GitHub API every 4 min
})();
window.agentStateOf = agentState;
window.SLEEVE_NAME = SLEEVE;
