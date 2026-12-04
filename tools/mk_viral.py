"""usage: python3 mk_viral.py SETS.py TIMELINE.json NF_SECONDS OUT_SCENE.py"""
import sys
sets, tl, nf, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
s = open("viral_common.py").read() + "\n" + open(sets).read()
lv = open('lively_body.py').read().split('\n')
a = [k for k, l in enumerate(lv) if l.startswith('def envelope')][0]
b = [k for k, l in enumerate(lv) if 'villa living room' in l][0]
helpers = '\n'.join(l for l in lv[a:b] if not l.startswith('ENV_'))
hdr = f'''
import json, numpy as np, subprocess
FPS = 24
F = lambda t: int(round(t * FPS))
END = 99999
TL = json.load(open(os.path.join(HERE, "{tl}")))
T = lambda k: TL[k]
NF = F({nf})
'''
src = open('scene_messi_toon.py').read().split('\n')
i = [k for k, l in enumerate(src) if l.startswith('# ====') and 'POV' in l][0]
j = [k for k, l in enumerate(src) if l.startswith('if "--set" in sys.argv')][0]
open(out, 'w').write('\n'.join(src[:i]) + hdr + helpers + '\n' + s + '\n' + '\n'.join(src[j:]))
print('ok', out)
