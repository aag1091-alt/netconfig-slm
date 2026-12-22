"""Check that the ten-seed evaluation prompts are unique and never occur in training. Usage: check_disjoint.py MINI_LAB"""
import os
import sys,types,json,glob
R=sys.argv[1];sys.path.insert(0,R+'/code')
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scale_eval.py')).read();a=src.index('def render');b=src.index('def expected_local')
import make,photos,stress
exec(src[a:b])
P={'net':make,'photo':photos}
tr=set()
for f in glob.glob(R+'/data/*.jsonl'):
    for l in open(f):
        r=json.loads(l)
        if r.get('group')=='train':tr.add(r['prompt'])
print('train prompts',len(tr),glob.glob(R+'/data/*.jsonl'))
allp=set();n=0
for d,m,s0 in(('net',make,900001),('photo',photos,700001)):
    for i in range(10):
        q=[r['prompt'] for r in gen(m,s0+i)];n+=len(q);allp|=set(q)
print(n,'unique',len(allp),'overlap',len(allp&tr))
