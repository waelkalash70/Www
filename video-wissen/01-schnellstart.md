# 01 – Neues Video in 12 Schritten

> Ziel: vom Wunsch des Nutzers zum fertigen MP4 ohne Umwege. Zeiten = reale Erfahrungswerte in dieser Umgebung.

1. **Kontext laden:** `.claude/skills/faceless-video/SKILL.md` (Projekt-Stand + Lektionen) und diese README lesen.
2. **Referenz ansehen** (falls Link): TikTok via `yt-dlp` laden (Host `v19-webapp-prime.us.tiktok.com` ist freigegeben),
   Frames ziehen (`ffmpeg -vf fps=2,scale=270:-1,tile=6x5`), Ton-Spektrum (`showspectrumpic`) → Stil, Schnitttempo, Ton notieren.
   → Siehe [04-viral-regeln.md](04-viral-regeln.md) „Referenz-Analyse“.
3. **Skript** (Deutsch, 12–16 Zeilen, ~40–50 s gesprochen) nach [vorlagen/skript-vorlage.md](vorlagen/skript-vorlage.md):
   Hook-Satz → Regel/Konflikt → Wendung → emotionaler Höhepunkt → Cliffhanger → A/B-Abstimmkarte.
   Speichern unter `parabel/skripte/<name>.txt`. Zahlen, die Anker sein sollen, als Wort schreiben.
4. **Platzhalter-Timing** ohne Stimme: `python3 parabel/tools/fake_timing2.py` (Muster) → `parabel/vo/<name>.json` (`{dur, words:[{w,s,e}]}`).
5. **Pipeline wählen** ([03-workflows.md](03-workflows.md)):
   - A = 3D-Story im realistischen Klotz-Look (three.js) – Standard für „In dieser Stadt“-Storys.
   - B = 2D-Canvas-Cartoon (Tier-Lektionen).
   - C = Remotion (Text/Kinetic-Typo/Captions/Listen-Videos).
6. **Szene bauen:** Vorlage `parabel/engine3d/haltestelle.js` kopieren; Sets, Figuren, Shotliste `SHOTS=[[zeit, fn]]` anpassen.
   Alle Zeiten über `at('Wort', n)` an Wörter hängen.
7. **Test-Stills** (~25 Zeitpunkte, 1 Durchgang ≈ 2–4 min):
   `cd parabel && node engine3d/render.js <name> <dir> 30 --stills 1,2.5,…` → Kontaktbogen bauen und ANSEHEN.
   Typische Fehler: Kamera in Wand/Haus, Schirm/Objekt vor Gesicht, Figuren mit Rücken zur Kamera. 2–3 Runden einplanen.
8. **Vollrender** in 3 Teilen parallel (`--part 0/3`, `1/3`, `2/3` – **zählt ab 0!**), im Hintergrund. ~1500 Frames ≈ 35–45 min.
   Währenddessen Ton bauen.
9. **Ton:** `parabel/tools/audio_haltestelle.py` als Vorlage (Regen, Klavier, Boom, Glocken, Herzschlag, Stille-Pausen) – [06-ton.md](06-ton.md).
10. **Compose + QA:** ffmpeg (Befehl in [02-werkzeuge.md](02-werkzeuge.md)), Kontaktbogen `fps=0.8,tile=8x5` prüfen, Länge prüfen.
11. **Senden ohne Stimme** (SendUserFile), nach `parabel/videos/` kopieren, committen + pushen. Feedback abwarten.
12. **Stimme** nach OK ([05-stimme-elevenlabs.md](05-stimme-elevenlabs.md)): Credits prüfen → generieren → `tools/vo_pausen.py`
    (Pausen + echtes Timing) → neu rendern (gleiche Anker) → mit `--voice` mischen → senden.
    Danach **SKILL.md-Lektionen aktualisieren**, commit + push.
