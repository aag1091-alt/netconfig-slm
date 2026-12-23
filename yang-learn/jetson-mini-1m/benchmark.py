"""Offline FP32 greedy decoding, one request at a time."""
import argparse
import hashlib
import json
import math
import os
import platform
import statistics
import time
from pathlib import Path

import numpy as np
import torch
from features import ROOT, args, encode, vocab
from model import Mini


def verify():
    for line in (ROOT / 'SHA256SUMS').read_text().splitlines():
        expected, name = line.split()
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Checksum mismatch for {name}')


def load(device):
    spec = json.loads((ROOT / 'spec.json').read_text())
    net = Mini(**spec['model'])
    with np.load(ROOT / 'mini.npz', allow_pickle=False) as weights:
        net.load_state_dict({k: torch.from_numpy(weights[k]) for k in weights}, strict=True)
    if sum(p.numel() for p in net.parameters()) != spec['parameters']:
        raise ValueError('Incorrect parameter count')
    return net.eval().to(device), vocab(), spec


@torch.inference_mode()
def predict(prompt, net, vocabulary, spec):
    v, tokens = vocabulary
    full = encode(args(prompt)[0], tokens)
    cut = len(full) - full[::-1].index(14)
    ids = [1] + full[:cut] + [2]
    state = full[cut:] + [2]
    if len(full) + 3 + 32 > spec['model']['ctx']:
        raise ValueError('Input too long')
    out = []
    for j in range(32):
        if j == 10:
            ids.extend(state)
        x = torch.tensor([ids], dtype=torch.long, device=net.emb.weight.device)
        k = net(x)[0, -1].argmax().item()
        if k == 3:
            break
        ids.append(k)
        out.append(k)
    else:
        return ''
    if not out:
        return ''
    plan = ''.join(v[k] for k in out[1:])
    if len(out) == 4 and v[out[0]] == '<apply>' and plan == '["ask"]':
        return plan
    return plan if len(out) > 9 and v[out[0]] in ('<cancel>', '<apply>') else ''


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('--device', choices=['cpu', 'cuda'], default='cpu')
    cli.add_argument('--threads', type=int, default=1)
    cli.add_argument('--passes', type=int, default=1)
    cli.add_argument('--smoke', action='store_true')
    cli.add_argument('--out', type=Path, required=True)
    opt = cli.parse_args()
    if min(opt.threads, opt.passes) < 1 or opt.out.exists():
        cli.error('Use positive threads and passes and a new output path')
    verify()
    torch.set_num_threads(opt.threads)
    gpu = opt.device == 'cuda'
    if gpu and not torch.cuda.is_available():
        cli.error('CUDA unavailable in this PyTorch environment')
    if gpu:
        torch.backends.cuda.matmul.allow_tf32 = False
    sync = torch.cuda.synchronize if gpu else lambda: None
    inputs = json.loads((ROOT / 'inputs.json').read_text(encoding='utf8'))
    if opt.smoke:
        inputs = inputs[:8]
    start = time.perf_counter()
    model = load(opt.device)
    sync()
    load_ms = 1000 * (time.perf_counter() - start)
    expected = model[2]['smoke_output_sha256' if opt.smoke else 'windows_output_sha256']

    def timed(p):
        sync()
        start = time.perf_counter()
        s = predict(p, *model)
        sync()
        return s, 1000 * (time.perf_counter() - start)

    first = timed(inputs[0])[1]
    for p in inputs[:8]:
        timed(p)
    hashes, times = [], []
    begin = time.time()
    for _ in range(opt.passes):
        predictions = []
        for p in inputs:
            s, ms = timed(p)
            times.append(ms)
            predictions.append(s)
        payload = json.dumps(predictions, separators=(',', ':')).encode()
        hashes.append(hashlib.sha256(payload).hexdigest())
    end = time.time()
    rss = None
    if platform.system() == 'Linux':
        import resource
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
    report = dict(trial=116, device=opt.device, threads=torch.get_num_threads(),
                  affinity=sorted(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else None,
                  arch=platform.machine(), system=platform.system(), python=platform.python_version(),
                  torch=str(torch.__version__), numpy=np.__version__, cuda=torch.version.cuda,
                  gpu=torch.cuda.get_device_name() if gpu else None,
                  peak_rss_bytes=rss, peak_cuda_allocated_bytes=torch.cuda.max_memory_allocated() if gpu else None,
                  peak_cuda_reserved_bytes=torch.cuda.max_memory_reserved() if gpu else None,
                  load_ms=load_ms, first_ms=first, warmup=8, cases=len(inputs), passes=opt.passes,
                  start_unix=begin, end_unix=end, median_ms=statistics.median(times),
                  p95_ms=sorted(times)[math.ceil(.95 * len(times)) - 1],
                  requests_per_s=1000 * len(times) / sum(times), sha256=hashes,
                  parity=all(h == expected for h in hashes))
    print(json.dumps(report, indent=2))
    opt.out.parent.mkdir(parents=True, exist_ok=True)
    with opt.out.open('x') as f:
        json.dump(dict(report, latency_ms=times), f, indent=2)
    return 0 if report['parity'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
