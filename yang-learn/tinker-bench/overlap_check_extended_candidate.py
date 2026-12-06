#!/usr/bin/env python3
"""Extended overlap checks: NetConfEval step-1 items vs the v98
CANDIDATE training snapshot only (tinker-candidate-v98/
train_candidate_chat.jsonl, 118,325 records; prompt = messages[0],
completion = messages[1]). Scoped variant of
overlap_check_extended.py: identical methods; only the corpus side
and the report filename differ. Original docstring follows.

Extended overlap checks: NetConfEval step-1 items vs every
yang-learn corpus split. Companion to overlap_check.py (exact /
word 8-gram / substring over raw normalized text -- see
NETCONFEVAL_OVERLAP.md); this script adds two checks that are
blind to surface wording:

  A. Policy-pattern (near-duplicate pattern) check.
     Both sides are abstracted: IPv4 prefixes -> "prefix", every
     NetConfEval location name -> "loc", remaining digit runs ->
     "num", then the same lowercase / non-alnum-collapse
     normalization as overlap_check.py. An item is flagged if
       A1 its abstracted text exactly equals an abstracted corpus
          text, or
       A2 it shares any abstracted word 8-gram with any corpus
          text (whole text used when shorter than 8 words).
     This catches the same policy stated with different host /
     switch names and different numbers.
     Additionally (A3), a policy-signature comparison: each item's
     signature is (n reachability pairs, n waypoint keys,
     n loadbalancing keys) from its expected spec; each corpus
     text's signature is the count of networking-specific cue
     phrases of each type in its abstracted text. Corpus texts
     whose cue triple exactly equals some item's signature are
     listed (evidence for manual review, reported either way).

  B. Paraphrase check.
     Content-word Jaccard similarity between each item's
     human_language and every corpus text (prompt + completion).
     Content words = normalized tokens minus a fixed stopword
     list (numbers and names kept -- they are content here).
     Candidates are generated through an inverted index restricted
     to the items' content vocabulary; a pair is flagged at
     Jaccard >= 0.50. The maximum observed similarity and the top
     pairs are reported regardless of the threshold.

Corpus side is identical in scope to overlap_check.py:
corpus/*.jsonl plus yang-learn/held_out.jsonl, prompt and
completion of every record. Nothing is excluded by this script;
it only reports.
"""
from __future__ import annotations

import glob
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

YL = Path(__file__).resolve().parent.parent
CORPUS = YL / "corpus"
NCE = YL.parent.parent / "benchmarks" / "netconfeval"

STOPWORDS = {
    "the", "a", "an", "is", "are", "be", "been", "being", "it",
    "its", "of", "to", "from", "in", "on", "at", "by", "for",
    "with", "as", "and", "or", "not", "no", "can", "cannot",
    "should", "must", "traffic", "subnet", "subnets", "location",
    "locations", "requirements", "requirement", "network",
    "operator", "formal", "specification", "spec", "reply",
    "single", "json", "object", "else", "nothing",
}

REACH_CUES = ("loc can reach prefix", "loc cannot reach prefix",
              "prefix is accessible from loc",
              "connectivity from loc to prefix")
WAYPOINT_CUES = ("directed through loc", "pass through loc",
                 "must pass through loc", "traffic through loc")
LB_CUES = ("distributed across num paths",
           "load balanced across num paths",
           "load balancing across num paths")


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def load_nce():
    items = {}
    locations = set()
    for name in ("step_1_spec_translation", "step_1_spec_conflict"):
        rows = [json.loads(l) for l in
                (NCE / f"{name}.jsonl").read_text().splitlines()
                if l.strip()]
        out = []
        for idx, row in enumerate(rows):
            exp = json.loads(row["expected"])
            for loc in exp.get("reachability", {}):
                locations.add(loc.lower())
            for key, vals in exp.get("waypoint", {}).items():
                m = re.match(r"\(([^,]+),", key)
                if m:
                    locations.add(m.group(1).strip().lower())
                for v in vals:
                    locations.add(str(v).lower())
            sig = (sum(len(v) for v in
                       exp.get("reachability", {}).values()),
                   len(exp.get("waypoint", {})),
                   len(exp.get("loadbalancing", {})))
            out.append({"row": idx, "text": row["human_language"],
                        "signature": sig})
        items[name] = out
    return items, locations


def make_abstract(locations):
    loc_alt = "|".join(re.escape(x) for x in
                       sorted(locations, key=len, reverse=True))

    def abstract(text: str) -> str:
        t = text.lower()
        t = re.sub(r"\b\d+\.\d+\.\d+\.\d+(/\d+)?\b", " prefix ", t)
        if loc_alt:
            t = re.sub(rf"\b({loc_alt})\b", " loc ", t)
        t = re.sub(r"\d+", " num ", t)
        return re.sub(r"[^a-z0-9]+", " ", t).strip()

    return abstract


def shingles(text: str, n: int = 8):
    words = text.split()
    if len(words) < n:
        return {" ".join(words)} if words else set()
    return {" ".join(words[i:i + n])
            for i in range(len(words) - n + 1)}


def cue_signature(atext: str):
    return (sum(atext.count(c) for c in REACH_CUES),
            sum(atext.count(c) for c in WAYPOINT_CUES),
            sum(atext.count(c) for c in LB_CUES))


def main() -> int:
    items, locations = load_nce()
    abstract = make_abstract(locations)
    item_vocab = set()
    for name, rows in items.items():
        for r in rows:
            r["atext"] = abstract(r["text"])
            r["content"] = {w for w in norm(r["text"]).split()
                            if w not in STOPWORDS}
            item_vocab |= r["content"]
    print(f"locations abstracted: {len(locations)}; "
          f"item content vocab: {len(item_vocab)}", flush=True)

    files = [str(YL / "tinker-candidate-v98" /
                  "train_candidate_chat.jsonl")]
    abs_exact = set()
    abs_shingle_texts = defaultdict(int)
    vocab_postings = defaultdict(list)   # word -> [text_id]
    text_meta = []                       # (file, record_idx, field)
    text_content_n = []                  # distinct content words
    text_vocab_hits = []                 # {word: count} restricted
    item_sigs = {r["signature"] for rows in items.values()
                 for r in rows}
    sig_matches = []
    n_records = 0
    for fname in files:
        for line in Path(fname).read_text().splitlines():
            if not line.strip():
                continue
            raw = json.loads(line)
            rec = {"prompt": raw["messages"][0]["content"],
                   "completion": raw["messages"][1]["content"]}
            rec_idx = n_records
            n_records += 1
            for field in ("prompt", "completion"):
                t = rec.get(field)
                if not (isinstance(t, str) and t.strip()):
                    continue
                tid = len(text_meta)
                text_meta.append((Path(fname).name, rec_idx, field))
                at = abstract(t)
                abs_exact.add(at)
                for sh in shingles(at):
                    if abs_shingle_texts[sh] < 200:
                        abs_shingle_texts[sh] += 1
                cs = cue_signature(at)
                if cs != (0, 0, 0) and cs in item_sigs:
                    sig_matches.append({
                        "file": Path(fname).name,
                        "record": rec_idx, "field": field,
                        "cue_signature": cs})
                words = norm(t).split()
                content = {w for w in words if w not in STOPWORDS}
                text_content_n.append(len(content))
                hits = {}
                for w in content & item_vocab:
                    hits[w] = hits.get(w, 0) + 1
                    vocab_postings[w].append(tid)
                text_vocab_hits.append(hits)
    print(f"corpus files: {len(files)}, records: {n_records}, "
          f"texts: {len(text_meta)}, abstracted shingles: "
          f"{len(abs_shingle_texts)}", flush=True)

    report = {"corpus_records": n_records,
              "corpus_texts": len(text_meta),
              "a3_signature_matches": sig_matches}
    for name, rows in items.items():
        flagged_a, flagged_b, top = [], [], []
        for r in rows:
            methods = []
            if r["atext"] in abs_exact:
                methods.append("A1-abstract-exact")
            shared = [sh for sh in shingles(r["atext"])
                      if sh in abs_shingle_texts]
            if shared:
                methods.append("A2-abstract-shingle8")
            if methods:
                flagged_a.append({"row": r["row"],
                                  "methods": methods,
                                  "shared_shingle": shared[0]
                                  if shared else None,
                                  "human_language":
                                      r["text"][:120]})
            cand = Counter()
            for w in r["content"]:
                for tid in vocab_postings.get(w, ()):
                    cand[tid] += 1
            best = []
            for tid, shared_n in cand.items():
                if shared_n < 2:
                    continue
                inter = len(set(text_vocab_hits[tid])
                              & r["content"])
                union = len(r["content"]) + text_content_n[tid] \
                    - inter
                jac = inter / union if union else 0.0
                best.append((jac, tid))
            best.sort(reverse=True)
            for jac, tid in best[:3]:
                top.append({"row": r["row"], "jaccard": round(jac, 4),
                            "corpus_file": text_meta[tid][0],
                            "corpus_record": text_meta[tid][1],
                            "corpus_field": text_meta[tid][2]})
            if best and best[0][0] >= 0.50:
                jac, tid = best[0]
                flagged_b.append({
                    "row": r["row"], "jaccard": round(jac, 4),
                    "corpus_file": text_meta[tid][0],
                    "corpus_record": text_meta[tid][1],
                    "corpus_field": text_meta[tid][2],
                    "shared_words": sorted(
                        set(text_vocab_hits[tid]) & r["content"]),
                    "human_language": r["text"][:120]})
        top.sort(key=lambda x: -x["jaccard"])
        report[name] = {
            "n": len(rows),
            "flagged_pattern": len(flagged_a),
            "pattern_items": flagged_a,
            "flagged_paraphrase": len(flagged_b),
            "paraphrase_items": flagged_b,
            "max_jaccard": top[0]["jaccard"] if top else None,
            "top_pairs": top[:5],
        }
        print(f"{name}: {len(rows)} items, pattern-flagged "
              f"{len(flagged_a)}, paraphrase-flagged "
              f"{len(flagged_b)}, max jaccard "
              f"{report[name]['max_jaccard']}", flush=True)
    print(f"A3 signature-matching corpus texts: "
          f"{len(sig_matches)}", flush=True)
    out = Path(__file__).parent / "overlap_report_extended_candidate.json"
    out.write_text(json.dumps(report, indent=1) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
