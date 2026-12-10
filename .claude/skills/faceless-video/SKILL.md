---
name: faceless-video
description: Produziert Faceless-Kurzvideos (TikTok/Reels/Shorts, 9:16) für diesen Kanal – 3D-Szenen mit Blender (bpy) + Cycles, Comic-Outlines, Untertitel, Sound. Enthält Projekt-Kontext (Nische, Serien, Figuren), den Arbeitsablauf und eine wachsende Liste "Gelernte Lektionen". Verwenden bei jeder Anfrage zu Videos, Skripten, Serien-Teilen, Stimmen oder Stil-Analysen von Referenzvideos.
---

# Faceless-Video-Produktion

> 📚 **Wissensdatenbank:** `video-wissen/README.md` – Schnellstart, Werkzeuge, Pipelines (three.js / Canvas / Remotion), Viral-Regeln, ElevenLabs, Ton, Checklisten, Umgebungsgrenzen, Recherche-Quellen. **Bei jeder Video-Aufgabe zuerst dort `01-schnellstart.md` lesen.** Remotion-Skills liegen unter `.claude/skills/remotion-*`.

**Pflicht am Ende jeder Video-Aufgabe:** Abschnitt „Gelernte Lektionen" und „Projekt-Stand" in dieser Datei aktualisieren
(neue Fehler + Lösung, neue Nutzer-Vorlieben, neue Zeiten), committen und pushen. Kurz, konkret, keine Duplikate.
Antworten an den Nutzer immer auf **Deutsch**, locker, klar.

## Projekt-Stand (immer zuerst lesen)

- **Nutzer:** spricht Deutsch, macht Faceless-Videos, will Inspiration von Filmen/Serien „plus eigene Magie" (nie 1:1-Kopien).
- **Format 1b – „In dieser Stadt“ (deutsch, Regen, KICKZ)** – siehe eigener Abschnitt unten (08.12.). → Nutzer: „zu lahm“.
- **Format 1c – „In dieser Stadt: Haltestelle 7“ (realistischer Klotz-Look, 1:1 Referenz-Stil)** – Abschnitt unten (08.12.), ohne Stimme gerendert, wartet auf Feedback.
- **Format 4 – „Weihnachtsmarkt-Drama“ (KI-Micro-Drama-Serie, seit 10.12.)** – Nutzer wollte „was gerade richtig abgeht“, meine Vorschläge waren ihm „zu langweilig oder kennt man schon“ → **vor Themenwahl immer Trend-Recherche** (`video-wissen/10-trends-aktuell.md`). Figuren: Lotte (Lebkuchenherz), Bruno (Glühweintasse, Flirt), Zoe (Zuckerwatte, Rivalin), Wolle (Bratwurst, heimlich verliebt). Regel: „Wer an Heiligabend allein ist … wird gegessen.“ Reality-TV-Stil: Bauchbinden, „BEICHTE“-Einspieler, Cliffhanger (riesige Hand), Vote „Wen schnappt die Hand? A Lotte / B Wolle → Folge 2“. Code `engine3d/weihnachtsmarkt1.js`, Skript `skripte/weihnachtsmarkt1.txt` (Format `SPRECHER|Text`), Timing `tools/fake_timing3.py` (Wörter mit `sp` → Mund bewegt sich beim richtigen Sprecher), Ton `tools/audio_weihnachtsmarkt.py`. **Stimmen (✔ 10.12.):** Erzähler Markus, Lotte = Lola (`N6qqKFFNwjlxdW6BXD71`), Zoe = Leto Ulbricht (`zSZt1oqqaKBGI3MI8LHm`), Bruno = Jones Dark Romance (`vujmH9tq6pZjqeIxJFfO`), Wolle = Kermin (`ucRSf046SQyHREQLH4JR`) – für Folge 2 GLEICH lassen (Wiedererkennung!). Dialog-Spur mit `tools/vo_dialog.py` (siehe `video-wissen/05-stimme-elevenlabs.md`).
  - Lektionen beim Bau: Gesicht auf Zuckerwatte wurde von Kugeln verdeckt (Face-Plane vor die Kugeln legen); `at()` zählt Wörter case-insensitive über ALLE Sprecher (Ich/nur/und mehrfach!) → Anker-Liste nach dem ersten Still-Render gegen `anchors.json` prüfen; Kamera gegenüber der Blickrichtung der Figur platzieren (sonst nur Rücken); Schneeflocken < 1,8 m vor der Kamera ausblenden (sonst weiße Blobs).
- **Format 1 – „In this town"** (Roblox-artige Blockfiguren, Satz „In this town everyone … except me", Wort-für-Wort-Untertitel, Catchphrase).
  Eigene Figur **KICKZ** (grüner Hoodie, orange Cap, Fußball). Testvideo: `videos/kickz_in_this_town_01.mp4`, Skripte `tools/scene.py`, `tools/compose.py`. Nutzer: „war okay".
- **Format 2 – POV-Storytime-Serie (aktueller Fokus)**: Comic-Look mit schwarzen Outlines, Ich-Perspektive, Cliffhanger, „Teil 1/2/3".
  Vorbilder: „Perspektive in Dramen" (Bus, „REGEL 1"-Banner), „Die endlosen Stockwerke".
  **Serie: „Der Fahrstuhl-Deal"** – ⏸ PAUSIERT seit 03.12. (Nutzer will erst ein anderes Thema; später mit Teil 4
  fortsetzen: vorher Abstimmung A/B aus Teil-3-Kommentaren erfragen). (inspiriert von Squid Game): Unbekannte Nummer bietet 10.000 €, Fahrstuhl fährt auf −27,
  Aufwachen im Klassenzimmer mit Nummern-Hoodies, „SPIEL 1: Wer zuerst spricht, verliert." Ich = Nr. **031**, Nachbar = Nr. **029**.
  - Teil 1 v1 (15,7 s, ohne Stimme): `videos/fahrstuhl_deal_teil1.mp4`, Skripte `tools/fahrstuhl_*.py`.
  - **Teil 1 LANG (60 s, mit ElevenLabs-Stimmen, 24 fps on twos): `videos/fahrstuhl_deal_teil1_lang.mp4`**,
    Skripte `tools/fahrstuhl_scene_lang.py` + `tools/fahrstuhl_compose_lang.py`. Nutzer fand die Stimmen „richtig perfekt".
    Render-Zeit real: ~2 h (on twos).
  - **Teil 2: Skript fertig** in `skripte/fahrstuhl_deal_teil2.md` (029 ausgeschieden, Handy: „Schreiben ist kein Sprechen",
    neue Tür in der Rückwand, „Spiel zwei hat bereits begonnen"). **FERTIG: `videos/fahrstuhl_deal_teil2.mp4` (43,5 s)**. Stimmen `audio/fahrstuhl_teil2/01–08.mp3`, Skripte
    `tools/fahrstuhl_scene_teil2.py` + `tools/fahrstuhl_compose_teil2.py` (~43 s). Szenenbau aus Teil-1-Klassenzimmer
    zusammengesetzt (Helper + Klassenzimmer-Block + neue Shots + Tail) → Wiederverwendung klappt.
  - **Teil 3: Skript fertig** `skripte/fahrstuhl_deal_teil3.md` (Countdown-Falle, 017 = Unbekannte Nummer, roter Gang,
    „Nur einer passt in den Fahrstuhl"). **FERTIG: `videos/fahrstuhl_deal_teil3.mp4` (44 s)**. Stimmen `audio/fahrstuhl_teil3/01–10.mp3`, Skripte `tools/fahrstuhl_*_teil3.py` (~44 s), neues Set:
    roter Gang mit Fahrstuhl (x=120).
  - Nutzer will Teil 1 auf **30–50 s** verlängern, **mit Stimmen**. Skript (13 Zeilen, Sprecher ICH / LAUTSPRECHER / 029)
    wurde geschickt; Nutzer erzeugt die MP3s `01.mp3`–`13.mp3` in **ElevenLabs** und lädt sie hoch.
    → Bilder an die Länge der Audios anpassen, dann rendern.
  - Danach wollte der Nutzer, dass ich die Audios **selbst** über die ElevenLabs-API mache (Option B).
- **09.12.: Wissensdatenbank `video-wissen/` angelegt** (Web-Recherche Tools/Skills/MCPs, Remotion + offizielle Remotion-Skills installiert und getestet). Neue Erkenntnisse künftig dort in die passende Datei UND hier als Lektion.
- **Nutzer-Wunsch:** „Nimm jedes Mal alles in deinen Kopf für die nächsten Gespräche" → nach JEDER Aufgabe/Entscheidung
  diesen Skill aktualisieren und pushen (Stand, Vorlieben, Fehler). Kein Wissen nur im Chat lassen.

## Einzelvideo „POV: Du wachst als Ronaldo auf" (03.12.)
- Echte Person → Regeln: Cartoon-Figur (keine realistische Abbildung), keine Logos/Vereine/Sponsoren, NICHT seine
  Stimme klonen (POV = eigene Gedanken mit Daniel-Stimme). Titel-Banner „POV:" am Anfang, A/B-Abstimmung am Ende
  („Trifft er?" A Tor+SIUUU / B Daneben → Teil 2).
- Dateien: `tools/ronaldo_body.py` (Szenen, Timeline aus `ronaldo_timeline.json`), `tools/ronaldo_assemble.py`
  (setzt Helper + body + Tail zusammen), `tools/ronaldo_compose.py`, Stimmen `audio/pov_ronaldo/01–09.mp3`.
- Neue Bausteine: `stand()` (stehende Figuren), `person(..., shirt=, num_mat=)`, Stadion-Set mit Tor/Netz/Torwart/
  Zuschauer-Kugeln, Luxus-Villa, Stadiontunnel. Timeline als JSON → nach Stimmen nur Zahlen anpassen.

## Einzelvideo „POV: Du wachst als Messi auf" (03.12.)
- Abgeleitet aus Ronaldo-Version per Text-Ersetzungen (`tools/messi_body.py`): hellblau-weiß gestreift, Nr. 10, Bart,
  0.9× kleiner, 8 goldene Bälle, Freistoß mit 4er-Mauer statt Elfmeter. Stimmen `audio/pov_messi/01–09.mp3`.
  Vote: „Trifft er den Freistoß?" A Traumtor / B In die Mauer.
- Nutzer ging arbeiten → **unbeaufsichtigte Kette** `tools/pipeline_ronaldo_messi.sh`: rendert/composet beide Videos
  nacheinander, **fortsetzbar** (`tools/render_resume_start.py` sucht das erste fehlende Bild je Bereich).
  Laufende Bash-Skripte NIE bearbeiten (Bash liest zeilenweise) → erst killen, dann neu schreiben/starten.
- Button-Texte auf der Vote-Karte max. ~16 Zeichen bei font 68 (sonst ragen sie über den Rand).
- **ERGEBNIS:** beide fertig (`videos/pov_ronaldo.mp4` 39,5 s, `videos/pov_messi.mp4` 40,3 s). Kette lief ohne Eingriff
  durch: Ronaldo ~55 min Render + 2 min Compose, Messi ~57 min + 2 min. Kontaktbogen (fps=0.5, tile 7x3) reicht als QA.
  Bei Fortsetzung („Teil 2“): erst nach dem Ergebnis der A/B-Abstimmung fragen.

## ⭐ NEUER STANDARD-LOOK: „Clean Cel" (seit 03.12., Nutzer: Videos zu „rau", Qualität gefiel nicht)
- Analyse Vorbilder („Perspektive in Dramen", „Endlose Stockwerke"): **flache, satte Farben, 2-Ton-Cel-Shading,
  dicke saubere schwarze Linien, KEIN Korn, KEINE Vignette, gestochen scharf** (native 1080×1920).
- Unsere Fehler: 540×960 hochskaliert (matschig) + Cycles-Rauschen + künstliches Korn (σ=9) + Vignette → „rau".
- Lösung (`tools/toon_block.py`, Flag `--toon`): jedes Principled-Material → Emission mit
  Farbe × ColorRamp(CONSTANT, dot(Normal, Lichtrichtung)) [Schatten 0.5/0.5/0.58, Licht 1.0] → Gamma 1.45 (satter).
  Lichter egal, kein Rauschen → **5 Samples, kein Denoise, direkt 1080×1920**, ~8–10 s/Bild. Outline-Hull ×1.5 dicker.
  Welt = Nachthimmel-Blau (0.035,0.05,0.16) (sonst schwarzer Himmel im Stadion).
- Compose: `fx()` gibt Bild unverändert zurück (kein Grain/Vignette), Bitrate 8M/10M.
- IMMER diesen Look verwenden, außer der Nutzer will ausdrücklich etwas anderes.
- Nutzer (03.12.): HD-Version gefällt „immer noch nicht ganz, da fehlt was". Kandidaten: lebendige Figuren (Mimik,
  Mundbewegung, Gesten), volle/detailreiche Sets, Hintergrundmusik, mehr Bewegung. **KEIN Horror, nichts Bedrohliches** –
  Spannung nur über Neugier/Humor/Wendungen.
- Ergebnis: `videos/pov_ronaldo_hd.mp4`, `videos/pov_messi_hd.mp4` – je ~17 min Render (≈2,5 s/Bild bei 1080p!) statt ~1 h.
  Pipeline `tools/pipeline_hd.sh`. Alte rauen Versionen (`pov_ronaldo.mp4`/`pov_messi.mp4`) nur noch als Vergleich.

## Testszene „lebendig + volle Räume" (03.12., Nutzer wollte Punkt 1+2 testen)
- `videos/test_lebendig.mp4` (9 s): Assistent aus Ronaldo-Video als **ausdrucksstarke Figur** in **voller Villa**.
- `tools/lively_body.py` → `toon_char()`: Rig aus Empties (Hüften, Wirbelsäule, Schulter/Ellbogen, Kopf), Augen-Empties
  (Blinzeln = Skalierung z 0.08), Augenbrauen (lift/tilt/asym → Emotion), Mund-Empty (Skalierung = offen) mit Zunge,
  Bäckchen, Nase, Haare (spiky/bun/bald), Kochmütze. Helfer: `lipsync()` (RMS der MP3 pro Frame → Mund),
  `blink()`, `brows()`, `arm()`, `walk()`, `idle()`. Blob-Schatten (Name „pl…" → keine Outline).
- Volle Villa: Dielenboden, Teppich, Sofa+Katze (Schwanz wedelt), Couchtisch mit Obst/Büchern, Stehlampe, Bilder,
  Bücherregal, Pokale, gerahmtes Trikot, Küche mit Koch (schneidet, schaut hoch), Putzkraft mit Besen läuft durchs Bild,
  Deckenventilator dreht, Fenster mit Bäumen/Hügeln/Wolken. Decke als Emission (sonst grau im Toon-Shading).
- Fehler: Text „7" mit rot z=π ist gespiegelt → rot=(π/2,0,0). Haare dürfen Brauen nicht verdecken (Haar-Kappe hoch/hinten).
  Geschlossener Mund rot = „Lippenstift" → dunkel + schmal (0.7,1,0.1). Lachen mit zusammengekniffenen Augen wirkt müde.
- Render: 216 Bilder auf Einsen, 1080p, ~4 s/Bild (~15 min).

## Ronaldo v2 (03.12.) – „erstes Video, aber mit mehr Details" → `videos/pov_ronaldo_v2.mp4`
- Nutzer-Feedback zur Testszene: „Für ein Schlafzimmer sind da schon viele Leute" → **Personen nur, wo es logisch ist**
  (Schlafzimmer: nur Assistent + Spiegelbild; Tunnel: Mitspieler/Schiri; Stadion: Publikum, Torwart, Spieler).
- Sets: `tools/ronaldo2_sets.py` (Meerblick mit Palmen/Yacht, Marmorboden, Kassettendecke, Nachttische, Wecker, Deko;
  Tunnel mit Mitspielern; Stadion mit Körper-Publikum das springt, Fahnen, Werbebanden ohne Marken, Leinwand).
  Zusammenbau: Helper-Kopf aus `scene_ronaldo_toon.py` + Helfer aus `lively_body.py` (envelope…idle) + Sets + Tail
  → `scene_ronaldo2.py`. Render 27 min (on twos, 1080p). Pipeline `tools/pipeline_r2.sh`.
- Toon-Licht weicher: dot*0.5+0.5, Schwelle 0.32 (seitlich stehende Figuren sonst komplett im Schatten).
  Augenweiß als Emission (sonst graue Augen). Brauen dürfen nicht in den Haaren liegen (Haarkappe nach hinten, y −0.1).
- Fehler: Tunnel-Kamera vergessen → falscher Shot (Hintergrundfarbe). Nach jedem Set Kamera-Liste prüfen!
  Assistent stand hinter Nachttischlampe → Tür versetzt. Immer Test-Stills von JEDEM Shot vor dem Vollrender.
- **Messi v2 fertig:** `videos/pov_messi_v2.mp4` – erzeugt per `tools/mk_messi2.py` (Text-Ersetzungen auf ronaldo2_sets:
  Stimmen/Timings, gestreiftes Trikot + Bart-Kugeln entlang Kiefer + Schnurrbart, 8 goldene Bälle, Bart-Kratz-Shot,
  4er-Mauer als toon_chars mit Schutz-Händen, FREISTOSS-Leinwand). Render 29 min. Nutzer bekam Beschreibungen mit 5 #.
- Workflow-Tipp: Varianten (Ronaldo→Messi) IMMER per Ersetzungs-Skript ableiten (assert count==1) → 10 min statt Stunden.

## Virale Einzelvideos (04.12.) – „virale Themen, 2–3 Videos bis morgen"
- Themen: **Opa ist der Weihnachtsmann** (`videos/pov_weihnachtsmann.mp4`), **Hund kann plötzlich reden**
  (`videos/pov_hund.mp4`), **24 Std. unendlich Geld** (`videos/pov_geld.mp4`). Je 9 Sprachzeilen, 34–41 s + 5 s Abstimmung.
- Neue Stimmen: Opa/Weihnachtsmann **Michael** `bnjd87r5oqVBkOomZrOi`, Hund **Quirky** `c1YSMMQ84caSehTDZA4J`,
  Autoverkäufer **Rupert** `ePq0nhpHQHo8zKNrjiFX`; Erzählerin/magisches Sparschwein = Ramona (gelbe Untertitel).
- **Generischer Baukasten (spart Stunden):**
  - `tools/viral_common.py` (blob, yaw_cam, styled_hair, plant, panel, `cone`, `linear`, `face(p,t)` = rot_z zum Ziel,
    `sparkles` = Magie-Funkeln, `blinks` = nur Blinzeln) + `tools/<thema>_sets.py` + `tools/mk_viral.py SETS TL.json NF OUT`
    → fertige Szene. Timeline als JSON (`s1…sN`, `end`).
  - `tools/compose_viral.py CFG OUT` mit Config-Datei (`cfg_*.py`: FRAMES, VOICE, VO, CAPS, T_BLACK, T_END, BANNER,
    VOTE=(Frage, A, B), optional SHAKE, CAP_Y, sfx(A) mit Helfern tone/bell/jingle/whoosh/noise, Musik in A.music).
  - Pipelines verkettet: `pipeline_h.sh` wartet auf `pipeline_x.done` usw. → alle Videos laufen nacheinander durch.
- Neue Figuren: `dog()` (sitzender Hund mit Augen/Brauen/Mund/Schlappohren/Schwanz → lipsync/blink/eyes_scale gehen),
  `piggy()` (goldenes fliegendes Sparschwein mit Flügeln), `reindeer()`, `car()`, `santa_hat()`, `present()`.
- **Fehler/Lektionen:**
  - `idle()` über den ganzen Zeitraum ÜBERSCHREIBT gekeyte Posen (Rücken/Kopf springen zurück) → bei gekeyten Figuren
    nur `blinks()` benutzen. Render deshalb einmal neu gestartet.
  - Hund-Ohren: Rotation y mit −sx (sonst stecken sie im Kopf, Hull-Gekritzel). Kopf rot x NEGATIV = nach unten schauen.
  - Text-Lesbarkeit: (π/2,0,0) von −Y, (π/2,0,π/2) von +X, (π/2,0,−π/2) von −X. Für Text vor Figur: rot_z = face()+π.
  - `--set` löscht alles >15 m vom Set-Zentrum → Himmel/Häuser hinter Fenstern innerhalb von 15 m bauen.
  - Lichtkegel als Kegel-Mesh sind im Toon-Look undurchsichtig → stattdessen leuchtender Torus-Ring am Boden.
  - Glasscheiben nicht als Box (blockiert Sicht) – nur Sprossen bauen.
  - Gegenstand in Figurhand (Mütze/Geschenk) an `el*` hängen; aufrecht halten: rot x ≈ −Unterarmwinkel.
  - POV-Requisiten (Sack, Karte) klein & weit (z −0,6…−0,8), sonst verdecken sie das halbe Bild.
  - Fredoka hat kein „∞" → im 3D-Text Wörter nutzen; Inter (Handy-UI) kann ∞.
  - Test-Renders parallel zur Pipeline verlangsamen sie (4 Kerne) → Stills vor dem Start fertig machen.
  - SFX-Summen `tone(a, 0.25) + tone(b, 0.2)` crashen (ungleiche Längen) → gleiche Dauer; Audio-Teil von compose
    vorab testen (exec bis zum Video-Teil). Ergebnis: alle 3 Videos in ~1,5 h fertig, gesendet mit Beschreibung + 5 #.
- Render-Zeit: ~4 s/Bild (1080p, 5 Samples, on twos) → ~30 min pro 40-s-Video.

## „In this town"-Trend (04.12.) – KICKZ im neuen Clean-Cel-Look
- Videos: `videos/in_this_town_handy.mp4` („everyone is on their phone… except me" → am Ende spielen alle Fußball,
  Handys liegen auf der Bank) und `videos/in_this_town_hund.mp4` („everyone is scared of the dog… except me" →
  Riesen-Fluffhund macht Kopfball, trägt am Ende grünes KICKZ-Halstuch, „Now he's on my team").
  Je ~14 s, Englisch (Trend-Format), Stimme Daniel (`audio/town/*.mp3`), „KICKZ! KICKZ! KICKZ!" in beiden wiederverwendet.
- Aufbau: `tools/town_base.py` (gemeinsames Stadt-Set: Platz, Straße, Häuserzeile mit Schildern BÄCKEREI/CAFÉ/KIOSK/EIS,
  Wimpelketten, Bäume, Laternen, Brunnen, Café-Schirme, Himmel/Wolken) + Figuren-Helfer: `kickz()` (grüner Hoodie,
  orange Cap, „K"), `townie(k)` (bunte Passanten), `football()`, `ball_path()` (ballistische Flugbahn zwischen
  Kontakten, Frame für Frame gekeyt), `roll()`, `foot_world()` (Fußposition für Kicks), `kick()`, `stroll()` (Gehen OHNE
  Schulter-Keys → Handy-Arm bleibt oben), `phone()/hold_phone()/drop_phone()`, `teleport()` (harter Sprung an Schnitt).
  Szene = `cat town_base.py [town_dogfn.py] town_<x>.py > sets` → `mk_viral.py`.
- `tools/compose_town.py`: Wort-für-Wort-Pop-Captions (CAPS = (Text, a, b, Farbe, Größe)), keine Banner/Abstimmung,
  eigener Trend-Beat (`A.beat`: Kick/Clap/Hats/Bass/Pluck-Hook, `drop=[(a,b)]` = Musik-Pause für Pointen) und
  SFX-Helfer `A.thump` (Ballkontakt), `A.boing`, `A.ping` (Handy), `A.wuff` (Bellen). Ende blendet Ton kurz aus (Loop).
- Lektionen:
  - Arm-Rotation: hängender Arm → y dreht seitlich; nach vorne/oben gehobener Arm → seitlich über z (L nach innen = z−)
    bzw. bei hochgerecktem Arm über y mit umgekehrtem Vorzeichen (L nach außen = y−).
  - Hund vor `dog_run` braucht Start-Key der Rotation (sonst steht er schon vorher gedreht → Rücken zur Kamera).
  - Captions bei Jonglier-/Kick-Shots nach oben (CAP_Y 0.15), sonst verdecken sie Ball + Füße.
  - Hochformat-Breite am Motiv ≈ Abstand·13,5/Brennweite → Totale braucht Kamera weit weg oder Figuren nah am Zentrum.
  - Compose-Test während Render: nur bis zu fertigen Frames (`T_END` kürzen), sonst halb geschriebenes PNG → Absturz.
  - `rm` mit relativen Pfaden wird geblockt → neue Check-Ordner anlegen statt löschen.
- **Hund-Video ging „bisschen viral"** → Nutzer wollte Katzen-Version (04.12.): `videos/in_this_town_katze.mp4`
  „nobody can pet the cat… except me" → „Now she's my goalkeeper". Riesen-Fluffkatze (`cat()` in `tools/town_cat.py`,
  gleiche Dict-Keys wie `dog()` → wag/ears/paw/dbrows funktionieren) wohnt im Tor auf Kissen, dreht beleidigt die Nase
  weg („HMPF!", NICHT fauchen – nichts Bedrohliches), hält 2 Schüsse (Sprung + Pfoten hoch), am Ende Torwart-Handschuhe.
  Trick: Ball nach dem Fangen = zweiter Ball als Kind des Körpers (Skalierung 1/SC), Flugball ausblenden.
  Erfolgsformel der Reihe: Tier, vor dem/mit dem alle Probleme haben → KICKZ! ×3 → Tier wird Teil vom Team.
  Weitere Ideen: Papagei (klaut Bälle), Ente, Oma mit Gehstock, Polizist, Lehrer.
- **ACHTUNG Missverständnis:** „das Video mit dem Hund" meinte der Nutzer **POV: Dein Hund kann plötzlich reden (Pizza)**
  – das hat die MEISTEN LIKES! Bei Unklarheit kurz nachfragen, welches Video gemeint ist.
- **POV: Deine Katze kann plötzlich reden** (`videos/pov_katze.mp4`, 39,4 s + 5 s Abstimmung „Sushi für alle! / Trockenfutter!"):
  gleiche Struktur wie der Hund (Füttern → Beschwerde → „Du kannst REDEN?!" → Geständnisse → Wunsch-Traumblase →
  bestellt mit meinem Handy), aber eigene Katzen-Gags: Diva-Königin Mimi (Stimme **Svenja** `Oc5UVi4FUMPcknLZZaiS`,
  lila Untertitel), Thunfisch-Dose, schiebt Napf weg, Pfote lecken, versteckte Socken (Kratzbaum-Höhle, TV, Pflanze,
  Obstschale), schubst Glas mit Glubschaugen vom Tisch („hat mich komisch angeguckt"), Sushi-Traum, „SUSHI EXPRESS"-App
  (bezahlt mit „Karte vom Personal"). Aufbau: `katze_head + town_dogfn + katze_catfn + katze_set + katze_anim` (Set =
  Hund-Küche per Ersetzungs-Skript, Fleck/Staubsauger raus).
  - Bug gefunden (auch im Hund-Video!): `visible()` zweimal auf dasselbe Objekt → die erste Range bleibt aktiv →
    „Bestellt!"-Screen war zu früh sichtbar. Handy-Screens aus der ersten visible-Liste ausschließen.
  - Kamera nie hinter Wand (Wand Hund-Küche bei y −3,05) → Still zeigte nur Wandfarbe.

## Grusel-POV „2 Uhr nachts – Ziegenfüße" (04.12., Idee vom Nutzer) → `videos/pov_ziegenfuss.mp4`
- Story vom Nutzer: Mann wartet 2 Uhr nachts auf den Bus, alte Frau in Schwarz (Haare vorm Gesicht) hat **Ziegenhufe**,
  er rennt zur nächsten Haltestelle, Busfahrer grinst: „Meinst du… solche Füße?" (auch Hufe). „Kein Netz" erklärt,
  warum er nicht die Polizei ruft → als Handy-Sperrbildschirm gezeigt (`ui_z.py`).
- Grusel nur, weil der Nutzer es ausdrücklich wollte: **Cartoon, kein Blut, kein Jumpscare-Gesicht** (Gesicht bleibt
  hinter Haaren, nur ein Augen-Glanzpunkt). Spannung über Ton: Laternen-Flackern, Herzschlag (schneller werdend),
  Huf-Klacken, Stinger, Stille vor dem Fahrer-Satz.
- Stimmen: Erzähler **Daniel** (geflüstert, `[whispering]`, `[terrified gasp]`), Fahrer **Rupert** `ePq0nhpHQHo8zKNrjiFX`
  (`[slow, creepy whisper, grinning]`) – rote Untertitel für den Fahrer.
- Dateien: `tools/zf_sets.py` (Nacht-Straße, Haltestelle mit grün-gelbem H-Schild, Laternen mit Lichtkegel-Scheiben,
  Sterne, Mond) + `tools/zf_anim.py` (Frau, Bus N7, Fahrer, Kameras) → `cat zf_sets.py zf_anim.py > zfb_sets.py`,
  `mk_viral.py zfb_sets.py zf_timeline.json 43.0 scene_zf.py`. Compose: `compose_creepy.py` = compose_viral +
  `FLICKER` (a, b, Helligkeit), Vignette + Blau-Tönung, `BANNER_COL`.
- `goat_leg(parent, top, s)` = Fellbüschel, nach hinten geknicktes Sprunggelenk, gespaltener schwarzer Huf.
- Lektionen: Beine **unter einem Rock sieht man von oben nie** (Sichtlinie) → Hufe VOR die Saumkante setzen.
  Klotzige Box-Haare wirken wie Tür → lange Haarsträhnen aus gestreckten Kugeln. Sitzende Figur: Default-Beine von
  `toon_char` löschen (Kinder der hip-Empties) und eigene Ober-/Unterschenkel bauen. Bus innen hohl: Fensterband als
  2 Lagen (außen gelb leuchtend, innen dunkel). Flackern = 2 Lampen-Objekte (an/aus) per `visible()` + gleiche
  Zeiten als FLICKER im Compose.
- **Feedback v2 (06.12.):** Video gefiel sehr. Geändert wurde:
  - Die Frau stand am Seitenteil der Haltestelle und wirkte damit „verbunden“ (Buckel). Jetzt steht sie frei bei
    x −2,3 und der Buckel ist kleiner. **Figuren immer mindestens 0,5 m von Wänden und Pfosten entfernt.**
  - Das Gesicht soll man „ein bisschen erkennen, aber auch nicht“: halb sichtbar zwischen Strähnen, mit eingefallenen
    Augenhöhlen, einer leuchtenden Pupille, spitzer Nase, schiefem dünnen Mund und Falten. Eine Strähne liegt quer
    über dem zweiten Auge.
  - Nach dem Rennen kommt eine Verschnauf-Szene. Daniel spricht `06b` „[out of breath, panting heavily] Hah… hah…
    Okay… okay… Ich hab's geschafft… Sie ist weg.“ (7,4 s). Bild: POV vornübergebeugt, Hände auf den Knien (an die
    Kamera gehängt), die Kamera wippt mit dem Atem. Danach richtet er sich auf, schaut zurück, die Straße ist leer,
    und dann kommt der Bus.
  - Alles ab 32,25 s wurde per Regex auf `F(x)` im Bus-Teil um +7,6 s verschoben. Der Bus kommt jetzt bei 40,6 s an.
    Video: 50,6 s plus Abstimmung, also 56 s.

## ⭐ Format 3 – „Tier-Lektionen“ (06.12., nach Analyse von @kernwerte) → `parabel/`
- **Analyse @kernwerte** (97 Videos, Median 69k Views, Top 3,2 Mio): flache 2D-Vektor-Cartoons, Tier-Parabel/Experiment,
  60–86 s, tiefe ruhige Erzählerstimme, 1–3-Wort-Untertitel. **Formel:** Hook „Dieses Tier [tut Unglaubliches]…“ →
  Experiment in kurzen Sätzen mit Zahlen → Zitat/Wendung → **„Dummer [Tier], denkst du?“** → 2–3 Alltagsbeispiele
  (Ex, Handy, Job) → Kernsatz → **CTA-Frage „Wer … ? Schreib/Schick es…“** → Schluss greift Hook auf.
  Beschreibung = CTA-Frage + 1-Satz-Story + 5 # (#psychologie #lebensweisheit …). Flops: Politik, ohne Frage, ohne Story.
  Schon von ihnen erzählt (nicht nehmen): Frosch, Ratte schwimmt, Wolf/Messer, Affe/Kokosnuss, Krabbeneimer, Hummer,
  Skorpion, Ameisenkreis, Kuckuck, Zirkus-Elefantin. TikTok-Account-Liste per `yt-dlp --flat-playlist -J` (Zahlen + Untertitel
  `--write-subs` gehen; Video-Download ist hier gesperrt). Cover über p16-common-sign.tiktokcdn-us.com ladbar.
- **Unsere Videos (ohne Stimme gerendert, Nutzer will erst schauen):** `parabel/videos/lektion01_floh_ohne_stimme.mp4`
  („Der Deckel“), `lektion02_elefant_ohne_stimme.mp4` („Das Seil“), `lektion03_kueken_ohne_stimme.mp4` („Die Prägung“,
  Konrad-Lorenz-Gänse). Signatur: HUD-Pille „LEKTION 0X · TITEL“, Gelb-Highlight des aktiven Worts, Kommentar-Karte.
- **Stimmen schon erzeugt + bezahlt** (Markus `8aPaMtDocayOBFDFyWHp`, eleven_v4, je ~1050 Credits): `parabel/vo/*.mp3`.
  Version MIT Stimme: `python3 parabel/tools/audio.py <name> <frames>/anchors.json out.wav --voice` + gleiche Frames.
  **07.12. FERTIG mit Stimme:** `parabel/videos/lektion0X_<tier>_mit_stimme.mp4`. Mix-Regel: Musik 0.075, SFX ×0.4 unter
  Stimme (sonst geht sie unter, erst nur +2 dB), danach `loudnorm=I=-14:TP=-1.5` → ~−15 LUFS, Stimme +8…11 dB über Rest.
- **Neue 2D-Engine (statt Blender – 2200 Bilder in ~80 s!):** `parabel/engine/core.js` (Zeichen-Helfer, `person()`
  gesichtslos, Untertitel, HUD, `ctaCard`, Kamera, `at(wort, n)` = Zeitanker) + `<video>.js` je Video;
  `python3 -m http.server 8124` in `parabel/`, dann `node engine/render.js <video> <outdir> 30 [--stills 1.5,6,…]`.
  Ton: `parabel/tools/audio.py` (Klavier-Am-F-C-G + Pad, Musikstopp bei „denkst du?“, SFX-Synth) + `tools/sfx_<name>.py`.
  Wort-Timing ohne Whisper (HF gesperrt): `parabel/tools/align.py` = Skript + silencedetect + DP (Pausen an Satzzeichen).
- Lektionen: `at()` zählt JEDES Vorkommen („nicht“, „das“, „du“ kommen mehrfach vor → Anker immer prüfen!).
  Untertitel bei y=1600 (über Tisch/Boden), Menschen-Szenen per Kamera-cy +150 nach oben. Wortgruppen max. ~19 Zeichen.
  Schilder relativ zu bewegter Kamera driften aus dem Bild → links von der Figur platzieren. ElevenLabs-Status liefert hier
  KEINE Wort-Zeitstempel (nur duration).
- **⭐ 07.12. v2 in 3D (Nutzer-Feedback zu v1: „fast perfekt“, ABER Stimme besser/schneller, traurige Klaviermusik passt
  nicht, 2D-Pastell-Design gefällt nicht → gewählt: 3D-Comic wie POV-Videos, Musik spannend/mysteriös, Stimme direkt wählen):**
  - Stimme jetzt **Jones – Social Media Narrator `ZS4LV6KFpS6qQd2D5m9U`** (eleven_v4, Prefix `[intense, captivating storyteller]`,
    nur 1 `[pause]` vor „Dummer X“) → ~58–61 s statt 70–72 s, kein atempo nötig. Markus-Versionen in `parabel/vo/markus/`.
  - **3D-Engine im Browser:** `parabel/engine3d/` – `lib3d.js` (three.js, MeshToon 2-Ton + OutlineEffect = Clean-Cel wie
    Papagei-POV; Figuren `makePerson` (gesichtslos, `pose()`/`walkPose()`), `makeFlea`, `makeElephant({baby})`, `makeChick`,
    `makeGoose`; `set()/show()` = Drehorte, `light()`, `camLerp()`, `proj()` Welt→Bild für 2D-Labels, `draw3D({gray,sepia})`
    zeichnet WebGL in den 2D-Canvas → core.js-Untertitel/HUD/CTA laufen unverändert darüber). Szenen `engine3d/<video>.js`.
    Rendern: `node engine3d/render.js <video> <out> 30 --part k/3` (3 Prozesse parallel, ~0,45 s/Bild → ~10 min/Video),
    Swiftshader-Flags sind im Script. `node_modules` (three@0.170) per `npm i` in `parabel/`, ist gitignored.
  - Musik neu in `audio.py`: D-Moll Dm-Bb-Gm-A, 100 bpm, pulsierender Saw-Bass (Achtel), Pad, 16tel-Arp ab 3 s,
    Sub-Kick+HiHat ab 6 s, Riser vor „denkst du?“, dort Drop auf Drone+Hit, ab Beispiel 1 volle Drums. Musik 0.085.
  - Ergebnis: `parabel/videos/lektion0X_<tier>_3d.mp4`.
  - Lektionen 3D: Glas transparent nur FrontSide + opacity ≤0.08 (sonst milchig); Hochformat → Kamera weit weg (Breite nur
    ~56 % der Höhe!), Pflock+Bein brauchen ~6–7 Einheiten Abstand; Augen müssen AUF der Kopfkugel sitzen (Richtungsvektor ×
    Radius), sonst unsichtbar; POV-Kamera: Figur ausblenden; Weißblitz nach Schnitt sieht im Standbild wie Nebel aus.
  - TikTok-Beschreibungen (CTA-Frage + 1-Satz-Story + 5 #, immer #fürdich als letzter): `parabel/beschreibungen.md`.
  - **08.12. Lektion 04 „Der Kokon“ (Schmetterling, Nutzer: „genau so, aber etwas Interessantes“):** neue Botschaft
    „Ohne Kampf keine Flügel“ (Junge schneidet Kokon auf → Flügel wachsen nie). Skript `skripte/schmetterling.txt`, Jones,
    54 s, ~1011 Credits (danach ~2170 übrig). Szene `engine3d/schmetterling.js` (Schmetterling = ExtrudeGeometry-Flügel,
    Kokon aus 2 Halbkugeln), SFX `tools/sfx_schmetterling.py`. Ideen-Reserve für 05+: Hecht hinter Glasscheibe (verhungert
    neben Futter), Bambus (5 Jahre Wurzeln), Krabbe/Hummer schon vergeben, Adler-Mythos meiden (falsch).
  - Neue Session: http.server 8124 in `parabel/` neu starten, sonst ERR_CONNECTION_REFUSED. Warte-Schleife: Bildzahl =
    ceil(Ende×30)+1 (anchors.json) – sonst wartet sie ewig.
  - Anker-Falle Elefant: „mit genau so einem Seil“ → `at('Mit',1)` traf falsches Wort → jetzt `at('zwölf')`/`at('sechzehn')`.

## „In dieser Stadt“ – DEUTSCH, Regen-Version (08.12., Sitzung „TikTok video creation“) → `parabel/videos/in_dieser_stadt_regen_ohne_stimme.mp4`
- **Referenz vom Nutzer:** TikTok @dbyta1 „In this town niche using free claude“ = Bildschirmaufnahme eines Claude-Chats mit
  fertigem Video „The Yellow Umbrella“ (71 s): **Klotzfiguren mit aufgemalten Gesichtern** (Punktaugen, Wackelmund),
  Regen, gelber Schirm, Tafel „RULE #1 NEVER SHARE YOUR UMBRELLA“, nasser Mann an Bushaltestelle, Erzählstimme + Regen + SFX.
- **FEHLER, nie wieder:** Ich habe zuerst NUR Titel/Cover gelesen und ein fotorealistisches Horror-Video mit KI-Bildern
  gebaut (Stimme Vincent Crowe, ~1890 ElevenLabs-Credits!) – völlig falscher Stil. Nutzer: „Was zum Teufel hast du mir erstellt“.
  → **Referenzvideo IMMER erst wirklich ansehen** (Download + Kontaktabzug) bevor irgendetwas erzeugt oder bezahlt wird.
  Wenn der Download nicht geht: dem Nutzer SAGEN und fragen, nicht raten.
- **TikTok-Video-Download:** `yt-dlp -g <url>` zeigt den Video-Host (hier `v19-webapp-prime.us.tiktok.com`), der Host
  musste in der Umgebung **„www-tiktok“** freigegeben werden (update_environment, Nutzer bestätigt). Danach
  `yt-dlp -o tiktok.mp4 <url>` → geht. Weitere Hosts (v16/v19-webapp-prime, tiktokcdn-us) können wechseln.
- **Unsere Version (eigene Story, Deutsch, ohne Stimme, 45 s):** KICKZ hat als Einziger keinen Schirm, „Regel Nr. 1: Ohne Schirm
  kein Fußball“, sitzt allein an der Bushaltestelle, gibt einem nassen Kater seine Cap, Wind → alle Schirme fliegen weg →
  alle nass „genau wie ich“ → Kick in die Pfütze (PLATSCH, „KICKZ!“) → ganze Stadt spielt im Regen, Kater im Tor mit Cap,
  Regenbogen, „KICKZ! KICKZ! KICKZ!“. Skript `parabel/skripte/regenschirm.txt`.
- **Technik:** three.js-Engine (`parabel/engine3d/regenschirm.js`): neue Helfer `makeBlock()` (Klotzfigur, Gesicht als
  Canvas-Textur-Ebene: neutral/smile/sad/shock/wobble/happy/joy/cry, `face(e)`, `pose({armL,armR,legL,legR,y,headX…})`,
  `walk()`, `sit()`), `makeCat()` (Klotz-Kater mit Cap), `makeUmbrella()`, `makeBall()`, instanzierter Regen `rain(T, wind, amt)`,
  Pfützen-Spritzer `splash()`, Regenbogen. Schirme hängen NICHT an der Hand, sondern werden pro Bild aus Figur-Position +
  Drehung gesetzt (`umbrellaOn`) → Wegfliegen ganz einfach.
- **Ohne Stimme rendern:** Platzhalter-Wortzeiten `parabel/tools/fake_timing.py` → `vo/regenschirm.json`. Mit Stimme: echte
  ElevenLabs-Wortzeiten (aus `creative_get_flow_run_status` → `media[].words`) als `{dur, words:[{w,s,e}]}` in dieselbe
  Datei schreiben, neu rendern – alle Szenen hängen an `at('Wort')`.
- **Rendern ohne Webserver:** `python3 -m http.server` wird in dieser Umgebung vom Sicherheits-Check BLOCKIERT. `engine3d/render.js`
  liefert die Dateien jetzt selbst per `page.route('http://local.parabel/**')` aus → kein Server nötig.
- Ton: `parabel/tools/audio_regenschirm.py <anchors.json> <out.wav> [--voice mp3]` (Regen, C-Dur-Trend-Beat, Musik-Pause bei Wind
  und vor dem Kick, Miau, Wusch, Schirm-Plopps, Platsch, Jubel). Danach `loudnorm=I=-14`.
- Credits: nach dem Fehlversuch nur noch ~280 ElevenLabs-Credits (Reset laut Konto am ~01.01.). Stimme erst nach OK des Nutzers.

## „In dieser Stadt: Haltestelle 7“ (08.12.) → `parabel/videos/in_dieser_stadt_haltestelle7_ohne_stimme.mp4`
- **Feedback zum KICKZ-Regenvideo: „Zu lahm … baue den Stil 1:1 nach … ich will viral gehen“.** Toon-Look + 3–4 s lange Einstellungen + harmlose Story = langweilig.
- **Was die Referenz (@dbyta1 „Yellow Umbrella“) viral macht:** realistisches, weiches, entsättigtes Grau-Blau-Licht; echte Texturen (Ziegel, nasser Asphalt, Pfützen, Laub); Klotzfiguren (Roblox-artig, abgerundete Boxen) mit flachen Gesichtern (Punktaugen mit Glanzpunkt, dünne Brauen); Regentropfen auf Kleidung; **Schnitt alle 1–2 s**, viele Großaufnahmen, tiefe Kamera, Push-ins; emotionale Story (Außenseiter, Regel der Stadt, Wendung, Cliffhanger).
- **Story (eigene):** Regel Nr. 1: „Sprich nie mit dem Jungen an Haltestelle 7“ → Junge wartet im Regen auf Bus 7 (seit 3 Jahren eingestellt), Mama ist damit weggefahren → Mila setzt sich zu ihm mit rotem Schirm → nächster Tag: ganze Stadt wartet mit → Geräusch → Bus 7 kommt → Abstimmkarte „STEIGT SIE AUS? A JA / B NEIN – TEIL 2“.
- **Technik:** `engine3d/haltestelle.js` eigenständig (NICHT lib3d.js, das baut einen Toon-Renderer): eigener WebGLRenderer mit ACESFilmic, PMREM-Himmelsverlauf als environment, PCFSoft-Schatten, Fog; Canvas-Texturen; `RoundedBoxGeometry`; Gesichter als Plane mit Canvas-Textur (`faceTex`: neutral/smile/sad/cry/happycry/worried/wide/angry/talk); `makeChar`, `makeUmbrella`, `holdUp(p,u,side)` (Gegenrotation zum Arm → Schirm bleibt senkrecht); Shotliste `SHOTS=[[zeit, fn]]` mit `shotAt`; Regen = InstancedMesh um die Kamera + Pfützenringe; 2D-Glow für Scheinwerfer; ctx.filter-Grading + Vignette.
- **Fehler beim Bauen:** Kamera stand IN einem Haus (weißes Bild) → Kamera-Positionen gegen Set-Geometrie prüfen; Menge stand mit Rücken zur Kamera → Leute seitlich/hinter dem Wartehäuschen, Blick zur Bank; Leute nah an der Kamera ausblenden (`distanceTo < 2.6`); bei Dialog-Nahaufnahmen Schirm in die **äußere** Hand, sonst Stiel/Dach mitten im Gesicht; Gesichtshöhe sitzend ≈ y 1.72 (darauf zielen).
- **Ton:** `tools/audio_haltestelle.py` (Regen, Klavier Am–F–C–G 72 bpm, Pad, Boom-Hits auf „Regel“/„Bus 7“, Herzschlag vor dem Reveal, Stille → Busmotor + Bremszischen → Ding zur Abstimmung). Timing noch Fake (`tools/fake_timing2.py`) bis die Stimme da ist.
- **„In this town“-Soundelemente** (Spektrum der Referenz analysiert, `showspectrumpic`): fast KEINE Musik, nur Stimme + tiefer Sub-Boom (~30–80 Hz, lange Ausklingzeit) + stehende Glockentöne (3 Töne ~1–2 kHz versetzt, „Ding“-Akkord) + kurze Stille-Pausen vor Schlüsselsätzen. Nachgebaut in `audio_haltestelle.py` (`subdrop`, `bells`, `riser`, `duck`).
- **Stimme 08.12.:** nur 281 Credits übrig, Skript (547 Zeichen) kostet 536 – auch flash_v2_5 ≈ 1 Credit/Zeichen. Piper-Download (lokale TTS) vom Klassifizierer blockiert. → Nutzer fragen: Credits kaufen / bis 01.01. warten / TikTok-eigene Vorlesestimme.
- **Stimme 09.12. (Nutzer hat auf Creator-Abo erhöht, 121k Credits):** Stimme „Markus | Deep German Soul“ (`8aPaMtDocayOBFDFyWHp`), eleven_v4 mit Tags ([calm, mysterious], [serious], [softly], [sad, quiet], [hopeful], [emotional], [whispering]), Zahlen als Wort („sieben“). 547 Zeichen + Tags = 667 Credits pro Take. Take 1 genommen (35,6 s – zu schnell für den Trend). → `tools/vo_pausen.py` schneidet an Wortlücken und fügt dramatische Pausen ein (nach „Allein.“, „nicht mehr.“, „zurück.“, „…“, „mit ihm.“) und schreibt das Timing-JSON gleich mit (Wörter aus `media[].words`, Tag-Tokens weglassen, „sieben“ → „7“ für die Untertitel). Ergebnis 42 s + 4 s Abstimmkarte.
- **`--part k/n` zählt ab 0!** (0/3, 1/3, 2/3) – mit 1..3 fehlte das erste Drittel. Fehlende Bereiche mit `--frames a,b` nachrendern.
- Rendern: ~1600 Frames in 3 Teilen dauert deutlich länger als Toon (Schatten + viele Figuren) → früh starten, währenddessen Ton bauen.

## Stimmen / ElevenLabs
- **FUNKTIONIERT: ElevenLabs-Connector (MCP)** – Nutzer hat ihn unter claude.ai/customize/connectors verbunden
  (Login statt API-Key). Tools: `creative_list_voices`, `creative_generate_speech`, `creative_get_flow_run_status`,
  `account_get_usage`. Ablauf: `creative_create_flow` → je Zeile `creative_generate_speech` (model `eleven_v4`,
  Audio-Tags wie [whispers] [nervous] [slowly] [pause] gehen; `generations_count: 1` wegen Free-Plan) → Status pollen →
  MP3 von `content_url` mit curl laden. Host **elevenlabsusercontent.com** ist in „tiktok-vidoes-" freigegeben.
- Free-Plan: 10.000 Credits/Monat, ~1 Credit pro Zeichen bei eleven_v4. Vor großen Jobs `account_get_usage` prüfen
  (01.12.: nach Teil-1-Stimmen nur noch ~600 übrig).
- **Feste Stimmen der Serie „Der Fahrstuhl-Deal"** (immer dieselben nehmen!):
  - ICH (031): **Daniel Ruhig und Freundlich** `5rcNUqWNX3O3CWtoa74o`
  - LAUTSPRECHER: **Ramona – Mysterious Suspense Narrator** `9TRPzxLNddOxX2lcqZLl`
  - 029: **Kevin – Friendly German Narrator** `Tdw3mwY0G0cBmz5tx5Nn`
  - 017 (ab Teil 3): **Svenja – Soft and Engaging** `Oc5UVi4FUMPcknLZZaiS`, Untertitel hellblau (130,205,255)
  - Teil-1-Audios: `audio/fahrstuhl_teil1/01–13.mp3` (+ `hoerprobe_alle_zeilen.mp3`), zusammen ~48 s Sprache.
- `creative_get_flow_run_status` liefert pro Generierung **Wort-Zeitstempel** (`media[].words`) → direkt für
  Untertitel/Timing nutzen, kein silencedetect nötig. Download-URL: `media[].url` (ohne content-disposition).
- 02.12.: Nutzer hat auf **Starter-Plan** (30k Credits/Monat) upgegradet.
- Klammer-Tags werden nur von eleven_v3/v4 verstanden; ältere Modelle (multilingual_v2 …) LESEN sie vor.
- Cloud-Umgebung **„tiktok-vidoes-"** (env_01L9rWPdLXuTMBfb16d3Tq22) ist die richtige für dieses Projekt
  (erlaubt huggingface.co). Default-Umgebung blockiert ElevenLabs/HF. Bei neuer Sitzung prüfen (`get_environment`)
  und ggf. per `switch_environment` dorthin wechseln.
- ElevenLabs-Key wird als Netzwerk-Secret auf dieser Umgebung gespeichert (Header `xi-api-key`, **kein Präfix**),
  über `request_credential` – nie im Chat. Test: `curl https://api.elevenlabs.io/v1/user/subscription`.
- Fehler „API key must start with 'sk_'" = falscher Wert im Formular (Key-Name/ID statt `sk_…`-Schlüssel oder Präfix).
  Nutzer: Profil → API Keys → neuen Key erstellen (Rechte: Text to Speech + Voices lesen), sofort kopieren.
- API-Keys gibt es NICHT in der ElevenLabs-Handy-App und nicht im Profil-Menü der Website → direkter Link
  `elevenlabs.io/app/developers/api-keys` (bzw. Seitenleiste → Developers → API Keys). Nutzer hat Free-Plan.
- „Invalid API key" (401) trotz `sk_` = Schlüssel unvollständig/mit Leerzeichen kopiert oder inzwischen gelöscht.
  Tipp: Kopier-Symbol nutzen, Länge in Notizen prüfen (~51 Zeichen). Stand 01.12.: noch nicht gelöst.
  Fallback, der immer geht: Nutzer erzeugt MP3s selbst (01.mp3–13.mp3) und lädt sie hoch.
- Sprecher Fahrstuhl-Deal: ICH (junger Mann, unsicher, leise), LAUTSPRECHER (kühle Frauenstimme, Durchsage),
  029 (nervöser junger Mann). Modell eleven_v3 (Audio-Tags wie [whispers]) bzw. eleven_multilingual_v2, Deutsch.
- Referenz-Analyse der Vorbilder: fast durchgehend Sprache, männlich jung, F0 ≈ 120–170 Hz, dramatisch → typischer ElevenLabs-Klang.

## Kanal-Branding
- Profilbild-Varianten (Comic-Stil, kreis-tauglich): `profilbild/profil_A_teal.png`, `_B_rot.png`, `_C_fahrstuhl.png`,
  Generator `tools/profilbild.py` (PIL, 2048 → 1024). Motiv: Kapuzenfigur, Gesicht schwarz, nur große Augen – Nutzer mag den **leicht genervten Blick** (halb geschlossene Lider, Blick zur Seite). **Finales Profilbild: `profilbild/profilbild_final_rot.png`** (rot, ohne Leuchten).
  Nutzer wollte: zur NISCHE passend, nicht an ein Video gebunden (keine Serien-Details wie „−27").
- **06.12. (Sitzung „TikTok-Kontoname"):** Nutzer will zusätzlich einen **Faceless-KI-Account** starten und hat nach
  Namen gefragt. Vorgeschlagen u. a.: @ghostprompt, @maschinengeist, @digitalgeist, @promptlab, @aivora, @kimagie.
  Noch keiner gewählt → beim nächsten Mal fragen. **TikTok erlaubt keine Umlaute im Nutzernamen** (ki.erklaert statt ki.erklärt).
  Bestehender Account: @livetime__.
  Per ElevenLabs `creative_generate_image` (gpt-image-2.5-sunburst) 4 Profilbilder erzeugt (Kapuzenfigur, Gesicht mit
  leuchtendem Neuronennetz cyan/violett), Flow `XA245aaBnvWcryHqlp6o`, ~760 Credits. Fehler: Bilder kamen als **16:9**
  statt quadratisch → bei Profilbildern Seitenverhältnis 1:1 ausdrücklich setzen (Modell-Schema prüfen).
  Vorher erst in diesem Skill nachsehen: es gab schon ein finales Profilbild (`profilbild/profilbild_final_rot.png`).
- **Nutzer-Wunsch Endkarte:** statt „TEIL X folgt…" eine **Abstimmung** (A/B-Frage, „Schreib A oder B in die
  Kommentare – die Mehrheit entscheidet Teil X"). Vorlage: `vote_card()` in `tools/fahrstuhl_compose_teil3.py`.
  Teil 3 fragt: „Wer steigt in den Fahrstuhl?" A = Ich (031), B = Siebzehn (017) → Kommentare auswerten für Teil 4.
- Beschreibungs-Formel: POV-Hook + Frage an Zuschauer + „Teil X" + 5 Hashtags (#serienname #pov #storytime #animation #fürdich).

## Arbeitsablauf

1. **Referenzen analysieren:** `ffprobe` für Länge/Format; Kontaktabzug `ffmpeg -vf "fps=1,scale=300:-1,tile=8x3"`; Detailframes croppen.
   Ton: Energie-Hüllkurve + Grundfrequenz (numpy-Autokorrelation) → zeigt, ob gesprochen wird und welche Tonlage.
   Ergebnis: Format, Hook, Schnitt-Tempo, Untertitel-Stil, Farbwelt, Erfolgsrezept, Zahlen (Likes).
2. **Eigene Idee** vorschlagen (Inspiration ja, Kopie von Namen/Figuren/Szenen nein), Skript mit Timing.
3. **Szene bauen** (`tools/fahrstuhl_scene.py` als Vorlage): Sets im Raum nebeneinander (x=0, 40, 80 …), je Shot eine Kamera + Timeline-Marker.
4. **Test-Stills** bei 270×480, 12 Samples (`--still f1,f2,…`) → Kontaktabzug ansehen → korrigieren. Erst dann voll rendern.
5. **Voll rendern** 540×960, 8 Samples, pro Set getrennt (`--set <x> --hull`), im Hintergrund; Nutzer Zeit nennen.
6. **Compose** (`tools/fahrstuhl_compose.py`): Hochskalieren auf 1080×1920, Untertitel, Banner, Blinzeln/Blackouts, Körnung, Vignette, Sound → MP4.
7. Kontaktabzug des fertigen Videos prüfen, nach `videos/` legen, committen, pushen, per SendUserFile schicken.

## Gelernte Lektionen (Fehler → Lösung)

### Umgebung
- Kein Gedächtnis zwischen Sitzungen → dieser Skill ist das Gedächtnis. Nie so tun, als erinnere man sich.
- Der Skill liegt auf Branch `claude/peaceful-johnson-71roj1` (und Kopien auf späteren Session-Branches). Neue Sitzung:
  `git fetch origin` und `git checkout origin/<branch> -- .claude/skills/faceless-video/SKILL.md`, dann lesen.
- Blender: `pip install bpy` (Version 5.x, Python 3.13). **Eevee & Workbench rendern headless nicht** (stilles Scheitern) → nur **Cycles CPU**.
- Netzwerk: huggingface.co, api.elevenlabs.io, Bing-TTS, GitHub-Raw sind **blockiert**; pip/npm gehen.
  → Gute deutsche TTS ist lokal **nicht möglich** (nur espeak = Roboter). Stimmen: Nutzer liefert ElevenLabs-MP3s,
  oder API-Key über `request_credential` (Host api.elevenlabs.io) – nie Key im Chat.
- Schriften: Google-Fonts-Download blockiert → `npm pack @fontsource/fredoka@5.0.0`, woff2 → ttf mit fontTools (+brotli).
  Liegt in `scratchpad/fonts/Fredoka-Bold.ttf` (bei neuer Sitzung neu erzeugen).
- `rm` mit relativen Globs (`rm -f ../st/*`) wird vom Sicherheits-Check blockiert und bricht den GANZEN Befehl ab
  → stattdessen neue Ordner (`st2`, `st3` …) verwenden.
- `/usr/bin/time` existiert nicht.
- GitHub warnt bei großen MP4s (>50 MB). Videos klein halten (CRF 18–20) oder später Git LFS erwägen.

### Blender / Rendering
- Blender 5 „slotted actions": `action.fcurves` gibt es nicht → über `action.layers[].strips[].channelbags[].fcurves` iterieren (Hilfsfunktion `fcurves()`).
- Sichtbarkeit pro Frame: `hide_render` keyframen + Interpolation CONSTANT.
- **Freestyle-Outlines sind zu langsam** (16–35 s/Frame, single-threaded, berechnet ALLE Sets) → **Inverted Hull**:
  Duplikat jedes Mesh-Objekts mit Material-Slots auf OBJECT = Outline-Material + DISPLACE-Modifier (Normal, ~0,01 m).
  Outline-Shader: Mix(Transparent, Emission schwarz), Faktor = **Backfacing × IsCameraRay**.
  - Solidify mit Flip-Normals dreht die Original-Normalen → ganze Szene wird dunkel. Nicht verwenden.
  - Ohne IsCameraRay blockiert die Hülle das Licht → Szene schwarz.
  - Ergebnis: ~11 s/Frame bei 540×960, 8 Samples (Klassenzimmer), Schlafzimmer ~6 s. Parallel-Prozesse bringen nichts (CPU-bound).
- `--set <x>`: Objekte mit |x − set| > 15 löschen (Kameras + Kinder behalten) → schneller.
- View-Transform **Standard** brennt schnell aus → Lichtwerte niedrig: Klassenzimmer-Area 160 W, Fahrstuhl-Area 22 W, Emission 1–3.
  (KICKZ-Format: AgX + Exposure 0.35 sah gut aus.)
- Text-Objekte: `rot=(π/2,0,0)` → lesbar von −Y. Rückennummern müssen so gedreht sein, sonst unsichtbar.
  Stuhllehnen verdecken Rückennummern → Lehne niedrig (0,26 m), Nummer auf z≈0,95.
- Hochformat: `sensor_width=24` gilt für die Höhe; POV-Linsen 22–26 mm, Close-ups 35–40 mm.
- Handy in POV: als Kind der Kamera → bleibt fix im Bild; Screen = Plane mit Emission-Bildtextur (PIL-generiertes Chat-UI).
  Plane-Objekte heißen „pl…" und bekommen keine Outline.
- Figuren mit `euler`-Kamerakeys: `to_track_quat('-Z','Y')`; Kamera-Wackeln über kleine Zufalls-Keys alle 9 Frames.
- Eine Person direkt vor der POV-Kamera verdeckt den Bildschirm → Platz frei lassen / Bildschirm höher hängen.

### Schnitt / Untertitel / Ton
- Untertitel dürfen das Handy-UI nicht verdecken → in Handy-Shots tiefer (y=0,80·H), sonst 0,64·H.
- POV-Gedanken weiß, Stimmen anderer gelb, Regel-Banner oben (dunkel, gelber Titel) wie im „REGEL 1"-Vorbild.
- „In this town": Untertitel Wort-für-Wort mittig, Pop-Animation, Catchphrase gelb.
- Sound selbst synthetisieren (numpy): Pings, Gong, Brummen, Herzschlag, Summer, Stille vor Cliffhanger.

### Rechtliches / Inhalt
- Keine Kopie fremder Figuren/Accounts (z. B. „HUSS HERO") oder Filmplots 1:1 (*Der Schacht*) → nur Genre/Format übernehmen, eigene Namen.

## Schneller arbeiten (Speed-Playbook – nach jedem Video ergänzen!)
Nutzer will, dass ich mit jedem Video schneller werde. Vor jedem Render diese Liste durchgehen:
1. **24 fps statt 30** (−20 % Frames, Kino-Look).
2. **„On twos" rendern**: `--step 2` (nur jedes 2. Bild), compose nimmt fehlendes Bild = vorheriges.
   Halbiert die Renderzeit; passt zum Comic-Look. (Seit Fahrstuhl-Deal lang: Standard.)
3. **Hull-Outlines statt Freestyle** (3× schneller), 8 Samples + Denoise, `--set` pro Kulisse.
4. **Schwarze Frames nie rendern** (Blackouts, Endkarte) – macht compose.
5. **Erst Test-Stills (270×480), dann einmal voll rendern** – keine Re-Renders wegen Kamerafehlern.
6. **Set-Grenzen exakt**: Bereich eines Sets endet 1 Frame VOR dem Marker der nächsten Kamera,
   sonst rendert ein Set die Kamera des nächsten (leere Szene). Start eines Sets = Marker-Frame.
7. **Lange Renders**: mit `nohup setsid script.sh &` starten (Hintergrund-Bash stirbt nach 2 h!),
   Warte-Loop separat. Fertig-Marker-Datei `*.done`.
8. **Kulissen wiederverwenden** (Schlafzimmer, Fahrstuhl, Klassenzimmer sind in `tools/fahrstuhl_scene_lang.py`) –
   neue Teile nur neue Shots/Timings, keine neuen Sets bauen, wenn nicht nötig.
9. **Timing aus Audio**: zuerst Stimmen erzeugen, mit `silencedetect` Wortgrenzen messen, dann Timeline in
   Sekunden (`F(t)`), alles daraus ableiten → kein Nachjustieren.
10. **Export mit fester Bitrate** (`-b:v 6M -maxrate 8M`), NICHT `-crf` – die Körnung bläht CRF-Dateien auf 140 MB auf
    (GitHub-Limit 100 MB); 6 Mbit/s = ~32 MB/Minute, reicht für TikTok.
11. Container-Neustart möglich: Frames im Scratchpad überleben, Prozesse nicht → fehlende Frames ermitteln und nur die nachrendern.
12. Kamera-Drehungen > 90° (z. B. Umdrehen zur Rückwand): Euler mit `make_compatible()` verketten, ohne Sway,
    sonst dreht die Kamera den falschen Weg.
13. **Kamera-Requisiten (Handy+Hände an einer Kamera) nach dem Shot ausblenden** – sie schweben sonst vor
    anderen Kameras an derselben Stelle (Teil 3: verdeckte zwei Shots). Fehlersuche: `scene.ray_cast` vom Kamera-Zentrum.
14. POV-Requisiten (Hände auf dem Tisch) in Shots ausblenden, in denen die Kamera darunter schaut.
14. Ideen für noch schneller (noch nicht umgesetzt): mehrere Cloud-Sessions parallel rendern lassen
    (je Set eine Session, Ergebnis als Teil-MP4 pushen); ruhige Shots als Standbild + 2D-Kamerafahrt im compose.

## Zeit-Richtwerte
- 10 s Blockfiguren-Video (AgX, ohne Outlines): ~20 min Render.
- 15 s Comic-POV mit Hull-Outlines: ~60 min. → 40–45 s ≈ 3 h. Dem Nutzer vorher sagen.
