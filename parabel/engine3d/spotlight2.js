/* PSYCHO 01 – SPOTLIGHT-EFFEKT – Strichzeichnungs-Stil (weiß, schwarz, gelb), Kurzformat, Loop */
hud = () => {}; // kein LEKTION-Banner im Kurzformat

const DIR = '../hf/spotlight2/';
const IMG = {};
const loadImg = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = src; });
const CLIPS = { c101: 0 }; // Anzahl Frames (30 fps)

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
function tag(text, x, y, size = 64, col = INK, rot = 0, s = 1) {
  if (s <= 0.01) return;
  const mark = col === 'MARK'; const c = mark ? INK : col;
  withT(x, y, 0, s, s, () => {
    { ctx.font = `700 ${size}px Fredoka`; const w = ctx.measureText(text).width + 50; ctx.save(); ctx.fillStyle = mark ? '#ffd23f' : 'rgba(255,255,255,0.94)'; ctx.beginPath(); ctx.roundRect(-w / 2, -size * 0.62, w, size * 1.2, 18); ctx.fill(); ctx.restore(); }
    txt(text, 0, 0, size, c, 'center', 0);
  });
}
const pop = (T, t0) => (T > t0) * backOut((T - t0) / 0.3);
function tint(col, a) { ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = col; ctx.fillRect(0, 0, W, H); ctx.restore(); }

let t = {};
function anchors() {
  t = { und: at('Und'), forscher: at('Forscher'), peinl: at('peinliches'), sie: at('Sie'), haelfte: at('Hälfte'), in1: at('In', 1), vierte: at('Vierte'),
    das2: at('Das', 2), spot: at('Spotlight-Effekt'), dein: at('Dein'), die2: at('Die', 2), vergessen: at('vergessen'), was: at('Was') };
  t.bewiesen = at('bewiesen'); t.jeder = at('jeder'); t.moment = at('Moment');
  t.dumm = t.spot; t.denn = t.was; // fuer audio.py (Drop + Swell)
  t.e1 = t.forscher; t.end = window.DUR + 0.4;
  HIDECAP = T => T >= t.was - 0.05;
  window.t = t;
}
const RED = '#e8402e', YEL = 'MARK', GRN = '#1fa356';

function SCN(T) {
  // Hook: ab Frame 0 Bewegung + Riesentext
  if (T < t.forscher) {
    clip('c101', T, 0, { f: 'brightness(1.28) contrast(1.08)', sp: 0.92, z: lerp(1.08, 1.22, ease(lin(T, 0, t.forscher))), shk: T < 0.5 ? 6 : 0 });
    const s0 = T < 0.12 ? 1.25 - T * 2 : 1;
    tag('NIEMAND', 540, 300, 150, INK, -0.05, s0 * (T < t.und));
    tag('SCHAUT DICH AN.', 540, 440, 96, YEL, -0.05, (T < 0.25 ? 1 : 1) * (T < t.und));
    tag('BEWIESEN.', 540, 360, 150, GRN, -0.08, pop(T, at('bewiesen')));
    flash(T, at('bewiesen'), 0.18);
    return;
  }
  if (T < t.sie) { kb('s02', T, t.forscher, t.sie, { z0: 1.04, z1: 1.16, y0: 0.1, y1: -0.05 }); flash(T, t.forscher, 0.15); tag('DAS PEINLICHE', 540, 300, 96, INK, -0.05, pop(T, t.peinl)); tag('T-SHIRT-EXPERIMENT', 540, 420, 76, YEL, -0.05, pop(T, at('T-Shirt'))); return; }
  if (T < t.in1) { kb('s03', T, t.sie, t.in1, { z0: 1.02, z1: 1.18, shk: 3 }); flash(T, t.sie, 0.12, '#fff'); tag('GEDACHT:', 540, 260, 80, INK, -0.05, pop(T, at('dachten')));
    tag('50 %', 540, 420, 200, RED, -0.05, pop(T, t.haelfte)); return; }
  if (T < t.das2) { kb('s04', T, t.in1, t.das2, { z0: 1.16, z1: 1.03 }); flash(T, t.in1, 0.15); tag('IN WAHRHEIT:', 540, 260, 80, INK, -0.05, pop(T, at('Wahrheit')));
    tag('25 %', 540, 420, 220, GRN, -0.05, pop(T, at('jeder'))); return; }
  if (T < t.dein) { kb('s05', T, t.das2, t.dein, { z0: 1.0, z1: 1.18, y0: 0.15, y1: 0.3 }); flash(T, t.das2, 0.2); tag('SPOTLIGHT-', 540, 300, 120, YEL, -0.05, pop(T, t.spot)); tag('EFFEKT', 540, 440, 130, INK, -0.05, pop(T, t.spot + 0.35)); return; }
  if (T < t.die2) { kb('s06', T, t.dein, t.die2, { z0: 1.04, z1: 1.16, shk: 2 }); flash(T, t.dein, 0.15, '#fff'); tag('DEIN PEINLICHER', 540, 300, 88, INK, -0.05, pop(T, t.dein + 0.1)); tag('MOMENT?', 540, 430, 120, RED, -0.05, pop(T, at('Moment'))); return; }
  if (T < t.was) { kb('s07', T, t.die2, t.was, { z0: 1.03, z1: 1.15 }); flash(T, t.die2, 0.2); tag('LÄNGST', 540, 280, 110, INK, -0.05, pop(T, at('längst'))); tag('VERGESSEN.', 540, 410, 120, GRN, -0.05, pop(T, t.vergessen)); return; }
  // CTA früh, kein Abblenden -> Loop zum Anfang
  kb('s07', T, t.die2, t.end + 2, { z0: 1.15, z1: 1.2, f: 'none' });
  ctaCard(T, t.was - 0.05, 'Was traust du dich', 'nicht, weil alle schauen?', 'Schreib es in die Kommentare');
}

SCENE = SCN;
await boot('../vo/spotlight.json');
const meta = await (await fetch(DIR + 'clips.json')).json();
Object.assign(CLIPS, meta);
const jobs = [];
for (let i = 1; i <= 7; i++) { const n = 's' + String(i).padStart(2, '0'); jobs.push(loadImg(DIR + n + '.jpg').then(im => IMG[n] = im)); }
for (const [c, n] of Object.entries(CLIPS)) for (let k = 0; k < n; k++) jobs.push(loadImg(DIR + c + '/' + String(k + 1).padStart(4, '0') + '.jpg').then(im => IMG[c + '_' + k] = im));
await Promise.all(jobs);
anchors(); window.ready = true;
