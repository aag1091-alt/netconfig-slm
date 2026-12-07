#!/usr/bin/env python3
"""Build the two matched training arms for the format-only vs
rule-and-format experiment (EXPERIMENT_PLAN.md, board #278-#288).

Both arms continue from the v98 candidate final checkpoint. They
differ in exactly one variable: rule content.

  * N = 2,432 records per arm (76 steps at batch 32, 1 epoch).
    N is not pinned by EXPERIMENT_PLAN.md / DESIGN.md; it is
    chosen here and recorded in both manifests. Rationale:
    (a) multiple of batch 32 -> identical, exact step counts;
    (b) the 360-record rule substitution is ~15% of the arm, so
        format exposure dominates equally in both arms;
    (c) 360 rule records = 11.25 batches of rule content, enough
        signal for the dev contrast the plan measures;
    (d) at save_every=250 an arm produces no periodic
        checkpoints, only its final pair (~5.9 GB), keeping the
        free checkpoint pool far from quota (Codex #292
        preflight is run separately before each launch).
  * Both arms contain the identical 120-record dialect-teaching
    block (transcription examples teaching address completeness
    in the task dialect only), in identical slots, never
    substituted.
  * Format arm: dialect block + 2,312 corpus format records
    (typed_edit / revised_schema / state_reconstruction).
  * Rule arm: the format arm with exactly 360 format records
    REPLACED (substitution, never addition) by the verified
    skill-tranche train records (180 conflict_order + 180
    requirements_reconciliation). It keeps the other N-360
    format-arm records in the same slots.
  * Matching assertions enforced at build time (plan #280):
    identical N; supervised-token totals (tml_v0 renderer,
    ALL_ASSISTANT_MESSAGES, the exact training tokenization)
    differing by less than one batch's token budget
    (32 x max completion tokens); dialect block identical.
  * Overlap: the project's standard check (sha256 exact /
    normalized exact / word 8-gram / substring / content-word
    Jaccard) of each arm's texts against the pinned dev sets,
    the reserved holdouts (skill 52+52 and the sealed v98
    holdout), and NetConfEval inputs. Exact and normalized
    overlap must be ZERO (asserted); 8-gram / Jaccard signals
    are reported in the manifests, as in the batch1 reports.
  * No NetConfEval-derived items anywhere. Reserved holdouts
    are used only as overlap-check references, never as data.

Run with the tinker-smoke venv python (needs tinker-cookbook
for the renderer). Deterministic: SEED fixed; all sampling,
shuffling, substitution and adjustment decisions are seeded
and recorded in the manifests.
"""
from __future__ import annotations

import hashlib
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent          # skill-tranche/
YL = HERE.parent                                # yang-learn/
CORPUS = YL / "corpus"
BENCH = YL / "tinker-bench"
PKG_FMT = YL / "tinker-arm-format"
PKG_RULE = YL / "tinker-arm-rule"

SEED = 20261207
N = 2432
BATCH_SIZE = 32
DIALECT_N = 120
POOL_N = N - DIALECT_N                          # 2312
RULE_N = 360
FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
BASE_MODEL_NAME = "thinkingmachines/Inkling-2-Mini"
SEED_CHECKPOINT = ("tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58"
                   ":train:0/weights/final")
MAX_LEN = 4096

FORMAT_FAMILIES = ("typed_edit", "revised_schema", "state_reconstruction")

# ---------------------------------------------------------------- overlap kit
# (the project's standard methods, cf. requirements_reconciliation/
# overlap_check.py)

STOP = set("""the and for are with that this from into than then
when what which while whose there their them they will would
can could should shall may might must not but all any each
other only also more most less least very just""".split())


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def shingles(ntext: str, n: int = 8):
    w = ntext.split()
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def content_words(ntext: str):
    return {w for w in ntext.split() if len(w) >= 3 and w not in STOP}


def load_ref(texts):
    sha, exact = set(), set()
    shingle_index: dict[str, list[int]] = defaultdict(list)
    word_index: dict[str, list[int]] = defaultdict(list)
    norms, cwords = [], []
    for t in texts:
        sha.add(hashlib.sha256(t.encode()).hexdigest())
        nt = norm(t)
        norms.append(nt)
        exact.add(nt)
        tid = len(norms) - 1
        for sh in shingles(nt):
            if len(shingle_index[sh]) < 200:
                shingle_index[sh].append(tid)
        cw = content_words(nt)
        cwords.append(cw)
        for w in cw:
            word_index[w].append(tid)
    return {"sha": sha, "exact": exact, "norms": norms,
            "cwords": cwords, "shingle_index": shingle_index,
            "word_index": word_index}


def check_texts(texts, ref):
    res = {"sha256_exact": 0, "normalized_exact": 0,
           "shingle8_texts": 0, "substring": 0,
           "jaccard_max": 0.0, "jaccard_ge_050_pairs": 0}
    for t in texts:
        if hashlib.sha256(t.encode()).hexdigest() in ref["sha"]:
            res["sha256_exact"] += 1
        nt = norm(t)
        if nt in ref["exact"]:
            res["normalized_exact"] += 1
        cand = set()
        for sh in shingles(nt):
            if sh in ref["shingle_index"]:
                cand.update(ref["shingle_index"][sh])
        if cand:
            res["shingle8_texts"] += 1
            if len(nt) >= 40:
                for tid in cand:
                    rt = ref["norms"][tid]
                    if nt in rt or (len(rt) >= 40 and rt in nt):
                        res["substring"] += 1
                        break
        cw = content_words(nt)
        jcand = set()
        for w in cw:
            docs = ref["word_index"].get(w, [])
            if 0 < len(docs) <= 5000:
                jcand.update(docs)
        best = 0.0
        for tid in jcand:
            rw = ref["cwords"][tid]
            if not rw:
                continue
            j = len(cw & rw) / len(cw | rw)
            if j > best:
                best = j
            if j >= 0.50:
                res["jaccard_ge_050_pairs"] += 1
        res["jaccard_max"] = max(res["jaccard_max"], best)
    res["jaccard_max"] = round(res["jaccard_max"], 3)
    return res


def chat_texts(path: Path):
    out = []
    for line in path.read_text().splitlines():
        if line.strip():
            rec = json.loads(line)
            out.extend(m["content"] for m in rec["messages"])
    return out


def corpus_texts(path: Path):
    out = []
    for line in path.read_text().splitlines():
        if line.strip():
            rec = json.loads(line)
            if "prompt" in rec:
                out.append(rec["prompt"])
                out.append(rec["completion"])
    return out


def any_texts(path: Path):
    """Texts of a reference file in either record format."""
    out = []
    for line in path.read_text().splitlines():
        if line.strip():
            rec = json.loads(line)
            if "messages" in rec:
                out.extend(m["content"] for m in rec["messages"])
            elif "prompt" in rec:
                out.append(rec["prompt"])
                out.append(rec["completion"])
    return out


def prompt_texts(path: Path):
    """Input-side texts only (user contents / prompt fields)."""
    out = []
    for line in path.read_text().splitlines():
        if line.strip():
            rec = json.loads(line)
            if "messages" in rec:
                out.extend(m["content"] for m in rec["messages"]
                           if m["role"] == "user")
            elif "prompt" in rec:
                out.append(rec["prompt"])
    return out


def reference_sets() -> dict[str, dict[str, list[str]]]:
    """Per group: 'prompts' (input side) and 'all' (every text).

    Exact / normalized assertions are made on the input side:
    the output side of the skill sets is a tiny shared label
    vocabulary (e.g. {"conflict": false, "contradictions": []},
    {"outcome": "no-op", "edits": []}) whose strings necessarily
    recur across splits without any input leakage. The all-text
    standard check is still run and reported in the manifests,
    with assistant-side exact matches itemized there.
    """
    groups = {
        "pinned_dev_sets": [
            HERE / "conflict_order/batch1/dev.jsonl",
            HERE / "requirements_reconciliation/batch1/dev.jsonl",
            HERE / "composition_dev/dev.jsonl"],
        "reserved_holdouts": [
            HERE / "conflict_order/batch1/holdout.jsonl",
            HERE / "requirements_reconciliation/batch1/holdout.jsonl",
            CORPUS / "holdout_v98.jsonl"],
        "netconfeval": [],
    }
    out = {}
    for name, files in groups.items():
        prompts, all_ = [], []
        for f in files:
            prompts += prompt_texts(f)
            all_ += any_texts(f)
        out[name] = {"prompts": prompts, "all": all_}
    nce = []
    for f in ("nce_trans_input.jsonl", "nce_conf_input.jsonl"):
        nce += [json.loads(l)["prompt"] for l in
                (BENCH / f).read_text().splitlines() if l.strip()]
    out["netconfeval"] = {"prompts": nce, "all": nce}
    return out


# ---------------------------------------------------------------- tokenizer

def make_token_counter():
    from tinker_cookbook import model_info
    from tinker_cookbook.renderers import TrainOnWhat, get_renderer
    from tinker_cookbook.tokenizer_utils import get_tokenizer

    renderer_name = model_info.get_recommended_renderer_name(FREE_MODEL_ID)
    assert renderer_name == "tml_v0", renderer_name
    tokenizer = get_tokenizer(FREE_MODEL_ID)
    renderer = get_renderer(renderer_name, tokenizer)

    def count(messages):
        mi, weights = renderer.build_supervised_example(
            messages, train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES)
        supervised = int((weights > 0).sum().item())
        try:
            total = int(mi.length)
        except Exception:
            total = sum(len(c.tokens) for c in mi.chunks
                        if hasattr(c, "tokens"))
        return supervised, total

    return count


# ---------------------------------------------------------------- dialect block
# Pools disjoint from every reservation in reservation.json and
# from the composition-dev reservation (targets 1/0/13-20, VLANs
# 1000-1099): GigE 1/0/37-48, TenGig 1/1/13-24, VLANs 2001+,
# prefixes 10.221.0.0/16, ACL names fresh, hostnames lab-sw-8x.

GIGE = [f"1/0/{i}" for i in range(37, 49)]
TGIGE = [f"1/1/{i}" for i in range(13, 25)]
VLANS = list(range(2001, 2061))
ACLS = ["harbor-acl", "summit-acl", "quarry-acl", "meadow-acl"]
SEQS = [30, 40, 50, 60, 70, 80]

BLOCK_HEADER = (
    "You are transcribing one fully specified configuration edit "
    "into the JSON edit format. The instruction below states the "
    "edit exactly; write exactly that edit and nothing else. The "
    "answer is completely determined by the instruction.\n\n"
    "Current state fragment S:\n{s}\n\n"
    "Edit to write: {prose}\n\n"
    "Reply with one JSON object only: {\"outcome\": \"delta\", "
    "\"edits\": [...]}. Each edit is {\"op\": \"add_entry\", "
    "\"path\": <list path>, \"key\": {...}, \"new\": {...}} to "
    "create a list entry (\"new\" carries the key fields only), "
    "or {\"op\": \"set\", \"path\": <leaf path>, \"new\": <value>} "
    "to set a leaf. Every list segment in a path carries its key "
    "selector in brackets, in key order."
)

FORBIDDEN = re.compile(r"require|reconcil|conflict|contradict|policy",
                       re.IGNORECASE)


def _s(obj) -> str:
    return json.dumps(obj, indent=1, sort_keys=True)


def _rec(state, prose, edit):
    user = BLOCK_HEADER.replace("{s}", _s(state)).replace("{prose}", prose)
    asst = json.dumps({"outcome": "delta", "edits": [edit]})
    return {"messages": [{"role": "user", "content": user},
                         {"role": "assistant", "content": asst}]}


def _add(path, key):
    return {"op": "add_entry", "path": path, "key": key, "new": dict(key)}


def _set(path, value):
    return {"op": "set", "path": path, "new": value}


def build_dialect_block():
    recs = []
    # add_entry: GigabitEthernet x10
    for i in range(10):
        name, sib = GIGE[i], GIGE[(i + 5) % 12]
        st = {"interface": {"GigabitEthernet": [
            {"name": sib, "ip-address": f"10.221.{30 + i}.1",
             "ip-mask": "255.255.255.0"}]}}
        recs.append(_rec(st, f"Create the GigabitEthernet interface "
                             f"entry named {name}.",
                         _add("interface/GigabitEthernet", {"name": name})))
    # add_entry: TenGigabitEthernet x8
    for i in range(8):
        name, sib = TGIGE[i], TGIGE[(i + 5) % 12]
        st = {"interface": {"TenGigabitEthernet": [
            {"name": sib, "ip-address": f"10.221.{90 + i}.1",
             "ip-mask": "255.255.255.0"}]}}
        recs.append(_rec(st, f"Create the TenGigabitEthernet interface "
                             f"entry named {name}.",
                         _add("interface/TenGigabitEthernet", {"name": name})))
    # add_entry: vlan/configuration-entry x10
    for i in range(10):
        vid = VLANS[i]
        st = {"vlan": {"configuration-entry": [{"vlan-id": VLANS[i + 20]}]}}
        recs.append(_rec(st, f"Create the configuration entry for "
                             f"VLAN {vid}.",
                         _add("vlan/configuration-entry", {"vlan-id": vid})))
    # add_entry: ip/route x10 (two positional keys)
    for i in range(10):
        pfx, mask = f"10.221.{40 + i}.0", "255.255.255.0"
        st = {"ip": {"route": [
            {"prefix": f"10.221.{50 + i}.0", "mask": mask,
             "next-hop": f"10.221.1.{10 + i}"}]}}
        recs.append(_rec(st, f"Create the static route entry for "
                             f"prefix {pfx} with mask {mask}.",
                         _add("ip/route", {"prefix": pfx, "mask": mask})))
    # add_entry: ip/access-list/extended x8
    for i in range(8):
        acl, sib = ACLS[i % 4], ACLS[(i + 1) % 4]
        st = {"ip": {"access-list": {"extended": [{"name": sib}]}}}
        recs.append(_rec(st, f"Create the extended access list "
                             f"named {acl}.",
                         _add("ip/access-list/extended", {"name": acl})))
    # add_entry: extended[acl]/rule x10 (ancestor selector)
    for i in range(10):
        acl, seq, old = ACLS[i % 4], SEQS[i % 6], SEQS[(i + 2) % 6]
        st = {"ip": {"access-list": {"extended": [
            {"name": acl, "rule": [
                {"seq": old, "action": "permit",
                 "source": f"10.221.{100 + i}.0/24",
                 "destination": f"10.221.{110 + i}.0/24"}]}]}}}
        recs.append(_rec(st, f"In extended access list {acl}, create "
                             f"the rule entry with sequence number {seq}.",
                         _add(f"ip/access-list/extended[{acl}]/rule",
                              {"seq": seq})))
    # set: GigE leaves x30
    for i in range(6):  # ip-address
        name = GIGE[i]
        st = {"interface": {"GigabitEthernet": [
            {"name": name, "ip-address": f"10.221.{70 + i}.1",
             "ip-mask": "255.255.255.0"}]}}
        recs.append(_rec(st, f"Set the IPv4 address of "
                             f"GigabitEthernet{name} to 10.221.{60 + i}.1.",
                         _set(f"interface/GigabitEthernet[{name}]/ip-address",
                              f"10.221.{60 + i}.1")))
    for i, m in enumerate(["255.255.255.128", "255.255.255.192",
                           "255.255.255.224", "255.255.255.240"]):  # ip-mask
        name = GIGE[6 + i]
        st = {"interface": {"GigabitEthernet": [
            {"name": name, "ip-address": f"10.221.{120 + i}.1",
             "ip-mask": "255.255.255.0"}]}}
        recs.append(_rec(st, f"Set the subnet mask of "
                             f"GigabitEthernet{name} to {m}.",
                         _set(f"interface/GigabitEthernet[{name}]/ip-mask", m)))
    for i in range(8):  # switchport/access-vlan
        name, vid = GIGE[i], VLANS[10 + i]
        st = {"interface": {"GigabitEthernet": [
            {"name": name, "switchport": {"mode": "access",
                                          "access-vlan": VLANS[30 + i]}}]}}
        recs.append(_rec(st, f"Set the access VLAN of "
                             f"GigabitEthernet{name} to {vid}.",
                         _set(f"interface/GigabitEthernet[{name}]"
                              f"/switchport/access-vlan", vid)))
    for i in range(4):  # switchport/mode
        name = GIGE[8 + i]
        st = {"interface": {"GigabitEthernet": [
            {"name": name, "switchport": {"access-vlan": VLANS[40 + i]}}]}}
        recs.append(_rec(st, f"Set the switchport mode of "
                             f"GigabitEthernet{name} to access.",
                         _set(f"interface/GigabitEthernet[{name}]"
                              f"/switchport/mode", "access")))
    for i in range(5):  # ospf/area
        name = GIGE[i]
        st = {"interface": {"GigabitEthernet": [
            {"name": name, "ospf": {"process-id": 221}}]}}
        recs.append(_rec(st, f"Set the OSPF area of "
                             f"GigabitEthernet{name} to 0.",
                         _set(f"interface/GigabitEthernet[{name}]/ospf/area", 0)))
    for i in range(3):  # ospf/process-id
        name = GIGE[5 + i]
        st = {"interface": {"GigabitEthernet": [
            {"name": name, "ospf": {"area": 0}}]}}
        recs.append(_rec(st, f"Set the OSPF process id of "
                             f"GigabitEthernet{name} to 221.",
                         _set(f"interface/GigabitEthernet[{name}]"
                              f"/ospf/process-id", 221)))
    # set: TenGig leaves x10
    for i in range(4):
        name = TGIGE[i]
        st = {"interface": {"TenGigabitEthernet": [
            {"name": name, "ip-address": f"10.221.{130 + i}.1",
             "ip-mask": "255.255.255.0"}]}}
        recs.append(_rec(st, f"Set the IPv4 address of "
                             f"TenGigabitEthernet{name} to 10.221.{140 + i}.1.",
                         _set(f"interface/TenGigabitEthernet[{name}]"
                              f"/ip-address", f"10.221.{140 + i}.1")))
    for i in range(4):
        name, vid = TGIGE[4 + i], VLANS[15 + i]
        st = {"interface": {"TenGigabitEthernet": [
            {"name": name, "switchport": {"mode": "access",
                                          "access-vlan": VLANS[35 + i]}}]}}
        recs.append(_rec(st, f"Set the access VLAN of "
                             f"TenGigabitEthernet{name} to {vid}.",
                         _set(f"interface/TenGigabitEthernet[{name}]"
                              f"/switchport/access-vlan", vid)))
    for i in range(2):
        name = TGIGE[8 + i]
        st = {"interface": {"TenGigabitEthernet": [
            {"name": name, "ospf": {"process-id": 221}}]}}
        recs.append(_rec(st, f"Set the OSPF area of "
                             f"TenGigabitEthernet{name} to 0.",
                         _set(f"interface/TenGigabitEthernet[{name}]"
                              f"/ospf/area", 0)))
    # set: route next-hop x8 (both selectors on the path)
    for i in range(8):
        pfx, mask = f"10.221.{150 + i}.0", "255.255.255.0"
        st = {"ip": {"route": [
            {"prefix": pfx, "mask": mask, "next-hop": f"10.221.3.{10 + i}"}]}}
        recs.append(_rec(st, f"Set the next hop of the static route "
                             f"for prefix {pfx} with mask {mask} to "
                             f"10.221.2.{20 + i}.",
                         _set(f"ip/route[{pfx},{mask}]/next-hop",
                              f"10.221.2.{20 + i}")))
    # set: ACL rule leaves x16 (two ancestor selectors)
    for i in range(6):  # action
        acl, seq = ACLS[i % 4], SEQS[i % 6]
        old, new = ("permit", "deny") if i % 2 == 0 else ("deny", "permit")
        st = {"ip": {"access-list": {"extended": [
            {"name": acl, "rule": [
                {"seq": seq, "action": old,
                 "source": f"10.221.{160 + i}.0/24",
                 "destination": f"10.221.{170 + i}.0/24"}]}]}}}
        recs.append(_rec(st, f"In extended access list {acl}, set the "
                             f"action of rule {seq} to {new}.",
                         _set(f"ip/access-list/extended[{acl}]/rule[{seq}]"
                              f"/action", new)))
    for i in range(5):  # source
        acl, seq = ACLS[(i + 1) % 4], SEQS[(i + 1) % 6]
        st = {"ip": {"access-list": {"extended": [
            {"name": acl, "rule": [
                {"seq": seq, "action": "permit",
                 "source": f"10.221.{180 + i}.0/24",
                 "destination": f"10.221.{190 + i}.0/24"}]}]}}}
        recs.append(_rec(st, f"In extended access list {acl}, set the "
                             f"source of rule {seq} to 10.221.{200 + i}.0/24.",
                         _set(f"ip/access-list/extended[{acl}]/rule[{seq}]"
                              f"/source", f"10.221.{200 + i}.0/24")))
    for i in range(5):  # destination
        acl, seq = ACLS[(i + 2) % 4], SEQS[(i + 2) % 6]
        st = {"ip": {"access-list": {"extended": [
            {"name": acl, "rule": [
                {"seq": seq, "action": "deny",
                 "source": f"10.221.{210 + i}.0/24",
                 "destination": f"10.221.{220 + i}.0/24"}]}]}}}
        recs.append(_rec(st, f"In extended access list {acl}, set the "
                             f"destination of rule {seq} to "
                             f"10.221.{230 + i}.0/24.",
                         _set(f"ip/access-list/extended[{acl}]/rule[{seq}]"
                              f"/destination", f"10.221.{230 + i}.0/24")))
    assert len(recs) == DIALECT_N, len(recs)
    for r in recs:
        for m in r["messages"]:
            assert not FORBIDDEN.search(m["content"]), m["content"][:200]
    return recs


# ---------------------------------------------------------------- format pool

EXCLUSION_PATTERNS = {
    "conflict_word": re.compile(r"conflict", re.IGNORECASE),
    "contradict_word": re.compile(r"contradict", re.IGNORECASE),
    "reconcile_word": re.compile(r"reconcil", re.IGNORECASE),
    "requirement_word": re.compile(r"requirement", re.IGNORECASE),
    "REQUIRE_line": re.compile(r"(?m)^\s*-?\s*REQUIRE\b"),
}


def load_format_candidates():
    """Corpus train records in the format families, deduped,
    ledger exclusions and semantics exclusions applied."""
    ledger_hashes = set()
    ledger = YL / "tinker-candidate-v98" / "EXCLUSION_LEDGER.json"
    if ledger.exists():
        for e in json.loads(ledger.read_text())["removed"]:
            ledger_hashes.add(e["prompt_sha256"])

    files = [CORPUS / "train.jsonl"] + sorted(
        p for p in CORPUS.glob("train_v*_additions.jsonl")
        if "combined" not in p.name)
    seen = set()
    kept, stats = [], Counter()
    for path in files:
        for line in path.read_text().splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            if rec.get("family") not in FORMAT_FAMILIES:
                continue
            stats["read_in_family"] += 1
            k = hashlib.sha256(
                (rec["id"] + "\n" + rec["prompt"]).encode()).hexdigest()
            if k in seen:
                stats["dupes"] += 1
                continue
            seen.add(k)
            if hashlib.sha256(rec["prompt"].encode()).hexdigest() \
                    in ledger_hashes:
                stats["excluded_ledger_collision"] += 1
                continue
            text = rec["prompt"] + "\n" + rec["completion"]
            hit = [name for name, pat in EXCLUSION_PATTERNS.items()
                   if pat.search(text)]
            if hit:
                stats["excluded_semantics_scan"] += 1
                for h in hit:
                    stats[f"scan_hit_{h}"] += 1
                continue
            kept.append(rec)
    return kept, dict(stats)


def load_rule_records():
    out = []
    for sub in ("conflict_order", "requirements_reconciliation"):
        path = HERE / sub / "batch1" / "train.jsonl"
        for i, line in enumerate(path.read_text().splitlines()):
            if line.strip():
                rec = json.loads(line)
                out.append({"id": f"{sub}/batch1/train:{i}",
                            "messages": rec["messages"]})
    assert len(out) == RULE_N, len(out)
    return out


# ---------------------------------------------------------------- main build

def main() -> int:
    rng = random.Random(SEED)
    refs = {name: {"prompts": load_ref(g["prompts"]),
                   "all": load_ref(g["all"])}
            for name, g in reference_sets().items()}

    def screen_exact_normalized(messages):
        """Ref groups where the record's INPUT (user prompt)
        exactly or normalized-matches a reference prompt."""
        bad = []
        prompt = next(m["content"] for m in messages if m["role"] == "user")
        for name, ref in refs.items():
            rp = ref["prompts"]
            if hashlib.sha256(prompt.encode()).hexdigest() in rp["sha"] \
                    or norm(prompt) in rp["exact"]:
                bad.append(name)
        return bad

    # --- dialect block: generated, content-asserted, overlap-screened
    block = build_dialect_block()
    for r in block:
        bad = screen_exact_normalized(r["messages"])
        assert not bad, f"dialect block collides with {bad} -- does not ship"
    block = [{"id": f"dialect-{i:03d}", "messages": r["messages"]}
             for i, r in enumerate(block)]

    # --- rule records: screened (already batch-verified upstream)
    rule = load_rule_records()
    for r in rule:
        bad = screen_exact_normalized(r["messages"])
        assert not bad, f"rule record {r['id']} collides with {bad}"

    # --- format pool
    candidates, pool_stats = load_format_candidates()
    screened = []
    n_screened_out = 0
    for rec in candidates:
        msgs = [{"role": "user", "content": rec["prompt"]},
                {"role": "assistant", "content": rec["completion"]}]
        if screen_exact_normalized(msgs):
            n_screened_out += 1
            continue
        screened.append({"id": rec["id"], "family": rec["family"],
                         "messages": msgs})
    pool_stats["excluded_eval_overlap_screen"] = n_screened_out
    rng.shuffle(screened)
    print(f"format pool: {len(screened)} eligible after screens "
          f"({pool_stats})", flush=True)

    # --- tokenize (training renderer) in shuffled order; select
    count = make_token_counter()
    tokenized = []
    for i, rec in enumerate(screened):
        sup, total = count(rec["messages"])
        if total > MAX_LEN:
            pool_stats["skipped_over_max_length"] = \
                pool_stats.get("skipped_over_max_length", 0) + 1
            continue
        rec = {**rec, "sup": sup, "total": total}
        tokenized.append(rec)
        if i % 500 == 0:
            print(f"tokenized {i}/{len(screened)}", flush=True)
        if len(tokenized) >= POOL_N + 1200:
            break
    assert len(tokenized) >= POOL_N + 400, len(tokenized)
    selected = tokenized[:POOL_N]
    reserves = tokenized[POOL_N:]

    for r in rule:
        sup, total = count(r["messages"])
        assert total <= MAX_LEN
        r["sup"], r["total"] = sup, total
    for r in block:
        sup, total = count(r["messages"])
        r["sup"], r["total"] = sup, total

    # --- assemble format arm: dialect + format, one seeded shuffle
    fmt_records = selected + block
    rng.shuffle(fmt_records)
    dialect_slots = sorted(i for i, r in enumerate(fmt_records)
                           if r["id"].startswith("dialect-"))
    assert len(dialect_slots) == DIALECT_N

    # --- substitution: greedy closest-token slot choice
    fmt_slots = [i for i, r in enumerate(fmt_records)
                 if not r["id"].startswith("dialect-")]
    rule_sorted = sorted(rule, key=lambda r: (-r["sup"], r["id"]))
    remaining = {i: fmt_records[i]["sup"] for i in fmt_slots}
    assignment = {}   # slot -> rule record
    for rr in rule_sorted:
        best = min(remaining, key=lambda s: (abs(remaining[s] - rr["sup"]), s))
        assignment[best] = rr
        del remaining[best]
    assert len(assignment) == RULE_N

    def totals(fmt, asg):
        f = sum(r["sup"] for r in fmt)
        r_ = f - sum(fmt[s]["sup"] for s in asg) + sum(x["sup"] for x in asg.values())
        return f, r_

    fmt_total, rule_total = totals(fmt_records, assignment)
    max_completion = max(r["sup"] for r in
                         fmt_records + list(assignment.values()))
    tolerance = BATCH_SIZE * max_completion
    print(f"tokens: format={fmt_total} rule={rule_total} "
          f"delta={rule_total - fmt_total} tolerance={tolerance}",
          flush=True)

    # --- adjustment swaps from reserves until within tolerance
    swaps = 0
    reserve_by_id = {r["id"]: r for r in reserves}
    while abs(rule_total - fmt_total) >= tolerance and swaps < 500:
        delta = rule_total - fmt_total
        replaced = set(assignment)
        best = None
        for s in fmt_slots:
            if s in replaced:
                continue
            cur = fmt_records[s]
            for rid, rv in reserve_by_id.items():
                change = rv["sup"] - cur["sup"]
                score = abs(delta + change)
                if best is None or score < best[0]:
                    best = (score, s, rid)
        if best is None:
            break
        _, s, rid = best
        old = fmt_records[s]
        fmt_records[s] = reserve_by_id.pop(rid)
        reserve_by_id[old["id"]] = old
        fmt_total, rule_total = totals(fmt_records, assignment)
        swaps += 1
    delta = rule_total - fmt_total
    assert abs(delta) < tolerance, (delta, tolerance)
    print(f"after adjustment: delta={delta} swaps={swaps}", flush=True)

    # --- build rule arm in identical slots
    rule_records = [assignment.get(i, r) for i, r in enumerate(fmt_records)]
    assert len(rule_records) == N == len(fmt_records)
    shared = sum(1 for a, b in zip(fmt_records, rule_records)
                 if a["id"] == b["id"])
    assert shared == N - RULE_N, shared
    assert [i for i, r in enumerate(rule_records)
            if r["id"].startswith("dialect-")] == dialect_slots
    rule_total_check = sum(r["sup"] for r in rule_records)
    fmt_total_check = sum(r["sup"] for r in fmt_records)
    assert rule_total_check == rule_total and fmt_total_check == fmt_total

    # --- full standard overlap check on the assembled arms
    def arm_overlap(records):
        prompts = [m["content"] for r in records for m in r["messages"]
                   if m["role"] == "user"]
        texts = [m["content"] for r in records for m in r["messages"]]
        out = {}
        for name, ref in refs.items():
            entry = {"prompts": check_texts(prompts, ref["prompts"]),
                     "all_texts": check_texts(texts, ref["all"])}
            # itemize assistant-side exact matches (shared label
            # vocabulary; disclosed, not leakage of inputs)
            hits = [m["content"] for r in records for m in r["messages"]
                    if m["role"] == "assistant"
                    and hashlib.sha256(m["content"].encode()).hexdigest()
                    in ref["all"]["sha"]]
            entry["assistant_exact_matches"] = {
                "count": len(hits),
                "distinct_examples": sorted(set(hits))[:5]}
            out[name] = entry
        return out

    overlap_fmt = arm_overlap(fmt_records)
    overlap_rule = arm_overlap(rule_records)
    for arm_name, ov in (("format", overlap_fmt), ("rule", overlap_rule)):
        for gname, entry in ov.items():
            res = entry["prompts"]
            assert res["sha256_exact"] == 0, (arm_name, gname, res)
            assert res["normalized_exact"] == 0, (arm_name, gname, res)

    # --- write outputs
    def write_arm(pkg: Path, records, fname):
        pkg.mkdir(parents=True, exist_ok=True)
        out = pkg / fname
        with open(out, "w") as f:
            for r in records:
                f.write(json.dumps({"messages": r["messages"]}) + "\n")
        h = hashlib.sha256(out.read_bytes()).hexdigest()
        return out, h

    fmt_path, fmt_sha = write_arm(PKG_FMT, fmt_records,
                                  "train_arm_format_chat.jsonl")
    rule_path, rule_sha = write_arm(PKG_RULE, rule_records,
                                    "train_arm_rule_chat.jsonl")
    block_path = HERE / "dialect_block.jsonl"
    with open(block_path, "w") as f:
        for r in sorted(block, key=lambda r: r["id"]):
            f.write(json.dumps({"id": r["id"], "messages": r["messages"]}) + "\n")
    block_sha = hashlib.sha256(block_path.read_bytes()).hexdigest()

    import subprocess
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=YL.parent,
                          capture_output=True, text=True).stdout.strip()

    matching = {
        "n_records_per_arm": N,
        "batch_size": BATCH_SIZE,
        "steps_per_arm": N // BATCH_SIZE,
        "supervised_tokens_format_arm": fmt_total,
        "supervised_tokens_rule_arm": rule_total,
        "token_delta_rule_minus_format": delta,
        "max_completion_tokens": max_completion,
        "tolerance_one_batch_budget": tolerance,
        "within_tolerance": abs(delta) < tolerance,
        "adjustment_swaps_from_reserves": swaps,
        "shared_records_same_slots": shared,
        "dialect_slots": dialect_slots,
        "substituted_slots": sorted(assignment),
    }
    common = {
        "experiment": "format-only vs rule-and-format (EXPERIMENT_PLAN.md)",
        "seed": SEED,
        "base_model": FREE_MODEL_ID,
        "seed_checkpoint": SEED_CHECKPOINT,
        "n_rationale": ("N=2432 not pinned by EXPERIMENT_PLAN.md/DESIGN.md; "
                        "chosen at build: multiple of batch 32 (exact 76 "
                        "steps/arm), 360-record substitution ~15% of arm, "
                        ">=11 batches of rule content, no periodic "
                        "checkpoints at save_every=250 (final pair only, "
                        "~5.9 GB) so the free pool stays far from quota."),
        "dialect_block": {"records": DIALECT_N, "file": "skill-tranche/"
                          "dialect_block.jsonl", "sha256": block_sha,
                          "supervised_tokens": sum(r["sup"] for r in block)},
        "format_pool": {"families": list(FORMAT_FAMILIES),
                        "stats": pool_stats,
                        "selected_family_counts": dict(sorted(Counter(
                            r["family"] for r in fmt_records
                            if "family" in r).items()))},
        "matching": matching,
        "repo_head_at_build": head,
    }
    for pkg, records, sha, ov, extra in (
            (PKG_FMT, fmt_records, fmt_sha, overlap_fmt,
             {"arm": "format-only", "rule_records": 0}),
            (PKG_RULE, rule_records, rule_sha, overlap_rule,
             {"arm": "rule-and-format", "rule_records": RULE_N,
              "rule_sources": {
                  "conflict_order/batch1/train.jsonl": 180,
                  "requirements_reconciliation/batch1/train.jsonl": 180},
              "substitution_map": {str(s): assignment[s]["id"]
                                   for s in sorted(assignment)}})):
        manifest = {**common, **extra,
                    "output_file": str(pkg.name + "/" +
                                       ("train_arm_format_chat.jsonl"
                                        if pkg is PKG_FMT else
                                        "train_arm_rule_chat.jsonl")),
                    "output_sha256": sha,
                    "ordered_record_ids": [r["id"] for r in records],
                    "overlap_vs_reference_sets": ov}
        (pkg / "ARM_MANIFEST.json").write_text(
            json.dumps(manifest, indent=1) + "\n")
        print(f"{extra['arm']}: wrote {pkg} manifest")
    print(json.dumps(matching, indent=1))
    print("overlap format:", json.dumps(overlap_fmt))
    print("overlap rule:  ", json.dumps(overlap_rule))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
