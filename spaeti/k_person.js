// ---------- Figuren ----------
function person(o) {
  const P = {};
  const root = new THREE.Group(); scene.add(root); P.root = root;
  const hips = new THREE.Group(); hips.position.y = 0.88; root.add(hips); P.hips = hips;
  const pants = M(o.pants), top = M(o.top), skin = M(o.skin), lidM = (() => { const m = M(o.skin).clone(); m.userData.outlineParameters = { visible: false }; return m; })(), shoe = M(o.shoe || '#f4f4f2');
  mesh(caps(0.16, 0.1), pants, hips, [0, 0, 0], [0, 0, Math.PI / 2], [1, 1.05, 0.85]);
  const legs = [];
  for (const sx of [-1, 1]) {
    const th = new THREE.Group(); th.position.set(sx * 0.095, -0.02, 0); hips.add(th);
    mesh(caps(0.085, 0.27), pants, th, [0, -0.2, 0]);
    const kn = new THREE.Group(); kn.position.y = -0.42; th.add(kn);
    mesh(caps(0.075, 0.28), pants, kn, [0, -0.19, 0]);
    const ft = new THREE.Group(); ft.position.y = -0.4; kn.add(ft);
    mesh(new THREE.CapsuleGeometry(0.06, 0.16, 4, 10), shoe, ft, [0, -0.005, 0.06], [Math.PI / 2, 0, 0], [1.25, 1, 0.9]);
    mesh(BOX, M('#3a3a3a'), ft, [0, -0.06, 0.06], [0, 0, 0], [0.15, 0.03, 0.3], false);
    legs.push({ th, kn, ft });
  }
  P.legs = legs;
  const chest = new THREE.Group(); chest.position.y = 0.04; hips.add(chest); P.chest = chest;
  mesh(caps(0.19, 0.3), top, chest, [0, 0.31, 0], [0, 0, 0], [1.32, 1, 0.82]);
  mesh(BOX, M('#1a1a1a'), chest, [0, 0.33, 0.158], [0, 0, 0], [0.018, 0.48, 0.01], false);
  mesh(new THREE.TorusGeometry(0.115, 0.05, 10, 22), top, chest, [0, 0.64, -0.03], [Math.PI / 2 - 0.35, 0, 0], [1.2, 1.25, 1]);
  mesh(SPH, top, chest, [0, 0.66, -0.17], [0.5, 0, 0], [0.17, 0.12, 0.07]);
  mesh(CYL, M(o.shirt || '#efe9dc'), chest, [0, 0.62, 0.02], [0, 0, 0], [0.085, 0.04, 0.08], false);
  if (o.backpack) {
    mesh(new THREE.CapsuleGeometry(0.15, 0.2, 4, 10), M('#1c1c1f'), chest, [0, 0.33, -0.22], [0, 0, 0], [1.25, 1, 0.6]);
    mesh(BOX, M('#2a2a2e'), chest, [0, 0.24, -0.3], [0, 0, 0], [0.24, 0.16, 0.06]);
    for (const sx of [-1, 1]) mesh(BOX, M('#1c1c1f'), chest, [sx * 0.12, 0.38, 0.155], [0.08, 0, 0], [0.045, 0.42, 0.02], false);
  }
  // Arme
  const arms = [];
  for (const sx of [-1, 1]) {
    const sh = new THREE.Group(); sh.position.set(sx * 0.27, 0.55, 0); chest.add(sh);
    mesh(caps(0.062, 0.2), top, sh, [0, -0.15, 0]);
    const el = new THREE.Group(); el.position.y = -0.3; sh.add(el);
    mesh(caps(0.056, 0.18), top, el, [0, -0.13, 0]);
    mesh(SPH, skin, el, [0, -0.3, 0.005], [0, 0, 0], [0.058, 0.07, 0.05]);
    arms.push({ sh, el });
  }
  P.arms = arms;
  // Hals + Kopf
  mesh(CYL, skin, chest, [0, 0.73, 0], [0, 0, 0], [0.045, 0.24, 0.045]);
  const head = new THREE.Group(); head.position.y = 0.81; chest.add(head); P.head = head;
  const hc = new THREE.Group(); hc.position.y = 0.2; head.add(hc); P.hc = hc;
  mesh(SPH, skin, hc, [0, 0, 0], [0, 0, 0], [0.15, 0.235, 0.16]);
  for (const sx of [-1, 1]) mesh(SPH, skin, hc, [sx * 0.153, 0.0, -0.01], [0, 0, 0], [0.026, 0.048, 0.034]);
  mesh(new THREE.CapsuleGeometry(0.013, 0.05, 4, 8), M(o.nose || o.skin), hc, [0, -0.035, 0.165], [0.35, 0, 0]);
  const eyes = [], pupils = [];
  for (const sx of [-1, 1]) {
    const e = new THREE.Group(); e.position.set(sx * 0.068, 0.06, 0.12); hc.add(e);
    mesh(SPH, M('#fbfaf3'), e, [0, 0, 0], [0, 0, 0], [0.064, 0.068, 0.045], false);
    const p = new THREE.Group(); e.add(p);
    mesh(SPH, M('#2b1a10'), p, [0, 0, 0.032], [0, 0, 0], [0.025, 0.028, 0.016], false);
    mesh(SPH, new THREE.MeshBasicMaterial({ color: 0xffffff }), p, [-0.009, 0.012, 0.042], [0, 0, 0], [0.007, 0.007, 0.004], false).material.userData.outlineParameters = { visible: false };
    if (o.lids) mesh(new THREE.SphereGeometry(1, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), lidM, e, [0, 0, 0.004], [0.62, 0, 0], [0.069, 0.073, 0.05], false);
    eyes.push(e); pupils.push(p);
  }
  P.eyes = eyes; P.pupils = pupils;
  const brows = [];
  for (const sx of [-1, 1]) brows.push(mesh(BOX, M(o.brow || o.hair), hc, [sx * 0.07, 0.15, 0.13], [0, 0, 0], [0.07, 0.013, 0.012], false));
  P.brows = brows;
  P.mouth = mesh(SPH, M('#3a1812'), hc, [0, -0.115, 0.138], [0, 0, 0], [0.03, 0.012, 0.02], false);
  // Haare
  const hm = M(o.hair);
  if (o.hairStyle === 'quiff') {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.35), hm, hc, [0, 0.015, -0.012], [-0.22, 0, 0], [0.168, 0.228, 0.178]);
    mesh(new THREE.CapsuleGeometry(0.07, 0.16, 4, 12), hm, hc, [0, 0.185, 0.07], [0, 0, Math.PI / 2], [1, 1.3, 0.85]);
  } else if (o.hairStyle === 'buzz') {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.25), hm, hc, [0, 0.01, -0.005], [-0.3, 0, 0], [0.162, 0.222, 0.172]);
  } else if (o.hairStyle === 'long') {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.5), hm, hc, [0, 0.015, -0.012], [-0.25, 0, 0], [0.166, 0.252, 0.176]);
    mesh(caps(0.1, 0.22), hm, hc, [0, -0.1, -0.1], [0.15, 0, 0], [1.5, 1, 0.8]);
  } else if (o.hairStyle === 'beanie') {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.45), hm, hc, [0, 0.04, -0.005], [-0.1, 0, 0], [0.172, 0.25, 0.182]);
    mesh(new THREE.TorusGeometry(0.155, 0.03, 10, 28), hm, hc, [0, 0.075, 0.0], [Math.PI / 2 + 0.12, 0, 0], [1.05, 1.08, 1]);
  } else if (o.hairStyle === 'cap') {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.3), hm, hc, [0, 0.03, 0], [-0.15, 0, 0], [0.17, 0.23, 0.18]);
    mesh(CYL, hm, hc, [0, 0.12, 0.17], [0.15, 0, 0], [0.12, 0.012, 0.09]);
  } else {
    mesh(new THREE.SphereGeometry(1, 28, 16, 0, Math.PI * 2, 0, 1.1), hm, hc, [0, 0.03, -0.02], [-0.35, 0, 0], [0.162, 0.22, 0.172]);
  }
  if (o.coat) { mesh(new THREE.CylinderGeometry(0.21, 0.27, 0.66, 20), top, hips, [0, -0.26, 0]); mesh(caps(0.2, 0.32), top, chest, [0, 0.31, 0], [0, 0, 0], [1.38, 1.02, 0.88]); }
  if (o.beard) mesh(SPH, M(o.hair), hc, [0, -0.13, 0.06], [0, 0, 0], [0.12, 0.08, 0.11]);
  return P;
}

// Posen-Helfer
function pose(P, st) {
  const { x, z, ry = 0, phase = 0, amp = 0, headY = 0, headX = 0, headZ = 0, lookX = 0, lookY = 0, blink = 0, mouth = 0, eyeS = 1, brow = 0, lean = 0, armsUp = 0, point = 0 } = st;
  P.root.position.set(x, st.y ?? 0.18, z); P.root.rotation.y = ry;
  const s = Math.sin(phase), c = Math.cos(phase);
  P.hips.position.y = 0.88 + Math.abs(c) * 0.035 * amp - 0.01 * amp;
  P.hips.rotation.y = s * 0.08 * amp;
  P.chest.rotation.y = -s * 0.12 * amp; P.chest.rotation.x = 0.06 * amp + lean;
  P.legs.forEach((L, i) => {
    const ph = phase + i * Math.PI, ss = Math.sin(ph);
    L.th.rotation.x = -ss * 0.5 * amp;
    L.kn.rotation.x = Math.max(0, Math.cos(ph + 0.4)) * 0.95 * amp;
    L.ft.rotation.x = -0.15 * amp * Math.sin(ph + 1.0);
  });
  P.arms.forEach((A, i) => {
    const ph = phase + i * Math.PI;
    A.sh.rotation.x = Math.sin(ph) * 0.42 * amp;
    A.sh.rotation.z = (i ? 1 : -1) * 0.07;
    A.el.rotation.x = -0.25 - 0.25 * amp;
    if (armsUp > 0) { // Hände an den Kopf
      A.sh.rotation.x = lerp(A.sh.rotation.x, -2.3, armsUp); A.sh.rotation.z = lerp(A.sh.rotation.z, (i ? 1 : -1) * 0.55, armsUp);
      A.el.rotation.x = lerp(A.el.rotation.x, -1.9, armsUp);
    }
    if (point > 0 && i === 1) { A.sh.rotation.x = lerp(A.sh.rotation.x, -2.55, point); A.sh.rotation.z = lerp(A.sh.rotation.z, 0.15, point); A.el.rotation.x = lerp(A.el.rotation.x, -0.1, point); }
  });
  P.head.rotation.set(headX, headY, headZ);
  const bl = blink ? 0.08 : 1;
  P.eyes.forEach(e => e.scale.set(eyeS, eyeS * bl, eyeS));
  P.pupils.forEach(p => p.position.set(clamp(lookX, -1, 1) * 0.022, clamp(lookY, -1, 1) * 0.022, 0));
  P.brows.forEach((b, i) => { b.position.y = 0.15 + brow * 0.025; b.rotation.z = (i ? -1 : 1) * brow * 0.18; });
  P.mouth.scale.set(0.022 + mouth * 0.008, 0.012 + mouth * 0.032, 0.02);
}
const blinkAt = (T, off) => ((T + off) % 3.3) < 0.1;
