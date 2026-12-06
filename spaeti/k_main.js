
/* =========================================================
   DER SPÄTI – TEIL 1   (POV: Ali, Freund: Mohamed)
   ========================================================= */
postMat.uniforms.k.value = 0.36;
scene.fog = new THREE.Fog(0x0b1424, 16, 45);
scene.background = new THREE.Color(0x0b1424);
scene.add(camera);

// ---------- Licht ----------
const ROOML = [];
scene.add(new THREE.HemisphereLight(0xe6ecf5, 0x5a5244, 0.75));
const ceil = new THREE.SpotLight(0xf4f8ff, 20, 14, 1.25, 0.7, 1.4);
ceil.position.set(0, 2.85, 0.2); ceil.target.position.set(0, 0, 0.2); ceil.castShadow = true; ceil.shadow.mapSize.set(2048, 2048); ceil.shadow.bias = -0.0005; ceil.shadow.normalBias = 0.02;
scene.add(ceil, ceil.target);
for (const [x, z] of [[-1.6, -2.6], [1.6, -2.6], [-1.6, 2.4], [1.6, 2.4]]) { const p = new THREE.PointLight(0xf2f6ff, 2.2, 7, 1.6); p.position.set(x, 2.6, z); scene.add(p); ROOML.push(p); }
const fridgeL = new THREE.PointLight(0xbfe2ff, 5, 4, 1.5); fridgeL.position.set(2.5, 1.3, 1.0); scene.add(fridgeL);
const streetL = new THREE.PointLight(0xffb867, 40, 14, 1.4); streetL.position.set(-2.2, 4.3, 6.8); scene.add(streetL);

// ---------- Hilfen ----------
const basic = (c, outline = false) => { const m = new THREE.MeshBasicMaterial({ color: c }); if (!outline) m.userData.outlineParameters = { visible: false }; return m; };
function boxM(mat, parent, p, s, r = [0, 0, 0], shadow = true) { return mesh(BOX, mat, parent, p, r, s, shadow); }
function texBox(tex, back, parent, p, s, face = 4) {
  const mats = [0, 1, 2, 3, 4, 5].map(i => i === face ? new THREE.MeshToonMaterial({ color: 0xffffff, gradientMap: gm, map: tex }) : M(back));
  return mesh(BOX, mats, parent, p, [0, 0, 0], s);
}
const signT = (txt, bg, fg, w = 512, h = 160, size = 80) => canvasTex(w, h, (x) => { x.fillStyle = bg; x.fillRect(0, 0, w, h); x.fillStyle = fg; x.font = `bold ${size}px "DejaVu Sans"`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(txt, w / 2, h / 2 + 3); });

// ---------- Raum ----------
const RX = 3.2, RZ0 = -4.2, RZ1 = 4.2, RH = 2.9;
const floorTex = canvasTex(256, 256, (x) => { for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { x.fillStyle = (i + j) % 2 ? '#d9d5ca' : '#c7c1b3'; x.fillRect(i * 64, j * 64, 64, 64); } x.strokeStyle = '#a9a396'; x.lineWidth = 2; for (let i = 0; i <= 4; i++) { x.beginPath(); x.moveTo(i * 64, 0); x.lineTo(i * 64, 256); x.moveTo(0, i * 64); x.lineTo(256, i * 64); x.stroke(); } });
floorTex.wrapS = floorTex.wrapT = THREE.RepeatWrapping; floorTex.repeat.set(4, 5);
mesh(new THREE.PlaneGeometry(RX * 2, RZ1 - RZ0), new THREE.MeshToonMaterial({ color: 0xffffff, gradientMap: gm, map: floorTex }), scene, [0, 0, 0], [-Math.PI / 2, 0, 0]);
addBox('#d8d2c2', 0.15, RH, RZ1 - RZ0, -RX - 0.075, RH / 2, 0);
addBox('#d8d2c2', 0.15, RH, RZ1 - RZ0, RX + 0.075, RH / 2, 0);
addBox('#cfc8b6', RX * 2, RH, 0.15, 0, RH / 2, RZ0 - 0.075);
addBox('#ebe8df', RX * 2 + 0.3, 0.12, RZ1 - RZ0 + 0.3, 0, RH + 0.06, 0);
addBox('#9a9488', RX * 2, 0.12, 0.05, 0, 0.06, RZ0 + 0.02);
// Leuchtstoffröhren
for (const [x, z] of [[-1.6, -2.6], [1.6, -2.6], [-1.6, 0], [1.6, 0], [-1.6, 2.4], [1.6, 2.4]]) {
  boxM(M('#c9ccd0'), scene, [x, RH - 0.04, z], [0.32, 0.06, 1.3], [0, 0, 0], false);
  boxM(basic('#ffffff', true), scene, [x, RH - 0.09, z], [0.22, 0.04, 1.2], [0, 0, 0], false);
}
// Schaufensterfront mit Tür
const FR = '#33383d';
addBox(FR, RX * 2, 0.35, 0.18, 0, 0.175, RZ1); addBox(FR, RX * 2, 0.5, 0.18, 0, RH - 0.25, RZ1);
for (const x of [-RX + 0.06, -1.1, 0.55, 1.65, RX - 0.06]) addBox(FR, 0.12, RH, 0.18, x, RH / 2, RZ1);
addBox(FR, 1.1, 0.1, 0.18, 1.1, 2.35, RZ1);
const glass = new THREE.MeshBasicMaterial({ color: 0x8fb3d0, transparent: true, opacity: 0.1, depthWrite: false }); glass.userData.outlineParameters = { visible: false };
for (const [x, w] of [[-2.15, 2.0], [-0.27, 1.6], [2.42, 1.4]]) mesh(new THREE.PlaneGeometry(w, 2.0), glass, scene, [x, 1.35, RZ1 + 0.01], [0, Math.PI, 0], [1, 1, 1], false);
// Tür (Scharnier links bei x=0.6)
const door = new THREE.Group(); door.position.set(0.62, 0, RZ1); scene.add(door);
boxM(M(FR), door, [0.5, 1.2, 0], [1.0, 2.3, 0.06]);
mesh(new THREE.PlaneGeometry(0.8, 1.9), glass, door, [0.5, 1.25, 0.04], [0, 0, 0], [1, 1, 1], false);
boxM(M('#b9bec2'), door, [0.88, 1.1, -0.06], [0.04, 0.4, 0.04]);
// Türglocke
mesh(SPH, M('#d4b040'), scene, [1.1, 2.48, RZ1 - 0.12], [0, 0, 0], [0.05, 0.05, 0.05]);
// Neon „SPÄTI“ – von innen spiegelverkehrt
const neonTex = canvasTex(1024, 300, (x, w, h) => { x.translate(w, 0); x.scale(-1, 1); x.shadowColor = '#ff4fd8'; x.shadowBlur = 40; x.fillStyle = '#ffd6f6'; x.font = 'bold 210px "DejaVu Sans"'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('SPÄTI', w / 2, h / 2 + 10); x.fillText('SPÄTI', w / 2, h / 2 + 10); });
const neonM = new THREE.MeshBasicMaterial({ map: neonTex, transparent: true, depthWrite: false }); neonM.userData.outlineParameters = { visible: false };
mesh(new THREE.PlaneGeometry(1.5, 0.44), neonM, scene, [-2.1, 2.15, RZ1 - 0.12], [0, Math.PI, 0], [1, 1, 1], false);
const neonGlow = new THREE.PointLight(0xff5fd8, 3, 3, 1.5); neonGlow.position.set(-2.1, 2.1, RZ1 - 0.5); scene.add(neonGlow);
const hoursTex = signT('24/7 GEÖFFNET', '#132a4a', '#ffd54a', 512, 128, 56);
texBox(hoursTex, '#132a4a', scene, [-0.3, 2.35, RZ1 - 0.1], [0.9, 0.22, 0.02], 5);

// ---------- Draußen (Nacht) ----------
addBox('#4b4f55', 14, 0.12, 3, 0, 0.06, RZ1 + 1.6);
addBox('#2f3338', 14, 0.04, 7, 0, 0.0, RZ1 + 6.6);
for (let x = -6; x < 7; x += 3) addBox('#c9c4b0', 1.4, 0.02, 0.12, x, 0.03, RZ1 + 6.6);
addBox('#4b4f55', 14, 0.12, 3, 0, 0.06, RZ1 + 11.5);

// Regen
const RAIN_N = 900, rainPos = new Float32Array(RAIN_N * 6), rainSeed = [];
for (let i = 0; i < RAIN_N; i++) { const r = k => { const v = Math.sin((i + 1) * k) * 43758.5453; return v - Math.floor(v); }; rainSeed.push([-7 + 14 * r(12.9), RZ1 + 0.35 + 12 * r(78.2), r(39.4), 0.8 + 0.4 * r(5.7)]); }
const rainGeo = new THREE.BufferGeometry(); rainGeo.setAttribute('position', new THREE.BufferAttribute(rainPos, 3));
const rainMat = new THREE.LineBasicMaterial({ color: 0x9fb4cc, transparent: true, opacity: 0.55 }); rainMat.userData.outlineParameters = { visible: false };
const rainL = new THREE.LineSegments(rainGeo, rainMat); rainL.frustumCulled = false; scene.add(rainL);
function updateRain(T) {
  for (let i = 0; i < RAIN_N; i++) {
    const [x, z, o, sp] = rainSeed[i]; const H = 7.5, y = H - ((T * 9 * sp + o * H) % H);
    rainPos.set([x, y, z, x + 0.02, y - 0.38, z], i * 6);
  }
  rainGeo.attributes.position.needsUpdate = true;
}
// Pfützen-Glanz
mesh(new THREE.PlaneGeometry(2.4, 1.2), basic('#6a5a48'), scene, [-1.9, 0.125, RZ1 + 1.6], [-Math.PI / 2, 0, 0], [1, 1, 1], false);
// Häuser gegenüber
for (const [x, w, h, c] of [[-4.5, 5, 9, '#3d3a44'], [0.6, 5, 11, '#463c37'], [5.6, 5, 8, '#383f48']]) {
  addBox(c, w - 0.1, h, 2, x, h / 2, RZ1 + 14);
  for (let fy = 1; fy * 2.8 + 1 < h; fy++) for (let i = 0; i < 3; i++) {
    const lit = ((fy * 7 + i * 3 + x * 5) | 0) % 4 === 0;
    boxM(lit ? basic('#ffd98a', true) : M('#1c2433'), scene, [x - w / 3 + i * w / 3, fy * 2.8 + 0.6, RZ1 + 12.95], [0.8, 1.2, 0.05], [0, 0, 0], false);
  }
}
boxM(basic('#ffe7a8', true), scene, [0.6, 1.4, RZ1 + 12.95], [2.6, 1.6, 0.05], [0, 0, 0], false);
// Laterne
addGeo('#25292d', (() => { const g = CYL.clone(); g.scale(0.07, 4.5, 0.07); g.translate(-2.2, 2.25, RZ1 + 2.6); return g; })());
boxM(M('#25292d'), scene, [-2.2, 4.45, RZ1 + 2.35], [0.35, 0.18, 0.55]);
boxM(basic('#ffd08a', true), scene, [-2.2, 4.34, RZ1 + 2.35], [0.28, 0.04, 0.45], [0, 0, 0], false);
const coneM = new THREE.MeshBasicMaterial({ color: 0xffc070, transparent: true, opacity: 0.09, depthWrite: false, side: THREE.DoubleSide }); coneM.userData.outlineParameters = { visible: false };
mesh(new THREE.ConeGeometry(1.9, 4.2, 24, 1, true), coneM, scene, [-2.2, 2.2, RZ1 + 2.35], [0, 0, 0], [1, 1, 1], false);
// geparktes Auto
(() => {
  const g = new THREE.Group(); g.position.set(3.4, 0, RZ1 + 5.0); g.rotation.y = Math.PI / 2; scene.add(g);
  const b = M('#6b2a2a');
  mesh(new THREE.CapsuleGeometry(0.42, 3.2, 4, 12), b, g, [0, 0.62, 0], [Math.PI / 2, 0, 0], [2.05, 1, 0.95]);
  mesh(BOX, b, g, [0, 0.62, 0], [0, 0, 0], [1.78, 0.62, 3.9]);
  mesh(BOX, M('#1d2836'), g, [0, 1.18, -0.25], [0, 0, 0], [1.6, 0.58, 2.1]);
  for (const sx of [-1, 1]) for (const sz of [-1.3, 1.35]) mesh(CYL, M('#141414'), g, [sx * 0.86, 0.36, sz], [0, 0, Math.PI / 2], [0.36, 0.26, 0.36]);
})();

// ---------- Theke ----------
const CZ = -2.25;
addBox('#5d4231', 3.2, 1.0, 0.7, -0.45, 0.5, CZ);
addBox('#3a2b21', 3.35, 0.06, 0.8, -0.45, 1.03, CZ);
texBox(signT('KARTENZAHLUNG AB 10 €', '#f2efe6', '#b3261e', 1024, 160, 70), '#f2efe6', scene, [-1.2, 0.72, CZ + 0.36], [1.0, 0.16, 0.01]);
texBox(signT('PFAND HIER', '#2e6b3f', '#ffffff', 512, 160, 80), '#2e6b3f', scene, [0.55, 0.72, CZ + 0.36], [0.55, 0.17, 0.01]);
// Kasse
boxM(M('#2a2d31'), scene, [-1.25, 1.12, CZ - 0.05], [0.45, 0.12, 0.4]);
boxM(M('#2a2d31'), scene, [-1.25, 1.36, CZ - 0.12], [0.08, 0.3, 0.06]);
boxM(M('#1b1e22'), scene, [-1.25, 1.55, CZ - 0.1], [0.42, 0.28, 0.04], [-0.25, 0.35, 0]);
boxM(basic('#4aa3ff'), scene, [-1.245, 1.55, CZ - 0.077], [0.36, 0.22, 0.01], [-0.25, 0.35, 0], false);
// Kartenterminal
boxM(M('#232323'), scene, [-0.55, 1.1, CZ + 0.15], [0.1, 0.05, 0.18], [0, -0.3, 0]);
boxM(basic('#7cf29a'), scene, [-0.55, 1.13, CZ + 0.12], [0.07, 0.01, 0.06], [0, -0.3, 0], false);
// Kaugummi-Display + Ständer
const GUM = ['#c75a62', '#5a9ec4', '#7aa86a', '#d6b25a', '#9a7ab8', '#d68a4f'];
for (let i = 0; i < 6; i++) for (let j = 0; j < 2; j++) addBox(GUM[(i + j * 2) % 6], 0.08, 0.05, 0.12, 0.05 + i * 0.1, 1.1 + j * 0.06, CZ + 0.2);
addBox('#8a8f94', 0.7, 0.03, 0.3, 0.3, 1.075, CZ + 0.2);
// bewegliche Kaugummi-Packung (Aufräumen)
const gumBox = boxM(M('#5a9ec4'), scene, [-0.25, 1.1, CZ - 0.1], [0.09, 0.05, 0.13]);

// ---------- Regale ----------
const PROD = ['#b84a44', '#d4a84a', '#4a72a8', '#5a8f5e', '#c8703f', '#7a5f9e', '#e3ded2', '#2a2a2a', '#c0637f', '#5aa3a8', '#b79a5a'];
let pr = 5; const prnd = () => { pr = (pr * 16807) % 2147483647; return pr / 2147483647; };
function shelfUnit(x0, x1, z0, z1, h, levels, faceX) {
  const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, w = x1 - x0, d = z1 - z0;
  addBox('#7f868c', w, h, 0.04, cx, h / 2, faceX === 0 ? cz : cz);
  for (let l = 0; l < levels; l++) {
    const y = 0.12 + l * (h - 0.25) / (levels - 1 || 1);
    addBox('#aab1b6', w, 0.03, d, cx, y, cz);
    addBox('#f4d34b', faceX ? 0.01 : w, 0.05, faceX ? d : 0.01, faceX ? cx + faceX * w / 2 : cx, y - 0.01, faceX ? cz : z1);
    if (l === levels - 1) break;
    // Produkte
    const along = faceX ? d : w; let p = 0.05;
    while (p < along - 0.12) {
      const pw = 0.1 + prnd() * 0.16, ph = 0.12 + prnd() * 0.22, col = PROD[Math.floor(prnd() * PROD.length)];
      const n = 1 + Math.floor(prnd() * 2);
      for (let k = 0; k < n; k++) {
        if (faceX) addBox(col, 0.16, ph, pw, cx + faceX * (w / 2 - 0.1 - k * 0.17), y + ph / 2 + 0.015, z0 + p + pw / 2);
        else addBox(col, pw, ph, 0.16, x0 + p + pw / 2, y + ph / 2 + 0.015, z1 - 0.1 - k * 0.17);
      }
      p += pw + 0.025;
    }
  }
}
shelfUnit(-RX, -RX + 0.5, -1.4, 3.6, 2.0, 5, 1);           // linke Wand
shelfUnit(-1.3, 0.3, 0.9, 1.4, 1.35, 4, 0);                // Insel vorne
shelfUnit(-1.3, 0.3, 1.45, 1.95, 1.35, 4, 0);
(() => { // Rückseite Insel (zur Tür)
  for (let l = 0; l < 3; l++) for (let i = 0; i < 9; i++) addBox(PROD[(i * 3 + l) % PROD.length], 0.15, 0.2, 0.14, -1.2 + i * 0.17, 0.25 + l * 0.37, 2.05);
})();
// Chips-Tüten
const BAG = ['#e8c23a', '#d23b2f', '#2f6fd2', '#3aa65a'];
for (let i = 0; i < 8; i++) mesh(SPH, M(BAG[i % 4]), scene, [-RX + 0.28, 1.76, -1.1 + i * 0.55], [0, 0, 0.1], [0.07, 0.14, 0.17]);
// Rückwand hinter Ali: Regal + Streichhölzer + Lager-Tür
shelfUnit(-0.9, 1.6, RZ0, RZ0 + 0.45, 2.1, 5, 0);
for (let i = 0; i < 7; i++) addBox('#c0392b', 0.07, 0.045, 0.1, -0.8 + i * 0.09, 1.45, RZ0 + 0.5);
for (let i = 0; i < 7; i++) addBox('#f2e6c9', 0.07, 0.01, 0.1, -0.8 + i * 0.09, 1.476, RZ0 + 0.5);
addBox('#4a4d52', 1.0, 2.15, 0.06, -2.3, 1.075, RZ0 + 0.03);
const lagerDoor = new THREE.Group(); lagerDoor.position.set(-2.75, 0, RZ0 + 0.08); scene.add(lagerDoor);
boxM(M('#6f7680'), lagerDoor, [0.45, 1.05, 0], [0.9, 2.05, 0.05]);
texBox(signT('LAGER', '#f2f2f2', '#111', 512, 160, 100), '#f2f2f2', lagerDoor, [0.45, 1.75, 0.03], [0.4, 0.13, 0.01]);
boxM(M('#c9cdd2'), lagerDoor, [0.8, 1.0, 0.05], [0.04, 0.2, 0.04]);
lagerDoor.rotation.y = -0.22;
// Kühlschränke rechts
for (let k = 0; k < 3; k++) {
  const z = -0.9 + k * 1.15;
  addBox('#2b2f33', 0.7, 2.2, 1.12, RX - 0.35, 1.1, z);
  boxM(basic('#dff1ff'), scene, [RX - 0.36, 1.12, z], [0.62, 1.9, 1.0], [0, 0, 0], false);
  for (let l = 0; l < 4; l++) {
    addBox('#9aa3ab', 0.6, 0.02, 0.98, RX - 0.38, 0.35 + l * 0.45, z);
    for (let b = 0; b < 6; b++) {
      const col = ['#8b1d1d', '#2a6fd6', '#58c447', '#f0c419', '#e5e5e5'][(k + l + b) % 5];
      const g = new THREE.CylinderGeometry(0.035, 0.035, 0.24, 10); g.translate(RX - 0.6, 0.48 + l * 0.45, z - 0.4 + b * 0.16); addGeo(col, g);
      const c2 = new THREE.CylinderGeometry(0.018, 0.02, 0.06, 8); c2.translate(RX - 0.6, 0.63 + l * 0.45, z - 0.4 + b * 0.16); addGeo('#222222', c2);
    }
  }
  addBox('#1f2226', 0.06, 2.05, 0.05, RX - 0.7, 1.1, z + 0.55);
}
texBox(signT('KALTE GETRÄNKE', '#0f3d6b', '#ffffff', 1024, 160, 80), '#0f3d6b', scene, [RX - 0.38, 2.4, 0.25], [0.04, 0.25, 2.2], 1);
// Getränkekisten (Mohameds Sitz)
for (const [y, c] of [[0.17, '#1f6b3a'], [0.5, '#c2302b']]) { addBox(c, 0.42, 0.32, 0.6, 1.75, y, -1.25); addBox('#111', 0.38, 0.01, 0.56, 1.75, y + 0.16, -1.25); }
flushMerged();

// ---------- Figuren ----------
const MOH = person({ skin: '#a86f48', hair: '#141010', top: '#8b2e35', pants: '#3a3d42', shirt: '#efe9dc', hairStyle: 'quiff', nose: '#8d5634' });
const WOM = person({ skin: '#f0cdb1', hair: '#a8572e', top: '#4c7aa8', pants: '#2c2c33', hairStyle: 'long' });
const MAN = person({ skin: '#d9c2ad', hair: '#7c7f84', top: '#2d3034', pants: '#1f2125', shoe: '#2a2a2a', hairStyle: 'beanie', lids: true, coat: true, nose: '#c4a790' });
// Mohameds Chips + Handy
const chips = mesh(SPH, M('#e8c23a'), MOH.arms[0].el, [0, -0.34, 0.05], [0.2, 0, 0], [0.09, 0.15, 0.06]);
const mPhone = new THREE.Group(); MOH.arms[1].el.add(mPhone); mPhone.position.set(0, -0.33, 0.05);
boxM(M('#151515'), mPhone, [0, 0, 0], [0.08, 0.16, 0.012]);
const mScreen = mesh(new THREE.PlaneGeometry(0.07, 0.145), basic('#cfe6ff'), mPhone, [0, 0, 0.008], [0, 0, 0], [1, 1, 1], false);
mPhone.rotation.set(-1.2, 0, 0);

// ---------- Alis Hand + Handy (an der Kamera) ----------
const hand = new THREE.Group(); camera.add(hand);
const ALI_SKIN = '#b98458', ALI_TOP = '#24324a';
const phone = new THREE.Group(); hand.add(phone);
boxM(M('#111214'), phone, [0, 0, 0], [0.075, 0.155, 0.009]);
const scrC = document.createElement('canvas'); scrC.width = 300; scrC.height = 620; const scrX = scrC.getContext('2d');
const scrTex = new THREE.CanvasTexture(scrC); scrTex.colorSpace = THREE.SRGBColorSpace;
const scrM = new THREE.MeshBasicMaterial({ map: scrTex }); scrM.userData.outlineParameters = { visible: false };
mesh(new THREE.PlaneGeometry(0.068, 0.146), scrM, phone, [0, 0, 0.0052], [0, 0, 0], [1, 1, 1], false);
const sk = M(ALI_SKIN);
mesh(SPH, sk, hand, [0.006, -0.03, -0.022], [0, 0, 0], [0.05, 0.065, 0.025]);                        // Handfläche
mesh(new THREE.CapsuleGeometry(0.012, 0.045, 4, 8), sk, hand, [-0.045, 0.0, 0.0], [0, 0, -0.5]);     // Daumen
for (let i = 0; i < 4; i++) mesh(new THREE.CapsuleGeometry(0.011, 0.03, 4, 8), sk, hand, [0.043, 0.03 - i * 0.024, 0.002], [0, 0, 1.4]);
mesh(new THREE.CapsuleGeometry(0.045, 0.3, 4, 10), M(ALI_TOP), hand, [0.06, -0.21, -0.05], [0.35, 0, 0.35]);
let lastScr = '';
function drawScreen(time, note) {
  const key = time + '|' + (note ? note.title : ''); if (key === lastScr) return; lastScr = key;
  const x = scrX, w = 300, h = 620;
  const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#1d3a4f'); g.addColorStop(1, '#0f1d2a'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = 'bold 70px "DejaVu Sans"'; x.fillText(time, w / 2, 150);
  x.font = '22px "DejaVu Sans"'; x.fillText('Freitag, 5. Dezember', w / 2, 190);
  if (note) {
    x.fillStyle = 'rgba(40,46,54,0.95)'; x.beginPath(); x.roundRect(14, 230, w - 28, 170, 16); x.fill();
    x.textAlign = 'left'; x.fillStyle = '#c9cfd6'; x.font = '16px "DejaVu Sans"'; x.fillText('? UNBEKANNTE NUMMER · jetzt', 28, 258);
    x.fillStyle = '#ffd23f'; x.font = 'bold 26px "DejaVu Sans"'; x.fillText(note.title, 28, 294);
    x.fillStyle = '#fff'; x.font = '18px "DejaVu Sans"';
    const words = note.text.split(' '); let line = '', y = 324;
    for (const wd of words) { if (x.measureText(line + wd).width > w - 60) { x.fillText(line, 28, y); line = ''; y += 24; } line += wd + ' '; } x.fillText(line, 28, y);
  }
  scrTex.needsUpdate = true;
}

// ---------- Drehbuch ----------
const SUBS = [[2.2, 5.33, "Ali… wer schreibt dir um diese Uhrzeit?", "M"],
  [5.38, 8.13, "Keine Ahnung. Unbekannte Nummer.", "A"],
  [8.18, 10.72, "Bestimmt nur Spam. Chill.", "M"],
  [11.64, 13.61, "Nur das hier, bitte.", "W"],
  [13.66, 15.34, "2,49.", "A"],
  [15.39, 17.78, "Siehst du? Ganz normaler Abend.", "M"],
  [17.83, 19.88, "…Ali. Guck mal raus.", "M"],
  [19.93, 22.63, "Der steht da schon seit zehn Minuten.", "M"],
  [26.84, 28.73, "Was machst du da?!", "M"],
  [28.78, 30.36, "Er kommt rein…", "M"],
  [34.24, 36.94, "Streichhölzer. Bitte.", "X"],
  [37.25, 38.86, "Haben wir nicht.", "A"],
  [38.91, 41.61, "Sie liegen direkt hinter dir.", "X"],
  [45.83, 47.84, "Danke… Ali.", "X"],
  [49.06, 51.14, "WOHER KENNT DER DEINEN NAMEN?!", "M"],
  [51.19, 54.06, "Warte… mir schreibt die gleiche Nummer.", "M"],
  [54.11, 57.21, "„Lass Ali NICHT ins Lager gehen.“", "M"]];
const WORDS = [["M", 2.2, 2.92], ["M", 3.16, 3.32], ["M", 3.4, 3.72], ["M", 3.76, 3.8], ["M", 3.92, 4.04], ["M", 4.147, 4.36], ["M", 4.44, 5.04], ["M", 8.18, 8.58], ["M", 8.62, 8.74], ["M", 8.82, 9.54], ["M", 9.7, 10.3], ["W", 11.64, 11.8], ["W", 11.88, 12.12], ["W", 12.16, 12.56], ["W", 12.68, 13.28], ["M", 15.39, 15.67], ["M", 15.71, 16.07], ["M", 16.27, 16.51], ["M", 16.59, 16.99], ["M", 17.15, 17.63], ["M", 17.83, 18.59], ["M", 18.87, 19.03], ["M", 19.11, 19.19], ["M", 19.27, 19.83], ["M", 19.93, 20.09], ["M", 20.17, 20.41], ["M", 20.49, 20.57], ["M", 20.61, 20.73], ["M", 20.81, 21.05], ["M", 21.09, 21.25], ["M", 21.29, 21.89], ["M", 26.84, 27.08], ["M", 27.24, 27.56], ["M", 27.64, 27.72], ["M", 27.8, 28.4], ["M", 28.78, 28.94], ["M", 29.02, 29.26], ["M", 29.34, 29.94], ["X", 34.24, 35.68], ["X", 36.0, 36.6], ["X", 38.91, 39.07], ["X", 39.15, 39.55], ["X", 39.63, 40.19], ["X", 40.27, 40.67], ["X", 40.87, 41.31], ["X", 45.83, 46.54], ["X", 46.9, 47.5], ["M", 49.06, 49.38], ["M", 49.46, 49.62], ["M", 49.7, 49.78], ["M", 49.82, 50.1], ["M", 50.14, 50.74], ["M", 51.19, 51.91], ["M", 52.23, 52.39], ["M", 52.43, 52.63], ["M", 52.71, 52.79], ["M", 52.87, 53.11], ["M", 53.19, 53.79], ["M", 54.11, 54.43], ["M", 54.59, 54.91], ["M", 55.07, 55.47], ["M", 55.59, 55.71], ["M", 55.79, 56.11], ["M", 56.19, 56.79]];
const NOTES = [ // [start, ende, uhrzeit, titel, text]
  [0.15, 4.4, '23:41', 'REGEL 1', 'Verkauf dem Mann mit der grauen Mütze NICHTS.'],
  [22.4, 26.6, '23:44', 'REGEL 2', 'Schau ihm NICHT in die Augen. Tu so, als würdest du aufräumen.'],
  [42.4, 45.75, '23:47', 'REGEL 3', 'Er weiß, wie du heißt. Wenn er „Ali“ sagt – geh ins LAGER. Sofort.'],
];
window.SUBS = SUBS; window.NOTES = NOTES;
const VOTE = 57.3, END = 61;
function clockAt(T) { return T < 22.4 ? '23:41' : T < 42.4 ? '23:44' : '23:47'; }
function lastNote(T) { let n = null; for (const r of NOTES) if (T >= r[0]) n = { title: r[3], text: r[4] }; return n; }
function mouthOf(who, T) {
  for (const [k, a, b] of WORDS) if (k === who && T > a && T < b) {
    const u = T - a, d = b - a, env = Math.min(1, u / 0.05, (b - T) / 0.06);
    const loud = who === 'M' && T > 49 && T < 51.2 ? 0.35 : 0;
    return clamp(env * (0.35 + loud + 0.45 * Math.abs(Math.sin(u * Math.PI * Math.max(1, Math.round(d / 0.16)) / d))), 0, 1);
  }
  return 0;
}
// ---------- Figuren-Animation ----------
const ALI = new THREE.Vector3(-0.35, 1.66, -3.2);
function lookAtYaw(P, from, target) { return Math.atan2(target.x - from.x, target.z - from.z); }
function pathPos(pts, T) { // pts: [t, x, z]
  if (T <= pts[0][0]) return { x: pts[0][1], z: pts[0][2], moving: false, dir: 0 };
  for (let i = 0; i < pts.length - 1; i++) {
    const [t0, x0, z0] = pts[i], [t1, x1, z1] = pts[i + 1];
    if (T <= t1) { const u = (T - t0) / (t1 - t0), mv = (x1 !== x0 || z1 !== z0); return { x: lerp(x0, x1, u), z: lerp(z0, z1, u), moving: mv, dir: Math.atan2(x1 - x0, z1 - z0), dist: Math.hypot(x1 - x0, z1 - z0) * u + i * 3 }; }
  }
  const l = pts[pts.length - 1]; return { x: l[1], z: l[2], moving: false, dir: 0 };
}
function walker(P, pts, T, faceWhenStill, extra = {}) {
  const p = pathPos(pts, T); const yaw = p.moving ? p.dir : faceWhenStill;
  const ph = (p.dist || 0) / 1.2 * Math.PI * 2;
  pose(P, { x: p.x, y: 0, z: p.z, ry: yaw, phase: ph, amp: p.moving ? 0.8 : 0, ...extra });
  return p;
}
function animateChars(T) {
  // Mohamed sitzt auf den Kisten
  const mY = lookAtYaw(MOH, { x: 1.75, z: -1.25 }, ALI);
  let mHY = 0, mHX = 0, mLX = 0, mLY = 0, mEye = 1, mBrow = 0;
  if (T > 17.7 && T < 22.4) { mHY = -1.15 * seg(T, 17.7, 18.2); mLX = -0.8; }                // schaut zum Fenster
  if (T > 28.6 && T < 34) { mHY = 1.0 * seg(T, 28.6, 29.0); mLX = 0.8; mEye = 1.15; }
  if (T > 33 && T < 49) { mHY = 0.65; mLX = 0.6; mEye = 1.15; mBrow = 0.5; }                   // beobachtet den Mann
  if (T > 49) { mEye = 1.3; mBrow = 1.1; mHY = 0; }
  if (T > 50.8) { mHX = 0.45 * seg(T, 50.8, 51.1); mLY = -0.9; }                                // liest Handy
  if (T > 56.4) { mHX = lerp(mHX, 0, seg(T, 56.4, 56.8)); mLY = 0; }
  pose(MOH, { x: 1.75, y: 0, z: -1.25, ry: mY, headY: mHY, headX: mHX, lookX: mLX, lookY: mLY, eyeS: mEye, brow: mBrow, blink: blinkAt(T, 0.7), mouth: mouthOf('M', T) });
  // Sitz-Pose
  MOH.hips.position.y = 0.72; MOH.chest.rotation.x = 0.12;
  MOH.legs.forEach((L, i) => { L.th.rotation.x = -1.45; L.th.rotation.z = (i ? 1 : -1) * 0.12; L.kn.rotation.x = 1.5; L.ft.rotation.x = 0; });
  const eat = (T > 4.5 && T < 9) ? Math.max(0, Math.sin((T - 4.5) * 1.6)) : 0;
  MOH.arms[0].sh.rotation.set(-0.75, 0, -0.15); MOH.arms[0].el.rotation.set(-0.9, 0, 0);
  const ph = seg(T, 50.6, 51.0);
  MOH.arms[1].sh.rotation.set(-0.6 - eat * 0.9 - ph * 0.45, 0, 0.1); MOH.arms[1].el.rotation.set(-0.8 - eat * 1.2 - ph * 0.9, 0, 0);
  mPhone.visible = T > 50.6; chips.visible = T < 50.6;
  mScreen.material.color.set(T > 50.8 && (T % 0.5 < 0.4 || T > 51.5) ? '#e8f4ff' : '#5a6f86');
  // Kundin
  const wp = [[9.0, 1.1, 4.6], [11.4, 0.05, -1.45], [14.3, 0.05, -1.45], [16.2, 1.1, 4.7], [99, 1.1, 9]];
  WOM.root.visible = T > 8.9 && T < 16.4;
  walker(WOM, wp, T, Math.PI, { mouth: mouthOf('W', T), blink: blinkAt(T, 0.3), headX: 0.05 });
  // Mann mit grauer Mütze
  const xp = [[0, -1.0, 6.0], [28.7, -1.0, 6.0], [29.6, 1.1, 4.7], [33.2, -0.3, -1.45], [99, -0.3, -1.45]];
  MAN.root.visible = true;
  const lean = seg(T, 46.6, 47.2) * (1 - seg(T, 56.2, 57.2));
  const mp = walker(MAN, xp, T, Math.PI, { mouth: mouthOf('X', T), blink: false, lean: lean * 0.22, headX: -0.05 - 0.1 * lean, lookX: 0, lookY: -0.1 });
  MAN.arms.forEach((A, i) => { A.sh.rotation.x = mp.moving ? A.sh.rotation.x * 0.3 : 0.05; A.sh.rotation.z = (i ? 1 : -1) * 0.05; A.el.rotation.x = -0.2; });
  if (!mp.moving && T > 33.2) MAN.root.position.x = -0.3 + Math.sin(T * 0.7) * 0.01;
  // Türen
  const dOpen = Math.max(bump(T, 8.7, 9.4, 10.0), bump(T, 15.4, 16.0, 16.7), bump(T, 28.6, 29.3, 30.0));
  door.rotation.y = -1.25 * dOpen;
  lagerDoor.rotation.y = -0.22 - 0.08 * Math.sin(T * 0.6);
  // Aufräumen
  const tidy = seg(T, 26.3, 26.8) * (1 - seg(T, 30.4, 30.8));
  gumBox.position.set(-0.25 + 0.12 * Math.sin((T - 26.3) * 2.2) * tidy, 1.1, CZ - 0.1);
}
function bump(T, a, b, c) { return T < a || T > c + 0.6 ? 0 : T < b ? ease((T - a) / (b - a)) : T < c ? 1 : 1 - ease((T - c) / 0.6); }

// ---------- Kamera (POV) ----------
const dirTo = (x, y, z) => { const dx = x - ALI.x, dy = y - ALI.y, dz = z - ALI.z; return [Math.atan2(dx, dz), Math.atan2(dy, Math.hypot(dx, dz))]; };
const PHONE = [0.02, -0.5], MOHD = dirTo(1.75, 1.35, -1.25), DOOR = dirTo(1.1, 1.45, 4.2), CUST = dirTo(0.05, 1.6, -1.45), WIN = dirTo(-1.0, 1.75, 6.0);
const DOWN = [-0.25, -0.62], MANB = dirTo(-0.3, 1.25, -1.45), MANF = dirTo(-0.3, 1.86, -1.2), BEHIND = [Math.PI - 0.15, -0.12], MATCH = [Math.PI + 0.3, -0.18];
const KEYS = [ // [t, [yaw,pitch], fov]
  [0, PHONE, 68], [4.2, PHONE, 68], [4.7, MOHD, 66], [8.6, MOHD, 66], [9.1, DOOR, 66], [10.6, DOOR, 66], [11.4, CUST, 64], [14.3, CUST, 64],
  [15.2, MOHD, 66], [17.7, MOHD, 66], [18.6, WIN, 60], [19.6, WIN, 60], [20.4, WIN, 24], [21.9, WIN, 24], [22.5, PHONE, 68], [26.2, PHONE, 68],
  [26.7, DOWN, 66], [28.5, DOWN, 66], [28.9, [0.12, -0.4], 68], [30.6, [0.02, -0.34], 68], [33.6, MANB, 64], [41.2, MANB, 64],
  [41.6, MATCH, 64], [42.0, MATCH, 64], [42.5, PHONE, 68], [46.4, PHONE, 68], [46.9, MANF, 50], [48.8, MANF, 46], [49.2, MOHD, 58],
  [50.8, MOHD, 58], [51.2, [MOHD[0], MOHD[1] - 0.12], 50], [56.6, [MOHD[0], MOHD[1] - 0.1], 46], [57.3, MANF, 56], [61, MANF, 52],
];
function camAt(T) {
  let i = 0; while (i < KEYS.length - 2 && T > KEYS[i + 1][0]) i++;
  const [t0, a0, f0] = KEYS[i], [t1, a1, f1] = KEYS[i + 1]; const u = ease((T - t0) / (t1 - t0));
  let dy = a1[0] - a0[0]; const yaw = a0[0] + dy * u, pitch = a0[1] + (a1[1] - a0[1]) * u, fov = f0 + (f1 - f0) * u;
  return { yaw, pitch, fov };
}
const phoneUp = T => { let v = 0; for (const [a, b] of NOTES) v = Math.max(v, seg(T, a - 0.35, a) * (1 - seg(T, b - 0.3, b + 0.05))); return v; };
function cameraAt(T) {
  const c = camAt(T);
  const breath = Math.sin(T * 1.6) * 0.012, sway = Math.sin(T * 0.9) * 0.01;
  const nerv = seg(T, 28.6, 29.5) * 0.5 + seg(T, 46.6, 47.2) * 0.5;
  const jit = (Math.sin(T * 23.1) + Math.sin(T * 17.3)) * 0.004 * nerv;
  camera.position.set(ALI.x + sway, ALI.y + breath, ALI.z);
  camera.rotation.order = 'YXZ'; camera.rotation.set(c.pitch + jit, c.yaw + Math.PI, 0);
  camera.fov = c.fov; camera.updateProjectionMatrix();
  // Handy
  const up = phoneUp(T), vib = NOTES.some(([a]) => T > a && T < a + 0.45) ? Math.sin(T * 120) * 0.004 : 0;
  hand.position.set(0.03 + vib, lerp(-0.42, -0.105, ease(up)), -0.4);
  hand.rotation.set(lerp(-0.35, 0.0, up), 0.05, -0.06 + vib * 4);
  hand.visible = up > 0.02 || (T > 30.6 && T < 42.2);
  if (T > 30.6 && T < 42.2 && up < 0.02) { hand.position.set(0.16, -0.36, -0.45); hand.rotation.set(-0.4, -0.2, -0.3); }
  drawScreen(clockAt(T), lastNote(T));
}

// ---------- Overlays ----------
const subEl = document.getElementById('sub'), noteEl = document.getElementById('note'), voteEl = document.getElementById('vote');
function overlays(T) {
  let cur = null; for (const r of SUBS) if (T >= r[0] && T < r[1]) cur = r;
  subEl.style.display = cur && T < VOTE ? 'block' : 'none';
  if (cur) { subEl.textContent = cur[2]; subEl.style.transform = `translateX(-50%) scale(${1 + 0.12 * (1 - ease((T - cur[0]) / 0.12))})`; }
  let n = null; for (const r of NOTES) if (T >= r[0] && T < r[1]) n = r;
  if (n) {
    noteEl.style.display = 'block';
    const slide = ease((T - n[0]) / 0.25) * (1 - ease((T - (n[1] - 0.25)) / 0.25));
    noteEl.style.transform = `translateY(${(1 - slide) * -260}px)`; noteEl.style.opacity = slide;
    noteEl.querySelector('.time').textContent = n[2]; noteEl.querySelector('.title').textContent = n[3]; noteEl.querySelector('.body').textContent = n[4];
  } else noteEl.style.display = 'none';
  if (T >= VOTE) {
    voteEl.style.display = 'block'; const v = ease((T - VOTE) / 0.35);
    voteEl.style.opacity = v; voteEl.querySelector('.panel').style.transform = `scale(${0.9 + 0.1 * v})`;
    const pulse = 1 + 0.04 * Math.sin((T - VOTE) * 6);
    voteEl.querySelectorAll('.opt .icon').forEach(e => e.style.transform = `scale(${pulse})`);
  } else voteEl.style.display = 'none';
}

function flickerAt(T) {
  const h = x => { const v = Math.sin(x * 127.1) * 43758.5453; return v - Math.floor(v); };
  let f = 1;
  for (const [a, d] of [[28.62, 0.9], [46.88, 1.1], [54.1, 0.5]]) if (T > a && T < a + d) {
    const k = Math.floor((T - a) * 18); f = Math.min(f, h(k + a) < 0.45 ? 0.12 + 0.2 * h(k * 3.1) : 0.85);
  }
  return f;
}
const neonBase = neonGlow.intensity, ceilBase = ceil.intensity;
window.renderAt = (T) => {
  const fl = flickerAt(T); ceil.intensity = ceilBase * fl; ROOML.forEach(p => p.intensity = 2.2 * (0.3 + 0.7 * fl));
  neonGlow.intensity = neonBase * (T > 46.88 && T < 47.6 && fl < 0.5 ? 0.2 : 1);
  updateRain(T);
  animateChars(T); cameraAt(T); overlays(T);
  renderer.setRenderTarget(rt); effect.render(scene, camera);
  renderer.setRenderTarget(null); renderer.render(postScene, postCam);
  return true;
};
window.ready = true;
