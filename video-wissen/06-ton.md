# 06 – Sounddesign

Alles synthetisch mit numpy (keine Lizenzprobleme). Vorlage: `parabel/tools/audio_haltestelle.py`. Weitere: `audio_regenschirm.py`
(fröhlicher Trend-Beat C-Dur 104 bpm), `audio.py`, `sfx_schmetterling.py`.

| Element | Funktion im Skript | Einsatz |
|---|---|---|
| Regenbett | Rauschen, gefiltert + Tropfen | gedämpft in Innenräumen |
| Klavier Am–F–C–G, 72 bpm + Pad | `piano()`, `pad()` | traurig; ab Wendung „hope“ voller |
| Sub-Boom | `subdrop()`, `boom()` | Hook, „Regel Nummer eins“, Enthüllung, Reveal |
| Glocken-Akkord | `bells(notes, gap)` | gleiche Stellen wie Boom („In this town“-Signatur) |
| Riser | `riser(dur)` | 1–1,5 s vor Boom |
| Stille-Pause | `duck(t0,t1)` | 0,4–0,5 s vor Schlüsselsätzen |
| Herzschlag | `heart()` | vor Reveal / Cliffhanger |
| Schritte, Schirm auf, Bus-Motor, Bremszischen, Ding | `steps`, `umb_open`, `engine`, `hiss`, `ding` | Story-Details, Ding = Abstimmkarte |
Mischung: Bett+Musik ~0.55, mit Stimme alles ×0.45, Stimme ×1.6; Ende 0,5 s ausblenden; Peak 0.89; im Compose `loudnorm=I=-14:TP=-1.5`.
Prüfen ohne Hören: Spektrum-Bild (`showspectrumpic`) – Booms unten gelb, Glocken als waagerechte Striche, Pausen als dunkle Spalten.
