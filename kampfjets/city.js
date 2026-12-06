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

const effect = new OutlineEffect(renderer, { defaultThickness: 0.0058, defaultColor: [0.04, 0.04, 0.045] });

const scene = new THREE.Scene();
scene.fog = new THREE.Fog(0xd0d9dc, 80, 480);
const camera = new THREE.PerspectiveCamera(60, W / H, 0.05, 4000);

// ---------- Helfer ----------
let seed = 7; const rnd = () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const pick = a => a[Math.floor(rnd() * a.length)];
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
const seg = (T, a, b) => ease((T - a) / (b - a));

const gm = new THREE.DataTexture(new Uint8Array([118, 118, 118, 255, 150, 150, 150, 255, 196, 196, 196, 255, 236, 236, 236, 255, 255, 255, 255, 255]), 5, 1);
gm.minFilter = gm.magFilter = THREE.LinearFilter; gm.needsUpdate = true;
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
scene.add(new THREE.HemisphereLight(0xe6f1ff, 0x8d7f6c, 1.55));
const sun = new THREE.DirectionalLight(0xfff1dc, 2.7);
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
  fragmentShader: 'varying vec3 vP; void main(){ float h=clamp(vP.y,0.,1.); vec3 top=vec3(0.47,0.64,0.80); vec3 hor=vec3(0.83,0.88,0.89); vec3 c=mix(hor,top,pow(h,0.6)); gl_FragColor=vec4(pow(c,vec3(2.2)),1.); }'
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
const WALL = ['#d8ccb0', '#c9a596', '#b5c0bd', '#d6c3bd', '#e3dccb', '#a9b39c', '#cdbb9d', '#bdb4c2', '#d4b48e', '#c5cbcd'];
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
  const greens = ['#8ea56a', '#7f9a5e', '#9bb377'];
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
  for (let z = 112; z > Z1; z -= 24) { if (CROSS.some(([a, b]) => z < a + 4 && z > b - 4)) continue; if (s > 0 && z + 6 > -16 && z + 6 < 10) continue; tree(s * 5.9, z + (s > 0 ? 6 : -4), 0.95 + rnd() * 0.25); }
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

// ---------- Figuren ----------
function person(o) {
  const P = {};
  const root = new THREE.Group(); scene.add(root); P.root = root;
  const hips = new THREE.Group(); hips.position.y = 0.88; root.add(hips); P.hips = hips;
  const pants = M(o.pants), top = M(o.top), skin = M(o.skin), shoe = M(o.shoe || '#f4f4f2');
  mesh(caps(0.16, 0.1), pants, hips, [0, 0, 0], [0, 0, Math.PI / 2], [1, 1.05, 0.85]);
  const legs = [];
  for (const sx of [-1, 1]) {
    const th = new THREE.Group(); th.position.set(sx * 0.095, -0.02, 0); hips.add(th);
    mesh(caps(0.085, 0.27), pants, th, [0, -0.2, 0]);
    const kn = new THREE.Group(); kn.position.y = -0.42; th.add(kn);
    mesh(caps(0.075, 0.28), pants, kn, [0, -0.19, 0]);
    const ft = new THREE.Group(); ft.position.y = -0.4; kn.add(ft);
    mesh(new THREE.CapsuleGeometry(0.06, 0.16, 4, 10), shoe, ft, [0, -0.005, 0.06], [Math.PI / 2, 0, 0], [1.25, 1, 0.9]);
    mesh(BOX, M('#3a3a3a'), ft, [0, -0.06, 0.06], [0, 0, 0], [0.15, 0.03, 0.3], false);
    legs.push({ th, kn, ft });
  }
  P.legs = legs;
  const chest = new THREE.Group(); chest.position.y = 0.04; hips.add(chest); P.chest = chest;
  mesh(caps(0.19, 0.3), top, chest, [0, 0.31, 0], [0, 0, 0], [1.32, 1, 0.82]);
  mesh(BOX, M('#1a1a1a'), chest, [0, 0.33, 0.158], [0, 0, 0], [0.018, 0.48, 0.01], false);
  mesh(new THREE.TorusGeometry(0.115, 0.05, 10, 22), top, chest, [0, 0.64, -0.03], [Math.PI / 2 - 0.35, 0, 0], [1.2, 1.25, 1]);
  mesh(SPH, top, chest, [0, 0.66, -0.17], [0.5, 0, 0], [0.17, 0.12, 0.07]);
  mesh(CYL, M(o.shirt || '#efe9dc'), chest, [0, 0.62, 0.02], [0, 0, 0], [0.085, 0.04, 0.08], false);
  if (o.backpack) {
    mesh(new THREE.CapsuleGeometry(0.15, 0.2, 4, 10), M('#1c1c1f'), chest, [0, 0.33, -0.22], [0, 0, 0], [1.25, 1, 0.6]);
    mesh(BOX, M('#2a2a2e'), chest, [0, 0.24, -0.3], [0, 0, 0], [0.24, 0.16, 0.06]);
    for (const sx of [-1, 1]) mesh(BOX, M('#1c1c1f'), chest, [sx * 0.12, 0.38, 0.155], [0.08, 0, 0], [0.045, 0.42, 0.02], false);
  }
  // Arme
  const arms = [];
  for (const sx of [-1, 1]) {
    const sh = new THREE.Group(); sh.position.set(sx * 0.27, 0.55, 0); chest.add(sh);
    mesh(caps(0.062, 0.2), top, sh, [0, -0.15, 0]);
    const el = new THREE.Group(); el.position.y = -0.3; sh.add(el);
    mesh(caps(0.056, 0.18), top, el, [0, -0.13, 0]);
    mesh(SPH, skin, el, [0, -0.3, 0.005], [0, 0, 0], [0.058, 0.07, 0.05]);
    arms.push({ sh, el });
  }
  P.arms = arms;
  // Hals + Kopf
  mesh(CYL, skin, chest, [0, 0.73, 0], [0, 0, 0], [0.045, 0.24, 0.045]);
  const head = new THREE.Group(); head.position.y = 0.81; chest.add(head); P.head = head;
  const hc = new THREE.Group(); hc.position.y = 0.2; head.add(hc); P.hc = hc;
  mesh(SPH, skin, hc, [0, 0, 0], [0, 0, 0], [0.15, 0.235, 0.16]);
  for (const sx of [-1, 1]) mesh(SPH, skin, hc, [sx * 0.153, 0.0, -0.01], [0, 0, 0], [0.026, 0.048, 0.034]);
  mesh(new THREE.CapsuleGeometry(0.013, 0.05, 4, 8), M(o.nose || o.skin), hc, [0, -0.035, 0.165], [0.35, 0, 0]);
  const eyes = [], pupils = [];
  for (const sx of [-1, 1]) {
    const e = new THREE.Group(); e.position.set(sx * 0.068, 0.06, 0.12); hc.add(e);
    mesh(SPH, M('#fbfaf3'), e, [0, 0, 0], [0, 0, 0], [0.064, 0.068, 0.045], false);
    const p = new THREE.Group(); e.add(p);
    mesh(SPH, M('#2b1a10'), p, [0, 0, 0.032], [0, 0, 0], [0.025, 0.028, 0.016], false);
    mesh(SPH, new THREE.MeshBasicMaterial({ color: 0xffffff }), p, [-0.009, 0.012, 0.042], [0, 0, 0], [0.007, 0.007, 0.004], false).material.userData.outlineParameters = { visible: false };
    eyes.push(e); pupils.push(p);
  }
  P.eyes = eyes; P.pupils = pupils;
  const brows = [];
  for (const sx of [-1, 1]) brows.push(mesh(BOX, M(o.brow || o.hair), hc, [sx * 0.07, 0.15, 0.13], [0, 0, 0], [0.07, 0.013, 0.012], false));
  P.brows = brows;
  P.mouth = mesh(SPH, M('#3a1812'), hc, [0, -0.115, 0.138], [0, 0, 0], [0.03, 0.012, 0.02], false);
  // Haare
  const hm = M(o.hair);
  if (o.hairStyle === 'quiff') {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.35), hm, hc, [0, 0.015, -0.012], [-0.22, 0, 0], [0.168, 0.228, 0.178]);
    mesh(new THREE.CapsuleGeometry(0.07, 0.16, 4, 12), hm, hc, [0, 0.185, 0.07], [0, 0, Math.PI / 2], [1, 1.3, 0.85]);
  } else if (o.hairStyle === 'buzz') {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.25), hm, hc, [0, 0.01, -0.005], [-0.3, 0, 0], [0.162, 0.222, 0.172]);
  } else if (o.hairStyle === 'long') {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.4), hm, hc, [0, 0.01, -0.01], [-0.2, 0, 0], [0.17, 0.228, 0.18]);
    mesh(BOX, hm, hc, [0, -0.13, -0.1], [0.1, 0, 0], [0.3, 0.34, 0.1]);
  } else if (o.hairStyle === 'cap') {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.3), hm, hc, [0, 0.03, 0], [-0.15, 0, 0], [0.17, 0.23, 0.18]);
    mesh(CYL, hm, hc, [0, 0.12, 0.17], [0.15, 0, 0], [0.12, 0.012, 0.09]);
  } else {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.1), hm, hc, [0, 0.03, -0.02], [-0.35, 0, 0], [0.162, 0.22, 0.172]);
  }
  if (o.beard) mesh(SPH, M(o.hair), hc, [0, -0.13, 0.06], [0, 0, 0], [0.12, 0.08, 0.11]);
  return P;
}

// Posen-Helfer
function pose(P, st) {
  const { x, z, ry = 0, phase = 0, amp = 0, headY = 0, headX = 0, headZ = 0, lookX = 0, lookY = 0, blink = 0, mouth = 0, eyeS = 1, brow = 0, lean = 0, armsUp = 0, point = 0 } = st;
  P.root.position.set(x, 0.18, z); P.root.rotation.y = ry;
  const s = Math.sin(phase), c = Math.cos(phase);
  P.hips.position.y = 0.88 + Math.abs(c) * 0.035 * amp - 0.01 * amp;
  P.hips.rotation.y = s * 0.08 * amp;
  P.chest.rotation.y = -s * 0.12 * amp; P.chest.rotation.x = 0.06 * amp + lean;
  P.legs.forEach((L, i) => {
    const ph = phase + i * Math.PI, ss = Math.sin(ph);
    L.th.rotation.x = -ss * 0.5 * amp;
    L.kn.rotation.x = Math.max(0, Math.cos(ph + 0.4)) * 0.95 * amp;
    L.ft.rotation.x = -0.15 * amp * Math.sin(ph + 1.0);
  });
  P.arms.forEach((A, i) => {
    const ph = phase + i * Math.PI;
    A.sh.rotation.x = Math.sin(ph) * 0.42 * amp;
    A.sh.rotation.z = (i ? 1 : -1) * 0.07;
    A.el.rotation.x = -0.25 - 0.25 * amp;
    if (armsUp > 0) { // Hände an den Kopf
      A.sh.rotation.x = lerp(A.sh.rotation.x, -2.3, armsUp); A.sh.rotation.z = lerp(A.sh.rotation.z, (i ? 1 : -1) * 0.55, armsUp);
      A.el.rotation.x = lerp(A.el.rotation.x, -1.9, armsUp);
    }
    if (point > 0 && i === 1) { A.sh.rotation.x = lerp(A.sh.rotation.x, -2.55, point); A.sh.rotation.z = lerp(A.sh.rotation.z, 0.15, point); A.el.rotation.x = lerp(A.el.rotation.x, -0.1, point); }
  });
  P.head.rotation.set(headX, headY, headZ);
  const bl = blink ? 0.08 : 1;
  P.eyes.forEach(e => e.scale.set(eyeS, eyeS * bl, eyeS));
  P.pupils.forEach(p => p.position.set(clamp(lookX, -1, 1) * 0.022, clamp(lookY, -1, 1) * 0.022, 0));
  P.brows.forEach((b, i) => { b.position.y = 0.15 + brow * 0.025; b.rotation.z = (i ? -1 : 1) * brow * 0.18; });
  P.mouth.scale.set(0.022 + mouth * 0.008, 0.012 + mouth * 0.032, 0.02);
}
const blinkAt = (T, off) => ((T + off) % 3.3) < 0.1;

const TOM = person({ skin: '#e8b693', hair: '#5b3920', top: '#1f2023', pants: '#7f8388', shirt: '#d9d9d9', hairStyle: 'quiff', backpack: true, nose: '#d9a07c' });
const FRD = person({ skin: '#9a6440', hair: '#17110d', top: '#3f6b3a', pants: '#1d1e21', shirt: '#eeeeee', hairStyle: 'buzz', nose: '#86522f' });

// Passanten
const PEDS = [
  { o: { skin: '#f0c8a8', hair: '#c97a3a', top: '#b03a48', pants: '#2c3e66', hairStyle: 'long' }, x: 8.2, z: -30, dir: 1, v: 1.1, look: 6.9, ph: 0.3 },
  { o: { skin: '#c58c63', hair: '#222', top: '#e0c06a', pants: '#3b3b3b', hairStyle: 'cap' }, x: 6.2, z: -42, dir: 1, v: 1.3, look: 7.3, ph: 1.1, point: 9.6 },
  { o: { skin: '#f2d0b5', hair: '#9a9a9a', top: '#5a4a6e', pants: '#555', hairStyle: 'short', beard: true }, x: -7.2, z: -18, dir: -1, v: 0.9, look: 6.8, ph: 2.0 },
  { o: { skin: '#7a4a2c', hair: '#111', top: '#d35400', pants: '#2b2b2b', hairStyle: 'buzz' }, x: -6.4, z: -40, dir: 1, v: 1.2, look: 7.0, ph: 0.8, point: 10.2 },
  { o: { skin: '#e9be9c', hair: '#3a2a1a', top: '#2e86c1', pants: '#dcd6c8', hairStyle: 'long' }, x: -8.0, z: 4, dir: -1, v: 1.0, look: 7.6, ph: 1.7 },
  { o: { skin: '#d6a47e', hair: '#6b4a2a', top: '#7d8c3c', pants: '#3a3a44', hairStyle: 'short' }, x: 8.6, z: -60, dir: 1, v: 1.2, look: 7.1, ph: 2.6 },
  { o: { skin: '#f3d3bd', hair: '#e2c26c', top: '#e6e6e6', pants: '#46597a', hairStyle: 'long' }, x: 7.0, z: 14, dir: -1, v: 1.15, look: 7.4, ph: 0.5 },
  { o: { skin: '#a86f48', hair: '#2a1d14', top: '#8e2b2b', pants: '#262626', hairStyle: 'cap' }, x: -7.6, z: -55, dir: 1, v: 1.05, look: 7.2, ph: 1.9 },
].map(p => ({ ...p, P: person(p.o) }));

// ---------- Kampfjets ----------
function starTex() {
  return canvasTex(256, 256, (c) => {
    const star = (r, col) => { c.fillStyle = col; c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.42 : r; c.lineTo(128 + Math.cos(a) * rr, 134 + Math.sin(a) * rr); } c.closePath(); c.fill(); };
    star(124, '#c4161c'); star(108, '#ffffff'); star(92, '#c4161c');
  });
}
const STAR = starTex();
const starMat = new THREE.MeshBasicMaterial({ map: STAR, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, fog: false, side: THREE.DoubleSide });
starMat.userData.outlineParameters = { visible: false };
const numTex = canvasTex(256, 128, (c) => { c.font = 'bold 100px "DejaVu Sans"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineWidth = 10; c.strokeStyle = '#fff'; c.strokeText('27', 128, 68); c.fillStyle = '#c4161c'; c.fillText('27', 128, 68); });
const numMat = new THREE.MeshBasicMaterial({ map: numTex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, fog: false, side: THREE.DoubleSide });
numMat.userData.outlineParameters = { visible: false };

function J(c) { const m = new THREE.MeshToonMaterial({ color: c, gradientMap: gm, fog: false }); m.userData.outlineParameters = { thickness: 0.0035 }; return m; }
function flat(points, depth, color, parent, pos, rot) {
  const sh = new THREE.Shape(points.map(p => new THREE.Vector2(...p)));
  const g = new THREE.ExtrudeGeometry(sh, { depth, bevelEnabled: true, bevelSize: 0.05, bevelThickness: 0.05, bevelSegments: 1 });
  return mesh(g, J(color), parent, pos, rot, [1, 1, 1], false);
}
function jet() {
  const g = new THREE.Group(); scene.add(g);
  const body = '#7f8f9c', dark = '#5f6f7d', light = '#c9d0d6';
  const prof = [[0.01, -9.6], [0.75, -9.5], [1.0, -8.2], [1.2, -4], [1.25, 0], [1.15, 3], [0.95, 5.2], [0.62, 7.3], [0.3, 8.9], [0.02, 9.9]].map(([r, y]) => new THREE.Vector2(r, y));
  const fus = mesh(new THREE.LatheGeometry(prof, 24), J(body), g, [0, 0, 0], [Math.PI / 2, 0, 0], [1.35, 1, 0.78], false);
  mesh(new THREE.ConeGeometry(0.5, 2.0, 20), J(light), g, [0, 0, 9.6], [Math.PI / 2, 0, 0], [1.1, 1, 0.8], false);
  mesh(SPH, J('#23384a'), g, [0, 0.82, 4.6], [0, 0, 0], [0.52, 0.48, 2.1], false);
  mesh(BOX, J('#4b5a66'), g, [0, 0.95, 3.4], [0.0, 0, 0], [0.12, 0.25, 0.3], false);
  for (const sx of [-1, 1]) {
    mesh(BOX, J(dark), g, [sx * 1.55, -0.35, 0.5], [0, 0, 0], [0.9, 1.0, 5.2], false);
    mesh(CYL, J('#3a3f44'), g, [sx * 0.78, 0, -9.7], [Math.PI / 2, 0, 0], [0.62, 1.0, 0.62], false);
    const glow = new THREE.MeshBasicMaterial({ color: 0xffa040, fog: false }); glow.userData.outlineParameters = { visible: false };
    mesh(CYL, glow, g, [sx * 0.78, 0, -10.22], [Math.PI / 2, 0, 0], [0.42, 0.05, 0.42], false);
    // Flügel (Pfeil/Trapez)
    const wpts = [[1.2, 4.5], [7.2, -3.6], [7.2, -5.2], [1.2, -6.8]].map(([x, z]) => [sx * x, z]);
    flat(wpts, 0.22, body, g, [0, -0.05, 0], [Math.PI / 2, 0, 0]);
    // Höhenleitwerk
    flat([[1.2, -7.2], [4.6, -9.6], [4.6, -10.4], [1.2, -10.3]].map(([x, z]) => [sx * x, z]), 0.16, dark, g, [0, -0.1, 0], [Math.PI / 2, 0, 0]);
    // Seitenleitwerke (doppelt, nach außen geneigt)
    const fin = new THREE.Group(); fin.position.set(sx * 1.45, 0.5, 0); fin.rotation.z = -sx * 0.28; g.add(fin);
    flat([[-5.8, 0], [-8.6, 4.4], [-9.8, 4.4], [-9.9, 0]], 0.16, dark, fin, [0.08, 0, 0], [0, -Math.PI / 2, 0]);
    // Hoheitszeichen: Seitenleitwerk außen, Flügel oben & unten
    mesh(new THREE.PlaneGeometry(1.5, 1.5), starMat, fin, [sx * 0.03 + (sx > 0 ? 0.0 : 0.0), 2.5, -8.5], [0, Math.PI / 2, 0], [1, 1, 1], false).position.x = sx > 0 ? 0.04 : -0.2;
    mesh(new THREE.PlaneGeometry(2.0, 2.0), starMat, g, [sx * 4.6, 0.12, -3.2], [-Math.PI / 2, 0, 0], [1, 1, 1], false);
    mesh(new THREE.PlaneGeometry(2.0, 2.0), starMat, g, [sx * 4.6, -0.33, -3.2], [Math.PI / 2, 0, 0], [1, 1, 1], false);
    mesh(new THREE.PlaneGeometry(1.3, 0.65), numMat, g, [sx * 2.02, -0.3, 1.5], [0, sx * Math.PI / 2, 0], [1, 1, 1], false);
    // Raketen unter den Flügeln
    mesh(caps(0.14, 2.6), J('#d7dadc'), g, [sx * 4.2, -0.45, -1.5], [Math.PI / 2, 0, 0], [1, 1, 1], false);
  }
  return g;
}
const JETS = [jet(), jet(), jet()];
const FORM = [[0, 0, 0], [-16, -1.5, -13], [16, 1.0, -15]];
const TC = 11.0, VJ = 125;
function jetState(T, i) {
  const dt = T - TC;
  const climb = Math.max(0, dt - 0.3);
  const base = new THREE.Vector3(-12 + dt * 0.8, 82 + climb * climb * 1.3, -7.3 - VJ * dt);
  const f = FORM[i];
  return base.add(new THREE.Vector3(f[0], f[1], -f[2]));
}
function updateJets(T) {
  JETS.forEach((j, i) => {
    const p = jetState(T, i), p2 = jetState(T + 0.05, i);
    j.position.copy(p); j.lookAt(p2); j.rotateZ(Math.sin(T * 1.3 + i) * 0.04 + 0);
  });
}

// ---------- Drehbuch ----------
// Hook (Jets) -> Vorstellung -> Dialog -> Dröhnen -> Jets -> Schock -> Stille -> Pointe
const ROAR = 8.6, TSTOP = 8.95, FSTOP = 9.25, TURN = 18.95, END = 19.85;
const SUBS = [ // [start, ende, text, art]  n = Erzähler (weiß), T/F = Dialog (gelb)
  [0.05, 1.3, 'Dienstag. 14:32 Uhr.', 'n'],
  [1.4, 3.1, 'Tom. Hat heute nichts vor.', 'n'],
  [3.2, 4.9, 'Murat. Auch nicht.', 'n'],
  [5.0, 6.8, 'Bruder, was machen wir heute noch?', 'T'],
  [6.9, 8.5, 'Keine Ahnung. Bisschen laufen?', 'F'],
  [9.3, 10.4, 'Hast du das gehört?!', 'T'],
  [13.25, 14.95, 'BRO! DAS SIND RUSSISCHE KAMPFJETS!', 'T'],
  [15.05, 16.55, 'WAS ZUM TEUFEL GEHT HIER AB?!', 'F'],
  [17.55, 18.45, '…lass nach Hause gehen.', 'F'],
  [18.5, 19.2, 'Ja.', 'T'],
];
window.SUBS = SUBS;
function mouthOf(who, T) {
  for (const [a, b, txt, k] of SUBS) if (k === who && T > a + 0.04 && T < b - 0.12) {
    const loud = txt === txt.toUpperCase() ? 1 : 0;
    const u = T - a, gap = Math.sin(u * 2.7) > -0.8 ? 1 : 0.15;
    return clamp((0.3 + 0.35 * loud) + 0.5 * Math.abs(Math.sin(u * 13.5)) * gap, 0, 1);
  }
  return 0;
}

// ---------- Bewegung ----------
function walkDist(T, stop, v = 1.25) { const a = stop - 0.45; if (T < a) return v * T; if (T < stop) { const u = T - a; return v * (a + u - u * u / (2 * 0.45)); } return v * (a + 0.225); }
function speedF(T, stop) { return clamp((stop - T) / 0.45, 0, 1); }
function walkOn(T, start, v = 1.2) { const u = T - start; if (u <= 0) return 0; if (u < 0.4) return v * u * u / 0.8; return v * (0.2 + (u - 0.4)); }
const TOMX = 6.45, FRDX = 7.55;
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));

function boysState(T) {
  const out = {};
  for (const who of ['T', 'F']) {
    const stop = who === 'T' ? TSTOP : FSTOP;
    const d1 = walkDist(T, stop), d2 = walkOn(T, TURN + 0.3);
    out[who] = { z: -d1 + d2, d1, d2, amp: Math.max(speedF(T, stop), clamp((T - TURN - 0.3) / 0.4, 0, 1)) };
  }
  return out;
}
function animateBoys(T) {
  const S = boysState(T), zT = S.T.z, zF = S.F.z;
  // ---- Tom ----
  let t = { ry: Math.PI, hY: 0, hX: 0, hZ: 0, lX: 0, lY: 0, eye: 1, brow: 0, lean: 0, arms: 0 };
  let f = { ry: Math.PI, hY: 0, hX: 0, hZ: 0, lX: 0, lY: 0, eye: 1, brow: 0, lean: 0, arms: 0 };
  // Vorstellung: trockener Seitenblick in die Kamera
  if (T > 1.3 && T < 3.1) { t.lX = -0.9 * seg(T, 1.9, 2.2); t.hY = -0.15 * seg(T, 1.9, 2.3); }
  if (T > 3.1 && T < 4.9) { f.lX = 0.9 * seg(T, 3.6, 3.9); f.hY = 0.15 * seg(T, 3.6, 4.0); }
  // Dialog im Gehen
  t.hY += -0.6 * (seg(T, 4.9, 5.25) - seg(T, 6.7, 7.1)); if (T > 4.9 && T < 7.1) t.lX = 0.6;
  f.hY += 0.5 * (seg(T, 6.8, 7.15) - seg(T, 8.4, 8.8)); if (T > 6.8 && T < 8.8) f.lX = -0.6;
  // Dröhnen
  if (T > ROAR) {
    t.brow = 0.7; t.hY = Math.sin((T - ROAR) * 3.4) * 0.35 * (1 - seg(T, 9.1, 9.3)) - 0.55 * (seg(T, 9.2, 9.4) - seg(T, 10.2, 10.5)); t.lX = t.hY < -0.2 ? 0.7 : 0;
    const u = seg(T, FSTOP, FSTOP + 0.5); f.hX = -0.8 * u; f.hZ = 0.18 * u; f.lY = u; f.brow = 0.8 * u; f.lean = -0.1 * u;
  }
  if (T > 10.2) { const u = seg(T, 10.2, 10.6); t.hX = -0.8 * u; t.lY = u; t.eye = 1 + 0.2 * u; t.brow = 1; t.lean = -0.08 * u; f.eye = 1.2; f.brow = 1; }
  if (T > 10.6 && T < 13.3) {
    const jp = jetState(T, 0); const yaw = Math.atan2(jp.x - TOMX, jp.z - zT);
    t.hY = clamp(wrap(yaw - Math.PI) * 0.6, -0.9, 0.9); f.hY = clamp(wrap(yaw - Math.PI) * 0.5, -0.9, 0.9); f.hZ = 0.05;
  }
  // Schock: Tom dreht sich zu Murat
  if (T > 13.0) {
    const u = seg(T, 13.0, 13.35);
    t.ry = Math.PI - 0.6 * u; t.hY = lerp(t.hY, -0.45, u); t.hX = lerp(t.hX, 0.02, u); t.lY = lerp(t.lY, 0, u); t.lX = 0.5 * u; t.eye = 1.3; t.brow = 1.2; t.lean = 0;
  }
  if (T > 14.85) {
    const u = seg(T, 14.85, 15.15);
    f.ry = Math.PI + 0.5 * u; f.hX = lerp(f.hX, 0.04, u); f.hY = lerp(f.hY, 0.35, u); f.hZ = lerp(f.hZ, 0, u); f.lY = lerp(f.lY, 0, u); f.lX = -0.5 * u; f.eye = 1.3; f.lean = lerp(f.lean, 0, u);
    f.arms = seg(T, 15.0, 15.35) - seg(T, 16.6, 17.1);
  }
  // Stille: beide schauen sich an, Augen zurück auf normal
  if (T > 16.6) {
    const u = seg(T, 16.6, 17.2);
    t.eye = lerp(1.3, 1.0, u); f.eye = lerp(1.3, 1.0, u); t.brow = lerp(1.2, 0, u); f.brow = lerp(1, 0, u);
    t.lX = 0.5; f.lX = -0.5;
  }
  // Abgang: umdrehen und nach Hause laufen
  if (T > TURN) {
    const u = seg(T, TURN, TURN + 0.45);
    t.ry = lerp(Math.PI - 0.6, 0, u); f.ry = lerp(Math.PI + 0.5, Math.PI * 2, u);
    t.hY *= 1 - u; f.hY *= 1 - u; t.lX *= 1 - u; f.lX *= 1 - u;
  }
  const blinkSync = T > 17.0 && T < 17.12;
  pose(TOM, { x: TOMX, z: zT, ry: t.ry, phase: (S.T.d1 + S.T.d2) / 1.35 * Math.PI * 2, amp: S.T.amp, headY: t.hY, headX: t.hX, headZ: t.hZ, lookX: t.lX, lookY: t.lY,
    blink: (blinkAt(T, 0) && T < 10) || blinkSync, mouth: mouthOf('T', T), eyeS: t.eye, brow: t.brow, lean: t.lean });
  pose(FRD, { x: FRDX, z: zF, ry: f.ry, phase: (S.F.d1 + S.F.d2) / 1.35 * Math.PI * 2 + 1.2, amp: S.F.amp, headY: f.hY, headX: f.hX, headZ: f.hZ, lookX: f.lX, lookY: f.lY,
    blink: (blinkAt(T, 1.4) && T < 10) || blinkSync, mouth: mouthOf('F', T), eyeS: f.eye, brow: f.brow, lean: f.lean, armsUp: f.arms });
  return { zT, zF };
}
function animatePeds(T) {
  for (const p of PEDS) {
    const look = p.look + 1.9, stop = look - 0.3; const d = walkDist(T, stop, p.v);
    const up = seg(T, look, look + 0.6) * (1 - 0.6 * seg(T, 17.5, 18.5));
    const z = p.z - 8 * p.dir + p.dir * d;
    pose(p.P, { x: p.x, z, ry: p.dir > 0 ? 0 : Math.PI, phase: d / 1.3 * Math.PI * 2 + p.ph, amp: speedF(T, stop), headX: -0.75 * up, headY: Math.sin(T * 0.9 + p.ph) * 0.2 * up, lookY: up, eyeS: 1 + 0.15 * up, brow: up, blink: blinkAt(T, p.ph) && up < 0.5, lean: -0.08 * up, point: p.point ? seg(T, p.point + 1.6, p.point + 2.1) : 0, mouth: up > 0.5 && ((T * 3 + p.ph) % 2 < 0.5) && T < 16.6 ? 0.7 : 0 });
  }
  const d1 = walkDist(T, ROAR + 0.5, 8.5); movingCar.position.z = -82 + d1;
  const d2 = walkDist(T, ROAR + 0.8, 9); movingCar2.position.z = 80 - d2;
}

// ---------- Kamera ----------
const v3 = (x, y, z) => new THREE.Vector3(x, y, z);
function shake(T, a) { return v3(Math.sin(T * 37.1) * a + Math.sin(T * 13.7) * a, Math.sin(T * 41.3) * a + Math.cos(T * 11.1) * a, Math.sin(T * 29.3) * a); }
function handheld(T, a = 0.02) { return v3(Math.sin(T * 1.3) * a, Math.sin(T * 1.7 + 1) * a, Math.sin(T * 1.1 + 2) * a); }
const jetT = T => T < 1.3 ? 10.55 + T * 0.85 : T;
function cameraAt(T, b) {
  const midX = (TOMX + FRDX) / 2, zM = (b.zT + b.zF) / 2;
  let pos, look, fov = 62, focus = v3(midX, 1, zM);
  const loud = clamp(1 - Math.abs(T - TC) / 2.2, 0, 1);
  if (T < 1.3) {            // HOOK: Jets donnern über die Dächer
    pos = v3(3.2, 1.3, -14); const jp = jetState(jetT(T) - 0.05, 0);
    look = jp; fov = 70; pos.add(shake(T, 0.07));
  } else if (T < 3.1) {     // Vorstellung Tom
    const k = seg(T, 1.3, 3.1);
    pos = v3(TOMX - 0.85, 1.62, b.zT - 2.2 + k * 0.25).add(handheld(T, 0.02)); look = v3(TOMX - 0.05, 1.45, b.zT); fov = 60;
  } else if (T < 4.9) {     // Vorstellung Murat
    const k = seg(T, 3.1, 4.9);
    pos = v3(FRDX + 0.85, 1.62, b.zF - 2.2 + k * 0.25).add(handheld(T, 0.02)); look = v3(FRDX + 0.05, 1.45, b.zF); fov = 60;
  } else if (T < ROAR) {    // Dialog im Gehen
    const k = seg(T, 4.9, ROAR);
    pos = v3(midX - 1.1 + k * 0.3, 1.62, zM - 3.2 + k * 0.5).add(handheld(T, 0.025)); look = v3(midX - 0.05, 1.45, zM); fov = 62;
  } else if (T < 10.2) {    // tief, Kran nach oben
    const k = seg(T, 9.0, 10.2);
    pos = v3(5.35 + k * 0.2, 0.75 + k * 1.6, b.zT - 2.7 + k * 0.6); look = v3(midX, lerp(1.55, 38, k), lerp(b.zT + 0.3, b.zT + 26, k));
    fov = 64; pos.add(shake(T, 0.012 * seg(T, ROAR, 10.2)));
  } else if (T < 11.9) {    // POV Tom
    pos = v3(TOMX, 1.86, b.zT);
    const jp = jetState(T - 0.06, 0); const pre = v3(TOMX - 6, 55, b.zT + 120);
    look = pre.lerp(jp, seg(T, 10.2, 10.6)); fov = 72; pos.add(shake(T, 0.05 * loud));
  } else if (T < 13.2) {    // weit hinter den Jungs
    const k = seg(T, 11.9, 13.2);
    pos = v3(midX - 0.4, 0.85, b.zT + 5.0 - k * 0.8); const jp = jetState(T, 0);
    look = v3(midX - 0.5, 1.6, b.zT - 6).lerp(jp, 0.55); fov = 68; pos.add(shake(T, 0.03 * loud));
  } else if (T < 15.0) {    // Nah Tom
    const k = seg(T, 13.2, 15.0), fd = 1.55 - k * 0.25;
    pos = v3(TOMX + Math.sin(Math.PI - 0.6) * fd, 1.76, b.zT + Math.cos(Math.PI - 0.6) * fd).add(handheld(T, 0.015)); look = v3(TOMX, 1.7, b.zT); fov = 54;
  } else if (T < 16.6) {    // Nah Murat
    const k = seg(T, 15.0, 16.6), fd = 1.55 - k * 0.2;
    pos = v3(FRDX + Math.sin(Math.PI + 0.5) * fd, 1.76, b.zF + Math.cos(Math.PI + 0.5) * fd).add(handheld(T, 0.02)); look = v3(FRDX, 1.72, b.zF); fov = 54;
  } else {                  // Stille, Pointe, Abgang – statische Totale
    const k = seg(T, 16.6, 18.9);
    const zS = -(walkDist(99, TSTOP) + walkDist(99, FSTOP)) / 2; pos = v3(midX - 0.1, 1.5, zS - 3.6 + k * 0.5); look = v3(midX, 1.3, zS); fov = 62; focus = v3(midX, 1, zS);
  }
  camera.position.copy(pos); camera.fov = fov; camera.updateProjectionMatrix(); camera.lookAt(look);
  sun.target.position.copy(focus); sun.position.copy(focus).add(SUN_OFF);
}

// ---------- Untertitel ----------
const subEl = document.getElementById('sub');
function setSub(T) {
  let cur = null; for (const r of SUBS) if (T >= r[0] && T < r[1]) cur = r;
  if (!cur) { subEl.style.display = 'none'; return; }
  subEl.style.display = 'block'; subEl.textContent = cur[2];
  subEl.className = cur[3] === 'n' ? 'nar' : 'dia';
  const p = 1 + 0.16 * (1 - ease((T - cur[0]) / 0.13));
  subEl.style.transform = `scale(${p})`;
}

window.renderAt = (T) => {
  const black = T >= END;
  document.getElementById('black').style.display = black ? 'block' : 'none';
  const b = animateBoys(T); animatePeds(T); updateJets(jetT(T)); cameraAt(T, b); setSub(black ? -1 : T);
  sky.position.copy(camera.position);
  TOM.root.visible = !(T >= 10.2 && T < 11.9);
  renderer.setRenderTarget(rt); effect.render(scene, camera);
  renderer.setRenderTarget(null); renderer.render(postScene, postCam);
  return true;
};
window.ready = true;
