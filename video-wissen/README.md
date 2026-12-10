# 🎬 Video-Wissen – Wissensdatenbank für Reels & TikToks mit Claude

**Zweck:** Alles, was Claude braucht, um ein Kurzvideo (9:16, TikTok/Reels/Shorts) für diesen Kanal zu bauen –
ohne neu zu recherchieren. Stand: 09.12.2026. Sprache des Nutzers: **Deutsch**, locker, klar.

## Start hier (Lesereihenfolge)
| Datei | Inhalt | Wann lesen |
|---|---|---|
| [01-schnellstart.md](01-schnellstart.md) | Neues Video in 12 Schritten (der Standard-Ablauf) | **immer zuerst** |
| [02-werkzeuge.md](02-werkzeuge.md) | Was installiert ist, Befehle, was hier geht / nicht geht | vor dem Bauen |
| [03-workflows.md](03-workflows.md) | 3 Pipelines: 3D-Story (three.js), 2D-Canvas, Remotion-Text/Captions | beim Bauen |
| [04-viral-regeln.md](04-viral-regeln.md) | Hook, Retention, Formate, „In this town“-Analyse, Abstimmkarte | beim Skript |
| [05-stimme-elevenlabs.md](05-stimme-elevenlabs.md) | Stimmen, Modelle, Kosten, Tags, Wortzeiten, Pausen | bei der Stimme |
| [06-ton.md](06-ton.md) | Sounddesign (Regen, Boom, Glocken, Herzschlag, Musik), Mischung, Export | beim Ton |
| [07-checklisten.md](07-checklisten.md) | QA vor dem Rendern / vor dem Senden | vor jedem Senden |
| [08-umgebung-grenzen.md](08-umgebung-grenzen.md) | Cloud-Umgebung: gesperrte Hosts, Blockaden, Render-Zeiten | wenn etwas klemmt |
| [09-recherche-quellen.md](09-recherche-quellen.md) | Web-Recherche 09.12.: Tools, Skills, MCPs, Bewertung + Quellen | bei Tool-Fragen |
| [10-trends-aktuell.md](10-trends-aktuell.md) | Trend-Radar mit Datum (was gerade viral geht) | **vor jeder Themenwahl** |
| [vorlagen/](vorlagen/) | Skript-, Shotlisten- und Feedback-Vorlagen | beim Planen |
| [remotion-starter/](remotion-starter/) | Getestetes Remotion-Projekt (Wort-Untertitel aus ElevenLabs-JSON) | Pipeline C |

## Verwandte Orte im Repo
- **Projekt-Gedächtnis / Lektionen:** `.claude/skills/faceless-video/SKILL.md` (Projekt-Stand, Serien, Nutzer-Vorlieben, Fehlerliste) – **nach jedem Video aktualisieren**.
- **Produktions-Code:** `parabel/` (engine = 2D-Canvas, engine3d = three.js 3D, tools = Ton/Timing, vo = Stimmen+Wortzeiten, skripte, videos).
- **Installierte Remotion-Skills:** `.claude/skills/remotion-*` (offiziell von remotion-dev, Router: `remotion-best-practices`).

## Die 5 wichtigsten Regeln (aus echten Fehlern)
1. **Referenzvideo IMMER erst wirklich ansehen** (Frames + Ton-Spektrum), nie aus dem Titel raten.
2. **Stil der Referenz treffen, Story selbst erfinden** (keine Kopie von Figuren/Plot/Namen).
3. **Schnell & emotional:** Schnitt alle 1–2 s, Großaufnahmen, Hook in den ersten 2 s, Cliffhanger + A/B-Abstimmung am Ende.
4. **Erst ohne Stimme zeigen**, nach OK Stimme machen (Credits!), dann Bild auf echte Wortzeiten neu legen.
5. **Export:** `-b:v 6M -maxrate 8M -bufsize 12M`, `loudnorm=I=-14:TP=-1.5`, 1080×1920, 30 fps – nie CRF mit Korn.
