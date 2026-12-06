/* =========================================================
   WARNTAG – TEIL 1   (POV: Ali, Freund: Mohamed)
   ========================================================= */
postMat.uniforms.k.value = 0.14;
scene.add(camera);
const basic = (c, outline = false) => { const m = new THREE.MeshBasicMaterial({ color: c }); if (!outline) m.userData.outlineParameters = { visible: false }; return m; };
function boxM(mat, parent, p, s, r = [0, 0, 0], shadow = true) { return mesh(BOX, mat, parent, p, r, s, shadow); }
const LS = n => SUBS[n - 1][0], LE = n => SUBS[n - 1][1];
const END = EV.END, FPS = 30;

// ---------- Weg (Geschwindigkeit -> Position) ----------
const SPEED = [[0, 1.15], [EV.ALERT - 0.4, 0], [EV.WALK2, 1.25], [EV.TURNBUS, 0], [EV.RUN, 5.0], [EV.RUNEND - 0.3, 0], [EV.WALK3, 2.1], [EV.SIREN2, 0.9], [EV.RUN2, 4.6], [EV.ARRIVE - 0.2, 0]];
const vAt = T => { let v = 0; for (let i = 0; i < SPEED.length; i++) { const [t0, v1] = SPEED[i]; const v0 = i ? SPEED[i - 1][1] : 0; if (T >= t0) v = lerp(v0, v1, ease((T - t0) / 0.6)); } return v; };
const DT = 1 / 120, ZT = [25]; for (let i = 1; i * DT <= END + 1; i++) ZT.push(ZT[i - 1] - vAt(i * DT) * DT);
const camZ = T => { const f = clamp(T, 0, END) / DT, i = Math.floor(f); return lerp(ZT[i], ZT[i + 1] ?? ZT[i], f - i); };
const distAt = T => 25 - camZ(T);
const CAMX = 7.7, MOHX = 5.95;

// ---------- Hilfen ----------
function canvasMat(w, h) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d');
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.MeshBasicMaterial({ map: t }); m.userData.outlineParameters = { visible: false };
  return { c, x, t, m, key: '' };
}
function wrap(x, txt, X, Y, maxW, lh) { let line = '', y = Y; for (const wd of txt.split(' ')) { if (x.measureText(line + wd).width > maxW) { x.fillText(line, X, y); line = ''; y += lh; } line += wd + ' '; } x.fillText(line, X, y); return y; }
function faceIcon(x, cx, cy, r) { // Comic-Portrait von Ali
  x.fillStyle = '#d7dde3'; x.fillRect(cx - r * 1.2, cy - r * 1.3, r * 2.4, r * 2.7);
  x.fillStyle = '#24324a'; x.beginPath(); x.ellipse(cx, cy + r * 1.35, r * 1.1, r * 0.7, 0, Math.PI, 0); x.fill();
  x.fillStyle = '#b98458'; x.beginPath(); x.ellipse(cx, cy, r * 0.62, r * 0.78, 0, 0, 7); x.fill();
  x.fillStyle = '#16100c'; x.beginPath(); x.ellipse(cx, cy - r * 0.55, r * 0.66, r * 0.36, 0, Math.PI, 0); x.fill();
  x.fillStyle = '#fff'; for (const s of [-1, 1]) { x.beginPath(); x.arc(cx + s * r * 0.24, cy - r * 0.05, r * 0.16, 0, 7); x.fill(); }
  x.fillStyle = '#111'; for (const s of [-1, 1]) { x.beginPath(); x.arc(cx + s * r * 0.24, cy - r * 0.03, r * 0.07, 0, 7); x.fill(); }
  x.fillRect(cx - r * 0.18, cy + r * 0.38, r * 0.36, r * 0.06);
}

// ---------- Kulisse ----------
// Sirene auf Mast (gegenüber)
const SIRZ = camZ(EV.SIREN1) - 15, SIRX = -6.3;
{ const g = new THREE.Group(); g.position.set(SIRX, 0.18, SIRZ); scene.add(g);
  mesh(CYL, M('#7d8489'), g, [0, 5, 0], [0, 0, 0], [0.12, 10, 0.12]);
  mesh(CYL, M('#c9ccc6'), g, [0, 10.25, 0], [0, 0, 0], [0.55, 0.5, 0.55]);
  mesh(new THREE.ConeGeometry(0.95, 0.5, 16), M('#b7bab4'), g, [0, 10.75, 0]);
  mesh(CYL, M('#8f9590'), g, [0, 9.85, 0], [0, 0, 0], [0.18, 0.3, 0.18]);
  mesh(BOX, M('#6b7075'), g, [0, 2.0, 0.15], [0, 0, 0], [0.35, 0.5, 0.2]); }
// Bushaltestelle (gegenüber)
const BUSZ = camZ(EV.TURNBUS) - 11, BUSX = -7.2;
{ const g = new THREE.Group(); g.position.set(BUSX, 0.18, BUSZ); scene.add(g);
  const glass = new THREE.MeshToonMaterial({ color: 0xbfd8e6, gradientMap: gm, transparent: true, opacity: 0.35 });
  mesh(BOX, glass, g, [-1.1, 1.15, 0], [0, 0, 0], [0.04, 2.1, 3.4], false);
  mesh(BOX, glass, g, [-0.4, 1.15, 1.7], [0, 0, 0], [1.4, 2.1, 0.04], false);
  for (const z of [-1.7, 1.7]) mesh(BOX, M('#3c4248'), g, [-1.1, 1.15, z], [0, 0, 0], [0.08, 2.3, 0.08]);
  mesh(BOX, M('#3c4248'), g, [-0.45, 2.33, 0], [0, 0, 0], [1.6, 0.1, 3.6]);
  mesh(BOX, M('#a66a2c'), g, [-0.85, 0.48, 0], [0, 0, 0], [0.45, 0.07, 2.4]);
  mesh(BOX, M('#3c4248'), g, [-0.85, 0.24, -0.9], [0, 0, 0], [0.3, 0.45, 0.06]); mesh(BOX, M('#3c4248'), g, [-0.85, 0.24, 0.9], [0, 0, 0], [0.3, 0.45, 0.06]);
  const tex = canvasTex(256, 256, (c) => { c.clearRect(0, 0, 256, 256); c.fillStyle = '#ffd83a'; c.beginPath(); c.arc(128, 128, 120, 0, 7); c.fill(); c.fillStyle = '#1f7a3a'; c.beginPath(); c.arc(128, 128, 104, 0, 7); c.fill(); c.fillStyle = '#ffd83a'; c.font = 'bold 150px "DejaVu Sans"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('H', 128, 136); });
  const mt = new THREE.MeshBasicMaterial({ map: tex, transparent: true, side: THREE.DoubleSide }); mt.userData.outlineParameters = { visible: false };
  mesh(CYL, M('#8d9296'), g, [1.3, 1.4, -2.2], [0, 0, 0], [0.05, 2.8, 0.05]);
  mesh(new THREE.PlaneGeometry(0.7, 0.7), mt, g, [1.3, 2.75, -2.2], [0, Math.PI / 2, 0], [1, 1, 1], false);
  const plan = canvasTex(256, 128, (c) => { c.fillStyle = '#f4f4ee'; c.fillRect(0, 0, 256, 128); c.fillStyle = '#1f7a3a'; c.fillRect(0, 0, 256, 30); c.fillStyle = '#fff'; c.font = 'bold 22px "DejaVu Sans"'; c.fillText('M41  Sonnenallee', 10, 22); c.fillStyle = '#333'; c.font = '16px "DejaVu Sans"'; for (let i = 0; i < 4; i++) c.fillText('11:0' + (2 + i * 3) + '   Hermannplatz', 12, 56 + i * 20); });
  const pm = new THREE.MeshBasicMaterial({ map: plan }); pm.userData.outlineParameters = { visible: false };
  mesh(new THREE.PlaneGeometry(0.6, 0.3), pm, g, [1.3, 1.9, -2.2], [0, Math.PI / 2, 0], [1, 1, 1], false); }
// U-Bahn-Eingang (rechts, Ende der Strecke)
const ENZ = camZ(END) - 1.6;
{ const g = new THREE.Group(); g.position.set(7.6, 0.18, ENZ); scene.add(g);
  const st = canvasTex(256, 512, (c) => { const gr = c.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, '#4a4f55'); gr.addColorStop(1, '#0b0c0e'); c.fillStyle = gr; c.fillRect(0, 0, 256, 512);
    for (let i = 0; i < 14; i++) { const y = 10 + i * 36; c.fillStyle = `rgba(200,205,210,${0.55 - i * 0.035})`; c.fillRect(0, y, 256, 5); } c.fillStyle = '#e8c23a'; for (let i = 0; i < 14; i++) c.fillRect(0, 10 + i * 36, 256, 2); });
  const sm = new THREE.MeshBasicMaterial({ map: st }); sm.userData.outlineParameters = { visible: false };
  mesh(new THREE.PlaneGeometry(1.9, 4.6), sm, g, [0, 0.006, -2.3], [-Math.PI / 2, 0, 0], [1, 1, 1], false);
  const rail = M('#2f6f4a');
  for (const x of [-1.0, 1.0]) { mesh(BOX, rail, g, [x, 0.95, -2.3], [0, 0, 0], [0.06, 0.06, 4.6]); for (let z = 0; z >= -4.6; z -= 1.15) mesh(BOX, rail, g, [x, 0.48, z], [0, 0, 0], [0.06, 0.95, 0.06]); mesh(BOX, M('#3b4046'), g, [x, 0.15, -2.3], [0, 0, 0], [0.14, 0.3, 4.6]); }
  mesh(BOX, rail, g, [0, 0.95, -4.6], [0, 0, 0], [2.0, 0.06, 0.06]); mesh(BOX, M('#3b4046'), g, [0, 0.15, -4.6], [0, 0, 0], [2.1, 0.3, 0.14]);
  const ut = canvasTex(256, 256, (c) => { c.fillStyle = '#1d5fb0'; c.fillRect(0, 0, 256, 256); c.fillStyle = '#fff'; c.font = 'bold 210px "DejaVu Sans"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('U', 128, 140); });
  const um = new THREE.MeshBasicMaterial({ map: ut }); um.userData.outlineParameters = { visible: false };
  mesh(CYL, M('#5a6066'), g, [-1.25, 1.5, 0.3], [0, 0, 0], [0.06, 3.0, 0.06]);
  mesh(BOX, M('#1d5fb0'), g, [-1.25, 3.1, 0.3], [0, 0, 0], [0.62, 0.62, 0.05]);
  mesh(new THREE.PlaneGeometry(0.58, 0.58), um, g, [-1.25, 3.1, 0.33], [0, 0, 0], [1, 1, 1], false);
  const nt = canvasTex(512, 96, (c) => { c.fillStyle = '#1d5fb0'; c.fillRect(0, 0, 512, 96); c.fillStyle = '#fff'; c.font = 'bold 54px "DejaVu Sans"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('Kaiserstraße', 256, 50); });
  const nm = new THREE.MeshBasicMaterial({ map: nt }); nm.userData.outlineParameters = { visible: false };
  mesh(BOX, M('#1d5fb0'), g, [0, 2.75, 0.02], [0, 0, 0], [1.9, 0.36, 0.04]);
  mesh(new THREE.PlaneGeometry(1.86, 0.34), nm, g, [0, 2.75, 0.045], [0, 0, 0], [1, 1, 1], false);
  for (const x of [-0.97, 0.97]) mesh(CYL, M('#5a6066'), g, [x, 1.4, 0.02], [0, 0, 0], [0.05, 2.8, 0.05]); }

// ---------- Figuren ----------
const MOH = person({ skin: '#a86f48', hair: '#141010', top: '#8b2e35', pants: '#3a3d42', shirt: '#efe9dc', hairStyle: 'quiff', nose: '#8d5634' });
const MAN = person({ skin: '#e0c4ad', hair: '#6d6a66', top: '#6f747a', pants: '#2a2c30', shoe: '#222', hairStyle: 'short', coat: true, lids: true, nose: '#caa58c' });
const W1 = person({ skin: '#f0cdb1', hair: '#a8572e', top: '#4c7aa8', pants: '#2c2c33', hairStyle: 'long' });
const W2 = person({ skin: '#e9be9c', hair: '#2b1d14', top: '#b03a48', pants: '#3a3a44', hairStyle: 'long' });
function phoneFor(P, col = '#151515') {
  const g = new THREE.Group(); P.arms[1].el.add(g); g.position.set(0, -0.33, 0.05);
  boxM(M(col), g, [0, 0, 0], [0.08, 0.16, 0.012]);
  const sc = mesh(new THREE.PlaneGeometry(0.07, 0.145), basic('#cfe6ff'), g, [0, 0, 0.008], [0, 0, 0], [1, 1, 1], false);
  g.rotation.set(-1.2, 0, 0); return { g, sc };
}
const mPh = phoneFor(MOH);
const mScr = canvasMat(200, 400); mPh.sc.material = mScr.m;
function drawMScreen(mode) {
  if (mScr.key === mode) return; mScr.key = mode; const x = mScr.x;
  x.fillStyle = '#10151c'; x.fillRect(0, 0, 200, 400);
  if (mode === 'test') {
    x.fillStyle = '#e8a33a'; x.fillRect(10, 60, 180, 46); x.fillStyle = '#111'; x.font = 'bold 22px "DejaVu Sans"'; x.fillText('⚠ WARNUNG', 22, 92);
    x.fillStyle = '#fff'; x.font = 'bold 26px "DejaVu Sans"'; x.fillText('Probe-', 16, 150); x.fillText('warnung', 16, 182);
    x.font = '19px "DejaVu Sans"'; x.fillStyle = '#cdd5de'; wrap(x, 'Dies ist ein Test. Es besteht keine Gefahr.', 16, 220, 170, 24);
  } else if (mode === 'wanted') {
    x.fillStyle = '#d32b20'; x.fillRect(10, 30, 180, 46); x.fillStyle = '#fff'; x.font = 'bold 24px "DejaVu Sans"'; x.fillText('GESUCHT', 38, 62);
    faceIcon(x, 100, 165, 55);
    x.fillStyle = '#fff'; x.font = 'bold 24px "DejaVu Sans"'; x.textAlign = 'center'; x.fillText('ALI HAMDAN', 100, 270); x.font = '20px "DejaVu Sans"'; x.fillText('16 Jahre', 100, 298); x.textAlign = 'left';
  }
  mScr.t.needsUpdate = true;
}
const PEDO = [
  { skin: '#f0c8a8', hair: '#c97a3a', top: '#b03a48', pants: '#2c3e66', hairStyle: 'long' }, { skin: '#c58c63', hair: '#222', top: '#e0c06a', pants: '#3b3b3b', hairStyle: 'cap' },
  { skin: '#f2d0b5', hair: '#9a9a9a', top: '#5a4a6e', pants: '#555', hairStyle: 'short', beard: true }, { skin: '#7a4a2c', hair: '#111', top: '#d35400', pants: '#2b2b2b', hairStyle: 'buzz' },
  { skin: '#e9be9c', hair: '#3a2a1a', top: '#2e86c1', pants: '#dcd6c8', hairStyle: 'long' }, { skin: '#d6a47e', hair: '#6b4a2a', top: '#7d8c3c', pants: '#3a3a44', hairStyle: 'short' },
  { skin: '#f3d3bd', hair: '#e2c26c', top: '#e6e6e6', pants: '#46597a', hairStyle: 'long' }, { skin: '#a86f48', hair: '#2a1d14', top: '#5d6d7e', pants: '#262626', hairStyle: 'cap' },
  { skin: '#e8b693', hair: '#5b3920', top: '#1f2023', pants: '#7f8388', hairStyle: 'quiff', backpack: true }, { skin: '#9a6440', hair: '#17110d', top: '#3f6b3a', pants: '#1d1e21', hairStyle: 'buzz' },
];
// x, z (bei T=0), Richtung, Tempo, Gruppe (1 = erste Sirene, 2 = zweite Sirene)
const z1 = camZ(EV.SIREN1), z2 = camZ(EV.SIREN2);
const PEDS = [
  [-7.6, z1 - 4, -1, 1.0, 1], [-6.6, z1 - 12, 1, 1.1, 1], [-8.0, z1 + 6, -1, 0.9, 1], [-7.0, z1 - 22, 1, 1.0, 1], [8.9, z1 - 12, 0, 0, 1],
  [-7.3, z2 - 10, 1, 0.8, 2], [-8.1, z2 - 3, -1, 0.7, 2], [8.95, z2 - 12, 0, 0, 2], [-6.8, z2 - 16, 1, 0.9, 2], [-7.9, z2 + 2, 0, 0, 2],
].map((p, i) => ({ x: p[0], z: p[1], dir: p[2], v: p[3], grp: p[4], ph: i * 0.77, P: person(PEDO[i]), phn: null }));
PEDS.forEach(p => { p.phn = phoneFor(p.P); p.phn.sc.material = basic('#dde9f7'); });

// =========================================================
//   MEHR DETAIL: Pflaster, Graffiti, Fahrräder, Litfaßsäulen, Café, Kioskkisten …
// =========================================================
for (const k in merged) delete merged[k];
const noMat = (tex, rep = [1, 1], extra = {}) => { tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(...rep); const m = new THREE.MeshToonMaterial({ color: 0xffffff, gradientMap: gm, map: tex, ...extra }); m.userData.outlineParameters = { visible: false }; return m; };
let eseed = 99; const er = () => { eseed = (eseed * 16807) % 2147483647; return eseed / 2147483647; };
const epick = a => a[Math.floor(er() * a.length)];

// --- Gehwegplatten (Mitte) + Kleinpflaster (Rand) ---
const slabTex = canvasTex(256, 256, (c) => {
  c.fillStyle = '#c9c2b4'; c.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { const v = 195 + Math.floor(er() * 22); c.fillStyle = `rgb(${v},${v - 6},${v - 16})`; c.fillRect(i * 128 + 3, j * 128 + 3, 122, 122); }
  c.strokeStyle = '#8f887c'; c.lineWidth = 4; for (let i = 0; i <= 2; i++) { c.beginPath(); c.moveTo(i * 128, 0); c.lineTo(i * 128, 256); c.stroke(); c.beginPath(); c.moveTo(0, i * 128); c.lineTo(256, i * 128); c.stroke(); }
  for (let k = 0; k < 14; k++) { c.fillStyle = `rgba(70,60,50,${0.05 + er() * 0.1})`; c.beginPath(); c.ellipse(er() * 256, er() * 256, 3 + er() * 14, 2 + er() * 8, er() * 3, 0, 7); c.fill(); }
  c.strokeStyle = 'rgba(80,72,64,0.6)'; c.lineWidth = 1.5; for (let k = 0; k < 3; k++) { let x = er() * 256, y = er() * 256; c.beginPath(); c.moveTo(x, y); for (let s = 0; s < 4; s++) { x += (er() - 0.5) * 40; y += (er() - 0.5) * 40; c.lineTo(x, y); } c.stroke(); }
});
const cobTex = canvasTex(256, 256, (c) => {
  c.fillStyle = '#6f6a63'; c.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 16) for (let x = (y / 16 % 2) * 8; x < 256; x += 16) { const v = 120 + Math.floor(er() * 70); c.fillStyle = `rgb(${v},${v - 4},${v - 10})`; c.beginPath(); c.roundRect(x + 1.5, y + 1.5, 13, 13, 4); c.fill(); }
});
const asphTex = canvasTex(512, 512, (c) => {
  c.fillStyle = '#585c61'; c.fillRect(0, 0, 512, 512);
  for (let k = 0; k < 2600; k++) { const v = 70 + Math.floor(er() * 50); c.fillStyle = `rgba(${v},${v + 2},${v + 6},0.55)`; c.fillRect(er() * 512, er() * 512, 2, 2); }
  for (let k = 0; k < 3; k++) { c.fillStyle = `rgba(40,42,46,0.45)`; c.fillRect(er() * 400, er() * 400, 60 + er() * 110, 40 + er() * 120); }
  c.strokeStyle = 'rgba(30,30,32,0.7)'; c.lineWidth = 2; for (let k = 0; k < 6; k++) { let x = er() * 512, y = er() * 512; c.beginPath(); c.moveTo(x, y); for (let s = 0; s < 6; s++) { x += (er() - 0.5) * 50; y += er() * 40; c.lineTo(x, y); } c.stroke(); }
  for (let k = 0; k < 5; k++) { c.fillStyle = 'rgba(25,25,25,0.35)'; c.beginPath(); c.ellipse(er() * 512, er() * 512, 6 + er() * 12, 4 + er() * 8, 0, 0, 7); c.fill(); }
});
const ZA = 60, ZB = -31, ZC = -45, ZD = -110;
function flat(mat, x0, x1, z0, z1, y) { const m = mesh(new THREE.PlaneGeometry(x1 - x0, z0 - z1), mat, scene, [(x0 + x1) / 2, y, (z0 + z1) / 2], [-Math.PI / 2, 0, 0], [1, 1, 1], false); m.receiveShadow = true; return m; }
for (const [za, zb] of [[ZA, ZB], [ZC, ZD]]) for (const s of [-1, 1]) {
  const L = za - zb;
  flat(noMat(slabTex.clone(), [1.2, L / 1.6]), s > 0 ? 6.0 : -8.4, s > 0 ? 8.4 : -6.0, za, zb, 0.186);
  flat(noMat(cobTex.clone(), [0.9, L / 0.9]), s > 0 ? 5.22 : -6.0, s > 0 ? 6.0 : -5.22, za, zb, 0.186);
  flat(noMat(cobTex.clone(), [1.1, L / 0.9]), s > 0 ? 8.4 : -9.48, s > 0 ? 9.48 : -8.4, za, zb, 0.186);
}
flat(noMat(asphTex, [1, 12]), -5, 5, 90, -200, 0.021);
{ const m = flat(noMat(asphTex.clone(), [10, 1]), -60, 60, CROSS[0][0], CROSS[0][1], 0.022); }

// --- Graffiti + Plakate auf den Erdgeschoss-Wänden ---
const TAGS = ['KIEZ', 'NK44', 'BERLIN', 'SOKO', 'RAW', 'ZAHN', 'LOVE', '1312?', 'ALI+MO', 'B-CREW', 'TOX', 'FUNKY'];
function graffTex(seedI) {
  return canvasTex(512, 256, (c) => {
    c.clearRect(0, 0, 512, 256);
    for (let k = 0; k < 4; k++) {
      const col = epick(['#e8463a', '#3aa0e8', '#f0d23a', '#9b4ae8', '#2ec27e', '#ff7ab8', '#ffffff', '#111111']);
      c.save(); c.translate(30 + er() * 380, 90 + er() * 130); c.rotate((er() - 0.5) * 0.4);
      c.font = `bold ${44 + er() * 40}px "DejaVu Sans"`; c.lineWidth = 7; c.strokeStyle = '#151515'; c.lineJoin = 'round';
      const t = epick(TAGS); c.strokeText(t, 0, 0); c.fillStyle = col; c.fillText(t, 0, 0); c.restore();
    }
    for (let k = 0; k < 3; k++) { c.fillStyle = epick(['#f7f3e6', '#ffd84a', '#ff8a65', '#9ad0ff']); const x = er() * 460, y = er() * 80; c.fillRect(x, y, 46, 64); c.fillStyle = '#222'; c.fillRect(x + 6, y + 8, 34, 8); c.fillRect(x + 6, y + 22, 26, 4); c.fillRect(x + 6, y + 30, 30, 4); }
  });
}
const gMats = Array.from({ length: 6 }, (_, i) => { const m = new THREE.MeshBasicMaterial({ map: graffTex(i), transparent: true }); m.userData.outlineParameters = { visible: false }; return m; });
for (const s of [-1, 1]) for (let z = 50; z > -100; z -= 4.2 + er() * 3) {
  if (CROSS.some(([a, b]) => z < a + 1 && z > b - 1)) continue;
  mesh(new THREE.PlaneGeometry(3.6, 1.8), epick(gMats), scene, [s * 9.47, 1.1, z], [0, -s * Math.PI / 2, 0], [1, 1, 1], false);
}

// --- Fahrrad ---
const TOR = new THREE.TorusGeometry(0.33, 0.03, 8, 24);
function bike(x, z, ry, col) {
  const g = new THREE.Group(); g.position.set(x, 0.18, z); g.rotation.y = ry; scene.add(g);
  const fr = M(col), blk = M('#1c1c1c');
  for (const dz of [-0.52, 0.52]) mesh(TOR, blk, g, [0, 0.35, dz], [0, Math.PI / 2, 0]);
  const tube = (a, b) => { const v = new THREE.Vector3(...b).sub(new THREE.Vector3(...a)); const m = mesh(CYL, fr, g, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2], [0, 0, 0], [0.025, v.length(), 0.025]); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), v.normalize()); };
  tube([0, 0.35, -0.52], [0, 0.42, -0.05]); tube([0, 0.42, -0.05], [0, 0.8, -0.15]); tube([0, 0.8, -0.15], [0, 0.82, 0.38]); tube([0, 0.42, -0.05], [0, 0.82, 0.38]); tube([0, 0.82, 0.38], [0, 0.35, 0.52]); tube([0, 0.35, -0.52], [0, 0.8, -0.15]);
  mesh(BOX, blk, g, [0, 0.86, -0.17], [0, 0, 0], [0.12, 0.05, 0.24]);
  mesh(BOX, blk, g, [0, 0.98, 0.36], [0, 0, 0], [0.5, 0.03, 0.03]); tube([0, 0.82, 0.38], [0, 0.98, 0.36]);
  if (er() < 0.5) mesh(BOX, M(epick(['#2b2b2b', '#8b5a2b', '#c0392b'])), g, [0, 0.72, -0.55], [0, 0, 0], [0.25, 0.2, 0.3]);
}
// --- Fahrradbügel ---
function rack(x, z, ry) { const g = new THREE.Group(); g.position.set(x, 0.18, z); g.rotation.y = ry; scene.add(g); const m = M('#9aa0a6'); mesh(CYL, m, g, [0, 0.4, -0.35], [0, 0, 0], [0.03, 0.8, 0.03]); mesh(CYL, m, g, [0, 0.4, 0.35], [0, 0, 0], [0.03, 0.8, 0.03]); mesh(CYL, m, g, [0, 0.8, 0], [Math.PI / 2, 0, 0], [0.03, 0.7, 0.03]); }
// --- Litfaßsäule ---
const posterTex = canvasTex(1024, 256, (c) => {
  const cols = ['#e74c3c', '#f1c40f', '#2980b9', '#8e44ad', '#16a085', '#e67e22', '#f7f3e6', '#2c3e50'];
  const words = ['KONZERT', 'FESTIVAL', 'KINO', 'SALE %', 'PARTY', 'THEATER', 'ZIRKUS', 'MUSEUM'];
  for (let i = 0; i < 8; i++) { c.fillStyle = cols[i]; c.fillRect(i * 128, 0, 128, 256); c.fillStyle = i === 6 ? '#222' : '#fff'; c.font = 'bold 22px "DejaVu Sans"'; c.fillText(words[i], i * 128 + 8, 60); c.fillRect(i * 128 + 10, 80, 90, 6); c.fillRect(i * 128 + 10, 96, 70, 6); c.beginPath(); c.arc(i * 128 + 64, 170, 34, 0, 7); c.fill(); }
});
function litfass(x, z) {
  const g = new THREE.Group(); g.position.set(x, 0.18, z); scene.add(g);
  mesh(new THREE.CylinderGeometry(0.62, 0.66, 0.35, 28), M('#2f5d3a'), g, [0, 0.17, 0]);
  const pm = new THREE.MeshToonMaterial({ color: 0xffffff, gradientMap: gm, map: posterTex });
  mesh(new THREE.CylinderGeometry(0.58, 0.58, 2.4, 28, 1, true), pm, g, [0, 1.55, 0]);
  mesh(new THREE.CylinderGeometry(0.68, 0.6, 0.2, 28), M('#2f5d3a'), g, [0, 2.85, 0]);
  mesh(new THREE.ConeGeometry(0.55, 0.45, 28), M('#2f5d3a'), g, [0, 3.18, 0]);
}
// --- Verteilerkasten (grau, voller Tags) ---
function ebox(x, z, s) { const g = new THREE.Group(); g.position.set(x, 0.18, z); scene.add(g); mesh(BOX, M('#9a9f98'), g, [0, 0.6, 0], [0, 0, 0], [0.45, 1.2, 0.9]); mesh(new THREE.PlaneGeometry(0.88, 1.1), epick(gMats), g, [-s * 0.235, 0.6, 0], [0, -s * Math.PI / 2, 0], [1, 1, 1], false); }
// --- Café ---
function cafeSet(x, z) {
  const g = new THREE.Group(); g.position.set(x, 0.18, z); scene.add(g);
  mesh(CYL, M('#ececec'), g, [0, 0.74, 0], [0, 0, 0], [0.36, 0.04, 0.36]); mesh(CYL, M('#333'), g, [0, 0.37, 0], [0, 0, 0], [0.04, 0.74, 0.04]);
  for (const a of [0, Math.PI]) { const cg = new THREE.Group(); cg.position.set(Math.sin(a) * 0.6, 0, Math.cos(a) * 0.6); cg.rotation.y = a; g.add(cg); const cm = M(epick(['#2e6b3f', '#b03a2e', '#c9c9c9'])); mesh(BOX, cm, cg, [0, 0.45, 0], [0, 0, 0], [0.42, 0.05, 0.4]); mesh(BOX, cm, cg, [0, 0.72, 0.19], [0.12, 0, 0], [0.42, 0.5, 0.04]); for (const sx of [-0.18, 0.18]) for (const sz of [-0.17, 0.17]) mesh(CYL, M('#444'), cg, [sx, 0.22, sz], [0, 0, 0], [0.015, 0.45, 0.015], false); }
  mesh(CYL, M('#ddd'), g, [0, 0.8, 0], [0, 0, 0], [0.05, 0.08, 0.05], false);
}
function umbrella(x, z, col) { const g = new THREE.Group(); g.position.set(x, 0.18, z); scene.add(g); mesh(CYL, M('#666'), g, [0, 1.2, 0], [0, 0, 0], [0.03, 2.4, 0.03]); mesh(new THREE.ConeGeometry(1.5, 0.55, 8), M(col), g, [0, 2.45, 0]); }
// --- Kundenstopper ---
function aboard(x, z, ry, txt) {
  const g = new THREE.Group(); g.position.set(x, 0.18, z); g.rotation.y = ry; scene.add(g);
  const t = canvasTex(128, 192, (c) => { c.fillStyle = '#1e2420'; c.fillRect(0, 0, 128, 192); c.fillStyle = '#fff'; c.font = 'bold 20px "DejaVu Sans"'; c.fillText(txt[0], 10, 40); c.font = '15px "DejaVu Sans"'; c.fillStyle = '#ffd84a'; c.fillText(txt[1], 10, 80); c.fillStyle = '#9fe0a8'; c.fillText(txt[2], 10, 110); c.fillStyle = '#fff'; c.fillText(txt[3], 10, 140); });
  const mt = new THREE.MeshToonMaterial({ color: 0xffffff, gradientMap: gm, map: t });
  for (const sd of [-1, 1]) { const p = mesh(BOX, M('#6b4a2a'), g, [0, 0.5, sd * 0.17], [sd * 0.2, 0, 0], [0.6, 0.95, 0.04]); mesh(new THREE.PlaneGeometry(0.5, 0.8), mt, p, [0, 0, sd * 0.6], [0, sd > 0 ? 0 : Math.PI, 0], [1 / 0.6 * 0.6, 1 / 0.95 * 0.95, 1], false); }
}
// --- Obstkisten vorm Kiosk ---
function crates(x, z, ry) {
  const g = new THREE.Group(); g.position.set(x, 0.18, z); g.rotation.y = ry; scene.add(g);
  mesh(BOX, M('#7a5a3a'), g, [0, 0.35, 0], [0, 0, 0], [0.6, 0.7, 2.2]);
  for (let i = 0; i < 4; i++) { const col = ['#e74c3c', '#f39c12', '#f1c40f', '#27ae60'][i]; mesh(BOX, M('#a8814f'), g, [0.05, 0.78, -0.82 + i * 0.55], [0.25, 0, 0], [0.55, 0.16, 0.5]); for (let k = 0; k < 5; k++) mesh(SPH, M(col), g, [-0.1 + (k % 3) * 0.12, 0.9, -0.95 + i * 0.55 + (k > 2 ? 0.2 : 0.05) + (k % 2) * 0.08], [0, 0, 0], [0.07, 0.07, 0.07], false); }
}
// --- Poller, Pflanzkübel, Briefkasten, Müllsäcke, Roller ---
function bollard(x, z) { const g = new THREE.Group(); g.position.set(x, 0.18, z); scene.add(g); mesh(CYL, M('#3b3f44'), g, [0, 0.45, 0], [0, 0, 0], [0.07, 0.9, 0.07]); mesh(CYL, M('#e8e6e0'), g, [0, 0.75, 0], [0, 0, 0], [0.075, 0.08, 0.075], false); }
function planter(x, z) { const g = new THREE.Group(); g.position.set(x, 0.18, z); scene.add(g); mesh(BOX, M('#8a8378'), g, [0, 0.3, 0], [0, 0, 0], [0.6, 0.6, 0.6]); for (let k = 0; k < 4; k++) mesh(SPH, M(epick(['#6f9a4a', '#5d8a3e', '#86b35a'])), g, [(er() - 0.5) * 0.3, 0.75 + er() * 0.2, (er() - 0.5) * 0.3], [0, 0, 0], [0.24, 0.26, 0.24]); if (er() < 0.6) for (let k = 0; k < 5; k++) mesh(SPH, M(epick(['#e84a8a', '#f4d03f', '#ffffff'])), g, [(er() - 0.5) * 0.4, 0.95, (er() - 0.5) * 0.4], [0, 0, 0], [0.05, 0.05, 0.05], false); }
function postbox(x, z, ry) { const g = new THREE.Group(); g.position.set(x, 0.18, z); g.rotation.y = ry; scene.add(g); mesh(CYL, M('#555'), g, [0, 0.5, 0], [0, 0, 0], [0.05, 1.0, 0.05]); mesh(BOX, M('#f2c230'), g, [0, 1.25, 0], [0, 0, 0], [0.42, 0.6, 0.32]); mesh(BOX, M('#222'), g, [0, 1.38, 0.165], [0, 0, 0], [0.26, 0.04, 0.02], false); }
function trash(x, z) { for (let k = 0; k < 3; k++) mesh(SPH, M(epick(['#1d1d1f', '#2a2c30', '#3a6ea5'])), scene, [x + (er() - 0.5) * 0.6, 0.38, z + (er() - 0.5) * 0.6], [0, er() * 3, 0], [0.32, 0.27, 0.3]); }
function scooter(x, z, ry, lying) {
  const g = new THREE.Group(); g.position.set(x, 0.18, z); g.rotation.set(0, ry, lying ? Math.PI / 2 - 0.1 : 0); if (lying) g.position.y = 0.24; scene.add(g);
  const c = M(epick(['#1abc9c', '#2ecc71', '#e74c3c'])); mesh(BOX, M('#222'), g, [0, 0.1, 0], [0, 0, 0], [0.16, 0.06, 0.9]); mesh(CYL, c, g, [0, 0.62, 0.42], [-0.12, 0, 0], [0.035, 1.1, 0.035]); mesh(BOX, M('#222'), g, [0, 1.15, 0.48], [0, 0, 0], [0.46, 0.04, 0.04]);
  for (const dz of [-0.42, 0.42]) mesh(CYL, M('#111'), g, [0, 0.1, dz], [0, 0, Math.PI / 2], [0.1, 0.05, 0.1]);
}
function pigeon(x, z, ry) { const g = new THREE.Group(); g.position.set(x, 0.2, z); g.rotation.y = ry; scene.add(g); mesh(SPH, M('#8d939c'), g, [0, 0.1, 0], [0, 0, 0], [0.08, 0.07, 0.13]); mesh(SPH, M('#6e7a8a'), g, [0, 0.18, 0.09], [0, 0, 0], [0.045, 0.045, 0.045]); mesh(BOX, M('#e08a3a'), g, [0, 0.17, 0.14], [0, 0, 0], [0.015, 0.015, 0.04], false); }

// --- Platzierung ---
// links (gegenüber): dicht
for (let z = 44; z > -100; z -= 3.4 + er() * 2.5) {
  if (CROSS.some(([a, b]) => z < a + 2 && z > b - 2)) continue;
  if (Math.abs(z - BUSZ) < 3.2 || Math.abs(z - SIRZ) < 1.2) continue;
  const r = er();
  if (r < 0.28) { rack(-5.6, z, 0); bike(-5.75, z + 0.1, (er() - 0.5) * 0.3, epick(['#c0392b', '#2471a3', '#111', '#f4f6f6', '#7d3c98', '#d4ac0d'])); }
  else if (r < 0.38) bollard(-5.45, z);
  else if (r < 0.48) trash(-5.8, z);
  else if (r < 0.56) scooter(-6.0, z, er() * 3, er() < 0.4);
  if (er() < 0.45) planter(-9.1, z + 1.2);
}
for (const [x, z] of [[-6.1, 4], [-6.1, -38.5], [-6.3, 40]]) litfass(x, z);
// Café-Terrasse links (gegenüber vom Start)
for (let i = 0; i < 4; i++) cafeSet(-8.1 + (i % 2) * 0.2, 27 - i * 2.1);
umbrella(-8.1, 26, '#b03a2e'); umbrella(-8.1, 21.8, '#f4f1e8');
aboard(-6.9, 30, Math.PI / 2, ['CAFÉ', 'Latte 3,20', 'Croissant', 'Heute: Kuchen']);
crates(-8.9, -8, 0); aboard(-6.7, -5, Math.PI / 2, ['KIOSK', 'Döner 7,50', 'Cola 1,50', 'Pfand!']);
for (let i = 0; i < 7; i++) pigeon(-6.4 + er() * 1.2, 10 + er() * 4, er() * 6);
// rechts (unsere Seite): nur an der Hauswand (x ≥ 8.75) und dünn an der Bordsteinkante
for (let z = 46; z > -95; z -= 3.6 + er() * 2.8) {
  if (CROSS.some(([a, b]) => z < a + 2 && z > b - 2)) continue;
  if (Math.abs(z - ENZ) < 6.5) continue;
  const r = er();
  if (r < 0.34) bike(9.15, z, (er() - 0.5) * 0.2, epick(['#c0392b', '#2471a3', '#111', '#f4f6f6', '#7d3c98', '#27ae60']));
  else if (r < 0.48) planter(9.1, z);
  else if (r < 0.58) ebox(9.2, z, 1);
  else if (r < 0.66) trash(9.1, z);
  if (er() < 0.3) bollard(5.35, z + 1.5);
}
litfass(8.95, 14); postbox(9.25, -3, -Math.PI / 2); aboard(8.8, -17, -Math.PI / 2, ['DÖNER', 'Teller 9,90', 'Dürüm 8', 'Ayran 2']); crates(9.05, -21, 0);
scooter(-5.9, 16, 0.2, false); scooter(-6.0, -24, 2.6, true);
flushMerged();

// --- mehr Passanten (gegenüber + an der Hauswand) ---
const SKINS = ['#f0c8a8', '#c58c63', '#f2d0b5', '#7a4a2c', '#e9be9c', '#d6a47e', '#a86f48', '#9a6440', '#e8b693'];
const TOPS = ['#c0392b', '#2471a3', '#f39c12', '#27ae60', '#8e44ad', '#ecf0f1', '#2c3e50', '#d35400', '#16a085', '#f1c40f', '#7f8c8d', '#e84393'];
const HAIRS = ['#111', '#3a2a1a', '#6b4a2a', '#c97a3a', '#e2c26c', '#9a9a9a'];
const STY = ['long', 'short', 'cap', 'buzz', 'quiff'];
const EXTRA = [
  [-6.5, z1 + 14, -1, 1.1, 1], [-8.4, z1 - 30, 1, 1.0, 1], [-5.9, z1 - 36, 1, 1.2, 1], [-7.7, z1 + 20, -1, 0.9, 1], [8.95, z1 - 26, 0, 0, 1], [-8.2, z1 - 6, 0, 0, 1],
  [-6.2, z2 - 24, 1, 0.9, 2], [-8.6, z2 - 30, -1, 0.8, 2], [-6.9, z2 + 6, 1, 1.0, 2], [8.9, z2 - 20, 0, 0, 2], [-7.6, z2 - 38, 1, 0.9, 2], [-5.8, z2 - 7, 0, 0, 2],
];
EXTRA.forEach((p, i) => {
  const o = { skin: epick(SKINS), hair: epick(HAIRS), top: epick(TOPS), pants: epick(['#2c3e66', '#3b3b3b', '#555', '#2b2b2b', '#dcd6c8', '#46597a']), hairStyle: epick(STY), backpack: er() < 0.3 };
  const ped = { x: p[0], z: p[1], dir: p[2], v: p[3], grp: p[4], ph: (10 + i) * 0.77, P: person(o), phn: null };
  ped.phn = phoneFor(ped.P); ped.phn.sc.material = basic('#dde9f7'); PEDS.push(ped);
});

const W1Z = camZ(EV.ALERT) - 5.2, W2Z = camZ(LS(22)) - 8.5;

// ---------- Alis Hand + Handy ----------
const hand = new THREE.Group(); camera.add(hand);
const phone = new THREE.Group(); hand.add(phone);
boxM(M('#111214'), phone, [0, 0, 0], [0.075, 0.155, 0.009]);
const scr = canvasMat(300, 620);
mesh(new THREE.PlaneGeometry(0.068, 0.146), scr.m, phone, [0, 0, 0.0052], [0, 0, 0], [1, 1, 1], false);
const sk = M('#b98458');
mesh(SPH, sk, hand, [0.006, -0.03, -0.022], [0, 0, 0], [0.05, 0.065, 0.025]);
mesh(new THREE.CapsuleGeometry(0.012, 0.045, 4, 8), sk, hand, [-0.045, 0.0, 0.0], [0, 0, -0.5]);
for (let i = 0; i < 4; i++) mesh(new THREE.CapsuleGeometry(0.011, 0.03, 4, 8), sk, hand, [0.043, 0.03 - i * 0.024, 0.002], [0, 0, 1.4]);
mesh(new THREE.CapsuleGeometry(0.045, 0.3, 4, 10), M('#24324a'), hand, [0.06, -0.21, -0.05], [0.35, 0, 0.35]);

const RULES = [
  [EV.R1, 'REGEL 1', 'Die Warnung ging NUR an dein Handy. Schau niemanden an.'],
  [EV.R2, 'REGEL 2', 'Der Mann an der Bushaltestelle hat dein Foto. Dreh dich NICHT um.'],
  [EV.R3, 'REGEL 3', 'Die Männer bei Mama sind NICHT von der Stadt. Geh in die U-Bahn. JETZT.'],
  [EV.R4, 'REGEL 4', 'Er IST Polizist. Genau deshalb: Geh NICHT mit ihm.'],
  [EV.R5, 'REGEL 5', 'Ali. Ich bin’s. Papa. Vertrau ihm NICHT.'],
];
const clockStr = (T, sec = true) => { const s = Math.floor(11 * 3600 + (T - EV.SIREN1)); const h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, ss = s % 60; return `${h}:${String(m).padStart(2, '0')}` + (sec ? ':' + String(ss).padStart(2, '0') : ''); };
function screenMode(T) {
  if (T >= EV.RING && T < EV.CALL) return 'ring';
  if (T >= EV.CALL && T < EV.DROP) return 'call' + Math.floor(T - EV.CALL);
  if (T >= EV.DROP && T < EV.R3) return 'drop';
  let r = null; for (const R of RULES) if (T >= R[0]) r = R;
  if (r) return 'rule' + r[1];
  if (T >= EV.ALERT) return 'warn';
  return 'lock' + clockStr(T, false);
}
function drawScreen(T) {
  const mode = screenMode(T); if (scr.key === mode) return; scr.key = mode;
  const x = scr.x, w = 300, h = 620;
  const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#1d3a4f'); g.addColorStop(1, '#0f1d2a'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.textAlign = 'center'; x.fillStyle = '#fff';
  if (mode.startsWith('lock') || mode.startsWith('rule')) {
    x.font = 'bold 70px "DejaVu Sans"'; x.fillText(clockStr(T, false), w / 2, 140); x.font = '22px "DejaVu Sans"'; x.fillText('Donnerstag, 10. Dezember', w / 2, 178);
  }
  if (mode === 'warn') {
    x.fillStyle = '#d32b20'; x.fillRect(0, 0, w, 120); x.fillStyle = '#fff'; x.font = 'bold 30px "DejaVu Sans"'; x.fillText('⚠ NOTFALL-', w / 2, 50); x.fillText('WARNUNG', w / 2, 92);
    faceIcon(x, w / 2, 230, 62); x.fillStyle = '#fff'; x.font = 'bold 30px "DejaVu Sans"'; x.fillText('GESUCHT:', w / 2, 352); x.fillText('ALI HAMDAN, 16', w / 2, 392);
    x.font = '19px "DejaVu Sans"'; x.fillStyle = '#cdd5de'; x.textAlign = 'left'; wrap(x, 'Hinweise an jede Polizeidienststelle. Nicht ansprechen.', 22, 440, w - 44, 26);
  }
  if (mode === 'ring' || mode.startsWith('call') || mode === 'drop') {
    x.fillStyle = '#3d4b58'; x.beginPath(); x.arc(w / 2, 190, 64, 0, 7); x.fill(); x.fillStyle = '#fff'; x.font = 'bold 60px "DejaVu Sans"'; x.fillText('M', w / 2, 212);
    x.font = 'bold 40px "DejaVu Sans"'; x.fillText('Mama ❤', w / 2, 310);
    x.font = '24px "DejaVu Sans"'; x.fillStyle = mode === 'drop' ? '#ff6b5e' : '#c9d3dc';
    x.fillText(mode === 'ring' ? 'ruft an …' : mode === 'drop' ? 'Anruf beendet' : '0:0' + mode.slice(4), w / 2, 350);
    if (mode !== 'drop') { x.fillStyle = '#e0352b'; x.beginPath(); x.arc(w / 2 + (mode === 'ring' ? 70 : 0), 520, 38, 0, 7); x.fill(); if (mode === 'ring') { x.fillStyle = '#2fbf4a'; x.beginPath(); x.arc(w / 2 - 70, 520, 38, 0, 7); x.fill(); } }
  }
  if (mode.startsWith('rule')) {
    let r = null; for (const R of RULES) if (T >= R[0]) r = R;
    x.fillStyle = 'rgba(40,46,54,0.95)'; x.beginPath(); x.roundRect(14, 220, w - 28, 190, 16); x.fill();
    x.textAlign = 'left'; x.fillStyle = '#c9cfd6'; x.font = '16px "DejaVu Sans"'; x.fillText('? UNBEKANNTE NUMMER · jetzt', 28, 248);
    x.fillStyle = '#ffd23f'; x.font = 'bold 28px "DejaVu Sans"'; x.fillText(r[1], 28, 286);
    x.fillStyle = '#fff'; x.font = '19px "DejaVu Sans"'; wrap(x, r[2], 28, 318, w - 60, 25);
  }
  scr.t.needsUpdate = true;
}
const PW = [[EV.ALERT - 0.4, LE(5) + 0.2], [EV.R1 - 0.3, LE(7) + 0.2], [EV.R2 - 0.3, LE(11) - 0.2], [EV.RING - 0.3, LE(19) + 0.1], [EV.R4 - 0.3, LE(24)], [EV.R5 - 0.3, END + 1]];
const phoneUp = T => { let v = 0; for (const [a, b] of PW) v = Math.max(v, seg(T, a, a + 0.35) * (1 - seg(T, b, b + 0.35))); return v; };

// ---------- Figuren-Animation ----------
const mouthOf = (k, T) => { const a = MOUTHS[k]; if (!a) return 0; const f = T * FPS, i = Math.floor(f); return lerp(a[i] || 0, a[i + 1] || 0, f - i); };
const speaking = (k, T) => SUBS.some(s => s[3] === k && T > s[0] && T < s[1]);
function faceYaw(fromX, fromZ, toX, toZ) { return Math.atan2(toX - fromX, toZ - fromZ); }
function phoneArm(P, amt, show = 0) {
  if (amt <= 0) return; const A = P.arms[1];
  A.sh.rotation.x = lerp(A.sh.rotation.x, lerp(-0.95, -1.45, show), amt); A.sh.rotation.z = lerp(A.sh.rotation.z, lerp(0.25, 0.05, show), amt);
  A.el.rotation.x = lerp(A.el.rotation.x, lerp(-1.25, -0.25, show), amt);
}
function animateChars(T) {
  const cz = camZ(T), v = vAt(T), run = clamp((v - 2) / 2.5, 0, 1);
  // Mohamed
  const mz = cz - 0.35 - 0.25 * run, d = distAt(T);
  const still = v < 0.25;
  const toAli = faceYaw(MOHX, mz, CAMX, cz);
  const ry = still ? toAli * 0.7 + Math.PI * 0.3 : Math.PI;
  const mph1 = seg(T, EV.ALERT + 0.6, EV.ALERT + 1.0) * (1 - seg(T, EV.SIRENSTOP + 0.4, EV.SIRENSTOP + 0.8));
  const mph2 = seg(T, EV.MPHONE2, EV.MPHONE2 + 0.4) * (1 - seg(T, LE(21) + 0.2, LE(21) + 0.6));
  const show = Math.max(seg(T, LS(4) + 0.8, LS(4) + 1.2) * (1 - seg(T, LE(4) + 0.3, LE(4) + 0.7)), seg(T, LS(21) + 1.0, LS(21) + 1.4) * (1 - seg(T, LE(21), LE(21) + 0.4)));
  const ph = Math.max(mph1, mph2);
  const talk = speaking('M', T);
  const hY = still ? 0 : (talk ? 0.75 : 0.15) * (1 - run);
  const shocked = T > EV.SIRENSTOP ? 1 : 0;
  pose(MOH, { x: MOHX, z: mz, ry: show > 0.5 ? toAli : ry, phase: d / 1.3 * Math.PI * 2 + 0.9, amp: still ? 0 : (0.8 + 0.8 * run), headY: hY * (1 - ph), headX: -0.5 * ph * (1 - show) + (T > EV.SIRENSTOP + 1 && T < EV.SIRENSTOP + 3.5 ? -0.1 : 0),
    lookX: talk ? 0.5 : 0, lookY: -0.8 * ph * (1 - show), eyeS: 1 + 0.18 * shocked, brow: 0.6 * shocked + 0.5 * run, blink: blinkAt(T, 0.7) && !talk, mouth: mouthOf('M', T), lean: 0.12 * run });
  phoneArm(MOH, ph, show); mPh.g.visible = ph > 0.02;
  mPh.g.rotation.set(lerp(-1.2, -0.15, show), lerp(0, Math.PI, show), 0);
  drawMScreen(T < EV.SIREN2 ? 'test' : 'wanted');
  // Frau 1 (starrt)
  const w1stare = seg(T, EV.SIRENSTOP + 0.6, EV.SIRENSTOP + 1.2) * (1 - seg(T, EV.WALK2 + 3, EV.WALK2 + 4));
  const w1ph = seg(T, EV.SIREN1 + 0.8, EV.SIREN1 + 1.3) * (1 - seg(T, EV.SIRENSTOP + 0.2, EV.SIRENSTOP + 0.6));
  const w1yaw = faceYaw(8.85, W1Z, CAMX, cz);
  pose(W1, { x: 8.85, z: W1Z, ry: lerp(-Math.PI / 2, w1yaw, w1stare), headX: -0.5 * w1ph, lookY: -0.8 * w1ph, eyeS: 1 + 0.1 * w1stare, blink: blinkAt(T, 0.2) && w1stare < 0.5 });
  phoneArm(W1, w1ph); W1.arms[1].el.children.length;
  // Frau 2 (zeigt)
  const w2yaw = faceYaw(8.9, W2Z, CAMX, cz);
  const w2ph = seg(T, EV.SIREN2 + 0.6, EV.SIREN2 + 1.0) * (1 - seg(T, LS(22) - 0.6, LS(22) - 0.2));
  const w2pt = seg(T, LS(22) - 0.2, LS(22) + 0.2) * (1 - seg(T, LE(22) + 0.6, LE(22) + 1.0));
  pose(W2, { x: 8.9, z: W2Z, ry: T > LS(22) - 0.8 ? w2yaw : -Math.PI / 2 + 0.3, headX: -0.5 * w2ph, lookY: -0.8 * w2ph, eyeS: 1 + 0.25 * w2pt, brow: w2pt, mouth: mouthOf('W', T), point: w2pt, blink: false });
  phoneArm(W2, w2ph);
  // Passanten
  for (const p of PEDS) {
    const stopA = p.grp === 1 ? EV.SIREN1 + 0.5 : EV.SIREN2 + 0.4, stopB = p.grp === 1 ? EV.SIRENSTOP + 1.5 : END + 9;
    const walked = Math.min(T, stopA) + Math.max(0, T - stopB);
    const z = p.z + p.dir * p.v * walked; const moving = p.v > 0 && (T < stopA || T > stopB + 0.4);
    const ph = seg(T, stopA + 0.2, stopA + 0.6) * (1 - seg(T, stopB - 0.4, stopB));
    const stare = p.grp === 2 ? seg(T, EV.MPHONE2 + 2.5 + p.ph * 0.4, EV.MPHONE2 + 3.1 + p.ph * 0.4) : 0;
    const base = p.dir > 0 ? 0 : p.dir < 0 ? Math.PI : (p.x > 0 ? -Math.PI / 2 : Math.PI / 2);
    pose(p.P, { x: p.x, z, ry: lerp(base, faceYaw(p.x, z, CAMX, cz), stare), phase: p.v * walked / 1.3 * Math.PI * 2 + p.ph, amp: moving ? 0.8 : 0, headX: -0.55 * ph * (1 - stare), lookY: -0.8 * ph * (1 - stare), eyeS: 1 + 0.2 * stare, brow: 0.6 * stare, blink: blinkAt(T, p.ph) && ph < 0.5 });
    phoneArm(p.P, ph * (1 - stare * 0.6)); p.phn.g.visible = ph > 0.05;
  }
  // Der Mann (grauer Mantel)
  let mx = BUSX + 0.15, mzz = BUSZ, mry = Math.PI / 2, mamp = 0, mph = 0, sit = 1, my = 0.18, vis = true;
  const up = seg(T, LS(12) + 1.0, LS(12) + 1.6);
  sit = 1 - up;
  if (T > LS(12) + 1.6) { const u = clamp((T - (LS(12) + 1.6)) / (EV.RUN + 4 - (LS(12) + 1.6)), 0, 1); mx = lerp(BUSX + 0.15, 1.5, u); mzz = lerp(BUSZ, BUSZ - 6, u); mamp = 0.9; mph = (T - LS(12)) * 1.4 * Math.PI; mry = Math.atan2(1.5 - BUSX, -6); }
  if (T > LS(13) - 0.2 && T < LE(13) + 0.3) { mamp = 0.3; }
  if (T > EV.RUNEND) vis = false;
  if (T > EV.ARRIVE - 2.6) { vis = true; mx = 7.55; mzz = ENZ - 0.9; mry = 0; mamp = 0; my = lerp(-1.75, 0.18, seg(T, EV.ARRIVE - 2.6, EV.ARRIVE - 0.7)); sit = 0; }
  MAN.root.visible = vis;
  const atEnd = T > EV.ARRIVE - 2.6;
  pose(MAN, { x: mx, y: my, z: mzz, ry: mry, phase: mph, amp: mamp, headY: atEnd ? 0 : (T < LS(12) + 1 ? -0.9 : 0), lookX: atEnd ? 0 : -0.6, eyeS: 0.9, blink: blinkAt(T, 1.9), mouth: mouthOf('X', T), brow: -0.3 });
  if (sit > 0) {
    MAN.hips.position.y = lerp(MAN.hips.position.y, 0.55, sit); MAN.chest.rotation.x = 0.05 * sit;
    MAN.legs.forEach((L, i) => { L.th.rotation.x = -1.45 * sit; L.kn.rotation.x = 1.5 * sit; L.th.rotation.z = (i ? 1 : -1) * 0.1 * sit; });
    MAN.root.position.x += -0.42 * sit;
  }
  if (atEnd && T > EV.ARRIVE + 0.2 && T < LE(23) + 0.6) { // zeigt Marke
    const A = MAN.arms[1], u = seg(T, LS(23) + 1.6, LS(23) + 2.1) * (1 - seg(T, LE(23) + 0.2, LE(23) + 0.6)); A.sh.rotation.x = -1.2 * u; A.el.rotation.x = -0.6 * u - 0.25;
  }
  badge.visible = atEnd && T > LS(23) + 1.6 && T < LE(23) + 0.6;
  // Autos
  movingCar.position.set(-2.2, 0, cz - 70 + T * 6);
  movingCar2.position.set(2.0, 0, cz + 50 - T * 7);
}
const badge = new THREE.Group(); MAN.arms[1].el.add(badge); badge.position.set(0, -0.36, 0.06); badge.rotation.set(-1.2, 0, 0);
boxM(M('#2a1d14'), badge, [0, 0, 0], [0.1, 0.13, 0.015]);
mesh(new THREE.CircleGeometry(0.035, 6), M('#d8b43a'), badge, [0, 0.01, 0.009], [0, 0, 0], [1, 1, 1], false);

// ---------- Kamera (POV) ----------
const headPos = P => { const v = new THREE.Vector3(); P.head.getWorldPosition(v); return v; };
function targetPos(name, T) {
  const cz = camZ(T), y = 1.8;
  switch (name) {
    case 'F': return new THREE.Vector3(CAMX - 0.6, 1.55, cz - 12);
    case 'FL': return new THREE.Vector3(5.6, 1.55, cz - 5);
    case 'MO': return headPos(MOH).add(new THREE.Vector3(0, -0.22, 0));
    case 'MP': { const v = new THREE.Vector3(); mPh.g.getWorldPosition(v); return v; }
    case 'SI': return new THREE.Vector3(SIRX, 9.5, SIRZ);
    case 'W1': return headPos(W1);
    case 'W2': return headPos(W2);
    case 'BS': return headPos(MAN);
    case 'BK': return new THREE.Vector3(1.0, 1.4, cz + 14);
    case 'EN': return MAN.root.visible ? headPos(MAN).add(new THREE.Vector3(0, -0.1, 0)) : new THREE.Vector3(7.6, 1.5, ENZ - 1);
    case 'CR': return new THREE.Vector3(-6, 1.6, cz - 10);
  }
}
function angTo(p, cx, cy, cz) { const dx = p.x - cx, dy = p.y - cy, dz = p.z - cz; return [Math.atan2(dx, dz), Math.atan2(dy, Math.hypot(dx, dz))]; }
const PH = 'PH';
const KEYS = [
  [0, 'FL', 64], [EV.SIREN1, 'FL', 64], [EV.SIREN1 + 1.1, 'SI', 58], [EV.ALERT - 0.7, 'SI', 58], [EV.ALERT, PH, 66],
  [LS(4), PH, 66], [LS(4) + 0.5, 'MO', 62], [LS(4) + 1.4, 'MP', 46], [LE(4) + 0.1, 'MP', 46], [LS(5) + 0.5, 'MO', 60], [LE(5), 'MO', 60],
  [EV.SIRENSTOP + 0.3, 'MO', 60], [EV.SIRENSTOP + 1.0, 'CR', 64], [EV.R1 - 0.3, 'CR', 64], [EV.R1 + 0.3, PH, 66], [LE(7), PH, 66],
  [LS(8) + 0.4, 'W1', 54], [LE(8) + 0.3, 'W1', 46], [LS(9) + 0.6, 'F', 64], [EV.R2 - 0.3, 'F', 64], [EV.R2 + 0.3, PH, 66], [LE(11) - 0.5, PH, 66],
  [EV.TURNBUS + 0.5, 'BS', 52], [LS(12) + 0.8, 'BS', 46], [LE(13), 'BS', 44], [LS(14) + 0.1, 'MO', 64],
  [EV.RUN + 0.5, 'F', 72], [EV.RUN + 2.2, 'F', 72], [EV.RUN + 2.7, 'BK', 72], [EV.RUN + 3.5, 'BK', 72], [EV.RUNEND - 0.5, 'F', 70], [EV.RUNEND + 0.4, 'MO', 64],
  [EV.RING, 'MO', 64], [EV.RING + 0.5, PH, 66], [LE(19) - 0.3, PH, 66], [LS(20) + 0.2, 'MO', 64], [EV.WALK3 + 0.6, 'F', 68], [EV.SIREN2 + 0.2, 'F', 66],
  [EV.MPHONE2 + 0.3, 'MO', 60], [LS(21) + 1.3, 'MP', 46], [LE(21) - 0.3, 'MP', 46], [LS(22) - 0.4, 'W2', 56], [LE(22), 'W2', 54],
  [EV.RUN2 + 0.4, 'F', 72], [EV.ARRIVE - 0.9, 'EN', 58], [LS(23), 'EN', 52], [EV.R4 + 0.2, PH, 66], [LE(24) - 0.3, PH, 66],
  [LS(25), 'MO', 62], [LE(25), 'MO', 62], [LS(26) + 0.4, 'EN', 54], [LE(29), 'EN', 44], [EV.R5 + 0.3, PH, 66], [LS(30) - 0.2, PH, 66],
  [LS(30) + 0.2, 'MO', 60], [LE(30), 'MO', 60], [LS(31) - 0.1, PH, 64], [LE(31) + 0.1, PH, 60], [EV.VOTE, 'EN', 50], [END, 'EN', 46],
];
function dirOf(name, T, cx, cy, cz) {
  if (name === PH) { const f = angTo(targetPos('F', T), cx, cy, cz); return [f[0], -0.3]; }
  return angTo(targetPos(name, T), cx, cy, cz);
}
function cameraAt(T) {
  const cz = camZ(T), v = vAt(T), run = clamp((v - 2) / 2.5, 0, 1), d = distAt(T);
  const stepPh = d / 0.75 * Math.PI;
  const bob = Math.abs(Math.sin(stepPh)) * (0.025 + 0.05 * run) * clamp(v / 1.2, 0, 1);
  const cx = CAMX + Math.sin(stepPh / 2) * 0.03 * clamp(v, 0, 1), cy = 1.8 + bob - 0.04 * run;
  let i = 0; while (i < KEYS.length - 2 && T > KEYS[i + 1][0]) i++;
  const [t0, n0, f0] = KEYS[i], [t1, n1, f1] = KEYS[i + 1]; const u = ease((T - t0) / Math.max(0.001, t1 - t0));
  const a0 = dirOf(n0, T, cx, cy, cz), a1 = dirOf(n1, T, cx, cy, cz);
  let dy = a1[0] - a0[0]; while (dy > Math.PI) dy -= 2 * Math.PI; while (dy < -Math.PI) dy += 2 * Math.PI;
  const yaw = a0[0] + dy * u, pitch = lerp(a0[1], a1[1], u), fov = Math.max(54, lerp(f0, f1, u) + 4);
  const shake = (Math.sin(T * 23.1) + Math.sin(T * 17.3)) * 0.006 * run + (T > EV.ARRIVE - 0.4 && T < EV.ARRIVE + 0.3 ? Math.sin(T * 40) * 0.01 : 0);
  camera.position.set(cx, cy, cz);
  camera.rotation.order = 'YXZ'; camera.rotation.set(pitch + shake, yaw + Math.PI, Math.sin(stepPh / 2) * 0.012 * clamp(v, 0, 2));
  camera.fov = fov; camera.updateProjectionMatrix();
  const up = phoneUp(T), vib = [EV.ALERT, EV.R1, EV.R2, EV.R3, EV.R4, EV.R5, EV.SIREN1 + 0.6, EV.SIREN2 + 0.5].some(a => T > a && T < a + 0.45) || (T > EV.RING && T < EV.CALL && (T - EV.RING) % 0.9 < 0.4) ? Math.sin(T * 120) * 0.004 : 0;
  hand.position.set(0.03 + vib, lerp(-0.45, -0.105, ease(up)) - 0.02 * run, -0.4);
  hand.rotation.set(lerp(-0.35, 0.0, up), 0.05, -0.06 + vib * 4);
  hand.visible = up > 0.02;
  drawScreen(T);
}

// ---------- Overlays ----------
const $ = id => document.getElementById(id);
const COL = { A: '#ffffff', M: '#ffd84a', X: '#ff9ad5', W: '#ff9ad5', P: '#8fe3ff' };
function overlays(T) {
  $('hud').textContent = 'BERLIN-NEUKÖLLN · DO ' + clockStr(T);
  $('hud').style.display = T < EV.VOTE ? 'block' : 'none';
  let cur = null; for (const r of SUBS) if (T >= r[0] && T < r[1]) cur = r;
  const sub = $('sub'); sub.style.display = cur && T < EV.VOTE ? 'block' : 'none';
  if (cur) { sub.textContent = cur[2]; sub.style.color = COL[cur[3]]; sub.style.transform = `translateX(-50%) scale(${1 + 0.1 * (1 - ease((T - cur[0]) / 0.12))})`; }
  // Warnung
  const wa = $('warn'), wv = seg(T, EV.ALERT, EV.ALERT + 0.25) * (1 - seg(T, EV.ALERT + 6.5, EV.ALERT + 6.8));
  wa.style.display = wv > 0.01 ? 'block' : 'none'; wa.style.opacity = wv; wa.style.transform = `translateY(${(1 - wv) * -200}px)`;
  // Regel
  let n = null; for (const r of RULES) if (T >= r[0] && T < r[0] + 4.6) n = r;
  const no = $('note');
  if (n) { const s = ease((T - n[0]) / 0.25) * (1 - ease((T - (n[0] + 4.35)) / 0.25)); no.style.display = 'block'; no.style.opacity = s; no.style.transform = `translateY(${(1 - s) * -260}px)`; no.querySelector('.title').textContent = n[1]; no.querySelector('.body').innerHTML = n[2].replace(/(NICHT|NUR|JETZT|IST)/g, '<b style="color:#ff4b3e">$1</b>'); }
  else no.style.display = 'none';
  // Anruf
  const ca = $('call'); const cv = T >= EV.RING && T < EV.DROP + 1.2;
  ca.style.display = cv ? 'flex' : 'none';
  if (cv) { ca.querySelector('.st').textContent = T < EV.CALL ? 'Eingehender Anruf …' : T < EV.DROP ? 'Anruf · 0:' + String(Math.floor(T - EV.CALL)).padStart(2, '0') : 'Anruf beendet'; ca.querySelector('.st').style.color = T >= EV.DROP ? '#ff6b5e' : '#9fe0a8';
    ca.querySelectorAll('.wave i').forEach((e, k) => e.style.height = (T >= EV.CALL && T < EV.DROP ? 8 + 40 * (MOUTHS.P[Math.floor(T * FPS)] || 0) * (0.5 + 0.5 * Math.sin(k * 1.7 + T * 9)) : 6) + 'px'); }
  // Abstimmung
  const vo = $('vote');
  if (T >= EV.VOTE) { vo.style.display = 'block'; const v = ease((T - EV.VOTE) / 0.35); vo.style.opacity = v; vo.querySelector('.panel').style.transform = `scale(${0.9 + 0.1 * v})`; const p = 1 + 0.03 * Math.sin((T - EV.VOTE) * 6); vo.querySelectorAll('.btn').forEach(e => e.style.transform = `scale(${p})`); }
  else vo.style.display = 'none';
}

window.renderAt = (T) => {
  animateChars(T); cameraAt(T); overlays(T);
  sun.position.copy(camera.position).add(SUN_OFF); sun.target.position.copy(camera.position);
  renderer.setRenderTarget(rt); effect.render(scene, camera);
  renderer.setRenderTarget(null); renderer.render(postScene, postCam);
  return true;
};
window.ready = true;
