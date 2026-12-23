"""Local decision-layer continuation. Training reads only the separate synthesized splits."""
import ctypes, hashlib, json, math, os, random, sys, time, argparse
from pathlib import Path as P
import torch
import numpy as np
from safetensors.torch import load_file,save_file
sys.path.insert(0,str(P(__file__).resolve().parent/'runner'))
from model import Mini
from adapter import Skill,batch
from language import VOC,LABELS,W
from preprocess import SYMBOLS
from prepare import sha

SEED=198137
BATCH=48
EPOCHS=5


def load(k,old,trial):
    idx=old/'mini-index.json'
    assert sha(idx)=='e2ffd6f0aab3581f897e0fe3b1d757cec31676d31e1c824a58d8833d7a6265aa'
    cfg=json.loads(idx.read_bytes())['models']['07-1M' if k=='trial116' else k]
    src=old/cfg['file']
    assert cfg['weights']==sha(src)
    weights=load_file(str(src))
    if k=='trial116':
        cfg.update(shape=[128,496,5],vocab=510,ctx=256)
        assert sha(trial)=='17c2120bef86dfdec67888c8c9475bcfff07497c2bf0b50f76ac6231fdc8dba5'
        cfg['weights']=sha(trial)
        weights={}
        with np.load(trial,allow_pickle=False) as z:
            weights={'base.'+n:torch.from_numpy(z[n]) for n in z}
    net=Skill(Mini(cfg.get('vocab',1024),*cfg['shape'],cfg.get('ctx',512)),cfg['shape'][0],cfg['rank'])
    if k=='trial116':
        net.base.load_state_dict({n[5:]:v for n,v in weights.items()})
    else:
        emb=weights['tune.emb.weight']
        aliases={'context':'and','subject':'port','verified':'already','check':'maybe',
            'wait':'maybe','deferred':'stop','rest':'else','scope':'only','datafield':'field',
            'voicefield':'field','requester':'for','proceed':'set','first':'before','history':'old'}
        extra=torch.stack([emb[W[aliases[word]]] for word in SYMBOLS])
        weights['tune.emb.weight']=torch.cat((emb[:-len(LABELS)],extra,emb[-len(LABELS):]),0)
        net.load_state_dict(weights)
    assert all(torch.isfinite(x).all() for x in net.parameters())
    return net,cfg


def read_files(folder,split):
    rows=[]
    for task in ['policy','switch']:
        f=folder/f'{task}-{split}.jsonl'
        for line in f.read_bytes().splitlines():
            z=json.loads(line)
            assert z['task']==task and len(z['ids'])<=64
            rows.append((tuple(z['ids']),LABELS.index(z['label'])))
    assert len({s for s,l in rows})==len(rows)
    return rows


def tensors(rows):
    x=batch([i for i,j in rows])
    labels=torch.tensor([j for i,j in rows])
    end=torch.arange(x.size(1))[None,:]==x.ne(0).sum(1)[:,None]-1
    return x,torch.nn.functional.one_hot(labels,len(LABELS)).float(),end.unsqueeze(2).float()


def logits(net,x,end):
    # Equivalent readout with explicit selection to avoid backend-dependent advanced indexing.
    z=net.tune['emb'](x)
    mask=net.base.mask[:,:,:x.size(1),:x.size(1)]
    for block,update in zip(net.base.blocks,net.tune['qkv']):
        b,t,d=z.size()
        a=block.n(z)
        q,k,v=[u.reshape(b,t,4,d//4).transpose(1,2) for u in (block.qkv(a)+update(a)).chunk(3,-1)]
        w=((q@k.transpose(-1,-2))/math.sqrt(d//4)+mask).softmax(-1)
        z=z+block.proj((w@v).transpose(1,2).reshape(b,t,d))
        z=z+block.ff(z)
    return net.base.norm((z*end).sum(1))@net.tune['emb'].weight[len(VOC):].T


def loss(net,data,dev):
    x,y,end=(v.to(dev) for v in data)
    return -(logits(net,x,end).log_softmax(-1)*y).sum()/len(x)


def check(net,data,prefer):
    x,_,end=data
    with torch.no_grad():
        torch.testing.assert_close(logits(net,x,end),net(x))
    if prefer=='cpu':return 'cpu','CPU'
    import torch_directml as dml
    idx=next(i for i in range(dml.device_count()) if '890M' in dml.device_name(i))
    device=dml.device(idx)
    ref=loss(net,data,'cpu')
    ref.backward()
    grads=[p.grad.clone() for p in net.tune.parameters()]
    net.zero_grad(set_to_none=True)
    net.to(device)
    out=loss(net,data,device)
    out.backward()
    diff=max((g-p.grad.cpu()).abs().max().item() for g,p in zip(grads,net.tune.parameters()))
    print('forward and gradient parity',ref.item(),out.item(),diff,flush=True)
    assert abs(ref.item()-out.item())<.005 and diff<.005
    net.zero_grad(set_to_none=True)
    return device,dml.device_name(idx).strip('\0')


def cpu(v):
    if isinstance(v,dict):return {k:cpu(t) for k,t in v.items()}
    if isinstance(v,list):return [cpu(t) for t in v]
    if torch.is_tensor(v):return v.detach().cpu().clone()
    return v


def save(path,state):
    temp=path.with_suffix('.pending')
    with temp.open('wb') as stream:
        torch.save(state,stream)
        stream.flush()
        os.fsync(stream.fileno())
    again=torch.load(temp,weights_only=True,map_location='cpu')
    assert (again['sig'],again['step'])==(state['sig'],state['step'])
    for k,v in again['net'].items():
        assert v.isfinite().all() and torch.equal(state['net'][k],v)
    for record in again['opt']['state'].values():
        assert all(torch.isfinite(t).all() for t in record.values() if torch.is_tensor(t))
    os.replace(temp,path)
    path.with_suffix('.sha256').write_text(sha(path))


@torch.no_grad()
def score_dev(model,rows,dev):
    correct=[0]*len(LABELS)
    totals=[0]*len(LABELS)
    for i in range(0,len(rows),64):
        chunk=rows[i:i+64]
        x,_,end=tensors(chunk)
        pred=logits(model,x.to(dev),end.to(dev)).cpu()
        assert pred.isfinite().all()
        for scores,(_,label) in zip(pred,chunk):
            guess=int(scores[:7].argmax()) if label<7 else 7+int(scores[7:].argmax())
            correct[label]+=int(guess==label)
            totals[label]+=1
    assert min(totals)>0
    return dict(n=len(rows),correct=sum(correct),by_label=correct,counts=totals,
                macro=sum(x/y for x,y in zip(correct,totals))/len(totals))


def train(args):
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.manual_seed(SEED)
    net,cfg=load(args.base,args.old,args.trial)
    key='12-'+(args.base[3:] if args.base!='trial116' else 'trial116')
    rows=read_files(args.train,'train')
    valid=read_files(args.dev,'dev')
    assert not {x for x,y in rows}&{x for x,y in valid}
    assert set(y for x,y in rows)==set(range(len(LABELS)))
    paths=[args.train/(t+'-train.jsonl') for t in ('switch','policy')]+[args.dev/(t+'-dev.jsonl') for t in ('switch','policy')]
    paths.extend(sorted(P('runner').glob('*.py')))
    paths.extend([P('fit.py'),P('prepare.py')])
    sig=[args.base,cfg['weights']]+[sha(p) for p in paths]
    perm=list(rows)
    random.Random(SEED).shuffle(perm)
    dev,device=check(net,tensors(perm[:BATCH]),args.device)
    if args.probe:return
    directory=args.dest/key
    directory.mkdir(parents=True,exist_ok=True)
    if (directory/'trained.json').exists():
        info=json.loads((directory/'trained.json').read_bytes())
        assert info['sig']==sig and sha(directory/info['cfg']['file'])==info['cfg']['weights']
        print('Already verified',key)
        return
    optimizer=torch.optim.AdamW(net.tune.parameters(),lr=.001,betas=(.9,.98),weight_decay=.01,foreach=False)
    n=math.ceil(len(rows)/BATCH)
    steps=n*EPOCHS
    first=0
    best=-1
    chosen=0
    history=[]
    for slot in sorted(directory.glob('slot-*.pt'),key=lambda p:p.stat().st_mtime,reverse=True):
        if slot.with_suffix('.sha256').exists() and sha(slot)==slot.with_suffix('.sha256').read_text():
            state=torch.load(slot,map_location='cpu',weights_only=True)
            assert state['sig']==sig
            net.tune.load_state_dict(state['net'])
            optimizer.load_state_dict(state['opt'])
            first=state['step']
            history=state['history']
            best=state['best']
            chosen=state['chosen']
            break
    started=time.time()
    print(key,device,len(rows),'train',len(valid),'dev',first,steps,flush=True)
    for j in range(first,steps):
        if j==first or j%n==0:
            perm=list(rows)
            random.Random(SEED+j//n).shuffle(perm)
        idx=(j%n)*BATCH
        data=tensors(perm[idx:idx+BATCH])
        rate=(.003 if args.base=='trial116' else .00145)*min(1,(j+1)/24)*(.12+.88*(1+math.cos(math.pi*j/steps))/2)
        optimizer.param_groups[0]['lr']=rate
        optimizer.zero_grad(set_to_none=True)
        ll=loss(net,data,dev)
        ll.backward()
        torch.nn.utils.clip_grad_norm_(net.tune.parameters(),1.,foreach=False)
        optimizer.step()
        step=j+1
        if step%50==0 or step in (1,10) or step%n==0:
            rec=dict(step=step,loss=ll.item(),elapsed=round(time.time()-started,2))
            assert math.isfinite(rec['loss'])
            if step%n==0:
                metric=score_dev(net,valid,dev)
                rec.update(metric)
                history.append(rec)
                if metric['macro']>=best:
                    best,chosen=metric['macro'],step
                    save_file(cpu(net.tune.state_dict()),str(directory/f'dev-{step}.safetensors'))
            print(key,json.dumps(rec),flush=True)
            with (directory/'progress.jsonl').open('a') as stream:
                print(json.dumps(rec),file=stream)
            save(directory/f'slot-{len((directory/"progress.jsonl").read_bytes().splitlines())%2}.pt',
                 dict(sig=sig,step=step,net=cpu(net.tune.state_dict()),opt=cpu(optimizer.state_dict()),
                      history=history,best=best,chosen=chosen))
    model,check_cfg=load(args.base,args.old,args.trial)
    assert cfg==check_cfg
    model.tune.load_state_dict(load_file(str(directory/f'dev-{chosen}.safetensors')))
    metric=score_dev(model,valid,'cpu')
    assert metric['macro']==best
    dest=directory/f'mini-{key[3:]}-v12.safetensors'
    save_file(model.state_dict(),str(dest),metadata={'build':key})
    sd=load_file(str(dest))
    assert all(v.isfinite().all() and torch.equal(v,sd[k]) for k,v in model.state_dict().items())
    cfg.update(file=dest.name,key=key,parameters=sum(p.numel() for p in model.parameters()),
               trainable=sum(p.numel() for p in model.tune.parameters()),bytes=dest.stat().st_size,weights=sha(dest))
    receipt=dict(cfg=cfg,sig=sig,device=device,steps=steps,examples=len(rows),selected=chosen,validation=metric,history=history)
    (directory/'trained.json').write_text(json.dumps(receipt,indent=2))
    print(key,'verified',chosen,metric['correct'],len(valid),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('base')
    p.add_argument('old',type=P)
    p.add_argument('train',type=P)
    p.add_argument('dev',type=P)
    p.add_argument('dest',type=P)
    p.add_argument('--trial',type=P)
    p.add_argument('--device',default='radeon')
    p.add_argument('--probe',action='store_true')
    assert __debug__
    if os.name=='nt':ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
    try:train(p.parse_args())
    finally:
        if os.name=='nt':ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)
