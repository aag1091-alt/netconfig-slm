"""Post-hoc diagnostic. Disable attention updates on a fresh in-memory copy."""
import argparse
from pathlib import Path
import sys

from compare import delta, write_csv
from run import prepare, infer
from score import score
from suite import cases


def diagnose(builds, load, path):
    import torch
    rows = cases()
    objects = {k:prepare(c.request) for k,c in rows.items()}
    def collect(engine):
        return {k:infer(engine,o)[0] for k,o in objects.items()}
    report = []
    for name in builds:
        engine = load(name)
        original = collect(engine)
        alt = load(name)
        # Leave the embedding table, tied readout and frozen base intact.
        with torch.no_grad():
            for update in alt.net.tune["qkv"]:
                update.up.weight.zero_()
        alt.pick.cache_clear()
        disabled = collect(alt)
        assert collect(engine) == original
        for group in ("all","switch","policy"):
            sub = {k:c for k,c in rows.items() if group=="all" or group==c.request["task"]}
            on, off = [score(sub,a) for a in (original, disabled)]
            diff = delta(sub,original,disabled)
            assert on["correct"]-off["correct"] == diff["wins"]-diff["losses"]
            report.append(dict(system=engine.cfg["key"],domain=group,total=len(sub),
                               on=on["correct"],off=off["correct"],
                               pairs_on=on["both"],pairs_off=off["both"],**diff))
        print(engine.cfg["key"],report[-3]["on"],report[-3]["off"],flush=True)
    write_csv(path,report)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("runner",type=Path)
    p.add_argument("report",type=Path)
    p.add_argument("builds",nargs="+")
    args = p.parse_args()
    sys.path.insert(0,str(args.runner.resolve(strict=True)))
    from engine import Engine
    diagnose(args.builds,Engine,args.report)
