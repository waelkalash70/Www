# Platzhalter-Wortzeiten (ohne Stimme). Später durch echte ElevenLabs-Wortzeiten ersetzen.
import json, sys
starts = [0.4, 3.5, 5.3, 9.4, 14.0, 17.2, 19.8, 23.0, 26.4, 30.0, 34.3, 36.0, 39.4, 41.0]
lines = [l.strip() for l in open('skripte/regenschirm.txt') if l.strip()]
words = []
for t0, line in zip(starts, lines):
    t = t0
    for w in line.split():
        if w in ('…',): t += 0.35; continue
        d = 0.14 + 0.052 * len(w.strip('.,!:…'))
        if w.startswith('KICKZ'): d = 0.6
        words.append({'w': w, 's': round(t, 3), 'e': round(t + d, 3)})
        t += d + (0.28 if w[-1] in '.!:' else 0.07)
json.dump({'dur': 45.0, 'words': words}, open('vo/regenschirm.json', 'w'), ensure_ascii=False, indent=0)
print(len(words), 'Wörter, letztes Ende', words[-1]['e'])
