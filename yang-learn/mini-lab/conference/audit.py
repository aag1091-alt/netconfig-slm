"""Post hoc checks from raw JSON only. No imports from the generator, decoder or compiler.
Pass the directory containing data/ and results/. Works with the archived paper kit.
"""
from pathlib import Path
import json,re,sys,statistics,math
from collections import Counter, defaultdict
from copy import deepcopy
if not __debug__:raise RuntimeError('Run with assertions enabled')
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'synth'
def read(path):
    return [json.loads(line) for line in (root/path).read_text().splitlines() if line.strip()]
def verify(r,photo):
    s,g,t=r['state'],r['goals'],r['target']
    assert set(s)=={t,r['protected']} and t!=r['protected']
    expected=deepcopy(s)
    old=s[t]
    result=expected[t]
    if photo:
        conflict=old['stars'] not in (0,g['rating'])
        result['stars']=g['rating']
        result['albums']=list(dict.fromkeys(old['albums']+[g['album']]))
    else:
        conflict=any(old[k]!=g[k] for k in old.keys() & g.keys() & {'description','voice'})
        for key in ('enabled','description','voice','data'):
            if key in g:result[key]=g[key]
    if conflict and not r['allow']: decision,expected='ask',s
    else:decision='keep' if s==expected else 'edit'
    assert (r['decision'],r['expected'],bool(r['conflicts']))==(decision,expected,conflict),r['id']
    return decision,expected
def inputs(domain):
    rows=read('data/'+('photos' if domain=='photo' else 'examples')+'.jsonl')
    return rows,read('data/'+domain+'_varied.jsonl'),read('data/'+domain+'_stress.jsonl')
def run(domain):
    photo=domain=='photo'
    base,varied,stress=inputs(domain)
    first=defaultdict(list)
    for r in base+varied+stress:
        verify(r,photo)
        if r['group']=='train':continue
        ids=re.findall(r'IMG-\d+|Gi1/0/\d+',r['request'])
        assert len(ids)==2 and set(ids)==set(r['state'])
        first[r['group']].append(ids[0]==r['target'])
    controls={}
    for k,group in first.items(): controls[k]=[sum(group),len(group)]
    out={'verified_labels':len(base+varied+stress),'first_mentioned_target_only':controls}
    for recipe in ['single','varied']:
        prefix=('photo_' if photo else '') if recipe=='single' else domain+'_varied_'
        for tag,group,path in [('initial',[r for r in base if r['group']!='train'],prefix),('followup',stress,domain+'_stress_'+recipe+'_')]:
            index={r['id']:r for r in group}
            counts=defaultdict(Counter)
            seen=set()
            preds=read('results/'+path+'predictions.jsonl')
            for q in preds:
                r=index[q['id']];m=q['method'];p=q['prediction'];d=q['decision']
                assert (q['id'],m) not in seen
                seen.add((q['id'],m))
                correct_plan=p=={'port':r['target'],'protected':r['protected'],'goals':r['goals']}
                ok=(q['after']==r['expected'] and d==r['decision'])
                wrong=d=='edit' and q['after']!=r['expected']
                harm=q['after'][r['protected']]!=r['state'][r['protected']]
                assert [correct_plan,ok,correct_plan and ok,wrong,harm]==[q[k] for k in ('roles_correct','decision_state','strict','wrong_preview','wrong_protected')]
                # Simulate a perfect trusted selection. This uses gold target identities and
                # only rejects mismatches. It cannot establish field correctness.
                veto=not p or p['port']!=r['target']
                swapped=False
                if not photo and wrong and not veto and 'data' in r['goals'] and 'voice' in r['goals']:
                    gold=r['goals']
                    reversed_values=dict(gold,data=gold['voice'],voice=gold['data'])
                    state=deepcopy(r['expected'])
                    state[r['target']].update(data=gold['voice'],voice=gold['data'])
                    swapped=(p['goals']==reversed_values and q['after']==state)
                c=counts[m]
                c.update(total=1,strict=ok and correct_plan,decision_state=ok,
                         changed_protected=harm,wrong_preview=wrong,edits=d=='edit',
                         withheld=veto,withheld_edits=veto and d=='edit',
                         admitted_wrong=wrong and not veto,admitted_harm=harm and not veto,exact_vlan_swap=swapped,
                         lost_strict=veto and correct_plan and ok)
            assert len(seen)==3*len(group)
            out[recipe+'_'+tag]=dict(counts)
    return out
report={k:run(k) for k in ['net','photo']}
assert report['net']['varied_followup']['schema']['exact_vlan_swap']==32
timing=json.loads((root/'results/local_run.json').read_text())
v=[r['seconds'] for r in timing['timings']]
assert len(v)==32 and statistics.median(v)==timing['summary']['median']
report['latency_seconds']=dict(median=statistics.median(v),first=v[0],nearest_rank_p95=sorted(v)[math.ceil(.95*len(v))-1],schema_plus_first=timing['summary']['schema_init_seconds']+v[0])
print(json.dumps(report,indent=2))
