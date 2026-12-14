/* Shared helpers of the fund site: data comes straight from the main branch of the public repo
   (raw.githubusercontent.com) and the GitHub REST API, so the pages are as fresh as the last commit. */
const REPO = 'contactthomasroberto-design/macro-tightening-monitor-';
const RAW = `https://raw.githubusercontent.com/${REPO}/main/`;
const API = `https://api.github.com/repos/${REPO}/`;
const GH = `https://github.com/${REPO}/`;

const bust = () => `?t=${Math.floor(Date.now() / 60000)}`;
async function rawText(path) {
  const r = await fetch(RAW + path + bust(), {cache: 'no-store'});
  if (!r.ok) throw new Error(`${path}: ${r.status}`);
  return r.text();
}
async function rawCsv(path) { return d3.csvParse(await rawText(path), d3.autoType); }
async function rawJson(path) { return JSON.parse(await rawText(path)); }
async function api(path) {
  const r = await fetch(API + path, {headers: {Accept: 'application/vnd.github+json'}});
  if (!r.ok) throw new Error(`API ${path}: ${r.status}`);
  return r.json();
}
const safe = (p) => p.catch((e) => { console.warn(e.message); return null; });

const ok = (v) => v != null && v !== '' && !Number.isNaN(+v);
const fr = {
  num: (v, d = 2) => !ok(v) ? '—' : (+v).toLocaleString('fr-CH', {minimumFractionDigits: d, maximumFractionDigits: d}),
  pct: (v, d = 1) => !ok(v) ? '—' : (100 * v).toLocaleString('fr-CH', {minimumFractionDigits: d, maximumFractionDigits: d}) + ' %',
  spct: (v, d = 1) => !ok(v) ? '—' : (v > 0 ? '+' : '') + fr.pct(v, d),
  date: (v) => { const d = toDate(v); return d ? d.toLocaleDateString('fr-CH', {timeZone: 'UTC'}) : '—'; },
  hm: (v) => { const d = toDate(v); return d ? d.toLocaleTimeString('fr-CH', {hour: '2-digit', minute: '2-digit'}) : '—'; },
  ago: (v) => {
    const t = toDate(v); if (!t) return '—';
    const m = Math.round((Date.now() - t) / 60000);
    if (m < 1) return "à l'instant"; if (m < 60) return `il y a ${m} min`;
    const h = Math.round(m / 60); if (h < 48) return `il y a ${h} h`;
    return `il y a ${Math.round(h / 24)} j`;
  },
};
function toDate(v) {
  if (v == null || v === '') return null;
  if (v instanceof Date) return Number.isNaN(+v) ? null : v;
  const s = String(v);
  const d = new Date(s.length <= 10 ? s + 'T00:00:00Z' : s.replace(' ', 'T').replace(/\+00:00$/, 'Z'));
  return Number.isNaN(+d) ? null : d;
}

function el(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null) continue;
    if (k === 'class') e.className = v; else if (k === 'text') e.textContent = v; else if (k === 'style' && typeof v === 'object') Object.assign(e.style, v); else e.setAttribute(k, v);
  }
  for (const k of kids.flat()) if (k != null && k !== false) e.append(k instanceof Node ? k : document.createTextNode(String(k)));
  return e;
}

const WORKFLOWS = {
  'refresh.yml': 'Mise à jour des données',
  'portfolio-monitor.yml': 'Moniteur du livre',
  'quant-lab.yml': 'Laboratoire quant',
  'ci.yml': 'Tests (CI)',
  'pages.yml': 'Publication du site',
};
async function workflowRuns(n = 30) {
  const d = await api(`actions/runs?per_page=${n}`);
  return d.workflow_runs.map((r) => ({
    file: (r.path || '').split('/').pop(), name: r.name, status: r.status, conclusion: r.conclusion,
    started: r.run_started_at || r.created_at, updated: r.updated_at, url: r.html_url, event: r.event, branch: r.head_branch,
  }));
}
function runState(r) {
  if (!r) return {cls: 'idle', label: 'jamais'};
  if (r.status !== 'completed') return {cls: 'live', label: 'en cours'};
  if (r.conclusion === 'success') return {cls: 'ok', label: 'réussi'};
  if (r.conclusion === 'cancelled' || r.conclusion === 'skipped') return {cls: 'idle', label: r.conclusion === 'skipped' ? 'sauté' : 'annulé'};
  return {cls: 'bad', label: 'échec'};
}
