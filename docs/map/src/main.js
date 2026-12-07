// NM data centers web map. Static MapLibre + DuckDB-Wasm, no build step.
// UI ideas borrowed from yesid-dev/transit (layer modes and filters kept in the URL,
// details side panel, in-view list, light/dark basemap) and the engine from
// tyson-swetnam/geri-kmap (Parquet over HTTP range requests, GeoJSON first paint).
import maplibregl from 'maplibre-gl';
import * as DB from './db.js';
import * as Icons from './icons.js';

const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const css = (n) => getComputedStyle(document.body).getPropertyValue(n).trim();

const TIERS = {
  1: { label: 'Hyperscale / AI campus', family: 'hyperscale' },
  2: { label: 'Commercial colocation & enterprise', family: 'commercial' },
  3: { label: 'Telecom, carrier hotel & network edge', family: 'commercial' },
  4: { label: 'DOE / NNSA national lab HPC', family: 'public' },
  5: { label: 'Academic & government IT/HPC', family: 'public' },
};
const FAMILY = {
  hyperscale: 'Hyperscale / AI (T1)',
  commercial: 'Commercial & telecom (T2–T3)',
  public: 'Public-mission: labs, universities, government (T4–T5)',
};
const STATUSES = ['Operational', 'Under construction', 'Planned', 'Paused', 'Inactive'];
const MW_STEPS = [0, 1, 10, 20, 50, 75, 100, 500, 1000];
const CARVEOUTS = {
  t3: 'Exempt telecom / carrier hotels (T3)',
  t4: 'Exempt federal labs (T4)',
  t5: 'Exempt universities & government (T5)',
  existing: 'Exempt operating facilities (grandfather)',
  gen: 'Only facilities with onsite generation',
  est: 'Use best-guess estimates where no MW is published',
};
const LAYERS = {
  fac: { label: 'Data centers (shape = type)', swatch: 'var(--hyperscale)', on: true },
  abq: { label: 'Albuquerque city limits (R-26-91 area)', swatch: 'var(--policy)', sq: true, on: true },
  cty: { label: 'County / city measures', swatch: 'var(--policy)', sq: true, on: true },
  lines: { label: 'Transmission lines ≥ 69 kV (animated, inferred direction)', swatch: 'linear-gradient(90deg,#f6d55c,#e4572e,#b33dc6)', line: true, file: 'infra_power_lines.geojson', on: true },
  local: { label: 'Local lines < 69 kV & distribution (zoom in)', swatch: 'linear-gradient(90deg,#5b8fd9,#9aa5b1)', line: true, file: 'infra_power_lines_local.geojson', on: true },
  plants: { label: 'Power plants by source', swatch: '#e8a700', file: 'infra_power_plants.geojson', on: true },
  subs: { label: 'Substations by type (zoom in)', swatch: 'var(--infra)', sq: true, file: 'infra_substations.geojson', on: true },
  pipes: { label: 'Pipelines', swatch: 'var(--infra)', line: true, file: 'infra_pipelines.geojson' },
  tel: { label: 'Telecom exchanges & masts', swatch: 'var(--telecom)', file: 'infra_telecom.geojson' },
  osmdc: { label: 'OSM-mapped data center features', swatch: 'var(--osmdc)', file: null },
};
const STYLES = { light: 'https://tiles.openfreemap.org/styles/positron', dark: 'https://tiles.openfreemap.org/styles/dark' };

// ------------------------------------------------------------------ URL state
function readState() {
  const q = new URLSearchParams((location.hash.split('?')[1]) || '');
  const list = (k, d) => (q.has(k) ? q.get(k).split(',').filter(Boolean) : d);
  return {
    view: (location.hash.match(/^#\/(\w+)/) || [])[1] || 'map',
    tiers: list('tiers', ['1', '2', '3', '4', '5']).map(Number),
    status: list('status', STATUSES),
    mw: Number(q.get('mw') || 0),
    co: list('co', []),
    layers: list('layers', Object.keys(LAYERS).filter((k) => LAYERS[k].on)),
    f: q.get('f') || '',
    size: q.get('sz') === 'water' ? 'water' : 'power',
    abq: q.get('abq') === '1',
  };
}
let S = readState();
function writeState() {
  const q = new URLSearchParams();
  if (S.tiers.length !== 5) q.set('tiers', S.tiers.join(','));
  if (S.status.length !== STATUSES.length) q.set('status', S.status.join(','));
  if (S.mw) q.set('mw', S.mw);
  if (S.co.length) q.set('co', S.co.join(','));
  q.set('layers', S.layers.join(','));
  if (S.f) q.set('f', S.f);
  if (S.size === 'water') q.set('sz', 'water');
  if (S.abq) q.set('abq', '1');
  history.replaceState(null, '', `#/${S.view}?${q}`);
}

// ------------------------------------------------------------------ data
let facilities = [];   // plain objects (from GeoJSON first, refreshed from DuckDB)
let counties = null;
let abqLimits = null;   // Census place boundary for the City of Albuquerque
let manifest = null;
let dbReady = false;
const infraCache = {};

async function loadFirstPaint() {
  manifest = await DB.fetchJson('manifest.json').catch(() => null);
  const fc = await DB.fetchJson('facilities.geojson');
  facilities = fc.features.map((f) => ({ ...f.properties, lon: f.geometry.coordinates[0], lat: f.geometry.coordinates[1] }));
  counties = await DB.fetchJson('counties.geojson');
  abqLimits = await DB.fetchJson('abq_city_limits.geojson').catch(() => null);
}

// Filter → ids. With DuckDB ready the predicate runs as SQL (same WHERE the SQL tab can use);
// otherwise the identical predicate runs in JS over the GeoJSON properties.
function whereSQL() {
  const t = S.tiers.length ? S.tiers.join(',') : '-1';
  const st = S.status.map((s) => `'${s.replace(/'/g, "''")}'`).join(',') || "''";
  return `tier IN (${t}) AND status IN (${st})${S.abq ? ' AND in_abq' : ''}`;
}
async function visibleIds() {
  if (dbReady) {
    const { rows } = await DB.query(`SELECT id FROM facilities WHERE ${whereSQL()}`);
    return new Set(rows.map((r) => r.id));
  }
  return new Set(facilities.filter((f) => S.tiers.includes(f.tier) && S.status.includes(f.status) && (!S.abq || f.in_abq)).map((f) => f.id));
}
function caught() {
  const th = S.mw;
  if (!th) return { caught: [], untestable: [] };
  const live = facilities.filter((f) => f.status !== 'Inactive')
    .filter((f) => !(S.co.includes('t3') && f.tier === 3) && !(S.co.includes('t4') && f.tier === 4)
      && !(S.co.includes('t5') && f.tier === 5) && !(S.co.includes('existing') && f.status === 'Operational'))
    .filter((f) => !S.co.includes('gen') || /generation/i.test(f.power_basis || ''));
  const useEst = S.co.includes('est');
  const mwOf = (f) => f.power_mw ?? (useEst ? f.est_mw : null);
  return {
    caught: live.filter((f) => mwOf(f) != null && mwOf(f) >= th).sort((a, b) => mwOf(b) - mwOf(a)),
    untestable: live.filter((f) => mwOf(f) == null && f.tier <= 2),
  };
}

// ------------------------------------------------------------------ map
const theme = () => (document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light');
if (localStorage.getItem('theme') === 'dark' || (!localStorage.getItem('theme') && matchMedia('(prefers-color-scheme: dark)').matches)) {
  document.documentElement.dataset.theme = 'dark';
}
const map = new maplibregl.Map({
  container: 'map', style: STYLES[theme()], center: [-106.1, 34.4], zoom: 5.9,
  attributionControl: false, hash: false,
});
map.addControl(new maplibregl.NavigationControl({ visualizePitch: false }), 'top-right');
map.on('error', (e) => console.warn('[map]', e?.error?.message || e?.error || e));
window.nmdcMap = map;   // handy for debugging in the console
map.addControl(new maplibregl.ScaleControl({ unit: 'imperial' }), 'bottom-right');
map.addControl(new maplibregl.AttributionControl({
  compact: true,
  customAttribution: 'Data: curated inventory (CC BY 4.0) · infrastructure © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors (ODbL), the same data rendered by <a href="https://openinframap.org">OpenInfraMap</a> · counties &amp; Albuquerque city limits: US Census',
}), 'bottom-right');
// compact attribution starts expanded; on phones collapse it so it doesn't cover a third of the map (ⓘ reopens it)
map.once('load', () => { if (matchMedia('(max-width: 760px)').matches) document.querySelector('#map .maplibregl-ctrl-attrib')?.classList.remove('maplibregl-compact-show'); });

// Transmission voltage classes (kV) → color. Warm = higher voltage.
const KV_CLASSES = [[69, '#f6d55c', '69–138 kV'], [161, '#f39c3c', '161–230 kV'], [345, '#e4572e', '345 kV'], [500, '#b33dc6', '500 kV']];
const LOCAL_CLASSES = [['sub-transmission', '#5b8fd9', 'Sub-transmission 25–68 kV'], ['distribution', '#8fa3b8', 'Distribution < 25 kV / minor lines'], ['voltage not tagged', '#b3a6c9', 'Voltage not tagged in OSM']];
const LOCAL_COLOR = ['match', ['get', 'line_class'], ...LOCAL_CLASSES.flatMap(([k, c]) => [k, c]), '#9aa5b1'];
const kvColor = ['step', ['coalesce', ['get', 'voltage_kv'], 69], KV_CLASSES[0][1], 161, KV_CLASSES[1][1], 345, KV_CLASSES[2][1], 500, KV_CLASSES[3][1]];
const kvWidth = ['interpolate', ['linear'], ['coalesce', ['get', 'voltage_kv'], 69], 69, 1.2, 115, 1.8, 230, 2.8, 345, 3.8, 500, 4.8];

// Icon size: square root of power (MW) or water (AF/yr), so icon AREA tracks the quantity.
// Facilities without a published figure get a small fixed icon.
function sizeExpr(mode = S.size) {
  const key = mode === 'water' ? 'water' : 'mw';
  const ramp = mode === 'water'
    ? ['interpolate', ['linear'], ['sqrt', ['get', key]], 0, 0.6, 7.5, 0.95, 15, 1.35, 22, 1.75, 35, 2.4]
    : ['interpolate', ['linear'], ['sqrt', ['get', key]], 0, 0.6, 1, 0.7, 3, 0.85, 10, 1.25, 30, 1.9, 50, 2.4, 84, 3.0];
  const e = ['case', ['<', ['get', key], 0], 0.5, ramp];
  return S.abq ? ['*', 1.7, e] : e;   // city-scale view: enlarge so small sites stay legible
}

function facilityGeoJSON() {
  return { type: 'FeatureCollection', features: facilities.map((f) => ({
    type: 'Feature', geometry: { type: 'Point', coordinates: [f.lon, f.lat] },
    properties: { id: f.id, name: f.name, short_name: f.short_name, tier: f.tier, family: TIERS[f.tier].family,
      status: f.status, mw: f.power_mw ?? f.est_mw ?? -1, est: f.power_mw == null && f.est_mw != null, water: f.water_af ?? -1,
      icon: `dc-${f.tier}-${f.status === 'Operational' ? 's' : 'h'}${f.power_mw == null && f.est_mw != null && S.size !== 'water' ? '-e' : ''}` } })) };
}

function registerIcons() {
  for (const t of [1, 2, 3, 4, 5]) {
    const col = css(`--${TIERS[t].family}`);
    Icons.register(map, `dc-${t}-s`, Icons.dataCenterIcon(t, col, true));
    Icons.register(map, `dc-${t}-h`, Icons.dataCenterIcon(t, col, false));
    Icons.register(map, `dc-${t}-s-e`, Icons.dataCenterIcon(t, col, true, '#ffffff', true));
    Icons.register(map, `dc-${t}-h-e`, Icons.dataCenterIcon(t, col, false, '#ffffff', true));
  }
  for (const k of Object.keys(Icons.PLANT_COLORS)) Icons.register(map, `plant-${k}`, Icons.plantIcon(k));
  const ink = theme() === 'dark' ? '#d0d0d0' : '#3a3a3a';
  for (const k of Object.keys(Icons.SUB_KINDS)) Icons.register(map, `sub-${k}`, Icons.substationIcon(k, ink));
  Icons.register(map, 'tel', Icons.telecomIcon(ink));
}

function prepInfra(key, fc) {
  for (const f of fc.features) {
    if (key === 'plants') f.properties.cat = Icons.plantCategory(f.properties.source);
    if (key === 'subs') f.properties.kind = Icons.substationKind(f.properties);
    if (key === 'tel') f.properties.kind = f.properties.telecom ? 'exchange' : 'mast';   // masts/towers carry no telecom=* tag
  }
  return fc;
}

async function addInfra(key) {
  const spec = LAYERS[key];
  if (!spec.file || map.getSource(`src-${key}`)) return;
  if (!infraCache[key]) {
    try { infraCache[key] = prepInfra(key, await DB.fetchJson(spec.file)); } catch { infraCache[key] = { type: 'FeatureCollection', features: [] }; }
  }
  if (map.getSource(`src-${key}`)) return;
  map.addSource(`src-${key}`, { type: 'geojson', data: infraCache[key] });
  const ink = css('--infra');
  const below = map.getLayer('fac-ring') ? 'fac-ring' : undefined;     // infrastructure always under data centers
  const sym = (id, layout, extra = {}) => map.addLayer({ id, type: 'symbol', source: `src-${key}`,
    layout: { 'icon-allow-overlap': true, 'icon-ignore-placement': true, ...layout }, ...extra }, below);
  if (key === 'lines') {
    map.addLayer({ id: 'lyr-lines-glow', type: 'line', source: 'src-lines', layout: { 'line-cap': 'round' },
      paint: { 'line-color': kvColor, 'line-width': ['*', kvWidth, 3.2], 'line-blur': 4, 'line-opacity': 0.2 } }, below);
    map.addLayer({ id: 'lyr-lines', type: 'line', source: 'src-lines', layout: { 'line-cap': 'round', 'line-join': 'round' },
      paint: { 'line-color': kvColor, 'line-width': kvWidth, 'line-opacity': 0.9 } }, below);
    map.addLayer({ id: 'lyr-lines-flow', type: 'line', source: 'src-lines', layout: { 'line-join': 'round' },
      paint: { 'line-color': theme() === 'dark' ? '#fffbe8' : '#ffffff', 'line-width': ['*', kvWidth, 0.62],
        'line-opacity': 0.95, 'line-dasharray': DASH_SEQ[0] } }, below);
    startFlow();
  } else if (key === 'local') {
    // Sub-transmission and distribution: thin, cool colors so the transmission grid stays dominant.
    // Shown from zoom 7 (sub-transmission) and 9 (distribution), as OpenInfraMap does.
    const localPaint = (w7, w13) => ({ 'line-color': LOCAL_COLOR, 'line-opacity': 0.85,
      'line-width': ['interpolate', ['linear'], ['zoom'], 7, w7, 13, w13] });
    map.addLayer({ id: 'lyr-local-dist', type: 'line', source: 'src-local', minzoom: 9,
      filter: ['==', ['get', 'line_class'], 'distribution'], layout: { 'line-cap': 'round', 'line-join': 'round' },
      paint: localPaint(0.4, 1.3) }, below);
    map.addLayer({ id: 'lyr-local', type: 'line', source: 'src-local', minzoom: 7,
      filter: ['!=', ['get', 'line_class'], 'distribution'], layout: { 'line-cap': 'round', 'line-join': 'round' },
      paint: localPaint(0.9, 2.4) }, below);
  } else if (key === 'pipes') {
    map.addLayer({ id: 'lyr-pipes', type: 'line', source: 'src-pipes', paint: {
      'line-color': ink, 'line-opacity': 0.55, 'line-width': 1.2, 'line-dasharray': [2, 1.5] } }, below);
  } else if (key === 'plants') {
    sym('lyr-plants', { 'icon-image': ['concat', 'plant-', ['get', 'cat']],
      'icon-size': ['case', ['has', 'output_mw'], ['interpolate', ['linear'], ['sqrt', ['get', 'output_mw']], 0, 0.34, 3, 0.42, 10, 0.6, 20, 0.78, 40, 0.95], 0.36],
      'symbol-sort-key': ['-', 0, ['coalesce', ['get', 'output_mw'], 0]] });
  } else if (key === 'subs') {
    sym('lyr-subs', { 'icon-image': ['concat', 'sub-', ['get', 'kind']],
      'icon-size': ['match', ['get', 'kind'], 'transmission', 0.5, 'generation', 0.42, 0.34] },
      { minzoom: 6.2 });
  } else if (key === 'tel') {
    // communication masts/towers: small dots (there are many); exchanges & telecom buildings: antenna icon
    map.addLayer({ id: 'lyr-tel-mast', type: 'circle', source: 'src-tel', filter: ['==', ['get', 'kind'], 'mast'], paint: {
      'circle-radius': ['interpolate', ['linear'], ['zoom'], 5, 1.8, 9, 3.2, 13, 5], 'circle-color': css('--telecom'),
      'circle-opacity': 0.75, 'circle-stroke-color': css('--surface-1'), 'circle-stroke-width': 0.6 } }, below);
    sym('lyr-tel', { 'icon-image': 'tel', 'icon-size': ['interpolate', ['linear'], ['zoom'], 5, 0.36, 10, 0.55] },
      { filter: ['==', ['get', 'kind'], 'exchange'] });
  }
}

// Animated flow: cycling the dash pattern moves dashes along each line's drawing direction.
// build_lake.py orients every line from the generation end toward the load end.
const DASH_SEQ = [[0, 4, 3], [0.5, 4, 2.5], [1, 4, 2], [1.5, 4, 1.5], [2, 4, 1], [2.5, 4, 0.5], [3, 4, 0],
  [0, 0.5, 3, 3.5], [0, 1, 3, 3], [0, 1.5, 3, 2.5], [0, 2, 3, 2], [0, 2.5, 3, 1.5], [0, 3, 3, 1], [0, 3.5, 3, 0.5]];
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
let flowStep = 0, flowLast = 0, flowRunning = false;
function startFlow() {
  if (reduceMotion || flowRunning) return;
  flowRunning = true;
  const tick = (t) => {
    if (!map.getLayer('lyr-lines-flow')) { flowRunning = false; return; }
    if (t - flowLast > 70 && S.layers.includes('lines') && S.view === 'map') {
      flowStep = (flowStep + 1) % DASH_SEQ.length;
      map.setPaintProperty('lyr-lines-flow', 'line-dasharray', DASH_SEQ[flowStep]);
      flowLast = t;
    }
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

function addLayers() {
  if (map.getSource('fac')) return;           // idempotent: style.load and boot can both call this
  registerIcons();
  map.addSource('counties', { type: 'geojson', data: counties });
  map.addLayer({ id: 'cty-fill', type: 'fill', source: 'counties', paint: {
    'fill-color': css('--policy'),
    'fill-opacity': ['match', ['get', 'measure_status'], 'Adopted moratorium', 0.28, 'Adopted (conditions, not moratorium)', 0.12, 'Pending', 0.12, 0] } });
  map.addLayer({ id: 'cty-line', type: 'line', source: 'counties', paint: { 'line-color': css('--text-secondary'), 'line-width': 0.5, 'line-opacity': 0.6 } });
  if (abqLimits) {
    map.addSource('abq', { type: 'geojson', data: abqLimits });
    map.addSource('abq-mask', { type: 'geojson', data: abqMask() });
    map.addLayer({ id: 'abq-mask', type: 'fill', source: 'abq-mask', paint: {
      'fill-color': theme() === 'dark' ? '#000000' : '#1b1b2a', 'fill-opacity': 0.32 } });
    map.addLayer({ id: 'abq-fill', type: 'fill', source: 'abq', paint: { 'fill-color': css('--policy'), 'fill-opacity': 0.1 } });
    map.addLayer({ id: 'abq-halo', type: 'line', source: 'abq', paint: {
      'line-color': css('--policy'), 'line-width': ['interpolate', ['linear'], ['zoom'], 6, 4, 11, 9], 'line-opacity': 0.18, 'line-blur': 2 } });
    map.addLayer({ id: 'abq-line', type: 'line', source: 'abq', paint: {
      'line-color': css('--policy'), 'line-width': ['interpolate', ['linear'], ['zoom'], 6, 1.2, 11, 2.6], 'line-dasharray': [3, 1.5] } });
    map.addSource('abq-pt', { type: 'geojson', data: { type: 'Feature', properties: abqLimits.features[0].properties,
      geometry: { type: 'Point', coordinates: abqLimits.label_point || [(abqLimits.bbox[0] + abqLimits.bbox[2]) / 2, (abqLimits.bbox[1] + abqLimits.bbox[3]) / 2] } } });
    map.addLayer({ id: 'abq-label', type: 'symbol', source: 'abq-pt', minzoom: 7.5, layout: {
      'text-field': ['concat', 'City of Albuquerque\n', ['get', 'measure']], 'text-font': ['Noto Sans Bold'],
      'text-size': 12, 'symbol-placement': 'point', 'text-allow-overlap': false },
      paint: { 'text-color': css('--policy'), 'text-halo-color': css('--surface-1'), 'text-halo-width': 1.6 } });
  }
  map.addSource('fac', { type: 'geojson', data: facilityGeoJSON() });
  map.addLayer({ id: 'fac-ring', type: 'circle', source: 'fac', filter: ['in', ['get', 'id'], ['literal', []]], paint: {
    'circle-radius': ['+', ['*', sizeExpr(), 15], 5], 'circle-color': 'transparent',
    'circle-stroke-color': css('--text-primary'), 'circle-stroke-width': 2.5 } });
  map.addLayer({ id: 'fac', type: 'symbol', source: 'fac', layout: {
    'icon-image': ['get', 'icon'], 'icon-size': sizeExpr(), 'icon-allow-overlap': true, 'icon-ignore-placement': true,
    'symbol-sort-key': ['-', 0, ['max', ['get', 'mw'], ['get', 'water']]] } });
  map.addLayer({ id: 'fac-label', type: 'symbol', source: 'fac', minzoom: 6.5, layout: {
    'text-field': ['get', 'short_name'], 'text-size': 11, 'text-offset': [0, 1.6], 'text-anchor': 'top',
    'text-font': ['Noto Sans Regular'], 'text-optional': true },
    paint: { 'text-color': css('--text-primary'), 'text-halo-color': css('--surface-1'), 'text-halo-width': 1.4 } });
  // OSM-mapped data-center features sit on top: most mark the same buildings as inventory facilities
  map.addSource('osmdc', { type: 'geojson', data: DB.DATA_BASE + 'osm_datacenters.geojson' });
  map.addLayer({ id: 'lyr-osmdc', type: 'circle', source: 'osmdc', paint: {
    'circle-radius': ['interpolate', ['linear'], ['zoom'], 5, 4, 10, 7], 'circle-color': css('--osmdc'), 'circle-opacity': 0.9,
    'circle-stroke-color': css('--surface-1'), 'circle-stroke-width': 1.5 } });
  map.addLayer({ id: 'lyr-osmdc-label', type: 'symbol', source: 'osmdc', minzoom: 9, layout: {
    'text-field': ['coalesce', ['get', 'name'], 'Data center (OSM)'], 'text-size': 10.5, 'text-offset': [0, 1.1], 'text-anchor': 'top',
    'text-font': ['Noto Sans Italic'], 'text-optional': true },
    paint: { 'text-color': css('--text-secondary'), 'text-halo-color': css('--surface-1'), 'text-halo-width': 1.3 } });
  for (const k of S.layers) if (LAYERS[k]?.file) addInfra(k).then(applyVisibility);
  applyVisibility();
  refresh();
}

function applySize() {
  if (!map.getLayer('fac')) return;
  map.setLayoutProperty('fac', 'icon-size', sizeExpr());
  map.setPaintProperty('fac-ring', 'circle-radius', ['+', ['*', sizeExpr(), 15], 5]);
}

function applyVisibility() {
  const vis = (on) => (on ? 'visible' : 'none');
  const set = (id, on) => map.getLayer(id) && map.setLayoutProperty(id, 'visibility', vis(on));
  for (const id of ['fac', 'fac-ring', 'fac-label']) set(id, S.layers.includes('fac'));
  set('cty-fill', S.layers.includes('cty'));
  for (const id of ['abq-fill', 'abq-halo', 'abq-line', 'abq-label']) set(id, S.layers.includes('abq') || S.abq);
  set('abq-mask', S.abq);
  for (const id of ['lyr-osmdc', 'lyr-osmdc-label']) set(id, S.layers.includes('osmdc'));
  set('lyr-tel-mast', S.layers.includes('tel'));
  for (const id of ['lyr-lines', 'lyr-lines-glow', 'lyr-lines-flow']) set(id, S.layers.includes('lines'));
  for (const id of ['lyr-local', 'lyr-local-dist']) set(id, S.layers.includes('local'));
  for (const k of ['subs', 'plants', 'pipes', 'tel']) set(`lyr-${k}`, S.layers.includes(k));
}

// Data must be loaded before layers are added. Whichever finishes last (basemap style or
// data) triggers addLayers; after a theme switch, style.load re-adds everything.
let dataReady;
map.on('style.load', () => { if (dataReady) dataReady.then(addLayers).catch(() => {}); });

async function refresh() {
  if (!map.getLayer('fac')) return;
  const ids = await visibleIds();
  map.setFilter('fac', ['in', ['get', 'id'], ['literal', [...ids]]]);
  map.setFilter('fac-label', ['in', ['get', 'id'], ['literal', [...ids]]]);
  const c = caught();
  map.setFilter('fac-ring', ['in', ['get', 'id'], ['literal', c.caught.filter((f) => ids.has(f.id)).map((f) => f.id)]]);
  renderThreshold(c);
  renderLegend();
  renderInView(ids);
  renderAbqSummary(ids);
  writeState();
}

// ------------------------------------------------------------------ interactions
const hover = new maplibregl.Popup({ closeButton: false, closeOnClick: false, offset: 14 });
function fmtMW(v) { return v == null || v < 0 ? 'MW not published' : `${v >= 10 ? Math.round(v).toLocaleString() : v} MW`; }
function fmtAF(v) { return v == null || v < 0 ? 'water not published' : `${Math.round(v).toLocaleString()} AF/yr (${(v * 325851 / 1e6).toFixed(0)} M gal)`; }
map.on('mousemove', 'fac', (e) => {
  map.getCanvas().style.cursor = 'pointer';
  const p = e.features[0].properties;
  hover.setLngLat(e.lngLat).setHTML(`<strong>${esc(p.name)}</strong><br>Tier ${p.tier} · ${esc(p.status)}<br>⚡ ${p.est ? `≈${fmtMW(p.mw)} <small>(best-guess estimate; none published)</small>` : fmtMW(p.mw)}<br>💧 ${fmtAF(p.water)}`).addTo(map);
});
map.on('mouseleave', 'fac', () => { map.getCanvas().style.cursor = ''; hover.remove(); });
map.on('click', 'fac', (e) => showDetails(e.features[0].properties.id));
const INFRA_TITLES = { plants: 'Power plant', subs: 'Substation', lines: 'Transmission line', local: 'Power line (local)', pipes: 'Pipeline', tel: 'Telecom', osmdc: 'OSM data center feature' };
for (const [k, lid] of [['plants'], ['subs'], ['tel'], ['tel', 'lyr-tel-mast'], ['lines'], ['local'], ['local', 'lyr-local-dist'], ['pipes'], ['osmdc']].map(([k, l]) => [k, l || `lyr-${k}`])) {
  map.on('click', lid, (e) => {
    if (map.queryRenderedFeatures(e.point, { layers: ['fac'].filter((l) => map.getLayer(l)) }).length) return;
    const p = e.features[0].properties;
    const keys = ['name', 'operator', 'source', 'output_mw', 'method', 'voltage', 'voltage_kv', 'line_class', 'power', 'max_kv', 'circuits', 'substation', 'kind', 'flow_basis', 'gen_km', 'substance', 'length_km', 'telecom', 'man_made', 'tower_type', 'start_date', 'osm_id'];
    const rows = keys.filter((x) => p[x] != null && p[x] !== '').map((x) => `<tr><td>${esc(x)}</td><td>${esc(p[x])}</td></tr>`).join('');
    const note = (k === 'lines' || k === 'local') ? '<br><small>Flow direction is inferred (away from mapped generation), not measured.</small>' : '';
    new maplibregl.Popup({ offset: 8 }).setLngLat(e.lngLat)
      .setHTML(`<strong>${esc(INFRA_TITLES[k])}</strong><table>${rows}</table><small>© OpenStreetMap contributors</small>${note}`).addTo(map);
  });
  map.on('mouseenter', lid, () => { map.getCanvas().style.cursor = 'pointer'; });
  map.on('mouseleave', lid, () => { map.getCanvas().style.cursor = ''; });
}
map.on('click', 'cty-fill', (e) => {
  if (map.queryRenderedFeatures(e.point, { layers: ['fac', 'lyr-plants', 'lyr-subs', 'lyr-lines'].filter((l) => map.getLayer(l)) }).length) return;
  const p = e.features[0].properties;
  new maplibregl.Popup({ offset: 6 }).setLngLat(e.lngLat).setHTML(
    `<strong>${esc(p.county)} County</strong><br>${esc(p.measure_status)}${p.threshold && p.threshold !== 'null' ? `<br>Threshold: ${esc(p.threshold)}` : ''}${p.duration && p.duration !== 'null' ? `<br>Duration: ${esc(p.duration)}` : ''}${p.adopted && p.adopted !== 'null' ? `<br>Date: ${esc(p.adopted)}` : ''}`).addTo(map);
});

function showDetails(id) {
  const f = facilities.find((x) => x.id === id);
  if (!f) return;
  S.f = id; writeState();
  const color = css(`--${TIERS[f.tier].family}`);
  const src = (f.source_urls || '').split(';').map((u) => u.trim()).filter(Boolean)
    .map((u, i) => `<a href="${esc(u)}" target="_blank" rel="noopener">[${i + 1}] ${esc(new URL(u).hostname.replace('www.', ''))}</a>`).join('<br>');
  const el = $('#details');
  el.innerHTML = `<button class="close" aria-label="Close">✕</button>
    <h2>${esc(f.name)}</h2>
    <span class="badge" style="background:${color}">Tier ${f.tier}: ${esc(TIERS[f.tier].label)}</span>
    <dl>
      <dt>Operator</dt><dd>${esc(f.operator)}</dd>
      <dt>Location</dt><dd>${esc(f.city)}, ${esc(f.county)} County</dd>
      <dt>Status</dt><dd>${esc(f.status)}</dd>
      ${f.in_abq ? `<dt>Albuquerque</dt><dd>${f.tier === 5 ? "Inside city limits; may fall within R-26-91 depending on its accessory-use and government-IT provisions." : "Inside city limits, so within R-26-91's scope if adopted."} ${abqEffect(f)}</dd>` : ''}
      <dt>Power</dt><dd>${f.power_mw != null ? `${fmtMW(f.power_mw)}<br><small>${esc(f.power_basis)}</small>` : 'not published'}</dd>
      ${f.power_mw == null && f.est_mw != null ? `<dt>Estimate</dt><dd><b>≈${fmtMW(f.est_mw)}</b> (range ${fmtMW(f.est_low)}–${fmtMW(f.est_high)}; ${esc(f.est_confidence)} confidence)<br>
        <small>${esc(f.est_basis)}</small><br><small>${(f.est_sources || '').split(';').map((u) => u.trim()).filter(Boolean)
          .map((u, i) => `<a href="${esc(u)}" target="_blank" rel="noopener">[e${i + 1}] ${esc(new URL(u).hostname.replace('www.', ''))}</a>`).join(' ')}</small>
        <br><small><em>A best guess for map display, not a disclosed figure. The report's threshold tables use published figures only.</em></small></dd>` : ''}
      ${f.sqft ? `<dt>Floor area</dt><dd>${Number(f.sqft).toLocaleString()} sq ft</dd>` : ''}
      <dt>Why this tier</dt><dd>${esc(f.tier_rationale)}</dd>
      ${f.notes ? `<dt>Notes</dt><dd>${esc(f.notes)}</dd>` : ''}
      <dt>Sources</dt><dd>${src}</dd>
    </dl>`;
  el.hidden = false;
  el.querySelector('.close').onclick = () => { el.hidden = true; S.f = ''; writeState(); };
}

// ------------------------------------------------------------------ Albuquerque focus
// A world-sized polygon with the city limits cut out: dims everything outside Albuquerque.
function abqMask() {
  const holes = [];
  for (const f of abqLimits.features) {
    const g = f.geometry;
    const polys = g.type === 'Polygon' ? [g.coordinates] : g.coordinates;
    for (const p of polys) holes.push(p[0]);
  }
  return { type: 'Feature', geometry: { type: 'Polygon',
    coordinates: [[[-180, -85], [180, -85], [180, 85], [-180, 85], [-180, -85]], ...holes] } };
}
// How the draft resolution would treat a facility; see REPORT.md section 6.
function abqEffect(f) {
  if (f.status === 'Operational') return 'As an existing operating use it could continue, but not expand or be materially modified, until 1 Jan 2028 (§2(C)(5)).';
  if (f.status === 'Planned' || f.status === 'Under construction') return 'Not yet operating: could proceed only with vested rights (§2(C)(6)).';
  return 'No new approvals or permits until 1 Jan 2028 (§2(A)).';
}
function setAbqFocus(on, animate = true) {
  S.abq = on;
  document.body.classList.toggle('abq-focus', on);
  $('#abq-btn')?.setAttribute('aria-pressed', String(on));
  const sw = $('#abq-switch'); if (sw) sw.checked = on;
  const opts = { padding: { top: 40, bottom: 40, left: 40, right: 40 }, duration: animate ? 1600 : 0, essential: true };
  if (on && abqLimits?.bbox) map.fitBounds([[abqLimits.bbox[0], abqLimits.bbox[1]], [abqLimits.bbox[2], abqLimits.bbox[3]]], opts);
  else if (!on && animate) map.flyTo({ center: [-106.1, 34.4], zoom: 5.9, duration: opts.duration });
  applyVisibility();
  applySize();
  refresh();
}
function renderAbqSummary(ids) {
  const el = $('#abq-summary'); if (!el) return;
  if (!S.abq) { el.innerHTML = ''; return; }
  const list = facilities.filter((f) => f.in_abq && ids.has(f.id)).sort((a, z) => a.tier - z.tier || (z.power_mw ?? -1) - (a.power_mw ?? -1));
  const pub = list.filter((f) => f.power_mw != null);
  const mw = pub.reduce((s, f) => s + f.power_mw, 0);
  const byTier = Object.keys(TIERS).map((t) => [t, list.filter((f) => f.tier === +t)]).filter(([, l]) => l.length);
  el.innerHTML = `<p><b>${list.length}</b> inventory facilities inside the city's ${abqLimits?.features[0].properties.land_sq_mi ?? ''} sq mi.
      Published power: <b>${mw.toLocaleString(undefined, { maximumFractionDigits: 1 })} MW</b> across ${pub.length} of them; the rest publish no figure.</p>
    ${(() => { const op = pub.filter((f) => f.status === 'Operational').reduce((x, f) => x + f.power_mw, 0);
      return op ? `<p>Operating capacity ${op.toLocaleString(undefined, { maximumFractionDigits: 1 })} MW (sum of published figures of different kinds; likely overstates load) → illustratively <b>${Math.round(op * 8.76 * 0.5)}–${Math.round(op * 8.76 * 0.7)} GWh/yr</b> at 50–70% average load (≈${(op * 8.76 * 0.6 / 30296 * 100).toFixed(1)}% of NM retail sales). Metered use is not published.</p>` : ''; })()}
    ${byTier.map(([t, l]) => `<div class="abq-tier"><span class="swatch" style="background:var(--${TIERS[t].family})"></span><b>T${t}</b> ${esc(TIERS[t].label)}
      <ul>${l.map((f) => `<li><a href="#" data-goto="${f.id}">${esc(f.short_name)}</a> · ${f.power_mw != null ? fmtMW(f.power_mw) : '<small>MW n/p</small>'}${f.status !== 'Operational' ? ` <small>(${esc(f.status.toLowerCase())})</small>` : ''}</li>`).join('')}</ul></div>`).join('')}
    <p class="hint">R-26-91 has no MW threshold: the commercial and telecom facilities above fall within its definition; university, hospital and government rooms may be excluded as accessory uses or government IT. Operating sites may continue without expanding; Sandia (Kirtland AFB) is outside the city limits. <a href="../#6-albuquerque-specifically">Read the analysis ↗</a></p>`;
}

// ------------------------------------------------------------------ sidebar
function renderControls() {
  $('#layer-toggles').innerHTML = Object.entries(LAYERS).map(([k, v]) =>
    `<label><input type="checkbox" data-layer="${k}" ${S.layers.includes(k) ? 'checked' : ''}>
      <span class="swatch ${v.sq ? 'sq' : ''} ${v.line ? 'line' : ''}" style="background:${v.swatch}"></span>${esc(v.label)}</label>`).join('');
  $('#size-toggle').innerHTML = [['power', '⚡ Power (MW)'], ['water', '💧 Water (AF/yr)']].map(([k, l]) =>
    `<label><input type="radio" name="size" data-size="${k}" ${S.size === k ? 'checked' : ''}>${l}</label>`).join('');
  $('#tier-filters').innerHTML = Object.entries(TIERS).map(([t, v]) =>
    `<label title="${esc(v.label)}"><input type="checkbox" data-tier="${t}" ${S.tiers.includes(+t) ? 'checked' : ''}>
      <span class="swatch" style="background:var(--${v.family})"></span>T${t}</label>`).join('');
  $('#status-filters').innerHTML = STATUSES.map((s) =>
    `<label><input type="checkbox" data-status="${s}" ${S.status.includes(s) ? 'checked' : ''}>${s}</label>`).join('');
  $('#carveouts').innerHTML = Object.entries(CARVEOUTS).map(([k, v]) =>
    `<label><input type="checkbox" data-co="${k}" ${S.co.includes(k) ? 'checked' : ''}>${esc(v)}</label>`).join('');
  $('#mw-presets').innerHTML = [['Santa Fe Co. 1 MW', 1], ['HB 93 / Maine 20 MW', 20], ['Texas 75 MW', 75], ['Georgia 100 MW', 100]]
    .map(([l, v]) => `<button data-mw="${v}">${l}</button>`).join('');
  const idx = Math.max(0, MW_STEPS.indexOf(S.mw));
  $('#mw').value = idx; $('#mw-val').textContent = S.mw ? `≥ ${S.mw} MW` : 'off';
}
document.addEventListener('change', async (e) => {
  const t = e.target;
  if (t.dataset.layer) {
    const k = t.dataset.layer;
    S.layers = t.checked ? [...new Set([...S.layers, k])] : S.layers.filter((x) => x !== k);
    if (t.checked && LAYERS[k].file) await addInfra(k);
    applyVisibility(); writeState(); renderLegend();
  } else if (t.dataset.size) {
    S.size = t.dataset.size; map.getSource('fac')?.setData(facilityGeoJSON()); applySize(); renderLegend(); writeState();
  } else if (t.dataset.tier) {
    S.tiers = [...document.querySelectorAll('[data-tier]:checked')].map((x) => +x.dataset.tier); refresh();
  } else if (t.dataset.status) {
    S.status = [...document.querySelectorAll('[data-status]:checked')].map((x) => x.dataset.status); refresh();
  } else if (t.dataset.co) {
    S.co = [...document.querySelectorAll('[data-co]:checked')].map((x) => x.dataset.co); refresh();
  }
});
$('#abq-switch').addEventListener('change', (e) => setAbqFocus(e.target.checked));
$('#abq-btn').addEventListener('click', () => setAbqFocus(!S.abq));
$('#mw').addEventListener('input', (e) => {
  S.mw = MW_STEPS[+e.target.value]; $('#mw-val').textContent = S.mw ? `≥ ${S.mw} MW` : 'off'; refresh();
});
$('#mw-presets').addEventListener('click', (e) => {
  const v = e.target.dataset.mw; if (!v) return;
  S.mw = +v; renderControls(); refresh();
});

function renderThreshold(c) {
  const el = $('#threshold-result');
  if (!S.mw) { el.innerHTML = ''; return; }
  const pub = c.caught.filter((f) => f.tier >= 4).length;
  const li = (f) => `<li><a href="#" data-goto="${f.id}">${esc(f.short_name)}</a> · ${f.power_mw != null ? fmtMW(f.power_mw) : `≈${fmtMW(f.est_mw)} <small>(estimate)</small>`}${f.status !== 'Operational' ? ` <small>(${esc(f.status.toLowerCase())})</small>` : ''}</li>`;
  el.innerHTML = `<b>${c.caught.length}</b> facilities caught at ≥ ${S.mw} MW${pub ? `, including <b>${pub}</b> public-mission (T4–T5)` : ''}.
    <ul>${c.caught.map(li).join('')}</ul>
    ${c.untestable.length ? `<b>${c.untestable.length}</b> private facilities can't be tested (no published MW): ${c.untestable.map((f) => `<a href="#" data-goto="${f.id}">${esc(f.short_name)}</a>`).join(', ')}.` : ''}`;
}
document.addEventListener('click', (e) => {
  const id = e.target.dataset?.goto; if (!id) return;
  e.preventDefault(); flyTo(id);
});
const isPhone = () => matchMedia('(max-width: 760px)').matches;
function setSidebar(open) {
  $('#sidebar').classList.toggle('collapsed', !open);
  $('#sidebar-toggle').setAttribute('aria-expanded', String(open));
  setTimeout(() => map.resize(), 0);
}
function flyTo(id) {
  const f = facilities.find((x) => x.id === id); if (!f) return;
  setView('map');
  if (isPhone()) setSidebar(false);   // on phones the panel covers the map: get out of the way
  map.flyTo({ center: [f.lon, f.lat], zoom: Math.max(map.getZoom(), 9) });
  showDetails(id);
}

function renderInView(ids) {
  if (!map.getLayer('fac')) return;
  const b = map.getBounds();
  const list = facilities.filter((f) => ids.has(f.id) && b.contains([f.lon, f.lat]))
    .sort((a, z) => (z.power_mw ?? z.est_mw ?? -1) - (a.power_mw ?? a.est_mw ?? -1));
  $('#inview-count').textContent = list.length;
  $('#inview').innerHTML = list.map((f) => `<div data-goto="${f.id}"><span class="swatch" style="background:var(--${TIERS[f.tier].family})"></span>
    ${esc(f.short_name)}<span class="mw">${f.power_mw != null ? fmtMW(f.power_mw) : f.est_mw != null ? `≈${fmtMW(f.est_mw)}` : '—'}</span></div>`).join('');
}
map.on('moveend', async () => renderInView(await visibleIds()));

const iconURL = {};
let legendOpen = innerHeight > 1000 && innerWidth > 1300;   // collapsed by default so it doesn't cover the map
document.addEventListener('toggle', (e) => { if (e.target.closest?.('#legend')) legendOpen = e.target.open; }, true);
function legendIcon(id, cnv) { if (!iconURL[id]) iconURL[id] = cnv.toDataURL(); return `<img src="${iconURL[id]}" alt="" width="18" height="18">`; }
function renderLegend() {
  const ink = theme() === 'dark' ? '#d0d0d0' : '#3a3a3a';
  const dc = Object.entries(TIERS).map(([t, v]) =>
    `<div class="row">${legendIcon(`dc${t}${theme()}`, Icons.dataCenterIcon(+t, css(`--${v.family}`), true))}T${t} ${esc(v.label)}</div>`).join('');
  const sizeNote = S.size === 'water'
    ? 'Icon area ∝ water use (AF/yr). Smallest icons: water not published.'
    : 'Icon area ∝ power (MW): published figure, or a best-guess estimate (≈ badge) where none is published. Smallest icons: no figure or estimate.';
  const kv = KV_CLASSES.map(([, c, l]) => `<div class="row"><span class="swatch line" style="background:${c};height:4px"></span>${l}</div>`).join('');
  const plantsPresent = new Set((infraCache.plants?.features || []).map((f) => f.properties.cat));
  const plants = Object.keys(Icons.PLANT_COLORS).filter((k) => plantsPresent.has(k))
    .map((k) => `<div class="row">${legendIcon(`p${k}`, Icons.plantIcon(k))}${Icons.PLANT_LABELS[k]}</div>`).join('');
  const subs = Object.entries(Icons.SUB_KINDS)
    .map(([k, l]) => `<div class="row">${legendIcon(`s${k}${theme()}`, Icons.substationIcon(k, ink))}${l}</div>`).join('');
  $('#legend').innerHTML = `<details ${legendOpen ? 'open' : ''}><summary>Legend</summary>
    ${S.layers.includes('fac') ? `<h4>Data centers</h4>${dc}
      <div class="row">${legendIcon(`dch${theme()}`, Icons.dataCenterIcon(1, css('--hyperscale'), false))}Dashed outline = not yet operating</div>
      ${S.size !== 'water' ? `<div class="row">${legendIcon(`dce${theme()}`, Icons.dataCenterIcon(1, css('--hyperscale'), true, '#ffffff', true))}≈ badge = sized by estimate (no published MW)</div>` : ''}
      <div class="hint">${sizeNote}</div>
      ${S.mw ? '<div class="row"><span class="swatch" style="background:transparent;border:2.5px solid var(--text-primary)"></span>Caught by threshold</div>' : ''}` : ''}
    ${S.layers.includes('local') ? `<h4>Local power lines (zoom in)</h4>${LOCAL_CLASSES.map(([, c, l]) => `<div class="row"><span class="swatch line" style="background:${c};height:3px"></span>${l}</div>`).join('')}
      <div class="hint">From OpenStreetMap, the same data OpenInfraMap renders; coverage of distribution lines is incomplete.</div>` : ''}
    ${S.layers.includes('lines') ? `<h4>Transmission</h4>${kv}
      <div class="hint">Moving dashes show the <em>inferred</em> direction from generation toward load (not metered flow).</div>` : ''}
    ${S.layers.includes('plants') && plants ? `<h4>Power plants (size ∝ output)</h4><div class="grid2">${plants}</div>` : ''}
    ${S.layers.includes('subs') ? `<h4>Substations</h4>${subs}` : ''}
    ${S.layers.includes('tel') ? `<h4>Telecom (OpenStreetMap)</h4>
      <div class="row">${legendIcon(`tel${theme()}`, Icons.telecomIcon(css('--infra')))}Exchange / telecom building</div>
      <div class="row"><span class="swatch" style="background:var(--telecom);width:8px;height:8px"></span>Communication mast or tower</div>` : ''}
    ${S.layers.includes('osmdc') ? `<h4>OSM data-center features</h4>
      <div class="row"><span class="swatch" style="background:var(--osmdc)"></span>Mapped as a data center in OSM (may not be in the inventory)</div>` : ''}
    ${S.layers.includes('cty') ? `<h4>Local measures</h4>
      <div class="row"><span class="swatch sq" style="background:var(--policy);opacity:.6"></span>County moratorium adopted</div>
      <div class="row"><span class="swatch sq" style="background:var(--policy);opacity:.3"></span>Conditions / pending (Bernalillo, ABQ)</div>` : ''}
  </details>`;
}

// ------------------------------------------------------------------ search
const qEl = $('#q'); const qRes = $('#q-results');
qEl.addEventListener('input', () => {
  const s = qEl.value.trim().toLowerCase();
  if (!s) { qRes.classList.remove('open'); return; }
  const hits = facilities.filter((f) => [f.name, f.operator, f.city, f.county].join(' ').toLowerCase().includes(s)).slice(0, 12);
  qRes.innerHTML = hits.map((f) => `<div data-goto="${f.id}" role="option">${esc(f.name)}<br><small>${esc(f.operator)} · ${esc(f.city)}</small></div>`).join('') || '<div><small>No matches</small></div>';
  qRes.classList.add('open');
});
qRes.addEventListener('click', () => { qRes.classList.remove('open'); qEl.value = ''; });
qEl.addEventListener('keydown', (e) => { if (e.key === 'Escape') { qRes.classList.remove('open'); qEl.blur(); } });

// ------------------------------------------------------------------ views
function setView(v) {
  S.view = v;
  document.querySelectorAll('.view').forEach((el) => el.classList.toggle('active', el.id === `view-${v}`));
  document.querySelectorAll('.tabs a[data-view]').forEach((a) => a.classList.toggle('active', a.dataset.view === v));
  if (v === 'map') setTimeout(() => map.resize(), 0);
  if (v === 'data') renderData();
  writeState();
}
document.querySelectorAll('.tabs a[data-view]').forEach((a) => a.addEventListener('click', (e) => { e.preventDefault(); setView(a.dataset.view); }));
$('#sidebar-toggle').onclick = () => setSidebar($('#sidebar').classList.contains('collapsed'));
if (isPhone()) setSidebar(false);   // phones open on the map; ☰ opens the panel
$('#theme-toggle').onclick = () => {
  const next = theme() === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme = next; localStorage.setItem('theme', next);
  map.setStyle(STYLES[next], { diff: false });
  renderLegend();   // 'style.load' re-adds every data layer with the new palette
};

// ------------------------------------------------------------------ SQL tab
const STARTERS = [
  ['Tier summary', `SELECT tier, tier_label, count(*) AS facilities,\n       count(power_mw) AS with_published_mw,\n       round(sum(power_mw) FILTER (WHERE status <> 'Inactive'), 1) AS published_mw\nFROM facilities GROUP BY ALL ORDER BY tier;`],
  ['Threshold matrix', `SELECT t.mw, t.label, t.precedent,\n       count(f.id) AS caught,\n       string_agg(f.short_name, ', ' ORDER BY f.power_mw DESC) AS facilities\nFROM thresholds t\nLEFT JOIN facilities f ON f.power_mw >= t.mw AND f.status <> 'Inactive'\nGROUP BY ALL ORDER BY t.mw;`],
  ['Facilities ≥ 100 MW', `SELECT name, operator, county, status, power_mw, power_basis\nFROM facilities WHERE power_mw >= 100 ORDER BY power_mw DESC;`],
  ['Local measures', `SELECT jurisdiction, status, adopted, duration, threshold\nFROM local_measures ORDER BY adopted NULLS LAST;`],
  ['Water in context', `SELECT user_name, category, acre_feet,\n       round(acre_feet * 325851 / 1e6, 1) AS million_gallons,\n       round(acre_feet / 4.2) AS alfalfa_acres_equiv\nFROM water_comparison ORDER BY acre_feet DESC;`],
  ['Substations near facilities', `-- nearest OSM substation to each Tier 1 facility (haversine, km)\nSELECT f.short_name, s.name AS substation, s.voltage,\n       round(2*6371*asin(sqrt(pow(sin(radians(s.lat-f.lat)/2),2) +\n         cos(radians(f.lat))*cos(radians(s.lat))*pow(sin(radians(s.lon-f.lon)/2),2))), 1) AS km\nFROM facilities f, infra_substations s\nWHERE f.tier = 1\nQUALIFY row_number() OVER (PARTITION BY f.id ORDER BY km) = 1\nORDER BY km;`],
  ['Power plants by source', `-- OSM output tags are volunteer-mapped and may include planned or nameplate capacity;\n-- use EIA-860 for official figures.\nSELECT coalesce(source, 'unknown') AS source, count(*) AS plants,\n       round(sum(output_mw)) AS mapped_mw\nFROM infra_power_plants GROUP BY ALL ORDER BY mapped_mw DESC NULLS LAST;`],
];
$('#starters').innerHTML = STARTERS.map(([l], i) => `<button data-starter="${i}">${esc(l)}</button>`).join('');
$('#starters').onclick = (e) => { const i = e.target.dataset.starter; if (i == null) return; $('#sql').value = STARTERS[i][1]; runSQL(); };
$('#sql').value = STARTERS[0][1];
let lastResult = null;
async function runSQL() {
  const msg = $('#sql-msg');
  await DB.ready;
  if (!dbReady) { msg.textContent = 'DuckDB-Wasm could not start in this browser.'; return; }
  msg.textContent = 'Running…';
  const t0 = performance.now();
  try {
    const r = await DB.query($('#sql').value);
    lastResult = r;
    const shown = r.rows.slice(0, 500);
    $('#sql-out').innerHTML = `<table><thead><tr>${r.cols.map((c) => `<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${
      shown.map((row) => `<tr>${r.cols.map((c) => `<td class="${typeof row[c] === 'number' ? 'num' : ''}">${esc(row[c])}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
    msg.textContent = `${r.rows.length} rows · ${Math.round(performance.now() - t0)} ms${r.rows.length > 500 ? ' (showing 500)' : ''}`;
    $('#csv').disabled = false;
  } catch (err) { msg.textContent = String(err.message || err); $('#csv').disabled = true; }
}
$('#run').onclick = runSQL;
$('#sql').addEventListener('keydown', (e) => { if ((e.metaKey || e.ctrlKey) && e.key === 'Enter') runSQL(); });
$('#csv').onclick = () => {
  if (!lastResult) return;
  const q = (v) => (v == null ? '' : /[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : String(v));
  const csv = [lastResult.cols.join(','), ...lastResult.rows.map((r) => lastResult.cols.map((c) => q(r[c])).join(','))].join('\n');
  const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(new Blob([csv], { type: 'text/csv' })), download: 'query.csv' });
  a.click(); URL.revokeObjectURL(a.href);
};

// ------------------------------------------------------------------ Data tab
function renderData() {
  const base = DB.DATA_BASE; const cy = DB.CYVERSE_BASE;
  const rows = (manifest?.tables || []).map((t) => `<tr><td><code>${esc(t.table)}</code></td><td class="num">${t.rows}</td>
    <td><a href="${base}${t.file}">GitHub Pages</a> · <a href="${cy}${t.file}">CyVerse</a></td></tr>`).join('');
  $('#data-pane').innerHTML = `<h2>Data &amp; database</h2>
    <p>The store of record is a <a href="https://ducklake.select" target="_blank" rel="noopener">DuckLake</a> (DuckDB) built by
    <code>scripts/build_lake.py</code>. Every table is exported to Parquet and to one DuckDB file. The same files are published to the
    <a href="https://data.cyverse.org/dav-anon/iplant/home/tswetnam/nm-data-centers/" target="_blank" rel="noopener">CyVerse Data Store</a> as a MESA project, and served here from GitHub Pages.</p>
    <table><thead><tr><th>Table</th><th>Rows</th><th>Parquet</th></tr></thead><tbody>${rows}</tbody></table>
    <h3>Use it from DuckDB</h3>
    <pre><code>-- whole database, read-only over HTTPS
INSTALL httpfs; LOAD httpfs;
ATTACH '${cy}nm_data_centers.duckdb' AS nmdc (READ_ONLY);
SELECT tier_label, count(*) FROM nmdc.facilities GROUP BY ALL;

-- or a single table
SELECT * FROM read_parquet('${base}parquet/facilities.parquet');</code></pre>
    <h3>Licenses &amp; attribution</h3>
    <ul>
      <li>Curated facility inventory, local measures, and comparison tables: CC BY 4.0. Each facility row lists its sources.</li>
      <li><code>osm_features</code> and <code>infra_*</code>: © OpenStreetMap contributors, ODbL. This is the same data rendered by <a href="https://openinframap.org">OpenInfraMap</a>.</li>
      <li><code>counties</code>: US Census Bureau cartographic boundaries (2024), public domain.</li>
      <li>Basemap: <a href="https://openfreemap.org">OpenFreeMap</a> · © OpenMapTiles · © OpenStreetMap contributors.</li>
    </ul>
    <p class="hint">Built ${esc(manifest?.built || '')}; data as of ${esc(manifest?.data_as_of || '')}.</p>`;
}

// ------------------------------------------------------------------ boot
(async function boot() {
  dataReady = loadFirstPaint();      // assigned before the basemap can finish loading
  renderControls();
  setView(S.view);
  try { await dataReady; } catch (err) {
    $('#db-status').textContent = `Could not load map data: ${err.message}`; console.error(err); return;
  }
  if (map.isStyleLoaded()) addLayers();
  if (S.abq) setAbqFocus(true, false);
  if (S.f) showDetails(S.f);
  $('#db-status').textContent = 'Map ready · starting DuckDB…';
  dbReady = await DB.init(manifest);
  $('#db-status').textContent = dbReady ? 'DuckDB-Wasm ready' : 'GeoJSON mode (DuckDB unavailable)';
  if (dbReady) {
    const { rows } = await DB.query('SELECT * FROM facilities');
    facilities = rows;
    map.getSource('fac')?.setData(facilityGeoJSON());
    refresh();
  }
})();
