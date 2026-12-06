import json, wave, numpy as np
TXT = {1:('Bruder, gleich elf. Warntag. Wetten, die Sirene geht wieder nicht?','M'),2:('Alter… alle Handys gleichzeitig.','A'),
3:('„Gesucht wird… Ali Hamdan. Sechzehn Jahre.“ …Was?!','A'),4:('Zeig her! …Bei mir steht nur Probewarnung.','M'),
5:('Bei mir steht mein Name, Bruder. Mein voller Name.','A'),6:('Bruder… lies vor.','M'),7:('„Die Warnung ging nur an dein Handy. Schau niemanden an.“','A'),
8:('Ali… die Frau da guckt dich an.','M'),9:('Guck nicht hin. Einfach weiterlaufen.','A'),10:('Lies vor.','M'),
11:('„Der Mann an der Bushaltestelle hat dein Foto. Dreh dich nicht um.“','A'),12:('Grauer Mantel… Er steht auf. Bruder, er kommt rüber!','M'),
13:('Ali? Ali Hamdan? Warte mal kurz!','X'),14:('LAUF!','M'),15:('Ali? Wo bist du? Hier stehen zwei Männer vor der Tür. Die fragen nach dir!','P'),
16:('Mama, wer sind die?','A'),17:('Die sagen, sie sind von der Stadt… Ali, die haben ein Foto von dir—','P'),18:('Mama? MAMA!','A'),
19:('„Die Männer bei Mama sind nicht von der Stadt. Geh in die U-Bahn. Jetzt.“','A'),20:('Da vorne, U-Bahn! Komm!','M'),
21:('Bruder… jetzt steht’s bei mir auch. Dein Foto. Bei allen.','M'),22:('Das ist er! Der Junge da!','W'),
23:('Ali. Bleib ruhig. Ich bin Polizist.','X'),24:('„Er ist Polizist. Genau deshalb: Geh nicht mit ihm.“','A'),
25:('Bruder, was hast du gemacht?!','M'),26:('Nichts! Ich schwör, nichts!','A'),27:('Dein Vater hat uns geschickt, Ali.','X'),
28:('Mein Vater ist seit drei Jahren weg.','A'),29:('Er ist zurück. Und er hat diese Warnung geschrieben.','X'),30:('Bruder… lies vor.','M'),
31:('„Ali. Ich bin’s… Papa.“','A')}
def rd(n):
    w = wave.open('vo/%02d.wav' % n); return np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0
AUD = {n: rd(n) for n in TXT}
def onoff(x):
    e = np.convolve(np.abs(x), np.ones(960) / 960, 'same'); i = np.where(e > max(0.01, 0.06 * e.max()))[0]
    return i[0] / 48000, i[-1] / 48000
# Ablauf: ('L', n, gap_after)  ('E', name, offset_from_cursor)
SEQ = [('G', 0.3), ('L', 1), ('E', 'SIREN1', -0.2), ('G', 1.6), ('L', 2), ('E', 'ALERT', -0.2), ('G', 0.5), ('L', 3), ('G', 0.2), ('L', 4), ('G', 0.2), ('L', 5),
 ('E', 'SIRENSTOP', 0.3), ('G', 1.4), ('E', 'R1', 0), ('G', 1.2), ('L', 6), ('L', 7), ('G', 0.3), ('L', 8), ('L', 9), ('E', 'WALK2', 0), ('G', 1.8), ('E', 'R2', 0), ('G', 1.0),
 ('L', 10), ('L', 11), ('E', 'TURNBUS', -0.4), ('G', 0.2), ('L', 12), ('G', 0.1), ('L', 13), ('L', 14), ('E', 'RUN', -0.5), ('G', 4.6), ('E', 'RUNEND', 0), ('G', 0.6),
 ('E', 'RING', 0), ('G', 1.6), ('E', 'CALL', 0), ('G', 0.1), ('L', 15), ('L', 16), ('L', 17), ('E', 'DROP', -0.15), ('G', 0.2), ('L', 18), ('G', 0.4), ('E', 'R3', 0), ('G', 1.2),
 ('L', 19), ('L', 20), ('E', 'WALK3', -1.0), ('G', 1.2), ('E', 'SIREN2', 0), ('G', 0.7), ('E', 'MPHONE2', 0), ('G', 1.1), ('L', 21), ('G', 0.2), ('L', 22), ('E', 'RUN2', -0.6), ('G', 2.4),
 ('E', 'ARRIVE', 0), ('G', 0.7), ('L', 23), ('E', 'R4', 0), ('G', 1.4), ('L', 24), ('L', 25), ('L', 26), ('G', 0.2), ('L', 27), ('L', 28), ('G', 0.2), ('L', 29), ('E', 'R5', 0.3), ('G', 1.9),
 ('L', 30), ('L', 31), ('E', 'VOTE', 0.5)]
t = 0.0; START = {}; EV = {}; SUBS = []
for it in SEQ:
    if it[0] == 'G': t += it[1]
    elif it[0] == 'E': EV[it[1]] = round(t + it[2], 2)
    else:
        n = it[1]; a, b = onoff(AUD[n]); st = t - a + 0.12; START[n] = round(st, 3)
        SUBS.append([round(st + a, 2), round(st + b + 0.15, 2), TXT[n][0], TXT[n][1]]); t = st + b + 0.12
EV['END'] = round(EV['VOTE'] + 4.6, 2)
# Mund-Hüllkurven (30 fps) je Sprecher
FPS = 30; NF = int(EV['END'] * FPS) + 2
MOUTH = {k: np.zeros(NF) for k in 'AMXWP'}
for n, st in START.items():
    x = AUD[n]; k = TXT[n][1]; hop = 1600
    for f in range(len(x) // hop):
        fi = int(round(st * FPS)) + f
        if 0 <= fi < NF: MOUTH[k][fi] = max(MOUTH[k][fi], np.sqrt(np.mean(x[f * hop:(f + 1) * hop] ** 2)))
for k in MOUTH:
    m = MOUTH[k]; mx = np.percentile(m[m > 0], 90) if (m > 0).any() else 1; MOUTH[k] = np.clip(m / mx, 0, 1)
json.dump({'start': START, 'ev': EV, 'spk': {n: TXT[n][1] for n in TXT}}, open('timing.json', 'w'))
js = 'const EV = ' + json.dumps(EV) + ';\nconst SUBS = ' + json.dumps(SUBS, ensure_ascii=False) + ';\nconst MOUTHS = ' + json.dumps({k: [round(float(v), 2) for v in MOUTH[k]] for k in 'MXWP'}) + ';\n'
open('w_timing.js', 'w').write(js)
print(EV); print(len(SUBS), 'END', EV['END'])
