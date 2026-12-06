// Canvas-drawn map icons. They are registered with map.addImage and reused as
// <img> data URLs in the legend, so the map and the legend always match.
// Drawn at 64 px and registered with pixelRatio 2, so icon-size 1 = 32 CSS px.

const PX = 64;

function canvas() {
  const c = document.createElement('canvas');
  c.width = c.height = PX;
  return [c, c.getContext('2d')];
}

function poly(ctx, n, r, rot = -Math.PI / 2, cx = PX / 2, cy = PX / 2) {
  ctx.beginPath();
  for (let i = 0; i < n; i++) {
    const a = rot + (i * 2 * Math.PI) / n;
    ctx[i ? 'lineTo' : 'moveTo'](cx + r * Math.cos(a), cy + r * Math.sin(a));
  }
  ctx.closePath();
}

function star(ctx, r1, r2, n = 5) {
  ctx.beginPath();
  for (let i = 0; i < n * 2; i++) {
    const r = i % 2 ? r2 : r1;
    const a = -Math.PI / 2 + (i * Math.PI) / n;
    ctx[i ? 'lineTo' : 'moveTo'](PX / 2 + r * Math.cos(a), PX / 2 + r * Math.sin(a));
  }
  ctx.closePath();
}

// ---------------------------------------------------------------- data centers
// One shape per tier; the tier's family sets the color. A hollow icon marks a facility
// that is not yet operating (planned, under construction, paused or withdrawn).
export const DC_SHAPES = {
  1: { name: 'hexagon', path: (x) => poly(x, 6, 27, 0) },
  2: { name: 'square', path: (x) => { x.beginPath(); x.roundRect(10, 10, 44, 44, 6); } },
  3: { name: 'diamond', path: (x) => poly(x, 4, 28) },
  4: { name: 'star', path: (x) => star(x, 29, 13) },
  5: { name: 'triangle', path: (x) => poly(x, 3, 28, -Math.PI / 2, 32, 36) },
};

export function dataCenterIcon(tier, color, solid, ring = '#ffffff') {
  const [c, x] = canvas();
  DC_SHAPES[tier].path(x);
  x.lineJoin = 'round';
  if (solid) {
    x.fillStyle = color; x.fill();
    x.lineWidth = 4; x.strokeStyle = ring; x.stroke();
  } else {
    x.fillStyle = ring; x.globalAlpha = 0.75; x.fill(); x.globalAlpha = 1;
    x.lineWidth = 5; x.strokeStyle = color; x.stroke();
  }
  // a small "server rack" glyph so the icon reads as a data center at large sizes
  if (solid) {
    x.fillStyle = 'rgba(255,255,255,0.9)';
    for (let i = 0; i < 3; i++) x.fillRect(24, 22 + i * 8, 16, 4);
  }
  return c;
}

// ---------------------------------------------------------------- power plants
export const PLANT_COLORS = {
  solar: '#e8a700', wind: '#1aa3b5', gas: '#b4532a', coal: '#4a4a4a', oil: '#7a5230',
  hydro: '#2f6fd6', battery: '#8e44c9', geothermal: '#c0392b', other: '#8a8a8a',
};
export const PLANT_LABELS = {
  solar: 'Solar', wind: 'Wind', gas: 'Natural gas', coal: 'Coal', oil: 'Oil',
  hydro: 'Hydro', battery: 'Battery storage', geothermal: 'Geothermal', other: 'Other / unknown',
};
export function plantCategory(source) {
  const s = String(source || '').toLowerCase();
  for (const k of ['solar', 'wind', 'gas', 'coal', 'hydro', 'battery', 'oil', 'geothermal']) if (s.includes(k)) return k;
  return 'other';
}

export function plantIcon(cat) {
  const [c, x] = canvas();
  const col = PLANT_COLORS[cat];
  x.beginPath(); x.arc(32, 32, 27, 0, 2 * Math.PI);
  x.fillStyle = '#ffffff'; x.fill();
  x.lineWidth = 5; x.strokeStyle = col; x.stroke();
  x.fillStyle = col; x.strokeStyle = col; x.lineCap = 'round';
  if (cat === 'solar') {
    x.beginPath(); x.arc(32, 32, 8, 0, 2 * Math.PI); x.fill();
    x.lineWidth = 3.5;
    for (let i = 0; i < 8; i++) {
      const a = (i * Math.PI) / 4;
      x.beginPath(); x.moveTo(32 + 12 * Math.cos(a), 32 + 12 * Math.sin(a));
      x.lineTo(32 + 18 * Math.cos(a), 32 + 18 * Math.sin(a)); x.stroke();
    }
  } else if (cat === 'wind') {
    for (let i = 0; i < 3; i++) {
      const a = -Math.PI / 2 + (i * 2 * Math.PI) / 3;
      x.beginPath(); x.ellipse(32 + 9 * Math.cos(a), 32 + 9 * Math.sin(a), 10, 3.6, a, 0, 2 * Math.PI); x.fill();
    }
    x.beginPath(); x.arc(32, 32, 3.5, 0, 2 * Math.PI); x.fill();
  } else if (cat === 'gas' || cat === 'oil' || cat === 'geothermal') {
    x.beginPath(); x.moveTo(32, 13);
    x.bezierCurveTo(44, 26, 46, 36, 40, 45); x.bezierCurveTo(36, 50, 28, 50, 24, 45);
    x.bezierCurveTo(18, 37, 22, 27, 32, 13); x.fill();
  } else if (cat === 'coal') {
    x.fillRect(19, 19, 26, 26);
  } else if (cat === 'hydro') {
    x.beginPath(); x.moveTo(32, 13); x.bezierCurveTo(44, 30, 46, 36, 44, 41);
    x.arc(32, 40, 12, 0.1, Math.PI - 0.1); x.bezierCurveTo(18, 36, 20, 30, 32, 13); x.fill();
  } else if (cat === 'battery') {
    x.fillRect(18, 22, 26, 20); x.fillRect(44, 28, 4, 8);
  } else {
    x.beginPath(); x.arc(32, 32, 9, 0, 2 * Math.PI); x.fill();
  }
  return c;
}

// ---------------------------------------------------------------- substations
export const SUB_KINDS = {
  transmission: 'Transmission substation (≥ 115 kV)',
  generation: 'Generation (plant switchyard)',
  distribution: 'Distribution substation',
  industrial: 'Industrial / customer substation',
  switching: 'Switching station / other',
};
export function substationKind(p) {
  const s = String(p.substation || '').toLowerCase();
  if (s === 'transmission') return 'transmission';
  if (s === 'generation') return 'generation';
  if (s === 'industrial') return 'industrial';
  if (s.includes('distribution')) return 'distribution';
  if (s === 'switching' || s === 'converter') return 'switching';
  return (p.max_kv || 0) >= 115 ? 'transmission' : 'distribution';
}

export function substationIcon(kind, ink = '#3a3a3a') {
  const [c, x] = canvas();
  x.lineJoin = 'round';
  if (kind === 'switching') {
    poly(x, 4, 26); x.fillStyle = '#ffffff'; x.fill(); x.lineWidth = 6; x.strokeStyle = ink; x.stroke();
    return c;
  }
  x.beginPath(); x.roundRect(9, 9, 46, 46, 5);
  x.fillStyle = kind === 'distribution' ? '#ffffff' : ink; x.fill();
  x.lineWidth = kind === 'distribution' ? 6 : 4; x.strokeStyle = kind === 'distribution' ? ink : '#ffffff'; x.stroke();
  if (kind === 'transmission') {           // lightning bolt
    x.beginPath(); x.moveTo(36, 13); x.lineTo(21, 35); x.lineTo(31, 35); x.lineTo(27, 51);
    x.lineTo(43, 28); x.lineTo(33, 28); x.closePath(); x.fillStyle = '#ffd23f'; x.fill();
  } else if (kind === 'generation') {
    x.beginPath(); x.arc(32, 32, 11, 0, 2 * Math.PI); x.fillStyle = '#ffd23f'; x.fill();
  } else if (kind === 'industrial') {
    x.lineWidth = 6; x.strokeStyle = '#ffffff';
    x.beginPath(); x.moveTo(20, 44); x.lineTo(44, 20); x.stroke();
  }
  return c;
}

// ---------------------------------------------------------------- telecom
export function telecomIcon(ink = '#3a3a3a') {
  const [c, x] = canvas();
  x.strokeStyle = ink; x.lineWidth = 5; x.lineCap = 'round';
  x.beginPath(); x.moveTo(32, 56); x.lineTo(32, 26); x.stroke();
  x.beginPath(); x.moveTo(22, 56); x.lineTo(32, 26); x.lineTo(42, 56); x.stroke();
  for (const r of [9, 17]) {
    x.beginPath(); x.arc(32, 22, r, -Math.PI * 0.8, -Math.PI * 0.2); x.stroke();
  }
  return c;
}

export function register(map, id, cnv) {
  if (map.hasImage(id)) map.removeImage(id);
  const img = cnv.getContext('2d').getImageData(0, 0, PX, PX);
  map.addImage(id, img, { pixelRatio: 2 });
}
