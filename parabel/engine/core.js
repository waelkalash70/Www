/* =========================================================
   PARABEL-ENGINE – flacher 2D-Comic-Look, deterministisch
   window.renderAt(T) zeichnet Bild zur Zeit T (Sekunden)
   ========================================================= */
const W = 1080, H = 1920;
const cv = document.getElementById('c');
const ctx = cv.getContext('2d');
const INK = '#1d1b26';
const LW = 7;

// ---------- Mathe ----------
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const ease = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
const easeOut = t => { t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); };
const easeIn = t => { t = clamp(t, 0, 1); return t * t * t; };
const backOut = t => { t = clamp(t, 0, 1); const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
const seg = (T, a, b) => ease((T - a) / (b - a));
const lin = (T, a, b) => clamp((T - a) / (b - a), 0, 1);
const pulse = (T, a, b, r = 0.25) => seg(T, a, a + r) * (1 - seg(T, b - r, b));
const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const noise1 = x => { const i = Math.floor(x), f = x - i; const u = f * f * (3 - 2 * f); return lerp(hash(i), hash(i + 1), u) * 2 - 1; };
// Sprung-Kurve: 0..1 -> Höhe 0..1..0 (Parabel)
const hop = t => { t = clamp(t, 0, 1); return 4 * t * (1 - t); };

// ---------- Farben ----------
function shade(hex, f) { // f<1 dunkler, f>1 heller
  const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255;
  if (f < 1) { r *= f; g *= f; b *= f; } else { r += (255 - r) * (f - 1); g += (255 - g) * (f - 1); b += (255 - b) * (f - 1); }
  return `rgb(${r | 0},${g | 0},${b | 0})`;
}

// ---------- Zeichen-Grundlagen ----------
function fs(fill, lw = LW, stroke = INK) { // fill + stroke des aktuellen Pfads
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (lw > 0) { ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.stroke(); }
}
function E(x, y, rx, ry, rot = 0) { ctx.beginPath(); ctx.ellipse(x, y, Math.abs(rx), Math.abs(ry), rot, 0, Math.PI * 2); }
function C(x, y, r) { E(x, y, r, r); }
function RR(x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
function PL(pts, close = true) { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); if (close) ctx.closePath(); }
function LN(x1, y1, x2, y2, lw = LW, col = INK) { ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.lineWidth = lw; ctx.strokeStyle = col; ctx.lineCap = 'round'; ctx.stroke(); }
// glatte Kurve durch Punkte (Catmull-Rom)
function SM(pts, close = true) {
  ctx.beginPath(); const n = pts.length; const g = i => close ? pts[(i + n) % n] : pts[clamp(i, 0, n - 1)];
  ctx.moveTo(g(0)[0], g(0)[1]);
  const last = close ? n : n - 1;
  for (let i = 0; i < last; i++) {
    const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
    ctx.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]);
  }
  if (close) ctx.closePath();
}
// Glieder: dicke runde Linie mit Outline
function limb(x1, y1, x2, y2, w, col) {
  ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.lineWidth = w + LW * 2; ctx.strokeStyle = INK; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.lineWidth = w; ctx.strokeStyle = col; ctx.stroke();
}
function limb3(a, b, c, w, col) { // zwei Segmente mit Gelenk
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.lineTo(...c); ctx.lineWidth = w + LW * 2; ctx.strokeStyle = INK; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.lineTo(...c); ctx.lineWidth = w; ctx.strokeStyle = col; ctx.stroke();
}
// Schatten-Sichel innerhalb der zuletzt gezeichneten Form
function inShade(drawShape, dx, dy, col) {
  ctx.save(); drawShape(); ctx.clip();
  ctx.translate(dx, dy); drawShape(); ctx.restore();
  ctx.save(); drawShape(); ctx.clip();
  ctx.fillStyle = col; ctx.beginPath(); ctx.rect(-5000, -5000, 10000, 10000); drawShape(); // even-odd trick
  ctx.translate(0, 0); ctx.restore();
}
// einfacher: Form zeichnen, darin versetzte Kopie in Schattenfarbe
function shaded(drawShape, fill, dark, dx = -14, dy = -12) {
  drawShape(); ctx.fillStyle = dark; ctx.fill();
  ctx.save(); drawShape(); ctx.clip(); ctx.translate(dx, dy); drawShape(); ctx.fillStyle = fill; ctx.fill(); ctx.restore();
  drawShape(); fs(null);
}
function glint(x, y, r, a = 0.9) { ctx.save(); ctx.globalAlpha = a; E(x, y, r, r * 0.6, -0.6); ctx.fillStyle = '#fff'; ctx.fill(); ctx.restore(); }
function star(x, y, r1, r2, n, rot = 0) {
  const p = []; for (let i = 0; i < n * 2; i++) { const a = rot + i * Math.PI / n; const r = i % 2 ? r2 : r1; p.push([x + Math.cos(a) * r, y + Math.sin(a) * r]); } PL(p);
}
function txt(s, x, y, size, col = '#fff', align = 'center', stroke = 14, weight = 700, scol = INK) {
  ctx.font = `${weight} ${size}px Fredoka`; ctx.textAlign = align; ctx.textBaseline = 'middle';
  if (stroke) { ctx.lineWidth = stroke; ctx.strokeStyle = scol; ctx.lineJoin = 'round'; ctx.strokeText(s, x, y); }
  ctx.fillStyle = col; ctx.fillText(s, x, y);
}
function withT(x, y, rot, sx, sy, fn) { ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0); ctx.scale(sx ?? 1, sy ?? sx ?? 1); fn(); ctx.restore(); }
function alpha(a, fn) { if (a <= 0.001) return; ctx.save(); ctx.globalAlpha *= a; fn(); ctx.restore(); }

// ---------- Effekte ----------
function impactStar(x, y, s, label, col = '#ffd23f') {
  withT(x, y, -0.12, s, s, () => {
    star(0, 0, 150, 85, 11, 0.2); fs(col, 8);
    star(0, 0, 95, 55, 11, 0.5); fs('#fff7c2', 0);
    if (label) txt(label, 0, 4, 62, '#e8402e', 'center', 12, 700, INK);
  });
}
function speedLines(T, cx, cy, a) {
  alpha(a, () => { for (let i = 0; i < 26; i++) { const ang = i / 26 * Math.PI * 2 + hash(i) * 0.2; const r1 = 620 + hash(i + 3) * 200 + Math.sin(T * 20 + i) * 30; LN(cx + Math.cos(ang) * r1, cy + Math.sin(ang) * r1, cx + Math.cos(ang) * 1500, cy + Math.sin(ang) * 1500, 10 + hash(i + 7) * 14, 'rgba(255,255,255,0.55)'); } });
}
function dizzy(x, y, T, s = 1) {
  for (let i = 0; i < 3; i++) { const a = T * 5 + i * 2.09; withT(x + Math.cos(a) * 70 * s, y + Math.sin(a) * 22 * s, a, s * 0.5, s * 0.5, () => { star(0, 0, 34, 15, 5); fs('#ffd23f', 6); }); }
}
function sweat(x, y, s = 1) { withT(x, y, 0, s, s, () => { ctx.beginPath(); ctx.moveTo(0, -30); ctx.quadraticCurveTo(22, 4, 0, 18); ctx.quadraticCurveTo(-22, 4, 0, -30); fs('#9fd8ff', 5); }); }
function bubble(x, y, w, h, tailX, tailY, text, size = 54, fill = '#fff', tcol = INK) {
  ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 40);
  fs(fill, 7);
  ctx.beginPath(); const bx = clamp(tailX, x - w / 2 + 60, x + w / 2 - 60); ctx.moveTo(bx - 28, y + h / 2 - 4); ctx.lineTo(tailX, tailY); ctx.lineTo(bx + 28, y + h / 2 - 4);
  ctx.fillStyle = fill; ctx.fill(); ctx.lineWidth = 7; ctx.strokeStyle = INK; ctx.stroke();
  ctx.fillStyle = fill; ctx.fillRect(bx - 22, y + h / 2 - 12, 44, 12);
  const lines = text.split('\n'); lines.forEach((l, i) => txt(l, x, y + (i - (lines.length - 1) / 2) * size * 1.12, size, tcol, 'center', 0, 700));
}

// ---------- Figur: gesichtsloser Mensch ----------
// p: {x,y (Füße), s, hood, skin, pants, armL:[sh,el], armR, lean, legL, legR, head, jump}
function person(p) {
  const s = p.s || 1, hood = p.hood || '#2bb3a3', skin = p.skin || '#e9b48f', pants = p.pants || '#3b4a6b', hair = p.hair || '#2a2230';
  withT(p.x, p.y, p.lean || 0, s, s, () => {
    const hip = [0, -230], neck = [0, -440];
    // Beine
    const lL = p.legL || [0.08, 0], lR = p.legR || [-0.08, 0];
    const leg = (a, k, side) => { const knee = [hip[0] + side * 18 + Math.sin(a) * 115, hip[1] + Math.cos(a) * 115]; const foot = [knee[0] + Math.sin(a + k) * 115, knee[1] + Math.cos(a + k) * 115]; limb3([hip[0] + side * 18, hip[1]], knee, foot, 46, pants); E(foot[0] + 18, foot[1] + 6, 40, 20); fs('#f4f4f4'); };
    leg(lR[0], lR[1], -1);
    // Arm hinten
    const arm = (A, side, col) => { const sh = [side * 70, -405]; const a1 = A[0], a2 = A[1]; const el = [sh[0] + Math.sin(a1) * 105, sh[1] + Math.cos(a1) * 105]; const ha = [el[0] + Math.sin(a1 + a2) * 100, el[1] + Math.cos(a1 + a2) * 100]; limb3(sh, el, ha, 40, col); C(ha[0], ha[1], 24); fs(skin); return ha; };
    const hb = arm(p.armR || [0.25, 0.1], -1, shade(hood, 0.82));
    leg(lL[0], lL[1], 1);
    // Körper (Hoodie)
    shaded(() => { SM([[-80, -440], [80, -440], [95, -330], [85, -215], [-85, -215], [-95, -330]]); }, hood, shade(hood, 0.8), -18, 0);
    LN(-30, -300, 30, -300, 6, shade(hood, 0.6));
    // Kopf (ohne Gesicht)
    withT(0, -520, p.head || 0, 1, 1, () => {
      shaded(() => { E(0, 0, 78, 84); }, skin, shade(skin, 0.86), -16, -6);
      ctx.save(); E(0, 0, 78, 84); ctx.clip(); E(0, -64, 96, 58); ctx.fillStyle = hair; ctx.fill(); ctx.restore();
      E(0, 0, 78, 84); fs(null);
      if (p.hoodUp) { ctx.beginPath(); ctx.arc(0, 8, 100, Math.PI * 0.95, Math.PI * 2.05); fs(hood, 7); }
    });
    const hf = arm(p.armL || [-0.25, -0.1], 1, hood);
    p._hand = hf; p._handB = hb;
  });
}

// ---------- Untertitel ----------
let WORDS = [];
function chunks(words) { // max 3 Wörter, Trennung an Satzzeichen/Pausen
  const out = []; let cur = [];
  words.forEach((w, i) => {
    cur.push(i);
    const nxt = words[i + 1];
    const chars = cur.reduce((s, k) => s + words[k].w.length, 0) + (nxt ? nxt.w.length : 0);
    const brk = /[.?!:,]$/.test(w.w) || cur.length >= 3 || chars > 19 || (nxt && nxt.s - w.e > 0.12);
    if (brk) { out.push(cur); cur = []; }
  });
  if (cur.length) out.push(cur); return out;
}
let CH = [];
function captions(T, y = 1290, hideIf = () => false) {
  if (hideIf(T)) return;
  let ci = -1;
  for (let i = 0; i < CH.length; i++) { const a = WORDS[CH[i][0]].s - 0.05; const b = (CH[i + 1] ? Math.min(WORDS[CH[i + 1][0]].s - 0.05, WORDS[CH[i].at(-1)].e + 0.6) : WORDS[CH[i].at(-1)].e + 0.6); if (T >= a && T < b) { ci = i; break; } }
  if (ci < 0) return;
  const idx = CH[ci]; const size = 84;
  ctx.font = `700 ${size}px Fredoka`;
  const parts = idx.map(i => WORDS[i].w.replace(/[„“"]/g, ''));
  const ws = parts.map(p => ctx.measureText(p).width); const gap = 34; const tw = ws.reduce((a, b) => a + b, 0) + gap * (parts.length - 1);
  let x = W / 2 - tw / 2;
  const t0 = WORDS[idx[0]].s; const pop = backOut((T - t0 + 0.05) / 0.18);
  idx.forEach((wi, k) => {
    const w = WORDS[wi]; const active = T >= w.s - 0.03 && (T < w.e + 0.05 || k === idx.length - 1 && T >= w.s);
    const wp = backOut((T - w.s + 0.03) / 0.15);
    const sc = active ? 1 + 0.12 * wp * (1 - lin(T, w.s + 0.15, w.e + 0.1)) : 1;
    withT(x + ws[k] / 2, y, 0, sc * (0.85 + 0.15 * pop), sc * (0.85 + 0.15 * pop), () => {
      txt(parts[k], 0, 0, size, active ? '#ffd23f' : '#ffffff', 'center', 16);
    });
    x += ws[k] + gap;
  });
}

// ---------- HUD (Serien-Signatur) ----------
function hud(T, nr, title) {
  const a = seg(T, 0.1, 0.5);
  alpha(a, () => {
    ctx.font = '700 40px Fredoka'; const tw = ctx.measureText(title).width;
    const w = 210 + tw + 40; const x = W / 2 - w / 2, y = 150;
    RR(x, y, w, 76, 38); ctx.fillStyle = 'rgba(20,19,28,0.78)'; ctx.fill();
    RR(x + 8, y + 8, 186, 60, 30); ctx.fillStyle = '#ffd23f'; ctx.fill();
    txt('LEKTION ' + nr, x + 101, y + 39, 34, INK, 'center', 0, 700);
    txt(title, x + 214, y + 39, 40, '#fff', 'left', 0, 700);
  });
}

// ---------- Kamera ----------
function camera(z, cx, cy, shakeAmt, T, fn) {
  ctx.save();
  const sx = shakeAmt ? noise1(T * 30) * shakeAmt : 0, sy = shakeAmt ? noise1(T * 30 + 50) * shakeAmt : 0;
  ctx.translate(W / 2 + sx, H / 2 + sy); ctx.scale(z, z); ctx.translate(-cx, -cy);
  fn(); ctx.restore();
}
// Zeitanker: Startzeit des n-ten Vorkommens eines Wortes (ohne Satzzeichen)
function at(word, n = 1) {
  const clean = s => s.toLowerCase().replace(/[^a-zäöüß]/g, '');
  let k = 0; for (const w of WORDS) { if (clean(w.w) === clean(word)) { k++; if (k === n) return w.s; } }
  throw new Error('Anker fehlt: ' + word + ' #' + n);
}
function endOf(word, n = 1) {
  const clean = s => s.toLowerCase().replace(/[^a-zäöüß]/g, '');
  let k = 0; for (const w of WORDS) { if (clean(w.w) === clean(word)) { k++; if (k === n) return w.e; } }
  throw new Error('Anker fehlt: ' + word);
}

// Übergang: Weiß-/Schwarzblende
function flash(T, t0, d = 0.25, col = '#fff') { const a = 1 - lin(T, t0, t0 + d); if (T >= t0 && a > 0) { ctx.save(); ctx.globalAlpha = a * 0.85; ctx.fillStyle = col; ctx.fillRect(0, 0, W, H); ctx.restore(); } }
function fadeBlack(a) { if (a > 0) { ctx.save(); ctx.globalAlpha = clamp(a, 0, 1); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); ctx.restore(); } }
function vignetteSoft(a = 0.35) { const g = ctx.createRadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1150); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }

// CTA-Karte (Kommentar-Aufforderung)
function ctaCard(T, t0, q1, q2, sub) {
  const p = backOut((T - t0) / 0.35);
  ctx.save(); ctx.fillStyle = 'rgba(14,13,20,' + (0.82 * clamp((T - t0) / 0.25, 0, 1)) + ')'; ctx.fillRect(0, 0, W, H); ctx.restore();
  withT(W / 2, 900, 0, p, p, () => {
    RR(-440, -330, 880, 660, 60); fs('#fffaf0', 10);
    // Kommentar-Symbol
    withT(0, -180, 0, 1, 1, () => { RR(-95, -70, 190, 130, 40); fs('#ffd23f', 8); PL([[-40, 55], [-70, 105], [5, 58]]); fs('#ffd23f', 8); ctx.fillStyle = '#ffd23f'; ctx.fillRect(-46, 44, 54, 18); [-45, 0, 45].forEach(x => { C(x, -5, 13); ctx.fillStyle = INK; ctx.fill(); }); });
    txt(q1, 0, 0, 70, INK, 'center', 0); txt(q2, 0, 85, 70, INK, 'center', 0);
    txt(sub, 0, 210, 46, '#e8402e', 'center', 0);
  });
}

// ---------- Hauptschleife ----------
let SCENE = null, HIDECAP = () => false, CAPY = 1600, HUDNR = '01', HUDTITLE = '';
window.renderAt = function (T) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1;
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  SCENE(T);
  hud(T, HUDNR, HUDTITLE);
  captions(T, CAPY, HIDECAP);
};
async function boot(json) {
  await document.fonts.load('700 40px Fredoka'); await document.fonts.load('600 40px Fredoka');
  const d = await (await fetch(json)).json(); WORDS = d.words; CH = chunks(WORDS); window.DUR = d.dur;
}
