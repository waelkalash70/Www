# Remotion-Starter (getestet 09.12.)
Karaoke-Untertitel-Short aus ElevenLabs-Wortzeiten. `public/vo.json` = `{dur, words:[{w,s,e}]}` (wie `parabel/vo/*.json`),
optional Audio nach `public/` legen und `audio: 'datei.wav'` in den defaultProps setzen.
```bash
npm install          # node_modules ist nicht im Repo
npx remotion studio  # Vorschau
npx remotion render src/index.ts Short out/short.mp4 --browser-executable=/opt/pw-browsers/chromium
```
Vor Änderungen Skill `remotion-best-practices` laden.
