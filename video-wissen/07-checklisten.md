# 07 – Checklisten

## Vor dem Vollrender (Stills-Kontaktbogen)
- [ ] Erstes Bild = Hook (kein leeres/weißes Bild, Kamera nicht in Geometrie).
- [ ] Jede Einstellung: Gesichter sichtbar, nichts davor (Schirm, Stiel, Personen, Hände).
- [ ] Menge/Leute schauen zur Kamera oder ins Geschehen (keine Rücken-Wand).
- [ ] Texte (Tafel, Schild, Karte) vollständig lesbar, nicht abgeschnitten.
- [ ] Schnitt alle 1–2 s; kein Shot > 3 s außer Abstimmkarte.
- [ ] Untertitel nicht über Gesichtern (y ≈ 1430 von 1920).
- [ ] `window.t.end` gesetzt, Abstimmkarte ≥ 3 s.

## Vor dem Senden
- [ ] Frame-Anzahl = `ceil(end*30)` (bei `--part` alle Teile vorhanden?).
- [ ] Dauer per ffprobe, Kontaktbogen angesehen.
- [ ] Ton: Spektrum geprüft, Stimme verständlich (Hintergrund ducked), Ende ausgeblendet.
- [ ] Export 6 Mbit/s, loudnorm, faststart.
- [ ] Nach `parabel/videos/` kopiert, committed, gepusht.
- [ ] SKILL.md: Projekt-Stand + Lektionen aktualisiert.
- [ ] Antwort an Nutzer: Deutsch, was neu ist, was offen ist (Stimme? Credits?), konkrete Frage für Feedback.
