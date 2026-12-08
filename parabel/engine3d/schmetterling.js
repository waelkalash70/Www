/* LEKTION 04 – DER KOKON (Schmetterling, dem „geholfen“ wurde) – 3D Clean-Cel */
import { THREE, M, MU, flatM, noLine, thick, mesh, grp, BOX, SPH, CYL, CONE, caps, canvasTex, gradTex, light, cam, camLerp, proj, set, show, draw3D,
  makePerson, pose, walkPose, tree, cloud, eye, stick } from './lib3d.js';
HUDNR = '04'; HUDTITLE = 'DER KOKON';

// ---------- Schmetterling (Körper entlang z, schaut nach +z) ----------
function wingShape(front) {
  const s = new THREE.Shape();
  if (front) { s.moveTo(0, 0); s.bezierCurveTo(0.25, 0.25, 0.75, 0.55, 0.95, 0.35); s.bezierCurveTo(1.05, 0.15, 0.7, -0.1, 0.0, -0.08); }
  else { s.moveTo(0, -0.05); s.bezierCurveTo(0.5, -0.05, 0.8, -0.35, 0.6, -0.6); s.bezierCurveTo(0.4, -0.8, 0.1, -0.4, 0, -0.15); }
  return s;
}
const WGEO = [true, false].map(f => new THREE.ExtrudeGeometry(wingShape(f), { depth: 0.012, bevelEnabled: false, curveSegments: 16 }));
const WIN = [true, false].map(f => { const g = new THREE.ShapeGeometry(wingShape(f), 16); g.scale(0.78, 0.78, 1); g.translate(0.07, f ? 0.02 : -0.04, 0); return g; });
function makeButterfly(parent, o = {}) {
  const col = o.col || '#ff8a1f', edge = o.edge || '#1d1b26';
  const root = grp(parent);
  const body = grp(root, [0, 0, 0]);
  const torso = mesh(caps(0.06, 0.3), M('#2a2230'), body, [0, 0, 0], [Math.PI / 2, 0, 0]);
  const head = grp(body, [0, 0.01, 0.22]);
  mesh(SPH, M('#2a2230'), head, [0, 0, 0], [0, 0, 0], 0.075);
  const eyes = [1, -1].map(s => { const e = eye(head, [s * 0.045, 0.025, 0.055], 0.032, [0, 0], { lid: '#2a2230' }); e.g.rotation.y = s * 0.5; return e; });
  for (const s of [1, -1]) { const a = grp(head, [s * 0.03, 0.05, 0.03], [-0.6, 0, s * -0.35]); mesh(caps(0.008, 0.22), M('#2a2230'), a, [0, 0.12, 0]); mesh(SPH, M('#2a2230'), a, [0, 0.25, 0], [0, 0, 0], 0.022); }
  const wings = [];
  for (const s of [1, -1]) {
    const W_ = grp(body, [s * 0.03, 0.02, 0.02]);
    for (const k of [0, 1]) {
      const g = grp(W_, [0, 0, k ? -0.05 : 0.05]);
      const w = mesh(WGEO[k], M(edge), g, [0, 0, 0], [-Math.PI / 2, 0, 0], [s * 0.55, 0.55, 1]);
      const c = mesh(WIN[k], noLine(M(k ? shade3(col, 0.85) : col, { side: THREE.DoubleSide })), g, [0, 0.014, 0], [-Math.PI / 2, 0, 0], [s * 0.55, 0.55, 1], false);
      mesh(WIN[k], noLine(M(k ? shade3(col, 0.85) : col, { side: THREE.DoubleSide })), g, [0, -0.002, 0], [-Math.PI / 2, 0, 0], [s * 0.55, 0.55, 1], false);
      for (const [x, y] of k ? [[0.45, -0.45], [0.3, -0.55]] : [[0.75, 0.3], [0.85, 0.15], [0.6, 0.38]]) mesh(SPH, noLine(flatM('#ffffff')), g, [s * x * 0.55, 0.016, -y * 0.55], [0, 0, 0], [0.018, 0.005, 0.018], false);
      g.rotation.y = s * (k ? -0.15 : 0.1);
    }
    wings.push(W_);
  }
  const B = { root, body, head, eyes, wings, torso, set(q = {}) {
    const flap = q.flap != null ? q.flap : 0.3;
    wings.forEach((w, i) => { w.rotation.z = (i ? -1 : 1) * flap; const sc = q.wingScale ?? 1; w.scale.setScalar(sc); w.rotation.x = q.crumple ? Math.sin(i * 3 + 1) * 0.5 * q.crumple : 0; });
    const fat = q.fat || 0; torso.scale.set(1 + fat * 0.9, 1 + fat * 0.15, 1 + fat * 0.9);
    eyes.forEach(e => e.set(q.look || [0, 0], q.blink || 0));
    body.rotation.x = q.pitch || 0;
  } };
  B.set(); return B;
}
function shade3(hex, f) { const c = new THREE.Color(hex); c.multiplyScalar(f); return '#' + c.getHexString(); }

// ---------- Kokon ----------
function makeCocoon(parent) {
  const g = grp(parent);
  const halves = [];
  for (const s of [0, 1]) { const h = grp(g); mesh(new THREE.SphereGeometry(1, 24, 18, s * Math.PI, Math.PI), M('#b8c97a', { side: THREE.DoubleSide }), h, [0, 0, 0], [0, 0, 0], [0.32, 0.62, 0.32]); for (let i = 0; i < 4; i++) mesh(new THREE.TorusGeometry(1, 0.03, 6, 24, Math.PI), M('#9aae5e'), h, [0, -0.35 + i * 0.22, 0], [Math.PI / 2, 0, s * Math.PI], [0.3 * Math.sqrt(1 - Math.pow((-0.35 + i * 0.22) / 0.62, 2)), 0.3 * Math.sqrt(1 - Math.pow((-0.35 + i * 0.22) / 0.62, 2)), 1]); halves.push(h); }
  const hole = mesh(new THREE.CircleGeometry(0.1, 20), noLine(flatM('#1d1b26')), g, [0, -0.6, 0.05], [Math.PI / 2 + 0.5, 0, 0], 1, false);
  mesh(CYL, M('#e8e0c8'), g, [0, 0.75, 0], [0, 0, 0], [0.012, 0.3, 0.012]);
  return { g, halves, hole };
}

// ================= SET: Garten-Makro (Zweig, Kokon) =================
const MAC = set('macro');
mesh(new THREE.PlaneGeometry(60, 40), noLine(new THREE.MeshBasicMaterial({ map: gradTex([[0, '#9fd8f0'], [0.6, '#cdeedd'], [1, '#7fc06a']]) })), MAC, [0, 4, -12], [0, 0, 0], 1, false);
for (let i = 0; i < 14; i++) mesh(SPH, M(i % 3 ? '#6cb34e' : '#5aa040'), MAC, [-12 + i * 2 + hash(i) * 2, -2 + hash(i + 3) * 6, -7 - hash(i + 5) * 3], [0, 0, 0], [1.6, 1.4, 1], false);
for (let i = 0; i < 10; i++) mesh(SPH, M(['#ff7aa8', '#ffd23f', '#ffffff'][i % 3]), MAC, [-9 + i * 2 + hash(i) , -1.5 + hash(i + 2) * 5, -5.5], [0, 0, 0], 0.2, false);
const BRANCH = grp(MAC, [0, 1.6, 0]);
mesh(CYL, M('#7a5236'), BRANCH, [0, 0, 0], [0, 0, Math.PI / 2 - 0.08], [0.07, 6, 0.07]);
for (const [x, r] of [[-1.8, 0.6], [1.2, -0.5], [2.4, 0.4]]) { const l = grp(BRANCH, [x, 0.05, 0], [0, r, 0.4]); mesh(SPH, M('#6cc25a'), l, [0.25, 0, 0], [0, 0, 0], [0.32, 0.03, 0.14]); }
const COC = makeCocoon(BRANCH); COC.g.position.set(0.2, -0.95, 0);
const BF = makeButterfly(MAC);
const GROUNDM = mesh(new THREE.PlaneGeometry(30, 20), noLine(M('#8fcf6a')), MAC, [0, -1.2, 0], [-Math.PI / 2, 0, 0], 1, false);
const LEAF = grp(MAC, [0, -1.18, 0.6]); mesh(SPH, M('#79c75e'), LEAF, [0, 0, 0], [0, 0, 0], [0.9, 0.04, 0.45]); mesh(CYL, M('#5a9a40'), LEAF, [0, 0.03, 0], [0, 0, Math.PI / 2], [0.012, 1.7, 0.012]);
const FLY = [0, 1, 2].map(i => makeButterfly(MAC, { col: ['#ffd23f', '#7ad0ff', '#ff7aa8'][i] }));
// Riesen-Schere (Makro)
const SCI = grp(MAC, [0, 0, 0]);
const blades = [1, -1].map(s => { const b = grp(SCI, [0, 0, 0]); mesh(BOX, M('#d9dde6'), b, [0, 0, 0.55], [0, 0, 0], [0.05, 0.12, 1.1]); mesh(new THREE.TorusGeometry(0.18, 0.05, 8, 20), M('#e8402e'), b, [s * 0.12, 0, -0.35], [Math.PI / 2, 0, 0]); return b; });
mesh(CYL, M('#555'), SCI, [0, 0, 0], [0, 0, Math.PI / 2], [0.04, 0.16, 0.04]);

// ================= SET: Garten (Mensch-Maßstab) =================
const GAR = set('garden');
const skyMat = noLine(new THREE.MeshBasicMaterial({ map: gradTex([[0, '#6fc3f5'], [0.6, '#c8ecfa'], [1, '#f2fbff']]), side: THREE.BackSide, depthWrite: false }));
mesh(new THREE.SphereGeometry(120, 32, 16), skyMat, GAR, [0, 0, 0], [0, 0, 0], 1, false);
mesh(new THREE.CircleGeometry(100, 40), noLine(M('#8fd06a')), GAR, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
tree(GAR, [-3.5, 0, -5], 1.4); tree(GAR, [4, 0, -7], 1.7); cloud(GAR, [-8, 14, -40], 3); cloud(GAR, [10, 18, -50], 4);
for (let i = 0; i < 12; i++) mesh(BOX, M('#f2e6c9'), GAR, [-6 + i, 0.4, -3.5], [0, 0, 0], [0.07, 0.8, 0.07]);
mesh(BOX, M('#f2e6c9'), GAR, [-0.5, 0.6, -3.5], [0, 0, 0], [12, 0.07, 0.05]);
const BUSH = grp(GAR, [0.5, 0, -0.6]); [[0, 0.45, 0, 0.6], [0.45, 0.35, 0.1, 0.45], [-0.45, 0.35, -0.05, 0.5], [0.1, 0.8, -0.1, 0.45]].forEach(([x, y, z, r], i) => mesh(SPH, M(i % 2 ? '#5aa040' : '#6cb34e'), BUSH, [x, y, z], [0, 0, 0], r));
const TWIG = mesh(CYL, M('#7a5236'), BUSH, [0.15, 0.95, 0.42], [0, 0, Math.PI / 2], [0.015, 0.6, 0.015]);
const SMALLC = makeCocoon(BUSH); SMALLC.g.position.set(0.15, 0.86, 0.44); SMALLC.g.scale.setScalar(0.09);
const BOY = makePerson(GAR, { hood: '#ff9a3c', hair: '#5a3a22' }); BOY.root.scale.setScalar(0.75); BOY.root.position.set(0.15, 0, 0.55); BOY.root.rotation.y = Math.PI + 0.25;
const SSC = grp(BOY.hand[1].parent, [0, -0.3, 0.05], [0, 0, 0]); mesh(BOX, M('#d9dde6'), SSC, [0, -0.08, 0], [0, 0, 0], [0.015, 0.16, 0.03]); mesh(new THREE.TorusGeometry(0.03, 0.01, 6, 14), M('#e8402e'), SSC, [0, 0.02, 0]);

// ================= SET: Zimmer (Beispiele) =================
const ROOM = set('room');
mesh(new THREE.PlaneGeometry(30, 30), noLine(M('#c9a27a')), ROOM, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(30, 12), noLine(M('#e9dcc6')), ROOM, [0, 5, -2.6], [0, 0, 0], 1, false);
const DESK = grp(ROOM, [0, 0, -0.4]); mesh(BOX, M('#d9a066'), DESK, [0, 0.72, 0], [0, 0, 0], [1.3, 0.05, 0.6]); for (const x of [-0.6, 0.6]) for (const z of [-0.25, 0.25]) mesh(BOX, M('#7a7f8c'), DESK, [x, 0.36, z], [0, 0, 0], [0.04, 0.72, 0.04]);
mesh(BOX, M('#ffffff'), DESK, [-0.15, 0.755, 0.05], [0, 0.2, 0], [0.32, 0.01, 0.42]);
const PARENT = makePerson(ROOM, { hood: '#6b6f80', hair: '#3a3030' }); PARENT.root.position.set(-0.2, 0, -0.95);
const KIDR = makePerson(ROOM, { hood: '#ff9a3c', hair: '#5a3a22' }); KIDR.root.scale.setScalar(0.7); KIDR.root.position.set(0.95, 0, -0.3); KIDR.root.rotation.y = -0.8;
const PHONE = grp(KIDR.hand[0].parent, [0, -0.3, 0.06]); mesh(BOX, M('#1d1b26'), PHONE, [0, 0, 0], [0, 0, 0], [0.08, 0.14, 0.012]);
// Freunde
const FRI = set('friends');
mesh(new THREE.PlaneGeometry(40, 40), noLine(M('#b9c0cc')), FRI, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(40, 14), noLine(M('#7aa0c8')), FRI, [0, 3, -5], [0, 0, 0], 1, false);
const ME = makePerson(FRI, { hood: '#2bb3a3' }); ME.root.position.set(0, 0, 0);
const PALS = [['#ff7a6b', -1.1, -0.5, 0.9], ['#ffd23f', 1.1, -0.5, -0.9], ['#b7f07b', -0.7, -1.3, 0.4], ['#c88aa8', 0.7, -1.3, -0.4]].map(([c, x, z, r]) => { const p = makePerson(FRI, { hood: c, hair: '#3a2a20' }); p.root.position.set(x, 0, z); p.root.rotation.y = r; return p; });
// Sofa-Leben + Flügel-Rücken
const SOFT = set('soft');
mesh(new THREE.PlaneGeometry(30, 30), noLine(M('#d8c2a8')), SOFT, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(30, 12), noLine(M('#b8c8e0')), SOFT, [0, 5, -2.6], [0, 0, 0], 1, false);
const SOFA = grp(SOFT, [0, 0, -0.6]); mesh(BOX, M('#8a7ad0'), SOFA, [0, 0.25, 0], [0, 0, 0], [2.0, 0.5, 0.8]); mesh(BOX, M('#7a6ac0'), SOFA, [0, 0.65, -0.33], [0, 0, 0], [2.0, 0.8, 0.15]); for (const x of [-0.95, 0.95]) mesh(BOX, M('#7a6ac0'), SOFA, [x, 0.45, 0], [0, 0, 0], [0.15, 0.5, 0.8]);
for (const [x, c] of [[-0.6, '#ffd23f'], [0.65, '#ff7aa8']]) mesh(SPH, M(c), SOFA, [x, 0.62, -0.15], [0.3, 0, 0], [0.22, 0.2, 0.08]);
const LAZY = makePerson(SOFT, { hood: '#2bb3a3' }); LAZY.root.position.set(0, 0, -0.45);
const SNACK = grp(SOFT, [0.6, 0, 0.45]); mesh(BOX, M('#c98b55'), SNACK, [0, 0.22, 0], [0, 0, 0], [0.6, 0.44, 0.4]); mesh(CYL, M('#e8402e'), SNACK, [0, 0.5, 0], [0, 0, 0], [0.1, 0.1, 0.1]);
const BACKW = grp(LAZY.torso, [0, 0.45, -0.16]); const PW = makeButterfly(BACKW, { col: '#c9b07a' }); PW.root.rotation.set(-Math.PI / 2, 0, 0); PW.root.scale.setScalar(0.9); PW.torso.visible = false; PW.head.visible = false;

// ================= Anker =================
let t = {};
function anchors() {
  t = { und1: at('Und', 1), ein: at('Ein', 1), nach: at('Nach'), loch: at('Loch'), drueckt: at('drückt'), stunden: at('Stundenlang'), zappelt: at('zappelt'),
    mitleid: at('bekommt') - 0.5, schere: at('Schere'), schneidet: at('schneidet'), rutscht: at('rutscht') - 0.6, ganz: at('Ganz'), aber: at('Aber', 1),
    dick: at('dick'), fluegel1: at('Flügel', 1) - 0.15, zerk: at('zerknittert'), wartet: at('wartet') - 0.15, nie: at('nie', 2) - 0.5, denn1: at('Denn', 1),
    ohne: at('Ohne'), dumm: at('Netter'), e1: at('Eltern'), e2: at('Freunde'), e3: at('Leben') - 0.15, hilfe: at('fühlt') - 0.1, aber2: at('Aber', 2),
    welcher: at('Welcher'), denn: at('Denn', 2), haette: at('Hätte') };
  t.end = window.DUR + 1.3;
  HIDECAP = T => T >= t.welcher - 0.1 && T < t.denn - 0.1;
  window.t = t;
}
function tag(text, x, y, size = 64, col = '#ffd23f', rot = -0.06, s = 1) { withT(x, y, rot, s, s, () => txt(text, 0, 0, size, col, 'center', 16)); }
function redX(x, y, s) { withT(x, y, 0, s, s, () => { LN(-70, -70, 70, 70, 34, INK); LN(70, -70, -70, 70, 34, INK); LN(-70, -70, 70, 70, 22, '#e8402e'); LN(70, -70, -70, 70, 22, '#e8402e'); }); }
const MACL = { sky: '#fffbe8', ground: '#5a8a40', hi: 1.6, sunCol: '#fff4d8', si: 2.2, dir: [-3, 7, 6], c: [0, 0, 0], box: 4, bg: new THREE.Color('#bfe6df') };
function flyAround(T, sc = 1) { FLY.forEach((f, i) => { f.root.visible = true; const a = T * (0.6 + i * 0.15) + i * 2.1; f.root.position.set(Math.cos(a) * (1.6 + i * 0.3), 1.6 + i * 0.5 + Math.sin(T * 2 + i) * 0.3, -0.8 + Math.sin(a) * 1.0); f.root.rotation.set(0, -a, 0); f.root.scale.setScalar(sc); f.set({ flap: 0.2 + Math.abs(Math.sin(T * 14 + i)) * 1.1 }); }); }
function hideFly() { FLY.forEach(f => f.root.visible = false); }

function SCN(T) {
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  // ===== A: Hook – kann nicht fliegen =====
  if (T < t.ein) {
    show(MAC); light(MACL); COC.g.visible = false; SCI.visible = false; LEAF.visible = true;
    flyAround(T);
    BF.root.visible = true; BF.root.position.set(0, -1.12, 0.6); BF.root.rotation.set(0, 0.6, 0); BF.root.scale.setScalar(1);
    BF.set({ flap: -0.08 + 0.1 * Math.abs(Math.sin(T * 9)), wingScale: 0.65, crumple: 1, fat: 0.5, look: [0, 0.8] });
    if (T < t.und1) camLerp([[0.9, -0.3, 2.9], [0, -0.9, 0.5], 40], [[0.7, -0.5, 2.3], [0, -1.0, 0.6], 38], ease(lin(T, 0, t.und1)));
    else camLerp([[1.6, 0.6, 3.6], [0, 0.0, 0.2], 44], [[1.3, 0.4, 3.0], [0, -0.2, 0.2], 44], ease(lin(T, t.und1, t.ein)));
    draw3D(T < t.und1 ? {} : { contrast: 1.05 });
    if (T > 0.9 && T < t.und1) { const [x, y] = proj(BF.root, 0.1); redX(clamp(x + 180, 200, 880), y - 260, backOut((T - 1.2) / 0.25) * 0.8 * (T > 1.2)); tag('NIE FLIEGEN', 540, 480, 96, '#ffffff', -0.05, backOut((T - 0.9) / 0.3)); }
    if (T >= t.und1) { // Schatten der Schere
      const sn = Math.abs(Math.sin((T - t.und1) * 6)); alpha(0.55 * seg(T, t.und1, t.und1 + 0.4), () => withT(540, 900, 0.4, 2.6, 2.6, () => { ctx.fillStyle = '#1d1b26'; [-1, 1].forEach(s => { ctx.save(); ctx.rotate(s * sn * 0.35); RR(-10, -150, 20, 150, 8); ctx.fill(); E(s * 28, 40, 30, 22); ctx.lineWidth = 12; ctx.strokeStyle = '#1d1b26'; ctx.stroke(); ctx.restore(); }); }));
      tag('„HILFE“', 540, 1180, 100, '#ffd23f', -0.06, backOut((T - at('helfen')) / 0.3) * (T > at('helfen')));
    }
    flash(T, t.und1, 0.15); vignetteSoft(0.4);
    return;
  }
  // ===== B: Junge findet Kokon (Garten) =====
  if (T < t.nach) {
    show(GAR); light({ ...MACL, box: 4, c: [0, 0.5, 0] }); SSC.visible = false;
    pose(BOY, { crouch: 0.35, legL: [1.2, 1.6], legR: [0.3, 1.4], armL: [1.2, 0.1, 0.6], armR: [0.2, 0.1, 0.4], lean: 0.35, head: [0.15, 0, 0] });
    camLerp([[2.3, 1.3, 2.6], [0.2, 0.75, 0.0], 40], [[2.0, 1.2, 2.2], [0.2, 0.8, 0.0], 40], ease(lin(T, t.ein, t.nach)));
    draw3D();
    const [x, y] = proj(SMALLC.g); if (T > t.ein + 0.8) { tag('KOKON', clamp(x + 170, 200, 880), y - 120, 80, '#ffd23f', -0.08, backOut((T - t.ein - 0.8) / 0.3)); LN(clamp(x + 110, 200, 880), y - 90, x + 20, y - 15, 8, '#ffd23f'); }
    flash(T, t.ein, 0.15); vignetteSoft(0.3);
    return;
  }
  // ===== C: Loch, Kampf =====
  if (T < t.mitleid) {
    show(MAC); light(MACL); COC.g.visible = true; SCI.visible = false; hideFly(); LEAF.visible = false;
    COC.halves.forEach(h => { h.position.set(0, 0, 0); h.rotation.set(0, 0, 0); });
    const hole = seg(T, t.loch - 0.2, t.loch + 0.3); COC.hole.scale.setScalar(Math.max(0.01, hole));
    const fight = T >= t.drueckt ? 1 : 0;
    COC.g.rotation.set(fight ? Math.sin(T * 13) * 0.12 : 0, 0, fight ? Math.sin(T * 9) * 0.15 : 0);
    BF.root.visible = T > t.drueckt - 0.2;
    // Kopf schaut unten aus dem Loch
    COC.g.updateWorldMatrix(true, false); const hp = new THREE.Vector3(0, -0.62 - 0.08 * Math.abs(Math.sin(T * 6)) * fight, 0.05); COC.g.localToWorld(hp);
    BF.root.position.copy(hp); BF.root.rotation.set(Math.PI / 2 + 0.4, 0, 0); BF.root.scale.setScalar(0.9); BF.set({ flap: 0, wingScale: 0.01, look: [0, -0.5], blink: Math.sin(T * 3) > 0.7 ? 0.6 : 0.2 });
    BF.body.children.forEach(c => { if (c !== BF.head) c.visible = false; });
    let A, B, k;
    if (T < t.drueckt) { k = lin(T, t.nach, t.drueckt); A = [[0.8, 1.2, 4.4], [0.2, 0.7, 0], 40]; B = [[0.4, 0.4, 3.0], [0.2, 0.4, 0], 40]; }
    else if (T < t.zappelt) { k = lin(T, t.drueckt, t.zappelt); A = [[0.5, -0.2, 2.2], [0.2, 0.5, 0], 42]; B = [[0.4, -0.3, 1.9], [0.2, 0.5, 0], 42]; }
    else { k = lin(T, t.zappelt, t.mitleid); A = [[-0.8, 0.3, 2.8], [0.2, 0.5, 0], 44]; B = [[-0.6, 0.2, 2.3], [0.2, 0.5, 0], 44]; }
    camLerp(A, B, ease(k), fight ? 0.01 : 0, T);
    draw3D();
    if (T < t.drueckt) tag('TAG 3', 540, 450, 110, '#ffffff', -0.05, backOut((T - t.nach) / 0.3));
    if (T >= t.stunden && T < t.zappelt) { const h = Math.floor(lerp(1, 6, lin(T, t.stunden, t.zappelt))); tag(h + ' STUNDEN', 540, 450, 100, '#ffd23f', -0.05, 1 + 0.04 * Math.sin(T * 20)); }
    if (T >= t.zappelt) { const [x, y] = proj(COC.g); sweat(x + 160, y - 40, 1.2); sweat(x - 150, y + 60, 0.9); tag('KÄMPFT', 540, 450, 100, '#ff7a6b', -0.06, backOut((T - at('kämpft')) / 0.25) * (T > at('kämpft'))); }
    flash(T, t.nach, 0.15); flash(T, t.drueckt, 0.12); flash(T, t.zappelt, 0.12); vignetteSoft(0.35);
    BF.body.children.forEach(c => c.visible = true);
    return;
  }
  // ===== D: Mitleid, Schere, Schnitt =====
  if (T < t.rutscht) {
    if (T < t.schneidet) {
      show(GAR); light({ ...MACL, box: 4, c: [0, 0.5, 0] }); SSC.visible = T > t.schere - 0.2;
      const up = seg(T, t.schere - 0.2, t.schere + 0.3);
      pose(BOY, { crouch: 0.35, legL: [1.2, 1.6], legR: [0.3, 1.4], armL: [0.4, 0.1, 0.4], armR: [lerp(0.2, 1.3, up), 0.1, lerp(0.4, 0.9, up)], lean: 0.3, head: [0.3, 0, 0.15] });
      camLerp([[2.1, 1.2, 2.3], [0.2, 0.8, 0.05], 40], [[1.8, 1.1, 1.9], [0.2, 0.8, 0.05], 38], ease(lin(T, t.mitleid, t.schneidet)));
      draw3D();
      if (T < t.schere) { const [x, y] = proj(BOY.head, 0.3); withT(clamp(x, 300, 780), Math.max(420, y - 150), 0, 1, 1, () => { const s = backOut((T - t.mitleid - 0.3) / 0.25) * (T > t.mitleid + 0.3); withT(0, 0, 0, s, s, () => bubble(0, 0, 520, 150, -40, 130, 'Armer Kleiner …', 56)); }); }
      flash(T, t.mitleid, 0.15);
    } else {
      show(MAC); light(MACL); COC.g.visible = true; COC.g.rotation.set(0, 0, 0); COC.hole.scale.setScalar(1); hideFly(); BF.root.visible = false; LEAF.visible = false;
      const cut = seg(T, t.schneidet + 0.2, t.schneidet + 0.6);
      SCI.visible = true; SCI.position.set(0.2 + 1.5 * (1 - cut), 0.5, 0.25); SCI.rotation.set(0, -Math.PI / 2, 0.15);
      const sn = T > t.schneidet + 0.2 ? Math.abs(Math.sin((T - t.schneidet) * 10)) : 0.6;
      blades.forEach((b, i) => b.rotation.y = (i ? -1 : 1) * sn * 0.35);
      const open = seg(T, at('auf', 1) - 0.1, at('auf', 1) + 0.4);
      COC.halves.forEach((h, i) => { h.rotation.y = (i ? 1 : -1) * open * 0.5; h.position.x = (i ? -1 : 1) * open * 0.12; });
      camLerp([[0.4, 0.6, 3.2], [0.2, 0.55, 0], 42], [[0.3, 0.5, 2.7], [0.2, 0.5, 0], 42], ease(lin(T, t.schneidet, t.rutscht)));
      draw3D();
      if (T > t.schneidet + 0.3) { const [x, y] = proj(COC.g); impactStar(x + 40, y - 120, backOut((T - t.schneidet - 0.3) / 0.2) * 0.65, 'SCHNIPP!', '#ffffff'); }
      flash(T, t.schneidet, 0.12);
    }
    vignetteSoft(0.35);
    return;
  }
  // ===== E–G: rutscht raus, dick, zerknittert, wartet, nie =====
  if (T < t.denn1) {
    show(MAC); light(MACL); COC.g.visible = true; COC.g.rotation.set(0, 0, 0); SCI.visible = false; hideFly(); LEAF.visible = true; BF.root.visible = true;
    COC.halves.forEach((h, i) => { h.rotation.y = (i ? 1 : -1) * 0.5; h.position.x = (i ? -1 : 1) * 0.12; });
    const fall = seg(T, t.rutscht + 0.2, t.ganz + 0.2);
    BF.root.position.set(0.2, lerp(0.55, -1.12, easeIn(fall)), lerp(0, 0.6, fall)); BF.root.rotation.set(0, lerp(0, 0.6, fall), 0); BF.root.scale.setScalar(1);
    const unfold = T >= t.wartet ? 0.15 * Math.abs(Math.sin(T * 2)) : 0;
    BF.set({ flap: -0.08 + unfold, wingScale: 0.65 + unfold * 0.15, crumple: 1, fat: 0.5, look: T >= t.wartet ? [0.3, 0.6] : [0, 0], blink: T >= t.nie ? 0.4 : 0 });
    let A, B, k;
    if (T < t.aber) { k = lin(T, t.rutscht, t.aber); A = [[0.5, 0.4, 3.6], [0.2, -0.2, 0.2], 44]; B = [[0.6, 0.0, 3.2], [0.2, -0.6, 0.3], 44]; }
    else if (T < t.fluegel1) { k = lin(T, t.aber, t.fluegel1); A = [[0.9, -0.5, 2.3], [0, -1.0, 0.6], 38]; B = [[0.8, -0.55, 2.0], [0, -1.0, 0.6], 36]; }
    else if (T < t.wartet) { k = lin(T, t.fluegel1, t.wartet); A = [[0.2, 0.3, 1.9], [0, -1.08, 0.6], 38]; B = [[0.15, 0.15, 1.6], [0, -1.08, 0.6], 36]; }
    else { k = lin(T, t.wartet, t.denn1); A = [[1.2, -0.4, 2.8], [0, -0.9, 0.5], 40]; B = [[1.6, 0.0, 3.6], [0, -0.7, 0.5], 42]; }
    camLerp(A, B, ease(k));
    draw3D({ gray: T >= t.nie ? 0.4 : 0 });
    if (T >= t.ganz && T < t.aber) tag('GANZ LEICHT', 540, 450, 96, '#7dff8a', -0.05, backOut((T - t.ganz) / 0.3));
    if (T >= t.dick && T < t.fluegel1) tag('DICK', 540, 450, 130, '#ffd23f', -0.06, backOut((T - t.dick) / 0.25));
    if (T >= t.zerk && T < t.wartet) tag('ZERKNITTERT', 540, 450, 100, '#ffd23f', -0.06, backOut((T - t.zerk) / 0.25));
    if (T >= t.wartet && T < t.nie) { const d = Math.floor(lin(T, t.wartet, t.nie) * 3) + 1; tag('TAG ' + d, 540, 450, 110, '#ffffff', -0.05, 1); }
    if (T >= t.nie) { redX(540, 520, backOut((T - t.nie - 0.3) / 0.25) * (T > t.nie + 0.3)); }
    flash(T, t.rutscht, 0.12); flash(T, t.aber, 0.12); flash(T, t.wartet, 0.12);
    vignetteSoft(0.4);
    return;
  }
  // ===== H: Warum – der Kampf pumpt die Flügel =====
  if (T < t.dumm) {
    show(MAC); light({ ...MACL, si: 2.5 }); COC.g.visible = true; SCI.visible = false; hideFly(); LEAF.visible = false; BF.root.visible = true;
    COC.halves.forEach(h => { h.position.set(0, 0, 0); h.rotation.set(0, 0, 0); });
    const pump = seg(T, at('presst') - 0.2, at('Flügel', 3) + 0.4);
    const out = seg(T, t.denn1, t.denn1 + 1.2);
    COC.g.visible = pump < 0.98;
    BF.root.position.set(0.2, lerp(0.0, 0.3, pump), lerp(0.05, 0.3, pump)); BF.root.rotation.set(lerp(Math.PI / 2, 0.25, pump), 0, 0); BF.root.scale.setScalar(1.15);
    COC.g.rotation.set(Math.sin(T * 13) * 0.1 * (1 - pump), 0, Math.sin(T * 9) * 0.12 * (1 - pump));
    BF.set({ flap: lerp(0, 0.9 + 0.3 * Math.sin(T * 6), pump), wingScale: lerp(0.3, 1.1, pump), fat: lerp(0.6, 0, pump), look: [0, 0.5] });
    const glow = T >= t.ohne;
    camLerp([[0.3, 0.4, 3.0], [0.2, 0.3, 0], 42], [[0.3, 0.6, 3.6], [0.2, 0.5, 0.1], 44], ease(lin(T, t.denn1, t.dumm)));
    draw3D({ bright: glow ? 1.08 : 1 });
    if (pump > 0.02 && pump < 0.95) { const [x, y] = proj(BF.body); for (let i = 0; i < 3; i++) { const p = ((T * 1.4 + i / 3) % 1); [-1, 1].forEach(s => { const ax = x + s * lerp(20, 240, p), ay = y - lerp(0, 80, p); C(ax, ay, 16); fs('#7ad0ff', 5); }); } tag('KRAFT → FLÜGEL', 540, 450, 78, '#7ad0ff', -0.04, backOut((T - at('presst')) / 0.3)); }
    if (T < at('presst') - 0.2) tag('DER KAMPF', 540, 450, 100, '#ff7a6b', -0.05, backOut((T - t.denn1 - 0.2) / 0.3) * (T > t.denn1 + 0.2));
    if (glow) { withT(540, 1180, -0.05, 1, 1, () => { const s = backOut((T - t.ohne) / 0.3); withT(0, 0, 0, s, s, () => { RR(-430, -80, 860, 160, 30); fs('#1d1b26', 0); ctx.globalAlpha = 0.85; ctx.fill(); ctx.globalAlpha = 1; txt('OHNE KAMPF', 0, -28, 66, '#ffd23f', 'center', 0); txt('KEINE FLÜGEL', 0, 40, 66, '#ffffff', 'center', 0); }); }); }
    flash(T, t.denn1, 0.15); vignetteSoft(0.35);
    return;
  }
  // ===== I: Netter Junge? =====
  if (T < t.e1) {
    show(GAR); light({ ...MACL, box: 4, c: [0, 0.5, 0] }); SSC.visible = true;
    pose(BOY, { armL: [0.1, 0.1, 0.2], armR: [0.9, 0.2, 1.2], head: [0.05, 0, 0] }); BOY.root.rotation.y = 0.2;
    camLerp([[0.5, 1.1, 2.9], [0.15, 0.95, 0.55], 34], [[0.45, 1.05, 2.5], [0.15, 0.95, 0.55], 32], ease(lin(T, t.dumm, t.e1)));
    draw3D({ gray: 0.85, contrast: 1.1 }); flash(T, t.dumm, 0.15, '#000'); vignetteSoft(0.6);
    BOY.root.rotation.y = Math.PI + 0.25;
    return;
  }
  // ===== J: Beispiele =====
  if (T < t.welcher) {
    if (T < t.e2) { // Eltern machen Hausaufgaben
      show(ROOM); light({ sky: '#fff4e0', ground: '#a08060', hi: 1.5, si: 2.0, dir: [3, 7, 5], c: [0, 0.6, 0], box: 4, bg: new THREE.Color('#e9dcc6') });
      pose(PARENT, { armL: [1.1, 0.1, 0.9 + Math.sin(T * 12) * 0.15], armR: [1.0, 0.2, 1.0], lean: 0.45, head: [0.5, 0, 0] });
      pose(KIDR, { armL: [1.1, -0.1, 1.4], armR: [0.1, 0.1, 0.2], head: [0.5, 0, 0] });
      camLerp([[0.8, 1.6, 3.4], [0.2, 0.9, -0.5], 40], [[0.7, 1.5, 2.9], [0.2, 0.9, -0.5], 40], ease(lin(T, t.e1, t.e2)));
      draw3D();
      const [x, y] = proj(PARENT.head, 0.35); tag('ICH MACH DAS SCHON!', 540, Math.max(420, y - 90), 66, '#ffffff', -0.04, backOut((T - t.e1 - 0.3) / 0.3) * (T > t.e1 + 0.3));
      flash(T, t.e1, 0.15);
    } else if (T < t.e3) { // Freunde nicken nur
      show(FRI); light({ sky: '#eef4ff', ground: '#808590', hi: 1.5, si: 2.2, dir: [-3, 8, 6], c: [0, 0.6, -0.5], box: 5, bg: new THREE.Color('#7aa0c8') });
      pose(ME, { armL: [0.6, 0.2, 1.2], armR: [0.2, 0.1, 0.3], head: [0.0, 0, 0] });
      PALS.forEach((p, i) => { const n = Math.sin(T * 10 + i) * 0.15; pose(p, { armL: [1.4, 0.4, 0.2], armR: [0.1, 0.1, 0.2], head: [0.1 + n, 0, 0] }); });
      camLerp([[0.2, 1.6, 4.4], [0, 1.1, -0.6], 40], [[0.2, 1.55, 3.8], [0, 1.1, -0.6], 40], ease(lin(T, t.e2, t.e3)));
      draw3D();
      PALS.forEach((p, i) => { const [x, y] = proj(p.head, 0.35); const a = seg(T, t.e2 + 0.3 + i * 0.12, t.e2 + 0.5 + i * 0.12); alpha(a, () => tag(['JA!', 'STIMMT!', 'GENAU!', 'RICHTIG!'][i], clamp(x, 180, 900), y - 40 + Math.sin(T * 10 + i) * 8, 58, '#ffd23f', i % 2 ? 0.12 : -0.12)); });
      flash(T, t.e2, 0.12);
    } else { // Sofa-Leben, dann Flügel weg
      show(SOFT); light({ sky: '#fff0e0', ground: '#a08070', hi: 1.5, si: 2.0, dir: [3, 7, 5], c: [0, 0.6, -0.4], box: 4, bg: new THREE.Color('#b8c8e0') });
      const crumple = seg(T, t.aber2, t.aber2 + 0.8);
      const stand = T >= t.aber2;
      LAZY.root.rotation.y = 0;
      pose(LAZY, stand ? { head: [0.3, 0, 0], armL: [0.05, 0.1, 0.15], armR: [0.05, 0.1, 0.15] } : { crouch: 0.45, legL: [1.4, 1.4], legR: [1.4, 1.4], armL: [0.3, 0.6, 0.5], armR: [0.9, 0.2, 1.6], lean: -0.25, head: [-0.1, 0, 0] });
      LAZY.root.position.set(0, stand ? 0 : 0.0, stand ? 0.4 : -0.45);
      BACKW.visible = stand; PW.set({ flap: lerp(1.0, 0.2, crumple), wingScale: lerp(1.3, 0.45, crumple), crumple });
      if (!stand) camLerp([[0.4, 1.4, 3.6], [0, 0.8, -0.4], 40], [[0.3, 1.3, 3.1], [0, 0.8, -0.4], 40], ease(lin(T, t.e3, t.aber2)));
      else camLerp([[0.8, 1.6, -1.6], [0, 1.25, 0.4], 40], [[0.6, 1.5, -1.25], [0, 1.25, 0.4], 40], ease(lin(T, t.aber2, t.welcher)));
      draw3D({ gray: stand ? crumple * 0.3 : 0 });
      if (T >= t.e3 && T < t.hilfe) tag('ALLES BEQUEM', 540, 450, 84, '#ffffff', -0.05, backOut((T - t.e3 - 0.2) / 0.3) * (T > t.e3 + 0.2));
      if (T >= t.hilfe && T < t.aber2) { withT(540, 480, -0.05, 1, 1, () => { const s = backOut((T - t.hilfe) / 0.3); withT(0, 0, 0, s, s, () => heartPlus()); }); }
      flash(T, t.e3, 0.12); flash(T, t.aber2, 0.15);
    }
    vignetteSoft(0.35);
    return;
  }
  // ===== K: CTA =====
  if (T < t.denn) {
    show(SOFT); light({ sky: '#fff0e0', ground: '#a08070', hi: 1.5, si: 2.0, dir: [3, 7, 5], c: [0, 0.6, -0.4], box: 4 });
    LAZY.root.rotation.y = 0; LAZY.root.position.set(0, 0, 0.4); pose(LAZY, { head: [0.3, 0, 0] }); BACKW.visible = true; PW.set({ flap: 0.2, wingScale: 0.45, crumple: 1 });
    cam([0.6, 1.5, -1.25], [0, 1.25, 0.4], 40); draw3D({ gray: 0.3 });
    ctaCard(T, t.welcher - 0.1, 'Welcher Kampf macht', 'dich gerade stärker?', 'Schreib es in die Kommentare');
    return;
  }
  // ===== L: Schluss – so hätte er fliegen können =====
  {
    show(MAC); light({ ...MACL, sunCol: '#ffe6b0', si: 2.6 }); COC.g.visible = false; SCI.visible = false; LEAF.visible = false; BF.root.visible = true;
    const p = lin(T, t.denn, t.end);
    const up = seg(T, t.haette, t.end - 0.6);
    BF.root.position.set(lerp(0.2, 1.2, up), lerp(0.8, 4.5, up) + Math.sin(T * 3) * 0.08, lerp(0.3, -1.5, up)); BF.root.rotation.set(-0.3, 0.6 + up * 0.8, 0); BF.root.scale.setScalar(1.2);
    BF.set({ flap: 0.2 + Math.abs(Math.sin(T * 12)) * 1.1, wingScale: 1.1, look: [0, 0.6] });
    flyAround(T + 3, 0.9);
    camLerp([[0.6, 0.9, 3.2], [0.2, 0.9, 0.2], 42], [[0.4, 1.4, 4.6], [0.8, 3.2, -1.0], 48], ease(p));
    draw3D({ sepia: 0.15, bright: 1.05 });
    tag('HÄTTE.', 540, 480, 120, '#ffd23f', -0.06, backOut((T - t.haette) / 0.3) * (T > t.haette));
    flash(T, t.denn, 0.25, '#fff2cf');
    fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
  }
}
function heartPlus() { ctx.beginPath(); ctx.moveTo(0, 50); ctx.bezierCurveTo(-110, -20, -70, -110, 0, -55); ctx.bezierCurveTo(70, -110, 110, -20, 0, 50); ctx.closePath(); fs('#ff4f7a', 8); txt('HILFE?', 0, 160, 76, '#ffffff', 'center', 14); }
SCENE = SCN;
await boot('../vo/schmetterling.json'); anchors(); window.ready = true;
