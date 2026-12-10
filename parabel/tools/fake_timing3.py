# Platzhalter-Wortzeiten aus Skript mit Sprecher-Präfix (SPRECHER|Text)
# python3 tools/fake_timing3.py skripte/<name>.txt vo/<name>.json
import json, sys
src, out = sys.argv[1:3]
words = []; t = 0.4; prev_sp = None
for line in open(src, encoding='utf-8'):
    if not line.strip(): continue
    sp, txt = line.strip().split('|', 1)
    if prev_sp and sp != prev_sp: t += 0.2          # Sprecherwechsel
    for w in txt.split():
        if w == '…': t += 0.4; continue
        d = 0.12 + 0.05 * len(w.strip('.,!:…„“?'))
        words.append({'w': w, 's': round(t, 3), 'e': round(t + d, 3), 'sp': sp})
        t += d + (0.3 if w[-1] in '.!:?“' else 0.05)
    t += 0.25; prev_sp = sp
json.dump({'dur': round(t + 4.5, 2), 'words': words}, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(words), 'Wörter, Ende', words[-1]['e'])
