# 03 – Die drei Pipelines

## A) 3D-Story im realistischen Klotz-Look (three.js) ⭐ Standard für Story-Videos
**Vorlage:** `parabel/engine3d/haltestelle.js` (selbstständig, ~420 Zeilen). Video: `parabel/videos/in_dieser_stadt_haltestelle7.mp4`.
- **Renderer-Setup:** eigener `WebGLRenderer` (antialias, preserveDrawingBuffer), `ACESFilmicToneMapping`, SRGB, `PCFSoftShadowMap`,
  PMREM-Himmelsverlauf als `scene.environment` (intensity ~0.55), Fog `#8f9aa7` (14–55). NICHT `lib3d.js` importieren (Toon-Renderer).
- **Look-Rezept (aus Referenz „Yellow Umbrella“):** entsättigt grau-blau, Canvas-Texturen (Ziegel, nasser Asphalt roughness 0.32,
  Pfützen roughness 0.04 + metalness 0.3), Laub, Laternen mit Emissive, Fenster teils warm beleuchtet; Grading per `ctx.filter`
  (contrast 1.06, saturate 0.88) + Vignette.
- **Figuren:** `makeChar(parent, {top, pants, skin, hair, hs:'short'|'pig'|'grey'|'bun', hood, coat, glasses, wet})` aus
  `RoundedBoxGeometry`; Gesicht = Plane mit Canvas-Textur `faceTex(expr)` – neutral, smile, sad, cry, happycry, worried, wide, angry, talk.
  `pose({armL:[vor,seit], armR, legL, legR, hx, hy, lean, y})`, Helfer `walk(phase)`, `sit()`.
  Kopfdrehung: +hy = Blick nach +x.
- **Requisiten:** `makeUmbrella(col)` + `holdUp(p, u, side)` (Gegenrotation → bleibt senkrecht). Bei Dialog-Nahaufnahmen Schirm in die
  **äußere** Hand und `scale 1.35`, sonst Stiel im Gesicht.
- **Regen:** InstancedMesh 2600 Tropfen um die Kamera + Pfützenringe; Regentropfen auf Kleidung über `cloth(col, wet)`.
- **Schnitt:** `SHOTS=[[startzeit, fn(T,k)]]`, `shotAt()` wählt den Shot, k = 0..1 für Push-ins (`camL(A,B,ease(k))`).
  Shot-Länge 1–2 s, Startzeiten = `at('Wort', n) - 0.1`.
- **Kamera-Faustregeln:** Gesichtshöhe sitzend ≈ y 1.72, stehend ≈ y 2.0; Nahaufnahme 1.8–2.1 m Abstand, fov 30–36;
  weite Shots fov 44–50; Kamera nie innerhalb von Häusern (Häuser 4 m tief!). Personen < 2.6 m zur Kamera ausblenden.
- **Overlays (2D nach dem 3D-Bild):** Scheinwerfer-Glow (`proj()` + RadialGradient), Abstimmkarte `voteCard()`, `captions(T, 1430, HIDECAP)`.
- **Ende:** `window.t` muss `end` enthalten; `render.js` schreibt `anchors.json` (für Ton-Skript).

## B) 2D-Canvas-Cartoon (parabel/engine)
`parabel/engine/core.js` + Szenen (`elefant.js`, `floh.js`, `kueken.js`): Format „Tier-Lektionen“. Helfer: `txt`, `withT`, `RR`, `fs`,
`captions`, `at`, `endOf`, `fadeBlack`, `impactStar`, `ctaCard`. Render: `node engine/render.js <szene> <dir> 30`.

## C) Remotion (React → MP4) – für Text-/Caption-/Listen-/Erklär-Videos
- Projekt: `video-wissen/remotion-starter` (getestet). `public/vo.json` = gleiches Wortzeiten-Format wie `parabel/vo/*.json`;
  `Short.tsx` zeigt Karaoke-Untertitel (3 Wörter/Häppchen, aktives Wort gelb, Spring-Pop).
- Rendern immer mit `--browser-executable=/opt/pw-browsers/chromium`.
- Vor dem Schreiben den Skill `remotion-best-practices` laden (Router auf create/markup/captions/render…).
- Lizenz: kostenlos für Einzelpersonen/Teams ≤ 3 Personen (auch kommerziell).
- Stärke: Typografie, Diagramme, Layout, Templates („Elements“). Schwäche: echte 3D-Storys → dafür Pipeline A
  (three.js lässt sich via `@remotion/three` auch in Remotion einbetten, wenn nötig).

## Stimme → Bild synchronisieren (alle Pipelines)
1. Video zuerst mit Platzhalter-Timing bauen (Anker über Wörter).
2. Stimme (ElevenLabs) → Wortzeiten aus `creative_get_flow_run_status` → `media[].words` (Tag-Tokens wie `[serious]` weglassen).
3. `tools/vo_pausen.py take.mp3 woerter.txt vo/<name>.wav vo/<name>.json 0.6` → dramatische Pausen + neues JSON.
4. Neu rendern: alle Shots wandern automatisch mit, weil sie an Wörtern hängen.
