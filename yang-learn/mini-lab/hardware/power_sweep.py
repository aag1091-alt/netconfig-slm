"""Power-mode sweep of the full pipeline (model, heads, compiler, both schema checks).
Client and model are pinned to cores 0-3. Modes run in the order 0,1,2,2,1,0 to expose drift.
Usage: power_sweep.py TOKENIZER_JSON. Needs sudo rights for nvpmodel, setup.sh builds and data/datamodel.pickle (preview_fast.py)."""
import csv, json, os, pickle, re, statistics as st, subprocess, sys, threading, time, urllib.request
from pathlib import Path
import numpy as np
H = Path.home(); HERE = Path(__file__).resolve().parent; LAB = HERE.parent; LL = H/'edge-bench-work/llama.cpp'
GGUF = H/'edge-bench-work/models/SmolLM2-135M-Instruct-Q4_K_M.gguf'
OUT = HERE/'results/new'; OUT.mkdir(parents=True, exist_ok=True)
sys.setrecursionlimit(100000); sys.path[:0] = [str(LAB/'code'), str(HERE)]
import preview, preview_gpu, preview_warm
from make import ROOT, load
from project import native
from tokenizers import Tokenizer
os.sched_setaffinity(0, set(range(4)))
tok = Tokenizer.from_file(sys.argv[1])
with np.load(ROOT/'results/heads.npz') as f: w = {k: f[k] for k in 'wbuc'}
dm = pickle.loads((ROOT/'data/datamodel.pickle').read_bytes())
cases = [r for r in load() if r['group'] != 'train' and r['id'].split('-')[-1] in ('00', '10')]
base = {r['id']: r for r in map(json.loads, open(ROOT/'results/predictions.jsonl')) if r['method'] == 'schema'}
samples = []; names = {0: '15W', 1: '25W', 2: 'MAXN_SUPER'}
teg = subprocess.Popen(['tegrastats', '--interval', '100'], stdout=subprocess.PIPE, text=True)
def reader():
    for l in teg.stdout:
        m = re.search(r'VDD_IN (\d+)mW', l); t = re.search(r'tj@([\d.]+)C', l)
        if m: samples.append((time.time(), int(m[1])/1000, float(t[1]) if t else None))
threading.Thread(target=reader, daemon=True).start()
def window(a, b):
    s = [x for x in samples if a <= x[0] <= b]
    return st.mean(x[1] for x in s), len(s), max(x[2] or 0 for x in s)
def run(mod, target, passes):
    ts = []; agree = 0; a = time.time()
    for _ in range(passes):
        for r in cases:
            before = native(r['state']); t = time.perf_counter()
            x = mod.infer(before, r['request'], r['instructions'], r['allow'], dm, tok, w, target, GGUF)
            ts.append(time.perf_counter()-t); c = base[r['id']]
            agree += x['plan'] == c['prediction'] and x['decision'] == c['decision'] and x['preview'] == c['after']
    b = time.time(); W, n, tj = window(a, b)
    return dict(n=len(ts), median_s=st.median(ts), p95_s=sorted(ts)[int(np.ceil(.95*len(ts)))-1], mean_s=st.mean(ts),
                watts=W, power_samples=n, joules=W*(b-a)/len(ts), max_tj=tj, agree=agree, times=ts)
def server(build, ngl, port):
    p = subprocess.Popen([str(LL/build/'bin/llama-server'), '-m', str(GGUF), '--embeddings', '--pooling', 'none', '-c', '512',
        '-t', '4', '-tb', '4', '-ngl', str(ngl), '-np', '1', '--port', str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(150):
        try: urllib.request.urlopen(f'http://127.0.0.1:{port}/health', timeout=1); return p
        except Exception: time.sleep(.2)
    p.kill(); raise RuntimeError('server did not start')
res = []
try:
    for k, mode in enumerate([0, 1, 2, 2, 1, 0]):
        subprocess.run(['sudo', '-n', '/usr/sbin/nvpmodel', '-m', str(mode)], check=True, stdin=subprocess.DEVNULL)
        q = subprocess.run(['nvpmodel', '-q'], capture_output=True, text=True).stdout.split()
        assert q[-1] == str(mode), q
        time.sleep(10); a = time.time(); time.sleep(15); idle = window(a, time.time())[0]
        def rec(cfg, d):
            d.update(block=k, mode=names[mode], config=cfg, idle_w=idle, load1=os.getloadavg()[0]); res.append(d)
            print(k, names[mode], cfg, 'median %.3f p95 %.3f W %.2f idle %.2f J %.2f tj %.0f agree %d/%d' % (
                d['median_s'], d['p95_s'], d['watts'], idle, d['joules'], d['max_tj'], d['agree'], d['n']), flush=True)
            (OUT/'power_sweep.json').write_text(json.dumps(res, indent=1))
        rec('cpu4_cold', run(preview, LL/'build-cpu/bin/llama-embedding', 1))
        rec('gpu_cold', run(preview_gpu, LL/'build-cuda/bin/llama-embedding', 1))
        for cfg, build, ngl, port, n in [('cpu4_warm', 'build-cpu', 0, 8091, 2), ('gpu_warm', 'build-cuda', 99, 8092, 8)]:
            p = server(build, ngl, port)
            try:
                url = Path(f'http://127.0.0.1:{port}')  # preview_warm expects the Path-collapsed form
                for r in cases[:4]: preview_warm.infer(native(r['state']), r['request'], r['instructions'], r['allow'], dm, tok, w, url, GGUF)
                rec(cfg, run(preview_warm, url, n))
            finally: p.terminate(); p.wait()
finally:
    subprocess.run(['sudo', '-n', '/usr/sbin/nvpmodel', '-m', '2'], stdin=subprocess.DEVNULL); teg.terminate()
    print('RESTORED', subprocess.run(['nvpmodel', '-q'], capture_output=True, text=True).stdout.split(), flush=True)
