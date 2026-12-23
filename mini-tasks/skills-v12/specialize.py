"""Build six distinct, independently loadable decision adapters on a single immutable base."""
from fit import *
from copy import deepcopy

TARGETS={'protection':('preserve',),'cancellation':('cancel',),'clarification':('clarify',),
         'permission':('permit','deny'),'waypoint':('src0','src1','src2','src3'),'paths':('balance',)}

def fit_one(net,name,train,seed):
    wanted=[LABELS.index(w) for w in TARGETS[name]]
    pool=([i for i in range(7)] if wanted[0]<7 else [7,8,9,10])
    pos=[v for v in train if v[1] in wanted]
    neg=[v for v in train if v[1] in pool and v[1] not in wanted]
    rng=random.Random(seed)
    rows=pos+rng.sample(neg,min(len(neg),len(pos)))
    rng.shuffle(rows)
    opt=torch.optim.AdamW(net.tune.parameters(),lr=.00012,weight_decay=.002,foreach=False)
    for i in range(0,len(rows),48):
        x,y,end=tensors(rows[i:i+48])
        opt.zero_grad(set_to_none=True)
        pred=logits(net,x,end)
        # Optimize the local decision margin and retain within-family label resolution.
        local=pred[:,pool]
        target=y[:,pool]
        p=[pool.index(t) for t in wanted]
        n=[t for t in range(len(pool)) if t not in p]
        margin=local[:,p].logsumexp(1)-local[:,n].logsumexp(1)
        binary=torch.nn.functional.binary_cross_entropy_with_logits(margin,target[:,p].sum(1))
        objective=binary-(local.log_softmax(1)*target).sum(1).mean()
        objective.backward()
        torch.nn.utils.clip_grad_norm_(net.tune.parameters(),.7,error_if_nonfinite=True)
        opt.step()
    return len(pos),len(rows)-len(pos)

def finish(key,root):
    old=P('trained')/key
    report=json.loads((old/'trained.json').read_bytes())
    cfg=report['cfg']
    assert cfg['key']==key and sha(old/cfg['file'])==cfg['weights']
    data=load_file(str(old/cfg['file']))
    out=root/key
    out.mkdir(exist_ok=True,parents=True)
    base=Mini(cfg.get('vocab',1024),*cfg['shape'],cfg.get('ctx',512))
    base.load_state_dict({k[5:]:v for k,v in data.items() if k.startswith('base.')})
    base.eval().requires_grad_(False)
    f=out/'base.safetensors'
    save_file(base.state_dict(),str(f),metadata={'build':key})
    doc=dict(key=key,shape=cfg['shape'],vocab=cfg.get('vocab',1024),ctx=cfg.get('ctx',512),
             rank=cfg['rank'],base=sha(f),parameters=sum(p.numel() for p in base.parameters()),
             per_skill=cfg['trainable'],skills={})
    rows=read_files(P('pruned'),'train')
    assert len(rows)==4766
    for i,name in enumerate(TARGETS):
        model=Skill(base,cfg['shape'][0],cfg['rank'])
        model.load_state_dict(data)
        num=fit_one(model,name,rows,SEED+i)
        dst=out/(name+'.safetensors')
        save_file(model.tune.state_dict(),str(dst),metadata={'base':doc['base'],'skill':name})
        check=load_file(str(dst))
        assert all(t.isfinite().all() and torch.equal(t,check[k]) for k,t in model.tune.state_dict().items())
        assert all(torch.equal(v,data['base.'+k]) for k,v in base.state_dict().items())
        doc['skills'][name]=dict(sha256=sha(dst),positive=num[0],negative=num[1],bytes=dst.stat().st_size)
        print(key,name,num,flush=True)
    assert len({s['sha256'] for s in doc['skills'].values()})==len(TARGETS)
    (out/'model.json').write_text(json.dumps(doc,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':
    torch.set_num_threads(3)
    torch.set_num_interop_threads(1)
    torch.manual_seed(SEED)
    for k in sys.argv[1:]:
        finish(k,P('release'))
