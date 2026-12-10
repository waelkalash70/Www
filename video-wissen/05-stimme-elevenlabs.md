# 05 – Stimme mit ElevenLabs (MCP-Connector)

## Konto
- Abo: **Creator** seit 09.12. (121.281 Credits/Monat). Vorher Starter (30k). Immer zuerst `account_get_usage` prüfen.
- Kosten real: eleven_v4 ≈ 1 Credit/Zeichen **inkl. Tags** (547 Zeichen + Tags = 667/Take). flash_v2_5 kaum billiger (~1/Zeichen).
  `generations_count` Standard 2 → doppelte Kosten; bei knappem Budget 1. Vorher `estimate_only: true`.

## Bewährte Stimmen (Deutsch)
| voice_id | Name | Einsatz |
|---|---|---|
| `8aPaMtDocayOBFDFyWHp` | Markus – Deep German Soul | ⭐ Erzähler „In dieser Stadt“, dramatisch (09.12. ✔) |
| `W5mJScGBq6JkrevfuatM` | Tom – Deep German Narrator | Alternative, Trailer-Ton |
| `UWIS1FSyElVr3TaO2JYD` | Viktor – Thriller | spannend/düster |
| `s5Ck9ZGHGnX8GsAkilrd` | Manuel – warm (leicht österr.) | ruhig/emotional |
| „Daniel“ | (frühere Videos, POV-Serie) | ID im SKILL.md / via `creative_list_voices` suchen |
| `N6qqKFFNwjlxdW6BXD71` | Lola – Young Anime & Cartoon | süße, quirlige Figur (Lotte, Weihnachtsmarkt ✔) |
| `zSZt1oqqaKBGI3MI8LHm` | Leto Ulbricht – Berliner Trickster | freche Rivalin/Zicke (Zoe ✔) |
| `vujmH9tq6pZjqeIxJFfO` | Jones – Dark Romance | schmieriger Flirt-Typ (Bruno ✔) |
| `ucRSf046SQyHREQLH4JR` | Kermin – Quirky, Froggy | schüchtern/stotternd, Comedy (Wolle ✔) |
| `hiRIE2rUsBxDiYaYgOk2` | Andy – High Pitch | Reserve: aufgeregte Cartoon-Figur |
| `gsyjHDIEpn9vn4nglhM6` | Nicholas – Jolly Christmas | Weihnachtsmann-Figur (noch ungetestet) |
Voice-IDs nur aus `creative_list_voices` oder vom Nutzer, nie erfinden.
**Stimmsuche:** Freitext wie „sassy flirty“ findet oft 0 Treffer → lieber `languages=['de']` + `gender` + `age:'young'`
oder `use_cases:['characters_animation']` **ohne** `search` und die Beschreibungen lesen.

## Prompt-Rezept (eleven_v4)
- Audio-Tags vor Satzgruppen: `[calm, mysterious]`, `[serious]`, `[softly]`, `[sad, quiet]`, `[determined]`, `[gently]`,
  `[hopeful]`, `[emotional]`, `[whispering]`.
- Zahlen ausschreiben („sieben“), Dialog in „…“, Spannungspausen mit „…“.
- Ergebnis ist meist **zu schnell** (35 s für 547 Zeichen) → Pausen nachträglich einbauen (unten).

## Ablauf
1. `creative_generate_speech` (model `eleven_v4`, voice_id, prompt) → `flow_id`, `session_ids`.
2. `creative_get_flow_run_status` pollen bis `all_completed` → `media[].url` (mp3) + `media[].words` (Wortzeiten!).
3. MP3 per `curl` laden (elevenlabsusercontent.com geht).
4. Wörter in `woerter.txt` (`wort start ende`, ohne `[tags]`, „sieben“→„7“ für Untertitel).
5. `python3 parabel/tools/vo_pausen.py take.mp3 woerter.txt parabel/vo/<name>.wav parabel/vo/<name>.json 0.6`
   – Pausen-Tabelle `PAUSE` im Skript anpassen (nach „Allein.“ 0.6 s, nach Enthüllung 0.7–0.8 s, nach „…“ 0.45 s).
6. Neu rendern, Ton mit `--voice` mischen (Hintergrund ×0.45, Stimme ×1.6, dann loudnorm).
Nie einen Generierungs-Call zum „Retry“ wiederholen (kostet erneut).

## Dialog mit mehreren Figuren (Weihnachtsmarkt, 10.12.)
- Pro Figur **ein** Take mit allen ihren Zeilen (`generations_count: 1`, eigener Tag pro Zeile, z. B. `[sassy, annoyed]`,
  `[nervous giggle]`, `[shy, nervous stammering]`), alles auf **einen** Flow (`creative_create_flow`). 5 Takes ≈ 400 Credits.
- Wörter je Take als `<take>.txt` (`wort start ende`, Tags als `[tag] s e`) speichern, dann
  `python3 parabel/tools/vo_dialog.py <ordner> spec.txt vo/<name>.wav vo/<name>.json`
  (spec-Zeile: `SPRECHER take ersterWortIndex letzterWortIndex`, Index ohne Tags/„…“). Das Skript schneidet in
  Skript-Reihenfolge, gleicht die Lautstärke der Sprecher an, fügt Pausen ein (`PAUSE`-Tabelle) und schreibt `sp` pro Wort.
- Segment-Start nimmt bis 0,7 s vor dem ersten Wort mit → Kichern/Seufzer aus den Tags bleiben drin.
- Wörter müssen exakt wie im Platzhalter-Timing heißen, dann bleiben alle `at()`-Anker gültig (Prüfung: Wortlisten vergleichen).
