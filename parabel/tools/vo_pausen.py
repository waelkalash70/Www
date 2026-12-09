# Fügt dramatische Pausen in eine ElevenLabs-Stimme ein und schreibt Timing-JSON
# python3 tools/vo_pausen.py <take.mp3> <wörter.txt (wort start ende)> <out.wav> <out.json> [lead]
import sys, json, subprocess, numpy as np, wave
src, wl, ow, oj = sys.argv[1:5]; LEAD = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
SR = 44100
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
v = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
W = [(l.split()[0], float(l.split()[1]), float(l.split()[2])) for l in open(wl, encoding='utf-8') if l.strip()]
# Pause NACH diesen Wörtern (Index des Vorkommens egal: erstes passendes ab Position)
PAUSE = {'Regel.': 0.35, '7.': 0.45, 'Allein.': 0.6, 'vorbei.': 0.35, 'Regeln.': 0.2, 'ihn.': 0.3, 'du?“': 0.25, 'mehr.': 0.7,
         'zurück.“': 0.8, 'wieder.': 0.25, '…': 0.45, 'allein.': 0.3, 'ihm.': 0.7, 'Geräusch.': 0.0}
out = [np.zeros(int(LEAD * SR))]; words = []; shift = LEAD; pos = 0.0
for i, (w, s, e) in enumerate(W):
    words.append({'w': w, 's': round(s + shift, 3), 'e': round(e + shift, 3)})
    p = PAUSE.get(w, 0)
    if p and i + 1 < len(W):
        cut = (e + W[i + 1][1]) / 2; a, b = int(pos * SR), int(cut * SR)
        seg = v[a:b].copy(); f = int(0.015 * SR); seg[-f:] *= np.linspace(1, 0, f)
        out.append(seg); out.append(np.zeros(int(p * SR))); pos = cut; shift += p
out.append(v[int(pos * SR):])
y = np.concatenate(out); dur = len(y) / SR
with wave.open(ow, 'wb') as f_:
    f_.setnchannels(1); f_.setsampwidth(2); f_.setframerate(SR); f_.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump({'dur': round(dur + 4.0, 2), 'words': words}, open(oj, 'w', encoding='utf-8'), ensure_ascii=False)
print('ok', round(dur, 2), words[-1])
