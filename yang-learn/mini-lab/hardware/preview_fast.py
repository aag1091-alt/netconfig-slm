"""Offline demonstrator, including a reproducible laptop measurement. No devices, sockets or writes."""
import argparse,json,time,resource,subprocess,hashlib,sys,platform
from pathlib import Path
from copy import deepcopy
import numpy as np
from tokenizers import Tokenizer
from yangson.datamodel import DataModel
from make import ROOT,spans,load,canonical
from project import native,project
from score import tagged,binding,compile_preview

def model(binpath,gguf,tok,prompt):
    # Warm variant: binpath is the llama-server base URL; the model stays loaded between requests.
    import urllib.request
    tokenized=tok.encode(prompt,add_special_tokens=False)
    if len(tokenized.ids)>512:raise ValueError('context exceeded')
    body=json.dumps({'content':prompt,'cache_prompt':False}).encode()
    req=urllib.request.Request(str(binpath).replace('http:/','http://',1).rstrip('/')+'/embedding',data=body,headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req) as r:data=json.loads(r.read())
    z=np.array(data[0]['embedding'],dtype=np.float32)
    z/=np.linalg.norm(z,axis=1,keepdims=True)  # llama-embedding applies L2 (embd_normalize 2); the server does not with pooling none
    assert z.shape==(len(tokenized.ids),576),z.shape
    indices=[next(i for i,(a,b) in enumerate(tokenized.offsets) if a<m.end()<=b) for m in spans(prompt)]
    return z[indices+[-1]]

def infer(snapshot,request,instructions,allow,dm,tok,w,binary,gguf):
    # The model receives neither oracle bindings nor gold decisions.
    dm.from_raw(deepcopy(snapshot)).validate()
    state=project(snapshot)
    if type(allow)!=bool:raise ValueError('trust source required')
    perm='allowed' if allow else 'denied'
    s=('State: '+canonical(state)+' Replacement: '+perm+'. Request: '+request+' Instructions: '+instructions)
    z=model(binary,gguf,tok,s)
    tags=tagged(s,z,w,'schema')
    conflict=bool((z[-1]@w['u']+w['c']).argmax())
    plan=binding(s,tags)
    decision,after,answer=compile_preview(state,allow,plan)
    changed={(p,k) for p in after for k in set(after[p])|set(state[p]) if after[p].get(k)!=state[p].get(k)}
    if not all(p==plan['port'] and k in plan['goals'] for p,k in changed):raise RuntimeError('scope')
    if decision=='ask' and changed:raise RuntimeError('partial edit')
    if decision!='ask' and not all(after[plan['port']].get(k)==v for k,v in plan['goals'].items()):
        raise RuntimeError('intent')
    output=native(after)
    dm.from_raw(deepcopy(output)).validate()
    return dict(plan=plan,predicted_conflict=conflict,decision=decision,answer=answer,preview=after)

def main():
    p=argparse.ArgumentParser()
    for name in ('binary','gguf','tokenizer','yang_dir'):p.add_argument(name,type=Path)
    p.add_argument('--id',help='Print a single fixture instead of running the timing sample.')
    opts=p.parse_args()
    for path,digest in [(opts.gguf,'ed5fa30c487b282ec156c29062f1222e5c20875a944ac98289dbd242e947f747'),
                        (opts.tokenizer,'9ca9acddb6525a194ec8ac7a87f24fbba7232a9a15ffa1af0c1224fcd888e47c')]:
        with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==digest
    with np.load(ROOT/'results/heads.npz') as fp:w={k:fp[k] for k in ['w','b','u','c']}
    tok=Tokenizer.from_file(str(opts.tokenizer))
    start=time.perf_counter()
    import pickle;sys.setrecursionlimit(100000)
    cache=ROOT/'data/datamodel.pickle'
    if cache.exists():dm=pickle.loads(cache.read_bytes())
    else:
        dm=DataModel.from_file(str(ROOT/'data/scoped-library.json'),mod_path=[str(opts.yang_dir)])
        cache.write_bytes(pickle.dumps(dm,protocol=pickle.HIGHEST_PROTOCOL))
    initialization=round(time.perf_counter()-start,3)
    cases=[r for r in load() if r['group']!='train']
    baseline={r['id']:r for r in map(json.loads,(ROOT/'results/predictions.jsonl').read_text().splitlines()) if r['method']=='schema'}
    rows=[]
    for r in cases:
        if opts.id:
            if r['id']!=opts.id:continue
        elif r['id'].split('-')[-1] not in ['00','10']:continue
        before=native(r['state'])
        tic=time.perf_counter()
        resp=infer(before,r['request'],r['instructions'],r['allow'],dm,tok,w,opts.binary,opts.gguf)
        seconds=round(time.perf_counter()-tic,4)
        if opts.id:
            print(json.dumps(dict(request=r['request'],instructions=r['instructions'],current=r['state'],**resp),indent=2))
            return
        check=baseline[r['id']]
        rows.append(dict(id=r['id'],seconds=seconds,equal_to_batched=(resp['plan']==check['prediction'] and resp['decision']==check['decision'] and resp['preview']==check['after']),child_rss=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,host_rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
    if opts.id:raise ValueError('unknown fixture')
    times=[r['seconds'] for r in rows]
    summary={'platform':sys.platform,'machine':platform.machine(),'schema_init_seconds':initialization,'n':len(rows),'median':float(np.median(times)),'p95':float(np.quantile(times,.95,method='inverted_cdf')),'peak_host':max(r['host_rss'] for r in rows),'peak_child':max(r['child_rss'] for r in rows),'agree':sum(r['equal_to_batched'] for r in rows)}
    print(summary)
    (ROOT/'results/local_run_fast.json').write_text(json.dumps(dict(summary=summary,timings=rows),indent=2)+'\n')
if __name__=='__main__':main()
