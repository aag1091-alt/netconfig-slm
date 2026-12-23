"""Run in an ephemeral GPU notebook. Input is one private, synthetic train-only JSONL file."""
import os, sys, json, random, time, gc, hashlib, zipfile, math, traceback
from pathlib import Path
os.environ.update(HF_HUB_DISABLE_IMPLICIT_TOKEN='1',HF_HUB_DISABLE_TELEMETRY='1',HF_HUB_DISABLE_XET='1',
                  TOKENIZERS_PARALLELISM='false',HF_HUB_DISABLE_PROGRESS_BARS='1')
import torch,transformers
from torch import nn
from transformers import AutoModelForCausalLM, AutoTokenizer
from safetensors.torch import save_file,load_file
from huggingface_hub import hf_hub_download
assert torch.cuda.is_available() and 'T4' in torch.cuda.get_device_name(0)
print('Device',torch.cuda.get_device_name(0),torch.__version__,transformers.__version__,flush=True)
LABELS='permit deny balance src0 src1 src2 src3 edit preserve cancel clarify'.split()
SOURCES={'qwen':('aag1091/netconfig-slm-qwen3-4b','f3624a5c7df0f7ac4789a6768c64ea63c6bcb3a3'),
         'smol':('HuggingFaceTB/SmolLM2-135M-Instruct','12fd25f77366fa6b3b4b768ec3050bf629380bac')}
OLD=('aag1091/netconfig-mini-smollm2-135m','210b3db52480e91048bc88fb201d83aaa6e0edf3')
def text(row):
    return row[0]+'\n'+row[1]+'\nDecision:'
def sha(f):
    with Path(f).open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
class Update(nn.Module):
    def __init__(self,linear):
        super().__init__()
        self.linear=linear
        self.down=nn.Linear(linear.in_features,16,bias=False,device='cuda')
        self.up=nn.Linear(16,linear.out_features,bias=False,device='cuda')
        nn.init.zeros_(self.up.weight)
    def forward(self,x):
        return self.linear(x)+(2*self.up(self.down(x.float()))).to(x.dtype)

def train(name,rows,training_hash):
    torch.manual_seed(8721)
    source,revision=SOURCES[name]
    print('Loading',name,flush=True)
    tokenizer=AutoTokenizer.from_pretrained(source,revision=revision,token=False,trust_remote_code=False)
    model=AutoModelForCausalLM.from_pretrained(source,revision=revision,torch_dtype=torch.float16,
        token=False,trust_remote_code=False,device_map={'':0},use_safetensors=True,attn_implementation='sdpa')
    model.eval().requires_grad_(False)
    if name=='smol':
        old=hf_hub_download(OLD[0],'adapter_model.safetensors',revision=OLD[1],token=False)
        with torch.no_grad():
            weights=load_file(old)
            assert len(weights)==420
            for k,a in weights.items():
                if not k.endswith('lora_A.weight'):continue
                key=k.removeprefix('base_model.model.').removesuffix('.lora_A.weight')
                b=weights[k.replace('lora_A','lora_B')]
                w=model.get_submodule(key).weight
                w.add_((b.cuda().float()@a.cuda().float()*2).to(w.dtype))
    initial=len(model.model.layers)-4
    blocks={}
    for i in range(initial,initial+4):
        for comp in ('q_proj','v_proj'):
            key=f'model.layers.{i}.self_attn.{comp}'
            module=Update(model.get_submodule(key))
            setattr(model.model.layers[i].self_attn,comp,module)
            blocks[key]=module
    codes=[tokenizer.encode(c,add_special_tokens=False) for c in 'ABCDEFGHIJK']
    assert all(len(t)==1 for t in codes)
    codes=[t[0] for t in codes]
    assert len(set(codes))==11
    readout=model.lm_head.weight.detach()[codes].float()
    params=[p for p in model.parameters() if p.requires_grad]
    assert len(params)==16
    opt=torch.optim.AdamW(params,lr=.0005,weight_decay=.01,foreach=False)
    ids=[tokenizer.encode(text(row),add_special_tokens=False) for row in rows]
    assert max(map(len,ids))<=128
    dest=Path('/content')/(name+'-skills-v12')
    dest.mkdir(exist_ok=True)
    def snapshot(step,accuracy):
        state={}
        for key,block in blocks.items():
            for label,layer in [('A',block.down),('B',block.up)]:
                t=layer.weight.detach().cpu().contiguous()
                assert torch.isfinite(t).all()
                state[f'base_model.model.{key}.lora_{label}.weight']=t
        f=dest/'adapter_model.safetensors'
        save_file(state,str(f),metadata={'format':'pt'})
        reread=load_file(str(f))
        assert all(torch.equal(t,reread[k]) for k,t in state.items())
        config=dict(base_model_name_or_path=source,revision=revision,task_type='CAUSAL_LM',peft_type='LORA',
                inference_mode=True,r=16,lora_alpha=32,lora_dropout=0.0,bias='none',
                target_modules=['q_proj','v_proj'],layers_to_transform=list(range(initial,initial+4)),layers_pattern='layers')
        (dest/'adapter_config.json').write_text(json.dumps(config,indent=2))
        info=dict(source=source,revision=revision,underlying_adapter=OLD if name=='smol' else None,
                  step=step,training_rows=len(rows),train_accuracy=accuracy,training_hash=training_hash,
                  sha256=sha(f),labels=LABELS,token_ids=codes,prompt='{task}\n{text}\nDecision:',trainable=sum(p.numel() for p in params))
        (dest/'decision.json').write_text(json.dumps(info,indent=2))
        return info
    perm=list(range(len(ids)))
    random.Random(851).shuffle(perm)
    bs=16 if name=='qwen' else 32
    steps=math.ceil(len(perm)/bs)
    start=time.monotonic()
    correct=seen=0
    for step in range(1,steps+1):
        sub=perm[(step-1)*bs:step*bs]
        n=max(len(ids[j]) for j in sub)
        x=torch.tensor([ids[j]+[0]*(n-len(ids[j])) for j in sub],device='cuda')
        y=torch.tensor([LABELS.index(rows[j][2]) for j in sub],device='cuda')
        idx=torch.tensor([len(ids[j])-1 for j in sub],device='cuda')
        opt.zero_grad(set_to_none=True)
        opt.param_groups[0]['lr']=.0005*min(1,step/10)*(.2+.8*(1+math.cos(math.pi*step/steps))/2)
        h=model.model(input_ids=x,use_cache=False,return_dict=True).last_hidden_state
        raw=h[torch.arange(len(sub),device='cuda'),idx].float()@readout.T
        loss=nn.functional.cross_entropy(raw,y)
        loss.backward()
        nn.utils.clip_grad_norm_(params,1.,error_if_nonfinite=True)
        opt.step()
        seen+=len(sub)
        correct+=(raw.detach().argmax(1)==y).sum().item()
        if step in (1,steps) or step%25==0:
            print(name,step,steps,round(loss.item(),4),correct,seen,int(time.monotonic()-start),flush=True)
        if step%50==0 or step==steps:snapshot(step,correct/seen)
    assert seen==4766
    with zipfile.ZipFile(str(dest)+'.zip','w') as z:
        for f in ('adapter_model.safetensors','adapter_config.json','decision.json'):z.write(dest/f,f)
    print('Verified',name,sha(str(dest)+'.zip'),flush=True)
if __name__=='__main__':
    src=Path('/content/train.jsonl')
    rows=[json.loads(t) for t in src.read_bytes().splitlines()]
    assert len(rows)==4766 and all(len(row)==3 for row in rows)
    for item in sys.argv[1:] or ['qwen','smol']:
        try:train(item,rows,sha(src))
        except Exception as exc:
            print(item,type(exc).__name__,'line',traceback.extract_tb(exc.__traceback__)[-1].lineno,
                  str(exc).splitlines()[0][:160] if 'http' not in str(exc).lower() else 'download error',flush=True)
        gc.collect()
        torch.cuda.empty_cache()
