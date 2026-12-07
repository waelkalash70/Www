/* LEKTION 01 – DER DECKEL (Floh im Glas) – 3D Clean-Cel */
import { THREE, M, MU, flatM, noLine, thick, mesh, grp, BOX, SPH, CYL, CONE, caps, canvasTex, gradTex, light, cam, camLerp, proj, set, show, draw3D,
  makePerson, pose, walkPose, makeFlea, ground, skyDome, textPlane, scene, stick } from './lib3d.js';
HUDNR = '01'; HUDTITLE = 'DER DECKEL';

// ================= SET 1: Labor (Makro, Floh ~1 Einheit) =================
const LAB = set('lab');
const woodTex = canvasTex(512, 512, (c) => { c.fillStyle = '#c98b55'; c.fillRect(0, 0, 512, 512); c.strokeStyle = 'rgba(120,70,30,0.35)'; c.lineWidth = 6; for (let i = 0; i < 12; i++) { c.beginPath(); const y = 20 + i * 42; c.moveTo(0, y); c.bezierCurveTo(170, y + 14, 340, y - 16, 512, y + 6); c.stroke(); } });
woodTex.wrapS = woodTex.wrapT = THREE.RepeatWrapping; woodTex.repeat.set(3, 3);
mesh(new THREE.PlaneGeometry(80, 60), noLine(new THREE.MeshToonMaterial({ map: woodTex, gradientMap: M('#fff').gradientMap })), LAB, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
const tileTex = canvasTex(512, 512, (c) => { c.fillStyle = '#2c3e57'; c.fillRect(0, 0, 512, 512); c.fillStyle = '#34496a'; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) c.fillRect(i * 128 + 5, j * 128 + 5, 118, 118); });
tileTex.wrapS = tileTex.wrapT = THREE.RepeatWrapping; tileTex.repeat.set(8, 6);
mesh(new THREE.PlaneGeometry(120, 90), noLine(new THREE.MeshBasicMaterial({ map: tileTex })), LAB, [0, 30, -28], [0, 0, 0], 1, false);
// riesige Laborkolben im Hintergrund (Makro-Maßstab)
function flask(parent, p, s, liq) {
  const g = grp(parent, p, [0, 0, 0], s);
  const pts = [[0, 0], [1.6, 0], [1.75, 0.3], [1.5, 1.6], [0.45, 3.0], [0.45, 4.2], [0.55, 4.3], [0, 4.3]].map(([x, y]) => new THREE.Vector2(x, y));
  mesh(new THREE.LatheGeometry(pts, 32), thick(M('#dff3ff', { transparent: true, opacity: 0.35, depthWrite: false }), 0.004), g, [0, 0, 0], [0, 0, 0], 1, false);
  const lp = [[0, 0.05], [1.55, 0.05], [1.7, 0.3], [1.35, 1.3], [0, 1.3]].map(([x, y]) => new THREE.Vector2(x * 0.96, y));
  mesh(new THREE.LatheGeometry(lp, 32), M(liq), g, [0, 0, 0], [0, 0, 0], 1, false);
  return g;
}
flask(LAB, [-11, 0, -14], 2.2, '#ff7b6b'); flask(LAB, [12, 0, -16], 2.6, '#7ad0ff'); flask(LAB, [5, 0, -22], 1.8, '#b7f07b');
// Glas (Makro): Radius 2.4, Höhe 6.4
const JR = 2.4, JH = 6.4;
function makeJar(parent, r, h) {
  const g = grp(parent);
  const glass = thick(MU('#d6f1ff', { transparent: true, opacity: 0.07, depthWrite: false }), 0.0035);
  const pts = [[0, 0], [r * 0.92, 0], [r, r * 0.1], [r, h * 0.82], [r * 0.85, h * 0.92], [r * 0.85, h]].map(([x, y]) => new THREE.Vector2(x, y));
  mesh(new THREE.LatheGeometry(pts, 48), glass, g, [0, 0, 0], [0, 0, 0], 1, false);
  // Glanzstreifen
  for (const [a, w] of [[-0.62, 0.1], [-0.42, 0.04]]) mesh(new THREE.PlaneGeometry(w * r, h * 0.55), noLine(new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.4, depthWrite: false })), g, [Math.sin(a) * r * 1.01, h * 0.45, Math.cos(a) * r * 1.01], [0, a, 0], 1, false);
  mesh(new THREE.TorusGeometry(r * 0.86, r * 0.035, 8, 48), thick(M('#e9f8ff', { transparent: true, opacity: 0.6 }), 0.004), g, [0, h, 0], [Math.PI / 2, 0, 0], 1, false);
  const lid = grp(g, [0, h, 0]);
  mesh(CYL, M('#e8402e'), lid, [0, 0.18 * r / 2.4, 0], [0, 0, 0], [r * 0.93, 0.36 * r / 2.4, r * 0.93]);
  mesh(CYL, M('#ff6a54'), lid, [0, 0.38 * r / 2.4, 0], [0, 0, 0], [r * 0.8, 0.08 * r / 2.4, r * 0.8]);
  for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; mesh(BOX, M('#c22f20'), lid, [Math.sin(a) * r * 0.935, 0.18 * r / 2.4, Math.cos(a) * r * 0.935], [0, a, 0], [0.05 * r / 2.4, 0.3 * r / 2.4, 0.05 * r / 2.4], false); }
  return { g, lid, glass };
}
const JAR = makeJar(LAB, JR, JH);
const MAIN = makeFlea(LAB);
const MATES = [];
for (let i = 0; i < 4; i++) { const f = makeFlea(LAB); f.root.scale.setScalar(0.85); MATES.push(f); }
const MPOS = [[-1.3, 0, -0.9, 0.6], [1.2, 0, -1.1, 2.6], [-0.3, 0, -1.6, 1.4], [1.4, 0, 0.5, 3.5]];
// Verband (für "tut weh")
const BAND = grp(MAIN.head, [0, 0.16, 0]); mesh(new THREE.TorusGeometry(0.2, 0.05, 8, 24), M('#ffffff'), BAND, [0, 0, 0], [Math.PI / 2 - 0.3, 0, 0.2]); mesh(BOX, M('#ffffff'), BAND, [-0.05, 0.12, 0.12], [0.4, 0.3, 0.7], [0.12, 0.05, 0.2]);
// Lichtkegel von oben (Schluss)
const BEAM = mesh(new THREE.CylinderGeometry(1.6, 3.2, 14, 32, 1, true), noLine(new THREE.MeshBasicMaterial({ color: '#fff3c4', transparent: true, opacity: 0.0, depthWrite: false, side: THREE.DoubleSide })), LAB, [0, 7, 0], [0, 0, 0], 1, false);

// ================= SET 2: Labor weit (Mensch-Maßstab) =================
const LABW = set('labw');
mesh(new THREE.PlaneGeometry(30, 30), noLine(M('#3a4e6b')), LABW, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(30, 12), noLine(new THREE.MeshBasicMaterial({ map: (() => { const t = tileTex.clone(); t.repeat.set(5, 2); t.needsUpdate = true; return t; })() })), LABW, [0, 5, -2.2], [0, 0, 0], 1, false);
const TABLE = grp(LABW, [0, 0, -0.6]);
mesh(BOX, M('#c98b55'), TABLE, [0, 0.9, 0], [0, 0, 0], [2.4, 0.08, 0.9]);
for (const x of [-1.1, 1.1]) for (const z of [-0.35, 0.35]) mesh(BOX, M('#8a5a3a'), TABLE, [x, 0.45, z], [0, 0, 0], [0.07, 0.9, 0.07]);
const SJ = makeJar(TABLE, 0.11, 0.3); SJ.g.position.set(0.15, 0.94, 0.1);
const tube = grp(TABLE, [0, 0, 0]); mesh(caps(0.025, 0.16), M('#dff3ff', { transparent: true, opacity: 0.6 }), tube, [0, 0, 0]);
flask(TABLE, [-0.8, 0.94, -0.1], 0.07, '#ff7b6b'); flask(TABLE, [-0.6, 0.94, 0.15], 0.05, '#7ad0ff');
// Regal
mesh(BOX, M('#8a5a3a'), LABW, [0, 1.85, -2.05], [0, 0, 0], [3.4, 0.06, 0.3]);
[-1.3, -0.7, 0.6, 1.3].forEach((x, i) => flask(LABW, [x, 1.88, -2.05], 0.06 + (i % 2) * 0.02, ['#ff7b6b', '#7ad0ff', '#b7f07b', '#ffd23f'][i]));
const PROF = makePerson(LABW, { hood: '#f4f4f4', pants: '#3b4a6b', hair: '#d9d9e0', coat: true, glasses: true, sleeve: '#f4f4f4' });
PROF.root.position.set(-0.15, 0, -1.35);

// ================= SET 3: Zimmer (Beispiele) =================
const ROOM = set('room');
mesh(new THREE.PlaneGeometry(30, 30), noLine(M('#d9b48a')), ROOM, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(30, 12), noLine(M('#f2dcc0')), ROOM, [0, 5, -2.5], [0, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(30, 0.9), noLine(M('#e3c29b')), ROOM, [0, 0.45, -2.49], [0, 0, 0], 1, false);
{ const w = grp(ROOM, [1.4, 1.75, -2.48]); mesh(BOX, M('#ffffff'), w, [0, 0, 0], [0, 0, 0], [1.2, 1.3, 0.06]); mesh(new THREE.PlaneGeometry(1.05, 1.15), noLine(new THREE.MeshBasicMaterial({ map: gradTex([[0, '#7cc7ff'], [1, '#d7f0ff']]) })), w, [0, 0, 0.035]); mesh(BOX, M('#ffffff'), w, [0, 0, 0.04], [0, 0, 0], [0.06, 1.2, 0.03]); mesh(BOX, M('#ffffff'), w, [0, 0, 0.04], [0, 0, 0], [1.1, 0.06, 0.03]); }
const KID = makePerson(ROOM, { hood: '#ffb23f', pants: '#3b4a6b', hair: '#5a3a22' }); KID.root.scale.setScalar(0.72); KID.root.position.set(0.35, 0, 0.2); KID.root.rotation.y = -0.5;
const GUIT = grp(KID.torso, [0.0, 0.25, 0.22], [0, 0, -0.9]);
mesh(SPH, M('#d9893a'), GUIT, [0, -0.12, 0], [0, 0, 0], [0.2, 0.24, 0.07]); mesh(SPH, M('#d9893a'), GUIT, [0, 0.12, 0], [0, 0, 0], [0.15, 0.16, 0.065]); mesh(CYL, M('#1d1b26'), GUIT, [0, -0.02, 0.06], [Math.PI / 2, 0, 0], [0.06, 0.02, 0.06]); mesh(BOX, M('#6b4226'), GUIT, [0, 0.5, 0], [0, 0, 0], [0.06, 0.6, 0.03]); mesh(BOX, M('#4a2c18'), GUIT, [0, 0.84, 0], [0, 0, 0], [0.09, 0.12, 0.04]);
const ADULT = makePerson(ROOM, { hood: '#6b6f80', pants: '#2a2f3d', hair: '#3a3030' }); ADULT.root.position.set(-0.55, 0, -0.3); ADULT.root.rotation.y = 0.7;

// ================= SET 4: Bühne =================
const STAGE = set('stage');
mesh(new THREE.PlaneGeometry(30, 30), noLine(M('#1c1a2a')), STAGE, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(BOX, M('#7a4b9a'), STAGE, [0, 0.25, -1], [0, 0, 0], [5, 0.5, 2.4]);
const curt = M('#b3263a'); for (let i = 0; i < 16; i++) mesh(CYL, curt, STAGE, [-4 + i * 0.52, 3.2, -2.3], [0, 0, 0], [0.3, 6.4, 0.18]);
const SPOT = mesh(new THREE.CylinderGeometry(0.4, 1.3, 6, 32, 1, true), noLine(new THREE.MeshBasicMaterial({ color: '#fff6c8', transparent: true, opacity: 0.18, depthWrite: false, side: THREE.DoubleSide })), STAGE, [0, 3.5, -1], [0, 0, 0], 1, false);
mesh(new THREE.CircleGeometry(1.1, 40), noLine(new THREE.MeshBasicMaterial({ color: '#fff0b0', transparent: true, opacity: 0.35 })), STAGE, [0, 0.51, -1], [-Math.PI / 2, 0, 0], 1, false);
const SINGER = makePerson(STAGE, { hood: '#2bb3a3' }); SINGER.root.position.set(0, 0.5, -1);
const MIC = grp(STAGE, [0.35, 0.5, -0.75]); mesh(CYL, M('#333'), MIC, [0, 0.7, 0], [0, 0, 0], [0.02, 1.4, 0.02]); mesh(SPH, M('#555'), MIC, [0, 1.45, 0], [0, 0, 0], 0.06); mesh(CYL, M('#333'), MIC, [0, 0.02, 0], [0, 0, 0], [0.2, 0.04, 0.2]);
const AUD = []; for (let i = 0; i < 5; i++) { const a = makePerson(STAGE, { hood: '#2a2836', pants: '#1f1d29', hair: '#15141c', skin: '#3a3846', shoe: '#2a2836' }); a.root.position.set(-2.6 + i * 1.3, -0.95, 2.2 + (i % 2) * 0.3); a.root.rotation.y = Math.PI; AUD.push(a); }

// ================= SET 5: Boden (gescheitert) =================
const FAIL = set('fail');
mesh(new THREE.PlaneGeometry(30, 30), noLine(M('#c9b8a6')), FAIL, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(30, 12), noLine(M('#e6d9c9')), FAIL, [0, 5, -2.5], [0, 0, 0], 1, false);
const SAD = makePerson(FAIL, { hood: '#2bb3a3' }); SAD.root.position.set(0, 0, 0);
const PAPER = mesh(new THREE.PlaneGeometry(0.42, 0.56), noLine(new THREE.MeshBasicMaterial({ map: canvasTex(420, 560, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 420, 560); c.fillStyle = '#c9cfd8'; for (let i = 0; i < 8; i++) c.fillRect(50, 70 + i * 50, 320 - (i % 3) * 60, 16); c.strokeStyle = '#1d1b26'; c.lineWidth = 10; c.strokeRect(5, 5, 410, 550); }) })), FAIL, [0.7, 0.01, 0.6], [-Math.PI / 2, 0, 0.4], 1, false);

// ================= SET 6: Riesenglas um Mensch =================
const VOID = set('void');
mesh(new THREE.PlaneGeometry(40, 40), noLine(M('#26314a')), VOID, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(40, 20), noLine(new THREE.MeshBasicMaterial({ map: gradTex([[0, '#0f1424'], [1, '#2c3b5c']]) })), VOID, [0, 6, -5], [0, 0, 0], 1, false);
const BJ = makeJar(VOID, 1.3, 3.1);
const HUM = makePerson(VOID, { hood: '#2bb3a3' });
const HEADLID = grp(HUM.head, [0, 0.27, 0], [0, 0, 0]); mesh(CYL, M('#e8402e'), HEADLID, [0, 0, 0], [0, 0, 0], [0.26, 0.08, 0.26]); mesh(CYL, M('#ff6a54'), HEADLID, [0, 0.05, 0], [0, 0, 0], [0.22, 0.03, 0.22]);
for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2; mesh(BOX, M('#c22f20'), HEADLID, [Math.sin(a) * 0.262, 0, Math.cos(a) * 0.262], [0, a, 0], [0.015, 0.07, 0.015], false); }

// ================= Anker =================
let t = {};
function anchors() {
  t = {
    trotz: at('Trotzdem'), forscher: at('Forscher') - 0.3, spr2: at('springen', 2), klong1: at('Klong', 1), gegen: at('Gegen'),
    spr3: at('springen', 3), klong2: at('Klong', 2), hund: at('Hunderte'), jeder: at('Jeder'), nach: at('Nach'), glas2: at('Glas', 2),
    nichts: at('Nichts'), flohe: at('Flöhe', 2), genau: at('genau'), keinen: at('Keinen'), nicht: at('Nicht', 1), sondern: at('Sondern'),
    dumm: at('Dummer'), e1: at('Einmal', 1), e2: at('Einmal', 2), e3: at('Einmal', 3), seit: at('seitdem'), deckelweg: at('Der', 2),
    sitzt: at('sitzt'), wer: at('Wer'), denn: at('Denn'), weiss: at('weiß'),
  };
  t.end = window.DUR + 1.2;
  t.lid = at('Deckel', 1); t.geschr = at('schraubt', 1);
  HIDECAP = T => T >= t.wer - 0.1 && T < t.denn - 0.1;
  window.t = t;
}
const jumpY = (T, t0, dur, h) => { const p = (T - t0) / dur; return p < 0 || p > 1 ? 0 : hop(p) * h; };
const LIDY = JH + 0.0; // Deckel-Unterkante
// Linien-Overlay (gestrichelt) in Weltkoordinaten
function dashed3(y, x0, x1, z, col, label, a = 1) {
  const [ax, ay] = proj([x0, y, z]), [bx, by] = proj([x1, y, z]);
  alpha(a, () => { ctx.save(); ctx.setLineDash([34, 22]); LN(ax, ay, bx, by, 12, INK); LN(ax, ay, bx, by, 7, col); ctx.restore();
    if (label) { ctx.font = '700 42px Fredoka'; const lw = ctx.measureText(label).width + 50; const lx = clamp(bx, lw + 30, 1050); RR(lx - lw, ay - 105, lw, 70, 20); fs(col, 6); txt(label, lx - lw / 2, ay - 70, 42, '#fff', 'center', 0); } });
}
function tag(text, x, y, size = 64, col = '#ffd23f', rot = -0.06, s = 1) { withT(x, y, rot, s, s, () => txt(text, 0, 0, size, col, 'center', 16)); }

// ================= Szene =================
function SCN(T) {
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  // ----- A: Hook – Riesensprung -----
  if (T < t.trotz) {
    show(LAB); JAR.g.visible = false; MATES.forEach(m => m.root.visible = false); BAND.visible = false; BEAM.material.opacity = 0;
    light({ sky: '#cfe8ff', ground: '#6a5040', hi: 1.6, si: 2.4, dir: [-4, 9, 6], c: [0, 0, 0], box: 8, bg: new THREE.Color('#2c3e57') });
    const j0 = 0.55, jd = 1.9, jh = 14;
    const y = jumpY(T, j0, jd, jh); const pj = clamp((T - j0) / jd, 0, 1);
    MAIN.root.position.set(lerp(-1.5, 1.8, pj), y, 0); MAIN.root.rotation.set(0, -0.3, y > 0.2 ? lerp(0.6, -0.6, pj) : 0);
    MAIN.set({ ext: T < j0 - 0.25 ? 0 : T < j0 ? seg(T, j0 - 0.25, j0) * 0.2 : y > 0.1 ? 1 : 0.1, look: [0.3, 0.8] });
    const cy = Math.max(1.2, y * 0.85);
    cam([1.5, cy + 0.6, 10.5 + y * 0.35], [lerp(0, 2, pj), cy, 0], 42);
    draw3D();
    const sc = backOut((T - (j0 + 0.5)) / 0.3);
    if (T > j0 + 0.5) tag('×100', 540, 560, 170, '#ffd23f', -0.1, sc);
    if (T > j0 + 0.8) alpha(seg(T, j0 + 0.8, j0 + 1.1), () => tag('SEINER GRÖSSE', 540, 700, 66, '#fff', -0.04));
    speedLines(T, 540, 900, pulse(T, j0, j0 + jd * 0.5, 0.2) * 0.7);
    vignetteSoft(0.35);
    return;
  }
  // ----- A2: im Glas gefangen -----
  if (T < t.forscher) {
    show(LAB); JAR.g.visible = true; JAR.lid.visible = true; JAR.lid.position.y = JH; JAR.lid.rotation.y = 0; MATES.forEach(m => m.root.visible = false); BAND.visible = false;
    light({ sky: '#bcd6ff', ground: '#4a3a40', hi: 1.3, si: 2.0, dir: [-4, 9, 6], c: [0, 0, 0], box: 8, bg: new THREE.Color('#2c3e57') });
    MAIN.root.position.set(0, 0, 0.3); MAIN.root.rotation.set(0, -0.5, 0); MAIN.set({ ext: 0, look: [0.2, 1], headUp: 0.35, sad: 0.6, blink: 0.25 });
    const k = seg(T, t.trotz, t.forscher);
    camLerp([[0, 3.5, 14], [0, 3.2, 0], 40], [[0.6, 1.5, 5.6], [0, 1.4, 0], 40], k);
    draw3D(); flash(T, t.trotz, 0.18);
    vignetteSoft(0.45);
    return;
  }
  // ----- B: Forscher füllt Flöhe ein, schraubt zu -----
  if (T < t.klong1 - 0.55) {
    show(LABW);
    light({ sky: '#dfefff', ground: '#6a5a60', hi: 1.6, si: 2.2, dir: [-3, 7, 5], c: [0, 1, -0.6], box: 4, bg: new THREE.Color('#2c3e57') });
    const t1 = t.forscher + 0.2, t2 = t.lid - 0.3;
    const pour = pulse(T, t1, t2, 0.35), screw = seg(T, t2, t2 + 0.9);
    pose(PROF, { armR: [lerp(0.2, 1.2, pour), 0.15, lerp(0.2, 1.2, pour)], armL: [lerp(0.1, 1.25, screw), -0.1, lerp(0.2, 1.4, screw)], lean: 0.18, head: [0.35, 0, 0] });
    PROF.root.rotation.y = 0;
    SJ.lid.position.y = 0.3 + 0.06 * (1 - screw); SJ.lid.visible = T > t2 - 0.4; SJ.lid.rotation.y = screw * 6;
    tube.visible = pour > 0.05; PROF.hand[1].updateWorldMatrix(true, false);
    const hp = new THREE.Vector3().setFromMatrixPosition(PROF.hand[1].matrixWorld); tube.position.copy(TABLE.worldToLocal(hp)).add(new THREE.Vector3(0, 0.05, 0.05)); tube.rotation.set(0, 0, lerp(0, 2.0, pour));
    const k = lin(T, t.forscher, t.klong1);
    camLerp([[1.3, 1.55, 3.0], [0.0, 1.15, -0.8], 40], [[0.8, 1.35, 2.1], [0.1, 1.08, -0.6], 38], ease(k));
    draw3D(); flash(T, t.forscher, 0.18);
    if (T > t1 + 0.2 && T < t2 + 0.3) { const [x, y] = proj([0.15, 1.4, -0.5]); alpha(pulse(T, t1 + 0.2, t2 + 0.3, 0.15), () => tag('FLÖHE', x + 200, y + 40, 64, '#ffd23f', -0.08)); }
    vignetteSoft(0.3);
    return;
  }
  // ----- C: Klong – Sprünge gegen den Deckel -----
  if (T < t.nach) {
    show(LAB); JAR.g.visible = true; JAR.lid.visible = true; JAR.lid.position.y = JH; MATES.forEach(m => m.root.visible = true); BEAM.material.opacity = 0;
    light({ sky: '#cfe8ff', ground: '#5a4a50', hi: 1.5, si: 2.3, dir: [-4, 9, 6], c: [0, 0, 0], box: 8, bg: new THREE.Color('#2c3e57') });
    const H1 = LIDY - 1.25; // Sprunghöhe bis Deckel
    // Hauptfloh: Sprünge zu klong1, klong2, dann Rhythmus
    const hits = [t.klong1, t.klong2]; for (let k = 0; k < 9; k++) hits.push(t.hund + 0.1 + k * 0.55);
    let y = 0, ext = 0, hitNow = -1;
    for (const h of hits) { const up = 0.42, dn = 0.35; if (T >= h - up && T < h) { y = H1 * easeOut((T - (h - up)) / up); ext = 1; } else if (T >= h && T < h + dn) { y = H1 * (1 - easeIn((T - h) / dn)); ext = 0.3; hitNow = h; } }
    const hurt = T >= t.jeder;
    if (hurt) { y = 0; ext = 0; }
    MAIN.root.position.set(0.2, y, 0.4); MAIN.root.rotation.set(0, -0.4, hitNow > 0 && T - hitNow < 0.15 ? -0.3 : 0); BAND.visible = hurt;
    MAIN.set({ ext, look: [0.2, 1], headUp: hurt ? 0.15 : 0.3, sad: hurt ? 1 : (T > t.klong1 ? 0.5 : 0), blink: hurt ? 0.45 : 0 });
    MATES.forEach((m, i) => { const [x, , z, ph] = MPOS[i]; const per = 0.9 + i * 0.13; const p = ((T - t.spr2 + ph) / per) % 1; const on = T > t.spr2 && !hurt; const yy = on ? hop(p) * (H1 + 0.1) : 0; m.root.position.set(x, Math.min(yy, H1 + 0.05), z); m.root.rotation.set(0, i * 1.3, 0); m.set({ ext: on && p > 0.05 && p < 0.95 ? 1 : 0, look: [0, 1], headUp: 0.3, sad: 0.4 }); });
    const shake = hitNow > 0 && T - hitNow < 0.2 ? 0.12 : 0;
    let A, B, k;
    if (T < t.hund) { k = lin(T, t.klong1 - 0.55, t.hund); A = [[0.5, 3.6, 11.5], [0, 3.6, 0], 42]; B = [[1.2, 4.0, 10.5], [0, 3.9, 0], 42]; }
    else if (T < t.jeder) { k = lin(T, t.hund, t.jeder); A = [[-3, 6.5, 10], [0, 3.4, 0], 44]; B = [[-2.5, 6.8, 9.5], [0, 3.4, 0], 44]; }
    else { k = lin(T, t.jeder, t.nach); A = [[1.6, 1.3, 4.3], [0.3, 0.9, 0.4], 36]; B = [[1.3, 1.2, 3.6], [0.3, 0.9, 0.4], 36]; }
    camLerp(A, B, ease(k), shake, T);
    draw3D();
    if (hitNow > 0 && T - hitNow < 0.45 && T < t.jeder) { const [x, yy] = proj([0.2, LIDY, 0.4]); impactStar(x, yy + 20, backOut((T - hitNow) / 0.18) * 0.85, 'KLONG!'); }
    if (T >= t.hund && T < t.jeder) { const n = Math.floor(lerp(12, 347, easeIn(lin(T, t.hund, t.jeder - 0.2)))); tag('×' + n, 760, 1180, 120, '#ffd23f', -0.1, 1 + 0.05 * Math.sin(T * 30)); }
    if (hurt) { const [x, yy] = proj(MAIN.head); dizzy(x, yy - 170, T, 1.3); alpha(seg(T, t.jeder + 0.3, t.jeder + 0.6), () => tag('AUA.', x + 200, yy - 300, 80, '#ffffff', 0.08)); }
    flash(T, t.klong1 - 0.55, 0.18); if (Math.abs(T - t.hund) < 0.2) flash(T, t.hund, 0.15); flash(T, t.jeder, 0.15);
    vignetteSoft(0.35);
    return;
  }
  // ----- D: Deckel ab, Glas offen, Flöhe springen nur bis zur Grenze -----
  if (T < t.dumm) {
    show(LAB); JAR.g.visible = true; MATES.forEach(m => m.root.visible = true); BAND.visible = false;
    const off = seg(T, t.nach + 0.3, t.nach + 1.6), away = seg(T, t.nach + 1.4, t.glas2 + 0.3);
    JAR.lid.position.set(away * 7, JH + off * 1.2 + away * 6, -away * 2); JAR.lid.rotation.set(away * 0.8, off * 8, away * 0.5);
    JAR.lid.visible = away < 0.99;
    const warm = seg(T, t.glas2 - 0.2, t.nichts);
    light({ sky: '#fff1cf', ground: '#5a4a50', hi: 1.5 + warm * 0.3, sunCol: '#fff0d0', si: 2.3, dir: [-2, 10, 4], c: [0, 0, 0], box: 8, bg: new THREE.Color('#2c3e57') });
    BEAM.material.opacity = warm * 0.22;
    const H1 = LIDY - 1.25;
    const go = T > t.genau - 0.2;
    MATES.forEach((m, i) => { const [x, , z, ph] = MPOS[i]; const per = 0.95 + i * 0.12; const p = ((T - t.genau + ph) / per) % 1; const yy = go ? hop(Math.max(0, p)) * H1 : 0; m.root.position.set(x, yy, z); m.root.rotation.set(0, i * 1.3, 0); m.set({ ext: go && p > 0.05 && p < 0.95 ? 1 : 0, look: [0, 1], headUp: 0.3 }); });
    const pm = ((T - t.genau) / 1.0) % 1; const yy = go && T < t.sondern ? hop(Math.max(0, pm)) * H1 : 0;
    MAIN.root.position.set(0.2, yy, 0.4); MAIN.root.rotation.set(0, -0.4, 0);
    MAIN.set({ ext: go && T < t.sondern && pm > 0.05 && pm < 0.95 ? 1 : 0, look: [0, 1], headUp: T >= t.sondern ? 0.45 : 0.3, sad: T >= t.sondern ? 0.7 : 0 });
    let A, B, k;
    if (T < t.flohe) { k = lin(T, t.nach, t.flohe); A = [[0, 13, 9], [0, 4, 0], 44]; B = [[0, 12, 6], [0, 2.5, 0], 44]; }
    else if (T < t.nicht) { k = lin(T, t.flohe, t.nicht); A = [[-1, 4.2, 12.5], [0, 4.1, 0], 42]; B = [[-0.5, 4.2, 11.5], [0, 4.1, 0], 42]; }
    else if (T < t.sondern) { k = lin(T, t.nicht, t.sondern); A = [[0, 6, 13], [0, 6.0, 0], 46]; B = [[0, 6.5, 13.5], [0, 6.5, 0], 46]; }
    else { k = lin(T, t.sondern, t.dumm); A = [[2.4, 0.4, 7.4], [0.2, 2.9, 0.3], 64]; B = [[2.1, 0.4, 6.8], [0.2, 3.0, 0.3], 64]; MATES.forEach(m => m.root.visible = false); }
    camLerp(A, B, ease(k));
    draw3D();
    if (T > t.nach && T < t.nach + 1.5) { tag('3 TAGE SPÄTER', 540, 420, 76, '#ffffff', -0.03, backOut((T - t.nach) / 0.3)); }
    if (T > t.glas2 && T < t.flohe) { alpha(pulse(T, t.glas2, t.flohe, 0.2), () => tag('OFFEN!', 540, 1180, 120, '#7dff8a', -0.08, backOut((T - t.glas2) / 0.3))); }
    if (T >= t.flohe) { dashed3(LIDY - 1.25 + 1.0, -JR - 0.4, JR + 0.4, 0, '#e8402e', T < t.nicht ? 'GRENZE' : null, seg(T, t.flohe, t.flohe + 0.3)); }
    if (T >= t.keinen && T < t.nicht) { const [, y] = proj([0, LIDY + 0.3, 0]); tag('0 cm höher', 540, y - 80, 90, '#ffd23f', -0.06, backOut((T - t.keinen) / 0.25)); }
    if (T >= t.nicht && T < t.sondern) { // Geister-Sprung: könnten x100
      const p = lin(T, t.nicht, t.sondern - 0.1); const [x, y] = proj([0.2, lerp(0, 16, easeOut(p)), 0.4]);
      alpha(0.6 * (1 - p * 0.5), () => { C(x, y, 40); fs('rgba(255,255,255,0.4)', 6, '#fff'); });
      tag('KÖNNTEN: ×100', 540, 520, 84, '#7dff8a', -0.05, backOut((T - t.nicht) / 0.3));
    }
    flash(T, t.nach, 0.2); flash(T, t.flohe, 0.12); flash(T, t.sondern, 0.12);
    vignetteSoft(0.35);
    return;
  }
  // ----- E: "Dummer Floh, denkst du?" (Freeze, entsättigt) -----
  if (T < t.e1) {
    show(LAB); BEAM.material.opacity = 0.1; JAR.lid.visible = false;
    MAIN.root.position.set(0.2, 0, 0.4); MAIN.set({ ext: 0, look: [0.6, 0.3], headUp: 0.1, sad: 0.2 });
    const k = lin(T, t.dumm, t.e1);
    camLerp([[1.0, 1.25, 3.4], [0.4, 1.0, 0.4], 34], [[0.8, 1.15, 2.6], [0.4, 1.0, 0.4], 34], ease(k));
    draw3D({ gray: 0.85, contrast: 1.1 });
    flash(T, t.dumm, 0.15, '#000');
    vignetteSoft(0.6);
    return;
  }
  // ----- F: Beispiele -----
  if (T < t.seit) {
    if (T < t.e2) { // "Das ist nichts für dich"
      show(ROOM); light({ sky: '#fff4e0', ground: '#b08a6a', hi: 1.5, si: 2.0, dir: [3, 7, 5], c: [0, 0, 0], box: 4, bg: new THREE.Color('#f2dcc0') });
      pose(KID, { armL: [0.9, -0.2, 1.3], armR: [0.7, 0.3, 1.0], head: [0.25, 0, 0] });
      const pt = seg(T, t.e1 + 0.6, t.e1 + 0.9);
      pose(ADULT, { armL: [lerp(0.05, 1.45, pt), 0.1, 0.05], armR: [0.1, 0.1, 0.4], head: [0.15, 0, 0], lean: 0.05 });
      const k = lin(T, t.e1, t.e2); camLerp([[0.6, 1.3, 4.6], [-0.05, 0.95, 0], 38], [[0.5, 1.25, 4.0], [-0.05, 0.95, 0], 38], ease(k));
      draw3D();
      if (T > t.e1 + 0.7) { const [x, y] = proj(ADULT.head, 0.35); withT(0, 0, 0, 1, 1, () => { const s = backOut((T - t.e1 - 0.7) / 0.25); withT(clamp(x + 120, 370, 710), Math.max(y - 170, 400), 0, s, s, () => bubble(0, 0, 680, 190, -120, 150, 'Das ist nichts\nfür dich.', 58)); }); }
    } else if (T < t.e3) { // ausgelacht
      show(STAGE); light({ sky: '#ffe7c4', ground: '#2a2040', hi: 0.9, sunCol: '#fff2c4', si: 2.8, dir: [0, 9, 2], c: [0, 0.5, -1], box: 4, bg: new THREE.Color('#1c1a2a') });
      pose(SINGER, { armL: [0.2, 0.1, 0.4], armR: [0.6, 0.3, 1.6], head: [0.35, 0, 0], lean: 0.12 });
      AUD.forEach((a, i) => { const b = Math.abs(Math.sin(T * 9 + i * 1.7)); pose(a, { armL: [0.4 + b * 0.5, 0.3, 1.6], armR: [0.3, 0.2, 1.4], lean: -0.1 - b * 0.15, y: b * 0.04 }); });
      const k = lin(T, t.e2, t.e3); camLerp([[0, 2.5, 6.8], [0, 1.3, -1], 40], [[0, 2.4, 6.0], [0, 1.35, -1], 40], ease(k));
      draw3D();
      for (let i = 0; i < 6; i++) { const a = seg(T, t.e2 + 0.5 + i * 0.12, t.e2 + 0.7 + i * 0.12); const x = [170, 900, 260, 820, 140, 940][i], y = [1150, 1080, 1420, 1360, 760, 700][i]; alpha(a, () => tag(i % 2 ? 'HAHA' : 'HA', x, y + Math.sin(T * 12 + i) * 14, 80 + (i % 3) * 10, '#ffd23f', (i % 2 ? 0.15 : -0.15))); }
      const [sx, sy] = proj(SINGER.head); sweat(sx + 70, sy - 40, 0.9);
    } else { // gescheitert
      show(FAIL); light({ sky: '#e6eeff', ground: '#7a6a60', hi: 1.3, si: 1.6, dir: [3, 8, 5], c: [0, 0, 0], box: 4, bg: new THREE.Color('#e6d9c9') });
      const st = at('gescheitert') - 0.1;
      pose(SAD, { crouch: 0.74, legL: [1.25, 2.2], legR: [1.15, 2.1], armL: [1.0, -0.25, 0.5], armR: [1.0, -0.25, 0.5], head: [0.65, 0, 0], lean: 0.5 });
      const k = lin(T, t.e3, t.seit); camLerp([[1.6, 1.7, 4.4], [0.25, 0.5, 0.2], 40], [[1.3, 1.5, 3.6], [0.3, 0.45, 0.3], 40], ease(k), T > st && T < st + 0.25 ? 0.03 : 0, T);
      draw3D({ gray: 0.2 });
      if (T > st) { const [x, y] = proj([0.7, 0.01, 0.6]); const sp = backOut((T - st) / 0.25); withT(x, y - 40, -0.25, 1.6 - 0.6 * sp, 1.6 - 0.6 * sp, () => { RR(-230, -70, 460, 140, 14); ctx.fillStyle = 'rgba(255,255,255,0.85)'; ctx.fill(); fs(null, 10, '#e8402e'); txt('ABGELEHNT', 0, 4, 70, '#e8402e', 'center', 0); }); }
    }
    flash(T, t.e1, 0.2); flash(T, t.e2, 0.15); flash(T, t.e3, 0.15);
    return;
  }
  // ----- G: Mensch im Riesenglas, Deckel weg, Deckel im Kopf -----
  if (T < t.denn) {
    show(VOID); light({ sky: '#bcd0ff', ground: '#2a3048', hi: 1.3, sunCol: '#fff0d8', si: 2.4, dir: [-2, 8, 5], c: [0, 1, 0], box: 4, bg: new THREE.Color('#141a2c') });
    const gone = seg(T, t.deckelweg, t.deckelweg + 0.9);
    BJ.glass.opacity = 0.2 * (1 - gone); BJ.g.visible = gone < 0.99; BJ.lid.visible = false;
    const toHead = seg(T, t.sitzt - 0.1, t.sitzt + 0.4);
    HEADLID.visible = T > t.sitzt - 0.1; const lp = backOut((T - t.sitzt + 0.1) / 0.4); HEADLID.scale.setScalar(clamp(lp, 0, 1.2)); HEADLID.position.y = 0.27 + (1 - clamp(lp, 0, 1)) * 0.6;
    const per = 0.9; const ph = ((T - t.seit) / per) % 1; const jumping = T < t.sitzt - 0.1;
    const jy = jumping ? hop(ph) * 0.55 : 0;
    pose(HUM, jy > 0.05 ? { y: jy, armL: [0.3, 2.6, 0.2], armR: [0.3, 2.6, 0.2], legL: [0.4, 0.7], legR: [0.2, 0.6] } : { crouch: jumping ? 0.08 : 0, armL: [0.05, 0.12, 0.15], armR: [0.05, 0.12, 0.15], head: [toHead > 0 ? -0.1 : 0.1, 0, 0] });
    const k = lin(T, t.seit, t.denn);
    if (T < t.sitzt) camLerp([[0, 2.0, 6.8], [0, 1.6, 0], 40], [[0, 1.9, 6.0], [0, 1.6, 0], 40], ease(lin(T, t.seit, t.sitzt)));
    else camLerp([[0, 1.9, 6.0], [0, 1.6, 0], 40], [[0.3, 1.9, 2.6], [0, 1.65, 0], 38], ease(lin(T, t.sitzt, t.sitzt + 1.0)));
    draw3D({ gray: T < t.deckelweg ? 0.15 : 0 });
    if (T < t.sitzt) dashed3(2.25, -1.6, 1.6, 0, '#e8402e', T < t.deckelweg ? 'DEINE GRENZE' : null, (1 - toHead) * seg(T, t.seit, t.seit + 0.3));
    if (T > t.deckelweg && T < t.sitzt) alpha(pulse(T, t.deckelweg + 0.2, t.sitzt, 0.2), () => tag('KEIN DECKEL MEHR', 540, 480, 72, '#7dff8a', -0.04));
    if (T >= t.wer - 0.1) ctaCard(T, t.wer - 0.1, 'Wer hat dir deinen', 'Deckel aufgesetzt?', 'Schreib es in die Kommentare');
    flash(T, t.seit, 0.2);
    vignetteSoft(0.4);
    return;
  }
  // ----- H: Schluss – offenes Glas, Floh schaut ins Licht -----
  {
    show(LAB); JAR.g.visible = true; JAR.lid.visible = false; MATES.forEach(m => m.root.visible = false); BAND.visible = false;
    light({ sky: '#fff1cf', ground: '#6a5040', hi: 1.8, sunCol: '#ffe6b0', si: 2.6, dir: [-1, 10, 3], c: [0, 0, 0], box: 8, bg: new THREE.Color('#33405a') });
    BEAM.material.opacity = 0.28;
    MAIN.root.position.set(0, 0, 0.3); MAIN.root.rotation.set(0, -0.3, 0); MAIN.set({ ext: lerp(0, 0.25, seg(T, t.weiss, t.weiss + 0.6)), look: [0, 1], headUp: 0.55, blink: 0 });
    const p = lin(T, t.denn, t.end);
    camLerp([[1.0, 1.0, 4.2], [0.1, 1.3, 0.3], 38], [[0, 11, 4.0], [0, 1.0, 0.3], 44], easeIn(p) * 0.9 + p * 0.1);
    draw3D();
    flash(T, t.denn, 0.25);
    fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
  }
}
SCENE = SCN;
await boot('../vo/floh.json'); anchors(); window.ready = true;
