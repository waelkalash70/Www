/* LEKTION 03 – DIE PRÄGUNG (Gänseküken) */
HUDNR = '03'; HUDTITLE = 'DIE PRÄGUNG';

function meadow(T, mood = 0) { // 0 Tag, 1 alt (sepia), 2 Abend
  const sky = [['#8fd3f4', '#e6f6fb'], ['#e3c89c', '#f6e7c9'], ['#f6a46b', '#fde0a0']][mood];
  const g = ctx.createLinearGradient(0, -400, 0, 1350); g.addColorStop(0, sky[0]); g.addColorStop(1, sky[1]); ctx.fillStyle = g; ctx.fillRect(-1500, -1200, W + 3000, 2700);
  // Wolken
  if (mood !== 2) [[150, 420], [760, 300], [1300, 460]].forEach(([x, y], i) => { const dx = (T * 12 + i * 200) % 1600 - 300; alpha(0.95, () => { ctx.fillStyle = '#fff'; [[0, 0, 70], [60, -25, 60], [120, 0, 65], [60, 15, 60]].forEach(([a, b, r]) => { C(x + dx + a - 300, y + b, r); ctx.fill(); }); }); });
  // Alpen
  ctx.fillStyle = mood === 1 ? '#bba57e' : mood === 2 ? '#b8806a' : '#9bb3c9';
  PL([[-1500, 1150], [-700, 640], [-300, 900], [150, 560], [520, 900], [900, 600], [1350, 950], [1900, 700], [2600, 1150]]); ctx.fill(); LN(-1500, 1150, -1500, 1150);
  ctx.fillStyle = '#fff'; [[150, 560], [900, 600], [-700, 640]].forEach(([x, y]) => { PL([[x - 70, y + 90], [x, y], [x + 70, y + 90], [x + 30, y + 75], [x, y + 100], [x - 30, y + 75]]); ctx.fill(); });
  // Wiese
  ctx.fillStyle = mood === 1 ? '#c9bb83' : mood === 2 ? '#a9a95a' : '#8ccf6a';
  SM([[-1500, 1180], [-400, 1100], [500, 1150], [1400, 1090], [2600, 1180], [2600, 2600], [-1500, 2600]]); fs(null, 0); ctx.fill();
  LN(-1500, 1180, -1500, 1180);
  ctx.fillStyle = mood === 1 ? '#b8a970' : mood === 2 ? '#8f9048' : '#79bd58'; ctx.fillRect(-1500, 1300, W + 3000, 1400); LN(-1500, 1300, W + 1500, 1300, 7);
  for (let i = 0; i < 30; i++) { const x = -1200 + hash(i) * 3400, y = 1340 + hash(i + 5) * 560; LN(x, y, x - 8, y - 26, 5, '#5f9e45'); LN(x, y, x + 10, y - 22, 5, '#5f9e45'); if (i % 3 === 0) { C(x + 30, y - 10, 11); ctx.fillStyle = ['#fff', '#ffd23f', '#ff8bb5'][i % 3 === 0 ? (i / 3) % 3 | 0 : 0]; ctx.fill(); } }
}
function chick(x, y, s = 1, dir = 1, o = {}) {
  withT(x, y, o.rot || 0, s * dir, s, () => {
    const w = o.walk || 0, bob = Math.abs(Math.sin(w * 9)) * 10;
    const footA = Math.sin(w * 9) * 18;
    LN(-15, -30, -15 + footA, 0, 7, '#f08a24'); E(-10 + footA, 2, 18, 7); fs('#f08a24', 5);
    LN(15, -30, 15 - footA, 0, 7, '#f08a24'); E(20 - footA, 2, 18, 7); fs('#f08a24', 5);
    withT(0, -bob, 0, 1, 1, () => {
      shaded(() => { E(0, -85, 75, 62); }, '#ffd84a', '#f2b92f', 8, 10);
      E(-20, -85, 38, 26, 0.5); fs('#ffe683', 6); // Flügel
      // Schwänzchen
      PL([[-72, -100], [-98, -120], [-80, -80]]); fs('#ffd84a', 6);
      withT(48, -150, o.head || 0, 1, 1, () => {
        shaded(() => { C(0, 0, 52); }, '#ffd84a', '#f2b92f', 6, 8);
        PL([[10, -60], [0, -48], [18, -45]]); fs('#ffd84a', 5); // Federschopf
        PL([[40, -6], [82, 6], [40, 18]]); fs('#f08a24', 6);
        const open = o.eye ?? 1;
        if (o.hearts) { withT(16, -8, 0, 0.55, 0.55, () => heart(0, 0, 32, '#ff5a7a')); }
        else if (open > 0.15) { E(14, -10, 13, 15 * open); fs('#fff', 5); C(18, -10, 7 * Math.min(1, open * 1.4)); ctx.fillStyle = INK; ctx.fill(); C(15, -14, 2.5); ctx.fillStyle = '#fff'; ctx.fill(); }
        else LN(2, -8, 28, -8, 6);
        C(-6, 14, 9); ctx.fillStyle = 'rgba(255,120,120,0.45)'; ctx.fill();
      });
    });
  });
}
function goose(x, y, s = 1, dir = 1, o = {}) {
  withT(x, y, 0, s * dir, s, () => {
    const w = o.walk || 0, fa = Math.sin(w * 6) * 20;
    LN(-25, -90, -25 + fa, 0, 10, '#f08a24'); E(-12 + fa, 4, 30, 10); fs('#f08a24', 5);
    LN(25, -90, 25 - fa, 0, 10, '#f08a24'); E(38 - fa, 4, 30, 10); fs('#f08a24', 5);
    shaded(() => { SM([[-170, -200], [-80, -260], [80, -250], [140, -190], [100, -100], [-60, -90], [-190, -150]]); }, '#ffffff', '#dfe3ea', 10, 14);
    SM([[-110, -200], [-20, -230], [70, -200], [20, -160], [-90, -160]]); fs('#eef1f5', 5);
    ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(100, -210); ctx.quadraticCurveTo(170, -300, 140, -400); ctx.lineWidth = 62; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 48; ctx.strokeStyle = '#fff'; ctx.stroke();
    C(150, -420, 50); fs('#fff');
    PL([[188, -432], [262, -414], [188, -398]]); fs('#f08a24', 6);
    E(162, -432, 10, 12); ctx.fillStyle = INK; ctx.fill(); C(159, -436, 3); ctx.fillStyle = '#fff'; ctx.fill();
  });
}
function heart(x, y, r, col = '#ff5a7a', half = 0) {
  withT(x, y, 0, r / 50, r / 50, () => {
    const path = () => { ctx.beginPath(); ctx.moveTo(0, 35); ctx.bezierCurveTo(-60, -5, -45, -60, 0, -30); ctx.bezierCurveTo(45, -60, 60, -5, 0, 35); ctx.closePath(); };
    if (half) { ctx.save(); ctx.beginPath(); ctx.rect(-80, -80, 80, 160); ctx.clip(); path(); fs(col, 7); ctx.restore(); ctx.save(); ctx.setLineDash([10, 10]); ctx.beginPath(); ctx.rect(0, -80, 80, 160); ctx.clip(); path(); fs(null, 6, 'rgba(29,27,38,0.5)'); ctx.restore(); PL([[0, -30], [-8, -10], [6, 5], [-6, 20], [0, 35]], false); fs(null, 6); }
    else { path(); fs(col, 7); }
  });
}
// Forscher: Mantel, graue Haare, Hut
function prof(x, y, s, o = {}) {
  const w = o.walk || 0, sw = Math.sin(w * 4.5) * 0.45;
  const p = { x, y, s, hood: '#c4a676', pants: '#5b5048', hair: '#d9d9d9', lean: o.lean || 0, head: o.head || 0,
    legL: o.legL || [sw, Math.max(0, -sw) * 0.6], legR: o.legR || [-sw, Math.max(0, sw) * 0.6],
    armL: o.armL || [-sw * 0.6, -0.2], armR: o.armR || [sw * 0.6, 0.2] };
  person(p);
  withT(x, y, o.lean || 0, s * (o.dir || 1), s, () => { withT(0, -520, o.head || 0, 1, 1, () => { RR(-110, -78, 220, 22, 11); fs('#6b4a2f'); RR(-62, -140, 124, 70, 18); fs('#6b4a2f'); ctx.fillStyle = '#3d2a1a'; ctx.fillRect(-60, -92, 120, 14); }); });
}
function egg(x, y, s, crack = 0, open = 0) {
  withT(x, y, 0, s, s, () => {
    E(0, 10, 150, 50); fs('#b08850'); for (let i = 0; i < 10; i++) LN(-130 + i * 28, 0 + (i % 2) * 14, -100 + i * 28, 30, 6, '#8a6a3a');
    if (open < 0.5) { E(0, -70, 82, 100); fs('#f7f1e3'); ctx.save(); E(0, -70, 82, 100); ctx.clip(); E(-24, -50, 60, 90); ctx.fillStyle = '#e9e0cb'; ctx.fill(); ctx.restore(); E(0, -70, 82, 100); fs(null);
      const k = clamp(crack, 0, 1); if (k > 0) { const pts = [[-80, -80], [-50, -100], [-25, -70], [0, -105], [25, -72], [50, -102], [80, -78]]; const n = Math.max(2, Math.ceil(k * pts.length)); PL(pts.slice(0, n), false); fs(null, 6); } }
  });
}
function riverBG() {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#8fd3f4'); g.addColorStop(1, '#e6f6fb'); ctx.fillStyle = g; ctx.fillRect(-500, -500, W + 1000, 3000);
  ctx.fillStyle = '#8ccf6a'; ctx.fillRect(-500, 900, W + 1000, 260); LN(-500, 1160, W + 500, 1160, 7);
  ctx.fillStyle = '#4fa8d8'; ctx.fillRect(-500, 1160, W + 1000, 1200);
}
function waves(T, y, col = '#bfe6ff') { for (let i = -2; i < 14; i++) { const x = i * 110 + (T * 60) % 110; ctx.beginPath(); ctx.arc(x, y, 40, Math.PI * 1.1, Math.PI * 1.9); ctx.lineWidth = 7; ctx.strokeStyle = col; ctx.stroke(); } }

let t = {};
function anchors() {
  t = { und1: at('Und', 1), oest: at('Österreich'), forscher: at('Ein', 1), kueken: at('Das', 1), erste: at('Das', 2), ihn: at('ihn', 1), ab: at('Ab'),
    es: at('watschelt') - 0.25, ueber: at('Über'), durchs: at('durchs'), sogar: at('sogar'), spaeter: at('Später'), gross: at('Groß'), schaut: at('schaut') - 0.6,
    laeuft2: at('Und', 2), praegung: at('nennen') - 0.6, was: at('Was', 2), suess: at('Süß'), wenn1: at('Wenn', 1), wenn2: at('Wenn', 2), nicht: at('Nicht'),
    sondern: at('Sondern'), wem: at('Wem'), denn: at('Denn'), du: at('schon') - 0.3 };
  t.dumm = t.suess; t.e1 = t.wenn1; t.end = window.DUR + 1.4;
  HIDECAP = T => T >= t.wem - 0.1 && T < t.denn - 0.1;
}
function follow(T, x0, speed, gap = 330, y = 1520, sP = 0.95, sC = 0.75) {
  const x = x0 + T * speed; prof(x, y, sP, { walk: T }); chick(x - gap - Math.sin(T * 2) * 10, y + 10, sC, 1, { walk: T * 1.1, head: Math.sin(T * 3) * 0.05 });
}

function SCN(T) {
  // 1+2: Küken folgt dem Mann
  if (T < t.oest) {
    const p = lin(T, 0, t.oest);
    camera(T < t.und1 ? 1.2 : lerp(1.2, 0.85, seg(T, t.und1, t.oest)), 400 + T * 70, 1300, 0, T, () => {
      meadow(T);
      // Fußspuren
      for (let i = 0; i < 40; i++) { const fx = 200 + T * 70 - i * 60; if (fx < 200 + T * 70 - 330) { E(fx, 1545 + (i % 2) * 14, 10, 5); ctx.fillStyle = 'rgba(90,130,60,0.5)'; ctx.fill(); } }
      follow(T, 560, 70, 360);
      alpha(seg(T, 1.2, 1.6), () => { const hx = 560 + T * 70 - 360 + 40; heart(hx, 1250 - Math.sin(T * 4) * 10, 36); });
    });
    flash(T, 0, 0.3);
    return;
  }
  // 3: Österreich, vor fast 100 Jahren
  if (T < t.forscher) {
    camera(lerp(0.9, 1.0, lin(T, t.oest, t.forscher)), 540, 1000, 0, T, () => {
      meadow(T, 1);
      // Häuschen
      [[180, 1240, '#e9d9b8'], [880, 1220, '#f0e2c4']].forEach(([x, y, c]) => { RR(x - 110, y - 180, 220, 180, 6); fs(c); PL([[x - 140, y - 170], [x, y - 290], [x + 140, y - 170]]); fs('#9a5a3a'); RR(x - 30, y - 90, 60, 90, 6); fs('#7a4b2a'); });
    });
    ctx.save(); ctx.globalAlpha = 0.18; ctx.fillStyle = '#5a3c1a'; ctx.fillRect(0, 0, W, H); ctx.restore();
    const pp = backOut((T - t.oest - 0.2) / 0.35);
    withT(540, 640, -0.04, pp, pp, () => { RR(-330, -120, 660, 240, 30); fs('#fff6e0', 8); txt('ÖSTERREICH', 0, -40, 72, '#b2443a', 'center', 0); txt('vor fast 100 Jahren', 0, 50, 54, INK, 'center', 0, 600); });
    flash(T, t.oest, 0.3);
    return;
  }
  // 4–6: Ei bricht auf, Küken sieht IHN
  if (T < t.ab) {
    const crack = lin(T, t.forscher + 1.5, t.kueken);
    const hatched = T >= t.kueken;
    if (T < t.erste) {
      camera(hatched ? lerp(1.6, 1.8, lin(T, t.kueken, t.erste)) : 1.0, hatched ? 700 : 540, hatched ? 1380 : 1100, !hatched && crack > 0.5 ? 4 * Math.sin(T * 40) : 0, T, () => {
        meadow(T, 1);
        prof(300, 1640, 0.95, { legL: [1.4, -1.4], legR: [1.3, -1.3], armL: [-1.0, -0.5], armR: [-0.6, -0.4], head: 0.25 });
        if (!hatched) egg(720, 1600, 1, crack);
        else {
          egg(720, 1600, 1, 1, 1);
          withT(720, 1600, 0, 1, 1, () => { ctx.beginPath(); ctx.ellipse(0, -30, 82, 60, 0, 0, Math.PI); fs('#f7f1e3'); PL([[-82, -30], [-55, -55], [-30, -25], [0, -60], [30, -28], [55, -55], [82, -30]], false); fs(null, 6); });
          const blink = T < t.kueken + 0.6 ? 0.05 : T < t.kueken + 0.9 ? 0.5 : 1;
          chick(720, 1560, 0.9, -1, { eye: blink, head: 0.1 });
          withT(720 - 15, 1730, 0, 1, 1, () => { ctx.beginPath(); ctx.ellipse(0, -100, 86, 50, 0, 0, Math.PI); fs('#f7f1e3'); });
        }
      });
    } else {
      // POV des Kükens: riesiger Mann beugt sich herab
      const p = seg(T, t.erste, t.ihn + 0.3);
      ctx.fillStyle = '#e6d6b0'; ctx.fillRect(0, 0, W, H);
      camera(1.0, 540, 960, 0, T, () => {
        meadow(T, 1);
        prof(540, lerp(2600, 2350, p), 2.6, { lean: 0, armL: [-2.2, -0.6], armR: [2.2, 0.6] });
      });
      // Blick-Unschärfe / Rahmen
      ctx.save(); const g = ctx.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1000); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(1, `rgba(255,248,220,${1 - p * 0.6})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
      if (T > t.ihn) { const hp = backOut((T - t.ihn) / 0.3); for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + T; heart(540 + Math.cos(a) * 380 * hp, 700 + Math.sin(a) * 300 * hp, 40 * hp); } }
      fadeBlack(1 - seg(T, t.erste, t.erste + 0.5));
    }
    flash(T, t.forscher, 0.2);
    return;
  }
  // 7: Ab diesem Moment ist er seine Mutter
  if (T < t.es) {
    camera(1.0, 540, 1050, 0, T, () => {
      meadow(T);
      prof(700, 1560, 1.0, { head: 0.15, armL: [-0.4, -0.6] });
      chick(330, 1570, 0.85, 1, { hearts: true, head: -0.2 });
      const pp = backOut((T - t.ab - 0.8) / 0.35);
      if (T > t.ab + 0.8) withT(700, 660, -0.05, pp, pp, () => { RR(-170, -70, 340, 140, 40); fs('#ff8bb5', 8); txt('MAMA', 0, 6, 92, '#fff', 'center', 10); PL([[-20, 68], [0, 120], [20, 68]]); fs('#ff8bb5', 8); });
    });
    flash(T, t.ab, 0.25);
    return;
  }
  // 8: Montage – Wiese, Haus, Fluss
  if (T < t.spaeter) {
    if (T < t.durchs) {
      camera(1.0, 540 + (T - t.es) * 140, 1050, 0, T, () => { meadow(T); follow(T - t.es, 600, 140, 330); });
    } else if (T < t.sogar) {
      const q = T - t.durchs;
      ctx.fillStyle = '#f3e2c6'; ctx.fillRect(0, 0, W, H);
      camera(1.0, 540, 1050, 0, T, () => {
        ctx.fillStyle = '#c9915e'; ctx.fillRect(-500, 1340, W + 1000, 900); LN(-500, 1340, W + 500, 1340, 7);
        RR(110, 380, 260, 330, 12); fs('#bfe6f5'); RR(700, 900, 260, 440, 10); fs('#9a6a44'); C(925, 1120, 12); fs('#ffd23f', 5);
        RR(-200, 1100, 360, 240, 30); fs('#d36a5a'); // Sofa
        prof(260 + q * 240, 1560, 0.95, { walk: q }); chick(-60 + q * 240, 1570, 0.75, 1, { walk: q * 1.2 });
      });
    } else {
      const q = T - t.sogar;
      riverBG();
      camera(1.0, 540, 1050, 0, T, () => {
        ctx.save(); ctx.translate(0, Math.sin(T * 3) * 8);
        // Kopf + Arme des schwimmenden Forschers
        const sx = 640 + q * 40;
        withT(sx, 1280, 0, 1, 1, () => { C(0, -40, 74); fs('#e9b48f'); ctx.save(); C(0, -40, 74); ctx.clip(); E(0, -100, 90, 50); ctx.fillStyle = '#d9d9d9'; ctx.fill(); ctx.restore(); C(0, -40, 74); fs(null); const a = Math.sin(q * 5); limb(70, 10, 150, -60 + a * 60, 36, '#e9b48f'); });
        chick(sx - 300, 1300, 0.75, 1, { head: 0.05 });
        ctx.restore();
        waves(T, 1300); waves(T + 0.5, 1460, '#8fd0f5');
      });
    }
    if (T >= t.durchs) flash(T, T < t.sogar ? t.durchs : t.sogar, 0.2);
    return;
  }
  // 9+10: echte Gans – Küken läuft trotzdem zu ihm
  if (T < t.praegung) {
    const gIn = easeOut(lin(T, t.spaeter, t.spaeter + 1.8));
    const decide = T >= t.laeuft2;
    const cx = decide ? lerp(540, 860, easeOut(lin(T, t.laeuft2, t.laeuft2 + 1.2))) : 540;
    camera(T >= t.schaut && !decide ? 1.25 : 1.0, T >= t.schaut && !decide ? 420 : 540, 1100, 0, T, () => {
      meadow(T);
      prof(900, 1560, 0.95, { head: 0.1 });
      goose(lerp(-300, 200, gIn), 1570, 1.15, 1, { walk: T < t.spaeter + 1.8 ? T : 0 });
      chick(cx, 1575, 0.75, decide ? 1 : -1, { walk: decide && cx < 860 ? T : 0, head: T > t.schaut && !decide ? 0.15 : 0 });
      if (T > t.gross) [['GROSS', 0], ['WEISS', 0.75], ['PERFEKT', 1.6]].forEach(([w, d], i) => { const pp = backOut((T - t.gross - d) / 0.3); if (T > t.gross + d) withT(330 + i * 40, 560 + i * 120, -0.04, pp, pp, () => { RR(-190, -48, 380, 96, 28); fs('#fff', 6); txt('✓ ' + w, 0, 4, 54, '#2fa84f', 'center', 0); }); });
      if (T > t.schaut && !decide) alpha(seg(T, t.schaut + 0.3, t.schaut + 0.6), () => txt('?', 560, 1260, 120, '#ffd23f', 'center', 14));
      if (decide && T > t.laeuft2 + 1.0) heart(860, 1320 - (T - t.laeuft2) * 40, 40);
    });
    flash(T, t.spaeter, 0.2);
    return;
  }
  // 11: Prägung
  if (T < t.suess) {
    camera(1.0, 540 + (T - t.praegung) * 60, 1050, 0, T, () => { meadow(T); follow(T - t.praegung, 560, 60, 330); });
    const pp = backOut((T - t.praegung - 0.5) / 0.3); const sc = T > t.praegung + 0.5 ? (1.8 - 0.8 * clamp(pp, 0, 1)) : 0;
    if (sc > 0) withT(540, 600, -0.08, sc, sc, () => { RR(-300, -80, 600, 160, 18); fs(null, 12, '#e8402e'); txt('PRÄGUNG', 0, 6, 100, '#e8402e', 'center', 0); });
    if (T > t.was) alpha(seg(T, t.was, t.was + 0.4), () => { withT(540, 850, 0, 1, 1, () => { RR(-380, -50, 760, 100, 30); fs('rgba(29,27,38,0.82)', 0); txt('Erstes = Normal', 0, 4, 56, '#fff', 'center', 0); }); });
    flash(T, t.praegung, 0.2);
    return;
  }
  // 12: Süß, denkst du?
  if (T < t.wenn1) {
    const p = seg(T, t.suess, t.suess + 0.5);
    camera(lerp(1.0, 3.0, easeOut(p)), lerp(540, 620, p), lerp(1050, 1430, p), 0, T, () => { meadow(T); chick(620, 1575, 0.75, 1, { head: -0.1 }); prof(950, 1560, 0.95); });
    ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = `rgba(128,128,128,${0.9 * p})`; ctx.fillRect(0, 0, W, H); ctx.restore();
    vignetteSoft(0.6 * p); flash(T, t.suess, 0.15);
    return;
  }
  // 13: Zuhause wurde geschrien
  if (T < t.wenn2) {
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#f1d9cf'); g.addColorStop(1, '#e8c7b8'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#b88a6a'; ctx.fillRect(0, 1350, W, 600); LN(0, 1350, W, 1350, 7);
    const sh = Math.sin(T * 40) * 5;
    camera(1.0, 540, 1110, 4, T, () => {
      person({ x: 200, y: 1640, s: 1.15, hood: '#7a5a8a', armL: [-2.0, -0.4], armR: [0.3, 0.3], lean: 0.1 });
      person({ x: 880, y: 1640, s: 1.15, hood: '#8a6a4a', armL: [-0.3, -0.3], armR: [2.0, 0.4], lean: -0.1 });
      person({ x: 540, y: 1640, s: 0.62, hood: '#2bb3a3', armL: [-2.6, -1.6], armR: [2.6, 1.6], head: 0.3 });
      [[300, 620, -0.1], [780, 560, 0.1]].forEach(([x, y, r], i) => withT(x + sh, y, r, 1, 1, () => { star(0, 0, 160, 110, 14, 0.1); fs('#ff6b5a', 7); txt(i ? '!!!' : '#@%!', 0, 6, 70, '#fff', 'center', 10); }));
    });
    if (T > at('Lärm') - 0.2) { alpha(seg(T, at('Lärm') - 0.2, at('Lärm') + 0.2), () => { withT(540, 900, 0, 1, 1, () => { RR(-250, -50, 500, 100, 30); fs('rgba(29,27,38,0.85)', 0); txt('LÄRM = ZUHAUSE', 0, 4, 54, '#ffd23f', 'center', 0); }); }); }
    flash(T, t.wenn1, 0.2);
    return;
  }
  // 14–15: halbe Liebe hinterherlaufen
  if (T < t.wem) {
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#d9e4f2'); g.addColorStop(1, '#c4d2e6'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    const q = T - t.wenn2;
    camera(1.0, 540 + q * 90, 1110, 0, T, () => {
      ctx.fillStyle = '#9fb0c6'; ctx.fillRect(-300, 1640, 4000, 600); LN(-300, 1640, 4000, 1640, 7);
      for (let i = 0; i < 12; i++) { RR(-200 + i * 420, 700, 120, 940, 10); fs('#b8c6da', 5); }
      const ax = 900 + q * 100, bx = 420 + q * 100 - Math.max(0, Math.sin(q * 1.3)) * 30;
      person({ x: ax, y: 1640, s: 1.0, hood: '#e86a8a', legL: [Math.sin(q * 4.5) * 0.4, 0.2], legR: [-Math.sin(q * 4.5) * 0.4, 0.2], armL: [-0.3, 0], head: Math.sin(q * 2) > 0.7 ? -0.25 : 0 });
      person({ x: bx, y: 1640, s: 0.95, hood: '#2bb3a3', legL: [Math.sin(q * 4.5) * 0.4, 0.2], legR: [-Math.sin(q * 4.5) * 0.4, 0.2], armL: [-1.3, -0.2] });
      heart(ax, 880 - Math.sin(q * 3) * 10, 60, '#ff5a7a', 1);
      if (T > t.nicht) { const pp = backOut((T - t.nicht) / 0.3); withT(ax - 330, 700, -0.06, pp, pp, () => { RR(-170, -45, 340, 90, 26); fs('#fff', 6); txt('✗ GUT', 0, 4, 54, '#e8402e', 'center', 0); }); }
      if (T > t.sondern) { const pp = backOut((T - t.sondern) / 0.3); withT(ax - 280, 540, 0.06, pp * 1.1, pp * 1.1, () => { RR(-210, -50, 420, 100, 26); fs('#ffd23f', 7); txt('BEKANNT', 0, 4, 62, INK, 'center', 0); }); }
    });
    flash(T, t.wenn2, 0.2);
    return;
  }
  // 16: Frage
  if (T < t.denn) {
    camera(1.0, 540, 1050, 0, T, () => { meadow(T); follow(1.5, 560, 0, 330); });
    ctaCard(T, t.wem - 0.1, 'Wem läufst du', 'hinterher?', 'Nur weil er zuerst da war? Schreib es!');
    return;
  }
  // 17: Schluss – Küken folgt, du entscheidest
  {
    const q = T - t.denn;
    if (T < t.du - 0.05) {
      camera(lerp(1.0, 1.15, lin(T, t.denn, t.du)), 540 + q * 60, 1080, 0, T, () => { meadow(T, 2); follow(q, 560, 60, 330); });
    } else {
      const p = lin(T, t.du, t.end - 0.8);
      ctx.fillStyle = '#fde0a0'; ctx.fillRect(0, 0, W, H);
      camera(1.0, 540, 1080, 0, T, () => {
        meadow(T, 2);
        // Weggabelung
        ctx.fillStyle = '#e4c88f'; PL([[480, 2200], [600, 2200], [560, 1450], [520, 1450]]); ctx.fill();
        PL([[520, 1450], [560, 1450], [300, 1320], [270, 1320]]); ctx.fill(); PL([[520, 1450], [560, 1450], [860, 1320], [830, 1320]]); ctx.fill();
        const turn = seg(T, t.du + 0.3, t.du + 1.2);
        person({ x: lerp(540, 690, turn), y: lerp(1720, 1520, turn), s: lerp(1.0, 0.8, turn), hood: '#2bb3a3', head: -0.15 * (1 - turn) });
        alpha(seg(T, t.du + 0.2, t.du + 0.6), () => { C(860, 1180, 90); ctx.fillStyle = '#fff3b0'; ctx.fill(); });
      });
    }
    flash(T, t.denn, 0.25);
    if (T >= t.du - 0.05) flash(T, t.du - 0.05, 0.3);
    fadeBlack(lin(T, t.end - 1.0, t.end - 0.2));
  }
}

SCENE = SCN;
(async () => { await boot('../vo/kueken.json'); anchors(); window.ready = true; })();
