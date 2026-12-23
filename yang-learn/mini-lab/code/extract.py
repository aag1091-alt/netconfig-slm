"""Cache per-span 135M embeddings from prompt text only. No answers enter the model."""
import subprocess, json, os, time, resource, sys, hashlib
import numpy as np
from tokenizers import Tokenizer
from make import load,spans,ROOT,canonical
from pathlib import Path
def extract(exe,model,tokenizer,loader=load,locator=spans,prefix=""):
    for p,d in [(model,'ed5fa30c487b282ec156c29062f1222e5c20875a944ac98289dbd242e947f747'),
                (tokenizer,'9ca9acddb6525a194ec8ac7a87f24fbba7232a9a15ffa1af0c1224fcd888e47c')]:
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==d
    tok=Tokenizer.from_file(str(tokenizer))
    args=[str(exe),'-m',str(model),'--pooling','none','--embd-output-format','json','-ngl','0','-t','4','-tb','4','-c','512']
    records=loader()
    # Two distinct prompts per process. The inputs are separate llama.cpp sequences.
    out={}; logs=[]
    for i in range(0,len(records),2):
        tasks=records[i:i+2]
        inputs=[c['prompt'] for c in tasks]
        enc=[tok.encode(s,add_special_tokens=False) for s in inputs]
        assert sum(len(x.ids) for x in enc)<512
        tic=time.perf_counter()
        proc=subprocess.run(args+['-p','\n'.join(inputs)],capture_output=True,check=True)
        elapsed=time.perf_counter()-tic
        vectors=np.array([e['embedding'] for e in json.loads(proc.stdout)['data']],dtype=np.float32)
        assert vectors.shape==(sum(len(x.ids) for x in enc),576),vectors.shape
        assert np.allclose(np.linalg.norm(vectors,axis=1),1,atol=.0001)
        j=0
        for sample,e in zip(tasks,enc):
            ix=[next(k for k,(start,end) in enumerate(e.offsets) if start<m.end()<=end) for m in locator(sample['prompt'])]
            ix.append(len(e.ids)-1)
            out[sample['id']]=vectors[[j+k for k in ix]]
            j+=len(e.ids)
        logs.append(dict(ids=[x['id'] for x in tasks],tokens=[len(x.ids) for x in enc],elapsed=round(elapsed,4),
                         child_maxrss=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss))
        if (i%48)==0:print(i,logs[-1],flush=True)
    np.savez_compressed(ROOT/'data'/(prefix+'vectors.npz'),**out)
    (ROOT/'results'/(prefix+'extraction.json')).write_text(json.dumps(logs,indent=2)+'\n')
if __name__=='__main__':extract(*map(Path,sys.argv[1:]))
