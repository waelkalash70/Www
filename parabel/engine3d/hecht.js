/* LEKTION 05 – DIE GLASSCHEIBE (Hecht) – Higgsfield-Stills + 2 Clips, Ken-Burns im Canvas */
HUDNR = '05'; HUDTITLE = 'DIE GLASSCHEIBE';

const DIR = '../hf/hecht/';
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
  t = { und1: at('Und', 1), forscher: at('Forscher', 1), dazu: at('Dazu'), lieb: at('Lieblingsessen'), aber: at('Aber'), glas1: at('Glasscheibe'),
    greift: at('Der') , knallt: at('knallt'), wieder1: at('Wieder', 1), wieder2: at('wieder', 2), tagelang: at('Tagelang'), irgend: at('Irgendwann'),
    dann: at('Dann'), klein2: at('Die', 3), hecht3: at('Und', 4), nie: at('nie', 1), nicht: at('Nicht', 2), sondern: at('Sondern'),
    dumm: at('Dummer') - 0.1, nein: at('Ein', 2), pruef: at('Eine', 2), herz: at('Ein', 3), scheibe: at('Die', 5), nur: at('Nur'),
    gegen: at('Gegen', 2), denn: at('Denn'), einmal: at('einmal') };
  t.e1 = t.nein; t.end = window.DUR + 1.3;
  HIDECAP = T => T >= t.gegen - 0.1 && T < t.denn - 0.1;
  window.t = t;
}

function SCN(T) {
  // A: Hook – hungriger Hecht (Clip)
  if (T < t.forscher) {
    clip('c102', T, 0, { sp: 0.89 }); vignetteSoft(0.45);
    tag('VERHUNGERT.', 540, 470, 104, '#ff5a4a', -0.05, pop(T, at('verhungert.') + 0.05) * (1 - lin(T, t.und1 + 0.6, t.und1 + 0.9)));
    if (T >= t.und1 + 0.9) tag('DIREKT VOR DER NASE', 540, 470, 66, '#ffd23f', -0.04, pop(T, at('direkt', 1)));
    return;
  }
  if (T < t.dazu) { kb('s02', T, t.forscher, t.dazu, { z0: 1.12, z1: 1.02, y0: -0.3, y1: 0 }); flash(T, t.forscher, 0.15); vignetteSoft(0.35); return; }
  if (T < t.aber) {
    kb('s03', T, t.dazu, t.aber, { z0: 1.0, z1: 1.15, y0: 0.2, y1: -0.2 }); flash(T, t.dazu, 0.15); vignetteSoft(0.3);
    tag('LIEBLINGSESSEN', 540, 470, 80, '#ffd23f', -0.05, pop(T, t.lieb));
    return;
  }
  if (T < t.greift) {
    kb('s04', T, t.aber, t.greift, { z0: 1.18, z1: 1.04, x0: 0, x1: 0 }); flash(T, t.aber, 0.15); vignetteSoft(0.35);
    // Scheibe hervorheben
    const a = pulse(T, t.glas1, t.greift, 0.2);
    if (a > 0) { ctx.save(); ctx.globalAlpha = a * (0.55 + 0.25 * Math.sin(T * 10)); ctx.strokeStyle = '#bff6ff'; ctx.lineWidth = 12; ctx.setLineDash([30, 20]); ctx.beginPath(); ctx.moveTo(560, 700); ctx.lineTo(560, 1500); ctx.stroke(); ctx.restore(); }
    tag('GLASSCHEIBE', 540, 470, 86, '#bff6ff', -0.05, pop(T, t.glas1));
    return;
  }
  // B: Angriff (Clip) + Knalle
  if (T < t.tagelang) {
    const hits = [t.knallt + 0.2, t.wieder1 + 0.05, t.wieder2 + 0.05];
    let shk = 0; for (const h of hits) shk += 26 * (1 - lin(T, h, h + 0.3)) * (T >= h);
    if (T < t.greift + 4) clip('c101', T, t.greift, { shk }); else kb('s05', T, t.greift + 4, t.tagelang, { z0: 1.1, z1: 1.2, shk });
    vignetteSoft(0.4); flash(T, t.greift, 0.12);
    hits.forEach(h => flash(T, h, 0.12));
    tag('KNALL!', 540, 470, 120, '#ffffff', -0.08, pop(T, hits[0]) * (T < hits[1]));
    if (T >= hits[1]) tag(T < hits[2] ? 'WIEDER.' : 'UND WIEDER.', 540, 470, 100, '#ffffff', -0.06, pop(T, T < hits[2] ? hits[1] : hits[2]));
    return;
  }
  if (T < t.dann) {
    kb('s06', T, t.tagelang, t.dann, { z0: 1.02, z1: 1.16, y0: 0, y1: 0.2, f: `saturate(${1 - 0.5 * lin(T, t.irgend, t.dann)})` });
    flash(T, t.tagelang, 0.15, '#000'); vignetteSoft(0.5);
    const d = 1 + Math.floor(lin(T, t.tagelang, t.irgend) * 13);
    tag('TAG ' + d, 540, 470, 96, '#ffd23f', -0.05, pop(T, t.tagelang) * (1 - lin(T, t.irgend, t.irgend + 0.2)));
    tag('AUFGEGEBEN.', 540, 470, 96, '#ff5a4a', -0.05, pop(T, at('auf.')));
    return;
  }
  if (T < t.klein2) { kb('s07', T, t.dann, t.klein2, { z0: 1.03, z1: 1.14, y0: 0.15, y1: -0.25 }); flash(T, t.dann, 0.15); vignetteSoft(0.35); tag('SCHEIBE WEG', 540, 470, 86, '#bff6ff', -0.05, pop(T, at('heraus.'))); return; }
  if (T < t.hecht3) { kb('s08', T, t.klein2, t.hecht3, { z0: 1.0, z1: 1.12 }); flash(T, t.klein2, 0.15); vignetteSoft(0.3); return; }
  if (T < t.nicht) {
    kb('s09', T, t.hecht3, t.nicht, { z0: 1.0, z1: 1.35, x0: -0.2, x1: -0.35, y0: -0.1, y1: -0.15 }); flash(T, t.hecht3, 0.15, '#000'); vignetteSoft(0.55);
    tag('NIE WIEDER.', 540, 470, 100, '#ff5a4a', -0.05, pop(T, t.nie));
    return;
  }
  if (T < t.dumm) {
    const p = lin(T, t.sondern, t.dumm);
    kb('s04', T, t.nicht, t.dumm, { z0: 1.05, z1: 1.2, f: `saturate(0.4) brightness(${1 - 0.25 * p})` }); flash(T, t.nicht, 0.15); vignetteSoft(0.5);
    tag('NICHT DAS GLAS.', 540, 470, 84, '#bff6ff', -0.05, pop(T, t.nicht) * (T < t.sondern));
    tag('DIE ERINNERUNG.', 540, 470, 90, '#ffd23f', -0.05, pop(T, at('Erinnerung')));
    return;
  }
  // C: Dummer Fisch?
  if (T < t.nein) { kb('s01', T, t.dumm, t.nein, { z0: 1.1, z1: 1.25, f: 'grayscale(0.85) contrast(1.1)' }); flash(T, t.dumm, 0.15, '#000'); vignetteSoft(0.6); tag('DUMMER FISCH?', 540, 470, 96, '#ffffff', -0.05, pop(T, t.dumm + 0.1)); return; }
  if (T < t.pruef) { kb('s10', T, t.nein, t.pruef, { z0: 1.03, z1: 1.15 }); flash(T, t.nein, 0.15); vignetteSoft(0.35); tag('„NEIN.“', 540, 1360, 110, '#ff5a4a', -0.05, pop(T, at('Nein'))); return; }
  if (T < t.herz) { kb('s11', T, t.pruef, t.herz, { z0: 1.15, z1: 1.03, y0: -0.2, y1: 0 }); flash(T, t.pruef, 0.12); vignetteSoft(0.35); tag('DURCHGEFALLEN', 540, 1360, 80, '#ff5a4a', -0.05, pop(T, at('verhauen,'))); return; }
  if (T < t.scheibe) { kb('s12', T, t.herz, t.scheibe, { z0: 1.03, z1: 1.16 }); flash(T, t.herz, 0.12); vignetteSoft(0.4); return; }
  if (T < t.gegen) {
    kb('s13', T, t.scheibe, t.gegen, { z0: 1.2, z1: 1.04, y0: 0.1, y1: 0 }); flash(T, t.scheibe, 0.15); vignetteSoft(0.4);
    tag('LÄNGST WEG.', 540, 340, 96, '#bff6ff', -0.05, pop(T, at('längst')) * (T < t.nur));
    tag('NUR DU.', 540, 340, 110, '#ffd23f', -0.05, pop(T, t.nur));
    return;
  }
  // D: CTA
  if (T < t.denn) {
    kb('s09', T, t.gegen, t.denn, { z0: 1.1, z1: 1.2, f: 'grayscale(0.4)' });
    ctaCard(T, t.gegen - 0.1, 'Gegen welche Scheibe', 'stößt du noch?', 'Schreib es in die Kommentare');
    return;
  }
  // E: Schluss
  kb('s14', T, t.denn, t.end, { z0: 1.0, z1: 1.18, y0: 0.1, y1: -0.15 });
  flash(T, t.denn, 0.25, '#e6fbff'); vignetteSoft(0.3);
  tag('NUR EINMAL.', 540, 470, 110, '#ffd23f', -0.06, pop(T, t.einmal));
  fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
}

SCENE = SCN;
await boot('../vo/hecht.json');
const meta = await (await fetch(DIR + 'clips.json')).json();
Object.assign(CLIPS, meta);
const jobs = [];
for (let i = 1; i <= 14; i++) { const n = 's' + String(i).padStart(2, '0'); jobs.push(loadImg(DIR + n + '.jpg').then(im => IMG[n] = im)); }
for (const [c, n] of Object.entries(CLIPS)) for (let k = 0; k < n; k++) jobs.push(loadImg(DIR + c + '/' + String(k + 1).padStart(4, '0') + '.jpg').then(im => IMG[c + '_' + k] = im));
await Promise.all(jobs);
anchors(); window.ready = true;
