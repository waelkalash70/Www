/* LEKTION 03 – DIE PRÄGUNG (Gänseküken folgt dem Forscher) – 3D Clean-Cel */
import { THREE, M, MU, flatM, noLine, thick, mesh, grp, BOX, SPH, CYL, CONE, caps, canvasTex, gradTex, light, cam, camLerp, proj, set, show, draw3D,
  makePerson, pose, walkPose, makeChick, makeGoose, tree, cloud, scene, stick } from './lib3d.js';
HUDNR = '03'; HUDTITLE = 'DIE PRÄGUNG';

// ================= SET: Wiese (mit Haus, Fluss) =================
const MEAD = set('meadow');
const skyMat = noLine(new THREE.MeshBasicMaterial({ map: gradTex([[0, '#6fc3f5'], [0.6, '#c8ecfa'], [1, '#f2fbff']]), side: THREE.BackSide, depthWrite: false }));
mesh(new THREE.SphereGeometry(150, 32, 16), skyMat, MEAD, [0, 0, 0], [0, 0, 0], 1, false);
mesh(new THREE.CircleGeometry(140, 48), noLine(M('#8fd06a')), MEAD, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
for (let i = 0; i < 90; i++) { const x = (hash(i) - 0.5) * 30, z = (hash(i + 7) - 0.5) * 24 - 3; const c = ['#ff7aa8', '#ffffff', '#ffd23f'][i % 3]; mesh(SPH, M(c), MEAD, [x, 0.06, z], [0, 0, 0], [0.06, 0.04, 0.06], false); }
for (let i = 0; i < 6; i++) mesh(SPH, M(i % 2 ? '#79bf58' : '#6cb34e'), MEAD, [-60 + i * 24, -4, -60 - (i % 2) * 10], [0, 0, 0], [20, 11, 10], false);
tree(MEAD, [-4.5, 0, -6], 1.4); tree(MEAD, [5.5, 0, -8], 1.7); tree(MEAD, [9, 0, -3], 1.2); tree(MEAD, [-9, 0, -2], 1.5);
cloud(MEAD, [-10, 18, -50], 3.5); cloud(MEAD, [14, 22, -60], 4.5);
// Zaun
for (let i = 0; i < 14; i++) mesh(BOX, M('#f2e6c9'), MEAD, [-7 + i * 1.0, 0.4, -4], [0, 0, 0], [0.08, 0.8, 0.08]);
mesh(BOX, M('#f2e6c9'), MEAD, [-0.5, 0.6, -4], [0, 0, 0], [13.2, 0.08, 0.05]); mesh(BOX, M('#f2e6c9'), MEAD, [-0.5, 0.3, -4], [0, 0, 0], [13.2, 0.08, 0.05]);
// Haus (links hinten)
const HOUSE = grp(MEAD, [-12, 0, -1]);
mesh(BOX, M('#f5e6c8'), HOUSE, [0, 1.3, 0], [0, 0, 0], [4, 2.6, 3]);
mesh(new THREE.ConeGeometry(3.2, 1.6, 4), M('#c8553d'), HOUSE, [0, 3.4, 0], [0, Math.PI / 4, 0], [1, 1, 0.75]);
mesh(BOX, M('#8a5a3a'), HOUSE, [1.0, 0.85, 1.51], [0, 0, 0], [0.9, 1.7, 0.05]);
for (const x of [-1.0]) { mesh(BOX, M('#ffffff'), HOUSE, [x, 1.5, 1.51], [0, 0, 0], [0.8, 0.8, 0.04]); mesh(BOX, M('#9fd8ff'), HOUSE, [x, 1.5, 1.53], [0, 0, 0], [0.65, 0.65, 0.02]); }
// Fluss (rechts)
const RIVER = mesh(new THREE.PlaneGeometry(6, 40), noLine(M('#4fb3e8')), MEAD, [14, 0.02, 0], [-Math.PI / 2, 0, 0], 1, false);
for (let i = 0; i < 12; i++) mesh(new THREE.PlaneGeometry(0.8, 0.08), noLine(flatM('#d8f2ff')), MEAD, [12 + hash(i) * 4, 0.03, -8 + i * 1.5], [-Math.PI / 2, 0, 0], 1, false);
// Nest + Ei
const NEST = grp(MEAD, [0.3, 0, 0.4]);
mesh(new THREE.TorusGeometry(0.28, 0.1, 10, 24), M('#c9a45a'), NEST, [0, 0.08, 0], [Math.PI / 2, 0, 0]);
for (let i = 0; i < 12; i++) mesh(caps(0.015, 0.3), M('#e0bd6a'), NEST, [Math.cos(i) * 0.25, 0.12, Math.sin(i) * 0.25], [hash(i) * 2, i, 1.2], 1, false);
const EGG = grp(NEST, [0, 0.12, 0]);
const eggTop = mesh(new THREE.SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), M('#fff6e0'), EGG, [0, 0.15, 0], [0, 0, 0], [0.16, 0.2, 0.16]);
const eggBot = mesh(new THREE.SphereGeometry(1, 24, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), M('#fff6e0'), EGG, [0, 0.15, 0], [0, 0, 0], [0.16, 0.16, 0.16]);
// Figuren
const PROF = makePerson(MEAD, { hood: '#7a6a58', pants: '#4a4038', hair: '#d9d9e0', hat: '#5a4a3a', beard: '#e8e8ee', glasses: true, coat: true });
const CHK = makeChick(MEAD);
const GOOSE = makeGoose(MEAD);

// ================= SET: Wohnzimmer (Streit) =================
const HOME = set('home');
mesh(new THREE.PlaneGeometry(30, 30), noLine(M('#a07858')), HOME, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(30, 12), noLine(M('#6e7fa0')), HOME, [0, 5, -2.6], [0, 0, 0], 1, false);
const SOFA = grp(HOME, [0, 0, 0.8]); mesh(BOX, M('#c8553d'), SOFA, [0, 0.25, 0], [0, 0, 0], [1.6, 0.5, 0.7]); mesh(BOX, M('#b04a35'), SOFA, [0, 0.6, -0.3], [0, 0, 0], [1.6, 0.7, 0.15]);
const LAMP = grp(HOME, [1.6, 0, -1.8]); mesh(CYL, M('#333'), LAMP, [0, 0.8, 0], [0, 0, 0], [0.02, 1.6, 0.02]); mesh(new THREE.CylinderGeometry(0.15, 0.3, 0.3, 20), M('#ffd23f'), LAMP, [0, 1.65, 0]);
const DAD = makePerson(HOME, { hood: '#5a6b8a', hair: '#2a2230' }); DAD.root.position.set(-0.9, 0, -1.2); DAD.root.rotation.y = 0.9;
const MOM = makePerson(HOME, { hood: '#b05a8a', hair: '#5a3a22', bun: true }); MOM.root.position.set(0.9, 0, -1.2); MOM.root.rotation.y = -0.9;
const CHILD = makePerson(HOME, { hood: '#ffb23f', hair: '#3a2a20' }); CHILD.root.scale.setScalar(0.62); CHILD.root.position.set(0, 0.0, 0.95);

// ================= SET: Straße (hinterherlaufen) =================
const STR = set('street');
mesh(new THREE.PlaneGeometry(60, 60), noLine(M('#8a93a6')), STR, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(3, 60), noLine(M('#b9c0cc')), STR, [0, 0.01, 0], [-Math.PI / 2, 0, 0], 1, false);
for (let i = 0; i < 10; i++) { const s = i % 2 ? 1 : -1; mesh(BOX, M(['#d36b4e', '#e8c07a', '#7aa0c8', '#c88aa8'][i % 4]), STR, [s * 4.5, 2.5, -i * 5], [0, 0, 0], [3, 5 + (i % 3), 4]); }
const LEADER = makePerson(STR, { hood: '#8a5ab0', hair: '#2a2230' }); LEADER.root.rotation.y = Math.PI;
const FOLLOW = makePerson(STR, { hood: '#2bb3a3' }); FOLLOW.root.rotation.y = Math.PI;

// ================= SET: Weggabelung (Schluss) =================
const FORK = set('fork');
const skyF = noLine(new THREE.MeshBasicMaterial({ map: gradTex([[0, '#ff9a6a'], [0.5, '#ffd39a'], [1, '#fff0c8']]), side: THREE.BackSide, depthWrite: false }));
mesh(new THREE.SphereGeometry(150, 32, 16), skyF, FORK, [0, 0, 0], [0, 0, 0], 1, false);
mesh(new THREE.CircleGeometry(140, 48), noLine(M('#7fbf5a')), FORK, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(1.4, 12), noLine(M('#e8d3a0')), FORK, [0, 0.01, 2], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(1.2, 40), noLine(M('#e8d3a0')), FORK, [-6, 0.01, -15], [-Math.PI / 2, 0, -0.35], 1, false);
mesh(new THREE.PlaneGeometry(1.2, 40), noLine(M('#f2e0b0')), FORK, [6, 0.01, -15], [-Math.PI / 2, 0, 0.35], 1, false);
mesh(SPH, noLine(flatM('#fff3c4')), FORK, [22, 12, -100], [0, 0, 0], 9, false);
tree(FORK, [-4, 0, -8], 1.3, '#6a9a4a'); tree(FORK, [4.5, 0, -10], 1.5, '#6a9a4a'); tree(FORK, [-9, 0, -20], 2, '#5a8a3a');
const SIGN = grp(FORK, [0.9, 0, -2.4]); mesh(CYL, M('#8a5a3a'), SIGN, [0, 0.8, 0], [0, 0, 0], [0.05, 1.6, 0.05]);
const signL = mesh(BOX, M('#f2e6c9'), SIGN, [-0.35, 1.4, 0], [0, 0, 0.1], [0.7, 0.18, 0.04]); const signR = mesh(BOX, M('#f2e6c9'), SIGN, [0.35, 1.2, 0], [0, 0, -0.1], [0.7, 0.18, 0.04]);
const WAND = makePerson(FORK, { hood: '#2bb3a3' }); WAND.root.rotation.y = Math.PI;
const FCHK = makeChick(FORK);

// ================= Anker =================
let t = {};
function anchors() {
  t = { und1: at('Und', 1), oest: at('Österreich'), forscher: at('Ein', 1), kueken: at('Das', 1), erste: at('Das', 2), ihn: at('ihn', 1), ab: at('Ab'),
    es: at('watschelt') - 0.25, ueber: at('Über'), durchs: at('durchs'), sogar: at('sogar'), spaeter: at('Später'), gross: at('Groß'), schaut: at('schaut') - 0.6,
    laeuft2: at('Und', 2), praegung: at('nennen') - 0.6, was: at('Was', 2), suess: at('Süß'), wenn1: at('Wenn', 1), wenn2: at('Wenn', 2), nicht: at('Nicht'),
    sondern: at('Sondern'), wem: at('Wem'), denn: at('Denn'), du: at('schon') - 0.3 };
  t.dumm = t.suess; t.e1 = t.wenn1; t.end = window.DUR + 1.4;
  t.weiss = at('weiß'); t.perfekt = at('perfekt'); t.aufbricht = at('aufbricht'); t.laerm = at('Lärm'); t.heute = at('heute', 1); t.bekannt = at('bekannt');
  HIDECAP = T => T >= t.wem - 0.1 && T < t.denn - 0.1;
  window.t = t;
}
function tag(text, x, y, size = 64, col = '#ffd23f', rot = -0.06, s = 1) { withT(x, y, rot, s, s, () => txt(text, 0, 0, size, col, 'center', 16)); }
function heart(x, y, s, half = false, col = '#ff4f7a') {
  withT(x, y, 0, s, s, () => {
    const path = () => { ctx.beginPath(); ctx.moveTo(0, 30); ctx.bezierCurveTo(-60, -10, -40, -60, 0, -30); ctx.bezierCurveTo(40, -60, 60, -10, 0, 30); ctx.closePath(); };
    if (half) { ctx.save(); path(); ctx.clip(); ctx.fillStyle = col; ctx.fillRect(-70, -70, 70, 120); ctx.restore(); path(); ctx.setLineDash([10, 8]); fs(null, 6); ctx.setLineDash([]); LN(0, -30, 0, 30, 6); }
    else { path(); fs(col, 6); }
  });
}
const MEADL = { sky: '#fffbe8', ground: '#5a8a40', hi: 1.6, sunCol: '#fff4d8', si: 2.3, dir: [-5, 9, 6], c: [0, 0, 0], box: 6 };
// Professor + Küken laufen (Pfad entlang x)
function walkPair(T, t0, speed, profStart, gap, dir = 1, z = 0.3) {
  const d = (T - t0) * speed;
  PROF.root.position.set(profStart + d * dir, 0, z); PROF.root.rotation.y = dir > 0 ? Math.PI / 2 : -Math.PI / 2;
  pose(PROF, walkPose((T - t0) * speed / 0.9, 0.45, { head: [0.1, 0, 0] }));
  CHK.root.position.set(profStart + d * dir - gap * dir, 0, z + 0.15); CHK.root.rotation.y = PROF.root.rotation.y; CHK.root.scale.setScalar(1);
  CHK.set({ walk: (T - t0) * 3.2, headUp: 0.35, look: [0, 0.6] });
  return d;
}

function SCN(T) {
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  // ===== A: Hook – Mann + Küken laufen =====
  if (T < t.oest) {
    show(MEAD); skyMat.color.setRGB(1, 1, 1); light(MEADL); NEST.visible = false; GOOSE.root.visible = false; PROF.root.visible = CHK.root.visible = true;
    walkPair(T, 0, 0.9, -2.5, 0.9);
    if (T < t.und1) { const k = lin(T, 0, t.und1); camLerp([[1.0, 0.8, 4.6], [-1.4, 0.75, 0.3], 44], [[1.8, 0.8, 4.6], [-0.4, 0.8, 0.3], 44], ease(k)); }
    else { const k = lin(T, t.und1, t.oest); camLerp([[3.5, 1.6, 6.5], [0.5, 0.9, 0.3], 40], [[4.5, 2.2, 8.5], [1.2, 1.0, 0.3], 40], ease(k)); }
    draw3D();
    if (T > 1.4) { const [x, y] = proj(CHK.head, 0.25); heart(x, y - 60 - Math.sin(T * 4) * 10, backOut((T - 1.4) / 0.3) * 1.1); }
    if (T > 2.6 && T < t.und1) { const [x, y] = proj(PROF.head, 0.4); tag('„MAMA“', clamp(x, 220, 860), Math.max(380, y - 80), 76, '#ffffff', -0.05, backOut((T - 2.6) / 0.3)); }
    if (T >= t.und1) tag('FÜR IMMER.', 540, 460, 96, '#ffd23f', -0.06, backOut((T - t.und1 - 0.4) / 0.3) * (T > t.und1 + 0.4));
    flash(T, t.und1, 0.15);
    vignetteSoft(0.3);
    return;
  }
  // ===== B–F: Rückblende Österreich, Ei schlüpft, POV =====
  if (T < t.es) {
    show(MEAD); light(MEADL); NEST.visible = true; GOOSE.root.visible = false; PROF.root.visible = true;
    // Professor kniet neben Nest
    PROF.root.position.set(-0.45, 0, 0.1); PROF.root.rotation.y = Math.PI / 2 - 0.2;
    pose(PROF, { crouch: 0.42, legL: [1.4, 1.9], legR: [0.2, 1.8], armL: [0.8, 0.1, 1.2], armR: [0.6, 0.1, 0.9], lean: 0.35, head: [0.4, 0, 0] });
    const crack = seg(T, t.aufbricht - 0.1, t.aufbricht + 0.6);
    const wob = T > t.forscher + 0.8 && T < t.aufbricht + 0.1 ? Math.sin(T * 25) * 0.12 * seg(T, t.forscher + 0.8, t.aufbricht) : 0;
    EGG.rotation.z = wob;
    eggTop.position.set(-crack * 0.25, 0.15 + crack * 0.35, 0); eggTop.rotation.z = crack * 1.2; eggTop.visible = crack < 0.98 || true;
    CHK.root.visible = T > t.aufbricht; CHK.root.position.set(0.3, 0.1 + 0.05 * seg(T, t.aufbricht, t.kueken), 0.4); CHK.root.rotation.y = -Math.PI / 2 + 0.4; CHK.root.scale.setScalar(lerp(0.6, 0.9, seg(T, t.aufbricht, t.erste)));
    const open = seg(T, t.kueken + 0.5, t.kueken + 0.9);
    CHK.set({ blink: T < t.kueken + 0.5 ? 1 : 1 - open, headUp: T >= t.erste ? 0.6 : 0.2, look: T >= t.erste ? [0, 1] : [0, 0] });
    const sep = T < t.forscher ? 0.85 : 0.55;
    let A, B, k;
    if (T < t.forscher) { k = lin(T, t.oest, t.forscher); A = [[0, 6, 16], [0, 1, -3], 44]; B = [[0, 4.5, 12], [0, 0.8, -2], 44]; }
    else if (T < t.kueken) { k = lin(T, t.forscher, t.kueken); A = [[1.6, 0.9, 2.6], [0.0, 0.45, 0.3], 40]; B = [[1.3, 0.6, 1.7], [0.2, 0.3, 0.4], 38]; }
    else if (T < t.erste) { k = lin(T, t.kueken, t.erste); A = [[-0.15, 0.5, 1.05], [0.3, 0.4, 0.4], 38]; B = [[-0.1, 0.48, 0.95], [0.3, 0.42, 0.4], 36]; }
    else if (T < t.ab) { k = lin(T, t.erste, t.ab); A = [[0.12, 0.45, 0.45], [-0.45, 1.15, 0.1], 62]; B = [[0.1, 0.44, 0.44], [-0.45, 1.2, 0.1], 56]; } // POV
    else { k = lin(T, t.ab, t.es); A = [[1.8, 0.9, 2.4], [-0.1, 0.6, 0.2], 40]; B = [[1.5, 0.8, 2.0], [-0.1, 0.6, 0.2], 40]; }
    camLerp(A, B, ease(k), T > t.aufbricht && T < t.aufbricht + 0.2 ? 0.02 : 0, T);
    if (T >= t.erste && T < t.ab) { CHK.root.visible = false; PROF.head.updateWorldMatrix(true, false); const hp = new THREE.Vector3().setFromMatrixPosition(PROF.head.matrixWorld); const kk = ease(lin(T, t.erste, t.ab)); cam([0.42, 0.4, 0.6], [hp.x, hp.y + 0.05, hp.z], lerp(64, 54, kk)); }
    draw3D({ sepia: sep, contrast: 1.03 });
    if (T < t.forscher) { tag('ÖSTERREICH', 540, 440, 104, '#fff2cf', -0.04, backOut((T - t.oest) / 0.3)); alpha(seg(T, t.oest + 0.8, t.oest + 1.1), () => tag('vor fast 100 Jahren', 540, 560, 64, '#ffffff', -0.03)); }
    if (T > t.aufbricht && T < t.kueken) { const [x, y] = proj(EGG); impactStar(x, y - 40, backOut((T - t.aufbricht) / 0.2) * 0.6, 'KNACK!', '#fff2cf'); }
    if (T >= t.ihn && T < t.ab) { for (let i = 0; i < 3; i++) heart(300 + i * 240, 520 - (T - t.ihn) * 120 - i * 30, backOut((T - t.ihn - i * 0.12) / 0.3) * 0.9); }
    if (T >= t.ab) { const [x, y] = proj(PROF.head, 0.35); tag('MAMA', clamp(x, 220, 860), Math.max(400, y - 90), 110, '#ff4f7a', -0.06, backOut((T - t.ab - 0.3) / 0.3) * (T > t.ab + 0.3)); }
    flash(T, t.oest, 0.25, '#fff2cf'); flash(T, t.forscher, 0.12); flash(T, t.erste, 0.12); flash(T, t.ab, 0.12);
    vignetteSoft(0.45);
    return;
  }
  // ===== G: Hinterherwatscheln – Wiese, Haus, Fluss =====
  if (T < t.spaeter) {
    show(MEAD); light(MEADL); NEST.visible = false; GOOSE.root.visible = false; PROF.root.visible = CHK.root.visible = true;
    if (T < t.durchs) { walkPair(T, t.es, 0.9, -2.0, 0.85); const k = lin(T, t.es, t.durchs); camLerp([[0.5, 0.6, 4.0], [-1.0, 0.6, 0.3], 42], [[1.5, 0.7, 4.0], [0.3, 0.6, 0.3], 42], ease(k)); }
    else if (T < t.sogar) { // durchs Haus: läuft auf Haustür zu
      const d = (T - t.durchs) * 1.0; PROF.root.position.set(-11.0, 0, 3.2 - d); PROF.root.rotation.y = Math.PI; pose(PROF, walkPose(d / 0.9, 0.45));
      CHK.root.position.set(-11.0, 0, 4.0 - d); CHK.root.rotation.y = Math.PI; CHK.set({ walk: d * 3.2, headUp: 0.35 });
      camLerp([[-9.0, 1.2, 6.5], [-11.0, 1.0, 1.5], 42], [[-9.4, 1.3, 6.0], [-11.0, 1.0, 1.2], 42], lin(T, t.durchs, t.sogar));
    } else { // im Fluss schwimmen
      const d = (T - t.sogar) * 0.6; const bob = Math.sin(T * 4) * 0.03;
      PROF.root.position.set(14, -0.95 + bob, 1.0 - d); PROF.root.rotation.y = Math.PI; pose(PROF, { armL: [0.2, 1.4 + Math.sin(T * 5) * 0.3, 0.3], armR: [0.2, 1.4 - Math.sin(T * 5) * 0.3, 0.3], head: [-0.1, 0, 0] });
      CHK.root.position.set(14, -0.08 + bob, 2.0 - d); CHK.root.rotation.y = Math.PI; CHK.set({ headUp: 0.2 });
      camLerp([[16.0, 1.5, 4.5], [14, 0.3, 0.8], 40], [[15.5, 1.3, 3.8], [14, 0.3, 0.6], 40], lin(T, t.sogar, t.spaeter));
    }
    draw3D();
    if (T < t.durchs) tag('ÜBER DIE WIESE', 540, 440, 76, '#ffffff', -0.04, backOut((T - t.ueber) / 0.3) * (T > t.ueber));
    else if (T < t.sogar) tag('DURCHS HAUS', 540, 440, 76, '#ffffff', -0.04, backOut((T - t.durchs) / 0.3));
    else tag('SOGAR IN DEN FLUSS', 540, 440, 72, '#ffffff', -0.04, backOut((T - t.sogar) / 0.3));
    flash(T, t.es, 0.15); flash(T, t.durchs, 0.12); flash(T, t.sogar, 0.12);
    vignetteSoft(0.3);
    return;
  }
  // ===== H–I: Echte Gans kommt – Küken läuft trotzdem zu ihm =====
  if (T < t.praegung) {
    show(MEAD); light(MEADL); NEST.visible = false; PROF.root.visible = CHK.root.visible = GOOSE.root.visible = true;
    PROF.root.position.set(-1.6, 0, 0.2); PROF.root.rotation.y = 0.6; pose(PROF, { armL: [0.05, 0.12, 0.15], armR: [0.05, 0.12, 0.15], head: [0.25, 0, 0] });
    const gin = seg(T, t.spaeter - 0.3, t.spaeter + 1.4);
    GOOSE.root.position.set(lerp(3.4, 1.3, gin), 0, 0.3); GOOSE.root.rotation.y = -Math.PI / 2 + 0.3; GOOSE.set({ walk: gin < 0.99 ? T * 1.6 : null });
    GOOSE.root.scale.setScalar(1.2);
    const go = seg(T, t.laeuft2 + 0.1, t.praegung - 0.1);
    CHK.root.position.set(lerp(0.0, -1.0, go), 0, 0.8); CHK.root.scale.setScalar(1);
    CHK.root.rotation.y = T < t.laeuft2 ? Math.PI / 2 - 0.3 : -Math.PI / 2 - 0.2;
    CHK.set({ walk: go > 0 && go < 1 ? T * 3.2 : null, headUp: T < t.laeuft2 ? 0.3 : 0.4, look: [0, 0.4], turn: 0 });
    let A, B, k;
    if (T < t.schaut) { k = lin(T, t.spaeter, t.schaut); A = [[1.5, 0.9, 4.8], [1.5, 0.7, 0.3], 42]; B = [[1.2, 0.9, 4.2], [1.0, 0.7, 0.3], 42]; }
    else if (T < t.laeuft2) { k = lin(T, t.schaut, t.laeuft2); A = [[-1.4, 0.55, 3.2], [0.6, 0.6, 0.5], 44]; B = [[-1.3, 0.55, 2.9], [0.6, 0.65, 0.5], 44]; }
    else { k = lin(T, t.laeuft2, t.praegung); A = [[0.4, 1.3, 5.2], [-0.6, 0.6, 0.4], 42]; B = [[0.2, 1.2, 4.4], [-0.8, 0.6, 0.4], 42]; }
    camLerp(A, B, ease(k));
    draw3D();
    if (T >= t.gross && T < t.schaut) {
      [['GROSS', t.gross], ['WEISS', t.weiss], ['PERFEKT', t.perfekt]].forEach(([w, tt], i) => { if (T > tt - 0.05) { const s = backOut((T - tt + 0.05) / 0.25); withT(300, 470 + i * 110, -0.04, s, s, () => { C(-70, 0, 36); fs('#2fa84f', 6); LN(-88, 0, -74, 16, 9, '#fff'); LN(-74, 16, -50, -14, 9, '#fff'); txt(w, -20, 0, 76, '#ffffff', 'left', 14); }); } });
    }
    if (T >= t.schaut && T < t.laeuft2) { const [x, y] = proj(CHK.head, 0.2); tag('?', x, y - 90, 150, '#ffd23f', 0.1, backOut((T - t.schaut - 0.3) / 0.3) * (T > t.schaut + 0.3)); }
    if (T >= t.laeuft2) { const [x, y] = proj(CHK.head, 0.25); heart(x, y - 70, backOut((T - t.laeuft2 - 0.3) / 0.3) * (T > t.laeuft2 + 0.3)); const [gx, gy] = proj(GOOSE.head, 0.3); tag('?!', gx, gy - 60, 90, '#ffffff', 0.1, backOut((T - t.laeuft2 - 0.5) / 0.3) * (T > t.laeuft2 + 0.5)); }
    flash(T, t.spaeter, 0.15); flash(T, t.schaut, 0.12); flash(T, t.laeuft2, 0.12);
    vignetteSoft(0.3);
    return;
  }
  // ===== J: Prägung =====
  if (T < t.suess) {
    show(MEAD); light(MEADL); NEST.visible = false; GOOSE.root.visible = false; PROF.root.visible = CHK.root.visible = true;
    walkPair(T, t.praegung, 0.7, -1.2, 0.85);
    const k = lin(T, t.praegung, t.suess);
    camLerp([[0.5, 1.1, 4.8], [-0.4, 0.7, 0.3], 42], [[1.0, 1.0, 4.2], [0.3, 0.6, 0.3], 42], ease(k));
    draw3D();
    const st = at('Prägung'); if (T > st - 0.1) { const sp = backOut((T - st + 0.1) / 0.25); withT(540, 1180, -0.12, 1.6 - 0.6 * sp, 1.6 - 0.6 * sp, () => { RR(-270, -75, 540, 150, 18); ctx.fillStyle = 'rgba(255,255,255,0.88)'; ctx.fill(); fs(null, 11, '#e8402e'); txt('PRÄGUNG', 0, 4, 92, '#e8402e', 'center', 0); }); }
    if (T > t.was) tag('ERSTES = NORMAL', 540, 470, 80, '#ffd23f', -0.04, backOut((T - t.was) / 0.3));
    flash(T, t.praegung, 0.12);
    vignetteSoft(0.3);
    return;
  }
  // ===== K: Süß, denkst du? =====
  if (T < t.wenn1) {
    show(MEAD); light(MEADL); PROF.root.visible = false; GOOSE.root.visible = false; CHK.root.visible = true; NEST.visible = false;
    CHK.root.position.set(0, 0, 0.3); CHK.root.rotation.y = 0.2; CHK.root.scale.setScalar(1); CHK.set({ headUp: 0.15, look: [0.2, 0.2] });
    const k = lin(T, t.suess, t.wenn1);
    camLerp([[0.3, 0.55, 1.9], [0, 0.38, 0.3], 34], [[0.25, 0.5, 1.6], [0, 0.38, 0.3], 32], ease(k));
    draw3D({ gray: 0.85, contrast: 1.1 }); flash(T, t.suess, 0.15, '#000'); vignetteSoft(0.6);
    return;
  }
  // ===== L: Lärm = Zuhause =====
  if (T < t.wenn2) {
    show(HOME); light({ sky: '#ffe6c8', ground: '#6a5040', hi: 1.3, sunCol: '#ffe0b0', si: 2.0, dir: [2, 7, 5], c: [0, 0.6, 0], box: 4, bg: new THREE.Color('#6e7fa0') });
    const a = Math.sin(T * 9), b = Math.sin(T * 8 + 1);
    pose(DAD, { armL: [1.2 + a * 0.3, 0.4, 0.6], armR: [0.3, 0.6 + b * 0.3, 1.0], lean: 0.12, head: [-0.1, 0, 0] });
    pose(MOM, { armL: [0.4, 0.8 + b * 0.4, 1.4], armR: [1.3 + a * 0.3, 0.3, 0.4], lean: 0.12, head: [-0.1, 0, 0] });
    pose(CHILD, { crouch: 0.4, legL: [1.5, 1.5], legR: [1.5, 1.5], armL: [1.6, -0.6, 2.2], armR: [1.6, -0.6, 2.2], head: [0.35, 0, 0], y: 0.42 });
    const k = lin(T, t.wenn1, t.wenn2);
    camLerp([[0.3, 1.5, 5.4], [0, 1.0, -0.4], 42], [[0.2, 1.4, 4.6], [0, 1.0, -0.2], 42], ease(k), 0.015, T);
    draw3D();
    if (T > t.wenn1 + 0.6) { const [x1, y1] = proj(DAD.head, 0.3), [x2, y2] = proj(MOM.head, 0.3); [[x1, y1, -1], [x2, y2, 1]].forEach(([x, y, s], i) => { const sc = 1 + 0.08 * Math.sin(T * 18 + i); withT(clamp(x + s * 60, 240, 840), Math.max(440, y - 120), s * 0.12, sc, sc, () => { star(0, 0, 120, 80, 12, 0.3); fs('#fff', 7); txt(i ? '!!!' : '#@%!', 0, 4, 64, '#e8402e', 'center', 0); }); }); }
    if (T > t.laerm) tag('LÄRM = ZUHAUSE', 540, 1180, 84, '#ffd23f', -0.05, backOut((T - t.laerm) / 0.3));
    flash(T, t.wenn1, 0.2);
    vignetteSoft(0.4);
    return;
  }
  // ===== M–N: halbe Liebe hinterherlaufen =====
  if (T < t.denn) {
    show(STR); light({ sky: '#eef0ff', ground: '#606878', hi: 1.4, sunCol: '#fff0e0', si: 2.2, dir: [-4, 8, 6], c: [0, 0, -2], box: 8, bg: new THREE.Color('#c8d0e0') });
    const d = (T - t.wenn2) * 1.0;
    LEADER.root.position.set(0.2, 0, -d - 2.2); pose(LEADER, walkPose(d / 0.9, 0.5));
    FOLLOW.root.position.set(-0.2, 0, -d); pose(FOLLOW, walkPose(d / 0.9 + 0.3, 0.5, { armL: [1.2, 0.1, 0.1] }));
    const k = lin(T, t.wenn2, t.denn);
    const cz = -d;
    camLerp([[1.8, 1.8, cz + 4.2], [0, 1.1, cz - 1.2], 42], [[1.2, 1.6, cz + 3.6], [0, 1.1, cz - 1.2], 42], ease(lin(T, t.wenn2, t.nicht)));
    draw3D({ gray: T >= t.wem - 0.1 ? 0.3 : 0.1 });
    if (T > t.wenn2 + 0.6) { const [x, y] = proj(LEADER.head, 0.35); heart(x, y - 70, backOut((T - t.wenn2 - 0.6) / 0.3) * 1.1, true); }
    if (T >= t.heute && T < t.nicht) { const [x, y] = proj(FOLLOW.head, 0.35); tag('HALB?', x, y - 80, 70, '#ffffff', 0.08, backOut((T - t.heute) / 0.3)); }
    if (T >= t.nicht && T < t.wem) {
      const row = (txtS, ok, y, t0) => { if (T < t0) return; const s = backOut((T - t0) / 0.25); withT(330, y, -0.04, s, s, () => { C(-70, 0, 36); fs(ok ? '#2fa84f' : '#e8402e', 6); if (ok) { LN(-88, 0, -74, 16, 9, '#fff'); LN(-74, 16, -50, -14, 9, '#fff'); } else { LN(-84, -14, -56, 14, 9, '#fff'); LN(-56, -14, -84, 14, 9, '#fff'); } txt(txtS, -20, 0, 76, '#ffffff', 'left', 14); }); };
      row('GUT FÜR DICH', false, 470, at('gut') - 0.1); row('BEKANNT', true, 590, t.bekannt - 0.1);
    }
    if (T >= t.wem - 0.1) ctaCard(T, t.wem - 0.1, 'Wem läufst du hinterher,', 'nur weil er zuerst da war?', 'Schreib es in die Kommentare');
    flash(T, t.wenn2, 0.2); flash(T, t.nicht, 0.12);
    vignetteSoft(0.4);
    return;
  }
  // ===== O: Schluss – Weggabelung, du wählst =====
  {
    show(FORK); light({ sky: '#ffe2c0', ground: '#6a8040', hi: 1.5, sunCol: '#ffc890', si: 2.4, dir: [6, 6, -6], c: [0, 0, -1], box: 8 });
    const go = seg(T, t.du, t.end - 0.4);
    WAND.root.position.set(lerp(0, 1.6, go), 0, lerp(0, -4.5, go)); WAND.root.rotation.y = Math.PI + 0.3 * go; pose(WAND, go > 0 ? walkPose(go * 4, 0.45) : { head: [-0.15, 0.4 * Math.sin(T * 0.8), 0] });
    FCHK.root.position.set(lerp(-0.6, -2.6, seg(T, t.denn, t.du)), 0, lerp(0.4, -2.5, seg(T, t.denn, t.du))); FCHK.root.rotation.y = Math.PI - 0.6; FCHK.set({ walk: T < t.du ? T * 3 : null, headUp: 0.3 });
    const p = lin(T, t.denn, t.end);
    camLerp([[0.6, 1.4, 4.2], [0.2, 1.2, -2], 44], [[0.4, 2.4, 5.8], [0.8, 1.6, -6], 46], ease(p));
    draw3D();
    if (T > t.du) tag('DU SCHON.', 540, 520, 120, '#ffd23f', -0.06, backOut((T - t.du) / 0.3));
    flash(T, t.denn, 0.25);
    fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
  }
}
SCENE = SCN;
await boot('../vo/kueken.json'); anchors(); window.ready = true;
