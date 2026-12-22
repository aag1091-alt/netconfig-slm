#!/usr/bin/env python3
"""Edge latency / memory / energy benchmark for the SmolLM2-135M encoder path.

Measures the model-side cost of one request the way the draft does: a fresh
llama.cpp process per request that returns unit-normalized last-layer hidden
states for every prompt token (pooling none, L2 norm), 512-token context.

For each core count N, the process is pinned to cores 0..N-1 and run with N
threads, which mimics a fixed vCPU allotment such as the C9350's 4-vCPU
app-hosting slice. Power is read from tegrastats on Jetson (VDD_IN rail).

Standard library only. Python 3.8+.
"""
import argparse
import csv
import json
import os
import platform
import random
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

MODEL_NAME = "SmolLM2-135M-Instruct-Q4_K_M.gguf"

# ---------------------------------------------------------------- prompts
TARGET_VERBS = ["Apply the desk profile to", "Work on", "Set up", "Configure"]
PROTECT_VERBS = ["and skip", "but preserve the settings on", "and leave alone", "without touching"]


def synth_prompts(n, seed=7):
    """Switch-style prompts shaped like the draft's worked example (Sec. III-D):
    user request + feature instructions + compact state of two interfaces.
    About 110-130 tokens each, close to the draft's ~116 tokens/row.
    Replace with the real pipeline prompts via --prompts when available."""
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        a, b = rng.sample(range(33, 49), 2)
        data, voice, cur = rng.sample(range(100, 999), 3)
        desc = f"LAB-{rng.randint(100, 999)}"
        old = rng.choice([desc, f"OLD-{rng.randint(100, 999)}"])
        out.append(
            f"Request: {rng.choice(TARGET_VERBS)} Gi1/0/{a} {rng.choice(PROTECT_VERBS)} Gi1/0/{b}.\n"
            f"Instructions: access data VLAN {data}; voice VLAN {voice}; "
            f"description \"{desc}\"; administratively disabled.\n"
            f"State: interface Gi1/0/{a} shutdown=true description=\"{old}\" "
            f"access_vlan={cur} voice_vlan={voice}; "
            f"interface Gi1/0/{b} shutdown=false description=\"UPLINK-{rng.randint(10, 99)}\" "
            f"access_vlan={rng.randint(100, 999)} voice_vlan={rng.randint(100, 999)}.\n"
            f"Permission to replace existing values: {rng.choice(['granted', 'denied'])}."
        )
    return out


def load_prompts(path):
    p = Path(path)
    if p.suffix == ".jsonl":
        rows = [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
        return [r["prompt"] if isinstance(r, dict) else str(r) for r in rows]
    return [l for l in p.read_text().split("\n\n") if l.strip()]


# ---------------------------------------------------------------- power
class TegraPower:
    """Samples VDD_IN (total board input power, mW) from tegrastats."""

    RX = re.compile(r"VDD_IN (\d+)mW")

    def __init__(self, interval_ms=100):
        self.samples = []  # (t, watts)
        self.proc = subprocess.Popen(
            ["tegrastats", "--interval", str(interval_ms)],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        self.th = threading.Thread(target=self._read, daemon=True)
        self.th.start()

    def _read(self):
        for line in self.proc.stdout:
            m = self.RX.search(line)
            if m:
                self.samples.append((time.time(), int(m.group(1)) / 1000.0))

    def mean_watts(self, t0, t1):
        xs = [w for t, w in self.samples if t0 <= t <= t1]
        return statistics.mean(xs) if xs else None

    def stop(self):
        self.proc.terminate()
        try:
            self.proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            self.proc.kill()


# ---------------------------------------------------------------- helpers
def sh(cmd):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception as e:  # noqa: BLE001
        return f"error: {e}"


def sysinfo(args, bin_dir):
    info = {
        "label": args.label,
        "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "platform": platform.platform(),
        "machine": platform.machine(),
        "cpu_count": os.cpu_count(),
        "cpu_model": sh("lscpu | grep -E 'Model name|Vendor ID' | head -2"),
        "mem": sh("free -m | head -2"),
        "llama_cpp_commit": sh(f"git -C {bin_dir.parents[1]} rev-parse HEAD"),
        "backend": args.backend,
    }
    if Path("/etc/nv_tegra_release").exists():
        info["tegra_release"] = Path("/etc/nv_tegra_release").read_text().strip()
        info["nvpmodel"] = sh("nvpmodel -q 2>/dev/null")
        info["jetson_clocks"] = sh("sudo -n jetson_clocks --show 2>/dev/null | head -5")
    if shutil.which("vcgencmd"):
        info["pi_model"] = sh("cat /proc/device-tree/model")
        info["throttled_before"] = sh("vcgencmd get_throttled")
        info["temp_before"] = sh("vcgencmd measure_temp")
    return info


def nearest_rank(xs, p):
    s = sorted(xs)
    k = max(1, -(-len(s) * p // 100))  # ceil(n*p/100)
    return s[int(k) - 1]


def run_one(bin_path, model, prompt, threads, cores, ngl, out_dir, idx):
    """One request = one fresh process. Returns wall s, peak RSS MiB, token rows."""
    emb_file = out_dir / f"emb_{idx:03d}.txt"
    cmd = [str(bin_path), "-m", str(model), "-p", prompt,
           "--pooling", "none", "--embd-normalize", "2",
           "-c", "512", "-b", "512", "-t", str(threads), "--no-warmup",
           "-ngl", str(ngl), "--embd-output-format", "array",
           "--embd-separator", "<#no-split#>"]  # keep the prompt as one sequence

    def pin():
        if cores is not None and hasattr(os, "sched_setaffinity"):
            os.sched_setaffinity(0, cores)

    with open(emb_file, "w") as fo, open(out_dir / "stderr.log", "a") as fe:
        t0 = time.time()
        p0 = time.perf_counter()
        proc = subprocess.Popen(cmd, stdout=fo, stderr=fe, preexec_fn=pin)
        _, status, ru = os.wait4(proc.pid, 0)
        wall = time.perf_counter() - p0
        t1 = time.time()
    if os.waitstatus_to_exitcode(status) if hasattr(os, "waitstatus_to_exitcode") else status:
        raise RuntimeError(f"llama-embedding failed (see {out_dir/'stderr.log'})")
    # Parse the full vectors back, as the pipeline would; rows = prompt tokens.
    txt = emb_file.read_text()
    vecs = json.loads(txt[txt.index("[["):txt.rindex("]]") + 2])
    rows = len(vecs)
    if rows == 0 or len(vecs[0]) != 576:
        raise RuntimeError(f"unexpected embedding shape in {emb_file}")
    if idx > 1:
        emb_file.unlink()  # keep only the first output as a sample
    rss_mib = ru.ru_maxrss / 1024.0  # Linux reports kB
    return wall, rss_mib, rows, t0, t1


def run_llama_bench(bench_path, model, thread_list, ngl, out_dir):
    cmd = [str(bench_path), "-m", str(model), "-p", "128", "-n", "0",
           "-t", ",".join(map(str, thread_list)), "-r", "5", "-ngl", str(ngl), "-o", "json"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    (out_dir / "llama_bench.json").write_text(r.stdout)
    (out_dir / "llama_bench.stderr.log").write_text(r.stderr)
    try:
        return [{"threads": x["n_threads"], "pp128_tok_s": round(x["avg_ts"], 1)} for x in json.loads(r.stdout)]
    except Exception:  # noqa: BLE001
        return []


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--work", default=str(Path.home() / "edge-bench-work"), help="dir used by setup.sh")
    ap.add_argument("--label", required=True, help="e.g. orin-maxn-cpu, pi3b-cpu")
    ap.add_argument("--backend", choices=["cpu", "cuda"], default="cpu")
    ap.add_argument("--threads", default=None, help="comma list; default 1,2,4 (+6 on 6-core boards)")
    ap.add_argument("--requests", type=int, default=32, help="requests per core count (draft used 32)")
    ap.add_argument("--prompts", default=None, help="optional .jsonl ({'prompt':...}) or blank-line separated .txt")
    ap.add_argument("--idle-seconds", type=float, default=10, help="idle power baseline length (Jetson)")
    ap.add_argument("--no-pin", action="store_true", help="do not pin to cores 0..N-1")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    work = Path(args.work).expanduser()
    build = "build-cuda" if args.backend == "cuda" else "build-cpu"
    bin_dir = work / "llama.cpp" / build / "bin"
    emb_bin, bench_bin = bin_dir / "llama-embedding", bin_dir / "llama-bench"
    model = work / "models" / MODEL_NAME
    for f in (emb_bin, bench_bin, model):
        if not f.exists():
            sys.exit(f"missing {f}: run setup.sh first")
    ngl = 99 if args.backend == "cuda" else 0

    ncpu = os.cpu_count() or 1
    if args.threads:
        thread_list = [int(x) for x in args.threads.split(",")]
    else:
        thread_list = [t for t in (1, 2, 4, 6) if t <= ncpu]

    prompts = load_prompts(args.prompts) if args.prompts else synth_prompts(args.requests)
    prompts = (prompts * (args.requests // len(prompts) + 1))[: args.requests]

    out = Path(args.out or Path(__file__).resolve().parent / "results" / args.label)
    out.mkdir(parents=True, exist_ok=True)
    info = sysinfo(args, bin_dir)
    info["n_prompts"] = len(prompts)
    info["prompt_source"] = args.prompts or "synthetic (bench.py synth_prompts, seed 7)"
    (out / "prompts_used.json").write_text(json.dumps(prompts, indent=1))

    power = TegraPower() if shutil.which("tegrastats") else None
    idle_w = None
    if power:
        print(f"Measuring idle power for {args.idle_seconds:.0f} s ...")
        t0 = time.time()
        time.sleep(args.idle_seconds)
        idle_w = power.mean_watts(t0, time.time())
        info["idle_watts"] = idle_w

    rows, summary = [], []
    try:
        for n in thread_list:
            cores = None if args.no_pin else set(range(n))
            d = out / f"t{n}"
            d.mkdir(exist_ok=True)
            print(f"== {args.label}: {n} thread(s), {len(prompts)} requests")
            walls, rsss, joules = [], [], []
            for i, prompt in enumerate(prompts, 1):
                wall, rss, ntok, t0, t1 = run_one(emb_bin, model, prompt, n, cores, ngl, d, i)
                w = power.mean_watts(t0, t1) if power else None
                e = w * wall if w is not None else None
                rows.append({"label": args.label, "threads": n, "req": i, "wall_s": round(wall, 4),
                             "peak_rss_mib": round(rss, 1), "token_rows": ntok,
                             "board_w": None if w is None else round(w, 3),
                             "energy_j": None if e is None else round(e, 4)})
                walls.append(wall); rsss.append(rss)
                if e is not None:
                    joules.append(e)
                print(f"  req {i:2d}: {wall:6.3f} s  {rss:6.1f} MiB  {ntok} tok"
                      + (f"  {w:5.2f} W" if w is not None else ""))
            warm = walls[1:] or walls
            s = {"threads": n, "first_call_s": round(walls[0], 3),
                 "median_s": round(statistics.median(warm), 3),
                 "p95_s": round(nearest_rank(warm, 95), 3),
                 "peak_rss_mib": round(max(rsss), 1)}
            if joules:
                s["median_energy_j"] = round(statistics.median(joules[1:] or joules), 3)
                if idle_w is not None:
                    above = [j - idle_w * wv for j, wv in zip(joules[1:], warm)] or [0]
                    s["median_energy_above_idle_j"] = round(statistics.median(above), 3)
            summary.append(s)
    finally:
        if power:
            power.stop()

    print("== llama-bench (prompt processing, 128 tokens, 5 reps)")
    info["llama_bench"] = run_llama_bench(bench_bin, model, thread_list, ngl, out)
    if shutil.which("vcgencmd"):
        info["throttled_after"] = sh("vcgencmd get_throttled")
        info["temp_after"] = sh("vcgencmd measure_temp")

    with open(out / "requests.csv", "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        wr.writeheader(); wr.writerows(rows)
    (out / "summary.json").write_text(json.dumps({"system": info, "results": summary}, indent=2))

    print(f"\nResults for {args.label} (warm stats exclude the first call)")
    print("| threads | first call s | median s | p95 s | peak RSS MiB | median J/request |")
    print("|---|---|---|---|---|---|")
    for s in summary:
        print(f"| {s['threads']} | {s['first_call_s']} | {s['median_s']} | {s['p95_s']} | "
              f"{s['peak_rss_mib']} | {s.get('median_energy_j', 'n/a')} |")
    for b in info["llama_bench"]:
        print(f"llama-bench pp128 @ {b['threads']} threads: {b['pp128_tok_s']} tok/s")
    print(f"\nSaved to {out}")


if __name__ == "__main__":
    main()
