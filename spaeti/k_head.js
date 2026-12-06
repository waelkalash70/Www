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

