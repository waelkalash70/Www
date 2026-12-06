
// =========================================================
//   SZENE
// =========================================================
const L = n => LST[n - 1], LE = n => LST[n - 1] + LEN[n - 1];
const FPS = 30;

// ---------- Raum ----------
const ROOM = new THREE.Group(); scene.add(ROOM);
const floorTex = canvasTex(512, 512, (c) => {
  c.fillStyle = '#e9eef0'; c.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { c.fillStyle = (i + j) % 2 ? '#e1e8ec' : '#edf2f3'; c.fillRect(i * 128 + 3, j * 128 + 3, 122, 122); }
  c.strokeStyle = '#b8c6cf'; c.lineWidth = 5; for (let i = 0; i <= 4; i++) { c.beginPath(); c.moveTo(i * 128, 0); c.lineTo(i * 128, 512); c.stroke(); c.beginPath(); c.moveTo(0, i * 128); c.lineTo(512, i * 128); c.stroke(); }
});
floorTex.wrapS = floorTex.wrapT = THREE.RepeatWrapping; floorTex.repeat.set(4, 4);
mesh(new THREE.PlaneGeometry(8, 8), noLine(new THREE.MeshToonMaterial({ map: floorTex, gradientMap: gm })), ROOM, [0.3, 0, -1], [-Math.PI / 2, 0, 0], [1, 1, 1], false);
// Wände
const WALL_LO = '#8fd3bd', WALL_HI = '#d4f1e5', TRIM = '#ffffff';
function wall(w, h, p, r, col) { return mesh(new THREE.PlaneGeometry(w, h), noLine(M(col)), ROOM, p, r, [1, 1, 1], false); }
wall(6, 1.0, [0.3, 0.5, -2.62], [0, 0, 0], WALL_LO); wall(6, 2.0, [0.3, 2.0, -2.62], [0, 0, 0], WALL_HI);
mesh(BOX, M(TRIM), ROOM, [0.3, 1.0, -2.6], [0, 0, 0], [6, 0.06, 0.05]); mesh(BOX, M(TRIM), ROOM, [0.3, 0.06, -2.6], [0, 0, 0], [6, 0.12, 0.04]);
wall(4, 1.0, [-2.5, 0.5, -0.6], [0, Math.PI / 2, 0], WALL_LO); wall(4, 2.0, [-2.5, 2.0, -0.6], [0, Math.PI / 2, 0], WALL_HI);
mesh(BOX, M(TRIM), ROOM, [-2.48, 1.0, -0.6], [0, 0, 0], [0.05, 0.06, 4]);
wall(6, 4, [0.3, 3.0, 2.0], [0, Math.PI, 0], WALL_HI);
mesh(new THREE.PlaneGeometry(6, 5), noLine(M('#ffffff')), ROOM, [0.3, 3.0, -0.6], [Math.PI / 2, 0, 0], [1, 1, 1], false);
// rechte Wand mit Tür (Tür bei z −0.9, Breite 0.95)
const RX = 3.0, DZ = -0.9, DW = 0.95, DH = 2.1;
function rwall(z0, z1, y0, y1, col) { wall(z1 - z0, y1 - y0, [RX, (y0 + y1) / 2, (z0 + z1) / 2], [0, -Math.PI / 2, 0], col); }
rwall(-2.62, DZ - DW / 2, 0, 1, WALL_LO); rwall(-2.62, DZ - DW / 2, 1, 3, WALL_HI); rwall(DZ + DW / 2, 2.0, 0, 1, WALL_LO); rwall(DZ + DW / 2, 2.0, 1, 3, WALL_HI);
rwall(DZ - DW / 2, DZ + DW / 2, DH, 3, WALL_HI);
for (const dz of [-DW / 2, DW / 2]) mesh(BOX, M(TRIM), ROOM, [RX - 0.02, DH / 2, DZ + dz], [0, 0, 0], [0.12, DH, 0.08]);
mesh(BOX, M(TRIM), ROOM, [RX - 0.02, DH, DZ], [0, 0, 0], [0.12, 0.08, DW + 0.08]);
// Flur hinter der Tür (warmes Licht) + Mamas Schatten
const HALL = '#ffe2a8';
{ const g = grp(ROOM, [RX + 1.3, 0, DZ]);
  mesh(new THREE.PlaneGeometry(2.6, 3), noLine(new THREE.MeshBasicMaterial({ color: '#f6d28a' })), g, [0, 0.001, 0], [-Math.PI / 2, 0, 0], [1, 1, 1], false);
  mesh(new THREE.PlaneGeometry(3, 3), noLine(new THREE.MeshBasicMaterial({ color: HALL })), g, [1.2, 1.5, 0], [0, -Math.PI / 2, 0], [1, 1, 1], false);
  mesh(new THREE.PlaneGeometry(2.6, 3), noLine(new THREE.MeshBasicMaterial({ color: '#ffd893' })), g, [0, 1.5, -1.4], [0, 0, 0], [1, 1, 1], false);
  mesh(new THREE.PlaneGeometry(2.6, 3), noLine(new THREE.MeshBasicMaterial({ color: '#ffd893' })), g, [0, 1.5, 1.4], [0, Math.PI, 0], [1, 1, 1], false);
  mesh(new THREE.PlaneGeometry(2.6, 3), noLine(new THREE.MeshBasicMaterial({ color: '#fff1d0' })), g, [0, 2.6, 0], [Math.PI / 2, 0, 0], [1, 1, 1], false);
  // Bild im Flur
  mesh(BOX, M('#c98b4a'), g, [1.18, 1.55, 0.35], [0, 0, 0], [0.03, 0.5, 0.4]); mesh(BOX, M('#7fc4ff'), g, [1.16, 1.55, 0.35], [0, 0, 0], [0.02, 0.42, 0.32]); }
const shadowTex = canvasTex(256, 512, (c) => {
  c.clearRect(0, 0, 256, 512); c.fillStyle = 'rgba(70,40,20,0.55)';
  c.beginPath(); c.ellipse(128, 95, 42, 52, 0, 0, 7); c.fill();                 // Kopf
  c.beginPath(); c.ellipse(128, 60, 58, 34, 0, Math.PI, 0); c.fill();          // Dutt/Haare
  c.beginPath(); c.arc(128, 22, 24, 0, 7); c.fill();
  c.beginPath(); c.moveTo(70, 160); c.quadraticCurveTo(128, 130, 186, 160); c.lineTo(214, 512); c.lineTo(42, 512); c.closePath(); c.fill();  // Körper
  c.beginPath(); c.moveTo(186, 170); c.lineTo(236, 250); c.lineTo(220, 262); c.lineTo(176, 210); c.fill(); // Arm (Hand in der Hüfte)
});
const mamaShadow = mesh(new THREE.PlaneGeometry(0.9, 1.8), noLine(new THREE.MeshBasicMaterial({ map: shadowTex, transparent: true, depthWrite: false })), ROOM, [RX + 2.48, 1.0, DZ + 0.15], [0, -Math.PI / 2, 0], [1, 1, 1], false);
// Tür-Blatt (öffnet sich bei Mamas Ruf)
const doorPivot = grp(ROOM, [RX - 0.02, 0, DZ + DW / 2]);
mesh(BOX, M('#ffffff'), doorPivot, [0.04, DH / 2, -DW / 2 + 0.02], [0, 0, 0], [0.05, DH - 0.04, DW - 0.06]);
mesh(BOX, M('#e8edf0'), doorPivot, [0.01, 1.45, -DW / 2 + 0.02], [0, 0, 0], [0.02, 0.5, 0.6]);
mesh(BOX, M('#e8edf0'), doorPivot, [0.01, 0.6, -DW / 2 + 0.02], [0, 0, 0], [0.02, 0.6, 0.6]);
mesh(SPH, M('#d9b24a'), doorPivot, [-0.03, 1.0, -DW + 0.14], [0, 0, 0], [0.04, 0.04, 0.04]);

// Fenster (Rückwand, links)
const winTex = canvasTex(512, 640, (c) => {
  const g = c.createLinearGradient(0, 0, 0, 640); g.addColorStop(0, '#8fd0ff'); g.addColorStop(1, '#d7f0ff'); c.fillStyle = g; c.fillRect(0, 0, 512, 640);
  c.fillStyle = '#fff6b0'; c.beginPath(); c.arc(380, 130, 62, 0, 7); c.fill(); c.lineWidth = 8; c.strokeStyle = '#2a2a2a'; c.stroke();
  c.fillStyle = '#ffffff'; for (const [x, y, s] of [[110, 120, 1], [250, 230, 0.8]]) { c.beginPath(); c.arc(x, y, 34 * s, 0, 7); c.arc(x + 40 * s, y - 14 * s, 42 * s, 0, 7); c.arc(x + 84 * s, y, 32 * s, 0, 7); c.fill(); }
  for (let i = 0; i < 6; i++) { const x = 20 + i * 92, r = 70 + (i % 2) * 18; c.fillStyle = i % 2 ? '#6cc25a' : '#59b04c'; c.beginPath(); c.arc(x, 560 - (i % 3) * 18, r, 0, 7); c.fill(); c.lineWidth = 7; c.strokeStyle = '#2a2a2a'; c.stroke(); }
  c.fillStyle = '#ff7aa8'; for (let i = 0; i < 9; i++) { c.beginPath(); c.arc(40 + i * 55, 530 + (i % 3) * 22, 9, 0, 7); c.fill(); }
});
{ const g = grp(ROOM, [-1.15, 1.85, -2.61]);
  mesh(new THREE.PlaneGeometry(1.15, 1.35), noLine(new THREE.MeshBasicMaterial({ map: winTex })), g, [0, 0, 0.005], [0, 0, 0], [1, 1, 1], false);
  for (const x of [-0.6, 0, 0.6]) mesh(BOX, M(TRIM), g, [x, 0, 0.03], [0, 0, 0], [0.08, 1.45, 0.06]);
  for (const y of [-0.7, 0.7]) mesh(BOX, M(TRIM), g, [0, y, 0.03], [0, 0, 0], [1.28, 0.08, 0.06]);
  mesh(BOX, M(TRIM), g, [0, -0.76, 0.1], [0, 0, 0], [1.4, 0.05, 0.22]);
  // Vorhänge
  for (const s of [-1, 1]) mesh(caps(0.11, 1.3), M('#ffb26b'), g, [s * 0.8, 0.0, 0.08], [0, 0, 0], [1, 1, 0.5]);
  mesh(CYL, M('#c98b4a'), g, [0, 0.82, 0.1], [0, 0, Math.PI / 2], [0.025, 1.9, 0.025]);
  // Topfpflanze auf der Fensterbank
  const p = grp(g, [-0.35, -0.72, 0.12]); mesh(CYL, M('#e2794f'), p, [0, 0.08, 0], [0, 0, 0], [0.07, 0.16, 0.07]);
  for (let k = 0; k < 5; k++) mesh(SPH, M(k % 2 ? '#5bb14a' : '#77c95e'), p, [Math.sin(k * 1.3) * 0.06, 0.22 + (k % 3) * 0.04, Math.cos(k * 1.3) * 0.03], [0, 0, 0.4 * Math.sin(k)], [0.05, 0.09, 0.03]); }

// Bilder + Uhr an der Wand (rechts)
const kiwiPic = canvasTex(256, 320, (c) => {
  c.fillStyle = '#fff4d6'; c.fillRect(0, 0, 256, 320);
  c.fillStyle = '#5fc85a'; c.beginPath(); c.ellipse(128, 200, 70, 90, 0, 0, 7); c.fill(); c.lineWidth = 6; c.strokeStyle = '#222'; c.stroke();
  c.fillStyle = '#e9e46a'; c.beginPath(); c.ellipse(128, 225, 40, 55, 0, 0, 7); c.fill();
  c.fillStyle = '#fff'; for (const s of [-1, 1]) { c.beginPath(); c.arc(128 + s * 26, 150, 18, 0, 7); c.fill(); c.stroke(); }
  c.fillStyle = '#222'; for (const s of [-1, 1]) { c.beginPath(); c.arc(128 + s * 24, 152, 8, 0, 7); c.fill(); }
  c.fillStyle = '#f29b38'; c.beginPath(); c.moveTo(112, 172); c.quadraticCurveTo(128, 205, 144, 172); c.fill(); c.stroke();
  c.fillStyle = '#ff6b3d'; c.beginPath(); c.ellipse(128, 105, 12, 26, 0, 0, 7); c.fill();
  c.fillStyle = '#222'; c.font = 'bold 34px Fredoka'; c.textAlign = 'center'; c.fillText('KIWI ♥', 128, 300);
});
{ const g = grp(ROOM, [1.35, 1.75, -2.6]);
  mesh(BOX, M('#c98b4a'), g, [0, 0, 0.02], [0, 0, 0], [0.5, 0.62, 0.04]);
  mesh(new THREE.PlaneGeometry(0.42, 0.53), noLine(new THREE.MeshBasicMaterial({ map: kiwiPic })), g, [0, 0, 0.045], [0, 0, 0], [1, 1, 1], false); }
{ const g = grp(ROOM, [2.15, 1.95, -2.6]);
  mesh(BOX, M('#ff8fa3'), g, [0, 0, 0.02], [0, 0, 0], [0.4, 0.32, 0.04]); mesh(BOX, M('#fff3a8'), g, [0, 0, 0.04], [0, 0, 0], [0.32, 0.24, 0.02]); }
const clockFace = canvasTex(256, 256, (c) => { c.fillStyle = '#fff'; c.beginPath(); c.arc(128, 128, 124, 0, 7); c.fill(); c.fillStyle = '#333'; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; c.fillRect(128 + Math.sin(a) * 100 - 4, 128 - Math.cos(a) * 100 - 4, 8, 8); } });
{ const g = grp(ROOM, [0.35, 2.45, -2.6]);
  mesh(CYL, M('#ffd23f'), g, [0, 0, 0.03], [Math.PI / 2, 0, 0], [0.17, 0.05, 0.17]);
  mesh(new THREE.CircleGeometry(0.14, 32), noLine(new THREE.MeshBasicMaterial({ map: clockFace })), g, [0, 0, 0.056], [0, 0, 0], [1, 1, 1], false);
  mesh(BOX, M('#222'), g, [0, 0.04, 0.06], [0, 0, 0.5], [0.012, 0.09, 0.01], false); mesh(BOX, M('#222'), g, [0.03, 0, 0.06], [0, 0, -1.2], [0.012, 0.07, 0.01], false); }

// Kommode
const SBY = 0.95;
{ const g = grp(ROOM, [0.25, 0, -2.3]);
  mesh(BOX, M('#ffffff'), g, [0, SBY / 2 + 0.06, 0], [0, 0, 0], [2.3, SBY - 0.12, 0.56]);
  mesh(BOX, M('#f2c48a'), g, [0, SBY - 0.02, 0.01], [0, 0, 0], [2.4, 0.06, 0.62]);
  for (const x of [-0.85, 0.85]) for (const z of [-0.2, 0.2]) mesh(CYL, M('#c98b4a'), g, [x * 1.25, 0.04, z], [0, 0, 0], [0.04, 0.08, 0.04]);
  for (let i = 0; i < 3; i++) { mesh(BOX, M('#eef3f5'), g, [-0.75 + i * 0.75, 0.55, 0.285], [0, 0, 0], [0.68, 0.62, 0.02]); mesh(SPH, M('#ffb26b'), g, [-0.75 + i * 0.75, 0.6, 0.31], [0, 0, 0], [0.035, 0.035, 0.03]); } }
// Käfig (links auf der Kommode, Tür offen)
{ const g = grp(ROOM, [-0.5, SBY + 0.01, -2.3]);
  mesh(CYL, M('#ffffff'), g, [0, 0.05, 0], [0, 0, 0], [0.32, 0.1, 0.32]);
  mesh(CYL, M('#7fc4ff'), g, [0, 0.11, 0], [0, 0, 0], [0.3, 0.02, 0.3], false);
  const bar = M('#f4f4f4');
  for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2; if (i === 4) continue; mesh(CYL, bar, g, [Math.sin(a) * 0.3, 0.42, Math.cos(a) * 0.3], [0, 0, 0], [0.009, 0.62, 0.009]); }
  for (let i = 0; i < 6; i++) mesh(new THREE.TorusGeometry(0.3, 0.009, 6, 32, Math.PI), bar, g, [0, 0.73, 0], [0, i / 6 * Math.PI, 0]);
  for (const y of [0.15, 0.45, 0.73]) mesh(new THREE.TorusGeometry(0.3, 0.012, 6, 40), bar, g, [0, y, 0], [Math.PI / 2, 0, 0]);
  mesh(new THREE.TorusGeometry(0.05, 0.014, 8, 20), M('#ffd23f'), g, [0, 1.07, 0], [0, 0, 0]);
  // Schaukel
  const sw = grp(g, [0, 0.72, 0]); for (const s of [-1, 1]) mesh(CYL, M('#bbb'), sw, [s * 0.09, -0.15, 0], [0, 0, 0], [0.004, 0.3, 0.004], false); mesh(CYL, M('#c98b4a'), sw, [0, -0.3, 0], [0, 0, Math.PI / 2], [0.015, 0.2, 0.015]);
  // offene Tür
  const d = grp(g, [Math.sin(4 / 18 * Math.PI * 2) * 0.3, 0.15, Math.cos(4 / 18 * Math.PI * 2) * 0.3], [0, 1.9, 0]);
  for (const x of [0, 0.06, 0.12]) mesh(CYL, bar, d, [x, 0.14, 0], [0, 0, 0], [0.008, 0.28, 0.008]);
  mesh(BOX, bar, d, [0.06, 0.28, 0], [0, 0, 0], [0.13, 0.012, 0.012]);
  // Spiegel-Spielzeug
  mesh(CYL, M('#ff7aa8'), g, [0.12, 0.45, -0.1], [Math.PI / 2, 0, 0], [0.06, 0.02, 0.06]); mesh(CYL, M('#cfefff'), g, [0.12, 0.45, -0.088], [Math.PI / 2, 0, 0], [0.045, 0.01, 0.045], false); }
// Sitzstange (Kiwis Platz)
const KX = 0.4, KZ = -2.25, KY = SBY + 0.5;
{ const g = grp(ROOM, [KX, SBY + 0.01, KZ]);
  mesh(CYL, M('#c98b4a'), g, [0, 0.02, 0], [0, 0, 0], [0.16, 0.04, 0.16]);
  mesh(CYL, M('#a8703a'), g, [0, 0.25, 0], [0, 0, 0], [0.025, 0.48, 0.025]);
  mesh(CYL, M('#a8703a'), g, [0, 0.49, 0], [0, 0, Math.PI / 2], [0.025, 0.56, 0.025]);
  // Futternapf
  mesh(new THREE.CylinderGeometry(0.09, 0.06, 0.06, 20), M('#ff7aa8'), g, [0.32, 0.04, 0.12]);
  for (let k = 0; k < 9; k++) mesh(SPH, M(k % 3 ? '#d9b66a' : '#4a3a2a'), g, [0.32 + Math.sin(k * 2.3) * 0.05, 0.075, 0.12 + Math.cos(k * 2.3) * 0.04], [0, k, 0], [0.018, 0.01, 0.012], false); }
// Pflanze rechts + Bücher
{ const g = grp(ROOM, [1.15, SBY + 0.01, -2.35]);
  mesh(new THREE.CylinderGeometry(0.11, 0.08, 0.2, 20), M('#ffd23f'), g, [0, 0.1, 0]);
  for (let k = 0; k < 7; k++) { const a = k / 7 * Math.PI * 2; mesh(SPH, M(k % 2 ? '#5bb14a' : '#77c95e'), g, [Math.sin(a) * 0.09, 0.32 + (k % 3) * 0.05, Math.cos(a) * 0.06], [Math.cos(a) * 0.5, 0, -Math.sin(a) * 0.5], [0.05, 0.16, 0.025]); }
  const cols = ['#ff6b6b', '#4d96ff', '#ffd23f', '#6bcB77'];
  for (let i = 0; i < 4; i++) mesh(BOX, M(cols[i]), g, [0.3 + i * 0.065, 0.13, 0.05], [0, 0, i === 3 ? -0.3 : 0], [0.055, 0.26 - (i % 2) * 0.04, 0.2]); }
// Teppich + Sessel (für die Tür-Einstellung)
mesh(new THREE.CircleGeometry(1.1, 40), noLine(M('#ffcf8a')), ROOM, [0.3, 0.005, -1.0], [-Math.PI / 2, 0, 0], [1.3, 1, 1], false);
mesh(new THREE.RingGeometry(0.9, 1.0, 40), noLine(M('#ff9f6b')), ROOM, [0.3, 0.007, -1.0], [-Math.PI / 2, 0, 0], [1.3, 1, 1], false);
{ const g = grp(ROOM, [2.3, 0, -2.0], [0, -0.6, 0]);
  mesh(BOX, M('#ff8f6b'), g, [0, 0.32, 0], [0, 0, 0], [0.8, 0.34, 0.75]); mesh(BOX, M('#ff8f6b'), g, [0, 0.75, -0.32], [0, 0, 0], [0.8, 0.6, 0.16]);
  for (const s of [-1, 1]) mesh(BOX, M('#ff7a55'), g, [s * 0.42, 0.5, 0], [0, 0, 0], [0.14, 0.42, 0.75]);
  mesh(BOX, M('#ffffff'), g, [0, 0.55, -0.1], [0.2, 0, 0.1], [0.35, 0.3, 0.12]); }
// Stehlampe links
{ const g = grp(ROOM, [-1.9, 0, -2.1]);
  mesh(CYL, M('#333'), g, [0, 0.02, 0], [0, 0, 0], [0.18, 0.04, 0.18]); mesh(CYL, M('#333'), g, [0, 0.8, 0], [0, 0, 0], [0.02, 1.6, 0.02]);
  mesh(new THREE.CylinderGeometry(0.16, 0.26, 0.32, 24, 1, true), M('#fff3c4', { side: THREE.DoubleSide }), g, [0, 1.65, 0]); }

// =========================================================
//   KIWI (Papagei)
// =========================================================
const K = {};
K.root = grp(scene, [KX, KY, KZ]);
K.body = grp(K.root, [0, 0, 0]);
const GREEN = '#5fd15a', GREEN_D = '#3fa83f', BELLY = '#e9ec6e', BLUE = '#3f86e0', BEAK = '#f6a33b', BEAK_D = '#d9822a', CREST = '#ff6a3d';
mesh(SPH, M(GREEN), K.body, [0, 0.2, 0], [0, 0, 0], [0.155, 0.21, 0.15]);
mesh(SPH, M(BELLY), K.body, [0, 0.17, 0.075], [0, 0, 0], [0.11, 0.15, 0.09]);
// Schwanz
for (const [x, rz, c] of [[-0.035, 0.12, BLUE], [0, 0, GREEN_D], [0.035, -0.12, BLUE]]) mesh(caps(0.035, 0.26), M(c), K.body, [x, -0.06, -0.12], [0.55, 0, rz], [1, 1, 0.5]);
// Füße
for (const s of [-1, 1]) { const f = grp(K.root, [s * 0.06, 0.03, 0.02]); for (const a of [-0.5, 0, 0.5]) mesh(caps(0.012, 0.04), M('#9a9aa8'), f, [Math.sin(a) * 0.02, -0.005, 0.02], [Math.PI / 2 - 0.3, a, 0]); mesh(caps(0.015, 0.03), M('#9a9aa8'), f, [0, 0.03, 0]); }
// Flügel (Gelenk an der Schulter)
K.wings = [-1, 1].map(s => {
  const sh = grp(K.body, [s * 0.135, 0.3, 0.0]);
  const w = grp(sh, [0, 0, 0]);
  mesh(SPH, M(GREEN_D), w, [s * 0.02, -0.12, 0], [0, 0, s * 0.1], [0.055, 0.15, 0.105]);
  mesh(SPH, M(BLUE), w, [s * 0.03, -0.24, -0.02], [0, 0, s * 0.15], [0.04, 0.07, 0.07]);
  return { sh, w, s };
});
// Kopf
K.neck = grp(K.body, [0, 0.36, 0.01]);
K.head = grp(K.neck, [0, 0.1, 0]);
mesh(SPH, M(GREEN), K.head, [0, 0, 0], [0, 0, 0], [0.15, 0.145, 0.14]);
mesh(SPH, M('#ffe36b'), K.head, [0, -0.04, 0.075], [0, 0, 0], [0.1, 0.075, 0.07]);              // gelbe Wangenpartie
for (const s of [-1, 1]) mesh(SPH, M('#ff8f8f'), K.head, [s * 0.095, -0.035, 0.08], [0, 0, 0], [0.028, 0.02, 0.012], false); // Bäckchen
for (const [x, rz, l] of [[-0.03, 0.35, 0.09], [0, 0, 0.12], [0.03, -0.35, 0.09]]) mesh(caps(0.022, l), M(CREST), K.head, [x, 0.15, -0.01], [-0.35, 0, rz]);
// Augen
K.eyes = [-1, 1].map(s => {
  const e = grp(K.head, [s * 0.058, 0.03, 0.105]);
  const ball = grp(e, [0, 0, 0]);
  mesh(SPH, M('#ffffff', { emissive: '#ffffff', emissiveIntensity: 0.25 }), ball, [0, 0, 0], [0, 0, 0], [0.048, 0.058, 0.035]);
  const pup = grp(ball, [0, 0, 0.026]);
  mesh(SPH, noLine(M('#1a1a1a')), pup, [0, 0, 0], [0, 0, 0], [0.024, 0.03, 0.012], false);
  mesh(SPH, noLine(flatM('#ffffff')), pup, [0.008, 0.011, 0.01], [0, 0, 0], [0.008, 0.008, 0.004], false);
  // Lid (grün, fährt von oben runter)
  const lid = mesh(SPH, M(GREEN), e, [0, 0.06, 0.004], [0, 0, 0], [0.052, 0.035, 0.04]);
  const brow = grp(K.head, [s * 0.06, 0.1, 0.12]);
  mesh(caps(0.011, 0.055), M('#2e6e2e'), brow, [0, 0, 0], [0, 0, Math.PI / 2]);
  return { e, ball, pup, lid, brow, s };
});
// Schnabel: Oberschnabel (Haken) + Unterschnabel (klappt auf)
K.beak = grp(K.head, [0, -0.025, 0.125]);
mesh(SPH, M(BEAK), K.beak, [0, 0.0, 0.02], [0, 0, 0], [0.042, 0.04, 0.05]);
mesh(new THREE.ConeGeometry(0.028, 0.07, 16), M(BEAK), K.beak, [0, -0.035, 0.055], [Math.PI * 0.82, 0, 0]);
K.jaw = grp(K.beak, [0, -0.02, 0.0]);
mesh(SPH, M(BEAK_D), K.jaw, [0, -0.018, 0.025], [0, 0, 0], [0.03, 0.022, 0.035]);
mesh(SPH, noLine(M('#7a2a3a')), K.jaw, [0, -0.008, 0.03], [0, 0, 0], [0.022, 0.01, 0.025], false);
// Schweißtropfen
K.sweat = mesh(SPH, M('#8fd8ff'), K.head, [0.13, 0.1, 0.07], [0, 0, 0.3], [0.018, 0.028, 0.018], false); K.sweat.visible = false;

// ---------- Kiwi-Animation ----------
const MKat = T => MK[Math.max(0, Math.min(MK.length - 1, Math.round(T * FPS)))] || 0;
function blinkAt(T) { const p = 3.1, ph = (T + 0.7) % p; return ph < 0.12 || (T > 14 && T < 14.12) || (T > 26.5 && T < 26.62); }
function kiwiPose(T) {
  // Ausdruck-Zielwerte je Abschnitt: brow (+ = böse, − = hoch), lid (0 offen … 1 zu), tilt, lean, look [x,y], wingL/wingR (Heben), squash
  let st = { brow: 0, browAsym: 0, lid: 0.1, tilt: 0, lean: 0, lx: 0, ly: 0, wl: 0, wr: 0, wfwd: 0, yaw: 0, sweat: 0, hop: 0 };
  const S = (a, o) => { for (const k in o) st[k] = o[k]; };
  if (T < L(2) - 0.2) S({ ly: -0.6, lx: 0.1, tilt: 0.15 * Math.sin(T * 1.5) });                   // schaut auf die Körner
  else if (T < L(3)) S({ brow: 0.55, lid: 0.45, tilt: -0.18, ly: 0, wl: 0.25 });                    // genervt
  else if (T < L(4)) S({ brow: -0.2, browAsym: 0.5, lid: 0.2, tilt: 0.12, wl: 0.5, wr: 0.5 });       // Achselzucken
  else if (T < L(5)) S({ brow: -0.1, browAsym: 0.4, lid: 0.5, tilt: -0.1, wr: 0.9, wfwd: 0.5 });     // selbstgefällig, Flügel auf Brust
  else if (T < L(6)) S({ brow: -0.45, lid: 0, lean: 0.22, tilt: 0.08, wl: 0.4 + 0.3 * Math.sin(T * 9), ly: 0.1 });  // Tratsch!
  else if (T < L(7)) S({ brow: -0.1, browAsym: 0.4, lid: 0.35, tilt: 0.1 * Math.sin(T * 6) });     // nickt zufrieden
  else if (T < L(8)) S({ brow: -0.3, lid: 0.25, lean: 0.3, lx: 0.5 * Math.sin(T * 4), wr: 1.15, wfwd: 0.9, tilt: 0.15 });  // flüstern
  else if (T < L(9)) S({ brow: -0.2, lid: 0.1, wl: 0.6, wr: 0.6, tilt: -0.1 });                    // Schulterzucken
  else if (T < L(10)) S({ brow: 0.25, browAsym: 0.3, lid: 0.55, lean: 0.12, tilt: -0.12 });        // genießt es
  else if (T < L(11)) S({ brow: -0.1, lid: 0.4, ly: -0.5, lx: 0.4, wl: 0.9, wfwd: 0.9, yaw: 0.2 }); // schaut sich die Federn an
  else if (T < L(12) - 0.3) S({ brow: 0.2 + 0.35 * Math.sin(T * 14), lid: 0.3, wr: 1.0, wfwd: 1.0, tilt: 0.12, lean: 0.12 });  // Deal anbieten
  else if (T < L(13) - 0.3) S({ brow: -0.6, lid: 0, lx: 0.9, yaw: 0.6, tilt: 0.1 });               // erstarrt, schaut zur Tür
  else S({ brow: -0.5, browAsym: 0.2, lid: 0.05, lx: -0.8, ly: 0.7, yaw: -0.45, tilt: -0.15, wl: -0.1, wr: -0.1, sweat: 1 });  // Ups.
  return st;
}
let KP = null;
function animKiwi(T) {
  // weich überblenden: Mittelwert über 0.25 s
  const a = kiwiPose(T), b = kiwiPose(T - 0.12), c = kiwiPose(T - 0.24), st = {};
  for (const k in a) st[k] = (a[k] + b[k] + c[k]) / 3;
  const m = MKat(T);
  const breath = Math.sin(T * 2.4) * 0.012;
  K.body.scale.set(1 + breath, 1 - breath + m * 0.03, 1 + breath);
  K.body.rotation.x = st.lean + m * 0.04; K.body.rotation.z = Math.sin(T * 1.1) * 0.02;
  K.root.rotation.y = st.yaw * 0.3;
  K.neck.rotation.set(-st.lean * 0.6 + m * 0.08 * Math.sin(T * 17), st.yaw * 0.7, st.tilt);
  K.jaw.rotation.x = m * 0.55;
  for (const e of K.eyes) {
    const bl = blinkAt(T) ? 1 : st.lid;
    e.lid.position.y = lerp(0.062, 0.012, bl); e.lid.scale.y = lerp(0.03, 0.05, bl);
    e.pup.position.set(st.lx * 0.016, st.ly * 0.02, 0.026);
    e.ball.scale.setScalar(1 + (st.brow < -0.4 ? 0.12 : 0));
    const ang = (st.brow + st.browAsym * e.s) * 0.6;
    e.brow.position.y = 0.1 - st.brow * 0.012 + Math.max(0, -st.brow) * 0.01 + st.browAsym * e.s * 0.01;
    e.brow.rotation.z = -e.s * ang;
  }
  for (const w of K.wings) {
    const up = w.s < 0 ? st.wl : st.wr;
    w.sh.rotation.set(-st.wfwd * (w.s < 0 ? (st.wl > 0.7 ? 1 : 0.3) : 1) * 1.2, 0, w.s * up * 1.1);
  }
  K.sweat.visible = st.sweat > 0.5; if (K.sweat.visible) K.sweat.position.y = 0.1 - ((T * 0.3) % 0.08);
  // kleiner Hüpfer bei "Logisch." und bei "Ups"
  const hop = pulse(T, L(4), L(4) + 0.4, 0.15) * 0.04 + pulse(T, L(6), L(6) + 0.5, 0.2) * 0.03;
  K.root.position.y = KY + hop;
}

// =========================================================
//   POV-Hände + Körnertüte (an der Kamera)
// =========================================================
const HANDS = grp(camera, [0, 0, 0]);
const SLEEVE = '#3d7fd8', SKIN = '#e6b089';
function makeHand(s) {
  const g = grp(HANDS, [0, 0, 0]);
  mesh(caps(0.07, 0.42), M(SLEEVE), g, [0, -0.24, 0.02], [0.2, 0, 0]);
  mesh(CYL, M('#2f6cc2'), g, [0, -0.02, -0.01], [0.2, 0, 0], [0.075, 0.06, 0.075]);
  const h = grp(g, [0, 0.06, -0.03]);
  mesh(SPH, M(SKIN), h, [0, 0, 0], [0, 0, 0], [0.065, 0.075, 0.04]);
  for (let i = 0; i < 4; i++) mesh(caps(0.017, 0.045), M(SKIN), h, [-0.042 + i * 0.028, 0.075, 0.005], [0, 0, 0]);
  mesh(caps(0.018, 0.04), M(SKIN), h, [s * -0.07, 0.01, 0.01], [0, 0, s * 0.9]);
  return g;
}
const HL = makeHand(-1), HR = makeHand(1);
const bagTex = canvasTex(256, 320, (c) => {
  c.fillStyle = '#d6a361'; c.fillRect(0, 0, 256, 320); c.fillStyle = '#c48f4f'; for (let i = 0; i < 6; i++) c.fillRect(0, 20 + i * 52, 256, 4);
  c.fillStyle = '#fff6d6'; c.beginPath(); c.roundRect(28, 90, 200, 150, 22); c.fill(); c.lineWidth = 6; c.strokeStyle = '#2a2a2a'; c.stroke();
  c.fillStyle = '#2a2a2a'; c.font = 'bold 46px Fredoka'; c.textAlign = 'center'; c.fillText('KÖRNER', 128, 150);
  c.font = 'bold 26px Fredoka'; c.fillStyle = '#e2794f'; c.fillText('für Papageien', 128, 190);
  c.fillStyle = '#ffd23f'; c.beginPath(); c.arc(128, 222, 12, 0, 7); c.fill();
});
const BAG = grp(HANDS, [0, 0, 0]);
{ const mats = [M('#d6a361'), M('#d6a361'), M('#c48f4f'), M('#d6a361'), new THREE.MeshToonMaterial({ map: bagTex, gradientMap: gm }), M('#d6a361')];
  mesh(BOX, mats, BAG, [0, 0, 0], [0, 0, 0], [0.16, 0.21, 0.08]);
  mesh(BOX, M('#c48f4f'), BAG, [0, 0.12, 0], [0, 0, 0], [0.16, 0.04, 0.05]); }
const SEEDS = []; for (let i = 0; i < 46; i++) { const m = mesh(SPH, M(i % 4 ? '#e3c27a' : '#4a3a2a'), HANDS, [0, 0, 0], [0, 0, 0], [0.008, 0.005, 0.005], false); SEEDS.push({ m, vx: (rnd() - 0.5) * 0.5, vy: 0.1 + rnd() * 0.5, vz: (rnd() - 0.5) * 0.2, d: rnd() * 0.15 }); }
function animHands(T) {
  // Phase 1: Tüte halten (0 … L3), Phase 2: fallen lassen, Phase 3: bitten (L10)
  const drop = L(3) + 0.05;
  const holdVis = T < drop + 1.4;
  const bob = Math.sin(T * 2.2) * 0.006;
  let hy = -0.3 + bob, spread = 0.11, show = 1;
  if (T < 0.25) hy -= (1 - seg(T, 0, 0.25)) * 0.3;
  if (T >= drop) { const u = seg(T, drop, drop + 0.25); spread = 0.11 + u * 0.12; hy = -0.3 + u * 0.05 - seg(T, drop + 0.6, drop + 1.3) * 0.4; }
  const plead = pulse(T, L(10) - 0.2, L(11) + 0.2, 0.3);
  if (plead > 0) { show = 1; spread = lerp(spread, 0.035, plead); hy = lerp(-0.7, -0.26 + Math.sin(T * 18) * 0.004, plead); }
  const vis = (holdVis && T < L(2) - 0.15) || (T >= L(3) - 0.02 && T < drop + 1.4) || plead > 0.02;
  HANDS.visible = vis;
  HL.position.set(-spread, hy, -0.55); HR.position.set(spread, hy, -0.55);
  HL.rotation.set(0, 0, plead * 0.45 - 0.15); HR.rotation.set(0, 0, -plead * 0.45 + 0.15);
  // Tüte
  if (T < drop) { BAG.visible = true; BAG.position.set(0, hy + 0.07, -0.57); BAG.rotation.set(0.15, 0, Math.sin(T * 1.7) * 0.04); }
  else { const t = T - drop; BAG.visible = t < 1.0; BAG.position.set(0.02 * t, hy + 0.07 - 2.2 * t * t, -0.57 - 0.1 * t); BAG.rotation.set(0.15 + t * 3, 0, t * 2); }
  for (const s of SEEDS) {
    const t = T - drop - s.d; s.m.visible = t > 0 && t < 1.1;
    if (s.m.visible) s.m.position.set(s.vx * t, hy + 0.15 + s.vy * t - 2.4 * t * t, -0.56 + s.vz * t);
  }
}

// =========================================================
//   KAMERA (Schnitte wie in den Hund-/Katzen-Videos)
// =========================================================
const KH = new THREE.Vector3(KX, KY + 0.47, KZ);      // Kiwis Kopf
const KC = new THREE.Vector3(KX, KY + 0.28, KZ);      // Kiwis Brust
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const SHOTS = {
  WIDE: { p: V(0.15, 1.62, -0.35), t: V(0.15, 1.38, -2.3), f: 52 },
  MED: { p: V(0.38, 1.7, -1.05), t: V(KX, KY + 0.3, KZ), f: 48 },
  CU: { p: V(KX + 0.03, KY + 0.6, -1.12), t: KH.clone().add(V(0, -0.1, 0)), f: 44 },
  ECU: { p: V(KX, KY + 0.58, -1.36), t: KH.clone().add(V(0, -0.06, 0)), f: 40 },
  DOOR: { p: V(0.45, 1.62, -0.85), t: V(RX + 1, 1.25, DZ), f: 50 },
  PLEAD: { p: V(0.3, 1.66, -0.75), t: V(KX, KY + 0.3, KZ), f: 50 },
};
// [Start, Shot, Push (0…1 Annäherung über die Dauer), Wackeln]
const CUTS = [
  [0, 'WIDE', 0.25], [L(2) - 0.15, 'CU', 0.25], [L(3) - 0.05, 'MED', 0.1, 1], [L(4) - 0.1, 'CU', 0.35], [L(5) - 0.1, 'MED', 0.2],
  [L(6) - 0.05, 'MED', 0.0, 1], [L(7) - 0.1, 'ECU', 0.3], [L(8) - 0.05, 'CU', 0.0, 2], [L(9) - 0.1, 'MED', 0.55], [L(10) - 0.15, 'PLEAD', 0.15],
  [L(11) - 0.1, 'CU', 0.3], [L(12) - 0.35, 'DOOR', 0.15, 0, 'whip'], [L(13) - 0.3, 'ECU', 0.2, 0, 'whip'],
];
function cutAt(T) { let i = 0; while (i < CUTS.length - 1 && T >= CUTS[i + 1][0]) i++; return i; }
const tmpP = new THREE.Vector3(), tmpT = new THREE.Vector3();
function cameraAt(T) {
  const i = cutAt(T), [t0, name, push, shake, trans] = CUTS[i], t1 = i < CUTS.length - 1 ? CUTS[i + 1][0] : END;
  const S = SHOTS[name], u = clamp((T - t0) / (t1 - t0), 0, 1);
  tmpP.copy(S.p).lerp(S.t, push * ease(u) * 0.35);
  tmpT.copy(S.t);
  let fov = S.f;
  // Whip-Pan: von der vorherigen Einstellung herüberschwingen
  if (trans === 'whip' && T - t0 < 0.3) {
    const P = SHOTS[CUTS[i - 1][1]], w = ease((T - t0) / 0.3);
    tmpP.lerpVectors(P.p, tmpP, w); const tt = new THREE.Vector3().lerpVectors(P.t, S.t, w); tmpT.copy(tt);
  }
  // Zoom-Punch bei „REDEN?!“ und „Was?!“
  fov -= pulse(T, L(3) + 1.6, L(3) + 2.6, 0.08) * 9 + pulse(T, L(8) + 0.1, L(8) + 1.2, 0.08) * 10 + pulse(T, L(13) + 1.2, L(13) + 2.4, 0.1) * 6;
  camera.position.copy(tmpP);
  // Hand-Wackeln (leicht, wie Handkamera)
  const sh = 0.004 + (shake === 1 ? 0.012 * (1 - u) : 0) + (shake === 2 ? 0.01 : 0);
  camera.position.x += Math.sin(T * 7.3) * sh + Math.sin(T * 3.1) * 0.003; camera.position.y += Math.sin(T * 5.9 + 1) * sh + Math.sin(T * 2.3) * 0.003;
  camera.lookAt(tmpT);
  camera.fov = fov; camera.updateProjectionMatrix();
}

// =========================================================
//   OVERLAYS (Banner, Untertitel, Gedankenblasen, Abstimmung)
// =========================================================
const $ = id => document.getElementById(id);
const COL = { I: '#ffffff', K: '#9dff6a', P: '#ff9ad5' };
const bub = $('bub'), bx = bub.getContext('2d');
function cloud(x, cx, cy, w, h) {
  x.beginPath();
  const n = 9; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; const px = cx + Math.cos(a) * w * 0.42, py = cy + Math.sin(a) * h * 0.38; x.moveTo(px + w * 0.18, py); x.arc(px, py, w * 0.18, 0, 7); }
  x.moveTo(cx + w * 0.4, cy); x.ellipse(cx, cy, w * 0.42, h * 0.4, 0, 0, 7);
}
function drawBubble(kind, s, headX, headY, T) {
  const cx = 540, cy = 470, w = 560, h = 420;
  bx.save(); bx.translate(cx, cy); bx.scale(s, s); bx.translate(-cx, -cy);
  // Punkte Richtung Kiwi
  bx.fillStyle = '#fff'; bx.strokeStyle = '#1d1d1d'; bx.lineWidth = 8;
  for (let i = 0; i < 3; i++) { const u = (i + 1) / 4; const px = lerp(cx + 60, headX, u * 0.85), py = lerp(cy + h * 0.45, headY, u * 0.85); bx.beginPath(); bx.arc(px, py, 26 - i * 6, 0, 7); bx.fill(); bx.stroke(); }
  bx.lineWidth = 10; cloud(bx, cx, cy, w, h); bx.stroke(); bx.fill();
  bx.lineWidth = 7; bx.strokeStyle = '#1d1d1d';
  const wob = Math.sin(T * 6) * 0.05;
  if (kind === 'chips') {
    bx.save(); bx.translate(470, 470); bx.rotate(-0.12 + wob);
    bx.fillStyle = '#ffd23f'; bx.beginPath(); bx.moveTo(-90, -120); bx.lineTo(90, -120); bx.lineTo(80, 120); bx.lineTo(-80, 120); bx.closePath(); bx.fill(); bx.stroke();
    bx.fillStyle = '#e8463a'; bx.fillRect(-84, -50, 168, 70); bx.strokeRect(-84, -50, 168, 70);
    bx.fillStyle = '#fff'; bx.font = 'bold 50px Fredoka'; bx.textAlign = 'center'; bx.fillText('CHIPS', 0, 2);
    bx.fillStyle = '#f2b13a'; for (const [x, y] of [[-40, 70], [10, 80], [45, 60]]) { bx.beginPath(); bx.ellipse(x, y, 24, 16, 0.4, 0, 7); bx.fill(); bx.stroke(); }
    bx.restore();
    bx.save(); bx.translate(650, 470); bx.rotate(0.15 - wob);
    bx.fillStyle = '#e8322a'; bx.beginPath(); bx.roundRect(-38, -70, 76, 150, 18); bx.fill(); bx.stroke();
    bx.fillStyle = '#fff'; bx.fillRect(-38, -95, 76, 28); bx.strokeRect(-38, -95, 76, 28); bx.beginPath(); bx.moveTo(-10, -95); bx.lineTo(0, -125); bx.lineTo(10, -95); bx.fill(); bx.stroke();
    bx.fillStyle = '#fff'; bx.font = 'bold 22px Fredoka'; bx.textAlign = 'center'; bx.fillText('KETCHUP', 0, 15);
    bx.restore();
    bx.fillStyle = '#1d1d1d'; bx.font = 'bold 30px Fredoka'; bx.textAlign = 'center'; bx.fillText('🌙 03:12 Uhr', 540, 650);
  } else if (kind === 'diary') {
    bx.save(); bx.translate(540, 470); bx.rotate(-0.08 + wob);
    bx.fillStyle = '#ff8fc0'; bx.beginPath(); bx.roundRect(-130, -140, 260, 290, 24); bx.fill(); bx.stroke();
    bx.fillStyle = '#ffd6ea'; bx.fillRect(-120, -130, 18, 270);
    bx.fillStyle = '#e8322a'; bx.beginPath(); bx.moveTo(0, 40); bx.bezierCurveTo(-90, -20, -50, -100, 0, -55); bx.bezierCurveTo(50, -100, 90, -20, 0, 40); bx.fill(); bx.stroke();
    bx.fillStyle = '#fff'; bx.font = 'bold 34px Fredoka'; bx.textAlign = 'center'; bx.fillText('TAGEBUCH', 0, 100);
    bx.fillStyle = '#ffd23f'; bx.beginPath(); bx.roundRect(110, -20, 50, 60, 10); bx.fill(); bx.stroke();
    bx.restore();
    bx.fillStyle = '#1d1d1d'; bx.font = 'bold 30px Fredoka'; bx.textAlign = 'center'; bx.fillText('📅 jeden Dienstag', 540, 660);
  } else if (kind === 'zeugnis') {
    bx.save(); bx.translate(540, 470); bx.rotate(0.06 + wob);
    bx.fillStyle = '#ffffff'; bx.beginPath(); bx.roundRect(-150, -170, 300, 340, 10); bx.fill(); bx.stroke();
    bx.fillStyle = '#1d1d1d'; bx.font = 'bold 44px Fredoka'; bx.textAlign = 'center'; bx.fillText('ZEUGNIS', 0, -110);
    bx.font = 'bold 32px Fredoka'; bx.textAlign = 'left';
    const rows = [['Mathe', '5'], ['Deutsch', '4'], ['Sport', '1'], ['Chemie', '5']];
    rows.forEach(([f, n], i) => { bx.fillStyle = '#1d1d1d'; bx.fillText(f, -120, -40 + i * 55); bx.fillStyle = n === '1' ? '#2e9e4a' : '#e8322a'; bx.fillText(n, 90, -40 + i * 55); });
    bx.strokeStyle = '#e8322a'; bx.lineWidth = 6; bx.beginPath(); bx.ellipse(98, -52, 30, 30, 0, 0, 7); bx.stroke();
    bx.restore();
  }
  bx.restore();
}
const BUBBLES = [['chips', L(5) + 1.3, L(6) + 1.4], ['diary', L(7) + 0.9, L(8) + 0.9], ['zeugnis', L(9) + 2.9, L(10) + 0.4]];
const proj = new THREE.Vector3();
function overlays(T) {
  // Banner „POV:“
  const bn = $('banner'), bv = T < 3.4 ? 1 - seg(T, 3.1, 3.4) : 0;
  bn.style.display = bv > 0 ? 'block' : 'none'; bn.style.opacity = bv;
  // Untertitel
  let cur = null; for (const r of SUBS) if (T >= r[0] && T < r[1]) cur = r;
  const sub = $('sub'); sub.style.display = cur && T < END ? 'block' : 'none';
  if (cur) { sub.textContent = cur[2]; sub.style.color = COL[cur[3]]; const p = ease((T - cur[0]) / 0.1); sub.style.transform = `translateX(-50%) scale(${0.85 + 0.15 * p})`;
    sub.style.top = (HANDS.visible && T > L(10) - 0.3 && T < L(11)) ? '1030px' : '1180px'; }
  // Gedankenblasen
  bx.clearRect(0, 0, 1080, 1920);
  proj.copy(KH).project(camera); const hx = (proj.x * 0.5 + 0.5) * 1080, hy = (-proj.y * 0.5 + 0.5) * 1920 - 120;
  for (const [kind, a, b] of BUBBLES) if (T >= a && T < b) {
    const s = T - a < 0.25 ? 1.1 * ease((T - a) / 0.2) : (b - T < 0.2 ? ease((b - T) / 0.2) : 1);
    drawBubble(kind, Math.max(0.01, s), hx, hy, T);
  }
  // Abstimmung
  const vo = $('vote');
  if (T >= END) { vo.style.display = 'block'; const v = ease((T - END) / 0.3); vo.style.opacity = 1; vo.querySelectorAll('.pop').forEach((e, k) => { const vv = ease((T - END - 0.15 * k) / 0.3); e.style.transform = `scale(${0.6 + 0.4 * vv})`; e.style.opacity = vv; }); }
  else vo.style.display = 'none';
}

// Tür + Mamas Schatten
function animRoom(T) {
  const o = seg(T, L(12) - 0.6, L(12) + 0.4);
  doorPivot.rotation.y = -o * 1.25;
  mamaShadow.visible = T > L(12) - 0.3;
  mamaShadow.position.z = DZ + 0.15 + Math.sin(T * 1.5) * 0.02;
}

window.renderAt = (T) => {
  animKiwi(T); animHands(T); animRoom(T); cameraAt(T); overlays(T);
  if (T >= END + 0.3) { renderer.setClearColor('#000'); renderer.clear(); return true; }
  effect.render(scene, camera);
  return true;
};
document.fonts.load('700 40px Fredoka').then(() => document.fonts.load('600 40px Fredoka')).then(() => { window.ready = true; });
