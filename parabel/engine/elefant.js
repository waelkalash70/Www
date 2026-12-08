/* LEKTION 02 – DAS SEIL (Elefant am Pflock) */
HUDNR = '02'; HUDTITLE = 'DAS SEIL';

// ---------- Kulisse ----------
function savanna(T, mood = 0) { // mood 0 Tag, 1 Rückblende (sepia), 2 Abend
  const sky = [['#9fdcf5', '#e9f7fb'], ['#e8c99a', '#f5e6c8'], ['#f39c6b', '#fcd58e']][mood];
  const g = ctx.createLinearGradient(0, -400, 0, 1350); g.addColorStop(0, sky[0]); g.addColorStop(1, sky[1]);
  ctx.fillStyle = g; ctx.fillRect(-1200, -1200, W + 2400, 2600);
  // Sonne
  C(mood === 2 ? 760 : 820, mood === 2 ? 1000 : 420, 110); ctx.fillStyle = mood === 2 ? '#ffd27a' : '#fff3b0'; ctx.fill();
  // Hügel
  ctx.fillStyle = mood === 1 ? '#c9b27e' : mood === 2 ? '#c98a5a' : '#b9cf7a';
  SM([[-1200, 1250], [-300, 1120], [300, 1180], [900, 1090], [1700, 1200], [2400, 1260], [2400, 1500], [-1200, 1500]]); ctx.fill();
  // Akazien
  [[-150, 1180, 0.8], [1180, 1150, 0.7]].forEach(([x, y, s]) => acacia(x, y, s, 0, mood));
  // Boden
  ctx.fillStyle = mood === 1 ? '#dcc391' : mood === 2 ? '#d9a06e' : '#e4c88f'; ctx.fillRect(-1200, 1300, W + 2400, 1400);
  LN(-1200, 1300, W + 1200, 1300, 7);
  ctx.save(); ctx.globalAlpha = 0.25; for (let i = 0; i < 40; i++) { const x = -1000 + hash(i) * 3000, y = 1360 + hash(i + 9) * 600; E(x, y, 30 + hash(i + 2) * 30, 8); ctx.fillStyle = '#8a6a3a'; ctx.fill(); } ctx.restore();
}
function acacia(x, y, s, rot = 0, mood = 0, roots = 0) {
  withT(x, y, rot, s, s, () => {
    if (roots > 0) { for (let i = 0; i < 5; i++) { const a = -0.9 + i * 0.45; LN(0, 0, Math.sin(a) * 120 * roots, 40 + Math.cos(a) * 70 * roots, 12, '#6b4226'); } }
    PL([[-26, 0], [26, 0], [18, -260], [80, -420], [60, -430], [6, -300], [-40, -440], [-60, -430], [-18, -260]]); fs('#7a4b2a');
    const leaf = mood === 2 ? '#7f9a4a' : '#6fae4c';
    SM([[-230, -430], [-120, -520], [60, -540], [230, -500], [260, -440], [120, -400], [-120, -400]]); fs(leaf);
    SM([[-150, -480], [-40, -560], [120, -560], [190, -510], [80, -470], [-60, -460]]); fs(shade(leaf, 1.15), 0);
  });
}
function stake(x, y, s = 1, lift = 0, rot = 0) {
  withT(x, y - lift, rot, s, s, () => { RR(-20, -80, 40, 120, 8); fs('#8a5a32'); LN(-20, -50, 20, -50, 5, '#5e3a1e'); PL([[-20, 40], [20, 40], [0, 70]]); fs('#8a5a32'); });
  if (lift < 5) { E(x, y + 40, 50, 12); ctx.fillStyle = 'rgba(90,60,30,0.35)'; ctx.fill(); }
}
function rope(x1, y1, x2, y2, sag = 30, col = '#e2c27a') {
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.quadraticCurveTo((x1 + x2) / 2, Math.max(y1, y2) + sag, x2, y2);
  ctx.lineWidth = 15; ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.stroke();
  ctx.lineWidth = 8; ctx.strokeStyle = col; ctx.stroke();
}
// Elefant, Blick nach rechts; Füße auf y. o: {s, trunk(-1..1 hoch), walk, ear, sad, sit, eyeLook, baby}
function elephant(x, y, o = {}) {
  const s = o.s || 1, col = o.col || '#9aa3b5', dk = shade(col, 0.8), baby = o.baby ? 1 : 0;
  const res = {};
  withT(x, y, o.rot || 0, s * (o.dir || 1), s, () => {
    const sit = o.sit || 0;
    const legH = lerp(200, 150, baby) * (1 - sit * 0.45);
    const bodyY = -legH - lerp(150, 120, baby);
    const legs = [[-150, 0.5], [110, 0], [-110, 0], [150, 0.5]]; // x, phase
    const legDraw = (lx, ph, c) => { const sw = o.walk ? Math.sin(o.walk * 7 + ph * Math.PI) * 18 : 0; RR(lx - 45 + sw, bodyY + 40, 90, -bodyY - 40 + 2, 30); fs(c); for (let k = -1; k <= 1; k++) { E(lx + sw + k * 24, -8, 11, 9); fs('#f2ece0', 4); } };
    legDraw(legs[0][0] + 30, 0.5, dk); legDraw(legs[1][0] + 30, 0, dk);
    // Schwanz
    LN(-230, bodyY - 20, -270, bodyY + 80, 9); C(-272, bodyY + 92, 12); fs(INK, 0);
    // Körper
    shaded(() => { E(0, bodyY, 250, lerp(170, 150, baby)); }, col, dk, 0, -28);
    legDraw(legs[2][0], 0.3, col); legDraw(legs[3][0], 0.8, col);
    res.ankle = [x + (o.dir || 1) * s * (legs[3][0] + (o.walk ? Math.sin(o.walk * 7 + 0.8 * Math.PI) * 18 : 0)), y - 40 * s];
    // Kopf
    const hx = 220, hy = bodyY - lerp(90, 60, baby), hr = lerp(135, 125, baby);
    // Rüssel
    const tr = o.trunk || 0;
    const p0 = [hx + 70, hy + 40], p1 = [hx + 150, hy + 140 - tr * 220], p2 = [hx + 150 + tr * 120, hy + 300 - tr * 420];
    const tip = [hx + 120 + tr * 260, hy + 360 - tr * 560];
    ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(...p0); ctx.bezierCurveTo(...p1, ...p2, ...tip); ctx.lineWidth = lerp(64, 52, baby) + 14; ctx.strokeStyle = INK; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(...p0); ctx.bezierCurveTo(...p1, ...p2, ...tip); ctx.lineWidth = lerp(64, 52, baby); ctx.strokeStyle = col; ctx.stroke();
    res.tip = [x + (o.dir || 1) * s * tip[0], y + s * tip[1]];
    shaded(() => { C(hx, hy, hr); }, col, dk, 10, -18);
    // Ohr
    const ef = 1 + (o.ear || 0) * 0.15;
    withT(hx - 60, hy - 10, 0, ef, 1, () => { SM([[0, -110], [-120, -90], [-150, 20], [-90, 120], [10, 80], [30, -20]]); fs(shade(col, 0.92)); SM([[-10, -80], [-95, -65], [-115, 15], [-70, 85], [0, 55]]); fs('#e6a9b0', 0); });
    // Auge
    const ex = hx + 45, ey = hy - 25;
    E(ex, ey, 20, 24); fs('#fff', 5); C(ex + 4, ey + (o.eyeLook || 0) * 10, 11); ctx.fillStyle = INK; ctx.fill(); C(ex, ey - 6 + (o.eyeLook || 0) * 10, 4); ctx.fillStyle = '#fff'; ctx.fill();
    if (o.sad) { LN(ex - 26, ey - 36 + o.sad * 4, ex + 22, ey - 44 - o.sad * 6, 7); }
    if (baby) { C(hx + 70, hy + 20, 14); ctx.fillStyle = 'rgba(240,130,150,0.5)'; ctx.fill(); }
  });
  return res;
}
function thoughtBubble(x, y, r, a, inner) {
  alpha(a, () => {
    C(x - r * 0.55, y + r * 1.15, 18); fs('#fff', 6); C(x - r * 0.35, y + r * 0.95, 28); fs('#fff', 6);
    C(x, y, r); fs('#fff', 8);
    ctx.save(); C(x, y, r - 8); ctx.clip(); inner(); ctx.restore(); C(x, y, r); fs(null, 8);
  });
}
function schoolBG() {
  ctx.fillStyle = '#e9e2d0'; ctx.fillRect(0, 0, W, H);
  RR(140, 300, 800, 430, 20); fs('#2f5d4a'); txt('a² + b² = ?', 540, 470, 90, '#f3f3f3', 'center', 0, 600); LN(300, 600, 780, 600, 6, '#cfd8d3');
  ctx.fillStyle = '#c8a77e'; ctx.fillRect(0, 1350, W, 600); LN(0, 1350, W, 1350, 7);
}

// ---------- Ablauf ----------
let t = {};
function anchors() {
  t = { baum: at('Er', 1), seil: at('Aber', 1), klein: at('Als'), gezogen: at('gezogen'), tagelang: at('Tagelang'), bis: at('Bis'),
    pflock: at('Der', 1), irgend: at('Irgendwann'), jahre: at('Jahre'), ruck: at('Ein', 1), aber2: at('Aber', 2), spuert: at('Er', 6),
    nicht: at('Nicht', 2), erinnerung: at('Die', 1), dumm: at('Dummer'), mit12: at('Mit', 1), mit16: at('Mit', 2), heute: at('Heute'),
    dasselbe: at('dasselbe') - 0.6, nur: at('Nur'), welches: at('Welches'), denn: at('Denn') };
  t.e1 = t.mit12; t.end = window.DUR + 1.2;
  HIDECAP = T => T >= t.welches - 0.1 && T < t.denn - 0.1;
}

function SCN(T) {
  // ===== 1: 5 Tonnen =====
  if (T < t.baum) {
    camera(lerp(0.95, 1.02, lin(T, 0, t.baum)), 540, 1000, 0, T, () => {
      savanna(T);
      elephant(500, 1420, { s: 1.15, trunk: 0.1 + Math.sin(T * 2) * 0.05, ear: Math.sin(T * 3) * 0.5 });
      const p = backOut((T - 1.0) / 0.35);
      if (T > 1.0) withT(540, 520, -0.05, p, p, () => { RR(-250, -90, 500, 180, 40); fs('#ffd23f', 8); txt('5 TONNEN', 0, 6, 96, INK, 'center', 0); });
    });
    flash(T, 0, 0.3);
    return;
  }
  // ===== 2: Baum ausreißen =====
  if (T < t.seil) {
    const p = lin(T, t.baum + 0.4, t.seil - 0.2);
    camera(1.0, 540, 980, p > 0.55 && p < 0.7 ? 12 : 0, T, () => {
      savanna(T);
      const tr = lerp(0.2, 0.9, ease(p * 1.6));
      const pull = ease((p - 0.55) / 0.4);
      acacia(740 + pull * 60, 1320 - pull * 80, 1.1, -pull * 0.7, 0, pull);
      elephant(330 - pull * 30, 1420, { s: 1.0, trunk: tr, ear: 0.6 });
      if (pull > 0) { ctx.save(); ctx.globalAlpha = (1 - pull) * 0.8; for (let i = 0; i < 8; i++) { C(860 + hash(i) * 200 - 100, 1320 - pull * 120 * hash(i + 4), 30 + 30 * pull); ctx.fillStyle = '#d6b98a'; ctx.fill(); } ctx.restore(); }
    });
    flash(T, t.baum, 0.2);
    return;
  }
  // ===== 3: dünnes Seil =====
  if (T < t.klein) {
    const p = seg(T, t.seil, t.seil + 1.2);
    camera(lerp(1.0, 2.3, p), lerp(540, 690, p), lerp(1000, 1330, p), 0, T, () => {
      savanna(T);
      stake(820, 1380);
      const r = elephant(400, 1420, { s: 1.0, trunk: 0.05, ear: 0.2, eyeLook: 1 });
      rope(r.ankle[0], r.ankle[1], 820, 1330, 20);
      alpha(seg(T, t.seil + 1.4, t.seil + 1.8), () => { txt('1 cm', 760, 1240, 50, '#fff', 'center', 10); LN(735, 1262, 785, 1262, 5, '#fff'); });
    });
    return;
  }
  // ===== 4: Rückblende Baby =====
  if (T < t.jahre) {
    const pulling = T >= t.gezogen && T < t.irgend;
    const sitting = seg(T, t.irgend + 0.3, t.irgend + 1.2);
    // Tag/Nacht bei „Tagelang“
    const night = T > t.tagelang && T < t.pflock ? (Math.sin((T - t.tagelang) * 6) * 0.5 + 0.5) * 0.55 : 0;
    const zoomPflock = T >= t.pflock && T < t.irgend;
    camera(zoomPflock ? lerp(1.6, 1.9, lin(T, t.pflock, t.irgend)) : 1.15, zoomPflock ? 760 : 560, zoomPflock ? 1300 : 1150, pulling && !zoomPflock ? 4 : 0, T, () => {
      savanna(T, 1);
      stake(800, 1380, 1, 0, pulling ? Math.sin(T * 30) * 0.02 : 0);
      const lean = pulling ? -0.08 - Math.sin(T * 8) * 0.03 : 0;
      const r = elephant(lerp(400, 360, pulling ? 1 : 0), 1420, { s: 0.55, baby: 1, col: '#a7aec0', trunk: pulling ? 0.4 + Math.sin(T * 8) * 0.1 : 0, rot: lean, sad: T > t.bis ? 1 : 0, sit: sitting, walk: pulling ? T * 0.6 : 0, ear: pulling ? 0.8 : 0 });
      rope(r.ankle[0], r.ankle[1], 800, 1330, pulling ? 2 : 25);
      if (T > t.bis && T < t.irgend) { sweat(r.ankle[0] - 80, 1150, 0.7); }
      if (T > t.bis && T < t.pflock) alpha(pulse(T, t.bis, t.pflock, 0.15), () => { star(r.ankle[0], r.ankle[1] - 20, 50, 22, 7, T * 3); fs('#ff8b7b', 5); });
      if (zoomPflock) alpha(seg(T, t.pflock + 0.6, t.pflock + 1.0), () => { withT(860, 1180, -0.05, 1, 1, () => { RR(-110, -50, 220, 100, 26); fs('#ffd23f', 6); txt('0 mm', 0, 4, 60, INK, 'center', 0); }); });
    });
    // Rückblenden-Rahmen
    ctx.save(); ctx.globalAlpha = 0.25; ctx.fillStyle = '#5a3c1a'; ctx.fillRect(0, 0, W, H); ctx.restore();
    fadeBlack(night * 0.6);
    alpha(pulse(T, t.klein, t.klein + 2.2, 0.3), () => { withT(540, 330, 0, 1, 1, () => { RR(-230, -50, 460, 100, 30); fs('rgba(29,27,38,0.85)', 0); txt('FRÜHER', 0, 4, 60, '#ffd23f', 'center', 0); }); });
    if (T > t.tagelang && T < t.pflock) { const d = Math.floor((T - t.tagelang) * 6 / (2 * Math.PI)) + 1; txt('TAG ' + (d + 1), 540, 400, 90, '#fff', 'center', 14); }
    flash(T, t.klein, 0.4, '#fff');
    return;
  }
  // ===== 5: Jahre später – Riese, Ruck (Was-wäre-wenn) =====
  if (T < t.spuert) {
    const grow = seg(T, t.jahre + 0.4, t.jahre + 2.6);
    const whatIf = T >= t.ruck && T < t.aber2;
    const wp = lin(T, t.ruck + 0.2, t.ruck + 1.0);
    camera(lerp(1.15, 1.0, grow), 560, lerp(1150, 1000, grow), whatIf && wp < 0.4 && wp > 0.1 ? 14 : 0, T, () => {
      savanna(T);
      const sLift = whatIf ? easeOut(wp) * 700 : 0;
      stake(800 + (whatIf ? wp * 120 : 0), 1380, 1, sLift, whatIf ? wp * 4 : 0);
      const r = elephant(400, 1420, { s: lerp(0.55, 1.0, grow), baby: grow < 0.5 ? 1 : 0, rot: whatIf ? -0.06 * (1 - wp) : 0, trunk: 0.05, ear: whatIf ? 0.8 : 0 });
      if (!whatIf) rope(r.ankle[0], r.ankle[1], 800, 1330, 20);
      else rope(r.ankle[0], r.ankle[1], 800 + wp * 120, 1330 - sLift, 0);
      if (whatIf && wp < 0.6) for (let i = 0; i < 6; i++) { alpha(1 - wp / 0.6, () => { C(800 + (hash(i) - 0.5) * 200, 1380 - hash(i + 3) * 120 * wp, 30 + 40 * wp); ctx.fillStyle = '#d6b98a'; ctx.fill(); }); }
    });
    if (whatIf) { ctx.save(); ctx.strokeStyle = '#ffd23f'; ctx.lineWidth = 16; ctx.setLineDash([40, 26]); ctx.strokeRect(30, 30, W - 60, H - 60); ctx.restore(); txt('ER KÖNNTE…', 540, 360, 80, '#ffd23f', 'center', 14); }
    if (T < t.jahre + 2.2) alpha(pulse(T, t.jahre, t.jahre + 2.2, 0.3), () => { withT(540, 360, 0, 1, 1, () => { RR(-300, -50, 600, 100, 30); fs('rgba(29,27,38,0.85)', 0); txt('JAHRE SPÄTER', 0, 4, 60, '#ffd23f', 'center', 0); }); });
    if (T > t.aber2) flash(T, t.aber2, 0.3, '#000');
    flash(T, t.jahre, 0.3);
    return;
  }
  // ===== 6: spürt das Seil, bleibt stehen; Erinnerung =====
  if (T < t.dumm) {
    const legZoom = T < t.nicht;
    const mem = seg(T, t.erinnerung - 0.1, t.erinnerung + 0.5);
    camera(legZoom ? lerp(2.0, 2.2, lin(T, t.spuert, t.nicht)) : lerp(1.0, 1.1, lin(T, t.nicht, t.dumm)), legZoom ? 700 : 560, legZoom ? 1300 : 960, 0, T, () => {
      savanna(T);
      stake(800, 1380);
      const r = elephant(400, 1420, { s: 1.0, trunk: 0.0, eyeLook: legZoom ? 1 : 0.4, sad: 0.6 });
      rope(r.ankle[0], r.ankle[1], 800, 1330, 20);
      if (T > t.nicht && T < t.erinnerung) { const p = backOut((T - t.nicht) / 0.3); withT(700, 1300, 0, p, p, () => { LN(-60, -60, 60, 60, 22, '#e8402e'); LN(60, -60, -60, 60, 22, '#e8402e'); }); }
      thoughtBubble(800, 620, 230, mem, () => {
        ctx.fillStyle = '#e8c99a'; ctx.fillRect(560, 380, 480, 480);
        ctx.fillStyle = '#dcc391'; ctx.fillRect(560, 700, 480, 200);
        const rr = elephant(720, 760, { s: 0.3, baby: 1, col: '#a7aec0', rot: -0.08 - Math.sin(T * 8) * 0.03, trunk: 0.4, sad: 1 });
        stake(930, 750, 0.5); rope(rr.ankle[0], rr.ankle[1], 930, 730, 2);
      });
    });
    if (T > t.nicht) flash(T, t.nicht, 0.2);
    return;
  }
  // ===== 7: Dummer Elefant, denkst du? =====
  if (T < t.mit12) {
    const p = seg(T, t.dumm, t.dumm + 0.5);
    camera(lerp(1.1, 3.4, easeOut(p)), lerp(560, 720, p), lerp(960, 950, p), 0, T, () => { savanna(T); stake(800, 1380); const r = elephant(400, 1420, { s: 1.0, sad: 0.6 }); rope(r.ankle[0], r.ankle[1], 800, 1330, 20); });
    ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = `rgba(128,128,128,${0.9 * p})`; ctx.fillRect(0, 0, W, H); ctx.restore();
    vignetteSoft(0.6 * p);
    flash(T, t.dumm, 0.15);
    return;
  }
  // ===== 8: Mensch – Kindheit =====
  if (T < t.heute) {
    if (T < t.mit16) {
      schoolBG();
      camera(1.0, 540, 1060, 0, T, () => {
        RR(250, 1180, 580, 40, 10); fs('#a0703f'); LN(300, 1220, 300, 1500, 14); LN(780, 1220, 780, 1500, 14);
        person({ x: 540, y: 1500, s: 0.8, hood: '#2bb3a3', armL: [-1.4, -0.4], armR: [1.4, 0.4], head: 0.35 });
        withT(540, 1160, -0.05, 1, 1, () => { RR(-150, -40, 300, 80, 6); fs('#fff', 5); const pp = backOut((T - t.mit12 - 0.8) / 0.3); if (T > t.mit12 + 0.8) withT(90, -10, 0, pp, pp, () => { C(0, 0, 50); fs(null, 8, '#e8402e'); txt('5', 0, 4, 70, '#e8402e', 'center', 0); }); });
        alpha(seg(T, at('Ich', 1) - 0.1, at('Ich', 1) + 0.2), () => bubble(540, 690, 700, 150, 540, 840, '„Ich bin schlecht in Mathe.“', 50));
      });
    } else {
      roomBG2();
      camera(1.0, 540, 1110, 0, T, () => {
        [[730, '#e86a8a'], [850, '#ffb347'], [960, '#6a8ae8']].forEach(([x, c], i) => person({ x, y: 1640, s: 0.85, hood: c, armL: [-0.4 + Math.sin(T * 5 + i) * 0.3, -0.6], head: 0.1 * Math.sin(T * 3 + i) }));
        person({ x: 260, y: 1640, s: 0.9, hood: '#2bb3a3', head: 0.35, armL: [-0.1, 0], armR: [0.1, 0] });
        alpha(seg(T, at('Mich') - 0.1, at('Mich') + 0.2), () => bubble(380, 760, 640, 150, 280, 960, '„Mich mag sowieso keiner.“', 50));
      });
    }
    flash(T, T < t.mit16 ? t.mit12 : t.mit16, 0.2);
    return;
  }
  // ===== 9: Erwachsen – das gleiche dünne Seil =====
  if (T < t.welches) {
    roomBG2(T > t.dasselbe && T < t.nur ? 1020 : 1160);
    const grow = seg(T, t.nur, t.nur + 1.2);
    camera(T > t.dasselbe && T < t.nur ? 1.35 : 1.0, T > t.dasselbe && T < t.nur ? 600 : 540, T > t.dasselbe && T < t.nur ? 1450 : 1300, 0, T, () => {
      const s = lerp(1.0, 1.3, grow);
      person({ x: 300, y: 1640, s, hood: '#2bb3a3', armL: [-0.2, -0.1], armR: [0.2, 0.1], head: 0.12 });
      const ankle = [300 + 20 * s, 1625];
      stake(820, 1660, 0.9); rope(ankle[0], ankle[1], 820, 1620, 25);
      // Sätze am Seil
      const tags = [['schlecht in Mathe', 0.35], ['mag mich keiner', 0.7]];
      tags.forEach(([s2, f], i) => { const ap = backOut((T - t.heute - 1.5 - i * 0.6) / 0.3); if (T > t.heute + 1.5 + i * 0.6) { const x = lerp(ankle[0], 820, f), y = lerp(ankle[1], 1620, f) + 22; withT(x, y + 70 + i * 110, (i ? 0.08 : -0.08), ap * 0.8, ap * 0.8, () => { LN(0, -70 - i * 110 / 0.8, 0, -40, 5); RR(-170, -40, 340, 80, 14); fs('#fff4d6', 6); txt(s2, 0, 2, 38, INK, 'center', 0); }); } });
      if (T > t.dasselbe && T < t.nur) alpha(seg(T, t.dasselbe, t.dasselbe + 0.3), () => txt('DASSELBE SEIL', 580, 1260, 64, '#ffd23f', 'center', 12));
      if (T > t.nur) { RR(880, 760, 50, 880, 25); fs('#fff'); for (let i = 0; i < 12; i++) LN(880, 1640 - i * 72, 905, 1640 - i * 72, 5); const ay = 1640 - 520 * s; LN(860, ay, 950, ay, 8, '#e8402e'); txt('▲', 975, ay, 40, '#7be07b', 'left', 6); }
    });
    flash(T, t.heute, 0.2);
    return;
  }
  // ===== 10: Frage =====
  if (T < t.denn) {
    roomBG2(1160);
    camera(1.0, 540, 1300, 0, T, () => { person({ x: 300, y: 1640, s: 1.3, hood: '#2bb3a3' }); stake(820, 1660, 0.9); rope(326, 1625, 820, 1620, 25); });
    ctaCard(T, t.welches - 0.1, 'Welches Seil hält', 'dich noch fest?', 'Schick es jemandem, der es braucht');
    return;
  }
  // ===== 11: Schluss – Abendsonne =====
  {
    const p = lin(T, t.denn, t.end);
    camera(lerp(1.0, 1.25, ease(p)), lerp(540, 560, p), 1000, 0, T, () => {
      savanna(T, 2); stake(800, 1380);
      const r = elephant(400, 1420, { s: 1.0, sad: 0.4, trunk: 0.02 }); rope(r.ankle[0], r.ankle[1], 800, 1330, 20);
    });
    flash(T, t.denn, 0.25);
    fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
  }
}
function roomBG2(fl = 1350) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#dfe7f3'); g.addColorStop(1, '#cfd9ea'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = '#b9a58c'; ctx.fillRect(0, fl, W, 2000); LN(0, fl, W, fl, 7);
  RR(700, 290, 260, 330, 12); fs('#bfe6f5'); LN(830, 290, 830, 620, 7); LN(700, 455, 960, 455, 7);
}

SCENE = SCN;
(async () => { await boot('../vo/elefant.json'); anchors(); window.ready = true; })();
