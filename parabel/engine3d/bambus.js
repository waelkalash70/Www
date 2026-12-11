/* LEKTION 06 – DIE WURZELN (Bambus) – Higgsfield-Stills + 2 Clips, Ken-Burns im Canvas */
HUDNR = '06'; HUDTITLE = 'DIE WURZELN';

const DIR = '../hf/bambus/';
const IMG = {};
const loadImg = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = src; });
const CLIPS = { c101: 0, c102: 0 }; // Anzahl Frames (30 fps)

// Bild "cover" zeichnen mit Zoom/Pan + Filter
function pic(img, z = 1, px = 0, py = 0, filter = 'none', shk = 0, T = 0) {
  if (!img) return;
  const s = Math.max(W / img.width, H / img.height) * z;
  const w = img.width * s, h = img.height * s;
  const sx = shk ? noise1(T * 30) * shk : 0, sy = shk ? noise1(T * 30 + 50) * shk : 0;
  const x = (W - w) / 2 + px * (w - W) / 2 + sx, y = (H - h) / 2 + py * (h - H) / 2 + sy;
  ctx.save(); ctx.filter = filter; ctx.drawImage(img, x, y, w, h); ctx.restore();
}
// Ken-Burns-Shot: p 0..1 über Shotdauer
function kb(name, T, a, b, o = {}) {
  const p = lin(T, a, b);
  const z = lerp(o.z0 ?? 1.04, o.z1 ?? 1.14, ease(p));
  pic(IMG[name], z, lerp(o.x0 ?? 0, o.x1 ?? 0, p), lerp(o.y0 ?? 0, o.y1 ?? 0, p), o.f || 'none', o.shk || 0, T);
}
function clip(name, T, a, o = {}) {
  const n = CLIPS[name]; let k = Math.floor((T - a) * 30 * (o.sp || 1)); k = clamp(k, 0, n - 1);
  pic(IMG[name + '_' + k], o.z || 1.02, 0, 0, o.f || 'none', o.shk || 0, T);
}
function tag(text, x, y, size = 64, col = '#ffd23f', rot = -0.06, s = 1) { if (s > 0.01) withT(x, y, rot, s, s, () => txt(text, 0, 0, size, col, 'center', 16)); }
const pop = (T, t0) => (T > t0) * backOut((T - t0) / 0.3);
function tint(col, a) { ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = col; ctx.fillRect(0, 0, W, H); ctx.restore(); }

let t = {};
function anchors() {
  t = { und1: at('Und', 1), ein1: at('Ein', 1), er1: at('Er', 1), jeden: at('Jeden'), erstes: at('Erstes'), nichts1: at('Nichts', 1), zweites: at('Zweites'),
    nichts2: at('Nichts', 2), drittes: at('Drittes'), halm: at('Halm'), nachbarn: at('Die', 1), lachen: at('lachen'), er2: at('Er', 2), viertes: at('Viertes'),
    nichts3: at('nichts', 3), dann: at('Dann', 2), fuenftes: at('fünften'), spross: at('Spross'), und2: at('Und', 2), dreissig: at('dreißig', 2),
    sechs2: at('Sechs', 3), nein: at('Nein'), fuenf: at('Fünf', 2), wurzeln1: at('Wurzeln', 1), ohne: at('Ohne', 1), riese: at('Riese'),
    dumm: at('Dummer') - 0.1, train: at('trainierst') - 0.1, muskel: at('Muskel'), lernst: at('lernst') - 0.1, schlauer: at('schlauer'),
    spar: at('sparst') - 0.1, kaum: at('kaum'), bist: at('bist') - 0.1, baust: at('baust'), woran: at('Woran'), denn: at('Denn'),
    vierten: at('vierten'), einjahr: at('Ein', 4) };
  t.e1 = t.train; t.end = window.DUR + 1.3;
  HIDECAP = T => T >= t.woran - 0.1 && T < t.denn - 0.1;
  window.t = t;
}

function SCN(T) {
  // A: Hook
  if (T < t.und1) {
    kb('s03', T, 0, t.und1, { z0: 1.25, z1: 1.05 }); vignetteSoft(0.45);
    tag('5 JAHRE', 540, 430, 110, '#ffffff', -0.05, pop(T, at('fünf', 1)));
    tag('0 CM', 540, 560, 130, '#ff5a4a', -0.05, pop(T, at('Zentimeter')));
    return;
  }
  if (T < t.ein1) {
    clip('c101', T, t.und1, { sp: 1.15 }); flash(T, t.und1, 0.15); vignetteSoft(0.3);
    tag('30 METER', 540, 430, 120, '#ffd23f', -0.05, pop(T, at('dreißig', 1)));
    tag('IN 6 WOCHEN', 540, 560, 84, '#ffffff', -0.05, pop(T, at('sechs', 1)));
    return;
  }
  if (T < t.er1) { kb('s01', T, t.ein1, t.er1, { z0: 1.14, z1: 1.02, y0: 0.2, y1: 0 }); flash(T, t.ein1, 0.15); vignetteSoft(0.3); return; }
  if (T < t.erstes) { kb('s02', T, t.er1, t.erstes, { z0: 1.03, z1: 1.14 }); flash(T, t.er1, 0.12); vignetteSoft(0.3); tag('JEDEN TAG', 540, 430, 96, '#ffd23f', -0.05, pop(T, t.jeden)); return; }
  // Jahre
  const yr = (img, a, b, n, nichts, o, y = 430) => { kb(img, T, a, b, o); flash(T, a, 0.12); vignetteSoft(0.4);
    tag('JAHR ' + n, 540, y, 120, '#ffffff', -0.05, pop(T, a)); if (nichts != null) tag('NICHTS.', 540, y + 140, 100, '#ff5a4a', -0.05, pop(T, nichts)); };
  if (T < t.zweites) { yr('s03', t.erstes, t.zweites, 1, t.nichts1, { z0: 1.02, z1: 1.12, x0: 0.2, x1: -0.2 }); return; }
  if (T < t.drittes) { yr('s04', t.zweites, t.drittes, 2, t.nichts2, { z0: 1.02, z1: 1.14 }); return; }
  if (T < t.nachbarn) { yr('s05', t.drittes, t.nachbarn, 3, t.halm, { z0: 1.04, z1: 1.14, f: 'saturate(0.8)' }, 1260); return; }
  if (T < t.er2) { kb('s06', T, t.nachbarn, t.er2, { z0: 1.0, z1: 1.12, shk: 4 }); flash(T, t.nachbarn, 0.12); vignetteSoft(0.3); tag('HAHA!', 540, 1360, 120, '#ffd23f', -0.08, pop(T, t.lachen)); return; }
  if (T < t.viertes) { kb('s02', T, t.er2, t.viertes, { z0: 1.2, z1: 1.3, x0: 0.3, x1: 0.4, y0: -0.2, y1: -0.25 }); flash(T, t.er2, 0.12); vignetteSoft(0.3); tag('WEITER.', 540, 1360, 110, '#ffffff', -0.05, pop(T, at('weiter'))); return; }
  if (T < t.dann) { yr('s07', t.viertes, t.dann, 4, t.nichts3, { z0: 1.02, z1: 1.15, f: 'saturate(0.7)' }, 1260); return; }
  if (T < t.und2) {
    kb('s08', T, t.dann, t.und2, { z0: 1.0, z1: 1.18, y0: 0, y1: 0.15, f: `brightness(${0.6 + 0.4 * lin(T, t.spross - 0.3, t.spross + 0.3)})` });
    flash(T, t.spross, 0.25, '#f4ffe0'); vignetteSoft(0.35);
    tag('JAHR 5', 540, 430, 120, '#ffd23f', -0.05, pop(T, t.fuenftes));
    return;
  }
  // B: Wachstum (Clip) + Riese
  if (T < t.sechs2) {
    clip('c101', T, t.und2, { sp: 1.0, z: 1.06 }); flash(T, t.und2, 0.12); vignetteSoft(0.3);
    tag('6 WOCHEN', 540, 430, 110, '#ffffff', -0.05, pop(T, at('Wochen', 2)));
    tag('30 METER!', 540, 570, 120, '#ffd23f', -0.05, pop(T, t.dreissig));
    return;
  }
  if (T < t.fuenf) {
    kb('s09', T, t.sechs2, t.fuenf, { z0: 1.0, z1: 1.12, y0: 0.3, y1: -0.3 }); flash(T, t.sechs2, 0.12); vignetteSoft(0.3);
    tag('6 WOCHEN?', 540, 430, 110, '#ffffff', -0.05, pop(T, t.sechs2) * (T < t.nein));
    tag('NEIN.', 540, 430, 140, '#ff5a4a', -0.05, pop(T, t.nein));
    return;
  }
  if (T < t.ohne) {
    clip('c102', T, t.fuenf, { sp: 1.1 }); flash(T, t.fuenf, 0.15, '#000'); vignetteSoft(0.4);
    tag('5 JAHRE', 540, 1300, 110, '#ffffff', -0.05, pop(T, t.fuenf + 0.1));
    tag('WURZELN', 540, 1430, 120, '#ffd23f', -0.05, pop(T, t.wurzeln1));
    return;
  }
  if (T < t.dumm) {
    kb('s10', T, t.ohne, t.dumm, { z0: 1.2, z1: 1.05 }); vignetteSoft(0.4);
    tag('OHNE WURZELN', 540, 1300, 90, '#ffffff', -0.05, pop(T, t.ohne));
    tag('KEIN RIESE.', 540, 1430, 110, '#ffd23f', -0.05, pop(T, t.riese));
    return;
  }
  // C: Dummer Bauer?
  if (T < t.train) { kb('s07', T, t.dumm, t.train, { z0: 1.1, z1: 1.25, f: 'grayscale(0.85) contrast(1.1)' }); flash(T, t.dumm, 0.15, '#000'); vignetteSoft(0.6); tag('DUMMER BAUER?', 540, 430, 96, '#ffffff', -0.05, pop(T, t.dumm + 0.1)); return; }
  if (T < t.lernst) { kb('s11', T, t.train, t.lernst, { z0: 1.03, z1: 1.14 }); flash(T, t.train, 0.15); vignetteSoft(0.35); tag('KEIN MUSKEL?', 540, 1360, 96, '#ff5a4a', -0.05, pop(T, t.muskel)); return; }
  if (T < t.spar) { kb('s12', T, t.lernst, t.spar, { z0: 1.14, z1: 1.03 }); flash(T, t.lernst, 0.12); vignetteSoft(0.35); tag('NICHT SCHLAUER?', 540, 1360, 86, '#ff5a4a', -0.05, pop(T, t.schlauer)); return; }
  if (T < t.bist) { kb('s13', T, t.spar, t.bist, { z0: 1.03, z1: 1.14 }); flash(T, t.spar, 0.12); vignetteSoft(0.35); tag('KAUM MEHR?', 540, 1360, 96, '#ff5a4a', -0.05, pop(T, t.kaum)); return; }
  if (T < t.woran) {
    kb('s14', T, t.bist, t.woran, { z0: 1.2, z1: 1.02, y0: -0.3, y1: 0.2 }); flash(T, t.bist, 0.15); vignetteSoft(0.35);
    tag('DU BAUST', 540, 1300, 100, '#ffffff', -0.05, pop(T, t.baust));
    tag('WURZELN.', 540, 1430, 130, '#ffd23f', -0.05, pop(T, at('Wurzeln', 3)));
    return;
  }
  // D: CTA
  if (T < t.denn) {
    kb('s10', T, t.woran, t.denn, { z0: 1.1, z1: 1.2, f: 'grayscale(0.4)' });
    ctaCard(T, t.woran - 0.1, 'Woran arbeitest du,', 'ohne etwas zu sehen?', 'Schreib es in die Kommentare');
    return;
  }
  // E: Schluss
  kb('s15', T, t.denn, t.end, { z0: 1.0, z1: 1.2, y0: 0.15, y1: -0.2 });
  flash(T, t.denn, 0.25, '#f4ffe0'); vignetteSoft(0.3);
  tag('FAST AUFGEGEBEN.', 540, 430, 90, '#ffffff', -0.05, pop(T, at('aufgegeben')) * (T < t.einjahr));
  tag('1 JAHR VOR', 540, 400, 100, '#ffffff', -0.05, pop(T, t.einjahr));
  tag('DEM WALD.', 540, 530, 120, '#ffd23f', -0.05, pop(T, at('Wald')));
  fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
}

SCENE = SCN;
await boot('../vo/bambus.json');
const meta = await (await fetch(DIR + 'clips.json')).json();
Object.assign(CLIPS, meta);
const jobs = [];
for (let i = 1; i <= 15; i++) { const n = 's' + String(i).padStart(2, '0'); jobs.push(loadImg(DIR + n + '.jpg').then(im => IMG[n] = im)); }
for (const [c, n] of Object.entries(CLIPS)) for (let k = 0; k < n; k++) jobs.push(loadImg(DIR + c + '/' + String(k + 1).padStart(4, '0') + '.jpg').then(im => IMG[c + '_' + k] = im));
await Promise.all(jobs);
anchors(); window.ready = true;
