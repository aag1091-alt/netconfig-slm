"""Compare a clean, successful rebuild with the published dashboard snapshot."""
import hashlib
import json
from pathlib import Path
import sys


def read(p):
    return json.loads(p.read_bytes())


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("Run with assertions enabled and the path to a gh-pages checkout")
site = Path(sys.argv[1])
audit = read(site / "rebuild/audit-public.json")
baseline = site / "data/coverage-v371.json"
published = site / "data/coverage.json"
assert sha(baseline) == sha(Path("pinned.json")) == audit["baseline"]
assert sha(published) == audit["current"]
supplement = Path("build/yang-learn/corpus/train_v372_additions.jsonl")
assert sha(supplement) == audit["supplement"]
rebuilt = read(Path("build/coverage/data/coverage.json"))
expected = read(published)
for doc in (rebuilt, expected):
    doc["meta"].pop("generated_at", None)
assert rebuilt == expected == read(Path("direct.json"))
del rebuilt, expected
files = []
rows = []
with supplement.open("rb") as handle:
    for line in handle:
        record = json.loads(line)
        assert record["id"] == f"V372-PM-{len(rows)+1:06d}"
        points = []
        for item in json.loads(record["completion"])["definitions"]:
            name = item["file"]
            if name not in files:
                files.append(name)
            points.append([files.index(name), item["line"]])
        rows.append(points)
assert len(rows) == 81254 and sum(map(len, rows)) == 81376
assert read(site / "data/declarations.json") == {"files": files, "rows": rows}
print("Published reports and all declaration links match the rebuilt evidence.")
