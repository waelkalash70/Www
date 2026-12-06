import * as THREE from 'three';
import { OutlineEffect } from 'three/addons/effects/OutlineEffect.js';

/* =========================================================
   POV: DEIN PAPAGEI KANN PLÖTZLICH REDEN – Clean-Cel-Look
   Zeit T in Sekunden, deterministisch: window.renderAt(T)
   ========================================================= */
await document.fonts.load('700 40px Fredoka'); await document.fonts.load('600 40px Fredoka');
const W = 1080, H = 1920;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
document.getElementById('stage').prepend(renderer.domElement);
const effect = new OutlineEffect(renderer, { defaultThickness: 0.0068, defaultColor: [0.05, 0.05, 0.07] });
const scene = new THREE.Scene();
scene.background = new THREE.Color('#bfe9dc');
const camera = new THREE.PerspectiveCamera(50, W / H, 0.02, 200);
scene.add(camera);

let seed = 5; const rnd = () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const pick = a => a[Math.floor(rnd() * a.length)];
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
const seg = (T, a, b) => ease((T - a) / (b - a));
const pulse = (T, a, b, r = 0.2) => seg(T, a, a + r) * (1 - seg(T, b - r, b));

// 2-Ton-Cel-Shading (harte Kante, helle Schatten)
const gm = new THREE.DataTexture(new Uint8Array([150, 150, 150, 255, 150, 150, 150, 255, 255, 255, 255, 255, 255, 255, 255, 255]), 4, 1);
gm.minFilter = gm.magFilter = THREE.NearestFilter; gm.needsUpdate = true;
const matCache = {};
function M(color, extra = {}) {
  const k = color + JSON.stringify(extra);
  if (!matCache[k]) matCache[k] = new THREE.MeshToonMaterial({ color, gradientMap: gm, ...extra });
  return matCache[k];
}
function flatM(color) { const m = new THREE.MeshBasicMaterial({ color }); return m; }
function noLine(m) { m.userData.outlineParameters = { visible: false }; return m; }
function mesh(geo, mat, parent, p = [0, 0, 0], r = [0, 0, 0], s = [1, 1, 1], shadow = true) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(...p); m.rotation.set(...r); m.scale.set(...s);
  m.castShadow = shadow; m.receiveShadow = true;
  parent.add(m); return m;
}
const BOX = new THREE.BoxGeometry(1, 1, 1);
const SPH = new THREE.SphereGeometry(1, 32, 22);
const CYL = new THREE.CylinderGeometry(1, 1, 1, 24);
const caps = (r, l) => new THREE.CapsuleGeometry(r, l, 8, 16);
function grp(parent, p = [0, 0, 0], r = [0, 0, 0]) { const g = new THREE.Group(); g.position.set(...p); g.rotation.set(...r); parent.add(g); return g; }
function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}

// Licht: weich + eine Sonne für klare Schatten
scene.add(new THREE.HemisphereLight(0xffffff, 0xc8d8e0, 1.7));
const sun = new THREE.DirectionalLight(0xfff4e0, 2.2);
sun.position.set(-3, 6, 4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 0.5, far: 30 });
sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.02;
scene.add(sun, sun.target);
