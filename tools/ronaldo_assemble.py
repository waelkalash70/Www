src=open('scene_t3.py').read().split('\n')
head='\n'.join(src[:290]); tail='\n'.join(src[501:])
def rep(s,a,b,n=1):
    assert s.count(a)==n, (a[:60], s.count(a)); return s.replace(a,b)
# person(): shirt material + number material params
head=rep(head,'def person(loc, rot_z=0.0, skin=SKIN_A, hair=(0.08, 0.05, 0.03), number="000", face="neutral", hair_style="short"):\n    R = empty(loc, (0, 0, rot_z))',
 'def person(loc, rot_z=0.0, skin=SKIN_A, hair=(0.08, 0.05, 0.03), number="000", face="neutral", hair_style="short", shirt=None, num_mat=None):\n    SH = shirt or HOOD\n    NM = num_mat or HOOD_NUM\n    R = empty(loc, (0, 0, rot_z))')
for a in ['box((0.44, 0.26, 0.56), (0, 0, 0.78), HOOD, R, bevel=0.08)',
          'box((0.12, 0.22, 0.5), (-0.27, 0.02, 0.8), HOOD, R, bevel=0.05, rot=(0.25, 0, -0.08))',
          'box((0.12, 0.22, 0.5), (0.27, 0.02, 0.8), HOOD, R, bevel=0.05, rot=(0.25, 0, 0.08))',
          'box((0.3, 0.1, 0.08), (0, -0.06, 1.08), HOOD, R, bevel=0.03)']:
    head=rep(head,a,a.replace('HOOD,','SH,'))
head=rep(head,'text(number, 0.12, (0, -0.137, 0.95), HOOD_NUM, R','text(number, 0.12, (0, -0.137, 0.95), NM, R')
head=rep(head,'text(number, 0.07, (-0.12, 0.137, 0.96), HOOD_NUM, R','text(number, 0.07, (-0.12, 0.137, 0.96), NM, R')
new=open('ronaldo_body.py').read()
open('scene_ronaldo.py','w').write(head+'\n'+new+'\n'+tail)
