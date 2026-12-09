# 02 – Werkzeuge (installiert, getestet, Befehle)

## In dieser Cloud-Umgebung vorhanden ✅
| Werkzeug | Status | Zweck |
|---|---|---|
| Node 22 + `three` (in `parabel/node_modules`) | ✅ getestet | 3D-Szenen (Pipeline A) |
| Playwright + Chromium (`/opt/pw-browsers/chromium`) | ✅ vorinstalliert, NIE neu installieren | Offscreen-Rendering (three.js, Canvas, Remotion) |
| ffmpeg | ✅ | Compose, Export, Kontaktbögen, Spektrum, loudnorm |
| Python 3.13 + numpy | ✅ | Ton-Synthese (`parabel/tools/audio_*.py`), Timing |
| yt-dlp | ✅ | Referenzvideos laden (TikTok-CDN-Host freigegeben) |
| **Remotion 4** (`video-wissen/remotion-starter`) | ✅ installiert + Testrender ok (09.12.) | Pipeline C (Text, Captions, Motion-Graphics) |
| **Remotion Agent Skills** (`.claude/skills/remotion-*`) | ✅ installiert via `npx skills add remotion-dev/skills --agent claude-code -y` | Claude schreibt korrekten Remotion-Code |
| ElevenLabs MCP (Connector) | ✅ Creator-Abo (121k Credits/Monat, Reset ~Anfang Jan.) | Stimme mit Wortzeiten, Bilder, Sound |
| `uvx` | ✅ | für optionale MCP-Server |

## Nicht verfügbar / blockiert ❌
| Was | Warum | Alternative |
|---|---|---|
| Lokale TTS (Piper „Thorsten“ von GitHub) | Download vom Auto-Klassifizierer blockiert | ElevenLabs |
| huggingface.co (Whisper-/TTS-Modelle) | Netzwerk-Proxy 403 | ElevenLabs liefert Wortzeiten mit; Remotion-Captions-Skill braucht Whisper → nur mit Host-Freigabe |
| `python3 -m http.server`, `setsid nohup` | Klassifizierer („Undermining Oversight“) | `render.js` bedient Dateien per Playwright-`route` |
| Blender | nicht installiert; alter Blender-Workflow im SKILL.md | three.js-Pipeline (schneller, läuft hier) |
| reddit.com, news.ycombinator.com, hn.algolia, dev.to, viele Blogs | Suchtool/Proxy gesperrt | GitHub-READMEs, offizielle Docs |

## Kernbefehle
```bash
# Pipeline A/B: Stills zum Prüfen
cd parabel && node engine3d/render.js <szene> <outdir> 30 --stills 1,2.5,4
# Vollrender (3 Teile parallel, ab 0 zählen!) – im Hintergrund starten
for k in 0 1 2; do node engine3d/render.js <szene> <outdir> 30 --part $k/3 > <outdir>/log$k.txt 2>&1 & done; wait
# fehlende Frames nachrendern
node engine3d/render.js <szene> <outdir> 30 --frames 0,534
# Ton (mit/ohne Stimme)
python3 tools/audio_haltestelle.py <outdir>/anchors.json ton.wav [--voice vo/<name>.wav]
# Compose (Standard-Export)
ffmpeg -framerate 30 -i <outdir>/f%05d.jpg -i ton.wav -af loudnorm=I=-14:TP=-1.5 -c:v libx264 -b:v 6M -maxrate 8M -bufsize 12M \
  -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart videos/<name>.mp4
# Nur Ton austauschen (Video kopieren)
ffmpeg -i video.mp4 -i neu.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k -shortest out.mp4
# QA-Kontaktbogen
ffmpeg -i video.mp4 -vf "fps=0.8,scale=216:384,tile=8x5" -frames:v 1 cs.jpg
# Referenz laden + analysieren
yt-dlp -o ref.mp4 <tiktok-link>
ffmpeg -i ref.mp4 -vf "fps=2,scale=270:-1,tile=6x5" -frames:v 1 frames.jpg
ffmpeg -i ref.mp4 -lavfi "showspectrumpic=s=1600x600:legend=1:fscale=log" spec.png
ffmpeg -i ref.mp4 -af silencedetect=n=-40dB:d=0.3 -f null -   # Pausen finden
# Remotion (Pipeline C)
cd video-wissen/remotion-starter && npx remotion render src/index.ts Short out/short.mp4 --browser-executable=/opt/pw-browsers/chromium
```

## Optional (recherchiert, NICHT installiert – erst prüfen/Nutzer fragen)
- **Offizielles Remotion-Plugin:** `claude plugin marketplace add remotion-dev/claude-code-plugin` → `claude plugin install remotion@remotion` (Skills haben wir schon).
- **FFmpeg-MCP-Server** (kajisho5/ffmpeg-skill, ffmpeg-mcp-lite, ffmpeg-mcp-studio): bieten Schnitt/Reframe/Captions als Tools. Für uns unnötig – ffmpeg direkt per Bash ist flexibler. Fremdcode vor Installation lesen.
- **Blender MCP** (`claude mcp add blender uvx blender-mcp`): braucht laufendes Blender mit Add-on (lokaler Rechner). Nutzerberichte: Objekte/einfache Animation ok, Kamerafahrten + Rigging schwach.
- **Manim-Skill** (Erklärvideos/Mathe), **YouTube-Clipper-Skill** (lange Videos → Clips), **IT Reelsmaker** (Talking-Head-Schnitt, Remotion), **edit-recreator** (TikTok-Template-Edits in Remotion nachbauen).
- **Playwright-MCP mit `--save-video`** für Screen-Recordings (App-/Website-Demos).
