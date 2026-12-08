/* IN DIESER STADT … – „Ohne Schirm“ (KICKZ, Klotzfiguren, Regen) – 3D Clean-Cel */
import { THREE, M, flatM, noLine, mesh, grp, BOX, SPH, CYL, CONE, canvasTex, gradTex, light, cam, camLerp, proj, set, show, draw3D, scene, camera, textPlane } from './lib3d.js';

// ---------------------------------------------------------------- Gesichter
const FACE = {};
function faceTex(expr, cat = false) {
  const k = expr + (cat ? 'c' : '');
  if (FACE[k]) return FACE[k];
  return FACE[k] = canvasTex(256, 256, (c) => {
    c.clearRect(0, 0, 256, 256);
    c.fillStyle = '#1d1b26'; c.strokeStyle = '#1d1b26'; c.lineCap = 'round'; c.lineJoin = 'round';
    const ey = cat ? 105 : 112, ex = cat ? 62 : 46;
    const eye = (x, big) => {
      if (expr === 'joy') { c.lineWidth = 14; c.beginPath(); c.arc(x, ey + 8, 20, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); return; }
      if (expr === 'cry') { c.lineWidth = 12; c.beginPath(); c.moveTo(x - 18, ey); c.lineTo(x + 18, ey); c.stroke(); c.fillStyle = '#7ec8ff'; c.beginPath(); c.ellipse(x + (x < 128 ? -6 : 6), ey + 34, 9, 16, 0, 0, 7); c.fill(); c.fillStyle = '#1d1b26'; return; }
      const rx = big ? 22 : 15, ry = big ? 30 : 21;
      c.beginPath(); c.ellipse(x, ey, rx, ry, 0, 0, 7); c.fill();
      c.fillStyle = '#fff'; c.beginPath(); c.ellipse(x + rx * 0.35, ey - ry * 0.35, rx * 0.32, ry * 0.3, 0, 0, 7); c.fill(); c.fillStyle = '#1d1b26';
    };
    const big = expr === 'shock';
    eye(128 - ex, big); eye(128 + ex, big);
    c.lineWidth = 11;
    if (expr === 'sad' || expr === 'wobble' || expr === 'cry') { // besorgte Brauen
      c.beginPath(); c.moveTo(128 - ex - 26, ey - 32); c.lineTo(128 - ex + 18, ey - 46); c.stroke();
      c.beginPath(); c.moveTo(128 + ex + 26, ey - 32); c.lineTo(128 + ex - 18, ey - 46); c.stroke();
    }
    if (expr === 'shock') { c.beginPath(); c.moveTo(128 - ex - 20, ey - 52); c.lineTo(128 - ex + 20, ey - 58); c.stroke(); c.beginPath(); c.moveTo(128 + ex + 20, ey - 52); c.lineTo(128 + ex - 20, ey - 58); c.stroke(); }
    const my = cat ? 172 : 182;
    if (cat) { c.fillStyle = '#ff8fb0'; c.beginPath(); c.moveTo(118, 148); c.lineTo(138, 148); c.lineTo(128, 160); c.closePath(); c.fill(); c.fillStyle = '#1d1b26';
      c.lineWidth = 5; for (const s of [-1, 1]) for (const d of [-8, 6]) { c.beginPath(); c.moveTo(128 + s * 40, 158 + d * 0.4); c.lineTo(128 + s * 105, 150 + d * 1.6); c.stroke(); } c.lineWidth = 9; }
    if (expr === 'neutral') { c.beginPath(); c.moveTo(108, my); c.lineTo(148, my); c.stroke(); }
    else if (expr === 'smile') { c.beginPath(); c.arc(128, my - 22, 30, Math.PI * 0.2, Math.PI * 0.8); c.stroke(); }
    else if (expr === 'sad' || expr === 'cry') { c.beginPath(); c.arc(128, my + 26, 26, Math.PI * 1.22, Math.PI * 1.78); c.stroke(); }
    else if (expr === 'shock') { c.beginPath(); c.ellipse(128, my, 18, 24, 0, 0, 7); c.fill(); }
    else if (expr === 'wobble') { c.lineWidth = 8; c.beginPath(); c.moveTo(100, my); for (let i = 1; i <= 8; i++) c.lineTo(100 + i * 7, my + (i % 2 ? -7 : 7)); c.stroke(); }
    else if (expr === 'happy' || expr === 'joy') { c.beginPath(); c.moveTo(92, my - 14); c.quadraticCurveTo(128, my + 52, 164, my - 14); c.closePath(); c.fill(); c.fillStyle = '#ff6f7d'; c.beginPath(); c.ellipse(128, my + 14, 17, 9, 0, 0, 7); c.fill(); }
  });
}

// ---------------------------------------------------------------- Klotzfigur (schaut nach +z), Füße y=0, ~2.2 hoch
function makeBlock(parent, o = {}) {
  const c = { shirt: '#3fa7d6', pants: '#3b4a6b', skin: '#f2c9a0', hair: '#3a2a20', style: 'short', ...o };
  const root = grp(parent);
  const hips = grp(root, [0, 0.82, 0]);
  const torso = grp(hips);
  mesh(BOX, M(c.shirt), torso, [0, 0.4, 0], [0, 0, 0], [0.8, 0.8, 0.42]);
  if (c.stripe) for (let i = 0; i < 3; i++) mesh(BOX, M(c.stripe), torso, [0, 0.18 + i * 0.22, 0], [0, 0, 0], [0.81, 0.09, 0.43]);
  if (c.logo) textPlane(torso, c.logo, [0, 0.47, 0.215], 0.3, 0.3, { bg: c.logoBg || c.shirt, col: c.logoCol || '#fff', size: 380 });
  const head = grp(torso, [0, 0.8, 0]);
  mesh(BOX, M(c.skin), head, [0, 0.29, 0], [0, 0, 0], [0.56, 0.56, 0.56]);
  const fm = noLine(new THREE.MeshBasicMaterial({ map: faceTex('neutral'), transparent: true, depthWrite: false }));
  mesh(new THREE.PlaneGeometry(0.5, 0.5), fm, head, [0, 0.27, 0.283], [0, 0, 0], 1, false);
  if (c.style === 'short' || c.style === 'long' || c.style === 'bun') {
    mesh(BOX, M(c.hair), head, [0, 0.6, -0.02], [0, 0, 0], [0.6, 0.12, 0.62]);
    mesh(BOX, M(c.hair), head, [0, 0.4, -0.27], [0, 0, 0], [0.6, 0.38, 0.1]);
    for (const s of [-1, 1]) mesh(BOX, M(c.hair), head, [s * 0.29, 0.45, -0.05], [0, 0, 0], [0.04, 0.26, 0.5]);
  }
  if (c.style === 'long') { mesh(BOX, M(c.hair), head, [0, 0.1, -0.26], [0, 0, 0], [0.62, 0.7, 0.14]); for (const s of [-1, 1]) mesh(BOX, M(c.hair), head, [s * 0.31, 0.15, 0.02], [0, 0, 0], [0.06, 0.6, 0.4]); }
  if (c.style === 'bun') mesh(BOX, M(c.hair), head, [0, 0.74, -0.12], [0, 0, 0], [0.24, 0.2, 0.24]);
  if (c.style === 'bald') { for (const s of [-1, 1]) mesh(BOX, M(c.hair), head, [s * 0.29, 0.32, -0.08], [0, 0, 0], [0.05, 0.18, 0.4]); }
  if (c.glasses) { for (const s of [-1, 1]) mesh(new THREE.TorusGeometry(0.07, 0.015, 6, 16), M('#222'), head, [s * 0.11, 0.33, 0.29]); }
  let cap = null;
  if (c.cap) { cap = grp(head, [0, 0.6, 0]); mesh(BOX, M(c.cap), cap, [0, 0.03, -0.02], [0, 0, 0], [0.6, 0.16, 0.62]); mesh(BOX, M(c.cap), cap, [0, -0.04, 0.38], [0, 0, 0], [0.56, 0.05, 0.3]); }
  const arms = [], legs = [];
  for (const s of [1, -1]) {
    const A = grp(torso, [s * 0.52, 0.72, 0]);
    mesh(BOX, M(c.sleeve || c.shirt), A, [0, -0.25, 0], [0, 0, 0], [0.24, 0.52, 0.26]);
    mesh(BOX, M(c.skin), A, [0, -0.62, 0], [0, 0, 0], [0.22, 0.22, 0.24]);
    arms.push(A);
    const L = grp(hips, [s * 0.2, 0, 0]);
    mesh(BOX, M(c.pants), L, [0, -0.36, 0], [0, 0, 0], [0.36, 0.72, 0.38]);
    mesh(BOX, M(c.shoe || '#f4f4f4'), L, [0, -0.76, 0.05], [0, 0, 0], [0.37, 0.14, 0.46]);
    legs.push(L);
  }
  const P = { root, hips, torso, head, arms, legs, cap, fm, c,
    face(e) { fm.map = faceTex(e); },
    pose(q = {}) {
      const aL = q.armL || [0, 0.06], aR = q.armR || [0, 0.06];
      arms[0].rotation.set(-aL[0], 0, aL[1]); arms[1].rotation.set(-aR[0], 0, -aR[1]);
      const lL = q.legL || 0, lR = q.legR || 0; legs[0].rotation.set(-lL, 0, 0); legs[1].rotation.set(-lR, 0, 0);
      head.rotation.set(q.headX || 0, q.headY || 0, q.headZ || 0);
      torso.rotation.set(q.lean || 0, 0, q.tilt || 0);
      hips.position.y = 0.82 + (q.y || 0);
    } };
  P.pose(); return P;
}
const walk = (ph, a = 0.55, ex = {}) => { const s = Math.sin(ph * Math.PI * 2); return { armL: [s * a, 0.06], armR: [-s * a, 0.06], legL: -s * a, legR: s * a, y: Math.abs(Math.cos(ph * Math.PI * 2)) * 0.05, ...ex }; };
const sit = (ex = {}) => ({ legL: 1.57, legR: 1.57, y: -0.38, armL: [0.25, 0.05], armR: [0.25, 0.05], ...ex });
const raise = { armL: [2.9, 0.25], armR: [2.9, 0.25] };

// ---------------------------------------------------------------- Kater (schaut nach +z), ~0.6 hoch
function makeCat(parent) {
  const col = '#f39c3d', dk = '#d9782a';
  const root = grp(parent);
  const body = grp(root, [0, 0.22, 0]);
  mesh(BOX, M(col), body, [0, 0, -0.05], [0, 0, 0], [0.34, 0.3, 0.5]);
  for (let i = 0; i < 3; i++) mesh(BOX, M(dk), body, [0, 0.151, -0.2 + i * 0.13], [0, 0, 0], [0.3, 0.01, 0.05]);
  const head = grp(body, [0, 0.24, 0.18]);
  mesh(BOX, M(col), head, [0, 0, 0], [0, 0, 0], [0.38, 0.32, 0.3]);
  for (const s of [-1, 1]) mesh(CONE, M(col), head, [s * 0.12, 0.2, 0], [0, 0, 0], [0.07, 0.14, 0.06]);
  const fm = noLine(new THREE.MeshBasicMaterial({ map: faceTex('wobble', true), transparent: true, depthWrite: false }));
  mesh(new THREE.PlaneGeometry(0.34, 0.34), fm, head, [0, -0.01, 0.152], [0, 0, 0], 1, false);
  for (const [x, z] of [[-0.11, 0.15], [0.11, 0.15], [-0.11, -0.22], [0.11, -0.22]]) mesh(BOX, M(col), root, [x, 0.06, z], [0, 0, 0], [0.09, 0.14, 0.09]);
  const tail = grp(body, [0, 0.08, -0.3], [-0.6, 0, 0]); mesh(BOX, M(dk), tail, [0, 0.18, 0], [0, 0, 0], [0.07, 0.36, 0.07]);
  const cap = grp(head, [0, 0.2, 0.02], [0, 0, 0.12]); mesh(BOX, M('#ff8a1f'), cap, [0, 0.02, -0.01], [0, 0, 0], [0.4, 0.1, 0.34]); mesh(BOX, M('#ff8a1f'), cap, [0, -0.02, 0.22], [0, 0, 0], [0.36, 0.03, 0.18]);
  cap.visible = false;
  return { root, body, head, tail, cap, face(e) { fm.map = faceTex(e, true); } };
}

// ---------------------------------------------------------------- Requisiten
function makeUmbrella(parent, col) {
  const g = grp(parent);
  const can = grp(g, [0, 1.0, 0]);
  mesh(new THREE.SphereGeometry(1, 16, 6, 0, Math.PI * 2, 0, Math.PI * 0.42), M(col, { side: THREE.DoubleSide }), can, [0, -0.25, 0], [0, 0, 0], [0.82, 0.55, 0.82]);
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; mesh(BOX, M('#ffffff'), can, [Math.cos(a) * 0.4, 0.0, Math.sin(a) * 0.4], [0, -a, 0.75], [0.45, 0.02, 0.02], false); }
  mesh(SPH, M('#1d1b26'), can, [0, 0.33, 0], [0, 0, 0], 0.04, false);
  mesh(CYL, M('#5a4a3a'), g, [0, 0.5, 0], [0, 0, 0], [0.018, 1.05, 0.018], false);
  mesh(new THREE.TorusGeometry(0.06, 0.018, 6, 12, Math.PI), M('#5a4a3a'), g, [0.06, 0.0, 0], [0, 0, Math.PI], 1, false);
  return g;
}
const BALLTEX = canvasTex(256, 128, (c) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, 256, 128); c.fillStyle = '#1d1b26'; for (const [x, y] of [[30, 30], [100, 70], [170, 25], [230, 80], [60, 105], [140, 110], [200, 125], [0, 80]]) { c.beginPath(); for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; c.lineTo(x + Math.cos(a) * 17, y + Math.sin(a) * 17); } c.fill(); } });
function makeBall(parent) { return mesh(new THREE.SphereGeometry(0.19, 24, 16), new THREE.MeshToonMaterial({ map: BALLTEX, gradientMap: null }), parent, [0, 0.19, 0]); }

// ================================================================ SET: STADT
const TOWN = set('town');
mesh(new THREE.SphereGeometry(150, 32, 16), noLine(new THREE.MeshBasicMaterial({ map: gradTex([[0, '#7f93ab'], [0.45, '#a9b8c9'], [1, '#c9d2dc']]), side: THREE.BackSide, depthWrite: false, fog: false })), TOWN, [0, 0, 0], [0, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(160, 120), noLine(M('#8d949c')), TOWN, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);           // Platz/Pflaster
mesh(new THREE.PlaneGeometry(70, 4.2), noLine(M('#5d646d')), TOWN, [10, 0.005, 0], [-Math.PI / 2, 0, 0], 1, false);       // Straße
for (let i = 0; i < 14; i++) mesh(new THREE.PlaneGeometry(1.4, 0.16), noLine(flatM('#e9e4c8')), TOWN, [-14 + i * 3.6, 0.01, 0], [-Math.PI / 2, 0, 0], 1, false);
for (const z of [-2.2, 2.2]) mesh(BOX, M('#b9bec4'), TOWN, [10, 0.06, z], [0, 0, 0], [70, 0.12, 0.2]);
// Pfützen
const PUDDLES = [[3, 3.2, 1.5, 0.8], [-3, -3.2, 1.1, 0.6], [9, 1.2, 0.9, 0.5], [16, -1.0, 1.2, 0.6], [-8, 2.8, 1.0, 0.55]];
for (const [x, z, a, b] of PUDDLES) mesh(new THREE.CircleGeometry(1, 28), noLine(M('#6f8db0')), TOWN, [x, 0.02, z], [-Math.PI / 2, 0, 0], [a, b, 1], false);
// Häuserzeile
const HC = ['#c4553f', '#e8c25a', '#6fa8d8', '#e8a0b4', '#8fc27a', '#d98a4e', '#b48ad0', '#c4553f', '#f0e0c0', '#6fa8d8', '#e8c25a', '#d0604a'];
const WIN_LIT = new THREE.MeshBasicMaterial({ color: '#ffe7a8' }), WIN_DK = new THREE.MeshBasicMaterial({ color: '#3d4a5c' });
for (let i = 0; i < 12; i++) {
  const x = -34 + i * 5.6, h = 4.6 + hash(i) * 2.6, w = 5.2;
  const hg = grp(TOWN, [x, 0, -7.2]);
  mesh(BOX, M(HC[i]), hg, [0, h / 2, 0], [0, 0, 0], [w, h, 3]);
  const roof = mesh(new THREE.CylinderGeometry(0.01, 1, 1, 4, 1), M(i % 2 ? '#7a3b2e' : '#4a4f5c'), hg, [0, h + 0.75, 0], [0, Math.PI / 4, 0], [w * 0.74, 1.5, 2.3]);
  mesh(BOX, M('#7a4b2e'), hg, [w * 0.18, 0.75, 1.51], [0, 0, 0], [0.9, 1.5, 0.05]);
  mesh(SPH, M('#e8c25a'), hg, [w * 0.18 + 0.3, 0.75, 1.56], [0, 0, 0], 0.05);
  for (let r = 0; r < 2; r++) for (let k = 0; k < 2; k++) { if (r === 0 && k === 1) continue; const wx = -w * 0.25 + k * w * 0.45, wy = 1.0 + r * 1.9 + (r ? 0.2 : 0);
    if (r === 0 && k === 0) { mesh(BOX, M('#ffffff'), hg, [wx, 1.2, 1.51], [0, 0, 0], [1.2, 1.0, 0.04]); mesh(new THREE.PlaneGeometry(1.05, 0.85), noLine(hash(i * 3 + r * 2 + k) > 0.4 ? WIN_LIT : WIN_DK), hg, [wx, 1.2, 1.535], [0, 0, 0], 1, false); continue; }
    mesh(BOX, M('#ffffff'), hg, [wx, wy + 0.6, 1.51], [0, 0, 0], [1.0, 1.1, 0.04]); mesh(new THREE.PlaneGeometry(0.85, 0.95), noLine(hash(i * 3 + r * 2 + k) > 0.45 ? WIN_LIT : WIN_DK), hg, [wx, wy + 0.6, 1.535], [0, 0, 0], 1, false); }
  if (i % 3 === 1) { const aw = grp(hg, [0, 2.3, 1.6]); for (let k = 0; k < 6; k++) mesh(BOX, M(k % 2 ? '#ffffff' : HC[(i + 4) % 12]), aw, [-1.25 + k * 0.5, 0, 0.35], [0.5, 0, 0], [0.5, 0.05, 0.9]); }
}
// Laternen + Bäume (Bäume biegen sich im Wind)
const TREES = [];
for (const x of [-20, -6, 6, 18, 28]) { const g = grp(TOWN, [x, 0, -4.4]); mesh(CYL, M('#3a3f48'), g, [0, 1.9, 0], [0, 0, 0], [0.07, 3.8, 0.07]); mesh(BOX, M('#3a3f48'), g, [0, 3.85, 0.25], [0, 0, 0], [0.12, 0.08, 0.6]); mesh(BOX, noLine(flatM('#fff1c4')), g, [0, 3.72, 0.45], [0, 0, 0], [0.26, 0.22, 0.26]); }
for (const x of [-26, -12, 0, 12, 24]) { const g = grp(TOWN, [x, 0, -4.6]); const top = grp(g); mesh(BOX, M('#7a5236'), top, [0, 1.1, 0], [0, 0, 0], [0.3, 2.2, 0.3]); [[0, 2.6, 0, 1.1], [0.5, 2.2, 0.2, 0.8], [-0.5, 2.3, -0.1, 0.8], [0, 3.3, 0, 0.75]].forEach(([a, b, d, r], k) => mesh(BOX, M(k % 2 ? '#4f9a45' : '#63b356'), top, [a, b, d], [0, k, 0], [r * 1.3, r, r * 1.3])); TREES.push(top); }

// ---------------- Bushaltestelle (x=12, z=-3.4)
const BUS = grp(TOWN, [12, 0, -3.5]);
mesh(BOX, M('#2f6f5e'), BUS, [0, 2.55, 0.1], [0, 0, 0], [3.4, 0.14, 1.6]);
for (const x of [-1.6, 1.6]) mesh(BOX, M('#2f6f5e'), BUS, [x, 1.27, -0.55], [0, 0, 0], [0.1, 2.55, 0.1]);
mesh(BOX, noLine(new THREE.MeshToonMaterial({ color: '#cfe6f0', transparent: true, opacity: 0.35 })), BUS, [0, 1.35, -0.6], [0, 0, 0], [3.2, 2.2, 0.03], false);
mesh(BOX, M('#2f6f5e'), BUS, [0, 2.4, -0.6], [0, 0, 0], [3.2, 0.12, 0.08]);
mesh(BOX, M('#c98b55'), BUS, [0, 0.47, -0.25], [0, 0, 0], [2.6, 0.09, 0.55]);
for (const x of [-1.1, 1.1]) mesh(BOX, M('#3a3f48'), BUS, [x, 0.22, -0.25], [0, 0, 0], [0.08, 0.45, 0.4]);
const HSIGN = grp(BUS, [2.3, 0, 0.6]); mesh(CYL, M('#9aa0a8'), HSIGN, [0, 1.4, 0], [0, 0, 0], [0.05, 2.8, 0.05]);
mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.05, 32), M('#ffd23f'), HSIGN, [0, 2.9, 0], [Math.PI / 2, 0, 0]);
textPlane(HSIGN, 'H', [0, 2.9, 0.03], 0.6, 0.6, { bg: '#ffd23f', col: '#1f8a4c', size: 400 });
const KICK = makeBlock(TOWN, { shirt: '#2fbf5a', pants: '#2b3348', hair: '#2a1d16', cap: '#ff8a1f', logo: 'K', logoBg: '#2fbf5a', logoCol: '#ffffff', shoe: '#ffffff' });
const CAT = makeCat(TOWN);
const BALL = makeBall(TOWN);
const FLYCAP = grp(TOWN); mesh(BOX, M('#ff8a1f'), FLYCAP, [0, 0.03, -0.02], [0, 0, 0], [0.6, 0.16, 0.62]); mesh(BOX, M('#ff8a1f'), FLYCAP, [0, -0.04, 0.38], [0, 0, 0], [0.56, 0.05, 0.3]);
// Tropfen an KICKZ
const DRIPS = [0, 1, 2, 3].map(() => mesh(SPH, noLine(flatM('#9fd3ff')), TOWN, [0, 0, 0], [0, 0, 0], [0.035, 0.06, 0.035], false));

// ---------------- Fußballplatz (x=-17)
const PITCH = grp(TOWN, [-17, 0, -1.5]);
mesh(new THREE.PlaneGeometry(14, 10), noLine(M('#5fae4e')), PITCH, [0, 0.015, 0], [-Math.PI / 2, 0, 0], 1, false);
for (let i = 0; i < 7; i++) mesh(new THREE.PlaneGeometry(2, 10), noLine(M('#6cbc59')), PITCH, [-6 + i * 2, 0.018, 0], [-Math.PI / 2, 0, 0], 1, false);
for (const [x, z, w, d] of [[0, 4.8, 13.6, 0.12], [0, -4.8, 13.6, 0.12], [-6.8, 0, 0.12, 9.7], [6.8, 0, 0.12, 9.7], [0, 0, 0.12, 9.7]]) mesh(new THREE.PlaneGeometry(w, d), noLine(flatM('#f4f4f4')), PITCH, [x, 0.022, z], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.RingGeometry(1.3, 1.42, 40), noLine(flatM('#f4f4f4')), PITCH, [0, 0.022, 0], [-Math.PI / 2, 0, 0], 1, false);
const GOAL = grp(PITCH, [-6.3, 0, 0], [0, Math.PI / 2, 0]);
for (const x of [-1.6, 1.6]) mesh(CYL, M('#ffffff'), GOAL, [x, 0.85, 0], [0, 0, 0], [0.07, 1.7, 0.07]);
mesh(CYL, M('#ffffff'), GOAL, [0, 1.7, 0], [0, 0, Math.PI / 2], [0.07, 3.27, 0.07]);
for (let i = 0; i < 9; i++) mesh(BOX, noLine(flatM('#dfe6ea')), GOAL, [-1.6 + i * 0.4, 0.85, -0.6], [0, 0, 0], [0.015, 1.7, 0.015], false);
for (let i = 0; i < 5; i++) mesh(BOX, noLine(flatM('#dfe6ea')), GOAL, [0, 0.15 + i * 0.38, -0.6], [0, 0, 0], [3.2, 0.015, 0.015], false);
// Zaun vorne (z = +4.2 relativ) mit Tor-Lücke
const FENCE = grp(PITCH, [0, 0, 5.4]);
for (let i = 0; i <= 14; i++) { if (i === 9 || i === 10) continue; mesh(BOX, M('#7d8794'), FENCE, [-7 + i, 0.7, 0], [0, 0, 0], [0.07, 1.4, 0.07]); }
for (const y of [0.4, 1.3]) { mesh(BOX, M('#7d8794'), FENCE, [-3, y, 0], [0, 0, 0], [8, 0.05, 0.05]); mesh(BOX, M('#7d8794'), FENCE, [6, y, 0], [0, 0, 0], [2, 0.05, 0.05]); }
for (let i = 0; i < 40; i++) mesh(BOX, noLine(flatM('#a8b0ba')), FENCE, [-7 + i * 0.2 + 0.1, 0.85, 0], [0, 0, 0], [0.01, 0.9, 0.01], false);
// Schild „REGEL NR. 1“
const SIGN = grp(FENCE, [-1.5, 0, 0.08]);
for (const x of [-0.95, 0.95]) mesh(BOX, M('#5a4a3a'), SIGN, [x, 1.1, 0], [0, 0, 0], [0.09, 2.2, 0.09]);
mesh(BOX, M('#2f4a3a'), SIGN, [0, 1.75, -0.02], [0, 0, 0], [2.3, 1.45, 0.08]);
const SIGNTX = canvasTex(1024, 640, (c) => { c.fillStyle = '#244234'; c.fillRect(0, 0, 1024, 640); c.strokeStyle = '#c9a26a'; c.lineWidth = 26; c.strokeRect(13, 13, 998, 614); c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillStyle = '#ffd23f'; c.font = '700 150px Fredoka'; c.fillText('REGEL NR. 1', 512, 160); c.fillStyle = '#ffffff'; c.font = '700 120px Fredoka'; c.fillText('OHNE SCHIRM', 512, 330); c.fillText('KEIN FUSSBALL', 512, 480);
  c.fillStyle = 'rgba(255,255,255,0.25)'; c.fillRect(60, 560, 260, 8); });
mesh(new THREE.PlaneGeometry(2.2, 1.375), noLine(new THREE.MeshBasicMaterial({ map: SIGNTX })), SIGN, [0, 1.75, 0.03], [0, 0, 0], 1, false);
// Regenbogen (Finale)
const RAINBOW = grp(TOWN, [-17, -6, -45]);
['#ff5a5a', '#ffa13d', '#ffe14d', '#62d26f', '#4ab3ff', '#8a6cff'].forEach((col, i) => mesh(new THREE.TorusGeometry(30 - i * 1.1, 0.55, 8, 64, Math.PI), noLine(new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0.85, fog: false })), RAINBOW, [0, 0, 0], [0, 0, 0], 1, false));

// ---------------- Passanten mit Schirmen
const UCOL = ['#ff4f6d', '#ffd23f', '#4ab3ff', '#8a6cff', '#ff8a1f', '#2fd0b5', '#ff7ad1', '#e8402e', '#5ccf5c', '#ffffff', '#3b6cff', '#ffb3c7'];
const PEOPLE = [];
const PSTYLE = [['#d94f4f', '#334', 'long', '#7a3b1e'], ['#5a7bd8', '#2b2b38', 'short', '#2a1d16'], ['#f2a33a', '#4a3a2a', 'bun', '#1d1b26'], ['#8a5bd0', '#334', 'bald', '#9a9a9a'], ['#3fbf9a', '#2b3348', 'short', '#c98a3a'], ['#e86aa8', '#3b4a6b', 'long', '#f0c060'],
  ['#4f5a68', '#222', 'short', '#1d1b26'], ['#f0d24a', '#3b4a6b', 'long', '#3a2a20'], ['#d0604a', '#2b2b38', 'short', '#6a4a2a'], ['#6fc0e8', '#3b3b4b', 'bun', '#8a4a2a'], ['#b0b8c4', '#4a4a5a', 'bald', '#ddd'], ['#ff9a6b', '#334', 'short', '#2a1d16']];
const SKINS = ['#f2c9a0', '#d9a07a', '#a86f4a', '#f5d6b8', '#7a4f33', '#e8b48f'];
PSTYLE.forEach(([shirt, pants, style, hair], i) => {
  const p = makeBlock(TOWN, { shirt, pants, style, hair, skin: SKINS[i % 6], stripe: i % 4 === 0 ? '#ffffff' : null, glasses: i === 3 || i === 10 });
  const u = makeUmbrella(TOWN, UCOL[i]);
  p.u = u; p.ucol = UCOL[i];
  p.x0 = -20 + hash(i + 11) * 44; p.z = [-2.75, -1.2, 0.9, 2.7][i % 4] + hash(i + 3) * 0.6; p.dir = i % 2 ? 1 : -1; p.sp = 0.9 + hash(i + 7) * 0.5; p.ph = hash(i + 21);
  PEOPLE.push(p);
});
function umbrellaOn(p, k = 0) { // Schirm in der Hand (k=Wackeln)
  const r = p.root; const yaw = r.rotation.y; const off = new THREE.Vector3(0.5, 1.3 + (p.hips.position.y - 0.82), 0.5).applyAxisAngle(new THREE.Vector3(0, 1, 0), yaw);
  p.u.position.copy(r.position).add(off); p.u.rotation.set(Math.sin(k * 9) * 0.2 * (k > 0), 0, -0.1 + Math.sin(k * 7) * 0.25 * (k > 0)); p.u.scale.setScalar(1);
}
function holdPose(ph, moving = true, ex = {}) { const w = moving ? walk(ph, 0.45) : {}; return { ...w, armL: [1.25, -0.25], ...ex }; }

// ---------------- Regen (instanziert)
const NR = 2200;
const RAIN = new THREE.InstancedMesh(new THREE.BoxGeometry(0.014, 0.5, 0.014), noLine(new THREE.MeshBasicMaterial({ color: '#e4efff', transparent: true, opacity: 0.6, depthWrite: false })), NR);
RAIN.frustumCulled = false; scene.add(RAIN);
const _d = new THREE.Object3D(), _f = new THREE.Vector3();
function rain(T, wind = 0, amt = 1) {
  RAIN.visible = amt > 0;
  camera.getWorldDirection(_f); const cx = camera.position.x + _f.x * 6, cz = camera.position.z + _f.z * 6;
  for (let i = 0; i < NR; i++) {
    const on = hash(i * 1.7) < amt;
    const y = 11 - ((hash(i + 0.5) * 11 + T * 13) % 11);
    _d.position.set(cx + (hash(i * 3.1) - 0.5) * 16 + wind * (11 - y) * 0.35, on ? y : -50, cz + (hash(i * 5.3) - 0.5) * 16);
    _d.rotation.set(0, 0, wind * 0.35); _d.updateMatrix(); RAIN.setMatrixAt(i, _d.matrix);
  }
  RAIN.instanceMatrix.needsUpdate = true;
}
// Spritzer (Pfütze)
const NS = 70;
const SPL = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), noLine(new THREE.MeshBasicMaterial({ color: '#bfe2ff' })), NS); SPL.frustumCulled = false; TOWN.add(SPL);
function splash(T, t0, at_) {
  const k = T - t0;
  for (let i = 0; i < NS; i++) {
    const a = hash(i * 2.3) * Math.PI * 2, v = 2.5 + hash(i * 4.1) * 3.5, up = 3 + hash(i * 6.7) * 4;
    const s = k < 0 || k > 1.4 ? 0 : (0.05 + hash(i) * 0.08) * (1 - k / 1.4);
    _d.position.set(at_[0] + Math.cos(a) * v * k, Math.max(0, at_[1] + up * k - 6 * k * k), at_[2] + Math.sin(a) * v * k * 0.8);
    _d.scale.setScalar(s); _d.rotation.set(0, 0, 0); _d.updateMatrix(); SPL.setMatrixAt(i, _d.matrix);
  }
  SPL.instanceMatrix.needsUpdate = true;
}
const RING = mesh(new THREE.RingGeometry(0.8, 1, 40), noLine(new THREE.MeshBasicMaterial({ color: '#e4f2ff', transparent: true, opacity: 0.8 })), TOWN, [0, 0.03, 0], [-Math.PI / 2, 0, 0], 1, false);

scene.fog = new THREE.Fog('#a3b2c3', 20, 70);
const RAINL = { sky: '#c4d2e2', ground: '#6a7480', hi: 1.75, sunCol: '#eef3fa', si: 1.25, dir: [-5, 10, 7], box: 9, bg: new THREE.Color('#9aacbf') };
function L(c, ex = {}) { light({ ...RAINL, c, ...ex }); }

// ================================================================ Anker
let t = {};
function anchors() {
  t = { ausser: at('außer') - 0.15, regel: at('Regel') - 0.15, ohne: at('Ohne'), also1: at('Also', 1) - 0.15, heute: at('Heute') - 0.15, ich1: at('Ich', 1) - 0.1, meine: at('meine'), gegeben: at('gegeben'),
    und: at('Und') - 0.15, wind: at('Wind'), alle1: at('Alle', 1) - 0.15, flogen: at('flogen'), jetzt1: at('Jetzt', 1) - 0.15, genau: at('Genau') - 0.15, also2: at('Also', 2) - 0.15, besten: at('besten'),
    k1: at('KICKZ', 1), jetzt2: at('Jetzt', 2) - 0.15, mit: at('mit') - 0.1, k2: at('KICKZ', 2), k3: at('KICKZ', 3), k4: at('KICKZ', 4) };
  t.end = Math.max(window.DUR, t.k4 + 2.0);
  const big = [t.k1, t.k2, t.k3, t.k4];
  HIDECAP = T => big.some(b => T >= b - 0.05 && T < b + 0.75);
  window.t = t;
}
function tag(text, x, y, size = 80, col = '#ffd23f', rot = -0.05, s = 1) { if (s <= 0.01) return; withT(x, y, rot, s, s, () => txt(text, 0, 0, size, col, 'center', 18)); }
function bigKick(T, t0, y = 620, col = '#ffd23f') { if (T < t0 || T > t0 + 0.9) return; const s = backOut((T - t0) / 0.22) * (1 - 0.15 * lin(T, t0 + 0.5, t0 + 0.9)); alpha(1 - lin(T, t0 + 0.7, t0 + 0.9), () => tag('KICKZ!', 540, y, 190, col, -0.07 + 0.04 * Math.sin(t0 * 7), s)); }
function redX(x, y, s) { if (s <= 0.01) return; withT(x, y, 0, s, s, () => { LN(-90, -90, 90, 90, 40, INK); LN(90, -90, -90, 90, 40, INK); LN(-90, -90, 90, 90, 26, '#e8402e'); LN(90, -90, -90, 90, 26, '#e8402e'); }); }

// ---------- Standard-Zustände
function resetTown() {
  show(TOWN); RAINBOW.visible = false; SPL.visible = false; RING.visible = false; BALL.visible = false; CAT.root.visible = false; FLYCAP.visible = false; DRIPS.forEach(d => d.visible = false);
  KICK.root.visible = true; KICK.cap.visible = true; TREES.forEach(tr => tr.rotation.set(0, 0, 0));
  PEOPLE.forEach(p => { p.root.visible = true; p.u.visible = true; p.face('neutral'); });
}
function streetWalkers(T, tFreeze = 1e9, R = 24, cx = 0) {
  const Tw = Math.min(T, tFreeze);
  PEOPLE.forEach((p, i) => {
    let x = p.x0 * R / 24 + p.dir * p.sp * Tw; x = cx + ((x + R) % (2 * R) + 2 * R) % (2 * R) - R;
    p.root.position.set(x, 0, p.z); p.root.rotation.y = p.dir * Math.PI / 2;
    p.pose(T < tFreeze ? holdPose(Tw * p.sp * 0.9 + p.ph) : holdPose(0, false));
    p.face(i % 3 ? 'neutral' : 'smile');
  });
}
function drips(on, T) { DRIPS.forEach((d, i) => { d.visible = on; if (!on) return; KICK.head.updateWorldMatrix(true, false); const hp = new THREE.Vector3(); KICK.head.getWorldPosition(hp); const k = (T * 1.6 + i / 4) % 1; d.position.set(hp.x + [-0.25, 0.27, -0.1, 0.2][i], hp.y + 0.6 - k * 1.1, hp.z + [0.4, 0.2, -0.28, 0.45][i]); }); }

// ================================================================ SZENE
function SCN(T) {
  resetTown();
  // ===== A: alle haben einen Schirm
  if (T < t.ausser) {
    streetWalkers(T, 1e9, 8, 2); KICK.root.visible = false;
    camLerp([[2, 2.6, 11], [2, 1.6, -1], 46], [[2, 2.1, 8.2], [2, 1.7, -1], 44], ease(lin(T, 0, t.ausser)));
    PEOPLE.forEach(p => umbrellaOn(p)); L([2, 0, 0]); rain(T); draw3D();
    flash(T, 0, 0.3, '#000');
    return;
  }
  // ===== B: … außer mir
  if (T < t.regel) {
    streetWalkers(T + 3);
    KICK.root.position.set(2.0, 0, lerp(0.6, 1.5, lin(T, t.ausser, t.regel))); KICK.root.rotation.y = 0; KICK.pose(walk((T - t.ausser) * 0.7, 0.35, { headX: 0.18 })); KICK.face('sad');
    PEOPLE.forEach(p => umbrellaOn(p)); drips(true, T);
    camLerp([[2.6, 2.15, 4.9], [2.0, 1.85, 1.0], 40], [[2.4, 2.1, 4.4], [2.0, 1.9, 1.2], 38], ease(lin(T, t.ausser, t.regel)));
    L([2, 0, 1]); rain(T); draw3D(); flash(T, t.ausser, 0.15);
    return;
  }
  // ===== C: Regel Nr. 1 – Fußballplatz
  if (T < t.also1) {
    PEOPLE.forEach(p => p.root.visible = false);
    // vier Kinder mit Schirmen spielen
    const kids = PEOPLE.slice(0, 4), pts = [[-19.5, -2.6], [-15, -3.2], [-14.5, 0.2], [-19, 0.6]];
    const per = 1.1, seg_ = Math.floor((T - t.regel) / per), kk = ((T - t.regel) / per) % 1;
    kids.forEach((p, i) => { p.root.visible = true; p.u.visible = true; const [x, z] = pts[i]; p.root.position.set(x + Math.sin(T * 1.3 + i) * 0.3, 0, z); p.root.lookAt(-17, 0, -1.2); const kick = (seg_ % 4) === i && kk < 0.25; p.pose({ ...holdPose(T * 1.2 + i), legR: kick ? -1.1 : 0.2 * Math.sin(T * 6 + i) }); p.face('happy'); umbrellaOn(p); });
    const a = pts[seg_ % 4], b = pts[(seg_ + 1) % 4]; BALL.visible = true; BALL.position.set(lerp(a[0], b[0], kk), 0.19 + hop(kk) * 0.6, lerp(a[1], b[1], kk) + 0.4); BALL.rotation.set(T * 8, T * 5, 0);
    PEOPLE.forEach(p => { if (!kids.includes(p)) p.u.visible = false; });
    KICK.root.position.set(-12.9, 0, 4.75); KICK.root.rotation.y = Math.PI; KICK.pose({ armL: [1.6, 0.1], armR: [1.6, -0.1], headX: 0.05 }); KICK.face('sad');
    if (T < t.ohne + 0.4) camLerp([[-17.6, 2.0, 11.5], [-18.3, 1.5, 3.9], 36], [[-18.0, 1.95, 10.2], [-18.4, 1.55, 3.9], 34], ease(lin(T, t.regel, t.ohne + 0.4)));
    else camLerp([[-12.4, 2.4, 10.6], [-14.6, 1.1, -0.2], 46], [[-12.3, 2.3, 9.9], [-14.8, 1.1, -0.4], 46], ease(lin(T, t.ohne + 0.4, t.also1)));
    L([-17, 0, 2]); rain(T); draw3D(); flash(T, t.regel, 0.15); flash(T, t.ohne + 0.4, 0.12);
    return;
  }
  // ===== D–F: Bushaltestelle, Kater, Cap
  if (T < t.und) {
    streetWalkers(T + 6); PEOPLE.forEach(p => umbrellaOn(p)); PEOPLE.forEach(p => { if (T >= t.heute || (p.root.position.x > 9.5 && p.root.position.x < 15 && p.root.position.z > -3.2)) { p.root.visible = false; p.u.visible = false; } });
    KICK.root.position.set(11.7, 0, -3.65); KICK.root.rotation.y = 0;
    const capK = seg(T, t.meine, t.gegeben + 0.2);
    const reach = T >= t.meine - 0.3 && T < t.gegeben + 0.5;
    KICK.pose(sit({ headX: T < t.heute ? 0.25 : 0.1, headY: T >= t.heute ? 0.45 : 0, armR: reach ? [lerp(0.3, 2.6, seg(T, t.meine - 0.3, t.meine + 0.1)) * (1 - seg(T, t.gegeben, t.gegeben + 0.4)) + 0.25, 0.1] : [0.25, 0.05], armL: reach ? [1.4 * seg(T, t.gegeben - 0.5, t.gegeben), -0.35] : [0.25, 0.05] }));
    KICK.face(T < t.heute ? 'sad' : T < t.ich1 ? 'neutral' : T > t.gegeben ? 'happy' : 'smile');
    drips(T < t.ich1, T);
    CAT.root.visible = T >= t.heute; CAT.root.position.set(12.75, 0.52, -3.6); CAT.root.rotation.y = -0.5;
    const shiver = T < t.gegeben + 0.2 ? Math.sin(T * 40) * 0.03 : 0; CAT.body.position.x = shiver;
    CAT.face(T < t.gegeben ? 'wobble' : 'joy'); CAT.tail.rotation.z = Math.sin(T * 3) * 0.4;
    KICK.cap.visible = capK <= 0; CAT.cap.visible = capK >= 1;
    if (capK > 0 && capK < 1) { FLYCAP.visible = true; const a = new THREE.Vector3(), b = new THREE.Vector3(); KICK.head.updateWorldMatrix(true, true); KICK.cap.getWorldPosition(a); CAT.head.updateWorldMatrix(true, true); CAT.cap.getWorldPosition(b); FLYCAP.position.lerpVectors(a, b, capK); FLYCAP.position.y += hop(capK) * 0.45; FLYCAP.rotation.set(0, lerp(0, -0.5, capK), 0); FLYCAP.scale.setScalar(lerp(1, 0.6, capK)); }
    let A, B, k;
    if (T < t.heute) { k = lin(T, t.also1, t.heute); A = [[14.2, 1.7, 3.2], [12, 1.2, -3.3], 42]; B = [[13.6, 1.6, 2.1], [12, 1.25, -3.4], 40]; }
    else if (T < t.ich1) { k = lin(T, t.heute, t.ich1); A = [[12.9, 1.45, -0.5], [12.25, 0.95, -3.6], 44]; B = [[12.85, 1.4, -0.8], [12.25, 0.95, -3.6], 42]; }
    else { k = lin(T, t.ich1, t.und); A = [[12.3, 1.6, -0.1], [12.2, 1.15, -3.6], 46]; B = [[12.3, 1.55, -0.4], [12.2, 1.15, -3.6], 44]; }
    camLerp(A, B, ease(k)); L([12, 0, -3]); rain(T, 0, 0.8); draw3D();
    if (T >= t.heute && T < t.heute + 1.2) { const [x, y] = proj(CAT.head, 0.35); tag('MIAU…', clamp(x + 120, 220, 860), y - 110, 70, '#ffffff', 0.08, backOut((T - t.heute - 0.4) / 0.25) * (T > t.heute + 0.4)); }
    if (T >= t.gegeben + 0.3) { const [x, y] = proj(CAT.head, 0.45); tag('♥', clamp(x, 200, 880), y - 90 - (T - t.gegeben) * 30, 120, '#ff5a7a', 0, backOut((T - t.gegeben - 0.3) / 0.25)); }
    flash(T, t.also1, 0.15); flash(T, t.heute, 0.12); flash(T, t.ich1, 0.12);
    return;
  }
  // ===== G–H: Wind, Schirme fliegen
  if (T < t.jetzt1) {
    const wind = seg(T, t.wind - 0.4, t.wind + 0.3), fly = seg(T, t.alle1 - 0.1, t.alle1 + 0.2);
    streetWalkers(T + 9, t.und);
    KICK.root.visible = false;
    PEOPLE.forEach((p, i) => {
      p.root.rotation.y = lerp(p.dir * Math.PI / 2, 0.3 * (hash(i) - 0.5), wind);
      p.pose(holdPose(0, false, { lean: -0.1 * wind, armL: [lerp(1.25, 2.6, fly), -0.25], headX: -0.5 * fly })); p.face(fly > 0 ? 'shock' : wind > 0.3 ? 'wobble' : 'neutral');
      umbrellaOn(p, wind * (1 - fly) * (T + i));
      if (T > t.alle1 - 0.1) { const k = T - (t.alle1 - 0.1 + hash(i) * 0.4); if (k > 0) { p.u.position.x += 4 * k + k * k * 2.5; p.u.position.y += 3.2 * k + k * k * 1.2; p.u.position.z -= 1.5 * k; p.u.rotation.set(k * (2 + i % 3), k * 4, 0.6 + k * 3 * (i % 2 ? 1 : -1)); if (k < 0.15) p.u.scale.set(1, 1 - k * 3, 1); } }
    });
    TREES.forEach((tr, i) => tr.rotation.z = -wind * (0.12 + 0.05 * Math.sin(T * 9 + i)));
    if (T < t.alle1) camLerp([[2, 2.0, 9.5], [2, 1.7, -1], 44], [[2.2, 1.9, 8.6], [2, 1.8, -1], 44], ease(lin(T, t.und, t.alle1)), wind * 0.03, T);
    else camLerp([[1.5, 1.4, 8.4], [3, 2.8, -1], 50], [[1.2, 1.2, 8.0], [5, 7.5, -4], 58], ease(lin(T, t.alle1, t.jetzt1)));
    L([2, 0, 0]); rain(T, wind * 1.4); draw3D();
    if (T >= t.wind - 0.2 && T < t.alle1) { alpha(0.6 * wind, () => { for (let i = 0; i < 9; i++) { const y = 380 + i * 150 + Math.sin(i * 3) * 40, x = ((T * 1900 + i * 420) % 1700) - 300; LN(x, y, x + 260, y - 12, 10, 'rgba(255,255,255,0.8)'); } }); tag('WUUUSCH!', 540, 560, 120, '#ffffff', -0.06, backOut((T - t.wind + 0.2) / 0.25)); }
    flash(T, t.und, 0.15); flash(T, t.alle1, 0.1);
    return;
  }
  // ===== I: alle nass … genau wie ich
  if (T < t.also2) {
    streetWalkers(0, 0);
    PEOPLE.forEach(p => p.u.visible = false);
    if (T < t.genau) {
      KICK.root.visible = false;
      const trio = PEOPLE.slice(0, 3); PEOPLE.forEach(p => p.root.visible = false);
      trio.forEach((p, i) => { p.root.visible = true; p.root.position.set(1 + i * 1.15, 0, 0.6 - Math.abs(i - 1) * 0.4); p.root.rotation.y = (1 - i) * 0.25; p.pose({ armL: [0.1, 0.25], armR: [0.1, 0.25], headX: 0.12 }); p.face(i === 1 ? 'cry' : 'sad'); });
      camLerp([[2.15, 1.95, 5.4], [2.15, 1.75, 0.4], 40], [[2.15, 1.9, 4.8], [2.15, 1.8, 0.4], 38], ease(lin(T, t.jetzt1, t.genau)));
      L([2, 0, 0]); rain(T); draw3D();
      const [x, y] = proj(PEOPLE[1].head, 0.75); tag('NASS!', 540, Math.max(420, y - 120), 110, '#7ec8ff', -0.06, backOut((T - t.jetzt1 - 0.6) / 0.25) * (T > t.jetzt1 + 0.6));
      flash(T, t.jetzt1, 0.15);
    } else {
      KICK.root.position.set(11.7, 0, -3.65); KICK.root.rotation.y = 0; KICK.pose(sit({ armR: [0.25, 0.05], armL: [0.6, -0.2], headY: 0.15 })); KICK.face('happy'); KICK.cap.visible = false;
      CAT.root.visible = true; CAT.root.position.set(12.75, 0.52, -3.6); CAT.root.rotation.y = -0.5; CAT.cap.visible = true; CAT.face('joy'); CAT.tail.rotation.z = Math.sin(T * 3) * 0.4;
      PEOPLE.forEach(p => p.root.visible = false);
      camLerp([[12.6, 1.6, 0.4], [12.2, 1.15, -3.6], 40], [[12.55, 1.55, -0.1], [12.2, 1.2, -3.6], 38], ease(lin(T, t.genau, t.also2)));
      L([12, 0, -3]); rain(T, 0, 0.8); draw3D(); flash(T, t.genau, 0.12);
    }
    return;
  }
  // ===== J–K: Ball, Kick in die Pfütze
  if (T < t.jetzt2) {
    const px = 3, pz = 3.2;
    PEOPLE.forEach((p, i) => { p.u.visible = false; const watch = i < 6; p.root.visible = watch; if (!watch) return; const a = -0.6 + i * 0.32; p.root.position.set(px - 1.0 + Math.sin(a) * 4.2, 0, pz - 4.0 + Math.cos(a) * 1.2 - 0.6); p.root.lookAt(px, 0, pz - 1.2); const hit = T > t.k1 + 0.15; p.pose(hit ? { armL: [2.6 + Math.sin(T * 12 + i) * 0.2, 0.3], armR: [2.6, 0.3], y: Math.abs(Math.sin(T * 8 + i)) * 0.25 } : { armL: [0.1, 0.2], armR: [0.1, 0.2] }); p.face(hit ? 'joy' : T > t.besten ? 'shock' : 'sad'); });
    KICK.cap.visible = false; KICK.root.position.set(px - 1.6, 0, pz - 1.0); KICK.root.rotation.y = 1.05;
    const kickT = t.k1 - 0.25;
    if (T < kickT) { const j = ((T - t.also2) * 1.6) % 1; KICK.pose({ legR: -0.8 * Math.max(0, Math.cos(j * Math.PI * 2)), armL: [0.3, 0.5], armR: [0.3, 0.5], headX: 0.35 }); KICK.face('smile');
      BALL.visible = true; const fp = new THREE.Vector3(0.2, 0, 0.55).applyAxisAngle(new THREE.Vector3(0, 1, 0), 1.05).add(KICK.root.position); BALL.position.set(fp.x, 0.3 + hop(j) * 1.3, fp.z); BALL.rotation.x = T * 6; }
    else { const k = lin(T, kickT, t.k1); KICK.pose({ legR: lerp(-1.4, 0.6, k) * (T < t.k1 + 0.4 ? 1 : 0), armL: [0.6, 0.6], armR: [-0.5, 0.4], lean: 0.1 }); KICK.face('joy');
      BALL.visible = T < t.k1 + 0.05; const fp = new THREE.Vector3(0.2, 0.3, 0.55).applyAxisAngle(new THREE.Vector3(0, 1, 0), 1.05).add(KICK.root.position); BALL.position.set(lerp(fp.x, px, k), lerp(0.3, 0.1, k) + hop(k) * 0.8, lerp(fp.z, pz, k)); }
    SPL.visible = true; splash(T, t.k1, [px, 0.05, pz]); RING.visible = T > t.k1; RING.position.set(px, 0.04, pz); const rk = lin(T, t.k1, t.k1 + 0.8); RING.scale.setScalar(0.3 + rk * 2.6); RING.material.opacity = 0.8 * (1 - rk);
    if (T < kickT) camLerp([[px + 3.2, 1.6, pz + 3.4], [px - 1.4, 0.9, pz - 1.0], 40], [[px + 2.6, 1.4, pz + 2.8], [px - 1.4, 0.8, pz - 1.0], 38], ease(lin(T, t.also2, kickT)));
    else camLerp([[px + 1.8, 2.4, pz + 5.2], [px - 0.4, 0.9, pz - 1.4], 46], [[px + 1.6, 2.5, pz + 5.6], [px - 0.4, 1.0, pz - 1.4], 48], ease(lin(T, kickT, t.jetzt2)), T > t.k1 ? 0.04 * (1 - lin(T, t.k1, t.k1 + 0.6)) : 0, T);
    L([px, 0, pz - 1]); rain(T); draw3D();
    if (T > t.k1) { const [x, y] = proj([px, 0.3, pz]); impactStar(x, y - 160, backOut((T - t.k1) / 0.2) * 0.75 * (T < t.k1 + 0.9), 'PLATSCH!', '#bfe2ff'); }
    bigKick(T, t.k1, 520);
    flash(T, t.also2, 0.15); flash(T, kickT, 0.1);
    return;
  }
  // ===== L–M: ganze Stadt spielt, KICKZ x3
  {
    const fin = T >= t.k2 - 0.1;
    KICK.cap.visible = false; PEOPLE.forEach(p => p.u.visible = false);
    const ballPath = (TT) => { const per = 0.75, s = Math.floor(TT / per), k = (TT / per) % 1; const P = (n) => [-17 + Math.sin(n * 2.3) * 4.5, -1.5 + Math.cos(n * 1.7) * 3]; const a = P(s), b = P(s + 1); return [lerp(a[0], b[0], k), 0.19 + hop(k) * 0.9, lerp(a[1], b[1], k), s, k]; };
    const bp = ballPath(T);
    const all = [KICK, ...PEOPLE];
    all.forEach((p, i) => {
      p.root.visible = true;
      if (fin) { const a = (i / all.length) * Math.PI * 2; const r = i === 0 ? 0 : 2.1 + (i % 2) * 1.1; p.root.position.set(-17 + Math.cos(a) * r, 0, -1.0 + Math.sin(a) * r * 0.7); p.root.lookAt(-17, 0, 6); if (i === 0) p.root.rotation.y = 0;
        const jb = Math.abs(Math.sin((T - t.k2) * Math.PI / ((t.k3 - t.k2) || 0.88) + i * 0.3)); p.pose({ ...raise, y: jb * 0.45, armL: [2.9, 0.35 + jb * 0.2], armR: [2.9, 0.35 + jb * 0.2] }); p.face(i % 3 === 1 ? 'happy' : 'joy'); return; }
      const ph = i * 1.37; const run = 1.2 + hash(i) * 0.6;
      let x = -17 + Math.sin(T * 0.6 * run + ph) * 5 + (bp[0] + 17) * 0.35, z = -1.5 + Math.cos(T * 0.5 * run + ph * 1.3) * 3.2 + (bp[2] + 1.5) * 0.3;
      if (i === 0) { x = bp[0] - 0.6; z = bp[2] + 0.5; }
      p.root.position.set(x, 0, z); p.root.lookAt(bp[0], 0, bp[2]);
      if (i > 0 && T >= t.mit && p.root.position.z > -0.6) { p.root.visible = false; return; }
      if (i === 0 && T >= t.mit) { p.root.position.set(-15.5, 0, 0.6); p.root.rotation.set(0, 0, 0); p.pose({ armL: [2.7, 0.5], armR: [2.7, 0.5], y: Math.abs(Math.sin(T * 5)) * 0.15 }); p.face('joy'); return; }
      p.pose(walk(T * 1.8 * run + ph, 0.8)); p.face(i % 4 === 2 ? 'happy' : 'joy');
    });
    BALL.visible = !fin; BALL.position.set(bp[0], bp[1], bp[2]); BALL.rotation.set(T * 9, T * 4, 0);
    CAT.root.visible = true; CAT.cap.visible = true; CAT.face('joy'); CAT.root.position.set(-22.9, fin ? 0.05 + Math.abs(Math.sin(T * 6)) * 0.3 : 0.0, -1.5); CAT.root.rotation.y = Math.PI / 2; CAT.root.scale.setScalar(1.6); CAT.tail.rotation.z = Math.sin(T * 5) * 0.5;
    RAINBOW.visible = T > t.mit - 0.2; RAINBOW.children.forEach(m => m.material.opacity = 0.85 * seg(T, t.mit - 0.2, t.mit + 1.0));
    if (!fin && T < t.mit) camLerp([[-13.0, 3.4, 7.2], [-17, 0.8, -1.5], 46], [[-13.8, 2.9, 6.0], [-17, 0.9, -1.5], 44], ease(lin(T, t.jetzt2, t.mit)));
    else if (!fin) camLerp([[-15.0, 1.9, 3.6], [-15.5, 1.7, 0.6], 44], [[-15.1, 1.85, 3.2], [-15.5, 1.75, 0.6], 42], ease(lin(T, t.mit, t.k2)));
    else camLerp([[-17, 2.2, 6.5], [-17, 1.8, -1], 44], [[-17, 4.0, 11.5], [-17, 3.2, -2], 50], ease(lin(T, t.k2, t.end)));
    const bright = seg(T, t.mit - 0.2, t.mit + 1.0);
    L([-17, 0, -1], { si: 1.25 + bright * 1.0, sunCol: bright > 0.5 ? '#fff1d6' : '#eef3fa' }); rain(T, 0, 1 - bright * 0.6); draw3D({ bright: 1 + bright * 0.06 });
    if (T < t.mit) { const [x, y] = proj([-18.5, 1.75, 3.98]); redX(x, y, backOut((T - t.jetzt2 - 0.8) / 0.25) * (T > t.jetzt2 + 0.8)); }
    bigKick(T, t.k2, 520); bigKick(T, t.k3, 620, '#7dff8a'); bigKick(T, t.k4, 720, '#ffffff');
    flash(T, t.jetzt2, 0.15); flash(T, t.mit, 0.12); flash(T, t.k2 - 0.1, 0.12);
    fadeBlack(lin(T, t.end - 0.7, t.end - 0.05));
  }
}
SCENE = SCN;
window.renderAt = function (T) { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); SCENE(T); captions(T, 1360, HIDECAP); };
await boot('../vo/regenschirm.json'); anchors(); window.ready = true;
