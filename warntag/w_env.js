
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
scooter(5.55, 8, 0.2, false); scooter(5.6, -24, 2.6, true);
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
