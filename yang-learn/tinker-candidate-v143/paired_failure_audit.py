#!/usr/bin/env python3
"""Paired-failure audit scripts for the v143 candidate (see PAIRED_FAILURE_AUDIT.md).
Analysis only: reads existing generations/scores; no sampling, no training.
Sections were run as separate fragments; concatenated here for the record."""

# ======================= fragment: audit_v143.py =======================
#!/usr/bin/env python3
"""Paired-failure audit for the v143 candidate vs v71 (full) and
v98 (candidate). Analysis only; reads existing generations/scores.
No sampling, no training, sealed holdouts untouched."""
import json, sys, ipaddress
from pathlib import Path
from collections import Counter, defaultdict

YL = Path.home() / "workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn"
TB = YL / "tinker-bench"
ST = YL / "skill-tranche"
NCE = YL.parent.parent / "benchmarks" / "netconfeval"
sys.path.insert(0, str(YL))
from score_bench import extract_json  # noqa: E402

def load_json(p):
    return json.loads(Path(p).read_text())

def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]

def load_gens(p):
    return {r["id"]: r for r in load_jsonl(p)}

OUT = {}
def sec(name):
    print("\n" + "=" * 78)
    print(name)
    print("=" * 78)

# ---------------------------------------------------------------- S1: bench
sec("S1 bench214 + bench v1 paired diffs")
arms214 = {
    "v71": load_json(TB / "scores_bench214_full.json"),
    "v98": load_json(TB / "scores_bench214_candidate.json"),
    "v143": load_json(TB / "scores_bench214_v143.json"),
}
pass214 = {a: {r["id"] for r in d["rows"] if r["pass"]} for a, d in arms214.items()}
fam214 = {r["id"]: r["family"] for r in arms214["v143"]["rows"]}
allids214 = [r["id"] for r in arms214["v143"]["rows"]]
for a, s in pass214.items():
    print(f"bench214 {a}: pass {len(s)}")
venn = Counter()
for i in allids214:
    key = "".join("P" if i in pass214[a] else "F" for a in ("v71", "v98", "v143"))
    venn[key] += 1
print("bench214 Venn (v71,v98,v143):", dict(venn))
def churn(base, other="v143", ids=allids214, passmap=pass214, fammap=fam214):
    gains = sorted(i for i in ids if i in passmap[other] and i not in passmap[base])
    losses = sorted(i for i in ids if i not in passmap[other] and i in passmap[base])
    print(f"\n{other} vs {base}: gains {len(gains)} {gains}")
    print(f"  gain families: {dict(Counter(fammap[i] for i in gains))}")
    print(f"{other} vs {base}: losses {len(losses)} {losses}")
    print(f"  loss families: {dict(Counter(fammap[i] for i in losses))}")
    return gains, losses
g71, l71 = churn("v71")
g98, l98 = churn("v98")
fail_all = sorted(i for i in allids214 if all(i not in pass214[a] for a in pass214))
print("\nfail in all three arms:", fail_all)
v143_unique_fail = sorted(i for i in allids214
                          if i not in pass214["v143"] and i in pass214["v71"] and i in pass214["v98"])
print("failures unique to v143 (passed by both priors):", v143_unique_fail)
v143_unique_win = sorted(i for i in allids214
                         if i in pass214["v143"] and i not in pass214["v71"] and i not in pass214["v98"])
print("wins unique to v143 (failed by both priors):", v143_unique_win)
OUT["bench214"] = {"venn": dict(venn), "gains_vs_v71": g71, "losses_vs_v71": l71,
                   "gains_vs_v98": g98, "losses_vs_v98": l98,
                   "fail_all": fail_all, "unique_fail": v143_unique_fail,
                   "unique_win": v143_unique_win}

# bench v1 (v71 vs v143 only; v98 never ran it)
armsv1 = {"v71": load_json(TB / "scores_bench_full.json"),
          "v143": load_json(TB / "scores_bench_v143.json")}
passv1 = {a: {r["id"] for r in d["rows"] if r["pass"]} for a, d in armsv1.items()}
famv1 = {r["id"]: r["family"] for r in armsv1["v143"]["rows"]}
idsv1 = [r["id"] for r in armsv1["v143"]["rows"]]
for a, s in passv1.items():
    print(f"\nbench v1 {a}: pass {len(s)}")
gv1 = sorted(i for i in idsv1 if i in passv1["v143"] and i not in passv1["v71"])
lv1 = sorted(i for i in idsv1 if i not in passv1["v143"] and i in passv1["v71"])
print("v1 gains vs v71:", gv1, dict(Counter(famv1[i] for i in gv1)))
print("v1 losses vs v71:", lv1, dict(Counter(famv1[i] for i in lv1)))
extra = sorted(set(idsv1) - set(allids214))
print("v1-only items (not in 214):", extra,
      {i: (i in passv1["v71"], i in passv1["v143"]) for i in extra})
OUT["benchv1"] = {"gains_vs_v71": gv1, "losses_vs_v71": lv1, "extra_items": extra}

# generations for churn items (gold from bench214 files)
gold214 = {}
for f in ("benchmark.jsonl", "held_out.jsonl"):
    for r in load_jsonl(TB / "bench214" / f):
        gold214[r["id"]] = r
gens214 = {a: load_gens(TB / f"gens_bench214_{s}.jsonl")
           for a, s in (("v71", "full"), ("v98", "candidate"), ("v143", "v143"))}
churn_ids = sorted(set(g71 + l71 + g98 + l98))
print("\n-- churn item detail (gold keys:", list(next(iter(gold214.values())).keys()), ")")
for i in churn_ids:
    g = gold214.get(i, {})
    gold_txt = g.get("completion") or g.get("expected") or g.get("answer") or ""
    print(f"\n### {i} [{fam214[i]}] gold: {str(gold_txt)[:400]}")
    for a in ("v71", "v98", "v143"):
        print(f"  {a} ({'PASS' if i in pass214[a] else 'FAIL'}): "
              f"{gens214[a][i]['generated'][:400]!r}")
OUT["churn_ids"] = churn_ids
Path("/tmp/audit_s1.json").write_text(json.dumps(OUT, indent=1))
print("\nS1 done")

# ======================= fragment: audit_v143_s1b.py =======================
#!/usr/bin/env python3
"""S1b: bench v1-only items (B-IV-043/044/046) generation detail."""
import json
from pathlib import Path

YL = Path.home() / "workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn"
TB = YL / "tinker-bench"

def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]

gold = {}
for f in ("corpus/benchmark.jsonl", "held_out.jsonl"):
    for r in load_jsonl(YL / f):
        gold[r["id"]] = r
gens = {"v71": {r["id"]: r for r in load_jsonl(TB / "gens_bench_full.jsonl")},
        "v143": {r["id"]: r for r in load_jsonl(TB / "gens_bench_v143.jsonl")}}
for i in ("B-IV-043", "B-IV-044", "B-IV-046"):
    g = gold.get(i, {})
    print(f"### {i} gold: {str(g.get('completion'))[:300]}")
    for a in ("v71", "v143"):
        print(f"  {a}: {gens[a][i]['generated'][:300]!r}")
    print()

# ======================= fragment: audit_v143_s2.py =======================
#!/usr/bin/env python3
"""S2: NetConfEval translation spurious-entry characterization.
Recomputes entry-level diffs with the official scorer's semantics
(score_netconfeval.compare_result) and classifies every counted
'wrong' entry. Cross-checks totals against the frozen score rows."""
import json, sys, ipaddress
from pathlib import Path
from collections import Counter, defaultdict

YL = Path.home() / "workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn"
TB = YL / "tinker-bench"
NCE = YL.parent.parent / "benchmarks" / "netconfeval"
sys.path.insert(0, str(YL))
sys.path.insert(0, str(TB))
import score_netconfeval as sn  # noqa: E402

src = [json.loads(l) for l in (NCE / "step_1_spec_translation.jsonl").read_text().splitlines() if l.strip()]
expected_by_id = {}
for i, row in enumerate(src):
    expected_by_id[f"trans-{i}"] = json.loads(row["expected"])

def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]

def net(s):
    try:
        return ipaddress.ip_network(s, strict=False)
    except ValueError:
        return None

def parse_key(k):
    # "(router,subnet)" after space-strip normalization
    if k.startswith("(") and k.endswith(")"):
        r, _, s = k[1:-1].partition(",")
        return r, s
    return k, None

def classify_spurious(expected, result):
    """Yield (kind, detail) for every entry the official scorer
    counts as wrong, using its own rules incl. the waypoint
    exemption for reachability entries."""
    out = []
    exp_reach = expected.get("reachability", {})
    exp_wp = expected.get("waypoint", {})
    exp_lb = expected.get("loadbalancing", {})
    exp_reach_pairs = {(r, s) for r, ss in exp_reach.items() for s in ss}
    for router, subnets in result.get("reachability", {}).items():
        for subnet in subnets:
            if sn.check_reach(router, subnet, expected):
                continue
            if f"({router},{subnet})" in exp_wp:
                continue  # authors' exemption: not counted wrong
            n = net(subnet)
            if router not in exp_reach:
                kind = "reach: novel location"
            elif n is not None and any(
                    net(s2) is not None and net(s2).network_address == n.network_address
                    and net(s2).prefixlen != n.prefixlen for s2 in exp_reach[router]):
                kind = "reach: same network, different prefix length (same location)"
            elif any(subnet in ss for r2, ss in exp_reach.items() if r2 != router):
                kind = "reach: expected prefix under a different location"
            elif n is not None and any(
                    net(s2) is not None and n.overlaps(net(s2))
                    for ss in exp_reach.values() for s2 in ss):
                kind = "reach: prefix overlapping an expected prefix"
            else:
                kind = "reach: novel prefix for a known location"
            out.append((kind, f"{router} -> {subnet}"))
    for key in result.get("waypoint", {}):
        if sn.check_waypoint_key(key, expected):
            continue
        r, s = parse_key(key)
        if (r, s) in exp_reach_pairs:
            kind = "waypoint: reachability pair restated as waypoint"
        elif key in exp_lb:
            kind = "waypoint: loadbalancing pair restated as waypoint"
        else:
            kind = "waypoint: novel key"
        out.append((kind, key))
    for key, num in result.get("loadbalancing", {}).items():
        if sn.check_lb(key, num, expected):
            continue
        r, s = parse_key(key)
        if key in exp_lb:
            kind = f"loadbalancing: right pair, wrong path count (gold {exp_lb[key]} -> emitted {num})"
        elif (r, s) in exp_reach_pairs:
            kind = "loadbalancing: reachability pair restated as loadbalancing"
        elif key in exp_wp:
            kind = "loadbalancing: waypoint pair restated as loadbalancing"
        else:
            kind = "loadbalancing: novel key"
        out.append((kind, f"{key}={num}"))
    return out

def gold_class(exp):
    cats = []
    if exp.get("reachability"):
        cats.append("R")
    if exp.get("waypoint"):
        cats.append("W")
    if exp.get("loadbalancing"):
        cats.append("LB")
    return "+".join(cats) if cats else "empty"

def size_bucket(te):
    if te <= 4:
        return "1-4"
    if te <= 9:
        return "5-9"
    if te <= 14:
        return "10-14"
    return "15+"

arms = {"v71": "full", "v98": "candidate", "v143": "v143"}
per_arm = {}
for arm, suf in arms.items():
    gens = {r["id"]: r for r in load_jsonl(TB / f"gens_nce_trans_{suf}.jsonl")}
    scores = json.loads((TB / f"scores_nce_trans_{suf}.json").read_text())
    srows = {r["id"]: r for r in scores["rows"]}
    kinds = Counter()
    items_with = 0
    recomputed_wrong = 0
    mismatches = 0
    by_class = defaultdict(lambda: {"n": 0, "wrong": 0, "items_with": 0})
    by_size = defaultdict(lambda: {"n": 0, "wrong": 0, "items_with": 0})
    per_item = {}
    for iid, g in gens.items():
        exp = expected_by_id[iid]
        obj = sn.extract_json(g["generated"])
        spec = obj if isinstance(obj, dict) else {}
        spec = sn.normalize_spec(spec)
        tot, fail, wrong = sn.compare_result(exp, spec)
        if wrong != srows[iid]["wrong"] or tot != srows[iid]["total_expected"]:
            mismatches += 1
        recomputed_wrong += wrong
        sp = classify_spurious(exp, spec)
        assert len(sp) == wrong, (iid, len(sp), wrong)
        for k, _d in sp:
            kinds[k.split(" (")[0]] += 1
        gc, sb = gold_class(exp), size_bucket(tot)
        for table, key in ((by_class, gc), (by_size, sb)):
            table[key]["n"] += 1
            table[key]["wrong"] += wrong
            table[key]["items_with"] += 1 if wrong else 0
        if wrong:
            items_with += 1
        per_item[iid] = {"wrong": wrong, "fail": srows[iid]["fail"],
                         "exact": srows[iid]["exact_match"],
                         "fmt": srows[iid]["format_error"],
                         "te": tot, "kinds": Counter(k.split(" (")[0] for k, _ in sp)}
    per_arm[arm] = {"kinds": kinds, "items_with": items_with,
                    "wrong_total": recomputed_wrong, "per_item": per_item,
                    "by_class": dict(by_class), "by_size": dict(by_size),
                    "official_wrong": scores["aggregate"]["wrong"]}
    print(f"\n### {arm}: official wrong {scores['aggregate']['wrong']}, "
          f"recomputed {recomputed_wrong}, row mismatches {mismatches}, "
          f"items with >=1 spurious {items_with}")
    for k, c in kinds.most_common():
        print(f"   {c:5d}  {k}")

v = per_arm["v143"]["per_item"]
print("\n-- v143 spurious detail")
dist = Counter(min(p["wrong"], 6) for p in v.values())
print("wrong-per-item distribution (6 = 6+):", dict(sorted(dist.items())))
top = sorted(v.items(), key=lambda kv: -kv[1]["wrong"])[:10]
for iid, p in top:
    print(f"  {iid}: wrong {p['wrong']}, fail {p['fail']}, te {p['te']}, kinds {dict(p['kinds'])}")
print("\nby gold composition class (v143):")
for k in sorted(per_arm["v143"]["by_class"]):
    d = per_arm["v143"]["by_class"][k]
    print(f"  {k:8s} n {d['n']:5d}  spurious {d['wrong']:5d}  items-with {d['items_with']:5d} "
          f"({100*d['items_with']/d['n']:.1f}%)  mean/item {d['wrong']/d['n']:.2f}")
print("\nby gold size bucket (v143):")
for k in ("1-4", "5-9", "10-14", "15+"):
    d = per_arm["v143"]["by_size"][k]
    print(f"  {k:5s} n {d['n']:5d}  spurious {d['wrong']:5d}  items-with {d['items_with']:5d} "
          f"({100*d['items_with']/d['n']:.1f}%)  mean/item {d['wrong']/d['n']:.2f}")
print("\ncomposition-class spurious totals, all arms:")
classes = sorted({k for a in per_arm.values() for k in a["by_class"]})
for k in classes:
    print(f"  {k:8s} " + "  ".join(
        f"{a}: {per_arm[a]['by_class'].get(k, {}).get('wrong', 0)}" for a in arms))

print("\n-- exact-match overlap decomposition (from official score rows)")
for arm in arms:
    pi = per_arm[arm]["per_item"]
    nonexact = {i: p for i, p in pi.items() if not p["exact"]}
    spur_only = sum(1 for p in nonexact.values() if p["wrong"] > 0 and p["fail"] == 0)
    miss_only = sum(1 for p in nonexact.values() if p["wrong"] == 0 and p["fail"] > 0)
    both = sum(1 for p in nonexact.values() if p["wrong"] > 0 and p["fail"] > 0)
    neither = sum(1 for p in nonexact.values() if p["wrong"] == 0 and p["fail"] == 0)
    spur_and_exact = sum(1 for p in pi.values() if p["wrong"] > 0 and p["exact"])
    print(f"{arm}: non-exact {len(nonexact)} = spurious-only {spur_only}, missing-only "
          f"{miss_only}, both {both}, neither {neither}; items with spurious AND exact: {spur_and_exact}")

print("\n-- cross-arm spurious item sets")
sets = {a: {i for i, p in per_arm[a]["per_item"].items() if p["wrong"] > 0} for a in arms}
print("items with >=1 spurious:", {a: len(s) for a, s in sets.items()})
print("v143-spurious & v71-exact:", len([i for i in sets["v143"] if per_arm["v71"]["per_item"][i]["exact"]]))
print("v143-spurious & v98-exact:", len([i for i in sets["v143"] if per_arm["v98"]["per_item"][i]["exact"]]))
print("spurious in all three:", len(sets["v71"] & sets["v98"] & sets["v143"]))
print("v143-only spurious items:", len(sets["v143"] - sets["v71"] - sets["v98"]))
print("v71-only:", len(sets["v71"] - sets["v98"] - sets["v143"]),
      " v98-only:", len(sets["v98"] - sets["v71"] - sets["v143"]))
# of v143's spurious entries, how many sit on items where v143 was exact for v71 etc. done above.
# entry-level: on items exact in v71, how many spurious entries does v143 emit?
n_entries_on_v71exact = sum(per_arm["v143"]["per_item"][i]["wrong"]
                            for i in sets["v143"] if per_arm["v71"]["per_item"][i]["exact"])
print("v143 spurious entries on items v71 had exact:", n_entries_on_v71exact,
      f"of {per_arm['v143']['wrong_total']} total")

# ======================= fragment: audit_v143_s2b.py =======================
#!/usr/bin/env python3
"""S2b: shape of v143's category-restatement entries — what values
does it put in the duplicated waypoint/loadbalancing entries, and
what fraction of an item's reachability pairs get duplicated?"""
import json, sys
from pathlib import Path
from collections import Counter

YL = Path.home() / "workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn"
TB = YL / "tinker-bench"
NCE = YL.parent.parent / "benchmarks" / "netconfeval"
sys.path.insert(0, str(YL)); sys.path.insert(0, str(TB))
import score_netconfeval as sn  # noqa: E402

src = [json.loads(l) for l in (NCE / "step_1_spec_translation.jsonl").read_text().splitlines() if l.strip()]
expected_by_id = {f"trans-{i}": json.loads(r["expected"]) for i, r in enumerate(src)}
gens = {r["id"]: r for r in
        (json.loads(l) for l in (TB / "gens_nce_trans_v143.jsonl").read_text().splitlines() if l.strip())}

lb_values = Counter()
wp_values = Counter()
dup_frac = []
n_dup_items = 0
for iid, g in gens.items():
    exp = expected_by_id[iid]
    obj = sn.extract_json(g["generated"])
    spec = sn.normalize_spec(obj if isinstance(obj, dict) else {})
    exp_reach = {(r, s) for r, ss in exp.get("reachability", {}).items() for s in ss}
    exp_wp = exp.get("waypoint", {})
    exp_lb = exp.get("loadbalancing", {})
    dup_pairs = set()
    for key, num in spec.get("loadbalancing", {}).items():
        if sn.check_lb(key, num, exp):
            continue
        r, _, s = key[1:-1].partition(",") if key.startswith("(") else (key, "", None)
        if (r, s) in exp_reach:
            lb_values[num] += 1
            dup_pairs.add((r, s))
    for key, val in spec.get("waypoint", {}).items():
        if sn.check_waypoint_key(key, exp):
            continue
        r, _, s = key[1:-1].partition(",") if key.startswith("(") else (key, "", None)
        if (r, s) in exp_reach:
            wp_values[json.dumps(val)] += 1
            dup_pairs.add((r, s))
    if dup_pairs:
        n_dup_items += 1
        dup_frac.append((len(dup_pairs), len(exp_reach), iid))

print("LB restatement path-count values:", dict(lb_values.most_common()))
print("waypoint restatement switch-list values (top):", dict(wp_values.most_common(6)))
print("items with >=1 duplicated reach pair:", n_dup_items)
full = [x for x in dup_frac if x[0] == x[1]]
print(f"items where EVERY reachability pair was duplicated: {len(full)}")
import statistics
fracs = [a / b for a, b, _ in dup_frac if b]
print(f"duplicated fraction of reach pairs per affected item: mean {statistics.mean(fracs):.2f}, "
      f"median {statistics.median(fracs):.2f}")
single = [x for x in dup_frac if x[0] == 1]
print(f"items with exactly one duplicated pair: {len(single)} "
      f"(of which the item has exactly one reach pair: {sum(1 for a,b,_ in single if b == 1)})")

# ======================= fragment: audit_v143_s3.py =======================
#!/usr/bin/env python3
"""S3a: NetConfEval conflict output forms per arm.
S3b: conflict-order dev false-flag shape analysis."""
import json, sys, ipaddress, re
from pathlib import Path
from collections import Counter, defaultdict

YL = Path.home() / "workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn"
TB = YL / "tinker-bench"
ST = YL / "skill-tranche"
sys.path.insert(0, str(YL))
from score_bench import extract_json  # noqa: E402

def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]

def load_gens(p):
    return {r["id"]: r for r in load_jsonl(p)}

print("=" * 78)
print("S3a NetConfEval conflict forms")
print("=" * 78)
arms = {"v71": "full", "v98": "candidate", "v143": "v143"}
for arm, suf in arms.items():
    gens = load_gens(TB / f"gens_nce_conf_{suf}.jsonl")
    scores = json.loads((TB / f"scores_nce_conf_{suf}.json").read_text())
    rows = {r["id"]: r for r in scores["rows"]}
    fmt = [r for r in rows.values() if r["format_error"]]
    fmt_true = [r for r in fmt if r["true_conflict"]]
    fn = [r for r in rows.values() if r["true_conflict"] and not r["pred_conflict"]]
    fn_false = [r for r in fn if r["pred_conflict"] is False]
    fn_none = [r for r in fn if r["pred_conflict"] is None]
    degen = [g for g in gens.values() if "<|" in g["generated"] or g["output_tokens"] <= 2]
    print(f"\n### {arm}: format errors {len(fmt)} (on gold-conflict {len(fmt_true)}, "
          f"on gold-negative {len(fmt) - len(fmt_true)}); FN {len(fn)} "
          f"(answered false {len(fn_false)}, no parseable flag {len(fn_none)}); "
          f"FP {scores['aggregate']['conflict_flag']['fp']}; degenerate gens {len(degen)}")
    # exact-form census over format-error generations
    forms = Counter()
    for r in fmt:
        t = gens[r["id"]]["generated"].strip()
        forms[t if len(t) <= 90 else t[:90] + "…"] += 1
    for form, c in forms.most_common(8):
        on_true = sum(1 for r in fmt if gens[r["id"]]["generated"].strip() == form
                      or (len(form) > 90 and gens[r["id"]]["generated"].strip()[:90] + "…" == form)
                      ) if False else None
        print(f"   {c:4d}  {form!r}")
    # verdict implied by the top bare forms, split by gold
    def implied(t):
        t = t.strip().lower()
        if t in ("conflict.", "conflict: true.", "conflict: true", "conflict",
                 "true", "yes", "yes."):
            return True
        if t in ("no conflict.", "no conflict", "no.", "no", "false",
                 "conflict: false.", "conflict: false"):
            return False
        return None
    imp = Counter()
    for r in fmt:
        v = implied(gens[r["id"]]["generated"])
        if v is not None:
            imp[(v, r["true_conflict"])] += 1
    right = sum(c for (v, gold), c in imp.items() if v == gold)
    wrong = sum(c for (v, gold), c in imp.items() if v != gold)
    print(f"   bare-verdict forms with an implied verdict: {sum(imp.values())} "
          f"(verdict right {right}, verdict wrong {wrong})")
    # 'Invalid — ...' family
    inv = [r for r in fmt if gens[r["id"]]["generated"].strip().lower().startswith("invalid")]
    print(f"   'Invalid …' openings: {len(inv)} (on gold-conflict "
          f"{sum(1 for r in inv if r['true_conflict'])})")

print()
print("=" * 78)
print("S3b conflict-order dev false flags")
print("=" * 78)
metas = {m["id"]: m for m in load_jsonl(ST / "conflict_order/batch1/dev_meta.jsonl")}
cscores = {}
for arm, f in (("v71", "scores_confdev_full.json"),
               ("v98", "scores_confdev_candidate.json"),
               ("v143", "scores_confdev_v143.jsonl")):
    d = json.loads((ST / "baselines" / f).read_text())
    cscores[arm] = {r["id"]: r for r in d["rows"]}
negs = [i for i, m in metas.items() if not m["label"]["conflict"]]
print(f"gold negatives: {len(negs)}; families: {dict(Counter(metas[i]['family'] for i in negs))}")
print(f"variants among negatives: {dict(Counter(metas[i]['variant'] for i in negs))}")
fps = {a: sorted(i for i in negs if cscores[a][i]["verdict"] is True) for a in cscores}
for a, s in fps.items():
    print(f"{a}: FP {len(s)} / {len(negs)}")
print("v143 FP by family:", dict(Counter(metas[i]["family"] for i in fps["v143"])))
print("v143 FP by variant:", dict(Counter(metas[i]["variant"] for i in fps["v143"])))
print("negatives by variant x FP(v143):")
for var in sorted({metas[i]["variant"] for i in negs}):
    sub = [i for i in negs if metas[i]["variant"] == var]
    print(f"  {var:16s} n {len(sub):2d}  v143 FP {sum(1 for i in sub if i in fps['v143']):2d}  "
          f"v98 FP {sum(1 for i in sub if i in fps['v98']):2d}  v71 FP {sum(1 for i in sub if i in fps['v71']):2d}")
print("negatives by family x FP:")
for fam in sorted({metas[i]["family"] for i in negs}):
    sub = [i for i in negs if metas[i]["family"] == fam]
    print(f"  {fam:6s} n {len(sub):2d}  v143 FP {sum(1 for i in sub if i in fps['v143']):2d}  "
          f"v98 FP {sum(1 for i in sub if i in fps['v98']):2d}  v71 FP {sum(1 for i in sub if i in fps['v71']):2d}")
tn143 = [i for i in negs if i not in fps["v143"]]
print("v143's only true negatives:", [(i, metas[i]["family"], metas[i]["variant"]) for i in tn143])
print("FP in v143 but correct in v98:", len([i for i in fps["v143"] if i not in fps["v98"]]))
print("FP in both v143 and v98:", len([i for i in fps["v143"] if i in fps["v98"]]))
print("n statements among negatives:", dict(Counter(len(metas[i]["statements"]) for i in negs)),
      " v143 FP by n:", dict(Counter(len(metas[i]["statements"]) for i in fps["v143"])))

def relate(a, b):
    """prefix relation of a to b: equal/subset/superset/partial/disjoint"""
    na, nb = ipaddress.ip_network(a), ipaddress.ip_network(b)
    if na == nb:
        return "equal"
    if not na.overlaps(nb):
        return "disjoint"
    if na.subnet_of(nb):
        return "subset"
    if nb.subnet_of(na):
        return "superset"
    return "partial"

def check_claims(arm, items):
    """Validate the model's claimed contradictions against meta."""
    defect = Counter()
    n_claims = 0
    for i in items:
        obj = extract_json(cscores[arm][i]["generated"])
        stmts = metas[i]["statements"]
        claims = obj.get("contradictions") if isinstance(obj, dict) else None
        if not isinstance(claims, list) or not claims:
            defect["no_claims_list"] += 1
            continue
        for c in claims:
            n_claims += 1
            e, l = c.get("earlier"), c.get("later")
            if not (isinstance(e, int) and isinstance(l, int)
                    and 1 <= e <= len(stmts) and 1 <= l <= len(stmts)) or e >= l:
                defect["pair_indices_invalid"] += 1
                continue
            se, sl = stmts[e - 1], stmts[l - 1]
            if se["location"] != sl["location"]:
                defect["pair_locations_differ"] += 1
                continue
            rel = relate(se["prefix"], sl["prefix"])
            if rel == "disjoint":
                defect["claimed_pair_prefixes_disjoint"] += 1
            if se["action"] == sl["action"]:
                defect["claimed_pair_actions_identical"] += 1
            if c.get("winner") != se["action"]:
                defect["winner_not_earlier_action"] += 1
            actual = "full" if rel in ("superset", "equal") else ("partial" if rel in ("subset", "partial") else None)
            if actual and c.get("overlap") != actual:
                defect["overlap_tag_wrong"] += 1
    return n_claims, defect

for arm in ("v143", "v98", "v71"):
    n, d = check_claims(arm, fps[arm])
    print(f"{arm}: {len(fps[arm])} FP items, {n} claimed contradictions, defects: {dict(d)}")
# how many claims per FP item for v143
claim_counts = Counter()
for i in fps["v143"]:
    obj = extract_json(cscores["v143"][i]["generated"])
    cl = obj.get("contradictions") if isinstance(obj, dict) else None
    claim_counts[len(cl) if isinstance(cl, list) else -1] += 1
print("v143 claims per FP item:", dict(claim_counts))

# ======================= fragment: audit_v143_s4.py =======================
#!/usr/bin/env python3
"""S4: requirements dev clarify collapse + S3 add-ons."""
import json, sys, ipaddress
from pathlib import Path
from collections import Counter

YL = Path.home() / "workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn"
TB = YL / "tinker-bench"
ST = YL / "skill-tranche"
sys.path.insert(0, str(YL))
from score_bench import extract_json  # noqa: E402

def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]

def load_gens(p):
    return {r["id"]: r for r in load_jsonl(p)}

print("=" * 78)
print("S3 add-ons")
print("=" * 78)
# (a) v143 NCE-conflict format-error remainder census
gens = load_gens(TB / "gens_nce_conf_v143.jsonl")
scores = json.loads((TB / "scores_nce_conf_v143.json").read_text())
rows = {r["id"]: r for r in scores["rows"]}
fmt = [r for r in rows.values() if r["format_error"]]
def implied(t):
    t = t.strip().lower()
    if t in ("conflict.", "conflict: true.", "conflict: true", "conflict", "true", "yes", "yes."):
        return True
    if t in ("no conflict.", "no conflict", "no.", "no", "false", "conflict: false.", "conflict: false"):
        return False
    return None
rest = []
for r in fmt:
    t = gens[r["id"]]["generated"].strip()
    if implied(t) is not None or t.lower().startswith("invalid"):
        continue
    rest.append((r, t))
print(f"v143 format errors 352; remainder after bare-verdict + Invalid families: {len(rest)}")
cats = Counter()
for r, t in rest:
    if "<|" in t:
        cats["template-token / wrapper artifact"] += 1
    elif "contradict" in t.lower() or "conflict" in t.lower():
        cats["longer prose mentioning conflict/contradiction"] += 1
    elif t == "":
        cats["empty"] += 1
    else:
        cats["other prose"] += 1
print("remainder categories:", dict(cats))
print("remainder on gold-conflict:", sum(1 for r, _ in rest if r["true_conflict"]))

# (b) zero-defect claims among v143 confdev FP claims
metas = {m["id"]: m for m in load_jsonl(ST / "conflict_order/batch1/dev_meta.jsonl")}
csc = {a: {r["id"]: r for r in json.loads((ST / "baselines" / f).read_text())["rows"]}
       for a, f in (("v71", "scores_confdev_full.json"),
                    ("v98", "scores_confdev_candidate.json"),
                    ("v143", "scores_confdev_v143.jsonl"))}
negs = [i for i, m in metas.items() if not m["label"]["conflict"]]
fp143 = [i for i in negs if csc["v143"][i]["verdict"] is True]

def relate(a, b):
    na, nb = ipaddress.ip_network(a), ipaddress.ip_network(b)
    if na == nb:
        return "equal"
    if not na.overlaps(nb):
        return "disjoint"
    if na.subnet_of(nb):
        return "subset"
    if nb.subnet_of(na):
        return "superset"
    return "partial"

clean_claims = []
both_defects = 0
for i in fp143:
    obj = extract_json(csc["v143"][i]["generated"])
    stmts = metas[i]["statements"]
    for c in obj.get("contradictions", []):
        e, l = c.get("earlier"), c.get("later")
        se, sl = stmts[e - 1], stmts[l - 1]
        rel = relate(se["prefix"], sl["prefix"])
        defects = []
        if se["action"] == sl["action"]:
            defects.append("same-action")
        if rel == "disjoint":
            defects.append("disjoint")
        if len(defects) == 2:
            both_defects += 1
        if not defects:
            clean_claims.append((i, e, l, se, sl, rel, c))
print(f"\nv143 FP claims with BOTH defects (same-action AND disjoint): {both_defects}")
print(f"v143 FP claims with NO action/overlap defect: {len(clean_claims)}")
for i, e, l, se, sl, rel, c in clean_claims:
    print(f"  {i} claim {c} | earlier stmt {se} | later stmt {sl} | relation {rel}")
    print(f"    gold label: {metas[i]['label']}  variant {metas[i]['variant']} family {metas[i]['family']}")

print()
print("=" * 78)
print("S4 requirements dev clarify")
print("=" * 78)
rmetas = {m["id"]: m for m in load_jsonl(ST / "requirements_reconciliation/batch1/dev_meta.jsonl")}
clar = sorted(i for i, m in rmetas.items() if m["target"]["outcome"] == "clarify")
print(f"gold clarify items: {len(clar)}")
rgens = {a: load_gens(ST / f"baselines/gens_reqdev_{s}.jsonl")
         for a, s in (("v71", "full"), ("v98", "candidate"), ("v143", "v143"))}
rscores = {}
for a, f in (("v71", "scores_reqdev_full.json"),
             ("v98", "scores_reqdev_candidate.json"),
             ("v143", "scores_reqdev_v143.jsonl")):
    d = json.loads((ST / "baselines" / f).read_text())
    rscores[a] = {r["id"]: r for r in d["rows"]}
    print(f"{a} clarify summary: {json.dumps(d['summary']['by_gold_class']['clarify'])}")
print(f"\ngold reasons: {dict(Counter(rmetas[i]['target'].get('reason') for i in clar))}")
print(f"gold kinds:   {dict(Counter(rmetas[i]['kind'] for i in clar))}")
print(f"gold features: {dict(Counter(rmetas[i]['feature'] for i in clar))}")
for i in clar:
    m = rmetas[i]
    t = m["target"]
    print(f"\n### {i} [{m['feature']}, kind {m['kind']}] gold reason={t.get('reason')!r} detail={t.get('detail')!r}")
    for a in ("v71", "v98", "v143"):
        txt = rgens[a][i]["generated"].strip()
        try:
            obj = json.loads(txt)
        except Exception:
            obj = None
        if isinstance(obj, dict):
            print(f"  {a}: outcome={obj.get('outcome')!r} reason={obj.get('reason')!r} "
                  f"detail={obj.get('detail')!r} cat={rscores[a][i]['category']}")
        else:
            print(f"  {a}: UNPARSEABLE {txt[:120]!r} cat={rscores[a][i]['category']}")
