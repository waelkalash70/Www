# Platzhalter-Wortzeiten (ohne Stimme) für haltestelle
import json
starts = [0.3, 2.5, 6.4, 9.9, 12.4, 14.9, 16.9, 18.3, 19.7, 22.7, 25.0, 27.6, 30.0, 32.9, 35.4]
lines = [l.strip() for l in open('skripte/haltestelle.txt') if l.strip()]
words = []
t = 0.3
for line in lines:
    for w in line.split():
        if w == '…': t += 0.35; continue
        d = 0.13 + 0.05 * len(w.strip('.,!:…„“?'))
        words.append({'w': w, 's': round(t, 3), 'e': round(t + d, 3)})
        t += d + (0.3 if w[-1] in '.!:?“' else 0.06)
    t += 0.25
json.dump({'dur': 53.5, 'words': words}, open('vo/haltestelle.json', 'w'), ensure_ascii=False, indent=0)
ends = {}
for t0, line in zip(starts, lines): pass
prev = None
for w in words:
    if prev and w['s'] < prev['e'] + 0.05: print('ÜBERLAPPUNG', prev['w'], w['w'], prev['e'], w['s'])
    prev = w
print(len(words), 'Wörter, Ende', words[-1]['e'])
