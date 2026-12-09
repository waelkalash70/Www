# 08 – Cloud-Umgebung & Grenzen

- **Umgebung:** „www-tiktok“ (personal). Erlaubt zusätzlich: `v19-webapp-prime.us.tiktok.com` (TikTok-Videos via yt-dlp).
  Paket-Registries (npm, PyPI) erlaubt; GitHub-Releases erreichbar; huggingface.co, reddit.com, HN, viele Blogs gesperrt.
  Neue Hosts: nur über `update_environment` mit Zustimmung des Nutzers.
- **Auto-Klassifizierer verweigert:** lokale Webserver (`http.server`), `setsid/nohup`-Detach, Download+Installation von Fremd-TTS.
  Nicht umgehen – Alternative nutzen oder Nutzer fragen.
- **Hintergrund-Jobs:** `run_in_background` für Renders; Benachrichtigung kommt automatisch, nicht pollen.
- **Render-Zeiten (real):** three.js realistisch ~1500–1600 Frames ≈ 35–45 min (3 Teile parallel); Toon ~1350 Frames ≈ 10 min;
  Stills ~25 Bilder ≈ 2–4 min; Remotion Text-Short 8 s ≈ 30 s.
- **Platz:** Frames als JPG im Scratchpad (`/tmp/claude-0/s/.../scratchpad`), nicht im Repo. Nur fertige MP4 + Code committen.
- **Git:** Branch `claude/vibrant-gates-ol0rir`, Commit-Trailer laut System; nach jeder Aufgabe pushen (Stop-Hook mahnt sonst).
