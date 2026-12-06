import json
TXT=[('Ali… wer schreibt dir um diese Uhrzeit?','M'),('Keine Ahnung. Unbekannte Nummer.','A'),('Bestimmt nur Spam. Chill.','M'),
('Nur das hier, bitte.','W'),('2,49.','A'),('Siehst du? Ganz normaler Abend.','M'),('…Ali. Guck mal raus.','M'),
('Der steht da schon seit zehn Minuten.','M'),('Was machst du da?!','M'),('Er kommt rein…','M'),('Streichhölzer. Bitte.','X'),
('Haben wir nicht.','A'),('Sie liegen direkt hinter dir.','X'),('Danke… Ali.','X'),('WOHER KENNT DER DEINEN NAMEN?!','M'),
('Warte… mir schreibt die gleiche Nummer.','M'),('„Lass Ali NICHT ins Lager gehen.“','M')]
W=[[(0.4,1.12),(1.36,1.52),(1.6,1.92),(1.96,2.0),(2.12,2.24),(2.347,2.56),(2.64,3.36)],
[(0.08,0.4),(0.56,1.2),(1.44,2.0),(2.08,2.72)],[(0.08,0.48),(0.52,0.64),(0.72,1.44),(1.6,2.32)],
[(0.24,0.4),(0.48,0.72),(0.76,1.16),(1.28,2.0)],[(0.16,0.32),(0.4,1.6)],
[(0.24,0.52),(0.56,0.92),(1.12,1.36),(1.44,1.84),(2.0,2.48)],[(0.08,0.84),(1.12,1.28),(1.36,1.44),(1.52,2.08)],
[(0.08,0.24),(0.32,0.56),(0.64,0.72),(0.76,0.88),(0.96,1.2),(1.24,1.4),(1.44,2.48)],
[(0.24,0.48),(0.64,0.96),(1.04,1.12),(1.2,1.84)],[(0.08,0.24),(0.32,0.56),(0.64,1.36)],[(0.24,1.68),(2.0,2.64)],
[(0.4,0.72),(0.8,0.88),(0.96,1.76)],[(0.16,0.32),(0.4,0.8),(0.88,1.44),(1.52,1.92),(2.12,2.56)],[(0.37,1.08),(1.44,2.08)],
[(0.16,0.48),(0.56,0.72),(0.8,0.88),(0.92,1.2),(1.24,2.0)],
[(0.24,0.96),(1.28,1.44),(1.48,1.68),(1.76,1.84),(1.92,2.16),(2.24,2.88)],
[(0.16,0.48),(0.64,0.96),(1.12,1.52),(1.64,1.76),(1.84,2.16),(2.24,2.96)]]
ST=[1.8,5.3,8.1,11.4,13.5,15.15,17.75,19.85,26.6,28.7,34.0,36.85,38.75,45.46,48.9,50.95,53.95]
subs=[];words=[]
for i,(s,(t,k)) in enumerate(zip(ST,TXT)):
    a=s+W[i][0][0]; e=s+W[i][-1][1]+0.3
    if i+1<len(ST): e=min(e,ST[i+1]+W[i+1][0][0]-0.05)
    subs.append([round(a,2),round(e,2),t,k])
    for n,(p,q) in enumerate(W[i]):
        if n==len(W[i])-1: q=min(q,p+0.6)
        if k!='A': words.append([k,round(s+p,3),round(s+q,3)])
json.dump({'starts':ST},open('vo_timing.json','w'))
js='const SUBS = '+json.dumps(subs,ensure_ascii=False).replace('], [','],\n  [')+';\nconst WORDS = '+json.dumps(words)+';\n'
open('vo_subs.js','w').write(js); print(js[:1500])
