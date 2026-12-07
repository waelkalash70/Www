/* LEKTION 02 – DAS SEIL (Elefant am Pflock) – 3D Clean-Cel */
import { THREE, M, MU, flatM, noLine, thick, mesh, grp, BOX, SPH, CYL, CONE, caps, canvasTex, gradTex, light, cam, camLerp, proj, set, show, draw3D,
  makePerson, pose, walkPose, makeElephant, acacia, cloud, skyDome, scene, stick, textPlane } from './lib3d.js';
HUDNR = '02'; HUDTITLE = 'DAS SEIL';

// ================= SET: Savanne =================
const SAV = set('sav');
const skyMat = noLine(new THREE.MeshBasicMaterial({ map: gradTex([[0, '#5fb6f0'], [0.55, '#bfe4f7'], [1, '#ffe9c2']]), side: THREE.BackSide, depthWrite: false }));
mesh(new THREE.SphereGeometry(150, 32, 16), skyMat, SAV, [0, 0, 0], [0, 0, 0], 1, false);
mesh(new THREE.CircleGeometry(140, 48), noLine(M('#d8b46a')), SAV, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
for (let i = 0; i < 40; i++) { const a = hash(i) * Math.PI * 2, r = 3 + hash(i + 9) * 25; const g = grp(SAV, [Math.cos(a) * r, 0, Math.sin(a) * r - 6]); for (let k = 0; k < 3; k++) mesh(CONE, M(i % 2 ? '#b99a4e' : '#c7a957'), g, [k * 0.08 - 0.08, 0.15, 0], [0, 0, (k - 1) * 0.3], [0.04, 0.35, 0.04], false); }
for (let i = 0; i < 7; i++) mesh(SPH, M(i % 2 ? '#c49a6a' : '#b98d5e'), SAV, [-60 + i * 20, -3, -70 - (i % 3) * 8], [0, 0, 0], [18, 9 + (i % 3) * 3, 8], false);
const TREE = acacia(SAV, [3.4, 0, -1.2], 1.0);
acacia(SAV, [-12, 0, -18], 1.6); acacia(SAV, [16, 0, -26], 2.0); acacia(SAV, [-28, 0, -40], 2.2);
cloud(SAV, [-14, 22, -60], 4); cloud(SAV, [18, 26, -70], 5);
const SUN = mesh(SPH, noLine(flatM('#fff6c8')), SAV, [20, 30, -100], [0, 0, 0], 7, false);
const STARS = grp(SAV); for (let i = 0; i < 60; i++) mesh(SPH, noLine(flatM('#ffffff')), STARS, [(hash(i) - 0.5) * 220, 20 + hash(i + 4) * 60, -100 - hash(i + 2) * 20], [0, 0, 0], 0.25, false);
const MOON = mesh(SPH, noLine(flatM('#fffbe6')), SAV, [-25, 35, -100], [0, 0, 0], 5, false);
// Elefanten
const BIG = makeElephant(SAV); BIG.root.position.set(0, 0, 0);
const BABY = makeElephant(SAV, { baby: true, col: '#a8b1bd' }); BABY.root.scale.setScalar(0.42);
// Pflock + Seil
const STAKE = grp(SAV, [-2.6, 0, 0.9]);
mesh(CYL, M('#8a5a3a'), STAKE, [0, 0.22, 0], [0, 0, 0], [0.06, 0.5, 0.06]); mesh(CONE, M('#a8703a'), STAKE, [0, 0.5, 0], [0, 0, 0], [0.07, 0.08, 0.07]);
mesh(CYL, M('#6b4226'), STAKE, [0, 0.02, 0], [0, 0, 0], [0.16, 0.04, 0.16], false);
const ROPE = mesh(CYL, M('#e8d6a8'), SAV, [0, 0, 0]); const ROPE2 = mesh(CYL, M('#e8d6a8'), SAV, [0, 0, 0]);
const ANK = mesh(new THREE.TorusGeometry(0.27, 0.035, 8, 24), M('#e8d6a8'), BIG.legs[2], [0, -0.85, 0], [Math.PI / 2, 0, 0]);
const ANKB = mesh(new THREE.TorusGeometry(0.27, 0.06, 8, 24), M('#e8d6a8'), BABY.legs[2], [0, -0.85, 0], [Math.PI / 2, 0, 0]);
const _p = new THREE.Vector3();
function ropeTo(E, babyRope, sag = 0.15) {
  const leg = E.legs[2]; leg.updateWorldMatrix(true, false); _p.set(0, -0.85, 0.27); leg.localToWorld(_p);
  STAKE.updateWorldMatrix(true, false); const s = new THREE.Vector3(0, 0.38, 0); STAKE.localToWorld(s);
  const m = [(_p.x + s.x) / 2, (_p.y + s.y) / 2 - sag, (_p.z + s.z) / 2];
  const r = babyRope ? 0.03 : 0.022;
  stick(ROPE, [_p.x, _p.y, _p.z], m, r); stick(ROPE2, m, [s.x, s.y, s.z], r);
}
function sky(day) { // day 1 = Tag, 0 = Nacht
  skyMat.color.setRGB(lerp(0.12, 1, day), lerp(0.14, 1, day), lerp(0.3, 1, day));
  SUN.visible = day > 0.5; STARS.visible = day < 0.5; MOON.visible = day < 0.5;
}

// ================= SET: Klassenzimmer =================
const CLS = set('class');
mesh(new THREE.PlaneGeometry(30, 30), noLine(M('#c9a27a')), CLS, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(30, 12), noLine(M('#e8e0c8')), CLS, [0, 5, -3], [0, 0, 0], 1, false);
const BOARD = grp(CLS, [0, 1.9, -2.95]); mesh(BOX, M('#8a5a3a'), BOARD, [0, 0, 0], [0, 0, 0], [3.2, 1.5, 0.05]);
mesh(new THREE.PlaneGeometry(3.0, 1.3), noLine(new THREE.MeshBasicMaterial({ map: canvasTex(900, 390, (c) => { c.fillStyle = '#2f5a45'; c.fillRect(0, 0, 900, 390); c.fillStyle = 'rgba(255,255,255,0.85)'; c.font = '700 90px Fredoka'; c.textAlign = 'center'; c.fillText('7 × 8 = ?', 450, 160); c.font = '600 60px Fredoka'; c.fillText('√144 = ?', 450, 290); }) })), BOARD, [0, 0, 0.03]);
const DESK = grp(CLS, [0, 0, 0.2]);
mesh(BOX, M('#d9a066'), DESK, [0, 0.72, 0], [0, 0, 0], [1.1, 0.05, 0.6]); for (const x of [-0.5, 0.5]) for (const z of [-0.25, 0.25]) mesh(BOX, M('#7a7f8c'), DESK, [x, 0.36, z], [0, 0, 0], [0.04, 0.72, 0.04]);
const TEST = mesh(new THREE.PlaneGeometry(0.34, 0.45), noLine(new THREE.MeshBasicMaterial({ map: canvasTex(340, 450, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 340, 450); c.fillStyle = '#c9cfd8'; for (let i = 0; i < 7; i++) c.fillRect(30, 60 + i * 50, 200 - (i % 3) * 40, 14); c.strokeStyle = '#e8402e'; c.lineWidth = 12; c.beginPath(); c.arc(270, 90, 55, 0, 7); c.stroke(); c.fillStyle = '#e8402e'; c.font = '700 90px Fredoka'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('5', 270, 95); }) })), DESK, [0.1, 0.75, 0.05], [-Math.PI / 2, 0, 0.15], 1, false);
const KID = makePerson(CLS, { hood: '#e8a33f', hair: '#3a2a20' }); KID.root.scale.setScalar(0.78); KID.root.position.set(0, 0, -0.35);
const CHAIR = grp(CLS, [0, 0, -0.35]); mesh(BOX, M('#7a7f8c'), CHAIR, [0, 0.45, 0], [0, 0, 0], [0.45, 0.04, 0.42]);

// ================= SET: Schulhof (Teen allein) =================
const YARD = set('yard');
mesh(new THREE.PlaneGeometry(40, 40), noLine(M('#a9aeb8')), YARD, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(40, 14), noLine(M('#d36b4e')), YARD, [0, 3, -6], [0, 0, 0], 1, false);
for (let i = 0; i < 6; i++) mesh(BOX, M('#f2e6c9'), YARD, [-7 + i * 2.8, 2.6, -5.95], [0, 0, 0], [1.2, 1.4, 0.05]);
const TEEN = makePerson(YARD, { hood: '#5a6b8a', hair: '#2a2230' }); TEEN.root.scale.setScalar(0.95); TEEN.root.position.set(1.6, 0, 0.6); TEEN.root.rotation.y = -0.6;
const GROUP = [['#ff7a6b', -1.6, -1.4, 0.6], ['#ffd23f', -0.8, -1.9, -0.3], ['#7ad0ff', -0.4, -1.2, -1.6], ['#b7f07b', -1.3, -2.4, 2.5]].map(([c, x, z, r]) => { const p = makePerson(YARD, { hood: c, hair: '#3a2a20' }); p.root.position.set(x, 0, z); p.root.rotation.y = r; return p; });

// ================= SET: Erwachsener mit Seil =================
const ADU = set('adult');
mesh(new THREE.PlaneGeometry(40, 40), noLine(M('#2f3a55')), ADU, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(40, 20), noLine(new THREE.MeshBasicMaterial({ map: gradTex([[0, '#121828'], [1, '#34466a']]) })), ADU, [0, 6, -5], [0, 0, 0], 1, false);
const MAN = makePerson(ADU, { hood: '#2bb3a3' });
const PEG = grp(ADU, [-0.9, 0, 0.5]); mesh(CYL, M('#8a5a3a'), PEG, [0, 0.12, 0], [0, 0, 0], [0.035, 0.26, 0.035]); mesh(CYL, M('#6b4226'), PEG, [0, 0.01, 0], [0, 0, 0], [0.09, 0.02, 0.09], false);
const MROPE = mesh(CYL, M('#e8d6a8'), ADU, [0, 0, 0]);
const MANK = mesh(new THREE.TorusGeometry(0.09, 0.018, 8, 20), M('#e8d6a8'), MAN.kn[1], [0, -0.33, 0], [Math.PI / 2, 0, 0]);
function manRope() { const k = MAN.kn[1]; k.updateWorldMatrix(true, false); const a = new THREE.Vector3(-0.08, -0.33, 0); k.localToWorld(a); PEG.updateWorldMatrix(true, false); const b = new THREE.Vector3(0, 0.2, 0); PEG.localToWorld(b); stick(MROPE, [a.x, a.y, a.z], [b.x, b.y, b.z], 0.012); return [a, b]; }

// ================= Anker =================
let t = {};
function anchors() {
  t = { baum: at('Er', 1), seil: at('Aber', 1), klein: at('Als'), gezogen: at('gezogen'), tagelang: at('Tagelang'), bis: at('Bis'),
    pflock: at('Der', 1), irgend: at('Irgendwann'), jahre: at('Jahre'), ruck: at('Ein', 1), aber2: at('Aber', 2), spuert: at('Er', 6),
    nicht: at('Nicht', 2), erinnerung: at('Die', 1), dumm: at('Dummer'), mit12: at('zwölf') - 0.2, mit16: at('sechzehn') - 0.15, heute: at('Heute'),
    dasselbe: at('dasselbe') - 0.6, nur: at('Nur'), welches: at('Welches'), denn: at('Denn') };
  t.e1 = t.mit12; t.end = window.DUR + 1.2; t.staerker = at('stärker'); t.fliegt = at('fliegt');
  HIDECAP = T => T >= t.welches - 0.1 && T < t.denn - 0.1;
  window.t = t;
}
function tag(text, x, y, size = 64, col = '#ffd23f', rot = -0.06, s = 1) { withT(x, y, rot, s, s, () => txt(text, 0, 0, size, col, 'center', 16)); }
function redX(x, y, s) { withT(x, y, 0, s, s, () => { LN(-70, -70, 70, 70, 34, INK); LN(70, -70, -70, 70, 34, INK); LN(-70, -70, 70, 70, 22, '#e8402e'); LN(70, -70, -70, 70, 22, '#e8402e'); }); }
const DAY = { sky: '#fff6e0', ground: '#a08050', hi: 1.6, sunCol: '#fff0d0', si: 2.4, dir: [6, 10, 7], c: [0, 0, 0], box: 7 };

function SCN(T) {
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  // ===== A–C: Gegenwart, Savanne =====
  if (T < t.klein) {
    show(SAV); sky(1); light(DAY);
    BIG.root.visible = true; BABY.root.visible = false; BIG.root.scale.setScalar(1); BIG.root.position.set(0, 0, 0); BIG.root.rotation.y = 0;
    STAKE.position.set(-2.6, 0, 0.9); STAKE.rotation.set(0, 0, 0); ROPE.visible = ROPE2.visible = T >= t.seil; ANK.visible = T >= t.seil; ANKB.visible = false;
    TREE.position.set(3.4, 0, -1.2); TREE.rotation.set(0, 0, 0);
    if (T < t.baum) {
      BIG.set({ T, look: [0.3, 0.2], flap: Math.sin(T * 3) * 0.3 + 0.3, trunkUp: 0.2 });
      const k = lin(T, 0, t.baum);
      camLerp([[-1.5, 0.4, 7.5], [0.4, 2.0, 0], 46], [[-0.6, 0.3, 6.0], [0.4, 2.2, 0], 48], ease(k));
      draw3D();
      tag('5 TONNEN', 540, 520, 130, '#ffd23f', -0.08, backOut((T - 0.9) / 0.3) * (T > 0.9));
      speedLines(T, 540, 900, pulse(T, 0, 0.6, 0.2) * 0.6);
    } else if (T < t.seil) { // Baum ausreißen
      const grab = seg(T, t.baum + 0.3, t.baum + 0.9), rip = seg(T, t.baum + 1.0, t.baum + 1.8);
      BIG.root.rotation.y = -0.15;
      BIG.set({ T, curl: grab * 1.5, trunkUp: rip * 1.2, flap: rip * 0.8, look: [0.6, 0.4], pull: rip * 0.6 });
      TREE.position.set(3.4 + rip * 0.4, rip * 2.6, -1.2); TREE.rotation.set(0, 0, rip * 0.7);
      const k = lin(T, t.baum, t.seil);
      camLerp([[-2.0, 2.2, 10.5], [1.8, 2.4, -0.5], 44], [[-1.5, 2.0, 9.5], [1.8, 2.8, -0.5], 44], ease(k), rip > 0.1 && rip < 0.9 ? 0.06 : 0, T);
      draw3D();
      if (rip > 0.2) { const [x, y] = proj([3.4, 0.2, -1.2]); impactStar(x, y, backOut((T - t.baum - 1.05) / 0.2) * 0.7, 'RAUS!', '#ffd23f'); }
      flash(T, t.baum, 0.15);
    } else { // dünnes Seil
      BIG.set({ T, look: [-0.2, 0], flap: 0.2 }); ropeTo(BIG, false, 0.12);
      const k = lin(T, t.seil, t.klein);
      camLerp([[-1.6, 1.4, 7.2], [-1.6, 0.5, 0.7], 44], [[-1.6, 1.2, 6.4], [-1.6, 0.45, 0.7], 44], ease(k));
      draw3D();
      const [x, y] = proj([-2.0, 0.28, 0.85]);
      tag('NUR 1 cm', clamp(x, 260, 820), y - 220, 96, '#ffd23f', -0.06, backOut((T - t.seil - 0.6) / 0.3) * (T > t.seil + 0.6));
      flash(T, t.seil, 0.15);
    }
    vignetteSoft(0.3);
    return;
  }
  // ===== D–E: Rückblende Baby (sepia) =====
  if (T < t.jahre) {
    show(SAV); BIG.root.visible = false; BABY.root.visible = true; ROPE.visible = ROPE2.visible = true; ANK.visible = false; ANKB.visible = true;
    TREE.position.set(3.4, 0, -1.2); TREE.rotation.set(0, 0, 0);
    STAKE.position.set(-1.6, 0, 0.6);
    BABY.root.position.set(0, 0, 0); BABY.root.rotation.y = 0; BABY.root.scale.setScalar(0.42);
    // Tag/Nacht-Zyklus während "Tagelang"
    let day = 1, nTag = 0;
    if (T >= t.tagelang && T < t.pflock) { const c = (T - t.tagelang) / 0.9; nTag = Math.floor(c) + 1; day = 0.5 + 0.5 * Math.cos(c * Math.PI * 2); }
    sky(day); light({ ...DAY, hi: lerp(0.6, 1.6, day), si: lerp(0.4, 2.4, day), sunCol: day > 0.5 ? '#fff0d0' : '#9fb4ff' });
    const pulling = T >= t.gezogen - 0.2 && T < t.irgend;
    const tug = pulling ? 0.6 + 0.4 * Math.abs(Math.sin(T * 7)) : 0;
    const tired = seg(T, t.bis, t.bis + 0.8);
    BABY.root.position.x = tug * 0.08;
    const giveUp = seg(T, t.irgend, t.irgend + 1.0);
    BABY.set({ T, pull: pulling ? tug * (1 - tired * 0.5) : 0, look: [-0.3, -0.2], sad: pulling ? 0.6 : giveUp, blink: giveUp * 0.5 + tired * 0.3, headDown: giveUp * 0.35, flap: tug * 0.5, trunkUp: pulling ? 0.3 : 0 });
    if (giveUp > 0) { BABY.root.position.y = -giveUp * 0.18; BABY.legs.forEach(L => L.rotation.z = (L === BABY.legs[0] || L === BABY.legs[1] ? 1 : -1) * giveUp * 0.9); }
    ropeTo(BABY, true, pulling ? 0.0 : 0.08);
    let A, B, k;
    if (T < t.gezogen - 0.2) { k = lin(T, t.klein, t.gezogen); A = [[2.6, 1.1, 5.4], [-0.5, 0.55, 0.2], 40]; B = [[2.2, 1.0, 4.8], [-0.5, 0.55, 0.2], 40]; }
    else if (T < t.tagelang) { k = lin(T, t.gezogen, t.tagelang); A = [[1.6, 0.8, 3.8], [-0.6, 0.5, 0.2], 44]; B = [[1.4, 0.75, 3.3], [-0.6, 0.5, 0.2], 44]; }
    else if (T < t.pflock) { k = lin(T, t.tagelang, t.pflock); A = [[0.8, 1.5, 6.5], [-0.3, 0.8, 0], 42]; B = [[0.5, 1.4, 5.8], [-0.3, 0.8, 0], 42]; }
    else if (T < t.irgend) { k = lin(T, t.pflock, t.irgend); A = [[-1.3, 0.35, 1.5], [-1.6, 0.2, 0.6], 40]; B = [[-1.35, 0.3, 1.2], [-1.6, 0.2, 0.6], 40]; }
    else { k = lin(T, t.irgend, t.jahre); A = [[2.0, 1.0, 4.4], [-0.2, 0.4, 0.2], 40]; B = [[1.7, 0.9, 3.8], [-0.2, 0.35, 0.2], 40]; }
    camLerp(A, B, ease(k), pulling && T < t.pflock ? 0.015 : 0, T);
    draw3D({ sepia: 0.75, contrast: 1.05 });
    tag('FRÜHER', 540, 430, 88, '#fff2cf', -0.04, backOut((T - t.klein) / 0.3) * (T < t.gezogen - 0.3));
    if (nTag > 0) tag('TAG ' + nTag, 540, 520, 120, '#ffd23f', -0.06, 1 + 0.04 * Math.sin(T * 20));
    if (T >= t.bis && T < t.pflock) { const [x, y] = proj(BABY.head); sweat(x + 90, y - 80, 1.1); sweat(x - 60, y - 110, 0.8); }
    if (T >= t.pflock && T < t.irgend) tag('0 mm', 540, 620, 140, '#ffd23f', -0.06, backOut((T - t.pflock - 0.4) / 0.3) * (T > t.pflock + 0.4));
    flash(T, t.klein, 0.2, '#fff2cf'); flash(T, t.pflock, 0.12); flash(T, t.irgend, 0.12);
    vignetteSoft(0.5);
    return;
  }
  // ===== F–I: Jahre später, Riese, Was-wäre-wenn, Erinnerung =====
  if (T < t.dumm) {
    show(SAV); sky(1); light({ ...DAY, sunCol: '#ffe2b0', dir: [8, 7, 6] });
    BABY.root.visible = false; BIG.root.visible = true; ROPE.visible = ROPE2.visible = true; ANK.visible = true; ANKB.visible = false;
    TREE.position.set(3.4, 0, -1.2); TREE.rotation.set(0, 0, 0);
    STAKE.rotation.set(0, 0, 0); STAKE.position.set(-2.6, 0, 0.9);
    BIG.root.position.set(0, 0, 0); BIG.root.rotation.y = 0;
    const grow = seg(T, t.jahre + 0.2, t.ruck - 0.2);
    BIG.root.scale.setScalar(T < t.ruck ? lerp(0.42, 1, grow) : 1);
    STAKE.position.x = T < t.ruck ? lerp(-1.6, -2.6, grow) : -2.6; STAKE.position.z = T < t.ruck ? lerp(0.6, 0.9, grow) : 0.9;
    const whatIf = T >= t.ruck && T < t.aber2;
    const fly = whatIf ? seg(T, t.fliegt - 0.15, t.fliegt + 0.5) : 0;
    if (whatIf) { STAKE.position.set(-2.6 - fly * 4, fly * 3.5 - fly * fly * 2.0, 0.9 + fly * 1.5); STAKE.rotation.set(fly * 3, 0, fly * 5); }
    const memory = seg(T, t.erinnerung, t.erinnerung + 0.6);
    BIG.set({ T, pull: whatIf ? pulse(T, t.ruck, t.fliegt + 0.3, 0.15) : 0, look: T >= t.spuert ? [-0.6, -0.4] : [0.3, 0.2], sad: T >= t.spuert ? 0.7 : 0, blink: T >= t.nicht ? 0.3 : 0, headDown: memory * 0.2, flap: 0.2 + 0.1 * Math.sin(T * 3) });
    ropeTo(BIG, false, whatIf && fly > 0 ? 0 : 0.12);
    if (whatIf && fly > 0.5) { ROPE.visible = ROPE2.visible = false; }
    let A, B, k;
    if (T < t.ruck) { k = lin(T, t.jahre, t.ruck); A = [[1.0, 1.0, 5.0], [-0.5, 0.8, 0], 44]; B = [[0.5, 2.2, 10.5], [-0.3, 1.8, 0], 46]; }
    else if (T < t.aber2) { k = lin(T, t.ruck, t.aber2); A = [[-0.4, 1.8, 10.0], [-0.4, 1.5, 0], 46]; B = [[-0.4, 2.4, 12.0], [-0.6, 2.0, 0], 46]; }
    else if (T < t.erinnerung) { k = lin(T, t.aber2, t.erinnerung); A = [[-1.6, 1.4, 7.2], [-1.6, 0.6, 0.7], 44]; B = [[-1.6, 1.2, 6.4], [-1.6, 0.5, 0.7], 44]; }
    else { k = lin(T, t.erinnerung, t.dumm); A = [[4.5, 3.4, 5.5], [1.2, 2.4, 0], 40]; B = [[3.8, 3.1, 4.6], [1.3, 2.4, 0], 40]; }
    camLerp(A, B, ease(k));
    draw3D({ sepia: T < t.ruck ? 0.75 * (1 - grow) : 0, gray: whatIf ? 0.0 : 0 });
    if (T < t.ruck) tag('JAHRE SPÄTER', 540, 450, 92, '#ffffff', -0.04, backOut((T - t.jahre) / 0.3));
    if (whatIf) { tag('ER KÖNNTE …', 540, 450, 96, '#7dff8a', -0.05, backOut((T - t.ruck) / 0.3)); ctx.save(); ctx.strokeStyle = 'rgba(255,255,255,0.7)'; ctx.setLineDash([30, 18]); ctx.lineWidth = 12; ctx.strokeRect(40, 260, W - 80, H - 520); ctx.restore(); }
    if (T >= t.nicht && T < t.erinnerung) { const [x, y] = proj([-2.1, 0.3, 0.85]); redX(clamp(x, 200, 880), clamp(y, 500, 1300), backOut((T - t.nicht) / 0.25)); }
    if (T >= t.erinnerung) { const [x, y] = proj(BIG.head, 0.9); const s = backOut((T - t.erinnerung) / 0.3);
      withT(clamp(x - 120, 320, 760), Math.max(400, y - 260), 0, s, s, () => { E(0, 0, 300, 150); fs('#fff', 8); C(150, 170, 26); fs('#fff', 6); C(200, 220, 14); fs('#fff', 5); txt('„Ich schaff', 0, -32, 58, INK, 'center', 0); txt('das nicht.“', 0, 34, 58, INK, 'center', 0); }); }
    flash(T, t.jahre, 0.18); flash(T, t.ruck, 0.15); flash(T, t.aber2, 0.15); flash(T, t.nicht, 0.12);
    vignetteSoft(0.35);
    return;
  }
  // ===== J: Dummer Elefant? =====
  if (T < t.e1) {
    show(SAV); sky(1); light(DAY); BIG.root.visible = true; BIG.root.scale.setScalar(1); STAKE.position.set(-2.6, 0, 0.9); STAKE.rotation.set(0, 0, 0); ROPE.visible = ROPE2.visible = true; ropeTo(BIG, false, 0.12);
    BIG.set({ T: 0, look: [0.5, 0.2], flap: 0.2 });
    const k = lin(T, t.dumm, t.e1);
    camLerp([[3.2, 2.9, 3.8], [1.3, 2.3, 0], 36], [[2.8, 2.8, 3.2], [1.3, 2.3, 0], 34], ease(k));
    draw3D({ gray: 0.85, contrast: 1.1 }); flash(T, t.dumm, 0.15, '#000'); vignetteSoft(0.6);
    return;
  }
  // ===== K: Mit zwölf – Mathe =====
  if (T < t.mit16) {
    show(CLS); light({ sky: '#fff4e0', ground: '#a08060', hi: 1.5, si: 2.0, dir: [3, 7, 5], c: [0, 0.6, 0], box: 4, bg: new THREE.Color('#e8e0c8') });
    pose(KID, { crouch: 0.42, legL: [1.5, 1.5], legR: [1.5, 1.5], armL: [0.9, 0.2, 1.6], armR: [0.9, 0.2, 1.6], head: [0.55, 0, 0], lean: 0.25 });
    const k = lin(T, t.mit12, t.mit16);
    camLerp([[0.9, 1.6, 2.4], [0.05, 0.85, 0], 40], [[0.7, 1.5, 1.9], [0.05, 0.85, 0.05], 40], ease(k));
    draw3D();
    tag('12 JAHRE', 540, 420, 80, '#ffffff', -0.04, backOut((T - t.mit12) / 0.3));
    const tb = at('Ich', 1); if (T > tb - 0.1) { const s = backOut((T - tb + 0.1) / 0.25); const [x, y] = proj(KID.head, 0.3); withT(clamp(x, 360, 720), Math.max(560, y - 200), 0, s, s, () => bubble(0, 0, 640, 190, -60, 150, 'Ich bin schlecht\nin Mathe.', 58)); }
    flash(T, t.mit12, 0.2);
    return;
  }
  // ===== L: Mit sechzehn – allein =====
  if (T < t.heute) {
    show(YARD); light({ sky: '#eef4ff', ground: '#808590', hi: 1.5, si: 2.2, dir: [-4, 8, 6], c: [0, 0, -0.5], box: 6, bg: new THREE.Color('#d36b4e') });
    pose(TEEN, { armL: [0.05, 0.05, 0.1], armR: [0.05, 0.05, 0.1], head: [0.45, -0.4, 0], lean: 0.05 });
    GROUP.forEach((p, i) => { const b = Math.abs(Math.sin(T * 6 + i)); pose(p, { armL: [0.5 + b * 0.4, 0.2, 1.2], armR: [0.1, 0.1, 0.2], lean: -0.05 * b, head: [-0.1 * b, 0, 0] }); });
    const k = lin(T, t.mit16, t.heute);
    camLerp([[3.2, 1.6, 4.6], [0.4, 1.1, -0.5], 40], [[2.8, 1.5, 3.9], [0.6, 1.15, -0.2], 40], ease(k));
    draw3D({ gray: 0.15 });
    tag('16 JAHRE', 540, 420, 80, '#ffffff', -0.04, backOut((T - t.mit16) / 0.3));
    const tb = at('Mich', 1); if (T > tb - 0.1) { const s = backOut((T - tb + 0.1) / 0.25); const [x, y] = proj(TEEN.head, 0.3); withT(clamp(x, 360, 720), Math.max(560, y - 200), 0, s, s, () => bubble(0, 0, 660, 190, 60, 150, 'Mich mag\nsowieso keiner.', 58)); }
    flash(T, t.mit16, 0.15);
    return;
  }
  // ===== M–N: Heute – dasselbe Seil =====
  if (T < t.denn) {
    show(ADU); light({ sky: '#bcd0ff', ground: '#2a3048', hi: 1.35, sunCol: '#fff0d8', si: 2.4, dir: [-2, 8, 5], c: [0, 1, 0], box: 4, bg: new THREE.Color('#141a2c') });
    const flex = pulse(T, t.staerker - 0.1, t.staerker + 1.2, 0.25);
    const grow = seg(T, t.nur, t.nur + 1.2);
    MAN.root.scale.setScalar(lerp(1, 1.35, grow));
    pose(MAN, { armL: [0.2, lerp(0.15, 1.5, flex), lerp(0.15, 2.0, flex)], armR: [0.2, lerp(0.15, 1.5, flex), lerp(0.15, 2.0, flex)], head: [T > t.dasselbe ? 0.5 : 0.1, 0, 0] });
    manRope();
    let A, B, k;
    if (T < t.dasselbe) { k = lin(T, t.heute, t.dasselbe); A = [[0.4, 1.4, 5.2], [-0.2, 1.0, 0], 40]; B = [[0.3, 1.4, 4.5], [-0.2, 1.0, 0], 40]; }
    else if (T < t.nur) { k = lin(T, t.dasselbe, t.nur); A = [[-0.2, 0.9, 2.8], [-0.5, 0.25, 0.25], 40]; B = [[-0.25, 0.8, 2.4], [-0.5, 0.25, 0.25], 40]; }
    else { k = lin(T, t.nur, t.welches); A = [[0.6, 1.4, 6.0], [-0.2, 1.2, 0], 42]; B = [[0.8, 1.6, 7.0], [-0.2, 1.4, 0], 42]; }
    camLerp(A, B, ease(k));
    draw3D();
    if (T < t.dasselbe) {
      tag('HEUTE', 540, 420, 84, '#ffffff', -0.04, backOut((T - t.heute) / 0.3));
      const [ax, ay] = proj([-0.5, 0.15, 0.4]);
      [['schlecht in Mathe', -0.0], ['mag mich keiner', 0.6]].forEach(([s, d], i) => { const a = seg(T, t.heute + 0.5 + d, t.heute + 0.8 + d); alpha(a, () => withT(clamp(ax + (i ? 170 : -150), 220, 860), ay - 140 - i * 120, i ? 0.08 : -0.08, 1, 1, () => { ctx.font = '700 44px Fredoka'; const w = ctx.measureText(s).width + 50; RR(-w / 2, -38, w, 76, 18); fs('#fff6dd', 6); txt(s, 0, 2, 44, INK, 'center', 0); })); });
    }
    if (T >= t.dasselbe && T < t.nur) tag('DASSELBE SEIL', 540, 520, 100, '#ffd23f', -0.06, backOut((T - t.dasselbe) / 0.3));
    if (T >= t.nur && T < t.welches) tag('DU BIST GEWACHSEN', 540, 440, 76, '#7dff8a', -0.04, backOut((T - t.nur - 0.3) / 0.3) * (T > t.nur + 0.3));
    if (T >= t.welches - 0.1) ctaCard(T, t.welches - 0.1, 'Welches Seil hält', 'dich noch fest?', 'Schick das jemandem, der es braucht');
    flash(T, t.heute, 0.2); flash(T, t.dasselbe, 0.12);
    vignetteSoft(0.4);
    return;
  }
  // ===== O: Schluss – Sonnenuntergang =====
  {
    show(SAV); sky(0.85); light({ sky: '#ffd8a8', ground: '#a06040', hi: 1.4, sunCol: '#ffb070', si: 2.6, dir: [10, 4, 2], c: [0, 0, 0], box: 7 });
    skyMat.color.setRGB(1, 0.82, 0.7);
    BABY.root.visible = false; BIG.root.visible = true; BIG.root.scale.setScalar(1); BIG.root.position.set(0, 0, 0); BIG.root.rotation.y = 0;
    STAKE.position.set(-2.6, 0, 0.9); STAKE.rotation.set(0, 0, 0); ROPE.visible = ROPE2.visible = true; ANK.visible = true;
    BIG.set({ T, look: [0.5, 0.3], flap: 0.25, trunkUp: 0.1 }); ropeTo(BIG, false, 0.12);
    const p = lin(T, t.denn, t.end);
    camLerp([[2.5, 1.2, 8.0], [0, 1.6, 0], 44], [[6.0, 5.5, 16.0], [0, 1.5, 0], 44], ease(p));
    draw3D({ sepia: 0.25 });
    flash(T, t.denn, 0.25);
    fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
  }
}
SCENE = SCN;
await boot('../vo/elefant.json'); anchors(); window.ready = true;
