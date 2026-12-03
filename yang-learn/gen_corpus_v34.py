#!/usr/bin/env python3
"""Corpus v34 generator — DEPTH tranche 32 (IV + SR/TE, AAA headroom).

Plan: yang-learn/CORPUS_V34_PLAN.md. Corpus v1–v33 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v34/*.jsonl, corpus/instances_v34/,
corpus/holdout_v34.jsonl, corpus/train_v34_additions.jsonl,
corpus/dev_v34_additions.jsonl, corpus/manifest_v34_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED, never
relabeled. Holdout-v34 reservations (plan §2) are fixed in this
file's constants and the holdout is generated BEFORE train parts.

Encoding (plan §1): the `aaa` container key is unqualified; every
direct child of `aaa` is a qualified Cisco-IOS-XE-aaa member;
descendants below that level are unqualified.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v34"
INST = CORPUS / "instances_v34"
HOLDOUT_FILE = CORPUS / "holdout_v34.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v34

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v34_" not in p.name and p.name != "holdout_v34.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v34":
            files += sorted(d.glob("*.jsonl"))
    files += [HERE / "held_out.jsonl", HERE / "records.jsonl"]
    return [f for f in files if f.exists()]


def part_files() -> list[Path]:
    return sorted(PARTS.glob("*.jsonl")) if PARTS.exists() else []


def all_files(exclude: Path | None = None) -> list[Path]:
    files = prior_files() + part_files()
    if HOLDOUT_FILE.exists():
        files.append(HOLDOUT_FILE)
    return [f for f in files if exclude is None or f != exclude]


def all_prompts(exclude: Path | None = None) -> set[str]:
    out = set()
    for fn in all_files(exclude):
        for r in load_jsonl(fn):
            out.add(r["prompt"])
    return out


def dedupe(records, prompts):
    return V4.dedupe(records, prompts)


def assign_splits(records, quota: int) -> None:
    V4.assign_splits(records, quota)


def write_part(name: str, records: list[dict]) -> Path:
    PARTS.mkdir(parents=True, exist_ok=True)
    out = PARTS / f"{name}.jsonl"
    with out.open("w") as fh:
        for r in records:
            fh.write(json.dumps(r) + "\n")
    return out


def batch_guard(name: str, force: bool) -> bool:
    p = PARTS / f"{name}.jsonl"
    if p.exists() and not force:
        print(f"batch {name}: part file exists "
              f"({len(load_jsonl(p))} records) — skipping "
              f"(use --force to regenerate)")
        return False
    return True


def report(name: str, stats: dict) -> dict:
    print(f"{name}:", json.dumps(stats))
    return stats


# ------------------------------------------------------------ reservations
# Plan §2: train names vs holdout names are disjoint; the holdout
# marker never appears in any train/dev record.
POL_CORE, POL_EDGE = "POL-CORE", "POL-EDGE"
GRP_CORE, GRP_EDGE = "GRP-CORE", "GRP-EDGE"
CMD_CORE, CMD_EDGE = "CMD-CORE", "CMD-EDGE"
POL_HO, POL_HO_KEEP = "POL-HOLDOUT", "POL-HOLDOUT-KEEP"
GRP_HO, GRP_HO_KEEP = "GRP-HOLDOUT", "GRP-HOLDOUT-KEEP"
CMD_HO = "CMD-HOLDOUT"
HOLDOUT_MARKERS = ("HOLDOUT",)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ AAA states
Q = "Cisco-IOS-XE-aaa:"

P_AAA = "/native/aaa"
P_MAXSESS = P_AAA + "/max-sessions"
P_SESSID = P_AAA + "/session-id"
P_ACCT = P_AAA + "/accounting"
P_JITTER = P_ACCT + "/jitter/maximum"
P_JITTER_C = P_ACCT + "/jitter"
P_PERIODIC = P_ACCT + "/update/periodic"
P_UPDATE = P_ACCT + "/update"
P_DELAY = P_ACCT + "/delay-start/extended-delay"
P_DELAY_C = P_ACCT + "/delay-start"
P_ATTEMPTS = P_AAA + "/authentication/attempts/login"
P_ATTEMPTS_C = P_AAA + "/authentication/attempts"
P_LOGIN = P_AAA + "/login"
P_DISPLAY = P_LOGIN + "/display"
P_TRACK = P_LOGIN + "/success-track-conf-time"
P_ROUTE = P_AAA + "/route/download/update-period"
P_ROUTE_C = P_AAA + "/route/download"
P_DYNAUTH = P_AAA + "/server/radius/dynamic-author/port"
P_DYNAUTH_C = P_AAA + "/server/radius/dynamic-author"
P_MAXFAIL = P_AAA + "/local/authentication/attempts/max-fail"
P_MAXFAIL_C = P_AAA + "/local/authentication/attempts"
P_MEMDIS = P_AAA + "/memory/threshold/accounting/disable"
P_MEMREJ = P_AAA + "/memory/threshold/authentication/reject"
P_CC = P_AAA + "/common-criteria"
P_CC_MINLEN = P_CC + "/min-length"
P_CC_CHARCH = P_CC + "/char-changes"
P_CC_CHARREP = P_CC + "/character-repetition"
P_CC_LOWER = P_CC + "/lower-case"
P_CC_UPPER = P_CC + "/upper-case"
P_CC_NUM = P_CC + "/numeric-count"
P_CC_DAY = P_CC + "/lifetime/day"
P_CC_HOURS = P_CC + "/lifetime/hours"
P_CC_SPECIAL = P_CC + "/special-case"
P_CC_MINUTES = P_CC + "/lifetime/minutes"
P_CC_MONTH = P_CC + "/lifetime/month"
P_CC_SECONDS = P_CC + "/lifetime/seconds"
P_CC_YEAR = P_CC + "/lifetime/year"
P_CC_LIFE = P_CC + "/lifetime"
P_GRP = P_AAA + "/group/server"
P_RADIUS = P_GRP + "/radius"
P_DEADTIME = P_RADIUS + "/deadtime"
P_DSCP_ACCT = P_RADIUS + "/dscp/acct"
P_DSCP_C = P_RADIUS + "/dscp"
P_MACDELIM = P_RADIUS + "/mac-delimiter"
P_TAC = P_GRP + "/tacacsplus"
P_TAC_TO = P_TAC + "/timeout"
P_TAC_PICK = P_TAC + "/pick-method"
P_ACCT_CMD = P_ACCT + "/commands"
P_ACCT_CMD_LEVEL = P_ACCT_CMD + "/level"
P_AUTHZ_CMD = P_AAA + "/authorization/commands"
P_AUTHZ_CMD_LEVEL = P_AUTHZ_CMD + "/level"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _s(inner) -> dict:
    return {ROOT: {"aaa": inner}}


def _leaf(qkey, v) -> dict:
    return _s({Q + qkey: v})


def _nested(qkey, inner) -> dict:
    return _s({Q + qkey: inner})


def _cc_state(pol, leafdict) -> dict:
    return _s({Q + "common-criteria":
               [dict({"policy": pol}, **leafdict)]})


def _radius_state(grp, leafdict) -> dict:
    return _s({Q + "group": {"server": {
        "radius": [dict({"name": grp}, **leafdict)]}}})


def _tac_state(grp, leafdict) -> dict:
    return _s({Q + "group": {"server": {
        "tacacsplus": [dict({"name": grp}, **leafdict)]}}})


def _cmd_state(top, cmd, level) -> dict:
    return _s({Q + top: {"commands": [
        {"level": level, "list-name": cmd}]}})


# ------------------------------------------------------------ IV records
_TRANSP_INDEX: dict = {}


def _src_for(path, facts, revs):
    if not _TRANSP_INDEX:
        for full, f in facts.items():
            _TRANSP_INDEX.setdefault(f["transp"], full)
    full = _TRANSP_INDEX.get(path)
    if full is not None:
        return {"modules": V4.src_modules([full], facts, revs)}
    return {"modules": V4.src_modules_any([path], revs)}


def _iv_rec34(rid, cls, label, state, intended, violated, expected_node,
              path, facts, revs, group, inst_subdir, origin) -> dict:
    return {
        "id": rid, "family": "instance_validity",
        "origin": origin,
        "scenario_group": group,
        "prompt": (f"Is this configuration instance valid against "
                   f"{MODEL}? Answer valid or invalid, and if invalid "
                   f"name the single rule it breaks.\n\n"
                   f"Instance ({label}):\n{_pretty(state)}"),
        "completion": ("Valid." if intended == "valid"
                       else f"Invalid — {violated}."),
        "fact": {"instance_ref": rid, "intended_verdict": intended,
                 "violated_rule": violated,
                 "expected_node": expected_node,
                 "constraint_class": cls,
                 "instance_file": (f"instances_v34/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1. Builders take (value, ctx).
# (cls, builder, path, node, noun, type_text,
#  train_bad, train_valid, holdout_bad, holdout_valid, comp)
def _b_maxsess(v, ctx):
    return _leaf("max-sessions", v)


def _b_jitter(v, ctx):
    return _nested("accounting", {"jitter": {"maximum": v}})


def _b_periodic(v, ctx):
    return _nested("accounting", {"update": {"periodic": v}})


def _b_delay(v, ctx):
    return _nested("accounting",
                   {"delay-start": {"extended-delay": v}})


def _b_attempts(v, ctx):
    return _nested("authentication", {"attempts": {"login": v}})


def _b_track(v, ctx):
    return _nested("login", {"success-track-conf-time": v})


def _b_route(v, ctx):
    return _nested("route", {"download": {"update-period": v}})


def _b_dynauth(v, ctx):
    return _nested("server", {"radius": {
        "dynamic-author": {"port": v}}})


def _b_maxfail(v, ctx):
    return _nested("local", {"authentication": {
        "attempts": {"max-fail": v}}})


def _b_memdis(v, ctx):
    return _nested("memory", {"threshold": {
        "accounting": {"disable": v}}})


def _b_memrej(v, ctx):
    return _nested("memory", {"threshold": {
        "authentication": {"reject": v}}})


def _cc_builder(leaf):
    def build(v, ctx):
        return _cc_state(ctx["pol"], {leaf: v})
    return build


def _cc_life_builder(leaf):
    def build(v, ctx):
        return _cc_state(ctx["pol"], {"lifetime": {leaf: v}})
    return build


def _b_deadtime(v, ctx):
    return _radius_state(ctx["grp"], {"deadtime": v})


def _b_dscp_acct(v, ctx):
    return _radius_state(ctx["grp"], {"dscp": {"acct": v}})


def _b_tac_to(v, ctx):
    return _tac_state(ctx["grp"], {"timeout": v})


def _b_acct_cmd(v, ctx):
    return _cmd_state("accounting", ctx["cmd"], v)


def _b_authz_cmd(v, ctx):
    return _cmd_state("authorization", ctx["cmd"], v)


def _comp_maxsess2000(state):
    state[ROOT]["aaa"][Q + "max-sessions"] = 2000
    return state


def _comp_sessid_common(state):
    state[ROOT]["aaa"][Q + "session-id"] = "common"
    return state


def _comp_maxsess4242(state):
    state[ROOT]["aaa"][Q + "max-sessions"] = 4242
    return state


def _comp_sessid_unique(state):
    state[ROOT]["aaa"][Q + "session-id"] = "unique"
    return state


RANGE_SPECS = [
    ("aaa_cc_special_case_range", _cc_builder("special-case"),
     P_CC_SPECIAL, "/special-case}", "aaa common-criteria "
     "special-case", "uint8 range 0..127",
     (128, 200), (0, 127, 2, 4), (129,), (9,), _comp_maxsess2000),
    ("aaa_cc_lifetime_minutes_range", _cc_life_builder("minutes"),
     P_CC_MINUTES, "/minutes}", "aaa common-criteria lifetime "
     "minutes", "uint8 range 0..59",
     (60, 100), (0, 59, 30, 15), (61,), (9,), _comp_maxsess2000),
    ("aaa_cc_lifetime_month_range", _cc_life_builder("month"),
     P_CC_MONTH, "/month}", "aaa common-criteria lifetime month",
     "uint8 range 0..11",
     (12, 24), (0, 11, 6, 9), (13,), (3,), _comp_maxsess2000),
    ("aaa_cc_lifetime_seconds_range", _cc_life_builder("seconds"),
     P_CC_SECONDS, "/seconds}", "aaa common-criteria lifetime "
     "seconds", "uint8 range 0..59",
     (60, 100), (0, 59, 30, 15), (61,), (9,), _comp_maxsess2000),
    ("aaa_cc_lifetime_year_range", _cc_life_builder("year"),
     P_CC_YEAR, "/year}", "aaa common-criteria lifetime year",
     "uint8 range 0..99",
     (100, 200), (0, 99, 50, 25), (101,), (9,), _comp_maxsess2000),
]
TRAIN_CTX = {"pol": POL_CORE, "grp": GRP_CORE, "cmd": CMD_CORE}
HOLDOUT_CTX = {"pol": POL_HO, "grp": GRP_HO, "cmd": CMD_HO}
# Holdout companions: every holdout range state carries the
# holdout-only max-sessions 4242 (or session-id unique for the
# max-sessions class itself) so holdout prompts stay distinct
# from train round-A/B states even in narrow ranges (plan §2).
HOLDOUT_COMPS = {}


def _holdout_comp(spec):
    if spec[0] == "aaa_max_sessions_range":
        return _comp_sessid_unique
    return _comp_maxsess4242


def _range_cases(spec, bad_values, valid_values, ctx,
                 companion=None, comp_valid=False):
    """v30 semantics: the companion distinguishes repeated BAD
    values in round B; valids are distinct by value. Holdout
    calls pass comp_valid=True so every holdout state carries
    the holdout companion (plan §2)."""
    cls, build, path, node, noun, ttext = spec[:6]
    cases = []
    for bad in bad_values:
        state = build(bad, ctx)
        if companion:
            state = companion(state)
        cases.append((cls, f"aaa with {noun} {bad}", state,
                      "invalid",
                      f"{noun} is {ttext}; {bad} is outside "
                      f"the range", node, path))
    for good in valid_values:
        state = build(good, ctx)
        if companion and comp_valid:
            state = companion(state)
        cases.append((cls, f"aaa with {noun} {good}", state,
                      "valid", None, node, path))
    return cases


def _special_cases_train():
    return []


def _special_cases_holdout():
    return []


def _aaa_iv_cases_train():
    cases = []
    edge_ctx = {"pol": POL_EDGE, "grp": GRP_EDGE, "cmd": CMD_EDGE}
    for spec in RANGE_SPECS:
        bad, valid = spec[6], spec[7]
        cases += _range_cases(spec, bad, valid[:2], TRAIN_CTX)
        cases += _range_cases(spec, bad, valid[2:], TRAIN_CTX,
                              companion=spec[10], comp_valid=True)
        cases += _range_cases(spec, bad, valid[:2], edge_ctx)
        cases += _range_cases(spec, bad, valid[2:], edge_ctx,
                              companion=_comp_sessid_common,
                              comp_valid=True)
    return cases


def _aaa_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        cases += _range_cases(spec, spec[8], spec[9], HOLDOUT_CTX,
                              companion=_holdout_comp(spec),
                              comp_valid=True)
    cases += _special_cases_holdout()
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair34(sr_id, te_id, template, variant, sentence, before,
                 after, edits, edited_full, facts, revs,
                 inst_subdir, origin, group_prefix):
    group = f"{group_prefix}:{template}:v{variant}"
    state_txt = _pretty(before)
    bmap, amap = V4._leaf_map(before), V4._leaf_map(after)
    changed = sorted(p for p in set(bmap) | set(amap)
                     if bmap.get(p) != amap.get(p))
    preserved = sorted(p for p in bmap
                       if p in amap and bmap[p] == amap[p])
    src = _src_for(edited_full, facts, revs)
    sr = {
        "id": sr_id, "family": "state_reconstruction",
        "origin": origin, "task_form": "full_state",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Apply this edit to the configuration state and "
                   f"return the full resulting state. Preserve every "
                   f"value the edit does not change.\n\nEdit: "
                   f"{sentence}\n\nState:\n{state_txt}"),
        "completion": _pretty(after),
        "fact": {"edited_path": edited_full,
                 "changed_paths": changed,
                 "preserved_paths": preserved,
                 "schema_only_reason": None,
                 "edits": edits,
                 "before_file": (f"instances_v34/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v34/{inst_subdir}/"
                                f"{sr_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    te = {
        "id": te_id, "family": "typed_edit",
        "origin": origin, "task_form": "edit_spec",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Return the typed edit that transforms the state "
                   f"below as instructed — the edit operations only, "
                   f"not the full state. Each edit names its target "
                   f"list and key. Preserve every value the edit does "
                   f"not touch.\n\nEdit: {sentence}\n\nState:\n"
                   f"{state_txt}"),
        "completion": _pretty({"edits": edits}),
        "fact": {"edits": edits, "edited_path": edited_full,
                 "before_file": (f"instances_v34/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v34/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _aaa_scenarios(variants):
    """(template, variant, sentence, before, after, edits, edited)

    Each variant: dict with keys pol, pol_keep, new_pol, and
    (old, new) pairs special, minutes, month, seconds, year."""
    out = []
    for v, var in enumerate(variants):
        pol, polk = var["pol"], var["pol_keep"]
        pol_e = {P_CC: {"policy": pol}}
        old, new = var["special"]
        out.append(("aaa_set_cc_special_case", v,
                    f"Set the special-case of aaa common-criteria "
                    f"policy {pol} from {old} to {new}. Change "
                    f"nothing else.",
                    _cc_state(pol, {"special-case": old}),
                    _cc_state(pol, {"special-case": new}),
                    [V4._edit(P_CC_SPECIAL, "set", P_CC,
                              {"policy": pol}, pol_e,
                              old=old, new=new)], P_CC_SPECIAL))
        for key, leaf, path, noun in (
                ("minutes", "minutes", P_CC_MINUTES, "minutes"),
                ("month", "month", P_CC_MONTH, "month"),
                ("seconds", "seconds", P_CC_SECONDS, "seconds"),
                ("year", "year", P_CC_YEAR, "year")):
            old, new = var[key]
            out.append((f"aaa_set_cc_lifetime_{key}", v,
                        f"Set the lifetime {noun} of aaa "
                        f"common-criteria policy {pol} from {old} "
                        f"to {new}. Change nothing else.",
                        _cc_state(pol, {"lifetime": {leaf: old}}),
                        _cc_state(pol, {"lifetime": {leaf: new}}),
                        [V4._edit(path, "set", P_CC,
                                  {"policy": pol}, pol_e,
                                  old=old, new=new)], path))
        npol = var["new_pol"]
        new_entry = {"policy": npol, "special-case": 2}
        out.append(("aaa_add_common_criteria_special", v,
                    f"Add the aaa common-criteria policy {npol} "
                    f"with special-case 2. Change nothing else.",
                    _cc_state(polk, {}),
                    _s({Q + "common-criteria": [
                        {"policy": polk}, new_entry]}),
                    [V4._edit(P_CC, "add_entry", P_CC,
                              {"policy": npol},
                              {P_CC: {"policy": npol}},
                              new=new_entry)], P_CC_SPECIAL))
        rm_entry = {"policy": pol, "special-case": var["special"][0]}
        out.append(("aaa_remove_common_criteria_special", v,
                    f"Remove the aaa common-criteria policy {pol}. "
                    f"Change nothing else.",
                    _s({Q + "common-criteria": [
                        {"policy": polk}, rm_entry]}),
                    _cc_state(polk, {}),
                    [V4._edit(P_CC, "remove_entry", P_CC,
                              {"policy": pol},
                              {P_CC: {"policy": pol}},
                              old=rm_entry)], P_CC_SPECIAL))
    return out


TRAIN_VARIANTS = [
    {"pol": POL_CORE, "pol_keep": POL_EDGE, "new_pol": "POL-NEW-A",
     "special": (2, 5), "minutes": (30, 15), "month": (6, 3),
     "seconds": (30, 45), "year": (50, 25)},
    {"pol": POL_EDGE, "pol_keep": POL_CORE, "new_pol": "POL-NEW-B",
     "special": (5, 1), "minutes": (15, 59), "month": (3, 11),
     "seconds": (45, 0), "year": (25, 99)},
    {"pol": POL_CORE, "pol_keep": POL_EDGE, "new_pol": "POL-NEW-C",
     "special": (1, 127), "minutes": (59, 0), "month": (11, 0),
     "seconds": (0, 59), "year": (99, 0)},
    {"pol": POL_EDGE, "pol_keep": POL_CORE, "new_pol": "POL-NEW-D",
     "special": (127, 0), "minutes": (0, 30), "month": (0, 6),
     "seconds": (59, 30), "year": (0, 50)},
]

HOLDOUT_VARIANTS = [
    {"pol": POL_HO, "pol_keep": POL_HO_KEEP,
     "new_pol": "POL-HOLDOUT-NEW",
     "special": (9, 12), "minutes": (9, 20), "month": (4, 8),
     "seconds": (9, 20), "year": (9, 20)},
]


def _apply34(state, edits):
    """Apply-check applier for v32 (generator-side).

    Mirrors V4.apply_edit's transparent-path walk (reusing its
    _child/_select/list-key helpers) with the v30 fix: the final
    leaf of a set/unset may be stored under its qualified member
    name (Cisco-IOS-XE-aaa:max-sessions is a direct child of the
    aaa augment level); V4.apply_edit assigns the raw segment and
    would create an unqualified duplicate key. Here the existing
    qualified key is resolved first. Batch verifiers re-implement
    this independently (verify_v34_common.apply_edits)."""
    import copy
    if not V4.LIST_KEYS:
        V4.LIST_KEYS.update(V4._list_keys())
    state = copy.deepcopy(state)
    root_key = next(iter(state))
    for edit in edits:
        segs = [s for s in edit["path"].split("/") if s][1:]
        keys = edit.get("keys", {})
        op = edit["op"]
        walk = segs if op in ("add_entry", "remove_entry") \
            else segs[:-1]
        node = state[root_key]
        acc = "/native"
        for seg in walk:
            if isinstance(node, list):
                node = V4._select(node, keys[acc], acc)
            if not isinstance(node, dict):
                raise TypeError(f"scalar at {acc}")
            nxt = acc + "/" + seg
            child = V4._child(node, seg)
            if child is None:
                if op in ("set", "add_entry"):
                    child = [] if nxt in V4.LIST_KEYS else {}
                    node[seg] = child
                else:
                    raise KeyError(f"missing {nxt}")
            node = child
            acc = nxt
        if op in ("add_entry", "remove_entry"):
            if not isinstance(node, list):
                raise TypeError(f"{op} target is not a list "
                                f"at {acc}")
            if op == "add_entry":
                node.append(copy.deepcopy(edit["new"]))
            else:
                key = keys.get(edit["path"]) or \
                    edit["target"]["key"]
                node[:] = [e for e in node
                           if not all(e.get(k) == v
                                      for k, v in key.items())]
        else:
            if isinstance(node, list):
                node = V4._select(node, keys[acc], acc)
            leaf = segs[-1]
            if leaf not in node:
                for k in node:
                    if k.endswith(":" + leaf):
                        leaf = k
                        break
            if op == "set":
                node[leaf] = copy.deepcopy(edit["new"])
            elif op == "unset":
                node.pop(leaf, None)
            else:
                raise ValueError(op)
    return state


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_aaa", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _aaa_iv_cases_train():
        rid = f"V34-IV-{len(records) + 1:04d}"
        records.append(_iv_rec34(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv34:{cls}", "iv34",
            "template_instance_v34"))
    kept, drops = V4.validate4(records, "iv34")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_aaa.jsonl"))
    assert_train_clean(kept, "iv_aaa")
    assign_splits(kept, quota=8)
    write_part("iv_aaa", kept)
    return report("iv_aaa", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_aaa", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _aaa_scenarios(TRAIN_VARIANTS):
        sr, te = _srte_pair34(
            f"V34-SR-{len(records) + 1:04d}",
            f"V34-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte34",
            "template_instance_v34", "scen34")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte34",
                               applier=_apply34)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_aaa.jsonl"))
    assert_train_clean(kept, "srte_aaa")
    assign_splits(kept, quota=6)
    write_part("srte_aaa", kept)
    return report("srte_aaa", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v34
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _aaa_iv_cases_holdout():
        rid = f"V34-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec34(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv34:{cls}",
                      "iv34_holdout", "template_instance_v34_holdout")
        r["split"] = "held_out_v34"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv34_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _aaa_scenarios(HOLDOUT_VARIANTS):
        sr, te = _srte_pair34(
            f"V34-HSR-{len(srte_recs) + 1:03d}",
            f"V34-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte34_holdout",
            "template_instance_v34_holdout", "hscen34")
        for r in (sr, te):
            r["split"] = "held_out_v34"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte34_holdout", applier=_apply34)

    out += iv_kept + srte_kept
    prompts = all_prompts(exclude=HOLDOUT_FILE)
    kept, n_overlap = dedupe(out, prompts)
    if n_overlap:
        raise SystemExit(f"holdout overlap: {n_overlap} prompts "
                         f"collide with prior files")
    HOLDOUT_FILE.write_text(
        "".join(json.dumps(r) + "\n" for r in kept))
    return report("holdout", {
        "final": len(kept),
        "by_family": dict(Counter(r["family"] for r in kept)),
        "iv_drops": iv_drops, "srte_drops": srte_drops,
        "overlap_dropped": n_overlap})


# ------------------------------------------------------------ finalize
PART_NAMES = ("iv_aaa", "srte_aaa")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v34 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v34]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v34 parts")
    train_add = sorted((r for r in all_v34 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v34 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v34_additions.jsonl", train_add),
                        ("dev_v34_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v34cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 34):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before34.json")
    after = coverage(base_files + [CORPUS / "train_v34_additions.jsonl",
                                   CORPUS / "dev_v34_additions.jsonl"],
                     "after34.json")
    addendum = {
        "corpus": "v34 additions (tranche 30, DEPTH, IV + SR/TE, "
                  "AAA only; train/dev only; benchmark v1, "
                  "corpora v1-v33 and holdouts v3-v33 frozen, "
                  "untouched; no new combined file — the v3 "
                  "combined train remains the checkpoint)",
        "generator": "gen_corpus_v34.py",
        "plan": "yang-learn/CORPUS_V34_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V34_LOG.md",
        "splits": {
            "train_additions": {
                "total": len(train_add),
                "by_family": dict(Counter(
                    r["family"] for r in train_add)),
                "by_part": {n: sum(
                    1 for r in parts[n] if r["split"] == "train")
                    for n in PART_NAMES}},
            "dev_additions": {
                "total": len(dev_add),
                "by_family": dict(Counter(
                    r["family"] for r in dev_add)),
                "by_part": {n: sum(
                    1 for r in parts[n] if r["split"] == "dev")
                    for n in PART_NAMES}}},
        "held_out_v34": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v34.jsonl",
            "overlap": "zero prompts shared with any v1-v33 "
                       "train/dev file, holdout-v3..v33 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v34_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v34_raw": before["covered_strict_count"],
            "before_v34_normalized":
                before["covered_strict_normalized"],
            "with_v34_additions_raw": after["covered_strict_count"],
            "with_v34_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v33): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v32 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v34_holdout.py, "
                      "verify_v34_iv.py, verify_v34_srte.py); all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: cross-tree must expressions requiring "
            "sibling definition subtrees remain out of IV/SR/TE "
            "scope; the v34 rotation uses only the five AAA headroom classes with "
            "no must/when (plan §1).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was skipped in v34: RS over these leaves already "
            "exists (v33, four of five leaves); this tranche is "
            "IV/SR/TE second-pass depth only (plan §3)."]}
    (CORPUS / "manifest_v34_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v34": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_aaa": gen_iv,
           "srte_aaa": gen_srte}


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args or args == ["all"]:
        names = list(BATCHES) + ["finalize"]
    else:
        names = args
    for name in names:
        if name == "finalize":
            gen_finalize()
        else:
            BATCHES[name](force=force)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
