# Wort-Zeiten aus Skript + Pausen (silencedetect) schätzen -> JSON
import json, re, subprocess, sys
name, = sys.argv[1:]
txt = open(f'/home/user/Www/parabel/skripte/{name}.txt').read()
txt = re.sub(r'\[[^\]]*\]', ' ', txt)
words = txt.split()
wav = f'/home/user/Www/parabel/vo/{name}.wav'
out = subprocess.run(['ffmpeg','-i',wav,'-af','silencedetect=noise=-38dB:d=0.15','-f','null','-'],capture_output=True,text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', out)]
se = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', out)]
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav],capture_output=True,text=True).stdout)
# Sprachsegmente
segs=[]; t=0.0
for a,b in zip(ss,se):
    if a-t>0.05: segs.append((t,a))
    t=b
if dur-t>0.05: segs.append((t,dur))
# Leading silence
first = re.findall(r'silence_end: ([0-9.]+)', out)
def weight(w):
    w2=re.sub(r'[^\wäöüÄÖÜß]','',w); return max(2,len(w2))+ (3 if re.search(r'[.?!:]$',w) else 1 if w.endswith(',') else 0)
# DP: Wörter in len(segs) Gruppen teilen, Pausen bevorzugt an Satzzeichen
W=[weight(w) for w in words]; N=len(words); S=len(segs)
tot=sum(W); stime=sum(b-a for a,b in segs); r=stime/tot
P=[0]
for x in W: P.append(P[-1]+x)
def pen(j):  # Gruppe endet nach Wort j-1
    w=words[j-1]
    return 0 if re.search(r'[.?!:]$',w) else (0.15 if w.endswith(',') else 0.6)
INF=1e18
D=[[INF]*(N+1) for _ in range(S+1)]; B=[[0]*(N+1) for _ in range(S+1)]
D[0][0]=0
for k in range(1,S+1):
    L=segs[k-1][1]-segs[k-1][0]
    for j in range(k,N+1):
        best=INF;bi=0
        for i in range(k-1,j):
            if D[k-1][i]>=INF: continue
            c=D[k-1][i]+((P[j]-P[i])*r-L)**2/max(L,0.3)+pen(j)
            if c<best: best=c;bi=i
        D[k][j]=best;B[k][j]=bi
cuts=[N]
for k in range(S,0,-1): cuts.append(B[k][cuts[-1]])
cuts=cuts[::-1]
res=[]
for k,(a,b) in enumerate(segs):
    grp=range(cuts[k],cuts[k+1]); gw=sum(W[x] for x in grp) or 1; tt=a
    for x in grp:
        d=(b-a)*W[x]/gw; res.append({'w':words[x],'s':round(tt,3),'e':round(tt+d,3)}); tt+=d
json.dump({'dur':dur,'words':res},open(f'/home/user/Www/parabel/vo/{name}.json','w'),ensure_ascii=False,indent=0)
print(name,len(words),'Wörter',len(segs),'Segmente',dur)
for r in res[:6]+res[-4:]: print(r)
