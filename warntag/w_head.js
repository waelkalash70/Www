import * as THREE from 'three';
import { OutlineEffect } from 'three/addons/effects/OutlineEffect.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

/* =========================================================
   KAMPFJETS ÜBER DER STADT – 3D Toon-Shading Szene
   Zeit T in Sekunden, deterministisch: window.renderAt(T)
   ========================================================= */
const W = 1080, H = 1920;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.getElementById('stage').prepend(renderer.domElement);
const rt = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
const postMat = new THREE.ShaderMaterial({ uniforms: { tDiffuse: { value: rt.texture }, k: { value: 0.26 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float k; varying vec2 vUv;
  void main(){ vec2 a=vec2(0.5625,1.0); vec2 p=(vUv-0.5)*a; float rm=dot(0.5*a,0.5*a); float z=1.0/(1.0+k*rm);
    vec2 q=p*(1.0+k*dot(p,p))*z; vec2 uv=q/a+0.5; vec3 c=texture2D(tDiffuse,uv).rgb;
    float v=smoothstep(0.85,0.25,length(p)); c*=mix(0.82,1.0,v); gl_FragColor=vec4(c,1.0);
    #include <colorspace_fragment>
  }` });
postMat.userData.outlineParameters = { visible: false };
const postScene = new THREE.Scene(); postScene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), postMat));
const postCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);

const effect = new OutlineEffect(renderer, { defaultThickness: 0.0075, defaultColor: [0.04, 0.04, 0.045] });

const scene = new THREE.Scene();
scene.fog = new THREE.Fog(0xb9d2ea, 110, 520);
const camera = new THREE.PerspectiveCamera(60, W / H, 0.05, 4000);

// ---------- Helfer ----------
let seed = 7; const rnd = () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const pick = a => a[Math.floor(rnd() * a.length)];
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
const seg = (T, a, b) => ease((T - a) / (b - a));

const gm = new THREE.DataTexture(new Uint8Array([108, 108, 108, 255, 108, 108, 108, 255, 200, 200, 200, 255, 255, 255, 255, 255, 255, 255, 255, 255]), 5, 1);
gm.minFilter = gm.magFilter = THREE.NearestFilter; gm.needsUpdate = true;
const matCache = {};
function M(color, extra = {}, key = '') {
  const k = color + key + JSON.stringify(extra);
  if (!matCache[k]) matCache[k] = new THREE.MeshToonMaterial({ color, gradientMap: gm, ...extra });
  return matCache[k];
}
function mesh(geo, mat, parent, p = [0, 0, 0], r = [0, 0, 0], s = [1, 1, 1], shadow = true) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(...p); m.rotation.set(...r); m.scale.set(...s);
  m.castShadow = shadow; m.receiveShadow = true;
  parent.add(m); return m;
}
const BOX = new THREE.BoxGeometry(1, 1, 1);
const SPH = new THREE.SphereGeometry(1, 28, 20);
const CYL = new THREE.CylinderGeometry(1, 1, 1, 20);
const caps = (r, l) => new THREE.CapsuleGeometry(r, l, 6, 14);

// statische Geometrie zusammenführen (pro Farbe ein Mesh)
const merged = {};
function addBox(color, w, h, d, x, y, z, ry = 0) {
  const g = BOX.clone(); g.scale(w, h, d); if (ry) g.rotateY(ry); g.translate(x, y, z);
  (merged[color] ||= []).push(g);
}
function addGeo(color, g) { (merged[color] ||= []).push(g); }
function flushMerged() {
  for (const c in merged) {
    const geos = merged[c].map(g => g.index ? g.toNonIndexed() : g);
    for (const g of geos) { for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(k)) g.deleteAttribute(k); }
    const m = new THREE.Mesh(mergeGeometries(geos), M(c)); m.castShadow = true; m.receiveShadow = true; scene.add(m);
  }
}
function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

// ---------- Licht ----------
scene.add(new THREE.HemisphereLight(0xdfeeff, 0x8a7a66, 1.3));
const sun = new THREE.DirectionalLight(0xfff0d6, 3.3);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -40, right: 40, top: 40, bottom: -40, near: 1, far: 260 });
sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03;
scene.add(sun, sun.target);
const SUN_OFF = new THREE.Vector3(38, 85, -55);

// ---------- Himmel ----------
const skyMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: {},
  vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: 'varying vec3 vP; void main(){ float h=clamp(vP.y,0.,1.); vec3 top=vec3(0.22,0.50,0.90); vec3 hor=vec3(0.70,0.84,0.96); vec3 c=mix(hor,top,pow(h,0.6)); gl_FragColor=vec4(pow(c,vec3(2.2)),1.); }'
});
skyMat.userData.outlineParameters = { visible: false };
const sky = new THREE.Mesh(new THREE.SphereGeometry(3000, 32, 16), skyMat); scene.add(sky);

const cloudMat = new THREE.MeshToonMaterial({ color: 0xffffff, gradientMap: gm, fog: false, emissive: 0x9aa7b4, emissiveIntensity: 0.35 });
cloudMat.userData.outlineParameters = { thickness: 0.0025 };
function cloud(x, y, z, s) {
  const g = new THREE.Group(); g.position.set(x, y, z); g.scale.setScalar(s); scene.add(g);
  const n = 5 + Math.floor(rnd() * 4);
  for (let i = 0; i < n; i++) { const r = 8 + rnd() * 10; mesh(SPH, cloudMat, g, [(i - n / 2) * 11 + rnd() * 6, rnd() * 6 + (r > 13 ? 4 : 0), rnd() * 12 - 6], [0, 0, 0], [r * 1.3, r * 0.8, r], false); }
}
for (let i = 0; i < 22; i++) cloud(-900 + rnd() * 1800, 230 + rnd() * 160, -1400 + rnd() * 1900, 1 + rnd() * 1.4);

// ---------- Straße ----------
const Z0 = 140, Z1 = -420;
function strip(color, x0, x1, y, z0, z1, h = 0.02) { addBox(color, x1 - x0, h, z0 - z1, (x0 + x1) / 2, y, (z0 + z1) / 2); }
strip('#5c6064', -5, 5, 0, Z0, Z1, 0.04);                 // Fahrbahn
const CROSS = [[-31, -45], [-200, -214]];                  // Querstraßen (z-Bereiche)
for (const [a, b] of CROSS) strip('#5c6064', -120, 120, 0.001, a, b, 0.04);
function sidewalkSegs(cb) { let z = Z0; for (const [a, b] of CROSS) { cb(z, a); z = b; } cb(z, Z1); }
for (const s of [-1, 1]) sidewalkSegs((za, zb) => {
  addBox('#cdc6b8', 4.5, 0.18, za - zb, s * 7.25, 0.09, (za + zb) / 2);
  addBox('#a9a296', 0.25, 0.2, za - zb, s * 5.1, 0.1, (za + zb) / 2);
  for (let z = za - 1.5; z > zb; z -= 1.8) addBox('#bdb5a7', 4.4, 0.012, 0.05, s * 7.3, 0.185, z);
});
// Markierungen
for (let z = Z0; z > Z1; z -= 7) { if (CROSS.some(([a, b]) => z < a + 2 && z > b - 2)) continue; addBox('#f2f0ea', 0.18, 0.02, 3, 0, 0.03, z); }
for (const s of [-1, 1]) for (let z = Z0; z > Z1; z -= 6) { if (CROSS.some(([a, b]) => z < a + 1 && z > b - 1)) continue; addBox('#e8e5dc', 0.1, 0.02, 2.2, s * 2.9, 0.03, z); }
for (const [a, b] of CROSS) { for (let x = -4.4; x < 4.5; x += 1.1) addBox('#f4f2ec', 0.6, 0.02, 3.2, x, 0.035, a + 2.2); }

// ---------- Gebäude ----------
const WALL = ['#e6c98f', '#d9907a', '#9fc3c0', '#e8b8b0', '#f0e2c0', '#a9c48f', '#e0b070', '#b9a9d6', '#f2a96b', '#a8c6dc'];
const ROOF = ['#8f4a3a', '#a0553e', '#5d646b', '#6f4a3c'];
const SHOPS = [['BÄCKEREI', '#7a4a2a', '#e9c27a'], ['CAFÉ', '#2f4a3a', '#f0e8d0'], ['APOTHEKE', '#2f7a3f', '#ffffff'], ['KIOSK', '#1f3f7a', '#ffd84a'], ['MODE', '#222', '#f3f3f3'],
  ['BLUMEN', '#7a2f4f', '#ffe0ea'], ['DÖNER', '#a8322a', '#ffe9a8'], ['OPTIKER', '#344', '#bfe'], ['FRISEUR', '#523', '#fda'], ['BUCHHANDLUNG', '#3a2f22', '#f0d9a8'], ['SUPERMARKT', '#c0392b', '#fff'], ['ELEKTRO', '#1b4f72', '#fff']];
let shopI = 0;
function signTex(name, bg, fg) {
  return canvasTex(1024, 160, (x, w, h) => {
    x.fillStyle = bg; x.fillRect(0, 0, w, h); x.strokeStyle = '#111'; x.lineWidth = 10; x.strokeRect(5, 5, w - 10, h - 10);
    x.fillStyle = fg; x.font = 'bold 96px "DejaVu Sans"'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(name, w / 2, h / 2 + 4);
  });
}
function awningTex(c1) {
  return canvasTex(256, 64, (x, w, h) => { for (let i = 0; i < 16; i++) { x.fillStyle = i % 2 ? '#f6f1e6' : c1; x.fillRect(i * 16, 0, 16, h); } });
}
function roofPrism(color, w, d, h, x, y, z) {
  const sh = new THREE.Shape(); sh.moveTo(-w / 2, 0); sh.lineTo(w / 2, 0); sh.lineTo(0, h); sh.closePath();
  const g = new THREE.ExtrudeGeometry(sh, { depth: d, bevelEnabled: false }); g.translate(0, 0, -d / 2); g.translate(x, y, z);
  addGeo(color, g);
}
function building(s, zTop, w) {
  const depth = 13, xin = s * 9.5, xc = s * (9.5 + depth / 2);
  const floors = 4 + Math.floor(rnd() * 3), gH = 4.3, fH = 3.3, h = gH + fH * (floors - 1) + 0.5;
  const col = pick(WALL), trim = '#f3ede2', zc = zTop - w / 2;
  addBox(col, depth, h, w - 0.05, xc, h / 2, zc);
  addBox(trim, 0.35, 0.35, w, xin - s * 0.17, gH, zc);
  addBox(trim, 0.7, 0.55, w + 0.3, xin - s * 0.3, h - 0.25, zc);
  const rc = pick(ROOF);
  if (rnd() < 0.75) { roofPrism(rc, depth + 0.6, w, 4 + rnd() * 2, xc, h, zc); }
  else addBox('#8b8f93', depth, 0.6, w, xc, h + 0.3, zc);
  if (rnd() < 0.6) addBox('#7b5a4b', 0.8, 2.2, 0.8, xc + s * 2, h + 2.5, zc + (rnd() - 0.5) * w * 0.5);
  // Fenster
  const n = Math.max(2, Math.floor((w - 1) / 2.5)), sp = w / n;
  const glassA = '#3f5d76', glassB = '#5b7c93';
  for (let f = 1; f < floors; f++) {
    const y = gH + fH * (f - 1) + 1.75;
    for (let i = 0; i < n; i++) {
      const z = zTop - sp * (i + 0.5);
      addBox(trim, 0.14, 2.0, 1.3, xin - s * 0.07, y, z);
      addBox(rnd() < 0.5 ? glassA : glassB, 0.16, 1.72, 1.02, xin - s * 0.09, y, z);
      addBox(trim, 0.17, 1.72, 0.07, xin - s * 0.1, y, z);
      addBox(trim, 0.17, 0.07, 1.02, xin - s * 0.1, y + 0.25, z);
      addBox('#d8cfbf', 0.35, 0.12, 1.5, xin - s * 0.17, y - 1.03, z);
      if (f === 1 && rnd() < 0.25) { addBox('#3b3b3b', 0.9, 0.08, 1.7, xin - s * 0.45, y - 1.0, z); addBox('#2d2d2d', 0.04, 0.9, 1.7, xin - s * 0.88, y - 0.55, z); }
      if (rnd() < 0.3) { addBox('#5b6e4a', 0.4, 0.5, 1.4, xin - s * 0.25, y - 0.8, z); }
    }
  }
  // Laden im Erdgeschoss
  const [name, bg, fg] = SHOPS[shopI++ % SHOPS.length];
  addBox('#9fc4d4', 0.16, 2.6, w - 3.4, xin - s * 0.08, 1.75, zc + 0.7);
  addBox('#e8f3f6', 0.17, 2.4, 0.12, xin - s * 0.09, 1.75, zc + 0.7 - (w - 3.4) * 0.22);
  addBox('#3b2c22', 0.18, 2.5, 1.2, xin - s * 0.09, 1.25, zTop - w + 1.0);
  addBox(trim, 0.2, 0.15, w - 3.2, xin - s * 0.1, 0.45, zc + 0.7);
  // Schild
  const st = signTex(name, bg, fg), sm = new THREE.MeshToonMaterial({ color: 0xffffff, gradientMap: gm, map: st });
  const plain = M(bg);
  const mats = [plain, plain, plain, plain, plain, plain]; mats[s > 0 ? 1 : 0] = sm;
  const sign = mesh(BOX, mats, scene, [xin - s * 0.12, 3.75, zc], [0, 0, 0], [0.2, 0.75, Math.min(w - 2.5, 7.5)]);
  // Markise
  if (rnd() < 0.7) {
    const am = new THREE.MeshToonMaterial({ color: 0xffffff, gradientMap: gm, map: awningTex(pick(['#b03a2e', '#2e6b3f', '#1f4e79', '#c27c0e'])) });
    mesh(BOX, am, scene, [xin - s * 0.85, 3.2, zc + 0.6], [0, 0, s * 0.38], [1.8, 0.07, w - 3.0]);
  }
}
for (const s of [-1, 1]) {
  let z = Z0;
  while (z > Z1) {
    const w = 9 + Math.floor(rnd() * 6);
    const blocked = CROSS.some(([a, b]) => z - w < a + 1 && z > b - 1);
    if (blocked) { z -= 1.5; continue; }
    building(s, z, w); z -= w;
  }
}
// Kirchturm am Ende der Straße
addBox('#d9cdb4', 14, 34, 14, 0, 17, -470); addBox('#e8ddc6', 8, 18, 8, 0, 43, -470);
const spire = new THREE.ConeGeometry(6, 22, 8); spire.translate(0, 63, -470); addGeo('#4f6b5c', spire);
addBox('#2b2b2b', 0.2, 3, 3, 4.1, 44, -466); // Uhr-Rahmen angedeutet
addBox('#efe9d8', 120, 26, 10, 0, 13, -500);

// ---------- Stadtmöbel ----------
function lamp(x, z) {
  addGeo('#2f3b36', (() => { const g = CYL.clone(); g.scale(0.09, 6.2, 0.09); g.translate(x, 3.1, z); return g; })());
  addBox('#2f3b36', 1.4, 0.1, 0.1, x - Math.sign(x) * 0.7, 6.1, z, Math.PI / 2 * 0 + 0);
  addBox('#2f3b36', 0.7, 0.35, 0.45, x - Math.sign(x) * 1.35, 5.95, z);
  addBox('#fff4c9', 0.55, 0.08, 0.35, x - Math.sign(x) * 1.35, 5.75, z);
}
function tree(x, z, s = 1) {
  const g = new THREE.Group(); g.position.set(x, 0.18, z); g.scale.setScalar(s); scene.add(g);
  mesh(new THREE.CylinderGeometry(0.14, 0.22, 3.6, 10), M('#6e5038'), g, [0, 1.8, 0]);
  mesh(new THREE.CylinderGeometry(0.06, 0.09, 1.5, 8), M('#6e5038'), g, [0.35, 3.3, 0], [0, 0, -0.6]);
  const greens = ['#6fae4a', '#5c9a3e', '#82c05a'];
  for (const [dx, dy, dz, r] of [[0, 4.6, 0, 1.5], [-0.9, 4.1, 0.3, 1.1], [0.9, 4.2, -0.2, 1.15], [0.2, 5.4, 0.2, 1.05], [-0.3, 4.4, -0.9, 1.0], [0.4, 4.0, 0.9, 1.0]])
    mesh(SPH, M(pick(greens)), g, [dx, dy, dz], [0, 0, 0], [r, r * 0.9, r]);
  addBox('#6b5a48', 1.3, 0.05, 1.3, x, 0.19, z);
}
function trafficLight(x, z, face) {
  const g = new THREE.Group(); g.position.set(x, 0.18, z); g.rotation.y = face; scene.add(g);
  mesh(CYL, M('#3a3d40'), g, [0, 1.8, 0], [0, 0, 0], [0.08, 3.6, 0.08]);
  mesh(BOX, M('#1d1f21'), g, [0, 3.6, 0.1], [0, 0, 0], [0.42, 1.15, 0.3]);
  const lit = [new THREE.MeshBasicMaterial({ color: 0xff3b2f }), M('#4a4a2a'), M('#1f3b25')];
  lit[0].userData.outlineParameters = { thickness: 0.003 };
  [0.36, 0, -0.36].forEach((y, i) => mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.06, 16), lit[i], g, [0, 3.6 + y, 0.27], [Math.PI / 2, 0, 0], [1, 1, 1], false));
  mesh(BOX, M('#f2c230'), g, [0, 1.1, 0.1], [0, 0, 0], [0.18, 0.25, 0.14]);
}
function sign(x, z, face, kind) {
  const g = new THREE.Group(); g.position.set(x, 0.18, z); g.rotation.y = face; scene.add(g);
  mesh(CYL, M('#8d9296'), g, [0, 1.3, 0], [0, 0, 0], [0.04, 2.6, 0.04]);
  const tex = canvasTex(256, 256, (c) => {
    c.clearRect(0, 0, 256, 256);
    if (kind === '30') { c.fillStyle = '#fff'; c.beginPath(); c.arc(128, 128, 120, 0, 7); c.fill(); c.lineWidth = 30; c.strokeStyle = '#d62b20'; c.beginPath(); c.arc(128, 128, 104, 0, 7); c.stroke(); c.fillStyle = '#111'; c.font = 'bold 110px "DejaVu Sans"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('30', 128, 134); }
    else if (kind === 'P') { c.fillStyle = '#1d5fb0'; c.fillRect(8, 8, 240, 240); c.fillStyle = '#fff'; c.font = 'bold 190px "DejaVu Sans"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('P', 128, 138); }
    else { c.fillStyle = '#1d5fb0'; c.beginPath(); c.arc(128, 128, 122, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(70, 150); c.lineTo(150, 150); c.lineTo(150, 185); c.lineTo(200, 128); c.lineTo(150, 72); c.lineTo(150, 106); c.lineTo(70, 106); c.fill(); }
  });
  const mt = new THREE.MeshBasicMaterial({ map: tex, transparent: true, side: THREE.DoubleSide }); mt.userData.outlineParameters = { visible: false };
  mesh(new THREE.PlaneGeometry(0.75, 0.75), mt, g, [0, 2.55, 0.05], [0, 0, 0], [1, 1, 1], false);
  mesh(kind === 'P' ? BOX : CYL, M('#7d8286'), g, [0, 2.55, 0.01], kind === 'P' ? [0, 0, 0] : [Math.PI / 2, 0, 0], kind === 'P' ? [0.76, 0.76, 0.03] : [0.38, 0.03, 0.38]);
}
function bin(x, z) { const g = new THREE.Group(); g.position.set(x, 0.18, z); scene.add(g); mesh(new THREE.CylinderGeometry(0.28, 0.24, 0.9, 16), M('#2f5d3a'), g, [0, 0.45, 0]); }
function bench(x, z, s) { addBox('#7a5232', 0.5, 0.08, 1.8, x, 0.65, z); addBox('#7a5232', 0.08, 0.45, 1.8, x + s * 0.25, 0.95, z); addBox('#333', 0.4, 0.5, 0.08, x, 0.4, z - 0.8); addBox('#333', 0.4, 0.5, 0.08, x, 0.4, z + 0.8); }

for (const s of [-1, 1]) {
  for (let z = 120; z > Z1; z -= 24) { if (CROSS.some(([a, b]) => z < a + 3 && z > b - 3)) continue; if (s > 0 && z > -16 && z < 10) continue; lamp(s * 5.45, z + (s > 0 ? 0 : 12)); }
  for (let z = 112; z > Z1; z -= 12) { if (CROSS.some(([a, b]) => z < a + 4 && z > b - 4)) continue; if (s > 0 && z + 6 > -16 && z + 6 < 10) continue; tree(s * 5.45, z + (s > 0 ? 6 : -4), 0.95 + rnd() * 0.25); }
}
for (const [a, b] of CROSS) { trafficLight(5.5, a + 0.8, Math.PI); trafficLight(-5.5, b - 0.8, 0); trafficLight(-5.5, a + 0.8, Math.PI); trafficLight(5.5, b - 0.8, 0); }
sign(5.4, -22, Math.PI, '30'); sign(-5.4, -60, 0, 'P'); sign(5.4, 30, Math.PI, 'P'); sign(-5.4, -14, 0, 'arrow'); sign(5.4, -52, Math.PI, 'arrow');
bin(5.6, -16.5); bin(-5.6, -3); bin(5.6, 18); bench(9.0, -26, 1); bench(-9.0, -12, -1);

// ---------- Autos ----------
const CAR_COL = ['#c0392b', '#2e86c1', '#f4f6f6', '#1c2833', '#f1c40f', '#7f8c8d', '#27ae60', '#a04000', '#5d6d7e', '#e8e3d9'];
function car(x, z, rotY, color) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; scene.add(g);
  const body = M(color);
  mesh(new THREE.CapsuleGeometry(0.42, 3.2, 4, 12), body, g, [0, 0.62, 0], [Math.PI / 2, 0, 0], [2.05, 1, 0.95]);
  mesh(BOX, body, g, [0, 0.62, 0], [0, 0, 0], [1.78, 0.62, 3.9]);
  mesh(BOX, M('#2d3e4c'), g, [0, 1.18, -0.25], [0, 0, 0], [1.6, 0.58, 2.1]);
  mesh(BOX, body, g, [0, 1.49, -0.3], [0, 0, 0], [1.56, 0.07, 1.8]);
  for (const sx of [-1, 1]) for (const sz of [-1.3, 1.35]) {
    mesh(CYL, M('#1b1b1b'), g, [sx * 0.86, 0.36, sz], [0, 0, Math.PI / 2], [0.36, 0.26, 0.36]);
    mesh(CYL, M('#b9bcbf'), g, [sx * 0.995, 0.36, sz], [0, 0, Math.PI / 2], [0.18, 0.02, 0.18], false);
  }
  for (const sx of [-0.6, 0.6]) { mesh(BOX, M('#fffbe6'), g, [sx, 0.78, 2.02], [0, 0, 0], [0.38, 0.16, 0.06], false); mesh(BOX, M('#b8261d'), g, [sx, 0.8, -2.02], [0, 0, 0], [0.38, 0.14, 0.06], false); }
  mesh(BOX, M('#f5f5f0'), g, [0, 0.45, 2.06], [0, 0, 0], [0.5, 0.12, 0.03], false);
  return g;
}
for (const s of [-1, 1]) for (let z = 100; z > -330; z -= 6.5 + rnd() * 6) {
  if (CROSS.some(([a, b]) => z < a + 6 && z > b - 6)) continue;
  if (rnd() < 0.22) continue;
  car(s * 3.95, z, s > 0 ? Math.PI : 0, pick(CAR_COL));
}
const movingCar = car(-2.2, -70, 0, '#2e86c1');
const movingCar2 = car(2.0, 60, Math.PI, '#f4f6f6');

flushMerged();
