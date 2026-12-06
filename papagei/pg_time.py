import json, wave, numpy as np
SR=48000; FPS=30
SPK=['I','K','I','K','K','I','K','I','K','I','K','P','K']
# echte Wörter (ohne Tags) aus den ElevenLabs-Zeitstempeln
W={1:[("Morgen,",.16,.52),("Kiwi.",.56,1.16),("Hier…",1.36,1.8),("deine",2,2.24),("Körner.",2.28,2.96)],
2:[("Körner?",.356,.8),("Schon",.96,1.28),("wieder?",1.36,2),("Ich",2.24,2.32),("bin",2.4,2.48),("doch",2.56,2.64),("kein",2.68,2.88),("Huhn,",2.96,3.32),("Digga.",3.36,4.08)],
3:[("Warte…",.24,.84),("du",1.12,1.28),("kannst",1.333,1.68),("REDEN?!",1.76,2.48)],
4:[("Logisch.",.4,1.32),("Ich",1.52,1.68),("hör",1.76,2),("hier",2.04,2.24),("ja",2.36,2.48),("ALLES.",2.56,3.36)],
5:[("Dein",.08,.32),("Papa?",.4,1.12),("Isst",1.36,1.6),("nachts",1.68,2),("heimlich",2.12,2.4),("deine",2.44,2.72),("Chips.",2.8,3.36),("Mit",3.52,3.76),("Ketchup.",3.84,4.6)],
6:[("Ich",.32,.4),("wusste",.48,.88),("es!",1.04,1.52)],
7:[("Und",.08,.24),("deine",.28,.48),("Schwester",.64,1.04),("liest",1.16,1.28),("dein",1.32,1.52),("Tagebuch.",1.56,2.44),("Jeden",2.64,2.96),("Dienstag.",3.04,3.85)],
8:[("Was?!",.24,1.04)],
9:[("Und",.16,.4),("das",.56,.72),("Beste…",.8,1.88),("Mama",2.32,2.64),("hat",2.72,2.8),("dein",2.84,3.04),("Zeugnis",3.12,3.52),("schon",3.56,3.76),("gesehen.",3.947,4.58)],
10:[("Oh",.08,.24),("nein…",.32,1.0),("Kiwi,",1.28,1.68),("bitte.",1.76,2.24),("Sag",2.48,2.64),("ihr",2.68,2.8),("nix.",2.907,3.28)],
11:[("Zehn",.227,.48),("Sonnenblumenkerne…",.64,2.04),("und",2.24,2.4),("mein",2.44,2.64),("Schnabel",2.72,3.2),("bleibt",3.28,3.68),("zu.",3.84,4.25)],
12:[("Schaaatz?",.16,1.12),("Kiwi",1.36,1.68),("hat",1.76,1.84),("mir",1.92,2),("gerade",2.12,2.4),("was",2.48,2.56),("erzählt…",2.68,3.7)],
13:[("Ups.",1.36,2.3)]}
GAP={1:.55,2:.75,3:.45,4:.5,5:.35,6:.45,7:.3,8:.55,9:.4,10:.55,11:.9,12:.55,13:1.0}
t=0.5; ST={}; OFF={}
for n in range(1,14):
    OFF[n]=W[n][0][1]-0.06            # Audio ab hier abspielen
    ST[n]=t                           # Zeitpunkt des ersten Worts im Video (minus 0.06)
    t+= W[n][-1][2]-OFF[n]+GAP[n]
END=t; VOTE=END; TOTAL=END+5.0
# Untertitel: Phrasen bis Satzzeichen, max 4 Wörter
SUBS=[]
for n in range(1,14):
    cur=[]
    for w,a,b in W[n]:
        cur.append((w,a,b))
        if w[-1] in '.?!…,' or len(cur)>=4:
            SUBS.append([round(ST[n]+cur[0][1]-OFF[n],3), round(ST[n]+cur[-1][2]-OFF[n]+0.12,3), ' '.join(x[0] for x in cur), SPK[n-1]]); cur=[]
    if cur: SUBS.append([round(ST[n]+cur[0][1]-OFF[n],3), round(ST[n]+cur[-1][2]-OFF[n]+0.12,3), ' '.join(x[0] for x in cur), SPK[n-1]])
for i in range(len(SUBS)-1):  # Lücken bis zur nächsten Phrase füllen (max 0.4 s)
    SUBS[i][1]=min(max(SUBS[i][1], SUBS[i][1]), SUBS[i+1][0]) if SUBS[i+1][0]-SUBS[i][1]<0.4 else SUBS[i][1]
# Mund-Hüllkurve (Kiwi)
NF=int(TOTAL*FPS)+2; MK=np.zeros(NF)
def rd(n):
    w=wave.open('vo/%02d.wav'%n); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
for n in range(1,14):
    if SPK[n-1]!='K': continue
    x=rd(n)[int(OFF[n]*SR):]; hop=SR//FPS
    for k in range(len(x)//hop):
        f=int(round((ST[n])*FPS))+k
        if f<NF: MK[f]=max(MK[f], np.sqrt(np.mean(x[k*hop:(k+1)*hop]**2)))
MK=np.clip(MK/ (np.percentile(MK[MK>0.01],90)+1e-9),0,1); MK[MK<0.12]=0
json.dump({'ST':ST,'OFF':OFF,'END':END,'TOTAL':TOTAL,'SPK':SPK},open('timing.json','w'))
with open('pg_timing.js','w') as f:
    f.write('const LST=%s;\nconst LEN=%s;\nconst END=%.3f, TOTAL=%.3f;\nconst SUBS=%s;\nconst MK=[%s];\n'%(
        json.dumps([ST[n] for n in range(1,14)]), json.dumps([round(W[n][-1][2]-OFF[n],3) for n in range(1,14)]), END, TOTAL, json.dumps(SUBS,ensure_ascii=False), ','.join('%.2f'%v for v in MK)))
print('END',round(END,2),'TOTAL',round(TOTAL,2)); print({n:round(ST[n],2) for n in ST}); print(len(SUBS),'subs')
