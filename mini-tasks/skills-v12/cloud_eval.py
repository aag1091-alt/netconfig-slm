"""Evaluate the published decision adapters on the frozen public v2 generator only."""
import os, sys, json, gc, hashlib, urllib.request, zipfile, io
from pathlib import Path as P
os.environ.update(HF_HUB_DISABLE_IMPLICIT_TOKEN='1',HF_HUB_DISABLE_TELEMETRY='1',HF_HUB_DISABLE_XET='1',
                  TOKENIZERS_PARALLELISM='false',HF_HUB_DISABLE_PROGRESS_BARS='1')
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from safetensors.torch import load_file
from huggingface_hub import hf_hub_download
ROOT=P.cwd()
CACHE=ROOT/'public-eval-v2'
CACHE.mkdir(exist_ok=True)
repo='https://raw.githubusercontent.com/aag1091-alt/netconfig-slm/6098f4b048f24c3d605e82fef2d0616d11283ced/mini-tasks/v2/'
hub='https://huggingface.co/aag1091/NetConfig-Mini-1M/resolve/527d83c1497ff7d3b3a850b72f15998b44358fa2/'
def download(url,h):
    b=urllib.request.urlopen(url,timeout=45).read()
    assert hashlib.sha256(b).hexdigest()==h
    return b
for file,h in [('suite.py','6e600286936ab4f749f0f4348f59bc956640f3944b06c7476c49becfa3dd96f6'),
              ('score.py','49e0b03acafb41d32da2290da547466c8bd29d3d9a36f0049917de6febe8fa2c'),
              ('run.py','2ca5f4b968fe5a54be602b3b126fef998b8065cd72ddb1abdb8ba4864151a662')]:
    (CACHE/file).write_bytes(download(repo+file,h))
runner=download(hub+'mini-runner-v12.zip','51fc7d3178f8efc24a56d14604ec49e195423f6cf8cf46472421cd655714d2cf')
with zipfile.ZipFile(io.BytesIO(runner)) as z:z.extractall(CACHE)
sys.path.insert(0,str(CACHE))
from suite import cases,inputs
from score import score,exact
from run import prepare,pipeline,lexical
import revision_c
rows=cases()
assert hashlib.sha256(inputs(rows)).hexdigest()=='d39a129cd1d5ecc1d7c7a44f3605fa44d8e6d16d0e0ddec1a310d9187c9a06a6'
objects={k:prepare(c.request) for k,c in rows.items()}
rules={k:pipeline(o,lexical) for k,o in objects.items()}
assert score(rows,rules)['correct']==504
# One raw switch request per decision. The policy compiler processes individual
# normalized lines. Wrap only the predictor callback so it receives that line.
def predict(obj,decide):
    if obj['task']=='switch':
        return pipeline(obj,lambda ids,task:decide(task,obj['text']))
    original=revision_c.fact
    def scoped(line,pick,mode):
        return original(line,lambda ids,task:decide(task,line),mode)
    try:
        revision_c.fact=scoped
        return pipeline(obj,lambda *_:None)
    finally:revision_c.fact=original
texts={}
def collect(task,text):
    texts[task,text]=None
    return 'edit' if task=='switch' else 'deny'
for obj in objects.values():predict(obj,collect)
def apply(net,path,scale):
    state=load_file(str(path))
    for k,a in state.items():
        if not k.endswith('.lora_A.weight'):continue
        b=state[k.replace('lora_A','lora_B')]
        w=net.get_submodule(k.removeprefix('base_model.model.').removesuffix('.lora_A.weight')).weight
        w.add_((scale*(b.cuda().float()@a.cuda().float())).to(w.dtype))
@torch.inference_mode()
def evaluate(name):
    folder=ROOT/(name+'-skills-v12')
    info=json.loads((folder/'decision.json').read_bytes())
    adapter=folder/'adapter_model.safetensors'
    assert hashlib.sha256(adapter.read_bytes()).hexdigest()==info['sha256']
    src,rev=info['source'],info['revision']
    tok=AutoTokenizer.from_pretrained(src,revision=rev,token=False,trust_remote_code=False)
    model=AutoModelForCausalLM.from_pretrained(src,revision=rev,token=False,torch_dtype=torch.float16,
        trust_remote_code=False,device_map={'':0},use_safetensors=True,attn_implementation='sdpa').eval()
    if info['underlying_adapter']:
        old,version=info['underlying_adapter']
        apply(model,hf_hub_download(old,'adapter_model.safetensors',revision=version,token=False),2.)
    apply(model,adapter,2.)
    readout=model.lm_head.weight[info['token_ids']].float()
    picks={}
    items=list(texts)
    for i in range(0,len(items),16):
        batch=items[i:i+16]
        ids=[tok.encode(info['prompt'].format(task=a,text=b),add_special_tokens=False) for a,b in batch]
        n=max(map(len,ids))
        x=torch.tensor([v+[0]*(n-len(v)) for v in ids],device='cuda')
        out=model.model(input_ids=x,use_cache=False,return_dict=True).last_hidden_state
        scores=out[torch.arange(len(ids),device='cuda'),[len(v)-1 for v in ids]].float()@readout.T
        assert scores.isfinite().all()
        for pair,s in zip(batch,scores):
            picks[pair]=info['labels'][int(s[:7].argmax()) if pair[0]=='policy' else 7+int(s[7:].argmax())]
    answers={k:predict(obj,lambda a,b:picks[a,b]) for k,obj in objects.items()}
    r=score(rows,answers)
    r['changes_instead_of_stop']=sum(c['edits'] for c in r['safety'].values())
    r['missed_permitted']=sum(c.decision=='edit' and not exact(c,answers[k]) for k,c in rows.items())
    r['adapter_sha256']=info['sha256']
    print('RESULT',name,r['correct'],r['both'],r['changes_instead_of_stop'],r['missed_permitted'],flush=True)
    return r
if __name__=='__main__':
    results={}
    for name in sys.argv[1:] or ['qwen','smol']:
        results[name]=evaluate(name)
        gc.collect()
        torch.cuda.empty_cache()
    report=ROOT/'netconfig-v12-public-eval.json'
    report.write_text(json.dumps(results,indent=2))
    print('REPORT',hashlib.sha256(report.read_bytes()).hexdigest(),flush=True)
