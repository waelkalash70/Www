# Baut aus mehreren ElevenLabs-Takes (eine Datei pro Sprecher) eine Dialog-Spur + Timing-JSON mit Sprecher (sp).
# python3 tools/vo_dialog.py <ordner> <spec.txt> <out.wav> <out.json>
#   Im Ordner je Take: <take>.mp3 + <take>.txt (Zeilen "wort start ende", Audio-Tags als "[tag] s e", "…" erlaubt)
#   spec.txt: optional Zeilen "PAUSE wort sek" (ersetzen die Standard-Tabelle), dann Zeilen "SPRECHER take erstesWort letztesWort" (Index der echten Wörter ab 0, ohne Tags/…), in Szenen-Reihenfolge
# Pausen: GAP zwischen Zeilen (+ SPK_GAP bei Sprecherwechsel), PAUSE[wort] innerhalb/nach Zeilen.
import sys, json, subprocess, wave, numpy as np
d, spec, ow, oj = sys.argv[1:5]
SR = 44100; LEAD = 0.5; GAP = 0.3; SPK_GAP = 0.15; TAIL = 4.5
PAUSE = {'Regel.': 0.35, 'gegessen.': 0.55, 'Neues.': 0.25, 'Ofen.': 0.1, 'Bruno.': 0.3,
         'Mitternacht.': 0.9, 'Mistelzweig.': 0.2, 'Teig.': 0.15}

def load(take):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{d}/{take}.mp3', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    toks = [(l.split()[0], float(l.split()[1]), float(l.split()[2])) for l in open(f'{d}/{take}.txt', encoding='utf-8') if l.strip()]
    return a, toks

SPEC = [l.split() for l in open(spec, encoding='utf-8') if l.strip() and not l.startswith('#')]
if any(l[0] == 'PAUSE' for l in SPEC): PAUSE = {l[1]: float(l[2]) for l in SPEC if l[0] == 'PAUSE'}
cache = {}
out = [np.zeros(int(LEAD * SR))]; t = LEAD; words = []; prev_sp = None
for line in SPEC:
    if line[0] == 'PAUSE': continue
    sp, take, i0, i1 = line; i0, i1 = int(i0), int(i1)
    if take not in cache: cache[take] = load(take)
    a, toks = cache[take]
    real = [k for k, tk in enumerate(toks) if not tk[0].startswith('[') and tk[0] != '…']
    k0, k1 = real[i0], real[i1]
    # Start: Ende des letzten echten Wortes davor (so bleiben Seufzer/Kichern aus Tags drin), max 0.7 s vorher
    prev_real = [k for k in real if k < k0]
    st = max(toks[prev_real[-1]][2] + 0.03 if prev_real else 0.0, toks[k0][1] - 0.7)
    nxt = [tk[1] for tk in toks[k1 + 1:]]
    en = min(toks[k1][2] + 0.25, nxt[0] - 0.01 if nxt else len(a) / SR)
    # innerhalb der Zeile an PAUSE-Wörtern aufteilen
    cuts = [st]; extra = []
    for k in range(k0, k1):
        if toks[k][0] in PAUSE:
            nk = next(j for j in range(k + 1, len(toks)) if not toks[j][0].startswith('['))
            c = (toks[k][2] + toks[nk][1]) / 2 if toks[nk][1] - toks[k][2] < 0.3 else toks[k][2] + 0.15
            cuts.append(c); extra.append(PAUSE[toks[k][0]])
    cuts.append(en)
    seg_rms = np.sqrt(np.mean(a[int(st * SR):int(en * SR)] ** 2)) + 1e-9
    gain = min(3.0, 0.09 / seg_rms)          # Lautstärke der Sprecher angleichen
    if prev_sp is not None:
        g = GAP + (SPK_GAP if sp != prev_sp else 0)
        out.append(np.zeros(int(g * SR))); t += g
    shift = []  # (ab Zeit im Take, Offset in Spur)
    for j in range(len(cuts) - 1):
        piece = a[int(cuts[j] * SR):int(cuts[j + 1] * SR)].copy() * gain
        f = int(0.012 * SR); piece[:f] *= np.linspace(0, 1, f); piece[-f:] *= np.linspace(1, 0, f)
        shift.append((cuts[j], t - cuts[j]))
        out.append(piece); t += len(piece) / SR
        if j < len(extra): out.append(np.zeros(int(extra[j] * SR))); t += extra[j]
    for k in real[i0:i1 + 1]:
        w, s, e = toks[k]
        off = [o for c, o in shift if s >= c - 1e-6][-1]
        words.append({'w': w, 's': round(s + off, 3), 'e': round(e + off, 3), 'sp': sp})
    prev_sp = sp
y = np.concatenate(out); y = y / max(1e-9, np.abs(y).max()) * 0.95
with wave.open(ow, 'wb') as f_:
    f_.setnchannels(1); f_.setsampwidth(2); f_.setframerate(SR); f_.writeframes((y * 32767).astype(np.int16).tobytes())
json.dump({'dur': round(len(y) / SR + TAIL, 2), 'words': words}, open(oj, 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', round(len(y) / SR, 2), len(words), words[-1])
