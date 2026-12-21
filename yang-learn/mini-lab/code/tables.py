"""Check saved-head replay against the manuscripts and report fresh fit differences."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ("paper/main.tex", "conference/paper/main.tex")


def verify_manifest(name):
    for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
        digest, path = line.split("  ", 1)
        with (ROOT / path).open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != digest:
                raise SystemExit(f"Checksum mismatch in {path}")


def tables(scores):
    initial = {}
    for domain, one, four, groups in (
        ("Switch", "scores", "net_varied_scores", ("familiar", "composed", "reworded")),
        ("Camera", "photo_scores", "photo_varied_scores", ("familiar", "reworded")),
    ):
        for group in groups:
            name = "combined" if group == "composed" else group
            cells = []
            for method in ("schema", "local"):
                for key in (one, four):
                    counts = scores[key][method]["per_group"]
                    prefix = key.removesuffix("scores")
                    with (ROOT / "results" / (prefix + "predictions.jsonl")).open(encoding="utf-8") as f:
                        sizes = Counter(r["group"] for r in map(json.loads, f) if r["method"] == method)
                    cells.append(f"{counts[group]}/{sizes[group]}")
            initial[f"{domain} {name}"] = cells

    follow = [scores[f"{task}_stress_{recipe}_scores"]
              for task in ("net", "photo") for recipe in ("single", "varied")]
    names = ("Short field labels", "Explanatory wording", "Identifiers first", "Polite requests")
    fresh = {name: [s["schema"]["per_group"][f"style{i}"] for s in follow]
             for i, name in enumerate(names)}
    for label, method in (("Total", "schema"), ("Lexical control", "local")):
        assert all(s[method]["n"] == 192 for s in follow)
        fresh[f"{label} / 192"] = [s[method]["strict"] for s in follow]
    return {"initial": initial, "fresh": fresh}


def check_rows(label, rows):
    expected = [[name, *map(str, cells)] for name, cells in rows.items()]
    for source in SOURCES:
        text = (ROOT / source).read_text(encoding="utf-8")
        block = text.split(r"\label{tab:" + label + "}", 1)[1].split(r"\end{tabular}", 1)[0]
        actual = [[cell.strip() for cell in line.strip()[:-2].split("&")]
                  for line in block.splitlines() if line.strip().endswith("\\\\")
                  and "&" in line and line.split("&")[1].strip()[:1].isdigit()]
        if actual != expected:
            raise SystemExit(f"Mismatch in {source}, {label}: {actual} vs {expected}")
    for row in expected:
        print(" & ".join(row) + r"\\")


def compare():
    import reproduce as lab
    import numpy as np

    results = {}
    for domain, module, task in (("net", lab.make, lab.score.SPEC),
                                 ("photo", lab.photos, lab.score_photos.SPEC)):
        rows = module.load()
        assert rows == list(module.dataset())
        dev = [r for r in rows if r["group"] != "train"]
        follow = lab.stress.render(module)
        assert follow == read_rows("data", domain + "_stress")
        base = lab.saved("data", task.prefix + "vectors.npz")
        later = lab.saved("data", domain + "_stress_vectors.npz")
        for recipe in ("single", "varied"):
            prefix = task.prefix if recipe == "single" else domain + "_varied_"
            if recipe == "single":
                train = [r for r in rows if r["group"] == "train"]
                vectors = base
            else:
                train = lab.variety.varied(module)
                assert train == read_rows("data", domain + "_varied")
                vectors = lab.saved("data", prefix + "vectors.npz")
            assert {r["prompt"] for r in train}.isdisjoint(r["prompt"] for r in dev + follow)
            fit = lab.fit(task, train, vectors)
            saved = lab.saved("results", prefix + "heads.npz")
            assert fit.keys() == saved.keys()
            for key in fit:
                if key == "vocab":
                    assert list(fit[key]) == list(saved[key])
                else:
                    np.testing.assert_allclose(fit[key], saved[key], atol=1e-8, rtol=1e-8)
            for cases, features, name in ((dev, base, prefix),
                                          (follow, later, f"{domain}_stress_{recipe}_")):
                archived = read_rows("results", name + "predictions")
                frozen = list(lab.replay(task, cases, features, saved))
                fresh = list(lab.replay(task, cases, features, fit))
                assert frozen == archived, name
                assert lab.summary(frozen) == json.loads(
                    (ROOT / "results" / (name + "scores.json")).read_text())
                tab = {}
                for method in ("schema", "local", "raw"):
                    old = [r for r in frozen if r["method"] == method]
                    new = [r for r in fresh if r["method"] == method]
                    assert [r["id"] for r in old] == [r["id"] for r in new]
                    changed = sum(a != b for a, b in zip(old, new, strict=True))
                    fields = ("strict", "decision_state", "wrong_protected",
                              "wrong_preview", "forbidden_effect")
                    stats = {key: sum(int(r[key]) for r in old) for key in fields}
                    stats["n"] = len(old)
                    stats["per_group"] = {group: sum(r["strict"] for r in old if r["group"] == group)
                                          for group in {r["group"] for r in old}}
                    tab[method] = stats
                    if changed:
                        print(f"REFIT DIFFERENCE {name}{method}: {changed} records, "
                              f"strict {stats['strict']} -> {sum(r['strict'] for r in new)}, "
                              f"wrong previews {stats['wrong_preview']} -> {sum(r['wrong_preview'] for r in new)}")
                results[name + "scores"] = tab
    return results


def read_rows(folder, stem):
    with (ROOT / folder / (stem + ".jsonl")).open(encoding="utf-8") as f:
        return list(map(json.loads, f))


if __name__ == "__main__":
    if sys.version_info < (3, 11) or not __debug__:
        raise SystemExit("Use Python 3.11+ with assertions enabled.")
    verify_manifest("SHA256SUMS")
    verify_manifest("data/frozen.sha256")
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    scores = compare()
    assert scores == json.loads((ROOT / "results/aggregate.json").read_text())
    audit = subprocess.check_output([sys.executable, "-B", "-X", "utf8",
                                     "conference/audit.py", "."], cwd=ROOT)
    assert json.loads(audit) == json.loads((ROOT / "conference/audit.json").read_text())
    for number, (label, rows) in zip(("III", "IV"), tables(scores).items(), strict=True):
        print(f"\nTable {number}")
        check_rows(label, rows)
    print("PASS: both manuscripts match saved-head replay and the saved audit agrees.")
