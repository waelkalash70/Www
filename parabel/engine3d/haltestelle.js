/* IN DIESER STADT … – „Haltestelle 7“ – realistischer Klotzfiguren-Look (wie Referenz „Yellow Umbrella“):
   PBR-Licht, Texturen, Regen, schnelle Schnitte, Großaufnahmen, Cliffhanger + Abstimmung */
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

// ---------------------------------------------------------------- Renderer
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.03, 300); scene.add(camera);
const FOGC = new THREE.Color('#8f9aa7');
scene.fog = new THREE.Fog(FOGC, 14, 55); scene.background = FOGC.clone();

// Umgebungslicht (bedeckter Himmel) für Reflexionen
{
  const es = new THREE.Scene();
  const c = document.createElement('canvas'); c.width = 8; c.height = 256; const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, '#dfe6ee'); g.addColorStop(0.5, '#a9b4c1'); g.addColorStop(1, '#3b4048'); x.fillStyle = g; x.fillRect(0, 0, 8, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  es.add(new THREE.Mesh(new THREE.SphereGeometry(10, 32, 16), new THREE.MeshBasicMaterial({ map: t, side: THREE.BackSide })));
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(es, 0.02).texture; scene.environmentIntensity = 0.55;
}
const hemi = new THREE.HemisphereLight('#c9d4e0', '#40434a', 0.9);
const sun = new THREE.DirectionalLight('#eef2f8', 1.6);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03; sun.shadow.radius = 6;
scene.add(hemi, sun, sun.target);
function light(c, o = {}) {
  hemi.intensity = o.hi ?? 0.9; sun.intensity = o.si ?? 1.6; sun.color.set(o.sc || '#eef2f8');
  sun.target.position.set(...c); sun.position.set(c[0] - 4, c[1] + 9, c[2] + 5);
  const b = o.box || 7; Object.assign(sun.shadow.camera, { left: -b, right: b, top: b, bottom: -b, near: 0.5, far: 40 }); sun.shadow.camera.updateProjectionMatrix();
  scene.fog.near = o.fn ?? 14; scene.fog.far = o.ff ?? 55;
}
function cam(p, l, fov = 40) { camera.position.set(...p); camera.up.set(0, 1, 0); camera.lookAt(...l); if (camera.fov !== fov) { camera.fov = fov; camera.updateProjectionMatrix(); } }
function camL(A, B, k, sh = 0, T = 0) { const L_ = (a, b) => a.map((v, i) => v + (b[i] - v) * k); const p = L_(A[0], B[0]); if (sh) { p[0] += noise1(T * 25) * sh; p[1] += noise1(T * 25 + 40) * sh; } cam(p, L_(A[1], B[1]), A[2] + ((B[2] ?? A[2]) - A[2]) * k); }
const _v = new THREE.Vector3();
function proj(p) { _v.set(...p).project(camera); return [(_v.x + 1) / 2 * W, (1 - _v.y) / 2 * H]; }

// ---------------------------------------------------------------- Texturen / Materialien
function ctex(w, h, draw, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; }
function rnd(i) { return hash(i * 1.37 + 0.11); }
const matC = {};
function SM(col, o = {}) { const k = col + JSON.stringify(o); return matC[k] || (matC[k] = new THREE.MeshStandardMaterial({ color: col, roughness: 0.85, metalness: 0, ...o })); }
// Stoff mit Regentropfen
const clothC = {};
function cloth(col, wet = 1, o = {}) {
  const k = col + wet + JSON.stringify(o); if (clothC[k]) return clothC[k];
  const t = ctex(256, 256, (c, w, h) => { c.fillStyle = col; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(0,0,0,${rnd(i) * 0.05})`; c.fillRect(rnd(i + 1) * w, rnd(i + 2) * h, 2, 2); }
    if (o.stripe) { c.fillStyle = o.stripe; for (let y = 0; y < h; y += 52) c.fillRect(0, y, w, 26); }
    if (o.zip) { c.fillStyle = 'rgba(0,0,0,0.25)'; c.fillRect(w / 2 - 3, 0, 6, h); }
    for (let i = 0; i < 60 * wet; i++) { const x = rnd(i + 50) * w, y = rnd(i + 90) * h, r = 2 + rnd(i + 7) * 3.5; c.fillStyle = 'rgba(255,255,255,0.55)'; c.beginPath(); c.ellipse(x, y, r * 0.8, r, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(255,255,255,0.9)'; c.fillRect(x - 1, y - r * 0.6, 1.5, 1.5); }
  });
  return clothC[k] = new THREE.MeshStandardMaterial({ map: t, roughness: o.rough ?? 0.8, metalness: 0 });
}
const BRICK = ctex(512, 512, (c, w, h) => { c.fillStyle = '#c9c0b4'; c.fillRect(0, 0, w, h); const bw = 64, bh = 28;
  for (let r = 0; r < h / bh; r++) for (let q = -1; q < w / bw + 1; q++) { const x = q * bw + (r % 2) * bw / 2, y = r * bh; const v = rnd(r * 40 + q); c.fillStyle = `hsl(${8 + v * 10},${45 + v * 15}%,${30 + v * 12}%)`; c.fillRect(x + 2, y + 2, bw - 4, bh - 4); c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(x + 2, y + bh - 7, bw - 4, 5); } }, [3, 3]);
const BRICKN = ctex(512, 512, (c, w, h) => { c.fillStyle = '#b8b0a4'; c.fillRect(0, 0, w, h); const bw = 64, bh = 28;
  for (let r = 0; r < h / bh; r++) for (let q = -1; q < w / bw + 1; q++) { const x = q * bw + (r % 2) * bw / 2, y = r * bh; const v = rnd(r * 41 + q + 7); c.fillStyle = `hsl(${20 + v * 15},${25 + v * 10}%,${48 + v * 12}%)`; c.fillRect(x + 2, y + 2, bw - 4, bh - 4); } }, [3, 3]);
const ASPH = ctex(512, 512, (c, w, h) => { c.fillStyle = '#3d4147'; c.fillRect(0, 0, w, h); for (let i = 0; i < 6000; i++) { const v = rnd(i) * 40; c.fillStyle = `rgba(${v},${v},${v + 4},0.25)`; c.fillRect(rnd(i + 3) * w, rnd(i + 5) * h, 2, 2); } }, [10, 10]);
const PAVE = ctex(512, 512, (c, w, h) => { c.fillStyle = '#7c7f84'; c.fillRect(0, 0, w, h); const s = 64; for (let y = 0; y < h; y += s) for (let x = 0; x < w; x += s) { const v = rnd(x * 3 + y); c.fillStyle = `rgb(${120 + v * 25},${122 + v * 25},${128 + v * 25})`; c.fillRect(x + 2, y + 2, s - 4, s - 4); } }, [8, 8]);
const WOOD = ctex(256, 256, (c, w, h) => { c.fillStyle = '#8a5a33'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 3) { c.fillStyle = `rgba(60,30,10,${rnd(y) * 0.25})`; c.fillRect(0, y, w, 2); } }, [1, 1]);
const GRASS = ctex(256, 256, (c, w, h) => { c.fillStyle = '#4d6b38'; c.fillRect(0, 0, w, h); for (let i = 0; i < 3000; i++) { c.fillStyle = `rgba(${60 + rnd(i) * 50},${90 + rnd(i + 1) * 50},40,0.5)`; c.fillRect(rnd(i + 2) * w, rnd(i + 3) * h, 1.5, 4); } }, [6, 6]);
const M_ASPH = new THREE.MeshStandardMaterial({ map: ASPH, roughness: 0.32, metalness: 0.0, envMapIntensity: 1.3 });
const M_PAVE = new THREE.MeshStandardMaterial({ map: PAVE, roughness: 0.4, envMapIntensity: 1.1 });
const M_PUD = new THREE.MeshStandardMaterial({ color: '#2a2f36', roughness: 0.04, metalness: 0.3, envMapIntensity: 2.0 });

function mesh(geo, mat, parent, p = [0, 0, 0], r = [0, 0, 0], s = [1, 1, 1], cast = true) { const m = new THREE.Mesh(geo, mat); m.position.set(...p); m.rotation.set(...r); if (typeof s === 'number') m.scale.setScalar(s); else m.scale.set(...s); m.castShadow = cast; m.receiveShadow = true; parent.add(m); return m; }
function grp(parent, p = [0, 0, 0], r = [0, 0, 0]) { const g = new THREE.Group(); g.position.set(...p); g.rotation.set(...r); parent.add(g); return g; }
const BOX = new THREE.BoxGeometry(1, 1, 1), SPH = new THREE.SphereGeometry(1, 32, 20), CYL = new THREE.CylinderGeometry(1, 1, 1, 24);
const rbC = {}; const RB = (w, h, d, r = 0.06) => { const k = [w, h, d, r].join(); return rbC[k] || (rbC[k] = new RoundedBoxGeometry(w, h, d, 3, r)); };
function textTex(lines, o = {}) { return ctex(o.w || 1024, o.h || 640, (c, w, h) => { c.fillStyle = o.bg || '#fff'; c.fillRect(0, 0, w, h); if (o.border) { c.strokeStyle = o.border; c.lineWidth = 24; c.strokeRect(12, 12, w - 24, h - 24); } c.textAlign = 'center'; c.textBaseline = 'middle'; lines.forEach(([s, size, col, y]) => { c.fillStyle = col; c.font = `700 ${size}px ${o.font || 'Fredoka'}`; c.fillText(s, w / 2, y); }); if (o.chalk) { for (let i = 0; i < 400; i++) { c.fillStyle = `rgba(255,255,255,${rnd(i) * 0.05})`; c.fillRect(rnd(i + 1) * w, rnd(i + 2) * h, 6, 2); } } }); }

// ---------------------------------------------------------------- Gesichter (Klotz-Stil: kleine Punktaugen, dünne Brauen)
const FACE = {};
function faceTex(e) {
  if (FACE[e]) return FACE[e];
  return FACE[e] = ctex(256, 256, (c) => {
    c.clearRect(0, 0, 256, 256); c.fillStyle = c.strokeStyle = '#141218'; c.lineCap = 'round';
    const ey = 118, ex = 44;
    const dot = (x, rx = 11, ry = 14) => { c.fillStyle = '#141218'; c.beginPath(); c.ellipse(x, ey, rx, ry, 0, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(x + 3.5, ey - 5, 3.5, 0, 7); c.fill(); };
    if (e === 'wide') { for (const s of [-1, 1]) { c.fillStyle = '#fff'; c.beginPath(); c.ellipse(128 + s * ex, ey, 19, 21, 0, 0, 7); c.fill(); c.lineWidth = 4; c.stroke(); dot(128 + s * ex, 8, 9); } }
    else if (e === 'closed' || e === 'happycry') { c.lineWidth = 8; for (const s of [-1, 1]) { c.beginPath(); c.arc(128 + s * ex, ey + 8, 13, Math.PI * 1.15, Math.PI * 1.85); c.stroke(); } }
    else { dot(128 - ex); dot(128 + ex); }
    c.lineWidth = 7; const B = (l, r) => { c.beginPath(); c.moveTo(128 - ex - 18, ey - 30 + l); c.lineTo(128 - ex + 16, ey - 30 - r); c.stroke(); c.beginPath(); c.moveTo(128 + ex + 18, ey - 30 + l); c.lineTo(128 + ex - 16, ey - 30 - r); c.stroke(); };
    if (e === 'sad' || e === 'cry' || e === 'worried' || e === 'wide' || e === 'happycry') B(6, 8); else if (e === 'angry') B(-8, -12); else if (e === 'neutral' || e === 'talk' || e === 'smile') B(2, -2);
    const my = 178; c.lineWidth = 7;
    if (e === 'neutral') { c.beginPath(); c.moveTo(114, my); c.lineTo(142, my); c.stroke(); }
    else if (e === 'smile' || e === 'happycry') { c.beginPath(); c.arc(128, my - 18, 22, Math.PI * 0.2, Math.PI * 0.8); c.stroke(); }
    else if (e === 'sad' || e === 'cry') { c.beginPath(); c.arc(128, my + 18, 18, Math.PI * 1.2, Math.PI * 1.8); c.stroke(); }
    else if (e === 'angry') { c.beginPath(); c.moveTo(112, my + 4); c.lineTo(144, my - 2); c.stroke(); }
    else if (e === 'worried' || e === 'wide') { c.lineWidth = 5; c.beginPath(); c.moveTo(106, my); for (let i = 1; i <= 8; i++) c.lineTo(106 + i * 5.5, my + (i % 2 ? -5 : 5)); c.stroke(); }
    else if (e === 'talk') { c.beginPath(); c.ellipse(128, my, 12, 10, 0, 0, 7); c.fill(); }
    if (e === 'cry' || e === 'happycry') { c.fillStyle = 'rgba(140,200,255,0.95)'; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(128 + s * (ex + 6), ey + 34, 5, 10, 0, 0, 7); c.fill(); } }
  });
}

// ---------------------------------------------------------------- Klotzfigur (Blick +z), ~2.1 hoch
function makeChar(parent, o = {}) {
  const c = { top: '#3b5a8a', pants: '#2b3140', skin: '#f0c8a0', hair: '#2a1f18', wet: 1, ...o };
  const root = grp(parent);
  const hips = grp(root, [0, 0.86, 0]);
  const torso = grp(hips);
  const topM = cloth(c.top, c.wet, { stripe: c.stripe, zip: c.zip });
  mesh(RB(0.84, 0.84, 0.44, 0.07), topM, torso, [0, 0.42, 0]);
  if (c.coat) mesh(RB(0.88, 0.5, 0.48, 0.07), topM, torso, [0, 0.05, 0]);
  if (c.hood) mesh(RB(0.62, 0.36, 0.18, 0.08), topM, torso, [0, 0.9, -0.24], [0.4, 0, 0]);
  const head = grp(torso, [0, 0.84, 0]);
  mesh(RB(0.6, 0.58, 0.56, 0.17), SM(c.skin, { roughness: 0.6 }), head, [0, 0.3, 0]);
  const fm = new THREE.MeshBasicMaterial({ map: faceTex('neutral'), transparent: true, depthWrite: false, toneMapped: false });
  const face = mesh(new THREE.PlaneGeometry(0.5, 0.5), fm, head, [0, 0.29, 0.284], [0, 0, 0], 1, false); face.renderOrder = 2;
  const HM = SM(c.hair, { roughness: 0.7 });
  const hs = c.hs || 'short';
  if (hs !== 'none') { mesh(RB(0.66, 0.2, 0.62, 0.08), HM, head, [0, 0.6, -0.02]); mesh(RB(0.66, 0.42, 0.14, 0.06), HM, head, [0, 0.42, -0.25]); }
  if (hs === 'short') { mesh(RB(0.64, 0.12, 0.2, 0.05), HM, head, [0, 0.55, 0.22], [0.3, 0, 0]); for (const s of [-1, 1]) mesh(RB(0.07, 0.24, 0.42, 0.03), HM, head, [s * 0.31, 0.47, -0.04]); }
  if (hs === 'pig') { mesh(RB(0.64, 0.1, 0.18, 0.04), HM, head, [0, 0.56, 0.24], [0.2, 0, 0]); for (const s of [-1, 1]) { mesh(RB(0.07, 0.3, 0.42, 0.03), HM, head, [s * 0.32, 0.45, -0.04]); const p = grp(head, [s * 0.38, 0.38, -0.1], [0, 0, s * 0.35]); mesh(RB(0.15, 0.42, 0.15, 0.06), HM, p, [0, -0.2, 0]); mesh(SPH, SM('#e8402e'), p, [0, 0.02, 0], [0, 0, 0], 0.05); } }
  if (hs === 'grey') { for (const s of [-1, 1]) mesh(RB(0.08, 0.26, 0.44, 0.03), HM, head, [s * 0.31, 0.4, -0.04]); }
  if (hs === 'bun') { mesh(RB(0.62, 0.1, 0.16, 0.04), HM, head, [0, 0.56, 0.24], [0.2, 0, 0]); mesh(SPH, HM, head, [0, 0.72, -0.14], [0, 0, 0], 0.15); }
  if (c.hoodUp) { mesh(RB(0.72, 0.74, 0.7, 0.2), topM, head, [0, 0.36, -0.05]); }
  if (c.glasses) for (const s of [-1, 1]) mesh(new THREE.TorusGeometry(0.065, 0.012, 8, 20), SM('#222'), head, [s * 0.11, 0.33, 0.29]);
  const arms = [], legs = [], hands = [];
  for (const s of [1, -1]) {
    const A = grp(torso, [s * 0.55, 0.76, 0]);
    mesh(RB(0.26, 0.56, 0.3, 0.06), topM, A, [0, -0.26, 0]);
    hands.push(mesh(RB(0.24, 0.22, 0.27, 0.07), SM(c.skin, { roughness: 0.6 }), A, [0, -0.64, 0]));
    arms.push(A);
    const L = grp(hips, [s * 0.21, 0, 0]);
    mesh(RB(0.4, 0.74, 0.42, 0.06), cloth(c.pants, c.wet * 0.6), L, [0, -0.37, 0]);
    mesh(RB(0.41, 0.15, 0.5, 0.05), SM(c.shoe || '#2a2a2e', { roughness: 0.5 }), L, [0, -0.78, 0.05]);
    legs.push(L);
  }
  const P = { root, hips, torso, head, arms, legs, hands, fm,
    face(e) { fm.map = faceTex(e); },
    pose(q = {}) {
      const aL = q.armL || [0, 0.05], aR = q.armR || [0, 0.05];
      arms[0].rotation.set(-aL[0], aL[2] || 0, aL[1]); arms[1].rotation.set(-aR[0], -(aR[2] || 0), -aR[1]);
      legs[0].rotation.set(-(q.legL || 0), 0, 0); legs[1].rotation.set(-(q.legR || 0), 0, 0);
      head.rotation.set(q.hx || 0, q.hy || 0, q.hz || 0); torso.rotation.set(q.lean || 0, q.tw || 0, 0);
      hips.position.y = 0.86 + (q.y || 0);
    } };
  P.pose(); return P;
}
const walk = (ph, a = 0.5, ex = {}) => { const s = Math.sin(ph * Math.PI * 2); return { armL: [s * a, 0.05], armR: [-s * a, 0.05], legL: -s * a, legR: s * a, y: Math.abs(Math.cos(ph * Math.PI * 2)) * 0.04, ...ex }; };
const sit = (ex = {}) => ({ legL: 1.57, legR: 1.57, y: -0.4, armL: [0.35, 0.02], armR: [0.35, 0.02], ...ex });
// Schirm: Griff bei y=0, Dach oben
function makeUmbrella(parent, col) {
  const g = grp(parent); const can = grp(g, [0, 1.05, 0]);
  const cm = new THREE.MeshStandardMaterial({ color: col, roughness: 0.45, side: THREE.DoubleSide, envMapIntensity: 1.2 });
  const top = mesh(new THREE.SphereGeometry(1, 24, 8, 0, Math.PI * 2, 0, Math.PI * 0.4), cm, can, [0, -0.32, 0], [0, 0, 0], [0.85, 0.55, 0.85]);
  const closed = mesh(new THREE.ConeGeometry(0.09, 0.85, 12), cm, g, [0, 0.6, 0]); closed.visible = false;
  mesh(CYL, SM('#2a2a2e', { metalness: 0.6, roughness: 0.3 }), g, [0, 0.55, 0], [0, 0, 0], [0.016, 1.1, 0.016], false);
  mesh(new THREE.TorusGeometry(0.06, 0.02, 8, 14, Math.PI), SM('#3a2a1e'), g, [0.06, 0, 0], [0, 0, Math.PI], 1, false);
  return { g, can, closed, open(k) { can.visible = k > 0.02; can.scale.set(lerp(0.15, 1, k), lerp(1.6, 1, k), lerp(0.15, 1, k)); closed.visible = k <= 0.02; } };
}
function holdU(p, u, side = 0, h = 0) { // Schirm in Hand hängen
  const hand = p.hands[side]; if (u.g.parent !== hand.parent) hand.parent.add(u.g);
  u.g.position.set(0, -0.62, 0.02); u.g.rotation.set(0, 0, 0);
}

// ================================================================ SETS
const SETS = [];
function set() { const g = new THREE.Group(); g.visible = false; scene.add(g); SETS.push(g); return g; }
function show(g) { SETS.forEach(s => s.visible = s === g); }

// ---------- STRASSE + HALTESTELLE (x=0)
const ST = set();
mesh(new THREE.PlaneGeometry(120, 120), M_ASPH, ST, [0, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(120, 5), M_PAVE, ST, [0, 0.13, -4.5], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(120, 5), M_PAVE, ST, [0, 0.13, 6.5], [-Math.PI / 2, 0, 0], 1, false);
mesh(BOX, SM('#9a9ea4', { roughness: 0.6 }), ST, [0, 0.065, -2.0], [0, 0, 0], [120, 0.13, 0.25]);
mesh(BOX, SM('#9a9ea4', { roughness: 0.6 }), ST, [0, 0.065, 4.0], [0, 0, 0], [120, 0.13, 0.25]);
for (let i = 0; i < 16; i++) mesh(new THREE.PlaneGeometry(1.6, 0.12), SM('#d8d2b0', { roughness: 0.5 }), ST, [-30 + i * 4, 0.006, 1.0], [-Math.PI / 2, 0, 0], 1, false);
for (const [x, z, a, b] of [[2.5, 0.2, 1.3, 0.55], [-3.5, 2.5, 1.0, 0.45], [6, -1.2, 0.9, 0.4], [-1.2, -3.6, 0.8, 0.35], [1.8, -5.6, 0.7, 0.3], [-8, 0.6, 1.2, 0.5]]) mesh(new THREE.CircleGeometry(1, 32), M_PUD, ST, [x, z < -2 ? 0.135 : 0.008, z], [-Math.PI / 2, 0, 0], [a, b, 1], false);
// Häuser hinten (Ziegel)
const WINM = new THREE.MeshStandardMaterial({ color: '#2b3440', roughness: 0.1, metalness: 0.4, envMapIntensity: 1.5 });
const WINL = new THREE.MeshStandardMaterial({ color: '#3b3020', emissive: '#ffcf86', emissiveIntensity: 0.9, roughness: 0.2 });
function house(parent, x, z, w, h, br, k, face = 1) {
  const g = grp(parent, [x, 0, z], [0, face > 0 ? 0 : Math.PI, 0]);
  const m = new THREE.MeshStandardMaterial({ map: br, roughness: 0.9 }); const t = br.clone(); t.needsUpdate = true; t.repeat.set(w / 3.2, h / 3.2); m.map = t;
  mesh(BOX, m, g, [0, h / 2, 0], [0, 0, 0], [w, h, 4]);
  mesh(BOX, SM('#5d5f63'), g, [0, h + 0.1, 0], [0, 0, 0], [w + 0.2, 0.2, 4.2]);
  for (let r = 0; r < Math.floor((h - 1) / 2.2); r++) for (let q = 0; q < Math.floor(w / 1.9); q++) {
    const wx = -w / 2 + 1.0 + q * 1.9, wy = 1.6 + r * 2.2; if (r === 0 && q === 1) continue;
    mesh(BOX, SM('#e8e4dc', { roughness: 0.6 }), g, [wx, wy, 2.0], [0, 0, 0], [1.1, 1.4, 0.08]);
    mesh(new THREE.PlaneGeometry(0.9, 1.2), hash(k * 13 + r * 5 + q) > 0.65 ? WINL : WINM, g, [wx, wy, 2.05], [0, 0, 0], 1, false);
    mesh(BOX, SM('#e8e4dc'), g, [wx, wy, 2.07], [0, 0, 0], [0.06, 1.2, 0.03]);
  }
  mesh(BOX, SM('#6e2a22', { roughness: 0.55 }), g, [-w / 2 + 2.9, 1.15, 2.02], [0, 0, 0], [1.1, 2.3, 0.1]);
  return g;
}
for (let i = 0; i < 9; i++) house(ST, -28 + i * 7.1, -9.2, 7, 6.5 + hash(i) * 3, i % 3 === 1 ? BRICKN : BRICK, i);
for (let i = 0; i < 9; i++) house(ST, -28 + i * 7.1, 11.2, 7, 6.5 + hash(i + 5) * 3, i % 2 ? BRICKN : BRICK, i + 20, -1);
// Laternen, Bäume (Herbst)
for (const x of [-12, -4, 4, 12]) { const g = grp(ST, [x, 0.13, -2.5]); mesh(CYL, SM('#1e2226', { metalness: 0.5, roughness: 0.4 }), g, [0, 2.1, 0], [0, 0, 0], [0.06, 4.2, 0.06]); mesh(BOX, SM('#1e2226'), g, [0, 4.2, 0.3], [0, 0, 0], [0.1, 0.08, 0.7]); mesh(BOX, new THREE.MeshStandardMaterial({ color: '#fff3d0', emissive: '#ffe2a0', emissiveIntensity: 1.6 }), g, [0, 4.1, 0.6], [0, 0, 0], [0.32, 0.16, 0.32]); }
const LEAF = ['#b5652a', '#c98a2e', '#8f4a22', '#d6a23e'];
for (const x of [-15, -8, 8, 15]) { const g = grp(ST, [x, 0.13, -6.6]); mesh(CYL, SM('#4a3426'), g, [0, 1.3, 0], [0, 0, 0], [0.16, 2.6, 0.16]); for (let k = 0; k < 7; k++) mesh(new THREE.IcosahedronGeometry(1, 1), SM(LEAF[k % 4], { roughness: 0.9, flatShading: true }), g, [(rnd(k + x) - 0.5) * 1.8, 3.0 + rnd(k + 3) * 1.3, (rnd(k + 9) - 0.5) * 1.4], [k, k * 2, 0], 0.75 + rnd(k) * 0.4); }
// Laub am Boden
const LEAVES = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.12, 0.08), new THREE.MeshStandardMaterial({ color: '#b8702e', roughness: 0.8, side: THREE.DoubleSide }), 300);
{ const d = new THREE.Object3D(); for (let i = 0; i < 300; i++) { d.position.set((rnd(i) - 0.5) * 30, 0.14, -2.2 - rnd(i + 1) * 4.5); d.rotation.set(-Math.PI / 2, 0, rnd(i + 2) * 6); d.updateMatrix(); LEAVES.setMatrixAt(i, d.matrix); LEAVES.setColorAt(i, new THREE.Color(LEAF[i % 4])); } ST.add(LEAVES); }
// Haltestelle (x=0, z=-3.6)
const STOP = grp(ST, [0, 0.13, -3.8]);
const GLASS = new THREE.MeshStandardMaterial({ color: '#cfe0ea', roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.22, envMapIntensity: 1.5 });
mesh(BOX, SM('#2e3338', { metalness: 0.5, roughness: 0.4 }), STOP, [0, 2.5, 0.2], [0, 0, 0], [3.4, 0.12, 1.5]);
for (const x of [-1.65, 1.65]) for (const z of [-0.5, 0.85]) mesh(BOX, SM('#2e3338', { metalness: 0.5, roughness: 0.4 }), STOP, [x, 1.25, z], [0, 0, 0], [0.08, 2.5, 0.08]);
mesh(BOX, GLASS, STOP, [0, 1.3, -0.52], [0, 0, 0], [3.3, 2.3, 0.03], false);
mesh(BOX, GLASS, STOP, [-1.65, 1.3, 0.17], [0, 0, 0], [0.03, 2.3, 1.3], false);
const BENCH = grp(STOP, [0, 0, -0.15]);
mesh(BOX, new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.6 }), BENCH, [0, 0.48, 0], [0, 0, 0], [2.6, 0.08, 0.5]);
mesh(BOX, new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.6 }), BENCH, [0, 0.82, -0.27], [0.12, 0, 0], [2.6, 0.32, 0.06]);
for (const x of [-1.1, 1.1]) mesh(BOX, SM('#2e3338'), BENCH, [x, 0.24, 0], [0, 0, 0], [0.07, 0.48, 0.4]);
// Haltestellen-Schild „7“
const SIGN7 = grp(ST, [2.2, 0.13, -2.6]);
mesh(CYL, SM('#8a8f96', { metalness: 0.6, roughness: 0.3 }), SIGN7, [0, 1.5, 0], [0, 0, 0], [0.05, 3.0, 0.05]);
mesh(CYL, SM('#f2c230', { roughness: 0.5 }), SIGN7, [0, 3.0, 0], [Math.PI / 2, 0, 0], [0.42, 0.06, 0.42]);
mesh(new THREE.PlaneGeometry(0.62, 0.62), new THREE.MeshStandardMaterial({ map: ctex(256, 256, (c) => { c.fillStyle = '#f2c230'; c.beginPath(); c.arc(128, 128, 128, 0, 7); c.fill(); c.fillStyle = '#1f7a45'; c.font = '700 200px Fredoka'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('H', 128, 138); }), transparent: true, roughness: 0.5 }), SIGN7, [0, 3.0, 0.035], [0, 0, 0], 1, false);
mesh(BOX, SM('#1f5fa8'), SIGN7, [0, 2.4, 0.02], [0, 0, 0], [0.62, 0.5, 0.04]);
mesh(new THREE.PlaneGeometry(0.58, 0.46), new THREE.MeshStandardMaterial({ map: textTex([['LINIE', 70, '#fff', 70], ['7', 170, '#fff', 200]], { w: 300, h: 260, bg: '#1f5fa8' }), roughness: 0.5 }), SIGN7, [0, 2.4, 0.045], [0, 0, 0], 1, false);
const NOTE = mesh(new THREE.PlaneGeometry(0.5, 0.36), new THREE.MeshStandardMaterial({ map: textTex([['LINIE 7', 64, '#c0261d', 70], ['EINGESTELLT', 48, '#1d1b26', 150], ['seit 2023', 34, '#555', 215]], { w: 400, h: 288, bg: '#f3efe2' }), roughness: 0.8 }), SIGN7, [0, 1.75, 0.06], [0, 0, 0.06], 1, false);
// Bus
const BUSG = grp(ST, [0, 0, 0]);
const BUSM = new THREE.MeshStandardMaterial({ color: '#d9d4c8', roughness: 0.35, envMapIntensity: 1.2 });
mesh(RB(10, 3.0, 2.5, 0.2), BUSM, BUSG, [0, 1.75, 0]);
mesh(BOX, new THREE.MeshStandardMaterial({ color: '#1a1f26', roughness: 0.05, metalness: 0.4, envMapIntensity: 1.8 }), BUSG, [0.4, 2.2, 0], [0, 0, 0], [9.0, 1.0, 2.52]);
mesh(BOX, new THREE.MeshStandardMaterial({ color: '#1a1f26', roughness: 0.05, metalness: 0.4, envMapIntensity: 1.8 }), BUSG, [5.0, 2.0, 0], [0, 0, 0], [0.04, 1.4, 2.1]);
mesh(BOX, SM('#1f5fa8'), BUSG, [0, 1.15, 0], [0, 0, 0], [10.02, 0.3, 2.52]);
const DISP = mesh(new THREE.PlaneGeometry(1.8, 0.4), new THREE.MeshBasicMaterial({ map: textTex([['7', 220, '#ffb020', 150]], { w: 640, h: 280, bg: '#120d06', font: 'Fredoka' }), toneMapped: false }), BUSG, [5.03, 3.0, 0], [0, Math.PI / 2, 0], 1, false);
const HL = []; for (const z of [-0.85, 0.85]) { HL.push(mesh(new THREE.CircleGeometry(0.2, 20), new THREE.MeshBasicMaterial({ color: '#fff8e0', toneMapped: false }), BUSG, [5.03, 0.75, z], [0, Math.PI / 2, 0], 1, false)); }
for (const x of [-3.3, 3.3]) for (const z of [-1.2, 1.2]) mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.3, 20), SM('#141414'), BUSG, [x, 0.5, z], [Math.PI / 2, 0, 0]);
const BUSLIGHT = new THREE.SpotLight('#fff4d8', 0, 30, 0.45, 0.6, 1.2); BUSG.add(BUSLIGHT); BUSLIGHT.position.set(5.2, 0.8, 0); BUSG.add(BUSLIGHT.target); BUSLIGHT.target.position.set(15, 0, 0);

// ---------- KLASSENZIMMER (x=60)
const CL = set();
mesh(new THREE.PlaneGeometry(14, 14), new THREE.MeshStandardMaterial({ map: (() => { const t = WOOD.clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(6, 6); return t; })(), roughness: 0.55 }), CL, [60, 0, 0], [-Math.PI / 2, 0, 0], 1, false);
mesh(BOX, SM('#d8c9a8', { roughness: 0.9 }), CL, [60, 2.5, -4], [0, 0, 0], [14, 5, 0.2]);
mesh(BOX, SM('#cdbf9f', { roughness: 0.9 }), CL, [53.5, 2.5, 0], [0, 0, 0], [0.2, 5, 14]);
mesh(BOX, SM('#cdbf9f', { roughness: 0.9 }), CL, [66.5, 2.5, 0], [0, 0, 0], [0.2, 5, 14]);
mesh(BOX, SM('#efe9dc'), CL, [60, 5, 0], [0, 0, 0], [14, 0.1, 14]);
mesh(BOX, new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.6 }), CL, [60, 2.3, -3.88], [0, 0, 0], [4.4, 2.3, 0.08]);
const BOARD = mesh(new THREE.PlaneGeometry(4.1, 2.0), new THREE.MeshStandardMaterial({ map: textTex([['REGEL NR. 1', 120, '#f2d24a', 120], ['SPRICH NIE MIT DEM', 82, '#f4f4ee', 290], ['JUNGEN AN', 82, '#f4f4ee', 400], ['HALTESTELLE 7', 96, '#f4f4ee', 520]], { w: 1230, h: 600, bg: '#2c4434', chalk: true }), roughness: 0.9 }), CL, [60, 2.3, -3.83], [0, 0, 0], 1, false);
for (let i = 0; i < 3; i++) mesh(BOX, new THREE.MeshStandardMaterial({ color: '#cfe2f0', emissive: '#9fb8cc', emissiveIntensity: 0.25, roughness: 0.2 }), CL, [66.38, 2.6, -2.4 + i * 2.4], [0, 0, 0], [0.05, 1.8, 1.5]);
const DESKS = [];
for (let r = 0; r < 3; r++) for (let q = 0; q < 4; q++) { const g = grp(CL, [57 + q * 2.0, 0, 0.4 + r * 1.9]); mesh(BOX, new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.55 }), g, [0, 0.78, 0], [0, 0, 0], [1.1, 0.06, 0.65]); for (const x of [-0.5, 0.5]) mesh(BOX, SM('#555a60', { metalness: 0.5 }), g, [x, 0.39, 0], [0, 0, 0], [0.05, 0.78, 0.55]); DESKS.push(g); }
const LIGHTCL = new THREE.PointLight('#fff1d8', 14, 14, 1.6); LIGHTCL.position.set(60, 4.5, 1); CL.add(LIGHTCL);

// ---------- MILAS HAUS (x=-60): Ziegelwand, rote Tür, Rasen
const HS = set();
mesh(new THREE.PlaneGeometry(30, 30), M_PAVE, HS, [-60, 0, 2], [-Math.PI / 2, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(4, 4), new THREE.MeshStandardMaterial({ map: GRASS, roughness: 0.95 }), HS, [-62.6, 0.01, 1.2], [-Math.PI / 2, 0, 0], 1, false);
{ const m = new THREE.MeshStandardMaterial({ map: (() => { const t = BRICK.clone(); t.needsUpdate = true; t.repeat.set(5, 3); return t; })(), roughness: 0.9 }); mesh(BOX, m, HS, [-60, 3, -0.6], [0, 0, 0], [16, 6, 1]); }
mesh(BOX, SM('#f3f0ea', { roughness: 0.5 }), HS, [-60, 1.3, -0.08], [0, 0, 0], [1.6, 2.75, 0.12]);
mesh(BOX, SM('#8e2a20', { roughness: 0.45 }), HS, [-60, 1.22, -0.02], [0, 0, 0], [1.3, 2.45, 0.1]);
mesh(SPH, SM('#c9a24a', { metalness: 0.8, roughness: 0.3 }), HS, [-59.5, 1.2, 0.06], [0, 0, 0], 0.05);
mesh(BOX, SM('#6d6f73'), HS, [-60, 0.08, 0.35], [0, 0, 0], [2.0, 0.16, 0.8]);
mesh(new THREE.PlaneGeometry(0.6, 0.15), new THREE.MeshStandardMaterial({ map: textTex([['NR. 12', 120, '#222', 70]], { w: 480, h: 140, bg: '#e9e4d6' }) }), HS, [-58.9, 2.0, -0.09], [0, 0, 0], 1, false);

// ---------------------------------------------------------------- Figuren
const LEO = makeChar(scene, { top: '#2e4a7a', pants: '#2a2f3d', hair: '#1c1a22', hs: 'short', zip: true, hood: true, wet: 1.6 });
const MILA = makeChar(scene, { top: '#e8b62c', pants: '#3a4a6a', hair: '#e3b25a', hs: 'pig', hood: true, wet: 0.4, skin: '#f3d0ad', shoe: '#c0261d' });
const TEACH = makeChar(scene, { top: '#566b4a', pants: '#4a4238', hair: '#b9b9b9', hs: 'grey', glasses: true, skin: '#e8c19a', wet: 0 });
const MU = makeUmbrella(scene, '#c0261d');
const KIDS = []; const KCOL = ['#c94f4f', '#4f7fc9', '#6aa85a', '#8a5bc9', '#d9a03a', '#3fa0a0', '#c96aa0', '#5a5a6a'];
for (let i = 0; i < 8; i++) { const k = makeChar(scene, { top: KCOL[i], pants: '#3a3f4a', hair: ['#2a1f18', '#6a4a2a', '#e3b25a', '#1c1a22'][i % 4], hs: i % 3 === 1 ? 'pig' : 'short', wet: 0, skin: ['#f0c8a0', '#c98e62', '#8a5a3a', '#f3d6b8'][i % 4] }); k.root.scale.setScalar(0.85); KIDS.push(k); }
const TOWN = []; const TCOL = [['#5a4a3a', '#2a2f3d'], ['#3a4a5a', '#222'], ['#7a3a32', '#2a2f3d'], ['#4a5a3a', '#3a3a3a'], ['#8a7a5a', '#2a2f3d'], ['#2e3440', '#4a4238'], ['#6a5a7a', '#2a2a2e'], ['#9a5a3a', '#333'], ['#3a5a6a', '#2a2f3d'], ['#5a5a5a', '#222'], ['#7a6a4a', '#2a2f3d'], ['#4a3a4a', '#333']];
const UCOLS = ['#1d1f24', '#2b3a55', '#5a2a2a', '#3a4a3a', '#1d1f24', '#6a5a2a', '#2a2a3a', '#7a2a3a', '#1d1f24', '#3a3a3a', '#2b4a6a', '#4a2a4a'];
for (let i = 0; i < 12; i++) { const p = makeChar(scene, { top: TCOL[i][0], pants: TCOL[i][1], coat: true, hair: ['#2a1f18', '#6a6a6a', '#1c1a22', '#8a5a2a'][i % 4], hs: ['short', 'grey', 'bun', 'short'][i % 4], skin: ['#f0c8a0', '#c98e62', '#8a5a3a', '#f3d6b8', '#e8b48f'][i % 5], wet: 0.3 }); p.u = makeUmbrella(scene, UCOLS[i]); holdU(p, p.u, 0); TOWN.push(p); }
const ALLCH = [LEO, MILA, TEACH, ...KIDS, ...TOWN];

// ---------------------------------------------------------------- Regen
const NR = 2600;
const RAIN = new THREE.InstancedMesh(new THREE.BoxGeometry(0.008, 0.42, 0.008), new THREE.MeshBasicMaterial({ color: '#dfe8f2', transparent: true, opacity: 0.38, depthWrite: false }), NR); RAIN.frustumCulled = false; scene.add(RAIN);
const _d = new THREE.Object3D(), _f = new THREE.Vector3();
function rain(T, amt = 1) {
  RAIN.visible = amt > 0; if (!amt) return; camera.getWorldDirection(_f);
  const cx = camera.position.x + _f.x * 4, cz = camera.position.z + _f.z * 4, cy = camera.position.y;
  for (let i = 0; i < NR; i++) { const y = cy + 5 - ((rnd(i + 0.5) * 10 + T * 11) % 10); _d.position.set(cx + (rnd(i * 3.1) - 0.5) * 10, hash(i * 1.7) < amt ? y : -99, cz + (rnd(i * 5.3) - 0.5) * 10); _d.rotation.set(0, 0, 0.04); _d.updateMatrix(); RAIN.setMatrixAt(i, _d.matrix); }
  RAIN.instanceMatrix.needsUpdate = true;
}
// Ringe in Pfützen
const NRP = 50; const RIP = new THREE.InstancedMesh(new THREE.RingGeometry(0.85, 1, 24), new THREE.MeshBasicMaterial({ color: '#c9d4e0', transparent: true, opacity: 0.35, depthWrite: false }), NRP); RIP.frustumCulled = false; scene.add(RIP);
function ripples(T, on = true) { RIP.visible = on; if (!on) return; camera.getWorldDirection(_f); const cx = camera.position.x + _f.x * 4, cz = camera.position.z + _f.z * 4; for (let i = 0; i < NRP; i++) { const k = (T * 1.7 + rnd(i)) % 1; const ci = Math.floor(T * 1.7 + rnd(i)); _d.position.set(cx + (hash(i + ci * 7) - 0.5) * 9, 0.14, cz + (hash(i * 3 + ci * 5) - 0.5) * 9); _d.rotation.set(-Math.PI / 2, 0, 0); _d.scale.setScalar(0.02 + k * 0.12); _d.updateMatrix(); RIP.setMatrixAt(i, _d.matrix); } RIP.instanceMatrix.needsUpdate = true; RIP.material.opacity = 0.3; }

// ================================================================ Anker
let t = {};
function anchors() {
  t = { regel2: at('Regel', 2) - 0.1, jeden: at('Jeden') - 0.1, im: at('Im'), allein: at('Allein'), alle: at('Alle', 1) - 0.1, aber: at('Aber') - 0.1, sie1: at('Sie', 1) - 0.1,
    worauf: at('Worauf') - 0.1, auf: at('Auf', 1) - 0.05, bus2: at('Bus', 2) - 0.1, meine: at('Meine') - 0.1, sie2: at('Sie', 2) - 0.1, am: at('Am') - 0.1, und1: at('Und', 1) - 0.1,
    diesmal: at('diesmal'), die: at('Die', 1) - 0.1, und2: at('Und', 2) - 0.1, geraeusch: at('Geräusch') };
  t.vote = endOf('Geräusch.') + 3.0; t.end = t.vote + 4.5;
  HIDECAP = T => T >= t.vote - 0.2; window.t = t;
}

// ================================================================ Helfer
function hideAll() { ALLCH.forEach(p => { p.root.visible = false; if (p.u) p.u.g.visible = false; }); MU.g.visible = false; BUSG.visible = false; BUSLIGHT.intensity = 0; }
function vis(...ps) { ps.forEach(p => { p.root.visible = true; if (p.u) p.u.g.visible = true; }); }
function place(p, x, z, ry = 0, y = 0) { p.root.position.set(x, y, z); p.root.rotation.set(0, ry, 0); }
const UPOSE = { armL: [1.15, -0.15, 0.0] }; // Schirm-Arm (vorn hoch), Schirm wird gerade gehalten
function uStraight(p) { p.u.g.rotation.set(-p.arms[0].rotation.x * 0 + 1.15 - 0, 0, 0.15); p.u.g.rotation.x = 1.15 * -1 * -1 - 1.15 + (-(-1.15)); }
function holdUp(p, u, side = 0) { // Schirm aufrecht: Gegenrotation zum Arm
  holdU(p, u, side); u.g.rotation.set(p.arms[side].rotation.x * -1, 0, -p.arms[side].rotation.z);
}
function townWalk(T, list, lanes, speed = 1, base = 0) {
  list.forEach((p, i) => { vis(p); const dir = i % 2 ? 1 : -1; let x = (rnd(i + 30) - 0.5) * 16 + dir * speed * (T + base) * (0.8 + rnd(i) * 0.4); x = ((x + 9) % 18 + 18) % 18 - 9; place(p, x, lanes[i % lanes.length] + rnd(i + 4) * 0.3, dir * Math.PI / 2); p.pose(walk(T * 0.9 * (0.9 + rnd(i) * 0.3) + rnd(i), 0.45, { armL: [1.15, -0.15] })); p.face(i % 3 ? 'neutral' : 'sad'); holdUp(p, p.u); p.u.open(1); });
}
function draw(o = {}) {
  scene.updateMatrixWorld(); renderer.render(scene, camera);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.filter = `contrast(${o.c ?? 1.06}) saturate(${o.s ?? 0.88}) brightness(${o.b ?? 1})`; ctx.drawImage(renderer.domElement, 0, 0); ctx.restore();
  // feine Vignette + kühler Look
  const g = ctx.createRadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(10,14,22,${o.v ?? 0.38})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function cut(T, t0) { if (T >= t0 && T < t0 + 0.06) { /* harter Schnitt */ } }
// Schnitte: Liste [start, fn]
function shotAt(T, list) { let k = 0; for (let i = 0; i < list.length; i++) if (T >= list[i][0]) k = i; const a = list[k][0], b = list[k + 1] ? list[k + 1][0] : t.end; return [list[k][1], (T - a) / Math.max(0.01, b - a), a, b]; }
// Mund-Animation beim Sprechen
function talking(T, a, b) { return T >= a && T < b && Math.sin(T * 26) > -0.2; }

// ================================================================ SHOTS
function S_street(T, k) { // weite Straße, Leute mit Schirmen
  show(ST); hideAll(); townWalk(T, TOWN, [-3.6, -4.6, 5.4, 6.2, 0.9], 1, 0); light([0, 0, 0], { box: 10 });
  camL([[-2, 4.6, 8.4], [1, 1.2, -3], 50], [[-1.5, 3.8, 7.2], [1, 1.3, -3], 48], ease(k)); rain(T); ripples(T); draw();
}
function S_street2(T, k) { // tiefe Kamera, Schirme laufen vorbei
  show(ST); hideAll(); townWalk(T + 3, TOWN, [5.2, 6.0, 5.6], 1.2, 0); light([0, 0, 5], {});
  camL([[3.5, 0.55, 9.6], [0, 1.4, 4.5], 52], [[3.0, 0.6, 9.4], [0, 1.5, 4.5], 52], ease(k)); rain(T); ripples(T); draw();
}
function S_board(T, k) { show(CL); hideAll(); light([60, 0, -2], { hi: 0.6, si: 0.5, fn: 30, ff: 80 }); vis(TEACH); place(TEACH, 62.6, -2.8, -0.5); TEACH.pose({ armR: [1.6, -0.3], hx: 0.05 }); TEACH.face('angry');
  camL([[60, 2.3, 3.4], [60, 2.3, -3.8], 40], [[60, 2.3, 2.5], [60, 2.3, -3.8], 40], ease(k)); rain(T, 0); ripples(T, false); draw({ s: 0.9 }); }
function S_class(T, k) { show(CL); hideAll(); light([60, 0, -1], { hi: 0.6, si: 0.5, fn: 30, ff: 80 }); vis(TEACH); place(TEACH, 62.6, -2.8, -0.35); TEACH.pose({ armR: [1.5, -0.4], hx: -0.05 }); TEACH.face(talking(T, 0, 99) ? 'talk' : 'angry');
  KIDS.forEach((p, i) => { vis(p); const d = DESKS[i]; place(p, d.position.x, d.position.z + 0.55, Math.PI); p.pose(sit({ y: -0.48, armL: [1.2, 0.1], armR: [1.2, 0.1] })); });
  camL([[61.5, 3.2, 7.2], [60.2, 1.6, -2], 42], [[61.2, 2.9, 6.2], [60.2, 1.7, -2], 42], ease(k)); rain(T, 0); ripples(T, false); draw({ s: 0.9 }); }
function leoSit(T, e = 'sad', x = -0.2, ex = {}) { vis(LEO); place(LEO, x, -3.95, 0, 0.13); LEO.pose(sit({ hx: 0.28, armL: [0.5, 0.05], armR: [0.5, 0.05], ...ex })); LEO.face(e); }
function S_stopWide(T, k) { show(ST); hideAll(); leoSit(T); light([0, 0, -3], {});
  camL([[3.6, 1.6, 4.2], [0, 1.0, -3.6], 40], [[3.0, 1.5, 3.2], [0, 1.0, -3.6], 40], ease(k)); rain(T); ripples(T); draw(); }
function S_leoClose(T, k, e = 'sad', ex = {}) { show(ST); hideAll(); leoSit(T, e, -0.2, ex); light([0, 0, -3], {});
  camL([[-0.05, 1.62, -1.85], [-0.2, 1.55, -3.9], 38], [[-0.08, 1.6, -2.15], [-0.2, 1.55, -3.9], 36], ease(k)); rain(T); ripples(T); draw(); }
function S_lonely(T, k) { show(ST); hideAll(); leoSit(T, 'sad'); light([0, 0, -3], {});
  camL([[-6.5, 0.5, 2.5], [-0.2, 1.2, -3.8], 46], [[-6.2, 0.6, 2.0], [-0.2, 1.3, -3.8], 46], ease(k)); rain(T); ripples(T); draw({ s: 0.8 }); }
function S_passBy(T, k) { show(ST); hideAll(); leoSit(T, 'sad', -0.2, { hx: lerp(0.28, -0.1, ease(k)) }); light([0, 0, -3], {});
  TOWN.slice(0, 4).forEach((p, i) => { vis(p); const x = lerp(-5 - i * 1.6, 5 - i * 1.6, k) + 2; place(p, x, -2.6 + (i % 2) * 0.5, Math.PI / 2, 0.13); p.pose(walk(T * 1.0 + i * 0.3, 0.45, { armL: [1.15, -0.15], hy: 0 })); p.face('neutral'); holdUp(p, p.u); p.u.open(1); });
  camL([[0.6, 1.2, 1.4], [-0.2, 1.3, -3.6], 44], [[0.5, 1.2, 1.1], [-0.2, 1.35, -3.6], 44], ease(k)); rain(T); ripples(T); draw(); }
function S_leoLookUp(T, k) { show(ST); hideAll(); leoSit(T, 'worried', -0.2, { hx: -0.25, hy: lerp(0.3, -0.3, k) }); light([0, 0, -3], {});
  const p = TOWN[4]; vis(p); place(p, lerp(-1.5, 1.6, k), -2.7, Math.PI / 2, 0.13); p.pose(walk(T, 0.45, { armL: [1.15, -0.15] })); p.face('neutral'); holdUp(p, p.u); p.u.open(1);
  camL([[-0.1, 1.05, -2.4], [-0.2, 1.75, -3.95], 40], [[-0.1, 1.05, -2.5], [-0.2, 1.75, -3.95], 38], ease(k)); rain(T); ripples(T); draw(); }
function S_milaDoor(T, k) { show(HS); hideAll(); light([-60, 0, 1], { fn: 12, ff: 40 }); vis(MILA); place(MILA, -60, 1.0, 0, 0); MILA.pose({ hx: 0.02 }); MILA.face(k > 0.35 ? 'angry' : 'neutral');
  camL([[-59.8, 1.9, 4.0], [-60, 1.78, 1.0], 34], [[-59.8, 1.88, 3.5], [-60, 1.8, 1.0], 32], ease(k)); rain(T); ripples(T, false); draw(); }
function S_milaUmb(T, k) { show(HS); hideAll(); light([-60, 0, 1], { fn: 12, ff: 40 }); vis(MILA); MU.g.visible = true; place(MILA, -60, lerp(1.0, 1.6, k), 0, 0);
  const op = seg(k, 0.35, 0.7); MU.g.scale.setScalar(1); MILA.pose({ armL: [lerp(0.4, 1.15, op), -0.15], hx: -0.15 * op }); MILA.face('angry'); holdUp(MILA, MU); MU.open(op);
  camL([[-58.6, 1.2, 4.4], [-60, 1.5, 1.2], 44], [[-58.9, 1.3, 4.0], [-60, 1.7, 1.3], 44], ease(k)); rain(T); ripples(T, false); draw(); }
function milaWalk(T, x, z, ry, e = 'neutral') { MU.g.scale.setScalar(1); vis(MILA); MU.g.visible = true; place(MILA, x, z, ry, 0.13); MILA.pose(walk(T * 1.1, 0.45, { armL: [1.15, -0.15] })); MILA.face(e); holdUp(MILA, MU); MU.open(1); }
function S_milaToStop(T, k) { show(ST); hideAll(); leoSit(T, 'sad'); milaWalk(T, lerp(-5.5, -1.6, k), -2.8, Math.PI / 2 - 0.3, 'neutral'); light([-1, 0, -3], {});
  camL([[-7.5, 1.5, 0.8], [-1.5, 1.4, -3.4], 42], [[-7.0, 1.5, 0.5], [-1.0, 1.4, -3.4], 42], ease(k)); rain(T); ripples(T); draw(); }
function bothSit(T, eL, eM, mTalk = false, lTalk = false, ex = {}) { leoSit(T, lTalk && talking(T, 0, 99) ? 'talk' : eL, -0.2, { hy: -0.3, ...(ex.l || {}) }); vis(MILA); MU.g.visible = true; place(MILA, -0.95, -3.95, 0, 0.13); MILA.pose(sit({ armR: [1.15, -0.25], hy: 0.3, hx: 0.05, ...(ex.m || {}) })); MILA.face(mTalk && talking(T, 0, 99) ? 'talk' : eM); holdUp(MILA, MU, 1); MU.open(1); MU.g.rotation.z -= 0.2; MU.g.scale.setScalar(1.35); }
function S_sitDown(T, k) { show(ST); hideAll(); bothSit(T, k > 0.5 ? 'wide' : 'sad', 'neutral'); light([0, 0, -3], {});
  camL([[-0.5, 1.5, 0.6], [-0.55, 1.3, -3.8], 42], [[-0.5, 1.5, 0.2], [-0.55, 1.35, -3.8], 40], ease(k)); rain(T); ripples(T); draw(); }
function S_milaTalk(T, k) { show(ST); hideAll(); bothSit(T, 'sad', 'neutral', true); light([0, 0, -3], {});
  camL([[-0.6, 1.78, -1.7], [-0.95, 1.72, -3.8], 34], [[-0.62, 1.77, -1.95], [-0.95, 1.72, -3.8], 32], ease(k)); rain(T); ripples(T); draw(); }
function S_leoTalk(T, k, e = 'sad') { show(ST); hideAll(); bothSit(T, e, 'worried', false, true); light([0, 0, -3], {});
  camL([[-0.55, 1.78, -1.7], [-0.2, 1.72, -3.8], 34], [[-0.53, 1.77, -1.95], [-0.2, 1.72, -3.8], 32], ease(k)); rain(T); ripples(T); draw(); }
function S_note(T, k) { show(ST); hideAll(); light([2, 0, -3], {});
  camL([[2.15, 1.85, -1.75], [2.2, 1.78, -2.6], 40], [[2.17, 1.82, -2.0], [2.2, 1.77, -2.6], 38], ease(k)); rain(T); ripples(T, false); draw({ s: 0.75 }); }
function S_two(T, k) { show(ST); hideAll(); bothSit(T, 'sad', 'sad'); light([0, 0, -3], {});
  camL([[-0.6, 1.3, 3.2], [-0.6, 1.2, -3.8], 40], [[-0.6, 1.4, 2.4], [-0.6, 1.25, -3.8], 40], ease(k)); rain(T); ripples(T); draw({ s: 0.8 }); }
function S_milaSad(T, k) { show(ST); hideAll(); bothSit(T, 'cry', k < 0.5 ? 'sad' : 'angry'); light([0, 0, -3], {});
  camL([[-0.6, 1.78, -1.75], [-0.95, 1.72, -3.8], 32], [[-0.62, 1.77, -2.05], [-0.95, 1.72, -3.8], 28], ease(k)); rain(T); ripples(T); draw(); }
function S_nextDay(T, k) { show(ST); hideAll(); milaWalk(T, lerp(-7, -4, k), 2.2, Math.PI / 2, 'angry'); light([-5, 0, 2], {});
  camL([[-1.5, 1.2, 3.6], [-5, 1.6, 2.2], 42], [[-1.8, 1.2, 3.5], [-4.5, 1.6, 2.2], 42], ease(k)); rain(T); ripples(T); draw(); }
function S_reveal(T, k) { show(ST); hideAll(); milaWalk(T, lerp(-4.6, -3.4, k), 2.2, Math.PI / 2, 'smile');
  TOWN.forEach((p, i) => { vis(p); const r = Math.floor(i / 4), c = i % 4; place(p, lerp(-6.2, -5.0, k) - r * 1.3 - (c % 2) * 0.5, 0.9 + c * 0.85 + (r % 2) * 0.3, Math.PI / 2, 0); p.pose(walk(T * 1.1 + i * 0.27, 0.45, { armL: [1.15, -0.15] })); p.face(i % 3 ? 'neutral' : 'smile'); holdUp(p, p.u); p.u.open(1); });
  camL([[-1.0, 1.35, 3.0], [-4.0, 1.7, 2.3], 44], [[-0.2, 2.2, 6.5], [-6.5, 1.4, 2.2], 50], ease(k)); rain(T); ripples(T); draw(); }
function crowdAtStop(T, e = 'smile') { const POS = [[-3.4, -3.3], [-3.0, -2.2], [-3.8, -1.2], [-2.6, -0.9], [2.4, -3.1], [2.9, -2.0], [3.5, -1.0], [2.0, -0.8], [-1.8, -5.3], [-0.5, -5.5], [0.8, -5.4], [2.0, -5.2]];
  TOWN.forEach((p, i) => { vis(p); const [x, z] = POS[i]; const ry = Math.atan2(-0.55 - x, -3.9 - z); place(p, x, z, ry, 0.13); p.pose({ armL: [1.15, -0.15], hx: 0.1 }); p.face(e); holdUp(p, p.u); p.u.open(1); });
  // nahe an der Kamera ausblenden
  TOWN.forEach(p => { if (p.root.position.distanceTo(camera.position) < 2.6) { p.root.visible = false; } }); }
function S_crowd(T, k) { show(ST); hideAll(); camL([[-0.5, 4.6, 4.6], [-0.5, 1.3, -3.4], 50], [[-0.5, 3.4, 3.3], [-0.5, 1.4, -3.4], 50], ease(k)); bothSit(T, 'wide', 'smile'); crowdAtStop(T); light([0, 0, -3], { box: 9 }); rain(T); ripples(T); draw(); }
function S_leoHappy(T, k) { show(ST); hideAll(); camL([[-0.55, 1.78, -1.75], [-0.2, 1.72, -3.8], 32], [[-0.53, 1.77, -2.05], [-0.2, 1.72, -3.8], 28], ease(k)); bothSit(T, 'happycry', 'smile'); crowdAtStop(T); light([0, 0, -3], {}); rain(T); ripples(T); draw({ b: 1.04 }); }
function S_turn(T, k) { show(ST); hideAll(); camL([[-0.55, 1.75, -0.6], [-0.55, 1.65, -3.9], 40], [[-0.55, 1.74, -1.0], [-0.55, 1.65, -3.9], 38], ease(k)); bothSit(T, 'wide', 'wide', false, false, { l: { hy: -0.65 * ease(seg(k, 0.1, 0.5)), hx: 0 }, m: { hy: -0.6 * ease(seg(k, 0, 0.4)) } }); crowdAtStop(T, 'wide'); TOWN.forEach(p => { let a = -Math.PI / 2 - p.root.rotation.y; a = Math.atan2(Math.sin(a), Math.cos(a)); p.head.rotation.y = clamp(a, -1.2, 1.2); }); light([0, 0, -3], {});
 rain(T); ripples(T); draw(); }
function S_bus(T, k) { show(ST); hideAll(); BUSG.visible = true; BUSG.position.set(lerp(-34, -9, easeOut(k)), 0, 1.4); BUSG.rotation.y = 0; BUSLIGHT.intensity = 60;
  bothSit(T, 'wide', 'wide', false, false, { l: { hy: -1.0 }, m: { hy: -0.9 } }); light([-6, 0, 0], { hi: 0.75, si: 1.2, ff: 60 });
  camL([[3.5, 0.45, 4.2], [-8, 1.6, 1.2], 44], [[3.4, 0.45, 4.0], [-8, 1.7, 1.2], 42], ease(k), 0.01, T); rain(T); ripples(T); draw({ c: 1.1 });
  // Scheinwerfer-Glühen
  for (const hl of HL) { hl.updateWorldMatrix(true, false); const p = new THREE.Vector3(); hl.getWorldPosition(p); const [x, y] = proj([p.x, p.y, p.z]); const r = 90 + 60 * k; const g = ctx.createRadialGradient(x, y, 0, x, y, r * 2.2); g.addColorStop(0, 'rgba(255,250,225,0.95)'); g.addColorStop(0.25, 'rgba(255,240,200,0.45)'); g.addColorStop(1, 'rgba(255,240,200,0)'); ctx.fillStyle = g; ctx.fillRect(x - r * 2.2, y - r * 2.2, r * 4.4, r * 4.4); }
}
function S_vote(T, k) { S_bus(T, 1); voteCard(T, t.vote); }
function voteCard(T, t0) {
  const a = clamp((T - t0) / 0.3, 0, 1); ctx.save(); ctx.fillStyle = `rgba(8,10,16,${0.72 * a})`; ctx.fillRect(0, 0, W, H); ctx.restore();
  const p = backOut((T - t0) / 0.35); if (p <= 0) return;
  withT(W / 2, 880, 0, p, p, () => {
    txt('STEIGT SIE AUS?', 0, -330, 92, '#ffffff', 'center', 16);
    const btn = (y, L_, s, col) => { RR(-400, y - 85, 800, 170, 40); fs('#14151c', 8, '#ffffff'); RR(-385, y - 70, 140, 140, 30); fs(col, 0); txt(L_, -315, y + 4, 90, '#14151c', 'center', 0); txt(s, 60, y + 4, 78, '#ffffff', 'center', 0); };
    btn(-110, 'A', 'JA', '#f2c230'); txt('ODER', 0, 30, 54, '#9aa4b0', 'center', 0); btn(170, 'B', 'NEIN', '#e8402e');
    txt('Schreib A oder B in die Kommentare', 0, 360, 44, '#ffffff', 'center', 10);
    withT(250, 470, -0.12, 1, 1, () => { RR(-150, -50, 300, 100, 18); fs('rgba(0,0,0,0)', 8, '#e8402e'); txt('TEIL 2', 0, 4, 64, '#e8402e', 'center', 0); });
  });
}

// ================================================================ ZEITPLAN (schnelle Schnitte wie Referenz)
let SHOTS = [];
function build() {
  const r2 = t.regel2, j = t.jeden;
  SHOTS = [
    [0, S_street], [1.7, S_street2],
    [r2, S_board], [r2 + 1.6, S_class], [r2 + 3.2, S_board],
    [j, S_stopWide], [t.im - 0.1, (T, k) => S_leoClose(T, k, 'sad')], [t.allein - 0.1, S_lonely],
    [t.alle, S_passBy], [t.alle + 1.5, S_leoLookUp],
    [t.aber, S_milaDoor], [t.aber + 1.3, S_milaUmb],
    [t.sie1, S_milaToStop], [t.sie1 + 1.3, S_sitDown],
    [t.worauf, S_milaTalk], [t.auf, (T, k) => S_leoTalk(T, k, 'sad')],
    [t.bus2, S_note], [t.bus2 + 1.6, S_two],
    [t.meine, (T, k) => S_leoTalk(T, k, 'sad')], [t.sie2, (T, k) => S_leoTalk(T, k, 'cry')], [t.sie2 + 1.4, S_milaSad],
    [t.am, S_nextDay], [t.und1, S_reveal],
    [t.die, S_crowd], [t.die + 1.6, S_leoHappy],
    [t.und2, S_turn], [t.geraeusch - 0.2, S_bus], [t.vote, S_vote],
  ];
}
function SCN(T) {
  const [fn, k, a] = shotAt(T, SHOTS);
  fn(T, clamp(k, 0, 1));
  if (T < 0.35) fadeBlack(1 - T / 0.35);
  fadeBlack(lin(T, t.end - 0.5, t.end - 0.05));
}
SCENE = SCN;
window.renderAt = function (T) { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); SCENE(T); captions(T, 1430, HIDECAP); };
await boot('../vo/haltestelle.json'); anchors(); build(); window.ready = true;
