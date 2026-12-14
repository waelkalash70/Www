/* LEKTION 07 – DER ADLER (unter Hühnern) – Higgsfield-Stills + 2 Clips, Ken-Burns im Canvas */
HUDNR = '07'; HUDTITLE = 'DER ADLER';

const DIR = '../hf/adler/';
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
  t = { nicht1: at('Nicht', 1), sondern: at('Sondern'), niemand: at('niemand'), ein1: at('Ein', 1), legt: at('legt') - 0.1, der1: at('Der', 1),
    pickt: at('pickt') - 0.1, gackert: at('gackert'), flattert: at('flattert') - 0.14, meter: at('Meter'), dreck: at('Dreck'), eines: at('Eines'),
    wer1: at('Wer', 1), ein4: at('Ein', 4), koenig: at('König'), aber: at('Aber'), uns: at('uns'), schaut: at('schaut') - 0.16, nie2: at('nie', 2),
    und2: at('Und', 2), huhn2: at('Huhn', 2), dumm: at('Dummer') - 0.1, fuer: at('Für'), das2: at('Das', 2), bleib: at('Bleib'), wirst: at('wirst') - 0.17,
    zutrauen: at('zutrauen'), wer2: at('Wer', 2), denn: at('Denn'), fluegel: at('Flügel'), oben2: at('oben', 2) };
  t.e1 = t.fuer; t.end = window.DUR + 1.3;
  HIDECAP = T => T >= t.wer2 - 0.1 && T < t.denn - 0.1;
  window.t = t;
}

function SCN(T) {
  // A: Hook
  if (T < t.nicht1) { kb('s01', T, 0, t.nicht1, { z0: 1.2, z1: 1.05 }); vignetteSoft(0.45); tag('NIE GEFLOGEN.', 540, 430, 104, '#ff5a4a', -0.05, pop(T, at('geflogen') + 0.05)); return; }
  if (T < t.sondern) { kb('s16', T, t.nicht1, t.sondern, { z0: 1.05, z1: 1.15, f: 'grayscale(0.6)' }); flash(T, t.nicht1, 0.15); vignetteSoft(0.4); tag('FLÜGEL HATTE ER.', 540, 1360, 86, '#ffd23f', -0.05, pop(T, at('konnte'))); return; }
  if (T < t.ein1) { kb('s10', T, t.sondern, t.ein1, { z0: 1.02, z1: 1.14, f: 'saturate(0.6)' }); flash(T, t.sondern, 0.15, '#000'); vignetteSoft(0.5);
    tag('NIEMAND', 540, 430, 110, '#ffffff', -0.05, pop(T, t.niemand)); tag('HAT ES IHM GESAGT.', 540, 560, 76, '#ffd23f', -0.05, pop(T, at('gesagt'))); return; }
  if (T < t.legt) { kb('s02', T, t.ein1, t.legt, { z0: 1.14, z1: 1.02, y0: 0.2, y1: 0 }); flash(T, t.ein1, 0.15); vignetteSoft(0.3); tag('EIN ADLEREI', 540, 1360, 96, '#ffd23f', -0.05, pop(T, at('Adlerei'))); return; }
  if (T < t.der1) { kb('s03', T, t.legt, t.der1, { z0: 1.02, z1: 1.14 }); flash(T, t.legt, 0.12); vignetteSoft(0.3); tag('ZU DEN HÜHNERN', 540, 1360, 86, '#ffffff', -0.05, pop(T, at('Hühnern'))); return; }
  if (T < t.pickt) { kb('s04', T, t.der1, t.pickt, { z0: 1.04, z1: 1.16 }); flash(T, t.der1, 0.25, '#fff2cf'); vignetteSoft(0.3); return; }
  if (T < t.flattert) { kb('s05', T, t.pickt, t.flattert, { z0: 1.03, z1: 1.14, x0: 0.2, x1: -0.1 }); flash(T, t.pickt, 0.12); vignetteSoft(0.3);
    tag('PICK.', 540, 430, 110, '#ffffff', -0.08, pop(T, t.pickt + 0.1) * (T < t.gackert)); tag('GACK!', 540, 430, 120, '#ffd23f', 0.06, pop(T, t.gackert)); return; }
  // B: Flattern (Clip) + Adler am Himmel (Clip)
  if (T < t.eines) { clip('c101', T, t.flattert, { sp: 1.1 }); flash(T, t.flattert, 0.12); vignetteSoft(0.35);
    tag('1 METER.', 540, 430, 110, '#ffffff', -0.05, pop(T, t.meter) * (T < t.dreck)); tag('DRECK.', 540, 430, 120, '#c98b55', -0.05, pop(T, t.dreck)); return; }
  if (T < t.wer1) { clip('c102', T, t.eines, { sp: 1.05 }); flash(T, t.eines, 0.2, '#fff6dc'); vignetteSoft(0.25); return; }
  if (T < t.ein4) { kb('s08', T, t.wer1, t.ein4, { z0: 1.0, z1: 1.12, y0: 0.2, y1: -0.1 }); flash(T, t.wer1, 0.12); vignetteSoft(0.3); tag('WER IST DAS?', 540, 1360, 100, '#ffffff', -0.05, pop(T, t.wer1 + 0.1)); return; }
  if (T < t.aber) { kb('s07', T, t.ein4, t.aber, { z0: 1.0, z1: 1.15, y0: 0.2, y1: -0.1 }); flash(T, t.ein4, 0.15, '#fff6dc'); vignetteSoft(0.25);
    tag('KÖNIG DER LÜFTE', 540, 1360, 90, '#ffd23f', -0.05, pop(T, t.koenig)); return; }
  if (T < t.schaut) { kb('s09', T, t.aber, t.schaut, { z0: 1.03, z1: 1.15, x0: 0, x1: -0.2 }); flash(T, t.aber, 0.12); vignetteSoft(0.35);
    tag('„VERGISS ES.“', 540, 1360, 100, '#ffffff', -0.05, pop(T, at('vergiss')) * (T < t.uns - 0.5)); tag('„DU BIST EINER VON UNS.“', 540, 1360, 70, '#ffd23f', -0.05, pop(T, t.uns - 0.5)); return; }
  if (T < t.und2) { kb('s10', T, t.schaut, t.und2, { z0: 1.04, z1: 1.16, f: 'grayscale(0.7)' }); flash(T, t.schaut, 0.15, '#000'); vignetteSoft(0.55); tag('NIE WIEDER NACH OBEN.', 540, 1360, 76, '#ff5a4a', -0.05, pop(T, t.nie2)); return; }
  if (T < t.dumm) { kb('s11', T, t.und2, t.dumm, { z0: 1.02, z1: 1.12, f: `grayscale(0.5) brightness(${1 - 0.35 * lin(T, t.huhn2, t.dumm)})` }); vignetteSoft(0.6); tag('ALS HUHN.', 540, 1360, 110, '#ffffff', -0.05, pop(T, t.huhn2)); return; }
  // C: Dummer Adler?
  if (T < t.fuer) { kb('s01', T, t.dumm, t.fuer, { z0: 1.1, z1: 1.25, f: 'grayscale(0.85) contrast(1.1)' }); flash(T, t.dumm, 0.15, '#000'); vignetteSoft(0.6); tag('DUMMER ADLER?', 540, 430, 96, '#ffffff', -0.05, pop(T, t.dumm + 0.1)); return; }
  if (T < t.das2) { kb('s12', T, t.fuer, t.das2, { z0: 1.03, z1: 1.14 }); flash(T, t.fuer, 0.15); vignetteSoft(0.35); tag('„NICHTS FÜR DICH.“', 540, 1360, 84, '#ff5a4a', -0.05, pop(T, t.fuer + 0.3)); return; }
  if (T < t.bleib) { kb('s13', T, t.das2, t.bleib, { z0: 1.14, z1: 1.03 }); flash(T, t.das2, 0.12); vignetteSoft(0.35); tag('„KEINER GESCHAFFT.“', 540, 1360, 80, '#ff5a4a', -0.05, pop(T, at('keiner'))); return; }
  if (T < t.wirst) { kb('s14', T, t.bleib, t.wirst, { z0: 1.03, z1: 1.14 }); flash(T, t.bleib, 0.12); vignetteSoft(0.35); tag('„BLEIB UNTEN.“', 540, 1360, 96, '#ff5a4a', -0.05, pop(T, t.bleib + 0.2)); return; }
  if (T < t.wer2) { kb('s15', T, t.wirst, t.wer2, { z0: 1.2, z1: 1.03, y0: -0.2, y1: 0 }); flash(T, t.wirst, 0.15); vignetteSoft(0.35);
    tag('DU WIRST,', 540, 1290, 90, '#ffffff', -0.05, pop(T, t.wirst + 0.1)); tag('WAS SIE DIR ZUTRAUEN.', 540, 1420, 78, '#ffd23f', -0.05, pop(T, t.zutrauen)); return; }
  // D: CTA
  if (T < t.denn) { kb('s08', T, t.wer2, t.denn, { z0: 1.1, z1: 1.2, f: 'grayscale(0.4)' }); ctaCard(T, t.wer2 - 0.1, 'Wer hält dich gerade', 'am Boden?', 'Schreib es in die Kommentare'); return; }
  // E: Schluss
  kb('s16', T, t.denn, t.end, { z0: 1.0, z1: 1.18, y0: 0.15, y1: -0.15 });
  flash(T, t.denn, 0.25, '#fff2cf'); vignetteSoft(0.3);
  tag('FLÜGEL.', 540, 1360, 130, '#ffd23f', -0.05, pop(T, t.fluegel) * (T < t.oben2 - 0.3));
  tag('SCHAU NACH OBEN.', 540, 1360, 96, '#ffffff', -0.05, pop(T, t.oben2 - 0.3));
  fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
}

SCENE = SCN;
await boot('../vo/adler.json');
const meta = await (await fetch(DIR + 'clips.json')).json();
Object.assign(CLIPS, meta);
const jobs = [];
for (let i = 1; i <= 16; i++) { const n = 's' + String(i).padStart(2, '0'); jobs.push(loadImg(DIR + n + '.jpg').then(im => IMG[n] = im)); }
for (const [c, n] of Object.entries(CLIPS)) for (let k = 0; k < n; k++) jobs.push(loadImg(DIR + c + '/' + String(k + 1).padStart(4, '0') + '.jpg').then(im => IMG[c + '_' + k] = im));
await Promise.all(jobs);
anchors(); window.ready = true;
