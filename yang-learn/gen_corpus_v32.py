#!/usr/bin/env python3
"""Corpus v32 generator — DEPTH tranche 30 (IV + SR/TE, AAA).

Plan: yang-learn/CORPUS_V32_PLAN.md. Corpus v1–v31 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v32/*.jsonl, corpus/instances_v32/,
corpus/holdout_v32.jsonl, corpus/train_v32_additions.jsonl,
corpus/dev_v32_additions.jsonl, corpus/manifest_v32_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED, never
relabeled. Holdout-v32 reservations (plan §2) are fixed in this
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
PARTS = CORPUS / "parts_v32"
INST = CORPUS / "instances_v32"
HOLDOUT_FILE = CORPUS / "holdout_v32.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v32

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v32_" not in p.name and p.name != "holdout_v32.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v32":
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


def _iv_rec32(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v32/{inst_subdir}/"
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
    ("aaa_max_sessions_range", _b_maxsess, P_MAXSESS,
     "max-sessions}", "aaa max-sessions",
     "uint16 range 1024..64000",
     (100, 64001), (1024, 64000, 2000, 5000), (64002,), (4242,),
     _comp_sessid_common),
    ("aaa_accounting_jitter_maximum_range", _b_jitter, P_JITTER,
     "/maximum}", "aaa accounting jitter maximum",
     "uint32 range 0..2147483",
     (2147484, 9999999), (0, 2147483, 1000, 5000), (2147485,),
     (4242,), _comp_maxsess2000),
    ("aaa_accounting_update_periodic_range", _b_periodic,
     P_PERIODIC, "/periodic}", "aaa accounting update periodic",
     "uint32 range 1..71582",
     (0, 71583), (1, 71582, 60, 3600), (71584,), (4242,),
     _comp_maxsess2000),
    ("aaa_accounting_delay_start_range", _b_delay, P_DELAY,
     "/extended-delay}", "aaa accounting delay-start "
     "extended-delay", "uint8 range 1..2",
     (0, 3), (1, 2, 1, 2), (4,), (2,), _comp_maxsess2000),
    ("aaa_authentication_attempts_login_range", _b_attempts,
     P_ATTEMPTS, "/login}", "aaa authentication attempts login",
     "uint8 range 1..25",
     (0, 26), (1, 25, 5, 10), (27,), (7,), _comp_maxsess2000),
    ("aaa_login_track_time_range", _b_track, P_TRACK,
     "/success-track-conf-time}", "aaa login "
     "success-track-conf-time", "uint8 range 0..24",
     (25, 100), (0, 24, 12, 6), (26,), (7,), _comp_maxsess2000),
    ("aaa_route_update_period_range", _b_route, P_ROUTE,
     "/update-period}", "aaa route download update-period",
     "uint16 range 1..1440",
     (0, 1441), (1, 1440, 60, 720), (1442,), (424,),
     _comp_maxsess2000),
    ("aaa_dynauth_port_range", _b_dynauth, P_DYNAUTH, "/port}",
     "aaa server radius dynamic-author port",
     "uint16 range 0..65535",
     (65536, 100000), (0, 65535, 3799, 8080), (65537,), (4242,),
     _comp_maxsess2000),
    ("aaa_local_max_fail_range", _b_maxfail, P_MAXFAIL,
     "/max-fail}", "aaa local authentication attempts max-fail",
     "uint16 range 1..65535",
     (0, 65536), (1, 65535, 5, 100), (65537,), (4242,),
     _comp_maxsess2000),
    ("aaa_memory_accounting_disable_range", _b_memdis, P_MEMDIS,
     "/disable}", "aaa memory threshold accounting disable",
     "uint8 range 1..15",
     (0, 16), (1, 15, 5, 10), (17,), (7,), _comp_maxsess2000),
    ("aaa_memory_authentication_reject_range", _b_memrej,
     P_MEMREJ, "/reject}", "aaa memory threshold authentication "
     "reject", "uint8 range 2..15",
     (1, 16), (2, 15, 5, 10), (17,), (7,), _comp_maxsess2000),
    ("aaa_cc_min_length_range", _cc_builder("min-length"),
     P_CC_MINLEN, "/min-length}", "aaa common-criteria "
     "min-length", "uint8 range 1..127",
     (0, 128), (1, 127, 8, 12), (129,), (9,), _comp_maxsess2000),
    ("aaa_cc_char_changes_range", _cc_builder("char-changes"),
     P_CC_CHARCH, "/char-changes}", "aaa common-criteria "
     "char-changes", "uint8 range 1..127",
     (0, 128), (1, 127, 5, 10), (129,), (9,), _comp_maxsess2000),
    ("aaa_cc_character_repetition_range",
     _cc_builder("character-repetition"), P_CC_CHARREP,
     "/character-repetition}", "aaa common-criteria "
     "character-repetition", "uint8 range 2..5",
     (1, 6), (2, 5, 3, 4), (7,), (3,), _comp_maxsess2000),
    ("aaa_cc_lower_case_range", _cc_builder("lower-case"),
     P_CC_LOWER, "/lower-case}", "aaa common-criteria lower-case",
     "uint8 range 0..127",
     (128, 200), (0, 127, 2, 4), (201,), (9,), _comp_maxsess2000),
    ("aaa_cc_upper_case_range", _cc_builder("upper-case"),
     P_CC_UPPER, "/upper-case}", "aaa common-criteria upper-case",
     "uint8 range 0..127",
     (128, 200), (0, 127, 2, 4), (201,), (9,), _comp_maxsess2000),
    ("aaa_cc_numeric_count_range", _cc_builder("numeric-count"),
     P_CC_NUM, "/numeric-count}", "aaa common-criteria "
     "numeric-count", "uint8 range 0..127",
     (128, 200), (0, 127, 1, 3), (201,), (9,), _comp_maxsess2000),
    ("aaa_cc_lifetime_day_range", _cc_life_builder("day"),
     P_CC_DAY, "/day}", "aaa common-criteria lifetime day",
     "uint8 range 0..30",
     (31, 100), (0, 30, 10, 15), (32,), (9,), _comp_maxsess2000),
    ("aaa_cc_lifetime_hours_range", _cc_life_builder("hours"),
     P_CC_HOURS, "/hours}", "aaa common-criteria lifetime hours",
     "uint8 range 0..23",
     (24, 100), (0, 23, 12, 6), (25,), (7,), _comp_maxsess2000),
    ("aaa_radius_deadtime_range", _b_deadtime, P_DEADTIME,
     "/deadtime}", "aaa group radius deadtime",
     "uint16 range 0..1440",
     (1441, 5000), (0, 1440, 60, 300), (1442,), (424,),
     _comp_maxsess2000),
    ("aaa_radius_dscp_acct_range", _b_dscp_acct, P_DSCP_ACCT,
     "/acct}", "aaa group radius dscp acct",
     "uint32 range 1..63",
     (0, 64), (1, 63, 46, 10), (65,), (42,), _comp_maxsess2000),
    ("aaa_tacacsplus_timeout_range", _b_tac_to, P_TAC_TO,
     "/timeout}", "aaa group tacacsplus timeout",
     "uint16 range 1..1000",
     (0, 1001), (1, 1000, 30, 300), (1002,), (42,),
     _comp_maxsess2000),
    ("aaa_accounting_commands_level_range", _b_acct_cmd,
     P_ACCT_CMD_LEVEL, "/level}", "aaa accounting commands level",
     "uint8 range 0..15",
     (16, 100), (0, 15, 7, 11), (17,), (9,), _comp_maxsess2000),
    ("aaa_authorization_commands_level_range", _b_authz_cmd,
     P_AUTHZ_CMD_LEVEL, "/level}", "aaa authorization commands "
     "level", "uint8 range 0..15",
     (16, 100), (0, 15, 7, 11), (17,), (9,), _comp_maxsess2000),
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
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    # session-id enumeration
    for bad in ("bogus", "sometimes"):
        add("aaa_session_id_enum",
            f"aaa with session-id {bad}",
            _leaf("session-id", bad), "invalid",
            "aaa session-id is an enumeration {common, unique}; "
            f"'{bad}' is not a member", "session-id}", P_SESSID)
    for good in ("common", "unique"):
        add("aaa_session_id_enum",
            f"aaa with session-id {good}",
            _leaf("session-id", good), "valid", None,
            "session-id}", P_SESSID)
    # login display enumeration
    for bad in ("bogus", "always"):
        add("aaa_login_display_enum",
            f"aaa login with display {bad}",
            _nested("login", {"display": bad}), "invalid",
            "aaa login display is an enumeration with members "
            f"last-failure, last-success, number-failures; '{bad}' "
            "is not a "
            "member", "/display}", P_DISPLAY)
    for good in ("last-failure", "number-failures"):
        add("aaa_login_display_enum",
            f"aaa login with display {good}",
            _nested("login", {"display": good}), "valid", None,
            "/display}", P_DISPLAY)
    # tacacsplus pick-method enumeration
    for grp, bad in ((GRP_CORE, "bogus"), (GRP_EDGE, "random")):
        add("aaa_tacacsplus_pick_method_enum",
            f"tacacsplus group {grp} with pick-method {bad}",
            _tac_state(grp, {"pick-method": bad}), "invalid",
            "aaa group tacacsplus pick-method is an enumeration "
            "{load-balanced, next, round-robin}; "
            f"'{bad}' is not a member", "/pick-method}",
            P_TAC_PICK)
    for grp, good in ((GRP_CORE, "round-robin"),
                      (GRP_EDGE, "load-balanced")):
        add("aaa_tacacsplus_pick_method_enum",
            f"tacacsplus group {grp} with pick-method {good}",
            _tac_state(grp, {"pick-method": good}), "valid", None,
            "/pick-method}", P_TAC_PICK)
    # radius mac-delimiter enumeration
    for grp, bad in ((GRP_CORE, "bogus"), (GRP_EDGE, "dot")):
        add("aaa_radius_mac_delimiter_enum",
            f"radius group {grp} with mac-delimiter {bad}",
            _radius_state(grp, {"mac-delimiter": bad}), "invalid",
            "aaa group radius mac-delimiter is an enumeration "
            "{colon, hyphen, none, single-hyphen}; "
            f"'{bad}' is not a member", "/mac-delimiter}",
            P_MACDELIM)
    for grp, good in ((GRP_CORE, "hyphen"), (GRP_EDGE, "colon")):
        add("aaa_radius_mac_delimiter_enum",
            f"radius group {grp} with mac-delimiter {good}",
            _radius_state(grp, {"mac-delimiter": good}), "valid",
            None, "/mac-delimiter}", P_MACDELIM)
    # duplicate common-criteria key
    for extra in ({"min-length": 8}, {"upper-case": 2}):
        add("aaa_cc_dup_key",
            f"two common-criteria policies both named {POL_CORE}",
            _s({Q + "common-criteria": [
                {"policy": POL_CORE},
                dict({"policy": POL_CORE}, **extra)]}),
            "invalid",
            "aaa common-criteria is a list keyed by policy; two "
            f"entries named {POL_CORE} violate key uniqueness",
            "non-unique-key", P_CC + "/policy")
    add("aaa_cc_dup_key",
        f"common-criteria policies {POL_CORE} and {POL_EDGE}",
        _s({Q + "common-criteria": [
            {"policy": POL_CORE},
            {"policy": POL_EDGE, "min-length": 8}]}),
        "valid", None, "non-unique-key", P_CC + "/policy")
    add("aaa_cc_dup_key",
        f"common-criteria policies {POL_EDGE} and {POL_CORE}",
        _s({Q + "common-criteria": [
            {"policy": POL_EDGE},
            {"policy": POL_CORE, "upper-case": 2}]}),
        "valid", None, "non-unique-key", P_CC + "/policy")
    # duplicate radius group key
    for extra in ({"deadtime": 60}, {"mac-delimiter": "hyphen"}):
        add("aaa_radius_dup_key",
            f"two radius groups both named {GRP_CORE}",
            _s({Q + "group": {"server": {"radius": [
                {"name": GRP_CORE},
                dict({"name": GRP_CORE}, **extra)]}}}),
            "invalid",
            "aaa group server radius is a list keyed by name; "
            f"two entries named {GRP_CORE} violate key "
            "uniqueness", "non-unique-key", P_RADIUS + "/name")
    add("aaa_radius_dup_key",
        f"radius groups {GRP_CORE} and {GRP_EDGE}",
        _s({Q + "group": {"server": {"radius": [
            {"name": GRP_CORE},
            {"name": GRP_EDGE, "deadtime": 60}]}}}),
        "valid", None, "non-unique-key", P_RADIUS + "/name")
    add("aaa_radius_dup_key",
        f"radius groups {GRP_EDGE} and {GRP_CORE}",
        _s({Q + "group": {"server": {"radius": [
            {"name": GRP_EDGE},
            {"name": GRP_CORE, "mac-delimiter": "hyphen"}]}}}),
        "valid", None, "non-unique-key", P_RADIUS + "/name")
    # duplicate tacacsplus group key
    for extra in ({"timeout": 30}, {"pick-method": "next"}):
        add("aaa_tacacsplus_dup_key",
            f"two tacacsplus groups both named {GRP_CORE}",
            _s({Q + "group": {"server": {"tacacsplus": [
                {"name": GRP_CORE},
                dict({"name": GRP_CORE}, **extra)]}}}),
            "invalid",
            "aaa group server tacacsplus is a list keyed by "
            f"name; two entries named {GRP_CORE} violate key "
            "uniqueness", "non-unique-key", P_TAC + "/name")
    add("aaa_tacacsplus_dup_key",
        f"tacacsplus groups {GRP_CORE} and {GRP_EDGE}",
        _s({Q + "group": {"server": {"tacacsplus": [
            {"name": GRP_CORE},
            {"name": GRP_EDGE, "timeout": 30}]}}}),
        "valid", None, "non-unique-key", P_TAC + "/name")
    add("aaa_tacacsplus_dup_key",
        f"tacacsplus groups {GRP_EDGE} and {GRP_CORE}",
        _s({Q + "group": {"server": {"tacacsplus": [
            {"name": GRP_EDGE},
            {"name": GRP_CORE, "pick-method": "next"}]}}}),
        "valid", None, "non-unique-key", P_TAC + "/name")
    return cases


def _special_cases_holdout():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    add("aaa_session_id_enum",
        "aaa with session-id bogus (holdout)",
        _comp_maxsess4242(_leaf("session-id", "bogus")), "invalid",
        "aaa session-id is an enumeration {common, unique}; "
        "'bogus' is not a member", "session-id}", P_SESSID)
    add("aaa_session_id_enum",
        "aaa with session-id unique (holdout)",
        _comp_maxsess4242(_leaf("session-id", "unique")), "valid",
        None, "session-id}", P_SESSID)
    add("aaa_login_display_enum",
        "aaa login with display bogus (holdout)",
        _comp_maxsess4242(_nested("login", {"display": "bogus"})),
        "invalid",
        "aaa login display is an enumeration with members "
        "last-failure, last-success, number-failures; 'bogus' "
        "is not a member",
        "/display}", P_DISPLAY)
    add("aaa_login_display_enum",
        "aaa login with display last-success (holdout)",
        _comp_maxsess4242(_nested("login",
                                  {"display": "last-success"})),
        "valid", None, "/display}", P_DISPLAY)
    add("aaa_tacacsplus_pick_method_enum",
        "tacacsplus group GRP-HOLDOUT with pick-method bogus "
        "(holdout)",
        _tac_state(GRP_HO, {"pick-method": "bogus"}), "invalid",
        "aaa group tacacsplus pick-method is an enumeration "
        "{load-balanced, next, round-robin}; 'bogus' is not a "
        "member", "/pick-method}", P_TAC_PICK)
    add("aaa_tacacsplus_pick_method_enum",
        "tacacsplus group GRP-HOLDOUT with pick-method next "
        "(holdout)",
        _tac_state(GRP_HO, {"pick-method": "next"}), "valid", None,
        "/pick-method}", P_TAC_PICK)
    add("aaa_radius_mac_delimiter_enum",
        "radius group GRP-HOLDOUT with mac-delimiter bogus "
        "(holdout)",
        _radius_state(GRP_HO, {"mac-delimiter": "bogus"}),
        "invalid",
        "aaa group radius mac-delimiter is an enumeration "
        "{colon, hyphen, none, single-hyphen}; 'bogus' is not a "
        "member", "/mac-delimiter}", P_MACDELIM)
    add("aaa_radius_mac_delimiter_enum",
        "radius group GRP-HOLDOUT with mac-delimiter none "
        "(holdout)",
        _radius_state(GRP_HO, {"mac-delimiter": "none"}), "valid",
        None, "/mac-delimiter}", P_MACDELIM)
    add("aaa_cc_dup_key",
        "two common-criteria policies both named POL-HOLDOUT "
        "(holdout)",
        _s({Q + "common-criteria": [
            {"policy": POL_HO},
            {"policy": POL_HO, "min-length": 8}]}),
        "invalid",
        "aaa common-criteria is a list keyed by policy; two "
        "entries named POL-HOLDOUT violate key uniqueness",
        "non-unique-key", P_CC + "/policy")
    add("aaa_cc_dup_key",
        "common-criteria policies POL-HOLDOUT and "
        "POL-HOLDOUT-KEEP (holdout)",
        _s({Q + "common-criteria": [
            {"policy": POL_HO},
            {"policy": POL_HO_KEEP, "min-length": 8}]}),
        "valid", None, "non-unique-key", P_CC + "/policy")
    add("aaa_radius_dup_key",
        "two radius groups both named GRP-HOLDOUT (holdout)",
        _s({Q + "group": {"server": {"radius": [
            {"name": GRP_HO},
            {"name": GRP_HO, "deadtime": 60}]}}}),
        "invalid",
        "aaa group server radius is a list keyed by name; two "
        "entries named GRP-HOLDOUT violate key uniqueness",
        "non-unique-key", P_RADIUS + "/name")
    add("aaa_radius_dup_key",
        "radius groups GRP-HOLDOUT and GRP-HOLDOUT-KEEP (holdout)",
        _s({Q + "group": {"server": {"radius": [
            {"name": GRP_HO},
            {"name": GRP_HO_KEEP, "deadtime": 60}]}}}),
        "valid", None, "non-unique-key", P_RADIUS + "/name")
    add("aaa_tacacsplus_dup_key",
        "two tacacsplus groups both named GRP-HOLDOUT (holdout)",
        _s({Q + "group": {"server": {"tacacsplus": [
            {"name": GRP_HO},
            {"name": GRP_HO, "timeout": 30}]}}}),
        "invalid",
        "aaa group server tacacsplus is a list keyed by name; "
        "two entries named GRP-HOLDOUT violate key uniqueness",
        "non-unique-key", P_TAC + "/name")
    add("aaa_tacacsplus_dup_key",
        "tacacsplus groups GRP-HOLDOUT and GRP-HOLDOUT-KEEP "
        "(holdout)",
        _s({Q + "group": {"server": {"tacacsplus": [
            {"name": GRP_HO},
            {"name": GRP_HO_KEEP, "timeout": 30}]}}}),
        "valid", None, "non-unique-key", P_TAC + "/name")
    return cases


def _aaa_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[6], spec[7]
        cases += _range_cases(spec, bad, valid[:2], TRAIN_CTX)
        cases += _range_cases(spec, bad, valid[2:], TRAIN_CTX,
                              companion=spec[10], comp_valid=True)
    cases += _special_cases_train()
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
def _srte_pair32(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v32/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v32/{inst_subdir}/"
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
                 "before_file": (f"instances_v32/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v32/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _aaa_scenarios(variants):
    """(template, variant, sentence, before, after, edits, edited)

    Each variant: dict with keys pol, pol_keep, new_pol, grp,
    grp_keep, new_grp, sessid_comp, and (old, new) pairs maxsess,
    sessid, jitter, periodic, attempts, display, track, minlen,
    deadtime, macdelim, tactimeout, pick, route."""
    out = []
    for v, var in enumerate(variants):
        pol, polk = var["pol"], var["pol_keep"]
        grp, grpk = var["grp"], var["grp_keep"]
        pol_e = {P_CC: {"policy": pol}}
        grp_e = {P_RADIUS: {"name": grp}}
        tac_e = {P_TAC: {"name": grp}}
        old, new = var["maxsess"]
        out.append(("aaa_set_max_sessions", v,
                    f"Set the aaa max-sessions from {old} to "
                    f"{new}. Change nothing else.",
                    _leaf("max-sessions", old),
                    _leaf("max-sessions", new),
                    [V4._edit(P_MAXSESS, "set", P_AAA, {}, {},
                              old=old, new=new)], P_MAXSESS))
        # session-id states carry a per-variant max-sessions
        # companion (preserved) — only two enum directions exist,
        # so the companion keeps the four variants' prompts
        # distinct (disclosed in BUILD_V32_LOG).
        old, new = var["sessid"]
        comp = var["sessid_comp"]
        before = _leaf("session-id", old)
        before[ROOT]["aaa"][Q + "max-sessions"] = comp
        after = _leaf("session-id", new)
        after[ROOT]["aaa"][Q + "max-sessions"] = comp
        out.append(("aaa_set_session_id", v,
                    f"Set the aaa session-id from {old} to {new}. "
                    f"Change nothing else.",
                    before, after,
                    [V4._edit(P_SESSID, "set", P_AAA, {}, {},
                              old=old, new=new)], P_SESSID))
        old, new = var["jitter"]
        out.append(("aaa_set_jitter_maximum", v,
                    f"Set the aaa accounting jitter maximum from "
                    f"{old} to {new}. Change nothing else.",
                    _nested("accounting", {"jitter": {"maximum": old}}),
                    _nested("accounting", {"jitter": {"maximum": new}}),
                    [V4._edit(P_JITTER, "set", P_JITTER_C, {}, {},
                              old=old, new=new)], P_JITTER))
        old, new = var["periodic"]
        out.append(("aaa_set_update_periodic", v,
                    f"Set the aaa accounting update periodic from "
                    f"{old} to {new}. Change nothing else.",
                    _nested("accounting", {"update": {"periodic": old}}),
                    _nested("accounting", {"update": {"periodic": new}}),
                    [V4._edit(P_PERIODIC, "set", P_UPDATE, {}, {},
                              old=old, new=new)], P_PERIODIC))
        old, new = var["attempts"]
        out.append(("aaa_set_attempts_login", v,
                    f"Set the aaa authentication attempts login "
                    f"from {old} to {new}. Change nothing else.",
                    _nested("authentication",
                            {"attempts": {"login": old}}),
                    _nested("authentication",
                            {"attempts": {"login": new}}),
                    [V4._edit(P_ATTEMPTS, "set", P_ATTEMPTS_C, {}, {},
                              old=old, new=new)], P_ATTEMPTS))
        old, new = var["display"]
        out.append(("aaa_set_login_display", v,
                    f"Set the aaa login display from {old} to "
                    f"{new}. Change nothing else.",
                    _nested("login", {"display": old}),
                    _nested("login", {"display": new}),
                    [V4._edit(P_DISPLAY, "set", P_LOGIN, {}, {},
                              old=old, new=new)], P_DISPLAY))
        old, new = var["track"]
        out.append(("aaa_set_login_track_time", v,
                    f"Set the aaa login success-track-conf-time "
                    f"from {old} to {new}. Change nothing else.",
                    _nested("login", {"success-track-conf-time": old}),
                    _nested("login", {"success-track-conf-time": new}),
                    [V4._edit(P_TRACK, "set", P_LOGIN, {}, {},
                              old=old, new=new)], P_TRACK))
        old, new = var["minlen"]
        out.append(("aaa_set_cc_min_length", v,
                    f"Set the min-length of aaa common-criteria "
                    f"policy {pol} from {old} to {new}. Change "
                    f"nothing else.",
                    _cc_state(pol, {"min-length": old}),
                    _cc_state(pol, {"min-length": new}),
                    [V4._edit(P_CC_MINLEN, "set", P_CC,
                              {"policy": pol}, pol_e,
                              old=old, new=new)], P_CC_MINLEN))
        old, new = var["deadtime"]
        out.append(("aaa_set_radius_deadtime", v,
                    f"Set the deadtime of aaa radius group {grp} "
                    f"from {old} to {new}. Change nothing else.",
                    _radius_state(grp, {"deadtime": old}),
                    _radius_state(grp, {"deadtime": new}),
                    [V4._edit(P_DEADTIME, "set", P_RADIUS,
                              {"name": grp}, grp_e,
                              old=old, new=new)], P_DEADTIME))
        old, new = var["macdelim"]
        out.append(("aaa_set_radius_mac_delimiter", v,
                    f"Set the mac-delimiter of aaa radius group "
                    f"{grp} from {old} to {new}. Change nothing "
                    f"else.",
                    _radius_state(grp, {"mac-delimiter": old}),
                    _radius_state(grp, {"mac-delimiter": new}),
                    [V4._edit(P_MACDELIM, "set", P_RADIUS,
                              {"name": grp}, grp_e,
                              old=old, new=new)], P_MACDELIM))
        old, new = var["tactimeout"]
        out.append(("aaa_set_tacacsplus_timeout", v,
                    f"Set the timeout of aaa tacacsplus group "
                    f"{grp} from {old} to {new}. Change nothing "
                    f"else.",
                    _tac_state(grp, {"timeout": old}),
                    _tac_state(grp, {"timeout": new}),
                    [V4._edit(P_TAC_TO, "set", P_TAC,
                              {"name": grp}, tac_e,
                              old=old, new=new)], P_TAC_TO))
        old, new = var["pick"]
        out.append(("aaa_set_tacacsplus_pick_method", v,
                    f"Set the pick-method of aaa tacacsplus group "
                    f"{grp} from {old} to {new}. Change nothing "
                    f"else.",
                    _tac_state(grp, {"pick-method": old}),
                    _tac_state(grp, {"pick-method": new}),
                    [V4._edit(P_TAC_PICK, "set", P_TAC,
                              {"name": grp}, tac_e,
                              old=old, new=new)], P_TAC_PICK))
        old, new = var["route"]
        out.append(("aaa_set_route_update_period", v,
                    f"Set the aaa route download update-period "
                    f"from {old} to {new}. Change nothing else.",
                    _nested("route", {"download": {"update-period": old}}),
                    _nested("route", {"download": {"update-period": new}}),
                    [V4._edit(P_ROUTE, "set", P_ROUTE_C, {}, {},
                              old=old, new=new)], P_ROUTE))
        # add common-criteria entry (pre-existing entry in-state)
        npol = var["new_pol"]
        new_entry = {"policy": npol, "min-length": 8}
        out.append(("aaa_add_common_criteria", v,
                    f"Add the aaa common-criteria policy {npol} "
                    f"with min-length 8. Change nothing else.",
                    _cc_state(polk, {}),
                    _s({Q + "common-criteria": [
                        {"policy": polk}, new_entry]}),
                    [V4._edit(P_CC, "add_entry", P_CC,
                              {"policy": npol},
                              {P_CC: {"policy": npol}},
                              new=new_entry)], P_CC_MINLEN))
        # remove common-criteria entry (removed entry carries the
        # variant's min-length so prompts stay distinct)
        rm_entry = {"policy": pol, "min-length": var["minlen"][0]}
        out.append(("aaa_remove_common_criteria", v,
                    f"Remove the aaa common-criteria policy {pol}. "
                    f"Change nothing else.",
                    _s({Q + "common-criteria": [
                        {"policy": polk}, rm_entry]}),
                    _cc_state(polk, {}),
                    [V4._edit(P_CC, "remove_entry", P_CC,
                              {"policy": pol},
                              {P_CC: {"policy": pol}},
                              old=rm_entry)], P_CC_MINLEN))
        # add radius group entry (pre-existing entry in-state)
        ngrp = var["new_grp"]
        new_gentry = {"name": ngrp, "deadtime": 60}
        out.append(("aaa_add_radius_group", v,
                    f"Add the aaa radius group {ngrp} with "
                    f"deadtime 60. Change nothing else.",
                    _radius_state(grpk, {}),
                    _s({Q + "group": {"server": {"radius": [
                        {"name": grpk}, new_gentry]}}}),
                    [V4._edit(P_RADIUS, "add_entry", P_RADIUS,
                              {"name": ngrp},
                              {P_RADIUS: {"name": ngrp}},
                              new=new_gentry)], P_DEADTIME))
        # remove radius group entry (removed entry carries the
        # variant's deadtime so prompts stay distinct)
        rm_gentry = {"name": grp, "deadtime": var["deadtime"][0]}
        out.append(("aaa_remove_radius_group", v,
                    f"Remove the aaa radius group {grp}. Change "
                    f"nothing else.",
                    _s({Q + "group": {"server": {"radius": [
                        {"name": grpk}, rm_gentry]}}}),
                    _radius_state(grpk, {}),
                    [V4._edit(P_RADIUS, "remove_entry", P_RADIUS,
                              {"name": grp},
                              {P_RADIUS: {"name": grp}},
                              old=rm_gentry)], P_DEADTIME))
    return out


TRAIN_VARIANTS = [
    {"pol": POL_CORE, "pol_keep": POL_EDGE, "new_pol": "POL-NEW-A",
     "grp": GRP_CORE, "grp_keep": GRP_EDGE, "new_grp": "GRP-NEW-A",
     "sessid_comp": 2000,
     "maxsess": (2000, 5000), "sessid": ("common", "unique"),
     "jitter": (1000, 5000), "periodic": (60, 3600),
     "attempts": (5, 10),
     "display": ("last-failure", "last-success"),
     "track": (12, 6), "minlen": (8, 12),
     "deadtime": (60, 300), "macdelim": ("hyphen", "colon"),
     "tactimeout": (30, 300),
     "pick": ("round-robin", "load-balanced"),
     "route": (60, 720)},
    {"pol": POL_EDGE, "pol_keep": POL_CORE, "new_pol": "POL-NEW-B",
     "grp": GRP_EDGE, "grp_keep": GRP_CORE, "new_grp": "GRP-NEW-B",
     "sessid_comp": 5000,
     "maxsess": (5000, 1024), "sessid": ("unique", "common"),
     "jitter": (5000, 0), "periodic": (3600, 1),
     "attempts": (10, 1),
     "display": ("last-success", "number-failures"),
     "track": (6, 0), "minlen": (12, 1),
     "deadtime": (300, 0), "macdelim": ("colon", "none"),
     "tactimeout": (300, 1),
     "pick": ("load-balanced", "next"),
     "route": (720, 1)},
    {"pol": POL_CORE, "pol_keep": POL_EDGE, "new_pol": "POL-NEW-C",
     "grp": GRP_CORE, "grp_keep": GRP_EDGE, "new_grp": "GRP-NEW-C",
     "sessid_comp": 3000,
     "maxsess": (1024, 64000), "sessid": ("common", "unique"),
     "jitter": (0, 2147483), "periodic": (1, 71582),
     "attempts": (1, 25),
     "display": ("number-failures", "last-failure"),
     "track": (0, 24), "minlen": (1, 127),
     "deadtime": (0, 1440), "macdelim": ("none", "single-hyphen"),
     "tactimeout": (1, 1000),
     "pick": ("next", "round-robin"),
     "route": (1, 1440)},
    {"pol": POL_EDGE, "pol_keep": POL_CORE, "new_pol": "POL-NEW-D",
     "grp": GRP_EDGE, "grp_keep": GRP_CORE, "new_grp": "GRP-NEW-D",
     "sessid_comp": 4000,
     "maxsess": (64000, 2000), "sessid": ("unique", "common"),
     "jitter": (2147483, 1000), "periodic": (71582, 60),
     "attempts": (25, 5),
     "display": ("last-failure", "number-failures"),
     "track": (24, 12), "minlen": (127, 8),
     "deadtime": (1440, 60), "macdelim": ("single-hyphen", "hyphen"),
     "tactimeout": (1000, 30),
     "pick": ("round-robin", "next"),
     "route": (1440, 60)},
]

HOLDOUT_VARIANTS = [
    {"pol": POL_HO, "pol_keep": POL_HO_KEEP,
     "new_pol": "POL-HOLDOUT-NEW",
     "grp": GRP_HO, "grp_keep": GRP_HO_KEEP,
     "new_grp": "GRP-HOLDOUT-NEW",
     "sessid_comp": 4242,
     "maxsess": (4242, 7777), "sessid": ("common", "unique"),
     "jitter": (4242, 8888), "periodic": (4242, 777),
     "attempts": (7, 3),
     "display": ("number-failures", "last-failure"),
     "track": (7, 3), "minlen": (9, 11),
     "deadtime": (424, 242), "macdelim": ("none", "hyphen"),
     "tactimeout": (42, 142),
     "pick": ("next", "load-balanced"),
     "route": (424, 242)},
]


def _apply32(state, edits):
    """Apply-check applier for v32 (generator-side).

    Mirrors V4.apply_edit's transparent-path walk (reusing its
    _child/_select/list-key helpers) with the v30 fix: the final
    leaf of a set/unset may be stored under its qualified member
    name (Cisco-IOS-XE-aaa:max-sessions is a direct child of the
    aaa augment level); V4.apply_edit assigns the raw segment and
    would create an unqualified duplicate key. Here the existing
    qualified key is resolved first. Batch verifiers re-implement
    this independently (verify_v32_common.apply_edits)."""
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
        rid = f"V32-IV-{len(records) + 1:04d}"
        records.append(_iv_rec32(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv32:{cls}", "iv32",
            "template_instance_v32"))
    kept, drops = V4.validate4(records, "iv32")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_aaa.jsonl"))
    assert_train_clean(kept, "iv_aaa")
    assign_splits(kept, quota=12)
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
        sr, te = _srte_pair32(
            f"V32-SR-{len(records) + 1:04d}",
            f"V32-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte32",
            "template_instance_v32", "scen32")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte32",
                               applier=_apply32)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_aaa.jsonl"))
    assert_train_clean(kept, "srte_aaa")
    assign_splits(kept, quota=10)
    write_part("srte_aaa", kept)
    return report("srte_aaa", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v32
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
        rid = f"V32-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec32(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv32:{cls}",
                      "iv32_holdout", "template_instance_v32_holdout")
        r["split"] = "held_out_v32"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv32_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _aaa_scenarios(HOLDOUT_VARIANTS):
        sr, te = _srte_pair32(
            f"V32-HSR-{len(srte_recs) + 1:03d}",
            f"V32-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte32_holdout",
            "template_instance_v32_holdout", "hscen32")
        for r in (sr, te):
            r["split"] = "held_out_v32"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte32_holdout", applier=_apply32)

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
    all_v32 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v32]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v32 parts")
    train_add = sorted((r for r in all_v32 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v32 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v32_additions.jsonl", train_add),
                        ("dev_v32_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v32cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 32):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before32.json")
    after = coverage(base_files + [CORPUS / "train_v32_additions.jsonl",
                                   CORPUS / "dev_v32_additions.jsonl"],
                     "after32.json")
    addendum = {
        "corpus": "v32 additions (tranche 30, DEPTH, IV + SR/TE, "
                  "AAA only; train/dev only; benchmark v1, "
                  "corpora v1-v31 and holdouts v3-v31 frozen, "
                  "untouched; no new combined file — the v3 "
                  "combined train remains the checkpoint)",
        "generator": "gen_corpus_v32.py",
        "plan": "yang-learn/CORPUS_V32_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V32_LOG.md",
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
        "held_out_v32": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v32.jsonl",
            "overlap": "zero prompts shared with any v1-v32 "
                       "train/dev file, holdout-v3..v31 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v32_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v32_raw": before["covered_strict_count"],
            "before_v32_normalized":
                before["covered_strict_normalized"],
            "with_v32_additions_raw": after["covered_strict_count"],
            "with_v32_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v31): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v32 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v32_holdout.py, "
                      "verify_v32_iv.py, verify_v32_srte.py); all "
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
            "scope; the v32 rotation uses only AAA classes with "
            "no must/when (plan §1).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v32: AAA RS profiles need "
            "new declarative predicate design (plan §3)."]}
    (CORPUS / "manifest_v32_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v32": len(holdout),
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
