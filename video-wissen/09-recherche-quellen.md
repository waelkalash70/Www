# 09 – Web-Recherche „Claude für Reels & TikToks“ (09.12.2026)

**Methode & Einschränkung:** Gesucht wurde nach Erfahrungsberichten (Foren/Communities) vor Marketing. Reddit, Hacker News,
dev.to und viele Blogs sind aus dieser Umgebung **nicht abrufbar** (Suchtool + Proxy gesperrt). Deshalb stützt sich die Bewertung
auf GitHub-Repos (Code = überprüfbar), offizielle Dokus und unsere **eigene Praxis** (6+ produzierte Videos). Werbeaussagen
(Views-/Einkommensversprechen, Gumroad-Kurse, „Survival Guides“) wurden bewusst verworfen.

## Ergebnis in einem Satz
Die Community-Praxis 2026 ist: **Claude schreibt Code statt Pixel** – Remotion (React) oder three.js/Canvas für das Bild,
ffmpeg für Schnitt/Export, ElevenLabs für Stimme mit Wortzeiten, Skills/MCPs als „Bedienungsanleitung“. Genau das ist unser Stack.

## Bewertung der Werkzeuge
| Werkzeug | Art | Bewertung für uns | Status |
|---|---|---|---|
| **Remotion + offizielle Agent Skills** | Framework + Skills | Meistgenannter Weg; Skills verhindern Web-Animations-Muster, die beim Rendern brechen | ✅ installiert + getestet |
| Remotion Claude-Code-Plugin | Plugin | gleiche Skills, Slash-Command `/remotion:remotion-create` | optional |
| three.js (eigene Engine) | Code | Für Story-Videos mit Figuren besser kontrollierbar als Remotion; läuft hier | ✅ Hauptpipeline |
| FFmpeg-MCP-Server (ffmpeg-skill, ffmpeg-mcp-lite, ffmpeg-mcp-studio, MakeMyClip) | MCP | Wrappen ffmpeg; nützlich ohne Shell. Wir haben Shell → unnötig | ❌ bewusst nicht |
| Blender MCP | MCP | Nutzer: Modelle/Basisanimation ok, Kamera & Rigging schwach; braucht lokales Blender | ❌ (lokal möglich) |
| IT Reelsmaker | Plugin | Talking-Head-Rohmaterial → Reel (Schnitt nach Audio, Captions). Nicht unser Format (faceless) | Referenz |
| edit-recreator | Plugin | TikTok-Template-Edits mit eigenen Clips in Remotion nachbauen | Referenz |
| remotion-shorts-skill | Skill | Thema → JSON-Skript → Kinetic-Text-Short, mit Review-Sheet vor Render | Idee übernommen (Starter) |
| claude-shorts-skills (fahniazz) | Skills | 3D-Cartoon-Story-Shorts mit three.js + Remotion – bestätigt unseren Ansatz | Referenz |
| Manim-Skill | Skill | Mathe/Erklärvideos | bei Bedarf |
| YouTube-Clipper-Skill | Skill | lange Videos → Clips (yt-dlp + Untertitel) | bei Bedarf |
| Playwright-MCP `--save-video` | MCP-Flag | Screen-Recording von Websites/Apps | bei Bedarf |
| ElevenLabs | MCP (Connector) | Stimme + Wortzeiten + Bilder; Abo nötig | ✅ aktiv |
| Whisper (lokal) | Modell | Für Captions aus fremdem Audio; Modelle auf HuggingFace gesperrt | ❌ hier |
| n8n-/„AI-Faceless“-SaaS, Kurse | Marketing | unüberprüfbare Versprechen | verworfen |

## Wiederkehrende Praxis-Tipps (mehrere unabhängige Quellen)
- Projekt-Root als Arbeitsordner, Skills dort installieren; Studio-Vorschau nutzen, bevor gerendert wird.
- **Review vor Render** (Skript/JSON prüfen lassen) spart teure Renders → bei uns: Stills-Kontaktbogen.
- ffmpeg braucht libass für eingebrannte Untertitel; Export mit `-movflags faststart`.
- Hook in 3 s, keine Intros, On-Screen-Text, Completion-Rate in Analytics prüfen (Zahlen aus Blogs = Faustregeln).
- Remotion-Lizenz: gratis für ≤ 3 Personen, auch kommerziell und automatisiert.

## Quellen
- Remotion Agent Skills (offiziell): https://www.remotion.dev/docs/ai/skills · https://www.remotion.dev/docs/agents/skills
- Remotion Lizenz-FAQ: https://www.remotion.dev/docs/license/faq · Preise: https://www.remotion.dev/docs/license/pricing
- Tella-Anleitung Remotion + Claude Code: https://www.tella.com/blog/how-to-use-remotion-agent-skills-with-claude-code
- Claude-Code-Video-Toolkit (Verzeichnis, gelesen): https://github.com/wilwaldon/Claude-Code-Video-Toolkit
- awesome-claude-video-skills (180 Repos): https://github.com/zhuyansen/awesome-claude-video-skills
- IT Reelsmaker: https://github.com/itpartypattaya/reels-montage
- edit-recreator: https://github.com/Ahsuu27488/edit-recreator
- remotion-shorts-skill: https://github.com/social-media-skills/remotion-shorts-skill
- claude-shorts-skills: https://github.com/fahniazz/claude-shorts-skills
- FFmpeg-MCPs: https://github.com/kajisho5/ffmpeg-skill · https://github.com/kevinwatt/ffmpeg-mcp-lite · https://github.com/MakeMyClip/editor · https://github.com/beambuilder/ffmpeg-mcp-server
- Blender MCP: https://github.com/ahujasid/blender-mcp · Praxisbericht: https://www.mindstudio.ai/blog/claude-blender-mcp-real-world-performance
- TikTok-Algorithmus 2026: https://sproutsocial.com/insights/tiktok-algorithm/ · https://blog.hootsuite.com/tiktok-algorithm/ · https://www.conbersa.ai/learn/best-tiktok-hooks
- Erfahrungsbericht (nicht abrufbar, nur Snippet): https://makeuseof.com/my-new-video-editor-is-claude-code-and-i-barely-touch-the-timeline
