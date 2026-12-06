// DuckDB-Wasm data layer. Pattern from tyson-swetnam/geri-kmap (and the SQL explorer in
// yesid-dev/transit): one AsyncDuckDB in a Worker, one VIEW per Parquet file read over HTTP
// range requests. No server, no Cloudflare Workers.
//
// DATA_BASE: the Parquet tables are served from GitHub Pages by default (same origin, so no
// CORS). The identical files are published to the CyVerse Data Store MESA project; append
// ?data=cyverse to read them from there instead (requires CORS on data.cyverse.org).

export const CYVERSE_BASE = 'https://data.cyverse.org/dav-anon/iplant/home/tswetnam/nm-data-centers/data/';
const params = new URLSearchParams(location.search);
export const DATA_BASE = params.get('data') === 'cyverse'
  ? CYVERSE_BASE
  : new URL('../data/', import.meta.url).href;

export const TABLES = ['facilities', 'local_measures', 'counties', 'osm_features',
  'grid_context', 'water_comparison', 'thresholds', 'tiers',
  'infra_power_plants', 'infra_substations', 'infra_power_lines', 'infra_power_lines_local', 'infra_pipelines', 'infra_telecom'];

let conn = null;
let db = null;
let readyResolve;
export const ready = new Promise((r) => { readyResolve = r; });

function plain(v) {
  if (typeof v === 'bigint') return Number(v);
  if (v && typeof v === 'object' && typeof v.toJSON === 'function' && !(v instanceof Date)) return v.toJSON();
  return v;
}

export async function init(manifest) {
  try {
    const duckdb = await import('@duckdb/duckdb-wasm');
    const bundle = await duckdb.selectBundle(duckdb.getJsDelivrBundles());
    const workerUrl = URL.createObjectURL(new Blob([`importScripts("${bundle.mainWorker}");`], { type: 'text/javascript' }));
    const logger = { log: (e) => { if (e && e.level && e.level <= 1) console.error('[duckdb]', e); } };
    db = new duckdb.AsyncDuckDB(logger, new Worker(workerUrl));
    await db.instantiate(bundle.mainModule, bundle.pthreadWorker);
    URL.revokeObjectURL(workerUrl);
    conn = await db.connect();
    const present = new Set((manifest?.tables || []).map((t) => t.table));
    await Promise.all(TABLES.filter((t) => present.size === 0 || present.has(t)).map((t) =>
      conn.query(`CREATE OR REPLACE VIEW ${t} AS SELECT * FROM read_parquet('${DATA_BASE}parquet/${t}.parquet')`)));
    readyResolve(true);
    return true;
  } catch (err) {
    console.warn('[db] DuckDB-Wasm unavailable; using GeoJSON fallback', err);
    readyResolve(false);
    return false;
  }
}

export async function query(sql) {
  if (!conn) throw new Error('database not ready');
  const t = await conn.query(sql);
  const cols = t.schema.fields.map((f) => f.name);
  const rows = t.toArray().map((r) => {
    const o = r.toJSON();
    for (const k of Object.keys(o)) o[k] = plain(o[k]);
    return o;
  });
  return { cols, rows };
}

export async function fetchJson(path) {
  const res = await fetch(DATA_BASE + path);
  if (!res.ok) throw new Error(`${path}: ${res.status}`);
  return res.json();
}
