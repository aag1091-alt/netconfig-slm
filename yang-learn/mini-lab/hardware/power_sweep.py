"""Power-mode sweep of the full pipeline (model, heads, compiler, both schema checks).

Two samples of 32 switch cases come from the same 16 diagnostic blocks:
  unchanged  cases 00 and 10 of each block. The reference keeps the state or asks.
  edit       cases 03 and 11 of each block. The reference changes the state.
Cases are chosen by position, never by the model's answer. Every request is compared with
the saved batch prediction (agreement) and, separately, with the reference (strict correctness).

Client and model are pinned to cores 0-3. By default the unchanged sample runs in power modes
0,1,2,2,1,0, so drift would show. With two samples their requests alternate, so both see the
same conditions; latency is then given per sample, and power for the whole mixed run.
Each resident server must start on a free port, and its process must own that port.

Usage: power_sweep.py TOKENIZER_JSON [--modes 2] [--samples unchanged edit] [--cases 16] [--passes 1]
Needs sudo rights for nvpmodel, setup.sh builds and data/datamodel.pickle (preview_fast.py).
"""
import argparse, json, math, os, pickle, re, socket, statistics as st, subprocess, sys, threading, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
LLAMA = Path.home() / 'edge-bench-work/llama.cpp'
GGUF = Path.home() / 'edge-bench-work/models/SmolLM2-135M-Instruct-Q4_K_M.gguf'
OUT = HERE / 'results/new'
MODES = {0: '15W', 1: '25W', 2: 'MAXN_SUPER'}
SAMPLES = {'unchanged': ('00', '10'), 'edit': ('03', '11')}
SERVERS = [('cpu4_warm', 'build-cpu', 0, 8091, 2), ('gpu_warm', 'build-cuda', 99, 8092, 8)]


def require_free_port(port):
    """Refuse a port that anything already uses, so an old server cannot answer for a new one."""
    with socket.socket() as s:
        s.settimeout(1)
        if s.connect_ex(('127.0.0.1', port)) == 0:
            raise RuntimeError(f'port {port} is already in use: stop that server first')
    with socket.socket() as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind(('127.0.0.1', port))
        except OSError as e:
            raise RuntimeError(f'port {port} is already in use: {e}') from None


def listener_inodes(port):
    rows = [l.split() for l in Path('/proc/net/tcp').read_text().splitlines()[1:]]
    return {r[9] for r in rows if r[3] == '0A' and int(r[1].split(':')[1], 16) == port}


def owns_port(pid, port):
    wanted = {f'socket:[{i}]' for i in listener_inodes(port)}
    for fd in Path(f'/proc/{pid}/fd').iterdir():
        try:
            if os.readlink(fd) in wanted:
                return True
        except OSError:
            pass
    return False


def stop(p):
    if p.poll() is None:
        p.terminate()
        try:
            p.wait(10)
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait()


def server(exe, ngl, port, timeout=30):
    require_free_port(port)
    p = subprocess.Popen([str(exe), '-m', str(GGUF), '--embeddings', '--pooling', 'none', '-c', '512',
                          '-t', '4', '-tb', '4', '-ngl', str(ngl), '-np', '1', '--port', str(port)],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        end = time.time() + timeout
        while time.time() < end:
            if p.poll() is not None:
                raise RuntimeError(f'server exited with code {p.returncode}')
            try:
                urllib.request.urlopen(f'http://127.0.0.1:{port}/health', timeout=1).read()
            except OSError:
                time.sleep(.2)
                continue
            if p.poll() is None and owns_port(p.pid, port):
                return p
            raise RuntimeError(f'port {port} is answered by a process other than the new server')
        raise RuntimeError('server did not become healthy in time')
    except BaseException:
        stop(p)
        raise


def status_kib(pid):
    """VmHWM (peak RSS) and VmRSS from /proc/PID/status, in KiB."""
    text = Path(f'/proc/{pid}/status').read_text()
    return {k: int(re.search(k + r':\s+(\d+) kB', text)[1]) for k in ('VmHWM', 'VmRSS')}


def available_kib():
    return int(re.search(r'MemAvailable:\s+(\d+)', Path('/proc/meminfo').read_text())[1])


def nearest_rank(xs, p):
    return sorted(xs)[math.ceil(p * len(xs)) - 1]


class Power:
    def __init__(self):
        self.rows = []
        self.p = subprocess.Popen(['tegrastats', '--interval', '100'], stdout=subprocess.PIPE, text=True)
        threading.Thread(target=self.read, daemon=True).start()

    def read(self):
        for line in self.p.stdout:
            m, t = re.search(r'VDD_IN (\d+)mW', line), re.search(r'tj@([\d.]+)C', line)
            if m:
                self.rows.append((time.time(), int(m[1]) / 1000, float(t[1]) if t else 0))

    def window(self, a, b):
        s = [x for x in self.rows if a <= x[0] <= b]
        return dict(watts=st.mean(x[1] for x in s), power_samples=len(s), max_tj=max(x[2] for x in s))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tokenizer')
    ap.add_argument('--modes', type=int, nargs='+', default=[0, 1, 2, 2, 1, 0], choices=MODES)
    ap.add_argument('--samples', nargs='+', default=['unchanged'], choices=SAMPLES)
    ap.add_argument('--cases', type=int, default=32, choices=(16, 32), help='cases per sample, except gpu_warm (always 32)')
    ap.add_argument('--passes', type=int, help='passes over the cases with a resident server')
    ap.add_argument('--out', default='power_sweep.json')
    args = ap.parse_args()
    for *_, port, _ in SERVERS:
        require_free_port(port)
    OUT.mkdir(parents=True, exist_ok=True)
    sys.setrecursionlimit(100000)
    sys.path[:0] = [str(LAB / 'code'), str(HERE)]
    import numpy as np
    import preview, preview_gpu, preview_warm
    from make import ROOT, load
    from project import native
    from tokenizers import Tokenizer
    os.sched_setaffinity(0, set(range(4)))
    tok = Tokenizer.from_file(args.tokenizer)
    with np.load(ROOT / 'results/heads.npz') as f:
        w = {k: f[k] for k in 'wbuc'}
    dm = pickle.loads((ROOT / 'data/datamodel.pickle').read_bytes())
    rows = [r for r in load() if r['group'] != 'train']
    cases = {name: [r for r in rows if r['id'].split('-')[-1] in ends] for name, ends in SAMPLES.items()}
    assert all(len(v) == 32 for v in cases.values())
    assert all((r['decision'] == 'edit') == (name == 'edit') for name, v in cases.items() for r in v)
    base = {r['id']: r for r in map(json.loads, open(ROOT / 'results/predictions.jsonl')) if r['method'] == 'schema'}
    power, res = Power(), []

    def run(mod, target, passes, per_sample):
        # Half a sample takes one case per block and alternates between its two positions.
        chosen = [[r for i, r in enumerate(cases[name]) if per_sample == 32 or i % 4 in (0, 3)] for name in args.samples]
        mixed = [(name, r) for group in zip(*chosen) for name, r in zip(args.samples, group)]
        out, a = {name: [] for name in args.samples}, time.time()
        for _ in range(passes):
            for name, r in mixed:
                before = native(r['state'])
                t = time.perf_counter()
                x = mod.infer(before, r['request'], r['instructions'], r['allow'], dm, tok, w, target, GGUF)
                sec = time.perf_counter() - t
                c = base[r['id']]
                out[name].append(dict(
                    id=r['id'], seconds=round(sec, 5), decision=x['decision'], changed=x['preview'] != r['state'],
                    agrees_with_batch=x['plan'] == c['prediction'] and x['decision'] == c['decision'] and x['preview'] == c['after'],
                    matches_reference=x['plan'] == dict(port=r['target'], protected=r['protected'], goals=r['goals'])
                    and x['decision'] == r['decision'] and x['preview'] == r['expected']))
        b = time.time()
        d = power.window(a, b)
        d['joules'] = d['watts'] * (b - a) / (passes * len(mixed))
        d['samples'] = {}
        for name, q in out.items():
            ts = [x['seconds'] for x in q]
            good = [x['seconds'] for x in q if x['matches_reference'] and x['changed']]
            d['samples'][name] = dict(
                n=len(q), median_s=st.median(ts), p95_s=nearest_rank(ts, .95), mean_s=st.mean(ts),
                agree=sum(x['agrees_with_batch'] for x in q), strict=sum(x['matches_reference'] for x in q),
                successful_edits=len(good), successful_edit_median_s=st.median(good) if good else None, requests=q)
        return d

    try:
        for k, mode in enumerate(args.modes):
            subprocess.run(['sudo', '-n', '/usr/sbin/nvpmodel', '-m', str(mode)], check=True, stdin=subprocess.DEVNULL)
            q = subprocess.run(['nvpmodel', '-q'], capture_output=True, text=True).stdout.split()
            assert q[-1] == str(mode), q
            time.sleep(10)
            a = time.time()
            time.sleep(10)
            idle = power.window(a, time.time())['watts']

            def record(cfg, d, **extra):
                d.update(block=k, mode=MODES[mode], config=cfg, idle_w=idle, **extra)
                res.append(d)
                print(k, MODES[mode], cfg, 'W %.2f J %.2f' % (d['watts'], d['joules']), extra, flush=True)
                for name, q in d['samples'].items():
                    print('  %s median %.3f p95 %.3f agree %d strict %d edits %d of %d' % (
                        name, q['median_s'], q['p95_s'], q['agree'], q['strict'], q['successful_edits'], q['n']), flush=True)
                (OUT / args.out).write_text(json.dumps(res, indent=1) + '\n')

            record('cpu4_cold', run(preview, LLAMA / 'build-cpu/bin/llama-embedding', 1, args.cases))
            record('gpu_cold', run(preview_gpu, LLAMA / 'build-cuda/bin/llama-embedding', 1, args.cases))
            for cfg, build, ngl, port, passes in SERVERS:
                free = available_kib()
                p = server(LLAMA / build / 'bin/llama-server', ngl, port)
                try:
                    url = Path(f'http://127.0.0.1:{port}')  # preview_warm expects the Path-collapsed form
                    for r in cases['unchanged'][:4]:
                        preview_warm.infer(native(r['state']), r['request'], r['instructions'], r['allow'], dm, tok, w, url, GGUF)
                    d = run(preview_warm, url, args.passes or passes, 32 if ngl else args.cases)
                    if p.poll() is not None or not owns_port(p.pid, port):
                        raise RuntimeError('the measured server is gone')
                    record(cfg, d, server_pid=p.pid, server_kib=status_kib(p.pid),
                           client_kib=status_kib(os.getpid()), board_memory_used_kib=free - available_kib())
                finally:
                    stop(p)
    finally:
        subprocess.run(['sudo', '-n', '/usr/sbin/nvpmodel', '-m', '2'], stdin=subprocess.DEVNULL)
        power.p.terminate()
        print('RESTORED', subprocess.run(['nvpmodel', '-q'], capture_output=True, text=True).stdout.split(), flush=True)


if __name__ == '__main__':
    main()
