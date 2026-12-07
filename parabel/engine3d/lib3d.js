/* =========================================================
   PARABEL 3D – Clean-Cel-Look (Toon + schwarze Outlines)
   three.js rendert offscreen, Bild wird in den 2D-Canvas (core.js)
   gezeichnet; Untertitel/HUD/Labels liegen 2D darüber.
   ========================================================= */
import * as THREE from 'three';
import { OutlineEffect } from 'three/addons/effects/OutlineEffect.js';
export { THREE };

export const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
export const effect = new OutlineEffect(renderer, { defaultThickness: 0.0062, defaultColor: [0.05, 0.05, 0.07] });
export const scene = new THREE.Scene();
export const camera = new THREE.PerspectiveCamera(40, W / H, 0.02, 400);
scene.add(camera);

// 2-Ton-Cel-Shading
const gm = new THREE.DataTexture(new Uint8Array([150, 150, 150, 255, 150, 150, 150, 255, 255, 255, 255, 255, 255, 255, 255, 255]), 4, 1);
gm.minFilter = gm.magFilter = THREE.NearestFilter; gm.needsUpdate = true;
export const GM = gm;
const matCache = {};
export function M(color, extra = {}) {
  const k = color + JSON.stringify(extra);
  if (!matCache[k]) matCache[k] = new THREE.MeshToonMaterial({ color, gradientMap: gm, ...extra });
  return matCache[k];
}
export function MU(color, extra = {}) { return new THREE.MeshToonMaterial({ color, gradientMap: gm, ...extra }); } // ungecacht (animierbar)
export function flatM(color, extra = {}) { return new THREE.MeshBasicMaterial({ color, ...extra }); }
export function noLine(m) { m.userData.outlineParameters = { visible: false }; return m; }
export function thick(m, t) { m.userData.outlineParameters = { thickness: t }; return m; }
export function mesh(geo, mat, parent, p = [0, 0, 0], r = [0, 0, 0], s = [1, 1, 1], shadow = true) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(...p); m.rotation.set(...r); if (typeof s === 'number') m.scale.setScalar(s); else m.scale.set(...s);
  m.castShadow = shadow; m.receiveShadow = true;
  parent.add(m); return m;
}
export const BOX = new THREE.BoxGeometry(1, 1, 1);
export const SPH = new THREE.SphereGeometry(1, 32, 22);
export const HEMI = new THREE.SphereGeometry(1, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2);
export const CYL = new THREE.CylinderGeometry(1, 1, 1, 24);
export const CONE = new THREE.ConeGeometry(1, 1, 24);
const capsCache = {};
export const caps = (r, l) => { const k = r + '_' + l; return capsCache[k] || (capsCache[k] = new THREE.CapsuleGeometry(r, l, 8, 16)); };
export function grp(parent, p = [0, 0, 0], r = [0, 0, 0], s = 1) { const g = new THREE.Group(); g.position.set(...p); g.rotation.set(...r); g.scale.setScalar(s); parent.add(g); return g; }
export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
export function gradTex(stops) { return canvasTex(8, 512, (c) => { const g = c.createLinearGradient(0, 0, 0, 512); stops.forEach(([o, col]) => g.addColorStop(o, col)); c.fillStyle = g; c.fillRect(0, 0, 8, 512); }); }
// Zylinder zwischen zwei Punkten (Seil, Stab)
const _a = new THREE.Vector3(), _b = new THREE.Vector3(), _up = new THREE.Vector3(0, 1, 0);
export function stick(m, a, b, r) {
  _a.set(...a); _b.set(...b); const d = _b.clone().sub(_a); const L = d.length();
  m.position.copy(_a).add(_b).multiplyScalar(0.5); m.scale.set(r, L, r);
  m.quaternion.setFromUnitVectors(_up, d.normalize());
}

// ---------- Licht ----------
export const hemi = new THREE.HemisphereLight(0xffffff, 0xc8d8e0, 1.7);
export const sun = new THREE.DirectionalLight(0xfff4e0, 2.2);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.02;
scene.add(hemi, sun, sun.target);
export function light({ sky = '#ffffff', ground = '#c8d8e0', hi = 1.7, sunCol = '#fff4e0', si = 2.2, dir = [-3, 6, 4], c = [0, 0, 0], box = 6, bg = null }) {
  hemi.color.set(sky); hemi.groundColor.set(ground); hemi.intensity = hi;
  sun.color.set(sunCol); sun.intensity = si;
  sun.target.position.set(...c); sun.position.set(c[0] + dir[0], c[1] + dir[1], c[2] + dir[2]);
  Object.assign(sun.shadow.camera, { left: -box, right: box, top: box, bottom: -box, near: 0.1, far: 60 }); sun.shadow.camera.updateProjectionMatrix();
  if (bg) scene.background = bg;
}

// ---------- Kamera ----------
export function cam(pos, look, fov = 40, roll = 0) {
  camera.position.set(...pos); camera.up.set(Math.sin(roll), Math.cos(roll), 0); camera.lookAt(...look);
  if (camera.fov !== fov) { camera.fov = fov; camera.updateProjectionMatrix(); }
}
export function camLerp(A, B, k, shake = 0, T = 0) {
  const L = (a, b) => a.map((v, i) => v + (b[i] - v) * k);
  const p = L(A[0], B[0]), l = L(A[1], B[1]);
  if (shake) { p[0] += noise1(T * 30) * shake; p[1] += noise1(T * 30 + 50) * shake; }
  cam(p, l, A[2] + ((B[2] ?? A[2]) - A[2]) * k);
}
// Welt -> Bildschirm
const _v = new THREE.Vector3();
export function proj(o, dy = 0) {
  if (o.isObject3D) { o.updateWorldMatrix(true, false); _v.setFromMatrixPosition(o.matrixWorld); } else _v.set(...o);
  _v.y += dy; _v.project(camera); return [(_v.x + 1) / 2 * W, (1 - _v.y) / 2 * H];
}

// ---------- Sets (Drehorte) ----------
const SETS = [];
export function set(name) { const g = new THREE.Group(); g.name = name; g.visible = false; scene.add(g); SETS.push(g); return g; }
export function show(g) { for (const s of SETS) s.visible = s === g; }

// ---------- Zeichnen ----------
export function draw3D(o = {}) {
  scene.updateMatrixWorld();
  effect.render(scene, camera);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const f = [];
  if (o.gray) f.push(`grayscale(${o.gray})`);
  if (o.sepia) f.push(`sepia(${o.sepia})`);
  if (o.bright != null) f.push(`brightness(${o.bright})`);
  if (o.contrast != null) f.push(`contrast(${o.contrast})`);
  if (f.length) ctx.filter = f.join(' ');
  if (o.zoom && o.zoom !== 1) { const z = o.zoom; ctx.drawImage(renderer.domElement, W / 2 - W * z / 2 + (o.zx || 0), H / 2 - H * z / 2 + (o.zy || 0), W * z, H * z); }
  else ctx.drawImage(renderer.domElement, 0, 0);
  ctx.restore();
}

// =========================================================
//   FIGUREN
// =========================================================
// --- gesichtsloser Mensch (schaut nach +z), Füße bei y=0, ~1.75 hoch ---
export function makePerson(parent, o = {}) {
  const c = { hood: '#2bb3a3', skin: '#e9b48f', pants: '#3b4a6b', hair: '#2a2230', shoe: '#f4f4f4', ...o };
  const root = grp(parent);
  const hips = grp(root, [0, 0.92, 0]);
  const torso = grp(hips, [0, 0, 0]);
  mesh(caps(0.2, 0.34), M(c.hood), torso, [0, 0.33, 0], [0, 0, 0], [1, 1, 0.72]);
  if (c.coat) mesh(new THREE.CylinderGeometry(0.2, 0.27, 0.42, 24), M(c.hood), torso, [0, -0.02, 0], [0, 0, 0], [1, 1, 0.75]);
  if (c.tie) mesh(BOX, M(c.tie), torso, [0, 0.42, 0.145], [0.12, 0, 0], [0.05, 0.22, 0.02]);
  // Kapuzen-Kragen
  if (!c.noHood) mesh(new THREE.TorusGeometry(0.13, 0.05, 10, 24), M(o.hoodIn || c.hood), torso, [0, 0.62, -0.02], [Math.PI / 2 + 0.25, 0, 0], [1, 1, 1]);
  const head = grp(torso, [0, 0.72, 0]);
  mesh(SPH, M(c.skin), head, [0, 0.07, 0], [0, 0, 0], [0.165, 0.185, 0.17]);
  mesh(new THREE.SphereGeometry(1, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.52), M(c.hair), head, [0, 0.085, -0.012], [-0.35, 0, 0], [0.178, 0.19, 0.182]);
  if (c.grey) mesh(new THREE.SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.5), M(c.hair), head, [0, 0.05, -0.04], [-1.2, 0, 0], [0.17, 0.12, 0.17]);
  if (c.hat) { mesh(CYL, M(c.hat), head, [0, 0.2, 0], [-0.08, 0, 0], [0.27, 0.025, 0.27]); mesh(CYL, M(c.hat), head, [0, 0.3, -0.01], [-0.08, 0, 0], [0.16, 0.2, 0.16]); mesh(CYL, M(c.hatBand || '#2a2230'), head, [0, 0.235, -0.005], [-0.08, 0, 0], [0.165, 0.05, 0.165]); }
  if (c.glasses) { for (const s of [-1, 1]) mesh(new THREE.TorusGeometry(0.045, 0.01, 8, 20), M('#222'), head, [s * 0.065, 0.08, 0.16]); }
  if (c.beard) mesh(SPH, M(c.beard), head, [0, -0.02, 0.07], [0.3, 0, 0], [0.13, 0.11, 0.11]);
  if (c.bun) mesh(SPH, M(c.hair), head, [0, 0.2, -0.12], [0, 0, 0], [0.08, 0.08, 0.08]);
  if (c.longHair) mesh(caps(0.14, 0.18), M(c.hair), head, [0, -0.06, -0.08], [0.15, 0, 0], [1.15, 1, 0.7]);
  const sh = [], el = [], hand = [];
  for (const s of [1, -1]) {
    const S = grp(torso, [s * 0.25, 0.55, 0]);
    mesh(caps(0.068, 0.2), M(c.sleeve || c.hood), S, [0, -0.13, 0]);
    const E_ = grp(S, [0, -0.28, 0]);
    mesh(caps(0.06, 0.18), M(c.sleeve || c.hood), E_, [0, -0.11, 0]);
    const Hd = mesh(SPH, M(c.skin), E_, [0, -0.27, 0], [0, 0, 0], [0.07, 0.075, 0.065]);
    sh.push(S); el.push(E_); hand.push(Hd);
  }
  const hp = [], kn = [];
  for (const s of [1, -1]) {
    const Hp = grp(hips, [s * 0.1, -0.02, 0]);
    mesh(caps(0.085, 0.28), M(c.pants), Hp, [0, -0.2, 0]);
    const K = grp(Hp, [0, -0.43, 0]);
    mesh(caps(0.075, 0.28), M(c.pants), K, [0, -0.2, 0]);
    mesh(caps(0.07, 0.1), M(c.shoe), K, [0, -0.43, 0.05], [Math.PI / 2, 0, 0], [1.05, 1, 0.75]);
    hp.push(Hp); kn.push(K);
  }
  const P = { root, hips, torso, head, sh, el, hand, hp, kn };
  pose(P, {}); return P;
}
// arm: [vor, seitlich, Ellbogen], leg: [vor, Knie]
export function pose(P, o) {
  const aL = o.armL || [0.05, 0.12, 0.15], aR = o.armR || [0.05, 0.12, 0.15];
  [aL, aR].forEach((a, i) => { const s = i ? -1 : 1; P.sh[i].rotation.set(-a[0], 0, s * a[1]); P.el[i].rotation.set(-(a[2] || 0), 0, 0); });
  const lL = o.legL || [0, 0], lR = o.legR || [0, 0];
  [lL, lR].forEach((l, i) => { P.hp[i].rotation.set(-l[0], 0, (i ? -1 : 1) * (l[2] || 0)); P.kn[i].rotation.set(l[1], 0, 0); });
  const h = o.head || [0, 0, 0]; P.head.rotation.set(h[0], h[1], h[2] || 0);
  P.torso.rotation.set(o.lean || 0, o.twist || 0, o.tilt || 0);
  P.hips.position.y = 0.92 + (o.y || 0) - (o.crouch || 0);
}
export function walkPose(ph, amp = 0.5, extra = {}) {
  const s = Math.sin(ph * Math.PI * 2), c2 = Math.cos(ph * Math.PI * 2);
  return { armL: [-s * amp * 0.8, 0.1, 0.3], armR: [s * amp * 0.8, 0.1, 0.3], legL: [s * amp, Math.max(0, c2) * amp * 1.2], legR: [-s * amp, Math.max(0, -c2) * amp * 1.2], y: Math.abs(Math.sin(ph * Math.PI * 2)) * 0.03, ...extra };
}

// --- Augen (Tiere) ---
export function eye(parent, p, r, look = [0, 0], o = {}) {
  const g = grp(parent, p);
  mesh(SPH, M('#ffffff'), g, [0, 0, 0], [0, 0, 0], [r, r * 1.08, r * 0.7]);
  const pu = grp(g, [0, 0, 0]);
  mesh(SPH, M('#16141c'), pu, [0, 0, r * 0.55], [0, 0, 0], [r * 0.58, r * 0.64, r * 0.3]);
  mesh(SPH, noLine(flatM('#ffffff')), pu, [r * 0.18, r * 0.22, r * 0.78], [0, 0, 0], [r * 0.18, r * 0.18, r * 0.1], false);
  const lid = mesh(new THREE.SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.5), M(o.lid || '#888'), g, [0, 0, 0], [-1.6, 0, 0], [r * 1.06, r * 1.12, r * 0.76]);
  const brow = o.brow ? mesh(caps(r * 0.12, r * 0.9), M(o.brow), g, [0, r * 1.25, r * 0.4], [0, 0, Math.PI / 2], 1) : null;
  return { g, pu, lid, brow, r, set(lk = [0, 0], close = 0, sad = 0, side = 1) { pu.position.set(lk[0] * r * 0.25, lk[1] * r * 0.25, 0); lid.rotation.x = -1.6 + close * 1.55; if (brow) brow.rotation.z = Math.PI / 2 + side * sad * 0.45; } };
}

// --- Floh (schaut nach +x), Größe ~1 ---
export function makeFlea(parent) {
  const root = grp(parent);
  const body = grp(root, [0, 0.62, 0]);
  const col = '#9a5430', dk = '#6a3519';
  mesh(SPH, M(col), body, [0, 0, 0], [0, 0, -0.25], [0.55, 0.45, 0.36]);
  for (let i = 0; i < 3; i++) mesh(new THREE.TorusGeometry(1, 0.035, 8, 40, Math.PI), M(dk), body, [-0.25 + i * 0.2, 0.02, 0], [0, Math.PI / 2, -0.25 + 0.1 * i], [0.34 - Math.abs(i - 1) * 0.04, 0.42 - Math.abs(i - 1) * 0.05, 0.36]);
  mesh(SPH, noLine(flatM('#d9925f')), body, [-0.1, 0.32, 0.12], [0, 0, -0.4], [0.16, 0.06, 0.08], false);
  const head = grp(body, [0.5, -0.05, 0]);
  mesh(SPH, M(col), head, [0, 0, 0], [0, 0, 0], [0.24, 0.22, 0.22]);
  mesh(CONE, M(dk), head, [0.24, -0.16, 0], [0, 0, 2.6], [0.04, 0.2, 0.04]);
  const eyes = [1, -1].map(s => eye(head, [0.12, 0.08, s * 0.13], 0.1, [0, 0], { lid: col, brow: dk }));
  eyes.forEach((e, i) => e.g.rotation.y = (i ? -1 : 1) * 0.9 + Math.PI / 2 * 0);
  for (const s of [1, -1]) { const a = grp(head, [0.06, 0.18, s * 0.07], [s * 0.3, 0, -0.5]); mesh(caps(0.015, 0.28), M(dk), a, [0, 0.15, 0]); mesh(SPH, M(dk), a, [0, 0.31, 0], [0, 0, 0], 0.035); }
  // Beine: vorn, mitte (klein), hinten (Sprungbein mit Gelenk)
  const legs = [];
  for (const s of [1, -1]) {
    for (const [x, len] of [[0.3, 0.32], [0.05, 0.34]]) { const L = grp(body, [x, -0.25, s * 0.18], [s * 0.2, 0, -0.25]); mesh(caps(0.035, len), M(dk), L, [0, -len / 2, 0]); const F = grp(L, [0, -len, 0], [0, 0, 0.9]); mesh(caps(0.03, 0.2), M(dk), F, [0, -0.1, 0]); legs.push(L); }
    const Hh = grp(body, [-0.28, -0.12, s * 0.2]);
    mesh(caps(0.075, 0.32), M(col), Hh, [0, -0.2, 0]);
    const Kk = grp(Hh, [0, -0.4, 0]);
    mesh(caps(0.05, 0.38), M(dk), Kk, [0, -0.22, 0]);
    const Ft = grp(Kk, [0, -0.44, 0]); mesh(caps(0.035, 0.16), M(dk), Ft, [0.08, -0.02, 0], [0, 0, 1.4]);
    legs.push(Hh, Kk);
  }
  const F = { root, body, head, eyes, legs, set(o = {}) {
    const ext = o.ext || 0; // 0 hocken, 1 gestreckt
    const hh = [legs[2], legs[5]], kk = [legs[3], legs[6]];
    hh.forEach(h => h.rotation.z = lerp(1.25, 0.25, ext)); kk.forEach(k => k.rotation.z = lerp(-2.3, -0.5, ext));
    body.position.y = lerp(0.62, 0.95, ext); body.rotation.z = (o.tilt || 0) + lerp(0, 0.35, ext);
    eyes.forEach((e, i) => e.set(o.look || [0, 0], o.blink || 0, o.sad || 0, i ? 1 : -1));
    head.rotation.z = o.headUp || 0;
  } };
  F.set(); return F;
}

// --- Elefant (schaut nach +x), Rücken ~2.4 hoch bei scale 1 ---
export function makeElephant(parent, o = {}) {
  const col = o.col || '#9aa4b1', dk = '#7c8695', baby = !!o.baby;
  const root = grp(parent);
  const body = grp(root, [0, 1.55, 0]);
  mesh(SPH, M(col), body, [0, 0, 0], [0, 0, 0], [1.25, 0.95, 0.9]);
  const head = grp(body, [1.05, 0.35, 0]);
  const hs = baby ? 0.78 : 0.62;
  mesh(SPH, M(col), head, [0.2, 0.1, 0], [0, 0, 0], [hs, hs * 1.02, hs * 0.92]);
  const ears = [];
  for (const s of [1, -1]) { const e = grp(head, [0.05, 0.15, s * hs * 0.75], [0, s * 0.35, 0]); mesh(SPH, M(col), e, [-0.15, -0.05, s * 0.05], [0, 0, 0], [0.55, 0.62, 0.07]); mesh(SPH, noLine(M('#e8a3ad')), e, [-0.12, -0.06, s * 0.09], [0, 0, 0], [0.4, 0.46, 0.03], false); ears.push(e); }
  const eyes = [1, -1].map(s => { const d = new THREE.Vector3(0.75, 0.38, s * 0.55).normalize(); const er = baby ? 0.12 : 0.09;
    const e = eye(head, [0.2 + d.x * hs * 0.93, 0.1 + d.y * hs * 0.95, d.z * hs * 0.86], er, [0, 0], { lid: col, brow: dk });
    e.g.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), d); return e; });
  // Rüssel: Kette
  const trunk = []; let p = grp(head, [hs * 0.92 + 0.1, -0.1, 0], [0, 0, -0.5]);
  for (let i = 0; i < 6; i++) { const r = 0.2 - i * 0.022; mesh(caps(r, 0.12), M(col), p, [0, -0.1, 0]); trunk.push(p); if (i < 5) p = grp(p, [0, -0.2, 0]); }
  mesh(new THREE.TorusGeometry(0.09, 0.03, 8, 16), M(dk), p, [0, -0.22, 0], [Math.PI / 2, 0, 0]);
  if (!baby) for (const s of [1, -1]) mesh(new THREE.ConeGeometry(0.06, 0.45, 12), M('#fffaf0'), head, [hs * 0.8, -0.35, s * 0.25], [0, 0, -2.2]);
  const legs = [];
  for (const [x, z] of [[0.65, 0.45], [0.65, -0.45], [-0.65, 0.45], [-0.65, -0.45]]) { const L = grp(body, [x, -0.45, z]); mesh(CYL, M(col), L, [0, -0.5, 0], [0, 0, 0], [0.26, 1.1, 0.26]); mesh(CYL, M('#e9e2d6'), L, [0.12, -1.04, 0], [0, 0, 0], [0.16, 0.05, 0.2]); legs.push(L); }
  const tail = grp(body, [-1.2, 0.1, 0], [0, 0, 0.6]); mesh(caps(0.03, 0.5), M(col), tail, [0, -0.3, 0]); mesh(SPH, M('#555'), tail, [0, -0.6, 0], [0, 0, 0], [0.06, 0.1, 0.06]);
  const Eo = { root, body, head, ears, eyes, trunk, legs, tail, set(q = {}) {
    const curl = q.curl || 0, up = q.trunkUp || 0;
    trunk.forEach((t, i) => t.rotation.z = (i === 0 ? -0.5 : 0) + curl * 0.35 + up * (i < 2 ? 0.5 : 0.25) + Math.sin((q.T || 0) * 2 + i) * 0.04);
    ears.forEach((e, i) => e.rotation.y = (i ? -1 : 1) * (0.35 + (q.flap || 0) * 0.5));
    eyes.forEach((e, i) => e.set(q.look || [0, 0], q.blink || 0, q.sad || 0, i ? 1 : -1));
    head.rotation.z = q.headDown ? -q.headDown : 0;
    const w = q.walk; if (w != null) { legs.forEach((L, i) => L.rotation.z = Math.sin(w * Math.PI * 2 + (i % 2 ? Math.PI : 0) + (i > 1 ? Math.PI / 2 : 0)) * 0.25); } else legs.forEach(L => L.rotation.z = 0);
    if (q.pull) { legs.forEach((L, i) => L.rotation.z = (i < 2 ? 0.25 : -0.1) * q.pull); body.rotation.z = 0.12 * q.pull; } else body.rotation.z = q.rear || 0;
  } };
  Eo.set(); return Eo;
}

// --- Gänseküken (schaut nach +z), ~0.5 hoch ---
export function makeChick(parent, o = {}) {
  const col = o.col || '#ffd84a', dk = '#f0b52e';
  const root = grp(parent);
  const body = grp(root, [0, 0.2, 0]);
  mesh(SPH, M(col), body, [0, 0, 0], [0, 0, 0], [0.2, 0.18, 0.22]);
  for (const s of [1, -1]) mesh(SPH, M(dk), body, [s * 0.19, 0.02, -0.02], [0, 0, s * 0.4], [0.04, 0.1, 0.12]);
  mesh(CONE, M(col), body, [0, 0.06, -0.22], [-2.0, 0, 0], [0.06, 0.1, 0.05]);
  const head = grp(body, [0, 0.2, 0.08]);
  mesh(SPH, M(col), head, [0, 0, 0], [0, 0, 0], [0.15, 0.145, 0.145]);
  mesh(SPH, M(col), head, [0, 0.14, -0.02], [0.3, 0, 0], [0.025, 0.05, 0.025]);
  const beak = mesh(SPH, M('#ff9a2e'), head, [0, -0.02, 0.15], [0, 0, 0], [0.065, 0.03, 0.07]);
  const eyes = [1, -1].map(s => { const e = eye(head, [s * 0.075, 0.03, 0.11], 0.042, [0, 0], { lid: col, brow: '#c98a10' }); e.g.rotation.y = s * 0.35; return e; });
  const feet = [];
  for (const s of [1, -1]) { const L = grp(root, [s * 0.07, 0.07, 0]); mesh(caps(0.015, 0.06), M('#ff9a2e'), L, [0, -0.02, 0]); mesh(SPH, M('#ff9a2e'), L, [0, -0.065, 0.03], [0, 0, 0], [0.05, 0.012, 0.06]); feet.push(L); }
  const C_ = { root, body, head, eyes, feet, beak, set(q = {}) {
    const w = q.walk; if (w != null) { const s = Math.sin(w * Math.PI * 2); feet[0].rotation.x = s * 0.5; feet[1].rotation.x = -s * 0.5; body.rotation.z = s * 0.12; body.position.y = 0.2 + Math.abs(s) * 0.03; } else { feet.forEach(f => f.rotation.x = 0); body.rotation.z = 0; body.position.y = 0.2; }
    head.rotation.x = q.headUp ? -q.headUp : 0; head.rotation.y = q.turn || 0;
    eyes.forEach((e, i) => e.set(q.look || [0, 0], q.blink || 0, q.sad || 0, i ? 1 : -1));
  } };
  C_.set(); return C_;
}

// --- Gans (weiß, schaut nach +z) ---
export function makeGoose(parent) {
  const root = grp(parent);
  const body = grp(root, [0, 0.55, 0]);
  mesh(SPH, M('#ffffff'), body, [0, 0, 0], [0, 0, 0], [0.32, 0.28, 0.5]);
  for (const s of [1, -1]) mesh(SPH, M('#e8ecf2'), body, [s * 0.27, 0.05, -0.08], [0.2, 0, s * 0.3], [0.08, 0.2, 0.38]);
  mesh(CONE, M('#ffffff'), body, [0, 0.12, -0.5], [-2.0, 0, 0], [0.12, 0.25, 0.1]);
  const neck = grp(body, [0, 0.15, 0.38], [-0.35, 0, 0]);
  mesh(caps(0.085, 0.5), M('#ffffff'), neck, [0, 0.3, 0]);
  const head = grp(neck, [0, 0.62, 0], [0.35, 0, 0]);
  mesh(SPH, M('#ffffff'), head, [0, 0, 0.03], [0, 0, 0], [0.13, 0.12, 0.17]);
  mesh(CONE, M('#ff8a1f'), head, [0, -0.02, 0.24], [Math.PI / 2, 0, 0], [0.06, 0.18, 0.045]);
  const eyes = [1, -1].map(s => { const e = eye(head, [s * 0.09, 0.04, 0.08], 0.032, [0, 0], { lid: '#ffffff' }); e.g.rotation.y = s * 0.9; return e; });
  const legs = [];
  for (const s of [1, -1]) { const L = grp(root, [s * 0.12, 0.32, 0.05]); mesh(caps(0.025, 0.22), M('#ff8a1f'), L, [0, -0.15, 0]); mesh(SPH, M('#ff8a1f'), L, [0, -0.3, 0.06], [0, 0, 0], [0.08, 0.015, 0.1]); legs.push(L); }
  const G = { root, body, neck, head, eyes, legs, set(q = {}) { const w = q.walk; legs.forEach((L, i) => L.rotation.x = w != null ? Math.sin(w * Math.PI * 2 + i * Math.PI) * 0.4 : 0); body.rotation.z = w != null ? Math.sin(w * Math.PI * 2) * 0.06 : 0; eyes.forEach(e => e.set(q.look || [0, 0], q.blink || 0)); } };
  G.set(); return G;
}

// =========================================================
//   UMGEBUNGEN / REQUISITEN
// =========================================================
export function ground(parent, col, size = 60, y = 0) { return mesh(new THREE.PlaneGeometry(size, size), noLine(M(col)), parent, [0, y, 0], [-Math.PI / 2, 0, 0], 1, false); }
export function skyDome(parent, stops, r = 150) {
  const t = gradTex(stops); const m = new THREE.MeshBasicMaterial({ map: t, side: THREE.BackSide, fog: false, depthWrite: false }); noLine(m);
  return mesh(new THREE.SphereGeometry(r, 32, 16), m, parent, [0, 0, 0], [0, 0, 0], 1, false);
}
export function cloud(parent, p, s = 1) { const g = grp(parent, p, [0, 0, 0], s); [[0, 0, 0, 1], [0.9, -0.15, 0, 0.75], [-0.9, -0.2, 0, 0.7], [0.4, 0.35, 0, 0.7]].forEach(([x, y, z, r]) => mesh(SPH, M('#ffffff'), g, [x, y, z], [0, 0, 0], [r, r * 0.8, r * 0.7], false)); return g; }
export function tree(parent, p, s = 1, col = '#5bb14a') { const g = grp(parent, p, [0, 0, 0], s); mesh(CYL, M('#8a5a3a'), g, [0, 0.7, 0], [0, 0, 0], [0.14, 1.4, 0.14]); [[0, 1.8, 0, 0.75], [0.45, 1.55, 0.1, 0.5], [-0.45, 1.6, -0.1, 0.55], [0.1, 2.25, 0, 0.5]].forEach(([x, y, z, r], i) => mesh(SPH, M(i % 2 ? col : shadeHex(col, 1.12)), g, [x, y, z], [0, 0, 0], r)); return g; }
export function acacia(parent, p, s = 1) {
  const g = grp(parent, p, [0, 0, 0], s);
  const tr = mesh(CYL, M('#7a5236'), g, [0, 1.2, 0], [0, 0, 0.12], [0.16, 2.5, 0.16]);
  for (const [a, l] of [[0.7, 1.2], [-0.6, 1.1], [0.1, 0.9]]) { const b = grp(g, [-0.15, 2.3, 0], [0, 0, a]); mesh(CYL, M('#7a5236'), b, [0, l / 2, 0], [0, 0, 0], [0.08, l, 0.08]); }
  [[0, 3.25, 0, 1.9], [-1.1, 3.0, 0.3, 1.2], [1.1, 3.05, -0.2, 1.3]].forEach(([x, y, z, r], i) => mesh(SPH, M(i ? '#6c9a3e' : '#7fae49'), g, [x, y, z], [0, 0, 0], [r, r * 0.28, r * 0.85]));
  return g;
}
export function shadeHex(hex, f) { const c = new THREE.Color(hex); if (f < 1) c.multiplyScalar(f); else c.lerp(new THREE.Color('#ffffff'), f - 1); return '#' + c.getHexString(); }

// Text als Textur auf Fläche (Schilder, Kalender)
export function textPlane(parent, text, p, w, h, o = {}) {
  const tex = canvasTex(Math.round(512 * w / h) || 512, 512, (c, cw, ch) => {
    c.fillStyle = o.bg || '#ffffff'; c.fillRect(0, 0, cw, ch);
    c.fillStyle = o.col || '#1d1b26'; c.font = `700 ${o.size || 260}px Fredoka`; c.textAlign = 'center'; c.textBaseline = 'middle';
    String(text).split('\n').forEach((l, i, a) => c.fillText(l, cw / 2, ch / 2 + (i - (a.length - 1) / 2) * (o.size || 260) * 1.1 + 10));
  });
  return mesh(new THREE.PlaneGeometry(w, h), noLine(new THREE.MeshBasicMaterial({ map: tex, transparent: !!o.transparent })), parent, p, o.r || [0, 0, 0], 1, false);
}
