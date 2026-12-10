/* WEIHNACHTSMARKT-DRAMA – Folge 1 („KI-Micro-Drama“ im Reality-TV-Stil, eigene Figuren)
   Lotte (Lebkuchenherz), Bruno (Glühweintasse), Zoe (Zuckerwatte), Wolle (Bratwurst).
   Miniaturwelt auf der Theke eines Glühweinstands, Nacht, Lichterketten, Schnee, Bokeh. */
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

// ---------------------------------------------------------------- Renderer
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(38, W / H, 0.03, 300); scene.add(camera);
const NIGHT = new THREE.Color('#121a2b');
scene.fog = new THREE.Fog(NIGHT, 18, 70); scene.background = NIGHT.clone();
{ // Umgebung: warm unten, kühl oben (Reflexe auf Tasse/Glasur)
  const es = new THREE.Scene(); const c = document.createElement('canvas'); c.width = 8; c.height = 256; const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, '#26324d'); g.addColorStop(0.55, '#5a4a52'); g.addColorStop(0.7, '#ffb36a'); g.addColorStop(1, '#3a2418'); x.fillStyle = g; x.fillRect(0, 0, 8, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  es.add(new THREE.Mesh(new THREE.SphereGeometry(10, 32, 16), new THREE.MeshBasicMaterial({ map: t, side: THREE.BackSide })));
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(es, 0.02).texture; scene.environmentIntensity = 0.6;
}
const hemi = new THREE.HemisphereLight('#6f7fa8', '#3a2418', 0.55);
const moon = new THREE.DirectionalLight('#aab8ff', 0.7); moon.castShadow = true; moon.shadow.mapSize.set(2048, 2048); moon.shadow.bias = -0.0004; moon.shadow.normalBias = 0.03; moon.shadow.radius = 5;
const key = new THREE.PointLight('#ffb35c', 30, 22, 1.6);   // Lichterkette warm
const fill = new THREE.PointLight('#ff8a3d', 10, 14, 1.8);  // Kerze
const rim = new THREE.SpotLight('#9fb6ff', 0, 30, 0.6, 0.5, 1);
scene.add(hemi, moon, moon.target, key, fill, rim, rim.target);
function light(c, o = {}) {
  hemi.intensity = o.hi ?? 0.55; moon.intensity = o.mi ?? 0.7;
  moon.target.position.set(...c); moon.position.set(c[0] + 3, c[1] + 10, c[2] + 6);
  const b = o.box || 6; Object.assign(moon.shadow.camera, { left: -b, right: b, top: b, bottom: -b, near: 0.5, far: 40 }); moon.shadow.camera.updateProjectionMatrix();
  key.position.set(c[0] - 2.5, 5.5, c[2] - 1.5); key.intensity = o.ki ?? 30; key.color.set(o.kc || '#ffb35c');
  fill.position.set(4.6, 2.3, 1.6); fill.intensity = (o.fi ?? 10) * (0.85 + 0.15 * Math.sin(o.T * 17 || 0));
  rim.position.set(c[0] + 1, 4, c[2] - 5); rim.target.position.set(...c); rim.intensity = o.ri ?? 40;
  renderer.toneMappingExposure = o.ex ?? 1.15;
}
function cam(p, l, fov = 38) { camera.position.set(...p); camera.up.set(0, 1, 0); camera.lookAt(...l); if (camera.fov !== fov) { camera.fov = fov; camera.updateProjectionMatrix(); } }
function camL(A, B, k, sh = 0, T = 0) { const L_ = (a, b) => a.map((v, i) => v + (b[i] - v) * k); const p = L_(A[0], B[0]); if (sh) { p[0] += noise1(T * 25) * sh; p[1] += noise1(T * 25 + 40) * sh; } cam(p, L_(A[1], B[1]), A[2] + ((B[2] ?? A[2]) - A[2]) * k); }

// ---------------------------------------------------------------- Bausteine
function ctex(w, h, draw, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; }
const rnd = i => hash(i * 1.37 + 0.11);
const matC = {}; function SM(col, o = {}) { const k = col + JSON.stringify(o); return matC[k] || (matC[k] = new THREE.MeshStandardMaterial({ color: col, roughness: 0.8, ...o })); }
function mesh(geo, mat, parent, p = [0, 0, 0], r = [0, 0, 0], s = [1, 1, 1], cast = true) { const m = new THREE.Mesh(geo, mat); m.position.set(...p); m.rotation.set(...r); if (typeof s === 'number') m.scale.setScalar(s); else m.scale.set(...s); m.castShadow = cast; m.receiveShadow = true; parent.add(m); return m; }
function grp(parent, p = [0, 0, 0], r = [0, 0, 0]) { const g = new THREE.Group(); g.position.set(...p); g.rotation.set(...r); parent.add(g); return g; }
const BOX = new THREE.BoxGeometry(1, 1, 1), SPH = new THREE.SphereGeometry(1, 32, 20), CYL = new THREE.CylinderGeometry(1, 1, 1, 32);
const rbC = {}; const RB = (w, h, d, r = 0.06) => { const k = [w, h, d, r].join(); return rbC[k] || (rbC[k] = new RoundedBoxGeometry(w, h, d, 3, r)); };
function textTex(lines, o = {}) { return ctex(o.w || 1024, o.h || 512, (c, w, h) => { c.fillStyle = o.bg || '#fff'; c.fillRect(0, 0, w, h); c.textAlign = 'center'; c.textBaseline = 'middle'; lines.forEach(([s, size, col, y]) => { c.fillStyle = col; c.font = `700 ${size}px Fredoka`; c.fillText(s, w / 2, y); }); if (o.chalk) for (let i = 0; i < 500; i++) { c.fillStyle = `rgba(255,255,255,${rnd(i) * 0.05})`; c.fillRect(rnd(i + 1) * w, rnd(i + 2) * h, 6, 2); } }); }
const WOOD = ctex(512, 512, (c, w, h) => { c.fillStyle = '#7a4a28'; c.fillRect(0, 0, w, h); for (let p = 0; p < 4; p++) { const y = p * 128; c.fillStyle = `hsl(25,${40 + rnd(p) * 15}%,${26 + rnd(p + 3) * 8}%)`; c.fillRect(0, y + 3, w, 122); for (let k = 0; k < 40; k++) { c.fillStyle = `rgba(30,15,5,${0.08 + rnd(k + p * 40) * 0.12})`; c.fillRect(0, y + 6 + rnd(k * 3 + p) * 116, w, 1.5); } } }, [3, 3]);
const WOODV = ctex(512, 512, (c, w, h) => { c.fillStyle = '#5e3a22'; c.fillRect(0, 0, w, h); for (let p = 0; p < 6; p++) { const x = p * 85; c.fillStyle = `hsl(22,${35 + rnd(p + 9) * 15}%,${20 + rnd(p + 4) * 8}%)`; c.fillRect(x + 3, 0, 80, h); } }, [4, 2]);

// ---------------------------------------------------------------- Gesichter
const FACE = {};
function faceTex(e, st = {}) {
  const k = e + JSON.stringify(st); if (FACE[k]) return FACE[k];
  return FACE[k] = ctex(256, 256, (c) => {
    c.clearRect(0, 0, 256, 256); c.lineCap = 'round'; c.lineJoin = 'round';
    const INKC = '#1b1218', ey = 110, ex = st.ex || 46, er = st.er || 22;
    const eye = (x, open = 1, look = 0) => {
      c.fillStyle = '#fff'; c.beginPath(); c.ellipse(x, ey, er, er * 1.15 * open, 0, 0, 7); c.fill(); c.lineWidth = 4; c.strokeStyle = INKC; c.stroke();
      if (open > 0.25) { c.fillStyle = st.iris || '#3a2412'; c.beginPath(); c.arc(x + look, ey + 3, er * 0.62, 0, 7); c.fill(); c.fillStyle = INKC; c.beginPath(); c.arc(x + look, ey + 3, er * 0.34, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(x + look + 6, ey - 5, 5.5, 0, 7); c.fill(); }
      if (st.lash) { c.lineWidth = 4; for (const a of [-0.5, 0, 0.5]) { const s = x < 128 ? -1 : 1; c.beginPath(); c.moveTo(x + s * er * 0.8 + a * 6, ey - er * 0.9 * open); c.lineTo(x + s * (er + 8) + a * 8, ey - er * 1.3 * open - 6); c.stroke(); } }
      if (open < 1) { c.fillStyle = st.lid || '#c98a4a'; c.beginPath(); c.ellipse(x, ey - er * 1.15 + er * 2.3 * (1 - open) * 0.5, er + 1, er * 1.15 * (1 - open), 0, Math.PI, 0); c.fill(); }
    };
    const heartEye = (x) => { c.fillStyle = '#ff3b5c'; c.beginPath(); const s = 1.2; c.moveTo(x, ey + 14 * s); c.bezierCurveTo(x - 30 * s, ey - 6 * s, x - 12 * s, ey - 24 * s, x, ey - 8 * s); c.bezierCurveTo(x + 12 * s, ey - 24 * s, x + 30 * s, ey - 6 * s, x, ey + 14 * s); c.fill(); };
    const closed = (x, up = 1) => { c.strokeStyle = INKC; c.lineWidth = 7; c.beginPath(); c.arc(x, ey + (up ? 8 : -6), 16, up ? Math.PI * 1.15 : 0.15, up ? Math.PI * 1.85 : Math.PI - 0.15); c.stroke(); };
    const L = 128 - ex, R = 128 + ex;
    if (e === 'love') { heartEye(L); heartEye(R); }
    else if (e === 'wink') { eye(L, 1); closed(R); }
    else if (e === 'happy' || e === 'happycry') { closed(L); closed(R); }
    else if (e === 'smug' || e === 'flirt') { eye(L, 0.55, 4); eye(R, 0.55, 4); }
    else if (e === 'shock' || e === 'scared') { const o = er; c.fillStyle = '#fff'; for (const x of [L, R]) { c.beginPath(); c.ellipse(x, ey, o * 1.1, o * 1.3, 0, 0, 7); c.fill(); c.lineWidth = 4; c.strokeStyle = INKC; c.stroke(); c.fillStyle = INKC; c.beginPath(); c.arc(x, ey + 2, 7, 0, 7); c.fill(); c.fillStyle = '#fff'; } }
    else if (e === 'angry') { eye(L, 0.7, 0); eye(R, 0.7, 0); }
    else if (e === 'sad' || e === 'cry') { eye(L, 0.85, -3); eye(R, 0.85, -3); }
    else if (e === 'shy') { eye(L, 0.9, -6); eye(R, 0.9, -6); }
    else { eye(L, 1, st.look || 0); eye(R, 1, st.look || 0); }
    // Brauen
    c.strokeStyle = st.brow || INKC; c.lineWidth = 7; const by = ey - er * 1.5 - 8;
    const brow = (l, r) => { c.beginPath(); c.moveTo(L - 20, by + l); c.lineTo(L + 16, by - r); c.stroke(); c.beginPath(); c.moveTo(R + 20, by + l); c.lineTo(R - 16, by - r); c.stroke(); };
    if (e === 'angry') brow(-10, -16); else if (e === 'sad' || e === 'cry' || e === 'scared' || e === 'shy') brow(8, 10);
    else if (e === 'smug' || e === 'flirt') { c.beginPath(); c.moveTo(L - 20, by + 4); c.lineTo(L + 16, by + 2); c.stroke(); c.beginPath(); c.moveTo(R + 20, by - 12); c.quadraticCurveTo(R, by - 20, R - 16, by - 6); c.stroke(); }
    else if (e === 'shock') brow(-12, 6); else brow(0, 2);
    // Bäckchen
    if (['shy', 'love', 'happy', 'flirt', 'wink', 'smile', 'happycry'].includes(e) || st.blush) { c.fillStyle = 'rgba(255,90,120,0.45)'; for (const x of [L - 12, R + 12]) { c.beginPath(); c.ellipse(x, ey + 44, 20, 11, 0, 0, 7); c.fill(); } }
    // Mund
    const my = 190; c.strokeStyle = INKC; c.lineWidth = 7; c.fillStyle = '#5a1420';
    if (e === 'talk') { c.beginPath(); c.ellipse(128, my, 20, 15, 0, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#ff7a8a'; c.beginPath(); c.ellipse(128, my + 7, 11, 5, 0, 0, 7); c.fill(); }
    else if (e === 'shock' || e === 'scared') { c.beginPath(); c.ellipse(128, my + 4, 18, 24, 0, 0, 7); c.fill(); c.stroke(); }
    else if (e === 'smile' || e === 'happy' || e === 'love' || e === 'wink' || e === 'happycry') { c.beginPath(); c.moveTo(98, my - 8); c.quadraticCurveTo(128, my + 30, 158, my - 8); c.closePath(); c.fill(); c.stroke(); }
    else if (e === 'smug' || e === 'flirt') { c.beginPath(); c.moveTo(104, my + 2); c.quadraticCurveTo(140, my + 14, 162, my - 10); c.stroke(); }
    else if (e === 'angry') { c.beginPath(); c.moveTo(106, my + 8); c.quadraticCurveTo(128, my - 6, 150, my + 8); c.stroke(); }
    else if (e === 'sad' || e === 'cry') { c.beginPath(); c.arc(128, my + 20, 18, Math.PI * 1.2, Math.PI * 1.8); c.stroke(); }
    else if (e === 'shy') { c.beginPath(); c.moveTo(114, my); c.quadraticCurveTo(128, my + 8, 142, my); c.stroke(); }
    else { c.beginPath(); c.moveTo(112, my + 2); c.quadraticCurveTo(128, my + 10, 144, my + 2); c.stroke(); }
    if (e === 'cry' || e === 'happycry') { c.fillStyle = 'rgba(130,200,255,0.95)'; for (const x of [L, R]) { c.beginPath(); c.ellipse(x + 4, ey + 40, 7, 13, 0, 0, 7); c.fill(); } }
    if (e === 'scared') { c.fillStyle = 'rgba(130,200,255,0.9)'; c.beginPath(); c.ellipse(212, 60, 9, 15, 0, 0, 7); c.fill(); }
  });
}

// ---------------------------------------------------------------- Figuren (Blick +z, Füße bei y=0)
function limbs(P, body, o) {
  const glove = SM('#fbfbf6', { roughness: 0.6 }), shoe = SM(o.shoe || '#2a1c18', { roughness: 0.5 }), lm = SM(o.limb || '#3a2418', { roughness: 0.6 });
  for (const s of [1, -1]) {
    const A = grp(body, [s * o.sx, o.sy, 0]); const up = grp(A);
    mesh(new THREE.CapsuleGeometry(0.055, 0.5, 4, 10), lm, up, [0, -0.28, 0]);
    mesh(SPH, glove, up, [0, -0.6, 0], [0, 0, 0], [0.13, 0.13, 0.13]);
    P.arms.push(A);
    const Lg = grp(P.root, [s * (o.lx || 0.22), o.ly || 0.55, 0]);
    mesh(new THREE.CapsuleGeometry(0.06, 0.38, 4, 10), lm, Lg, [0, -0.25, 0]);
    mesh(RB(0.22, 0.13, 0.32, 0.06), shoe, Lg, [0, -0.5, 0.06]);
    P.legs.push(Lg);
  }
}
function faceOn(P, parent, geo, pos, st) {
  const fm = new THREE.MeshBasicMaterial({ map: faceTex('neutral', st), transparent: true, depthWrite: false, toneMapped: false });
  const f = mesh(geo, fm, parent, pos, [0, 0, 0], 1, false); f.renderOrder = 3; P.fm = fm; P.st = st; P.faceMesh = f;
}
function curvedFace(r, w, h) { const g = new THREE.CylinderGeometry(r, r, h, 24, 1, true, -w / 2, w); return g; }
function base(kind) { const root = grp(scene); const body = grp(root); const P = { kind, root, body, arms: [], legs: [], expr: 'neutral' }; return P; }
function finish(P) {
  P.face = e => { if (P.expr !== e) { P.expr = e; P.fm.map = faceTex(e, P.st); } };
  P.pose = (q = {}) => {
    const aL = q.armL || [0, 0.18], aR = q.armR || [0, 0.18];
    P.arms[0].children[0].rotation.set(-aL[0], aL[2] || 0, aL[1]); P.arms[1].children[0].rotation.set(-aR[0], -(aR[2] || 0), -aR[1]);
    P.legs[0].rotation.set(-(q.legL || 0), 0, 0); P.legs[1].rotation.set(-(q.legR || 0), 0, 0);
    P.body.rotation.set(q.lean || 0, q.tw || 0, q.tilt || 0); P.body.position.y = q.y || 0;
    const sq = q.sq || 0; P.body.scale.set(1 + sq * 0.5, 1 - sq, 1 + sq * 0.5);
  };
  P.pose(); return P;
}
function makeLotte() { // Lebkuchenherz
  const P = base('lotte');
  const s = new THREE.Shape(); const x = 0, y = 0;
  s.moveTo(x, y - 0.62); s.bezierCurveTo(x - 0.25, y - 0.38, x - 0.72, y - 0.12, x - 0.72, y + 0.25); s.bezierCurveTo(x - 0.72, y + 0.6, x - 0.32, y + 0.72, x, y + 0.42);
  s.bezierCurveTo(x + 0.32, y + 0.72, x + 0.72, y + 0.6, x + 0.72, y + 0.25); s.bezierCurveTo(x + 0.72, y - 0.12, x + 0.25, y - 0.38, x, y - 0.62);
  const geo = new THREE.ExtrudeGeometry(s, { depth: 0.24, bevelEnabled: true, bevelThickness: 0.07, bevelSize: 0.06, bevelSegments: 4, curveSegments: 32 }); geo.translate(0, 0, -0.12);
  const dough = new THREE.MeshStandardMaterial({ color: '#9c5a2c', roughness: 0.75, bumpMap: ctex(256, 256, (c) => { c.fillStyle = '#808080'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(${rnd(i) > 0.5 ? 255 : 0},${rnd(i) > 0.5 ? 255 : 0},${rnd(i) > 0.5 ? 255 : 0},0.25)`; c.beginPath(); c.arc(rnd(i + 1) * 256, rnd(i + 2) * 256, 1 + rnd(i + 3) * 3, 0, 7); c.fill(); } }), bumpScale: 0.6 });
  const B = grp(P.body, [0, 1.25, 0]); P.core = B;
  mesh(geo, dough, B);
  // Zuckerguss-Rand
  const pts = s.getSpacedPoints(120).map(p => new THREE.Vector3(p.x * 0.86, p.y * 0.86 + 0.02, 0.2));
  mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true), 160, 0.035, 8, true), SM('#fff7f2', { roughness: 0.35 }), B);
  for (let i = 0; i < 14; i++) { const p = pts[Math.floor(i * pts.length / 14)]; mesh(SPH, SM(['#ff4d6d', '#4dc3ff', '#ffd23f', '#7ee081'][i % 4], { roughness: 0.3 }), B, [p.x * 0.88, p.y * 0.88, 0.21], [0, 0, 0], 0.035); }
  // Schleife oben
  const bow = SM('#d81e3a', { roughness: 0.45 });
  mesh(new THREE.TorusGeometry(0.11, 0.04, 10, 20), bow, B, [-0.1, 0.62, 0], [0, 0, 0.6]); mesh(new THREE.TorusGeometry(0.11, 0.04, 10, 20), bow, B, [0.1, 0.62, 0], [0, 0, -0.6]); mesh(SPH, bow, B, [0, 0.6, 0], [0, 0, 0], 0.06);
  faceOn(P, B, new THREE.PlaneGeometry(0.78, 0.78), [0, 0.05, 0.215], { lash: true, iris: '#2f6fb0', lid: '#9c5a2c', er: 24 });
  limbs(P, P.body, { sx: 0.68, sy: 1.25, limb: '#7a4422', shoe: '#d81e3a' });
  return finish(P);
}
function makeBruno() { // Glühweintasse
  const P = base('bruno');
  const B = grp(P.body, [0, 1.2, 0]); P.core = B;
  const mugT = ctex(512, 256, (c, w, h) => { c.fillStyle = '#b3122a'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff6ea'; c.font = '700 44px Fredoka'; c.textAlign = 'center'; for (let i = 0; i < 9; i++) { const x = rnd(i) * w, y = 30 + rnd(i + 5) * 40; c.fillText('✦', x, y); c.fillText('✦', rnd(i + 20) * w, h - 20 - rnd(i + 9) * 30); } c.fillStyle = '#ffd98a'; c.fillRect(0, h - 16, w, 6); c.fillRect(0, 10, w, 6); });
  mesh(new THREE.CylinderGeometry(0.58, 0.52, 1.3, 48), new THREE.MeshStandardMaterial({ map: mugT, roughness: 0.22, metalness: 0.05 }), B);
  mesh(new THREE.TorusGeometry(0.56, 0.04, 10, 48), SM('#fff6ea', { roughness: 0.25 }), B, [0, 0.65, 0], [Math.PI / 2, 0, 0]);
  mesh(new THREE.CircleGeometry(0.54, 40), new THREE.MeshStandardMaterial({ color: '#4a0710', roughness: 0.05, metalness: 0.2 }), B, [0, 0.6, 0], [-Math.PI / 2, 0, 0]);
  mesh(new THREE.TorusGeometry(0.28, 0.07, 12, 24, Math.PI * 1.2), SM('#b3122a', { roughness: 0.22 }), B, [-0.6, 0.0, 0], [0, 0, Math.PI * 0.4]); // Henkel links
  // „Frisur“: Orangenscheibe + Zimtstange
  mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.05, 32), SM('#ff9a1f', { roughness: 0.5 }), B, [0.18, 0.82, -0.05], [0.2, 0, 1.2]);
  mesh(new THREE.CylinderGeometry(0.045, 0.045, 0.75, 12), SM('#7a3e1a', { roughness: 0.8 }), B, [-0.15, 0.9, 0.02], [0.1, 0, -0.35]);
  mesh(SPH, SM('#5a2a12'), B, [0.0, 0.66, 0.25], [0, 0, 0], [0.06, 0.03, 0.06]); // Sternanis-Andeutung
  // Dampf
  P.steam = []; const sm = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.18, depthWrite: false });
  for (let i = 0; i < 7; i++) P.steam.push(mesh(SPH, sm, B, [0, 0.8, 0], [0, 0, 0], 0.12, false));
  faceOn(P, B, curvedFace(0.595, 1.5, 0.78), [0, -0.05, 0], { iris: '#4a2a10', lid: '#b3122a', ex: 42, er: 20 });
  limbs(P, P.body, { sx: 0.6, sy: 1.15, limb: '#3a1a10', shoe: '#1d1d24' });
  return finish(P);
}
function makeZoe() { // Zuckerwatte
  const P = base('zoe');
  const B = grp(P.body, [0, 1.0, 0]); P.core = B;
  mesh(CYL, SM('#e8cfa0', { roughness: 0.7 }), B, [0, -0.1, 0], [0, 0, 0], [0.06, 0.9, 0.06]);
  const fluff = new THREE.MeshStandardMaterial({ color: '#ff9fd0', roughness: 1, emissive: '#ff5fae', emissiveIntensity: 0.08 });
  for (let i = 0; i < 16; i++) { const a = i * 2.39, r = 0.32 + rnd(i) * 0.22; mesh(SPH, fluff, B, [Math.cos(a) * r, 0.75 + (rnd(i + 3) - 0.5) * 0.65, Math.sin(a) * r * 0.5 - 0.18], [0, 0, 0], 0.3 + rnd(i + 7) * 0.12); }
  mesh(SPH, fluff, B, [0, 0.78, -0.05], [0, 0, 0], [0.62, 0.55, 0.45]);
  faceOn(P, B, new THREE.PlaneGeometry(0.72, 0.72), [0, 0.74, 0.62], { lash: true, iris: '#b3126a', lid: '#ff9fd0', er: 23, brow: '#8a1450' });
  limbs(P, P.body, { sx: 0.58, sy: 1.6, limb: '#e8cfa0', shoe: '#ff4fa3', lx: 0.14 });
  return finish(P);
}
function makeWolle() { // Bratwurst
  const P = base('wolle');
  const B = grp(P.body, [0, 1.42, 0]); P.core = B;
  const skin = ctex(512, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#c26a32'); g.addColorStop(0.5, '#a9532a'); g.addColorStop(1, '#8a3f1e'); c.fillStyle = g; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(40,15,5,0.75)'; c.lineWidth = 14; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(i * 110 - 30, 0); c.lineTo(i * 110 + 60, h); c.stroke(); } });
  mesh(new THREE.CapsuleGeometry(0.4, 1.0, 12, 32), new THREE.MeshStandardMaterial({ map: skin, roughness: 0.38 }), B);
  const pts = []; for (let i = 0; i <= 40; i++) { const y = -0.55 + i * 0.03; pts.push(new THREE.Vector3(Math.sin(i * 0.9) * 0.18, y + 0.4, 0.39 + Math.cos(i * 0.9) * 0.02)); }
  const mus = mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.filter((_, i) => i < 14)), 60, 0.035, 8), SM('#f5c11a', { roughness: 0.35 }), B, [0, 0.35, 0.02]);
  faceOn(P, B, curvedFace(0.41, 1.6, 0.72), [0, 0.05, 0], { iris: '#4a2a10', lid: '#b5602d', ex: 40, er: 19 });
  limbs(P, P.body, { sx: 0.42, sy: 1.35, limb: '#6a3418', shoe: '#2f4f8f', lx: 0.18 });
  return finish(P);
}
const LOTTE = makeLotte(), BRUNO = makeBruno(), ZOE = makeZoe(), WOLLE = makeWolle();
const CAST = [LOTTE, BRUNO, ZOE, WOLLE];
const walk = (ph, a = 0.5, ex = {}) => { const s = Math.sin(ph * Math.PI * 2); return { armL: [s * a, 0.18], armR: [-s * a, 0.18], legL: -s * a, legR: s * a, y: Math.abs(Math.cos(ph * Math.PI * 2)) * 0.05, ...ex }; };
function steam(T) { BRUNO.steam.forEach((m, i) => { const k = (T * 0.45 + i / 7) % 1; m.position.set(Math.sin(T * 2 + i) * 0.18 * k + (i % 3 - 1) * 0.1, 0.7 + k * 1.3, -0.05 + Math.cos(T + i) * 0.1); m.scale.setScalar(0.08 + k * 0.22); m.material.opacity = 0.16; m.visible = true; }); }

// ---------------------------------------------------------------- SET: Theke des Glühweinstands
const SET = grp(scene);
mesh(new THREE.PlaneGeometry(40, 24), new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.55 }), SET, [0, 0, -3], [-Math.PI / 2, 0, 0], 1, false);
mesh(BOX, new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.55 }), SET, [0, -0.35, 9.2], [0, 0, 0], [40, 0.7, 0.4]); // Vorderkante
// Schnee auf der Kante
for (let i = 0; i < 40; i++) mesh(SPH, SM('#f4f8ff', { roughness: 0.9 }), SET, [-19 + i, 0.02, 8.6 + rnd(i) * 0.5], [0, 0, 0], [0.7 + rnd(i + 1) * 0.6, 0.12, 0.45]);
// Rückwand mit Regalen
mesh(BOX, new THREE.MeshStandardMaterial({ map: WOODV, roughness: 0.8 }), SET, [0, 5, -9], [0, 0, 0], [40, 10, 0.4]);
for (const y of [3.2, 6.0]) { mesh(BOX, new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.6 }), SET, [0, y, -8.3], [0, 0, 0], [40, 0.2, 1.2]); for (let i = 0; i < 16; i++) { const x = -15 + i * 2; mesh(new THREE.CylinderGeometry(0.55, 0.5, 1.2, 24), SM(['#b3122a', '#1e4d8f', '#2f7a3f', '#f2c230'][i % 4], { roughness: 0.25 }), SET, [x, y + 0.7, -8.3]); } }
// Schild
mesh(BOX, SM('#3a2414'), SET, [0, 8.5, -8.6], [0, 0, 0], [9, 1.9, 0.3]);
mesh(new THREE.PlaneGeometry(8.6, 1.6), new THREE.MeshStandardMaterial({ map: textTex([['GLÜHWEIN', 190, '#ffd98a', 260]], { bg: '#2a1a10', w: 1376, h: 512 }), emissive: '#ffcf86', emissiveIntensity: 0.25, emissiveMap: null }), SET, [0, 8.5, -8.43], [0, 0, 0], 1, false);
// Girlande + Lichterkette
const BULB = new THREE.MeshStandardMaterial({ color: '#fff1c4', emissive: '#ffc35a', emissiveIntensity: 3.0 });
for (let i = 0; i < 70; i++) { const x = -17 + i * 0.5; const y = 7.2 - Math.sin((i % 14) / 14 * Math.PI) * 0.8; mesh(SPH, SM('#1f5a2c', { roughness: 0.9 }), SET, [x, y + 0.05, -8.1], [0, 0, 0], 0.28, false); if (i % 2 === 0) mesh(SPH, BULB, SET, [x, y - 0.22, -7.85], [0, 0, 0], 0.09, false); }
// Lichterkette oben über der Theke (vorne)
for (let i = 0; i < 60; i++) { const x = -15 + i * 0.5; const y = 9.0 - Math.sin((i % 12) / 12 * Math.PI) * 1.2; mesh(SPH, BULB, SET, [x, y, 2.5], [0, 0, 0], 0.08, false); }
// Requisiten: Kerze, Tannenbäumchen, Mandeltüte, Becherstapel, Tafel
const CANDLE = grp(SET, [4.6, 0, 1.2]);
mesh(new THREE.CylinderGeometry(0.42, 0.42, 1.8, 32), SM('#f3e6cf', { roughness: 0.5 }), CANDLE, [0, 0.9, 0]);
const FLAME = mesh(SPH, new THREE.MeshBasicMaterial({ color: '#ffd27a', toneMapped: false }), CANDLE, [0, 2.0, 0], [0, 0, 0], [0.09, 0.2, 0.09], false);
const TREE = grp(SET, [6.8, 0, -3.5]);
for (let k = 0; k < 4; k++) mesh(new THREE.ConeGeometry(1.5 - k * 0.32, 1.5, 20), SM('#1e5a30', { roughness: 0.85 }), TREE, [0, 1.2 + k * 0.9, 0]);
for (let i = 0; i < 26; i++) { const a = i * 2.2, y = 0.7 + i * 0.13, r = 1.35 - i * 0.045; mesh(SPH, new THREE.MeshStandardMaterial({ color: ['#ff4d6d', '#ffd23f', '#4dc3ff'][i % 3], emissive: ['#ff4d6d', '#ffd23f', '#4dc3ff'][i % 3], emissiveIntensity: 1.4 }), TREE, [Math.cos(a) * r, y, Math.sin(a) * r], [0, 0, 0], 0.08, false); }
mesh(new THREE.OctahedronGeometry(0.3), new THREE.MeshStandardMaterial({ color: '#ffd23f', emissive: '#ffb300', emissiveIntensity: 1.5 }), TREE, [0, 4.6, 0]);
const BAG = grp(SET, [-5.2, 0, -2.2]);
mesh(new THREE.ConeGeometry(0.9, 2.4, 24, 1, true), SM('#f2e4c4', { roughness: 0.9, side: THREE.DoubleSide }), BAG, [0, 1.2, 0], [Math.PI, 0, 0]);
for (let i = 0; i < 9; i++) mesh(SPH, SM('#8a4a22', { roughness: 0.6 }), BAG, [(rnd(i) - 0.5) * 1.1, 2.45 + rnd(i + 2) * 0.25, (rnd(i + 4) - 0.5) * 1.1], [i, i, 0], [0.22, 0.15, 0.16]);
for (let s = 0; s < 3; s++) mesh(new THREE.CylinderGeometry(0.62, 0.55, 1.3, 32), SM('#1e4d8f', { roughness: 0.25 }), SET, [-8.2, 0.65 + s * 1.32, -4]);
// Kreidetafel (Regel)
const BOARD = grp(SET, [-2.6, 0, -4.4], [0, 0.25, 0]);
mesh(BOX, new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.6 }), BOARD, [0, 2.05, 0], [0, 0, 0], [3.2, 2.7, 0.12]);
mesh(new THREE.PlaneGeometry(2.9, 2.4), new THREE.MeshStandardMaterial({ map: textTex([['REGEL NR. 1', 110, '#ffd98a', 110], ['WER AN', 96, '#f4f4ee', 250], ['HEILIGABEND', 96, '#f4f4ee', 350], ['ALLEIN IST …', 96, '#f4f4ee', 450], ['WIRD GEGESSEN!', 104, '#ff5a5a', 590]], { w: 1024, h: 680, bg: '#23302a', chalk: true }), roughness: 0.9 }), BOARD, [0, 2.05, 0.07], [0, 0, 0], 1, false);
for (const s of [-1, 1]) mesh(BOX, SM('#5a3418'), BOARD, [s * 1.4, 1.2, -0.35], [-0.25, 0, 0], [0.12, 2.5, 0.12]);
// Mistelzweig (Wolles Bastelarbeit) – hängt an Faden
const MIST = grp(scene, [0, 0, 0]);
mesh(CYL, SM('#ddd'), MIST, [0, 1.6, 0], [0, 0, 0], [0.008, 3.2, 0.008], false);
for (let i = 0; i < 9; i++) { const a = i * 0.7; mesh(new THREE.SphereGeometry(1, 12, 8), SM('#3f8a3a', { roughness: 0.6 }), MIST, [Math.cos(a) * 0.18, -0.05 - (i % 3) * 0.07, Math.sin(a) * 0.18], [0.5, a, 0.4], [0.2, 0.05, 0.09]); }
for (let i = 0; i < 5; i++) mesh(SPH, SM('#fffdf2', { roughness: 0.2 }), MIST, [(rnd(i) - 0.5) * 0.2, -0.1 - rnd(i + 1) * 0.1, (rnd(i + 2) - 0.5) * 0.2], [0, 0, 0], 0.04);
mesh(new THREE.TorusGeometry(0.08, 0.03, 8, 16), SM('#d81e3a', { roughness: 0.4 }), MIST, [-0.07, 0.06, 0], [0, 0, 0.6]); mesh(new THREE.TorusGeometry(0.08, 0.03, 8, 16), SM('#d81e3a', { roughness: 0.4 }), MIST, [0.07, 0.06, 0], [0, 0, -0.6]);
// Riesige Gabel + riesige Hand
const FORK = grp(scene); const steel = SM('#d9dde3', { metalness: 0.9, roughness: 0.2 });
mesh(BOX, steel, FORK, [0, 6, 0], [0, 0, 0], [0.5, 8, 0.15]); mesh(BOX, steel, FORK, [0, 1.9, 0], [0, 0, 0], [1.6, 0.4, 0.15]);
for (let i = 0; i < 4; i++) mesh(BOX, steel, FORK, [-0.6 + i * 0.4, 0.9, 0], [0, 0, 0], [0.13, 1.8, 0.13]);
const HAND = grp(scene); const skinM = SM('#e8b48f', { roughness: 0.55 });
mesh(RB(3.4, 4.0, 1.2, 0.5), skinM, HAND, [0, 2.6, 0]);
for (let i = 0; i < 4; i++) mesh(RB(0.72, 3.0, 0.75, 0.34), skinM, HAND, [-1.2 + i * 0.8, -0.6 - (i === 1 || i === 2 ? 0.4 : 0), 0.1], [0.25, 0, 0]);
mesh(RB(0.8, 2.2, 0.8, 0.36), skinM, HAND, [2.0, 1.2, 0.3], [0.2, 0, -0.7]);
mesh(RB(3.6, 2.4, 1.4, 0.5), SM('#2b3a5a', { roughness: 0.8 }), HAND, [0, 5.4, 0]); // Ärmel
// Bokeh-Hintergrund (Markt in der Ferne)
const BOKEH = ctex(1024, 1024, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0b1222'); g.addColorStop(0.6, '#1a2238'); g.addColorStop(1, '#3a2a28'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 160; i++) { const x = rnd(i) * w, y = h * (0.35 + rnd(i + 1) * 0.6), r = 14 + rnd(i + 2) * 46; const col = ['255,196,110', '255,150,80', '255,230,170', '255,90,90', '140,190,255'][i % 5]; const gg = c.createRadialGradient(x, y, 0, x, y, r); gg.addColorStop(0, `rgba(${col},0.55)`); gg.addColorStop(0.7, `rgba(${col},0.35)`); gg.addColorStop(1, `rgba(${col},0)`); c.fillStyle = gg; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
  c.fillStyle = 'rgba(10,12,20,0.55)'; for (let i = 0; i < 8; i++) { const x = i * 140 - 40; c.beginPath(); c.moveTo(x, h * 0.62); c.lineTo(x + 70, h * 0.5); c.lineTo(x + 140, h * 0.62); c.fill(); } });
const BG = mesh(new THREE.PlaneGeometry(120, 70), new THREE.MeshBasicMaterial({ map: BOKEH, fog: false }), scene, [0, 18, 45], [0, Math.PI, 0], 1, false);
// Beichtstuhl-Hintergrund (Confessional)
const CONFBG = ctex(1024, 1024, (c, w, h) => { const g = c.createRadialGradient(w / 2, h * 0.45, 50, w / 2, h / 2, w * 0.7); g.addColorStop(0, '#5a2a4a'); g.addColorStop(1, '#140c1c'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 90; i++) { const x = rnd(i + 300) * w, y = rnd(i + 301) * h, r = 20 + rnd(i + 302) * 60; const col = ['255,180,120', '255,120,170', '255,220,160'][i % 3]; const gg = c.createRadialGradient(x, y, 0, x, y, r); gg.addColorStop(0, `rgba(${col},0.4)`); gg.addColorStop(1, `rgba(${col},0)`); c.fillStyle = gg; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); } });
const CONF = mesh(new THREE.PlaneGeometry(14, 14), new THREE.MeshBasicMaterial({ map: CONFBG, fog: false }), scene, [30, 4, -6], [0, 0, 0], 1, false);
mesh(new THREE.PlaneGeometry(12, 8), new THREE.MeshStandardMaterial({ map: WOOD, roughness: 0.5 }), scene, [30, 0, -1], [-Math.PI / 2, 0, 0], 1, false);
// Schnee
const NS = 1400; const SNOW = new THREE.InstancedMesh(new THREE.SphereGeometry(0.035, 6, 4), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.85 }), NS); SNOW.frustumCulled = false; scene.add(SNOW);
const _d = new THREE.Object3D(), _f = new THREE.Vector3();
function snow(T, amt = 1) { SNOW.visible = amt > 0; if (!amt) return; camera.getWorldDirection(_f); const cx = camera.position.x + _f.x * 5, cz = camera.position.z + _f.z * 5, cy = camera.position.y;
  for (let i = 0; i < NS; i++) { const y = cy + 6 - ((rnd(i + 0.5) * 12 + T * 0.9) % 12); _d.position.set(cx + (rnd(i * 3.1) - 0.5) * 12 + Math.sin(T * 0.7 + i) * 0.3, rnd(i * 7.7) < amt ? y : -99, cz + (rnd(i * 5.3) - 0.5) * 12); _d.scale.setScalar(_d.position.distanceTo(camera.position) < 1.8 ? 0 : 0.6 + rnd(i * 2.2) * 1.2); _d.updateMatrix(); SNOW.setMatrixAt(i, _d.matrix); }
  SNOW.instanceMatrix.needsUpdate = true; }

// ================================================================ Anker
let t = {};
function anchors() {
  t = { regel: at('Regel') - 0.1, wer: at('Wer') - 0.1, gegessen: at('gegessen'), heute: at('heute') - 0.1, lotte: at('Lotte') - 0.1, ofen: at('Ofen'),
    na: at('Na') - 0.1, okay: at('Okay') - 0.1, finger: at('Finger') - 0.1, die: at('Die') - 0.1, nur2: at('nur', 3) - 0.1, ich2: at('Ich', 3) - 0.1,
    aber: at('Aber') - 0.1, mitternacht: at('Mitternacht') - 0.1, bruno3: at('Bruno', 3) - 0.1, unter: at('Unter') - 0.1, bruno4: at('Bruno', 4) - 0.05,
    und3: at('Und', 3) - 0.1, greift: at('greift') - 0.1 };
  t.vote = endOf('Stand.') + 1.6; t.end = t.vote + 4.2;
  HIDECAP = T => T >= t.vote - 0.2 || (T >= t.mitternacht && T < t.mitternacht + 1.4); window.t = t;
}
// Wer spricht gerade? (Wort mit sp aktiv)
function speaking(sp, T) { for (const w of WORDS) if (w.sp === sp && T >= w.s - 0.02 && T <= w.e + 0.02) return Math.sin(T * 24) > -0.3; return false; }
const SPK = { lotte: 'LOTTE', bruno: 'BRUNO', zoe: 'ZOE', wolle: 'WOLLE' };
function expr(P, e, T) { P.face(speaking(SPK[P.kind], T) ? 'talk' : e); }

// ================================================================ Helfer
function hideAll() { CAST.forEach(p => p.root.visible = false); MIST.visible = false; MIST.scale.setScalar(1); FORK.visible = false; HAND.visible = false; BRUNO.steam.forEach(m => m.visible = false); SET.visible = true; BG.visible = true; CONF.visible = false; }
function put(P, x, z, ry = 0, q = {}, e = 'neutral', T = 0) { P.root.visible = true; P.root.position.set(x, 0, z); P.root.rotation.set(0, ry, 0); P.pose(q); expr(P, e, T); if (P === BRUNO) steam(T); }
const idle = (T, i = 0, ex = {}) => ({ y: Math.abs(Math.sin(T * 2.2 + i)) * 0.03, sq: Math.sin(T * 4.4 + i) * 0.015, ...ex });
function draw(o = {}) {
  scene.updateMatrixWorld(); renderer.render(scene, camera);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.filter = `contrast(${o.c ?? 1.05}) saturate(${o.s ?? 1.08}) brightness(${o.b ?? 1})`; ctx.drawImage(renderer.domElement, 0, 0); ctx.restore();
  const g = ctx.createRadialGradient(W / 2, H / 2, 560, W / 2, H / 2, 1250); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(5,6,14,${o.v ?? 0.45})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function shotAt(T, list) { let k = 0; for (let i = 0; i < list.length; i++) if (T >= list[i][0]) k = i; const a = list[k][0], b = list[k + 1] ? list[k + 1][0] : t.end; return [list[k][1], (T - a) / Math.max(0.01, b - a)]; }
// Bauchbinde (Reality-TV)
const CLEAN = new URLSearchParams(location.search).has('clean'); // --clean: ohne Texte (Startbilder für KI-Video)
function lowerThird(T, t0, name, sub, col) { if (CLEAN) return;
  const a = clamp((T - t0) / 0.25, 0, 1) * (1 - clamp((T - t0 - 2.2) / 0.3, 0, 1)); if (a <= 0) return;
  const x = lerp(-700, 70, ease(a));
  alpha(a, () => { RR(x, 1080, 640, 150, 26); ctx.fillStyle = 'rgba(16,12,22,0.85)'; ctx.fill(); RR(x, 1080, 22, 150, 11); ctx.fillStyle = col; ctx.fill();
    txt(name, x + 50, 1135, 72, '#fff', 'left', 0); txt(sub, x + 52, 1195, 40, col, 'left', 0, 600); });
}
function confTag(T) { if (CLEAN) return; RR(60, 150, 300, 84, 42); ctx.fillStyle = '#e0283c'; ctx.fill(); C(110, 192, 14); ctx.fillStyle = Math.sin(T * 6) > 0 ? '#fff' : '#ffb3b3'; ctx.fill(); txt('BEICHTE', 225, 194, 46, '#fff', 'center', 0); }
function titleCard(T) { if (CLEAN) return; const a = clamp(T / 0.3, 0, 1) * (1 - clamp((T - 2.6) / 0.4, 0, 1)); if (a <= 0) return;
  alpha(a, () => { withT(W / 2, 250, 0, 1, 1, () => { RR(-430, -95, 860, 190, 40); ctx.fillStyle = 'rgba(160,16,36,0.92)'; ctx.fill(); txt('WEIHNACHTSMARKT', 0, -20, 74, '#fff', 'center', 0); txt('DRAMA · FOLGE 1', 0, 50, 46, '#ffd98a', 'center', 0, 600); }); }); }
function voteCard(T, t0) { if (CLEAN) return;
  const a = clamp((T - t0) / 0.3, 0, 1); ctx.save(); ctx.fillStyle = `rgba(8,6,14,${0.74 * a})`; ctx.fillRect(0, 0, W, H); ctx.restore();
  const p = backOut((T - t0) / 0.35); if (p <= 0) return;
  withT(W / 2, 880, 0, p, p, () => {
    txt('WEN SCHNAPPT', 0, -400, 92, '#ffffff', 'center', 16); txt('DIE HAND?', 0, -300, 92, '#ffd23f', 'center', 16);
    const btn = (y, L_, s, sub, col) => { RR(-420, y - 90, 840, 180, 40); fs('#14101c', 8, '#ffffff'); RR(-405, y - 75, 150, 150, 30); fs(col, 0); txt(L_, -330, y + 4, 96, '#14101c', 'center', 0); txt(s, 60, y - 18, 78, '#ffffff', 'center', 0); txt(sub, 60, y + 46, 38, '#c9b8d8', 'center', 0, 600); };
    btn(-100, 'A', 'LOTTE', 'Lebkuchenherz', '#e8a04a'); txt('ODER', 0, 45, 50, '#9a90a8', 'center', 0); btn(190, 'B', 'WOLLE', 'Bratwurst', '#e8402e');
    txt('Schreib A oder B in die Kommentare', 0, 380, 44, '#ffffff', 'center', 10);
    withT(260, 490, -0.12, 1, 1, () => { RR(-160, -50, 320, 100, 18); fs('rgba(0,0,0,0)', 8, '#ff5a6e'); txt('FOLGE 2', 0, 4, 60, '#ff5a6e', 'center', 0); });
  });
}

// ================================================================ SHOTS (Theke: Figuren bei z≈0, Kamera vorne +z)
function S_wide(T, k) { hideAll(); light([0, 0, 0], { T, box: 9 });
  put(BRUNO, -1.6, -0.6, 0.3, idle(T, 1), 'smug', T); put(ZOE, -3.2, 0.4, 0.5, idle(T, 2), 'neutral', T); put(WOLLE, 2.4, 0.2, -0.4, idle(T, 3), 'neutral', T);
  camL([[2.6, 4.4, 9.0], [0, 1.4, -1.5], 46], [[1.6, 3.2, 7.2], [0, 1.4, -1.5], 44], ease(k)); snow(T); draw(); titleCard(T); }
function S_board(T, k) { hideAll(); light([-2.6, 0, -4], { T });
  camL([[-1.9, 2.2, 1.4], [-2.6, 2.05, -4.4], 42], [[-2.0, 2.15, 0.6], [-2.6, 2.05, -4.4], 40], ease(k)); snow(T, 0.5); draw(); }
function S_scared(T, k) { hideAll(); light([0, 0, 0], { T });
  put(BRUNO, -1.5, 0.3, 0.2, idle(T, 1, { armL: [0.4, 0.5], armR: [0.4, 0.5] }), 'scared', T); put(ZOE, 0.1, -0.6, 0, idle(T, 2), 'scared', T); put(WOLLE, 1.6, 0.3, -0.2, idle(T, 3, { sq: 0.05 }), 'scared', T);
  const fk = clamp((T - t.gegessen + 0.15) / 0.18, 0, 1); FORK.visible = T > t.gegessen - 0.4; FORK.position.set(-0.8, lerp(9, 0, fk * fk), -1.2); FORK.rotation.set(0.15, 0, 0);
  const sh = T > t.gegessen ? Math.max(0, 0.18 - (T - t.gegessen) * 0.3) : 0;
  camL([[0.1, 1.9, 6.4], [0.1, 1.5, -0.6], 44], [[0.1, 1.85, 5.6], [0.1, 1.5, -0.6], 44], ease(k), sh, T); snow(T); draw(); }
function S_turn(T, k) { hideAll(); light([0, 0, 0], { T });
  const look = ease(seg(k, 0.1, 0.5));
  put(BRUNO, -1.3, 0.2, lerp(0, -1.1, look), idle(T, 1), 'smug', T); put(ZOE, 0.3, 0.5, lerp(0, -1.0, look), idle(T, 2), 'neutral', T); put(WOLLE, 1.9, 0.1, lerp(0, -1.2, look), idle(T, 3), 'shy', T);
  camL([[-4.6, 1.5, 4.6], [0.6, 1.5, 0.2], 44], [[-4.2, 1.55, 4.1], [0.6, 1.5, 0.2], 44], ease(k)); snow(T); draw(); }
function S_lotteEntrance(T, k) { hideAll(); light([-6, 0, 1], { T, ki: 40 });
  const x = lerp(-9.5, -6.2, ease(clamp(k * 1.5, 0, 1)));
  put(LOTTE, x, 1.0, 0.6, k < 0.66 ? walk(T * 1.3, 0.4) : idle(T, 0, { armR: [0.3, 1.1] }), k < 0.66 ? 'smile' : 'wink', T);
  camL([[-4.0, 1.25, 4.4], [-6.6, 1.4, 1.0], 40], [[-4.4, 1.3, 3.9], [-6.4, 1.45, 1.0], 36], ease(k)); snow(T); draw({ b: 1.05 });
  // Glitzer / Ofenwärme
  for (let i = 0; i < 14; i++) { const ph = (T * 0.8 + rnd(i)) % 1; const [sx, sy] = [W * (0.25 + rnd(i + 3) * 0.5), H * (0.62 - ph * 0.4)]; alpha((1 - ph) * 0.8, () => { ctx.fillStyle = '#fff4c8'; ctx.beginPath(); ctx.arc(sx, sy, 5 + rnd(i) * 6, 0, 7); ctx.fill(); }); }
  lowerThird(T, t.lotte + 0.2, 'LOTTE', 'Lebkuchenherz · frisch aus dem Ofen', '#e8a04a'); }
function S_bruno(T, k) { hideAll(); light([0, 0, 0], { T });
  put(BRUNO, 0, 0, 0, idle(T, 1, { armR: [0.2, 1.2, 0.3], tilt: -0.06 }), k > 0.55 ? 'wink' : 'flirt', T);
  camL([[0.25, 1.45, 3.9], [0, 1.3, 0], 36], [[0.22, 1.42, 3.4], [0, 1.3, 0], 34], ease(k)); snow(T); draw();
  lowerThird(T, t.na + 0.1, 'BRUNO', 'Glühwein · 3x geflirtet heute', '#ff5a6e'); }
function confShot(P, T, k, e, sub, col, name) { hideAll(); SET.visible = false; BG.visible = false; CONF.visible = true; light([30, 0, 0], { T, ki: 26, ri: 30, mi: 0.4 });
  put(P, 30, 0, 0, idle(T, 0, { armL: [0.15, 0.25], armR: [0.15, 0.25] }), e, T);
  const fy = P === ZOE ? 1.75 : P === WOLLE ? 1.5 : 1.3;
  camL([[30, fy + 0.05, 3.9], [30, fy, 0], 32], [[30, fy + 0.05, 3.4], [30, fy, 0], 30], ease(k)); snow(T, 0); draw({ v: 0.55 }); confTag(T);
  lowerThird(T, P.__lt ?? -9, name, sub, col); }
function S_lotteConf(T, k) { LOTTE.__lt = t.okay + 0.1; confShot(LOTTE, T, k, 'shy', 'Lebkuchenherz', '#e8a04a', 'LOTTE'); }
function S_zoe(T, k) { hideAll(); light([0, 0, 0], { T });
  const slide = ease(clamp(k * 2.2, 0, 1));
  put(LOTTE, -1.0, 0.4, 0.5, idle(T, 0), 'shy', T); put(BRUNO, 0.9, 0, -0.4, idle(T, 1), 'smug', T);
  put(ZOE, lerp(-3.5, -0.05, slide), 0.9, lerp(0.8, 0, slide), slide < 1 ? walk(T * 1.6, 0.5) : idle(T, 2, { armL: [0.2, 0.9, 0.6], armR: [0.2, 0.9, 0.6] }), 'angry', T);
  camL([[0, 1.7, 6.2], [0, 1.5, 0.3], 42], [[0, 1.65, 5.4], [0, 1.55, 0.3], 40], ease(k)); snow(T); draw();
  lowerThird(T, t.finger + 0.1, 'ZOE', 'Zuckerwatte · 100 % Zucker', '#ff7ac0'); }
function S_zoeConf(T, k) { ZOE.__lt = -9; confShot(ZOE, T, k, 'smug', '', '#ff7ac0', ''); }
function S_wolleLooks(T, k) { hideAll(); light([0, 0, 0], { T });
  put(LOTTE, -1.5, -0.6, 0.2, idle(T, 0), 'love', T); put(BRUNO, 0.2, -0.9, -0.3, idle(T, 1), 'smug', T);
  put(WOLLE, 2.3, 1.6, -0.6, idle(T, 3, { armL: [0.5, 0.1], armR: [0.5, 0.1] }), 'shy', T);
  camL([[-0.2, 1.75, 5.0], [2.2, 1.55, 1.6], 38], [[0.1, 1.72, 4.6], [2.2, 1.55, 1.6], 36], ease(k)); snow(T); draw();
  lowerThird(T, t.nur2 + 0.3, 'WOLLE', 'Bratwurst · heimlich verliebt', '#f5c11a'); }
function S_wolleMist(T, k) { hideAll(); light([0, 0, 0], { T });
  const up = ease(clamp(k * 2, 0, 1)); put(WOLLE, 0, 0, 0, idle(T, 3, { armL: [lerp(0.3, 1.2, up), 0.5], armR: [lerp(0.3, 1.2, up), 0.5], sq: 0.03 }), 'shy', T);
  MIST.visible = true; MIST.children[0].visible = false; MIST.position.set(0, lerp(0.95, 1.3, up), 0.75); MIST.scale.setScalar(1.05);
  camL([[0.3, 1.6, 3.4], [-0.1, 1.55, 0], 36], [[0.28, 1.58, 3.0], [-0.1, 1.55, 0], 33], ease(k)); snow(T); draw(); }
function S_lotteIgnores(T, k) { hideAll(); light([0, 0, 0], { T });
  put(LOTTE, -0.3, 0, 0.7, idle(T, 0), 'love', T); put(WOLLE, 1.3, 0.8, -0.5, idle(T, 3, { armR: [lerp(1.2, 0.2, ease(k)), 0.15], lean: 0.1 }), 'sad', T);
  camL([[0.5, 1.6, 5.0], [0.5, 1.4, 0.3], 42], [[0.5, 1.58, 4.5], [0.5, 1.4, 0.3], 40], ease(k)); snow(T); draw(); }
function S_midnight(T, k) { hideAll(); light([0, 0, 0], { T, ki: 12, fi: 5, ex: 0.85 });
  put(LOTTE, -2.2, 0.5, 0.3, idle(T, 0), 'neutral', T); put(WOLLE, 2.4, 0.4, -0.3, idle(T, 3), 'sad', T);
  camL([[0, 7.5, 11], [0, 1.2, -1], 46], [[0, 6.5, 9.5], [0, 1.2, -1], 46], ease(k)); snow(T); draw({ b: 0.9 });
  const a = clamp((T - t.mitternacht) / 0.2, 0, 1) * (1 - clamp((T - t.mitternacht - 1.2) / 0.2, 0, 1));
  alpha(a, () => { const m = T - t.mitternacht > 0.6 ? '00:00' : '23:59'; RR(W / 2 - 300, 760, 600, 220, 40); ctx.fillStyle = 'rgba(10,8,16,0.8)'; ctx.fill(); txt(m, W / 2, 875, 150, m === '00:00' ? '#ff5a6e' : '#ffffff', 'center', 0); }); }
function S_kiss(T, k) { hideAll(); light([0, 0, 0], { T, ki: 22 });
  const c = ease(clamp(k * 1.6, 0, 1));
  put(BRUNO, lerp(-0.95, -0.62, c), 0, 0.45, idle(T, 1, { lean: 0, tilt: -0.1 * c }), c > 0.7 ? 'happy' : 'flirt', T);
  put(ZOE, lerp(0.95, 0.62, c), 0, -0.45, idle(T, 2, { tilt: 0.1 * c }), c > 0.7 ? 'happy' : 'flirt', T);
  MIST.visible = true; MIST.children[0].visible = true; MIST.scale.setScalar(1.3); MIST.position.set(0, 2.75, 0.3);
  camL([[0, 2.0, 5.6], [0, 1.75, 0], 40], [[0, 1.95, 4.9], [0, 1.75, 0], 38], ease(k)); snow(T); draw();
  if (c > 0.7) for (let i = 0; i < 6; i++) { const ph = (T * 0.9 + i / 6) % 1; alpha(1 - ph, () => { ctx.fillStyle = '#ff4d6d'; const x = W / 2 + Math.sin(i * 2.1 + T) * 160, y = 760 - ph * 380; ctx.beginPath(); ctx.moveTo(x, y + 26); ctx.bezierCurveTo(x - 40, y - 4, x - 18, y - 34, x, y - 12); ctx.bezierCurveTo(x + 18, y - 34, x + 40, y - 4, x, y + 26); ctx.fill(); }); } }
function S_lotteShock(T, k) { hideAll(); light([0, 0, 0], { T });
  put(LOTTE, 0, 0, 0, idle(T, 0, { armL: [0.9, 0.3], armR: [0.9, 0.3] }), k < 0.15 ? 'shock' : 'cry', T); put(WOLLE, 1.6, -1.6, -0.3, idle(T, 3), 'shock', T);
  camL([[0, 1.3, 3.4], [0, 1.3, 0], 34], [[0, 1.3, 2.4], [0, 1.3, 0], 30], ease(k), k < 0.2 ? 0.03 : 0, T); snow(T); draw(); }
function S_hand(T, k) { hideAll(); light([0, 0, 0], { T, box: 9, mi: 0.9 });
  const d = ease(clamp(k * 1.2, 0, 1));
  for (const [P, x, z] of [[LOTTE, -1.3, 2.4], [WOLLE, 1.2, 2.3], [BRUNO, -0.3, 0.9], [ZOE, 0.8, 0.6]]) put(P, x, z, 0, idle(T, x, { armL: [2.6, 0.3], armR: [2.6, 0.3], lean: -0.2 }), 'scared', T);
  HAND.visible = true; HAND.position.set(0.2, lerp(16, 5.2, d), lerp(-1, 0.2, d)); HAND.rotation.set(0.35, 0, 0.05);
  camL([[0, 2.0, 7.6], [0, 3.2, -0.5], 52], [[0, 1.9, 7.0], [0, 3.6, -0.5], 54], ease(k), 0.04 * d, T); snow(T); draw({ v: 0.5 }); }
function S_vote(T, k) { S_hand(T, 1); voteCard(T, t.vote); }

// ================================================================ ZEITPLAN
let SHOTS = [];
function build() {
  SHOTS = [
    [0, S_wide], [t.regel, S_board], [t.wer, S_scared], [t.heute, S_turn], [t.lotte, S_lotteEntrance],
    [t.na, S_bruno], [t.okay, S_lotteConf], [t.finger, S_zoe], [t.die, S_zoeConf], [t.nur2, S_wolleLooks], [t.ich2, S_wolleMist],
    [t.aber, S_lotteIgnores], [t.mitternacht, S_midnight], [t.bruno3, S_kiss], [t.bruno4, S_lotteShock], [t.und3, S_hand], [t.vote, S_vote],
  ];
}
window.renderAt = function (T) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  const [fn, k] = shotAt(T, SHOTS); fn(T, clamp(k, 0, 1));
  if (T < 0.3) fadeBlack(1 - T / 0.3); fadeBlack(lin(T, t.end - 0.5, t.end - 0.05));
  if (!CLEAN) captions(T, 1500, HIDECAP);
};
await boot('../vo/weihnachtsmarkt1.json'); anchors(); build(); window.ready = true;
