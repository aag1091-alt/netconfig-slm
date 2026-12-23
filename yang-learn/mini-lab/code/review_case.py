"""Show matched examples from local results. This replays saved model outputs."""
import argparse,json
from make import ROOT
def read(path):
    return [json.loads(l) for l in (ROOT/path).read_text().splitlines()]
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('id',nargs='?',default='composed-both-00-07')
    a=p.parse_args()
    dom='photo' if 'photo' in a.id else 'net'
    stress=a.id.startswith('style')
    src=dom+'_stress' if stress else ('examples' if dom=='net' else 'photos')
    rows=read('data/'+src+'.jsonl')
    match=[r for r in rows if r['id']==a.id and r['group']!='train']
    if not match:raise SystemExit('This id does not belong to a diagnostic case.')
    row=match[0]
    print('Saved diagnostic example',a.id)
    for k in ['request','instructions','state','allow']:print(k,row[k])
    for condition in ['single','varied']:
        pre=dom+'_stress_'+condition+'_' if stress else (dom+'_varied_' if condition=='varied' else ('photo_' if dom=='photo' else ''))
        results=read('results/'+pre+'predictions.jsonl')
        [pred]=[x for x in results if x['id']==a.id and x['method']=='schema']
        print(condition,pred['prediction'])
        print('  ',pred['answer'], '[pass]' if pred['strict'] else '[failure]')
    print('Expected',row['decision'],row['expected'])
