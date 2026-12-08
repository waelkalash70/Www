/* LEKTION 01 – DER DECKEL (Floh im Glas) */
HUDNR = '01'; HUDTITLE = 'DER DECKEL';

// ---------- Bausteine ----------
function labBG(T, warm = 0) {
  const g = ctx.createLinearGradient(0, 0, 0, 1500);
  g.addColorStop(0, warm ? '#f3c98f' : '#bfe6df'); g.addColorStop(1, warm ? '#f7dcb0' : '#def3ee');
  ctx.fillStyle = g; ctx.fillRect(-600, -800, W + 1200, 2300);
  // Fliesen
  ctx.save(); ctx.globalAlpha = 0.18; ctx.strokeStyle = warm ? '#b07a45' : '#5f9e93'; ctx.lineWidth = 4;
  for (let y = 300; y < 1460; y += 120) { ctx.beginPath(); ctx.moveTo(-600, y); ctx.lineTo(W + 600, y); ctx.stroke(); }
  for (let x = -600; x < W + 600; x += 120) { ctx.beginPath(); ctx.moveTo(x, 300); ctx.lineTo(x, 1460); ctx.stroke(); }
  ctx.restore();
  // Regal mit Kolben
  RR(-200, 330, 1480, 34, 10); fs('#9a6a44');
  const fl = [[80, '#ff8b7b'], [230, '#7ad0ff'], [820, '#b7f07b'], [960, '#ffd23f']];
  fl.forEach(([x, c], i) => { const h = 120 + (i % 2) * 40; ctx.beginPath(); ctx.moveTo(x - 18, 330 - h); ctx.lineTo(x + 18, 330 - h); ctx.lineTo(x + 18, 330 - h * 0.55); ctx.lineTo(x + 55, 324); ctx.lineTo(x - 55, 324); ctx.lineTo(x - 18, 330 - h * 0.55); ctx.closePath(); fs('rgba(255,255,255,0.55)', 6);
    ctx.save(); ctx.clip(); ctx.fillStyle = c; ctx.fillRect(x - 60, 330 - h * 0.35, 120, h); ctx.restore(); ctx.beginPath(); ctx.moveTo(x - 18, 330 - h); ctx.lineTo(x + 18, 330 - h); ctx.lineTo(x + 18, 330 - h * 0.55); ctx.lineTo(x + 55, 324); ctx.lineTo(x - 55, 324); ctx.lineTo(x - 18, 330 - h * 0.55); ctx.closePath(); fs(null, 6); });
  // Tisch
  ctx.fillStyle = '#c98b55'; ctx.fillRect(-600, 1460, W + 1200, 900);
  ctx.fillStyle = '#b07440'; ctx.fillRect(-600, 1460, W + 1200, 26);
  LN(-600, 1460, W + 600, 1460, 7);
  ctx.save(); ctx.globalAlpha = 0.25; ctx.strokeStyle = '#8a5a30'; ctx.lineWidth = 5;
  for (let i = 0; i < 7; i++) { ctx.beginPath(); const y = 1560 + i * 70; ctx.moveTo(-600, y); ctx.bezierCurveTo(200, y + 20, 700, y - 25, W + 600, y + 8); ctx.stroke(); }
  ctx.restore();
}

// Floh, Blick nach rechts. ext: 0 = gehockt, 1 = Beine gestreckt
function flea(x, y, s, dir = 1, ext = 0, look = 0, mood = 0) {
  withT(x, y, 0, s * dir, s, () => {
    const col = '#8b4a2b', dk = '#5e2f1a';
    // Hinterbein (hinten)
    const knee = [lerp(-95, -70, ext), lerp(-75, -5, ext)], foot = [lerp(-40, -125, ext), lerp(0, 40, ext)];
    limb3([-30, -40], knee, foot, 16, dk);
    // Körper
    shaded(() => { E(-5, -70, 78, 58, -0.25); }, col, dk, 10, 14);
    ctx.save(); E(-5, -70, 78, 58, -0.25); ctx.clip(); for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc(-70 + i * 38, -150, 95, 0.9, 1.55); ctx.lineWidth = 5; ctx.strokeStyle = dk; ctx.stroke(); } ctx.restore();
    glint(-20, -105, 18, 0.5);
    // Beine vorne
    limb3([30, -30], [55, -10 + ext * 10], [62, 0 + ext * 25], 12, dk);
    limb3([0, -25], [12, -5 + ext * 10], [5, 2 + ext * 25], 12, dk);
    // Hinterbein vorne
    limb3([-15, -42], [knee[0] + 20, knee[1] + 5], [foot[0] + 25, foot[1]], 18, col);
    // Kopf
    shaded(() => { C(72, -48, 34); }, col, dk, 6, 6);
    LN(92, -72, 118, -106 - look * 6, 6); C(120, -108 - look * 6, 7); fs(INK, 0);
    LN(100, -26, 116, 6, 7);
    // Auge
    E(80, -56, 19, 21); fs('#fff', 5);
    C(85 + look * 0, -58 - look * 8, 10); ctx.fillStyle = INK; ctx.fill(); C(81, -63 - look * 8, 3.5); ctx.fillStyle = '#fff'; ctx.fill();
    if (mood > 0) { LN(62, -80 + mood * 4, 96, -78 - mood * 2, 6); } // Braue (traurig/genervt)
  });
}

function jar(x, by, w, h, opt = {}) {
  // Hinterwand
  const L = x - w / 2, R = x + w / 2, top = by - h, neck = 55;
  const body = () => { ctx.beginPath(); ctx.moveTo(L + 40, top + neck + 30); ctx.quadraticCurveTo(L, top + neck + 50, L, top + neck + 120); ctx.lineTo(L, by - 50); ctx.quadraticCurveTo(L, by, L + 50, by); ctx.lineTo(R - 50, by); ctx.quadraticCurveTo(R, by, R, by - 50); ctx.lineTo(R, top + neck + 120); ctx.quadraticCurveTo(R, top + neck + 50, R - 40, top + neck + 30); ctx.lineTo(R - 40, top); ctx.lineTo(L + 40, top); ctx.closePath(); };
  if (opt.back) { body(); ctx.fillStyle = 'rgba(170,220,245,0.25)'; ctx.fill(); return; }
  body(); ctx.fillStyle = 'rgba(200,235,255,0.22)'; ctx.fill();
  body(); fs(null, 8);
  // Gewinde
  for (let i = 0; i < 3; i++) LN(L + 44, top + 14 + i * 14, R - 44, top + 14 + i * 14, 4, 'rgba(29,27,38,0.45)');
  // Glanz
  ctx.save(); ctx.globalAlpha = 0.7; RR(L + 30, top + neck + 140, 22, h - neck - 260, 11); ctx.fillStyle = '#fff'; ctx.fill(); RR(L + 66, top + neck + 160, 10, h * 0.25, 5); ctx.fill(); ctx.restore();
  ctx.save(); ctx.globalAlpha = 0.35; RR(R - 60, top + neck + 160, 16, h - neck - 300, 8); ctx.fillStyle = '#fff'; ctx.fill(); ctx.restore();
}
function lid(x, y, w, rot = 0, spin = 0) {
  withT(x, y, rot, 1, 1, () => {
    RR(-w / 2 - 14, -50, w + 28, 62, 14); fs('#e8b33c');
    ctx.save(); RR(-w / 2 - 14, -50, w + 28, 62, 14); ctx.clip();
    for (let i = -12; i < 13; i++) { const xx = ((i * 26 + spin * 26) % (w + 40)) ; LN(i * 26 + (spin * 40) % 26, -50, i * 26 + (spin * 40) % 26, 12, 5, '#b9851c'); }
    ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(-w / 2 - 14, -46, w + 28, 12);
    ctx.restore(); RR(-w / 2 - 14, -50, w + 28, 62, 14); fs(null);
  });
}
function glove(x, y, rot, s = 1, pinch = 0) {
  withT(x, y, rot, s, s, () => {
    RR(-80, 60, 160, 260, 30); fs('#ffffff'); // Kittelärmel
    LN(-80, 120, 80, 120, 5, '#c9d3da');
    shaded(() => { RR(-70, -90, 140, 170, 60); }, '#a9dcff', '#7fc0ee', 10, 10);
    E(-78, -10, 26, 60, -0.4 + pinch * 0.4); fs('#a9dcff');
    for (let i = 0; i < 3; i++) LN(-30 + i * 30, -80, -30 + i * 30, -40, 5, '#7fc0ee');
  });
}
function dashedLine(x1, x2, y, a = 1, col = '#e8402e', label) {
  alpha(a, () => { ctx.save(); ctx.setLineDash([34, 22]); ctx.lineDashOffset = 0; LN(x1, y, x2, y, 9, col); ctx.restore(); if (label) txt(label, x2 + 10, y - 40, 46, col, 'right', 10); });
}
function calendar(x, y, n, flip) {
  withT(x, y, -0.05, 1, 1, () => {
    RR(-170, -200, 340, 400, 30); fs('#fff');
    ctx.save(); RR(-170, -200, 340, 400, 30); ctx.clip(); ctx.fillStyle = '#e8402e'; ctx.fillRect(-170, -200, 340, 110); ctx.restore(); RR(-170, -200, 340, 400, 30); fs(null);
    [-90, 90].forEach(xx => { RR(xx - 12, -230, 24, 60, 12); fs('#9aa3ad'); });
    txt('TAG', 0, -145, 60, '#fff', 'center', 0);
    withT(0, 60, 0, 1, 1 - flip, () => txt(String(n), 0, 0, 220, INK, 'center', 0));
  });
}

// ---------- Ablauf ----------
let t = {};
function anchors() {
  t = {
    trotz: at('Trotzdem'), forscher: at('Ein', 2) - 0.0, spr2: at('springen', 2), klong1: at('Klong', 1), gegen: at('Gegen'),
    spr3: at('springen', 3), klong2: at('Klong', 2), hund: at('Hunderte'), jeder: at('Jeder'), nach: at('Nach'), glas2: at('Glas', 2),
    nichts: at('Nichts'), flohe: at('Flöhe', 2), genau: at('genau'), keinen: at('Keinen'), nicht: at('Nicht', 1), sondern: at('Sondern'),
    dumm: at('Dummer'), e1: at('Einmal', 1), e2: at('Einmal', 2), e3: at('Einmal', 3), seit: at('seitdem'), deckelweg: at('Der', 2),
    sitzt: at('sitzt'), wer: at('Wer'), denn: at('Denn'), weiss: at('weiß'),
  };
  t.forscher = at('Forscher') - 0.3;
  t.end = window.DUR + 1.2;
  HIDECAP = T => T >= t.wer - 0.1 && T < t.denn - 0.1;
}

// Floh-Sprungphysik in Glas: liefert y-Offset (negativ = hoch)
function jumpY(T, t0, dur, height) { const p = (T - t0) / dur; if (p < 0 || p > 1) return 0; return -hop(p) * height; }

function SCN(T) {
  // ===== A1: Hook – Riesensprung =====
  if (T < t.trotz) {
    const z = lerp(1.0, 1.08, lin(T, 0, t.trotz));
    camera(z, 540, 1000, 0, T, () => {
      labBG(T);
      const jt = (T - 0.6) / 2.6; const air = jt > 0 && jt < 1;
      const fy = 1462 - (air ? hop(jt) * 1050 : 0);
      const fx = 300 + clamp(jt, 0, 1) * 420;
      // Höhenmesser
      alpha(seg(T, 0.8, 1.3), () => { RR(880, 420, 46, 1040, 23); fs('#fff'); for (let i = 0; i <= 10; i++) LN(880, 1460 - i * 104, 905, 1460 - i * 104, 5); txt('×100', 903, 360, 70, '#ffd23f', 'center', 14); });
      // Flugbahn
      if (jt > 0) { ctx.save(); ctx.setLineDash([18, 20]); ctx.beginPath(); for (let k = 0; k <= 40; k++) { const q = Math.min(k / 40, jt); const xx = 300 + q * 420, yy = 1462 - hop(q) * 1050 - 40; k ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.lineWidth = 7; ctx.strokeStyle = 'rgba(29,27,38,0.45)'; ctx.stroke(); ctx.restore(); }
      const crouch = !air && jt <= 0 ? 0.5 + 0.5 * Math.sin(T * 6) * 0.3 : 0;
      flea(fx, fy, 1.15, 1, air ? 1 : 0, air ? -0.6 : 0);
      if (jt > 0.42 && jt < 0.62) speedLines(T, fx, fy - 60, 0.6);
    });
    flash(T, 0, 0.3, '#fff');
    return;
  }
  // ===== A2: aber nie aus dem Glas (Endzustand als Hook) =====
  if (T < t.forscher) {
    const z = lerp(1.25, 1.35, lin(T, t.trotz, t.forscher));
    camera(z, 540, 1080, 0, T, () => {
      labBG(T);
      jar(540, 1480, 560, 780, { back: true });
      dashedLine(300, 780, 860, 1, '#e8402e');
      const ph = ((T - t.trotz) % 1.1) / 1.1; const jy = -hop(ph) * 560;
      flea(540, 1462 + jy, 0.8, 1, jy < -10 ? 1 : 0, -0.8, 0.6);
      jar(540, 1480, 560, 780);
      alpha(seg(T, t.trotz + 1.6, t.trotz + 2.0), () => { txt('?', 720, 760, 160, '#ffd23f', 'center', 16); });
    });
    flash(T, t.trotz, 0.2);
    return;
  }
  // ===== B: Forscher setzt Flöhe ins Glas, Deckel drauf =====
  if (T < t.spr2) {
    const a = t.forscher, b = t.spr2;
    camera(1.0, 540, 1000, 0, T, () => {
      labBG(T);
      jar(540, 1480, 600, 820, { back: true });
      // drei Flöhe fallen hinein
      const fl = [[420, 0.0], [560, 0.25], [660, 0.5]];
      fl.forEach(([x, d], i) => { const p = easeIn(lin(T, a + 0.6 + d, a + 1.3 + d)); const y = lerp(380, 1462, p); if (T > a + 0.4 + d) flea(x, y, 0.62, i % 2 ? -1 : 1, p < 1 ? 1 : 0, -0.5); });
      jar(540, 1480, 600, 820);
      // Hand mit Pinzette-Bewegung oben
      const hx = lerp(700, 560, seg(T, a, a + 0.6)); const hy = lerp(150, 330, pulse(T, a, a + 2.2, 0.5));
      if (T < a + 2.4) glove(hx, hy, Math.PI, 0.9);
      // Deckel kommt
      const ld = seg(T, a + 2.3, a + 3.0); const spin = lin(T, a + 3.0, b) * 3;
      const ly = lerp(-120, 662, ld);
      lid(540, ly, 520, 0, spin);
      if (T > a + 2.3) glove(540 + Math.sin(spin * 6) * 30, ly - 120, Math.PI + Math.sin(spin * 6) * 0.15, 0.9);
    });
    return;
  }
  // ===== C: springen – KLONG =====
  if (T < t.jeder) {
    const sh = (T > t.klong1 && T < t.klong1 + 0.35) || (T > t.klong2 && T < t.klong2 + 0.35) ? 16 : 0;
    const fast = T > t.hund;
    const z = fast ? 1.0 : lerp(1.1, 1.18, lin(T, t.spr2, t.hund));
    camera(z, 540, 1040, sh, T, () => {
      labBG(T);
      jar(540, 1480, 600, 820, { back: true });
      lid(540, 662, 520);
      // Sprünge, die genau beim KLONG oben ankommen
      const H0 = 1462, top = 760;
      const jump = (x, s, dir, hitT, i) => {
        const up = 0.32; let y = H0, ext = 0, dzz = 0;
        if (T > hitT - up && T < hitT) { const p = (T - (hitT - up)) / up; y = lerp(H0, top, easeOut(p)); ext = 1; }
        else if (T >= hitT && T < hitT + 0.55) { const p = (T - hitT) / 0.55; y = lerp(top, H0, easeIn(p)); ext = 1; dzz = 1; }
        else if (T >= hitT + 0.55) { dzz = 1; }
        flea(x, y, s, dir, ext, -0.8, dzz ? 0.7 : 0);
        if (dzz && T < hitT + 1.6 && T > hitT + 0.55) dizzy(x, H0 - 130 * s, T, 0.8);
      };
      if (!fast) {
        jump(400, 0.62, 1, t.klong1, 0); jump(560, 0.62, -1, t.klong1 + 0.06, 1); jump(680, 0.62, -1, t.klong1 - 0.05, 2);
        if (T > t.spr3 - 0.4) { jump(400, 0.62, 1, t.klong2, 0); }
      } else {
        // Hunderte Male: schnelles Hüpfen
        [[380, 0], [470, 0.13], [560, 0.31], [650, 0.07], [720, 0.22]].forEach(([x, o], i) => {
          const ph = ((T - t.hund) * 2.6 + o) % 1; const y = H0 - hop(ph) * (H0 - top);
          flea(x, y, 0.5, i % 2 ? -1 : 1, ph > 0.05 && ph < 0.95 ? 1 : 0, -0.8, 0.6);
          if (ph < 0.53 && ph > 0.47) impactStar(x, top - 30, 0.25, null);
        });
      }
      jar(540, 1480, 600, 820);
      [t.klong1, t.klong2].forEach(k => { const p = lin(T, k, k + 0.45); if (T > k && p < 1) impactStar(540, 640, backOut(p * 2.5) * (1 - 0.3 * p), 'KLONG!'); });
      if (fast) {
        const n = Math.floor(lerp(1, 347, easeOut(lin(T, t.hund, t.jeder))));
        withT(540, 420, -0.06, 1, 1, () => { RR(-200, -80, 400, 160, 40); fs('#ffd23f', 8); txt('×' + n, 0, 6, 110, INK, 'center', 0); });
      }
    });
    if (T > t.hund) flash(T, t.hund, 0.2);
    return;
  }
  // ===== C2: Jeder Sprung tut weh =====
  if (T < t.nach) {
    const z = lerp(2.6, 2.8, lin(T, t.jeder, t.nach));
    camera(z, 560, 1380, 0, T, () => {
      labBG(T);
      jar(540, 1480, 600, 820, { back: true });
      flea(540, 1462, 0.8, 1, 0, -0.3, 1);
      // Beule + Pflaster
      E(590, 1382, 22, 16); fs('#ff8b7b', 5);
      withT(560, 1390, 0.5, 1, 1, () => { RR(-34, -10, 68, 20, 8); fs('#f6d7a7', 4); });
      dizzy(560, 1350, T, 0.55);
      sweat(640, 1400, 0.5);
      jar(540, 1480, 600, 820);
    });
    flash(T, t.jeder, 0.2);
    return;
  }
  // ===== D: Drei Tage, Deckel ab, Glas offen =====
  if (T < t.flohe) {
    camera(1.0, 540, 1000, 0, T, () => {
      labBG(T);
      jar(540, 1480, 600, 820, { back: true });
      [[420, 1], [560, -1], [660, -1]].forEach(([x, d]) => flea(x, 1462, 0.62, d, 0, -0.6, 0.6));
      jar(540, 1480, 600, 820);
      const off = seg(T, t.glas2 - 0.9, t.glas2 + 0.1);
      const ly = lerp(662, -200, easeIn(off)); const lx = 540 + off * 180;
      lid(lx, ly, 520, off * 0.4, lin(T, t.nach + 1.2, t.glas2) * -3);
      if (T > t.nach + 0.9 && off < 1) glove(lx, ly - 120, Math.PI, 0.9);
      // Kalender
      if (T < t.nach + 1.3) {
        const day = T < t.nach + 0.45 ? 1 : T < t.nach + 0.9 ? 2 : 3;
        const fp = ((T - t.nach) % 0.45) / 0.45;
        alpha(1 - seg(T, t.nach + 1.1, t.nach + 1.3), () => calendar(540, 900, day, fp > 0.8 && day < 3 ? (fp - 0.8) * 5 : 0));
      }
      // Licht von oben
      alpha(seg(T, t.nichts - 0.3, t.nichts + 0.4) * 0.6, () => { ctx.fillStyle = '#fff7c2'; PL([[300, -200], [780, -200], [820, 700], [260, 700]]); ctx.fill(); });
    });
    flash(T, t.nach, 0.2);
    return;
  }
  // ===== E: Flöhe springen nur bis zur alten Grenze =====
  if (T < t.dumm) {
    const z = T < t.keinen ? 1.05 : T < t.sondern ? 1.25 : lerp(1.15, 1.3, lin(T, t.sondern, t.dumm));
    camera(z, 540, T < t.keinen ? 1050 : 900, 0, T, () => {
      labBG(T);
      jar(540, 1480, 600, 820, { back: true });
      const line = 760;
      dashedLine(250, 830, line - 40, seg(T, t.genau + 0.6, t.genau + 1.2), T > t.sondern ? '#e8402e' : 'rgba(232,64,46,0.8)', T > t.sondern ? 'GRENZE' : null);
      [[400, 0], [560, 0.33], [680, 0.66]].forEach(([x, o], i) => {
        let y = 1462, ext = 0;
        if (T > t.genau - 0.3) { const ph = ((T - t.genau + 0.3) * 0.9 + o) % 1; y = 1462 - hop(ph) * (1462 - line); ext = ph > 0.04 && ph < 0.96 ? 1 : 0; }
        flea(x, y, 0.62, i % 2 ? -1 : 1, ext, T < t.genau ? -1 : -0.6, 0.4);
      });
      jar(540, 1480, 600, 820);
      // Lineal: 0 cm höher
      alpha(pulse(T, t.keinen, t.nicht, 0.2), () => { withT(860, 640, 0, 1, 1, () => { RR(-40, -120, 80, 240, 14); fs('#ffe08a'); for (let i = 0; i < 9; i++) LN(-40, -100 + i * 25, -15, -100 + i * 25, 4); txt('0 cm', 0, -170, 60, '#fff', 'center', 12); }); });
      // Muskeln: können es eigentlich
      alpha(pulse(T, t.nicht, t.sondern, 0.2), () => { txt('KÖNNTEN', 540, 520, 96, '#7be07b', 'center', 16); txt('×100', 540, 625, 96, '#fff', 'center', 16); });
    });
    flash(T, t.flohe, 0.2);
    return;
  }
  // ===== F: Dummer Floh, denkst du? =====
  if (T < t.e1) {
    const p = seg(T, t.dumm, t.dumm + 0.5);
    camera(lerp(1.4, 3.6, easeOut(p)), lerp(540, 600, p), lerp(1100, 1395, p), 0, T, () => {
      labBG(T);
      flea(560, 1462, 0.62, 1, 0, 0, 0.3);
    });
    // entsättigen
    ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = `rgba(128,128,128,${0.9 * p})`; ctx.fillRect(0, 0, W, H); ctx.restore();
    vignetteSoft(0.6 * p);
    flash(T, t.dumm, 0.15);
    return;
  }
  // ===== G: Mensch – Beispiele =====
  if (T < t.seit) {
    roomBG(T);
    if (T < t.e2) { // „Das ist nichts für dich“
      camera(1.0, 540, 1110, 0, T, () => {
        person({ x: 720, y: 1560, s: 1.15, hood: '#8a8f99', armL: [-0.9, -1.2], armR: [0.5, 0.8], head: -0.05 });
        person({ x: 330, y: 1580, s: 0.82, hood: '#2bb3a3', armL: [-1.2, -0.6], armR: [-0.9, 0.5], head: 0.05 });
        guitar(380, 1260, 0.9);
        alpha(seg(T, at('Das', 2) - 0.1, at('Das', 2) + 0.15), () => bubble(620, 620, 640, 170, 700, 860, 'Das ist nichts\nfür dich.', 56));
      });
    } else if (T < t.e3) { // gelacht
      camera(1.0, 540, 1110, 0, T, () => {
        RR(140, 1350, 800, 60, 10); fs('#7a4b9a'); // Bühne
        person({ x: 540, y: 1360, s: 0.9, hood: '#2bb3a3', armL: [-2.4, -0.4], armR: [0.3, 0.1], head: 0.12 });
        LN(600, 1360, 600, 1060, 8); C(600, 1040, 22); fs('#555');
        sweat(610, 820, 0.8);
        for (let i = 0; i < 4; i++) { const x = 130 + i * 270, bob = Math.sin(T * 14 + i) * 12; withT(x, 1950 + bob, 0, 1, 1, () => { ctx.fillStyle = '#2a2836'; E(0, -260, 80, 85); ctx.fill(); RR(-120, -190, 240, 300, 80); ctx.fill(); });
          alpha(seg(T, t.e2 + 0.5 + i * 0.12, t.e2 + 0.7 + i * 0.12), () => txt('HAHA', x + (i % 2 ? 40 : -40), 1560 + bob - (i % 2) * 60, 70, '#ffd23f', 'center', 14)); }
      });
    } else { // gescheitert
      const st = at('gescheitert') - 0.1;
      camera(lerp(1.0, 1.08, lin(T, t.e3, t.seit)), 540, 1110, T > st && T < st + 0.3 ? 14 : 0, T, () => {
        person({ x: 540, y: 1800, s: 1.1, hood: '#2bb3a3', armL: [-2.0, 0.6], armR: [2.0, -0.6], head: 0.25 });
        withT(540, 1020, -0.04, 1, 1, () => { RR(-230, -290, 460, 580, 16); fs('#fff');
          for (let i = 0; i < 7; i++) LN(-170, -200 + i * 55, 170 - (i % 3) * 60, -200 + i * 55, 8, '#c9cfd8');
          const sp = backOut((T - st) / 0.25); if (T > st) withT(0, 40, -0.25, 1.6 - 0.6 * sp, 1.6 - 0.6 * sp, () => { RR(-215, -70, 430, 140, 14); fs(null, 10, '#e8402e'); txt('ABGELEHNT', 0, 4, 68, '#e8402e', 'center', 0); });
        });
      });
    }
    flash(T, t.e1, 0.2);
    return;
  }
  // ===== H/I: Unsichtbares Glas um den Menschen =====
  if (T < t.wer) {
    roomBG(T);
    const gone = seg(T, t.deckelweg, t.deckelweg + 0.8);
    const toHead = seg(T, t.sitzt - 0.2, t.sitzt + 0.6);
    camera(lerp(1.0, 1.35, toHead), 540, lerp(1150, 1050, toHead), 0, T, () => {
      alpha(1 - gone, () => { jar(540, 1660, 640, 1000, { back: true }); });
      // Person hüpft – stößt an Linie
      const ph = ((T - t.seit) * 0.85) % 1; const jumping = T < t.sitzt;
      const jy = jumping ? -hop(ph) * 190 : 0;
      person({ x: 540, y: 1640 + jy, s: 0.95, hood: '#2bb3a3', armL: jy < -20 ? [-2.6, 0] : [-0.3, -0.2], armR: jy < -20 ? [2.6, 0] : [0.3, 0.2], legL: jy < -20 ? [0.3, 0.4] : [0.08, 0], legR: jy < -20 ? [-0.3, 0.4] : [-0.08, 0] });
      const lineY = lerp(940, 1088, toHead);
      if (toHead < 0.98) dashedLine(lerp(250, 470, toHead), lerp(830, 610, toHead), lineY, 1 - toHead * 0.8, '#e8402e', toHead < 0.1 ? 'DEINE GRENZE' : null);
      alpha(1 - gone, () => { jar(540, 1660, 640, 1000); lid(540, 1660 - 1000 + 10, 560); });
      if (toHead > 0.2) { const lp = backOut((T - t.sitzt) / 0.4); withT(540, 1088 - 10 * lp, 0, 0.42 * clamp(lp, 0, 1.2), 0.42 * clamp(lp, 0, 1.2), () => lid(0, 0, 400)); }
    });
    flash(T, t.seit, 0.2);
    return;
  }
  // ===== J: Kommentar-Frage =====
  if (T < t.denn) {
    roomBG(T);
    camera(1.35, 540, 1050, 0, T, () => { person({ x: 540, y: 1640, s: 0.95, hood: '#2bb3a3' }); withT(540, 1078, 0, 0.42, 0.42, () => lid(0, 0, 400)); });
    ctaCard(T, t.wer - 0.1, 'Wer hat dir deinen', 'Deckel aufgesetzt?', 'Schreib es in die Kommentare');
    return;
  }
  // ===== K: Schluss – offenes Glas, Floh schaut nach oben =====
  {
    const p = lin(T, t.denn, t.end);
    camera(lerp(1.1, 1.45, ease(p)), 540, lerp(1150, 1250, p), 0, T, () => {
      labBG(T, 1);
      jar(540, 1480, 600, 820, { back: true });
      alpha(0.5, () => { ctx.fillStyle = '#fff2b0'; PL([[300, -300], [780, -300], [820, 700], [260, 700]]); ctx.fill(); });
      flea(540, 1462, 0.8, 1, 0, -1, 0);
      jar(540, 1480, 600, 820);
    });
    flash(T, t.denn, 0.25);
    fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
  }
}

function roomBG(T) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#f6e3c9'); g.addColorStop(1, '#efd2ad'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = '#d9b48a'; ctx.fillRect(0, 1350, W, 600); LN(0, 1350, W, 1350, 7);
  RR(110, 290, 260, 330, 12); fs('#bfe6f5'); LN(240, 290, 240, 620, 7); LN(110, 455, 370, 455, 7);
}
function guitar(x, y, s) {
  withT(x, y, -0.6, s, s, () => { RR(-14, -260, 28, 220, 8); fs('#6b4226'); E(0, 0, 70, 80); fs('#d9893a'); E(0, -60, 55, 55); fs('#d9893a'); C(0, -20, 20); fs(INK, 0); RR(-22, -290, 44, 40, 10); fs('#4a2c18'); });
}

SCENE = SCN;
(async () => { await boot('../vo/floh.json'); anchors(); window.ready = true; })();
