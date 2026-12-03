#!/usr/bin/env python3
"""Corpus v35 generator — DEPTH tranche 33 (IV + SR/TE, AAA second
subtree).

Plan: yang-learn/CORPUS_V35_PLAN.md. Corpus v1–v34 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v35/*.jsonl, corpus/instances_v35/,
corpus/holdout_v35.jsonl, corpus/train_v35_additions.jsonl,
corpus/dev_v35_additions.jsonl, corpus/manifest_v35_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED, never
relabeled. Holdout-v35 reservations (plan §2) are fixed in this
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
PARTS = CORPUS / "parts_v35"
INST = CORPUS / "instances_v35"
HOLDOUT_FILE = CORPUS / "holdout_v35.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v35

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v35_" not in p.name and p.name != "holdout_v35.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v35":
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
GRP_CORE, GRP_EDGE = "GRP-CORE", "GRP-EDGE"
ATTR_CORE, ATTR_EDGE = "ATTR-CORE", "ATTR-EDGE"
SRV_R_CORE, SRV_R_EDGE = "10.0.0.1", "10.0.0.3"
SRV_T_CORE, SRV_T_EDGE = "10.0.0.2", "10.0.0.4"
GRP_HO, GRP_HO_KEEP = "GRP-HOLDOUT", "GRP-HOLDOUT-KEEP"
ATTR_HO, ATTR_HO_KEEP = "ATTR-HOLDOUT", "ATTR-HOLDOUT-KEEP"
SRV_R_HO, SRV_T_HO = "10.9.9.9", "10.9.9.8"
HOLDOUT_MARKERS = ("HOLDOUT",)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")
        for ho_ip in (SRV_R_HO, SRV_T_HO):
            if ho_ip in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"server-private name {ho_ip}")


# ------------------------------------------------------------ AAA states
Q = "Cisco-IOS-XE-aaa:"

P_AAA = "/native/aaa"
P_MAXSESS = P_AAA + "/max-sessions"
P_GRP = P_AAA + "/group/server"
P_RADIUS = P_GRP + "/radius"
P_DSCP_AUTH = P_RADIUS + "/dscp/auth"
P_DSCP_C = P_RADIUS + "/dscp"
P_RCACHE_EXP = P_RADIUS + "/cache/expiry-time/expiry"
P_RCACHE_C = P_RADIUS + "/cache/expiry-time"
P_SP_R = P_RADIUS + "/server-private"
P_SP_ACCT = P_SP_R + "/acct-port"
P_SP_AUTH = P_SP_R + "/auth-port"
P_SP_RETRANS = P_SP_R + "/retransmit"
P_SP_TIMEOUT = P_SP_R + "/timeout"
P_TAC = P_GRP + "/tacacsplus"
P_TCACHE_EXP = P_TAC + "/cache/expiry"
P_TCACHE_C = P_TAC + "/cache"
P_SP_T = P_TAC + "/server-private"
P_SPT_PORT = P_SP_T + "/port"
P_SPT_TIMEOUT = P_SP_T + "/timeout"
P_SRV = P_AAA + "/server/radius"
P_TLS_PORT = P_SRV + "/dynamic-author/tls/port"
P_TLS_C = P_SRV + "/dynamic-author/tls"
P_PROXY = P_SRV + "/proxy"
P_PT_ACCTSTOP = P_PROXY + "/timer/disconnect/acct-stop"
P_PT_REAUTH = P_PROXY + "/timer/disconnect/reauth-fail"
P_PT_DISC_C = P_PROXY + "/timer/disconnect"
P_PT_IPADDR = P_PROXY + "/timer/ip-address"
P_PT_RECONN = P_PROXY + "/timer/reconnect"
P_PT_REQUEST = P_PROXY + "/timer/request"
P_PT_ROAMING = P_PROXY + "/timer/roaming"
P_PT_C = P_PROXY + "/timer"
P_SI_ATTR = P_PROXY + "/session-identifier/attribute"
P_SI_C = P_PROXY + "/session-identifier"
P_SI_VSA_TYPE = P_PROXY + "/session-identifier/vsa/type"
P_SI_VSA_VENDOR = P_PROXY + "/session-identifier/vsa/vendor"
P_SI_VSA_C = P_PROXY + "/session-identifier/vsa"
P_ATTR_LIST = P_AAA + "/attribute/list"
P_ATTR_TYPE = P_ATTR_LIST + "/attribute/type"
P_ATTR_TAG = P_ATTR_TYPE + "/tag"
P_ATTR_TYPE_C = P_ATTR_LIST + "/attribute"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _s(inner) -> dict:
    return {ROOT: {"aaa": inner}}


def _radius_state(grp, leafdict) -> dict:
    return _s({Q + "group": {"server": {
        "radius": [dict({"name": grp}, **leafdict)]}}})


def _tac_state(grp, leafdict) -> dict:
    return _s({Q + "group": {"server": {
        "tacacsplus": [dict({"name": grp}, **leafdict)]}}})


def _srv_state(inner) -> dict:
    return _s({Q + "server": {"radius": inner}})


def _attr_state(lst, entries) -> dict:
    return _s({Q + "attribute": {"list": [
        {"name": lst, "attribute": {"type": entries}}]}})


def _attr_entry(an, av, tag) -> dict:
    return {"attr-name": an, "attr-value": av, "tag": tag}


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


def _iv_rec35(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v35/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1. Builders take (value, ctx).
# (cls, builder, path, node, noun, type_text,
#  train_bad, train_valid, holdout_bad, holdout_valid, comp)
def _b_dscp_auth(v, ctx):
    return _radius_state(ctx["grp"], {"dscp": {"auth": v}})


def _b_rcache_exp(v, ctx):
    return _radius_state(ctx["grp"],
                         {"cache": {"expiry-time": {"expiry": v}}})


def _b_tcache_exp(v, ctx):
    return _tac_state(ctx["grp"], {"cache": {"expiry": v}})


def _b_tls_port(v, ctx):
    return _srv_state({"dynamic-author": {"tls": {"port": v}}})


def _pt_builder(sub):
    def build(v, ctx):
        node = v
        for seg in reversed(sub):
            node = {seg: node}
        return _srv_state({"proxy": {"timer": node}})
    return build


def _b_si_attr(v, ctx):
    return _srv_state({"proxy": {"session-identifier":
                                 {"attribute": v}}})


def _b_si_vsa_type(v, ctx):
    return _srv_state({"proxy": {"session-identifier":
                                 {"vsa": {"type": v}}}})


def _b_si_vsa_vendor(v, ctx):
    return _srv_state({"proxy": {"session-identifier":
                                 {"vsa": {"vendor": v}}}})


def _b_sp_acct(v, ctx):
    return _radius_state(ctx["grp"], {"server-private": [
        {"name": ctx["srv_r"], "acct-port": v}]})


def _b_sp_auth(v, ctx):
    return _radius_state(ctx["grp"], {"server-private": [
        {"name": ctx["srv_r"], "auth-port": v}]})


def _b_sp_retrans(v, ctx):
    return _radius_state(ctx["grp"], {"server-private": [
        {"name": ctx["srv_r"], "retransmit": v}]})


def _b_sp_timeout(v, ctx):
    return _radius_state(ctx["grp"], {"server-private": [
        {"name": ctx["srv_r"], "timeout": v}]})


def _b_spt_port(v, ctx):
    return _tac_state(ctx["grp"], {"server-private": [
        {"name": ctx["srv_t"], "port": v}]})


def _b_spt_timeout(v, ctx):
    return _tac_state(ctx["grp"], {"server-private": [
        {"name": ctx["srv_t"], "timeout": v}]})


def _b_attr_tag(v, ctx):
    return _attr_state(ctx["lst"],
                       [_attr_entry(ctx["an"], ctx["av"], v)])


def _comp_maxsess2000(state):
    state[ROOT]["aaa"][Q + "max-sessions"] = 2000
    return state


def _comp_maxsess4242(state):
    state[ROOT]["aaa"][Q + "max-sessions"] = 4242
    return state


RANGE_SPECS = [
    ("aaa_radius_dscp_auth_range", _b_dscp_auth, P_DSCP_AUTH,
     "/auth}", "aaa group radius dscp auth",
     "uint32 range 1..63",
     (0, 64), (1, 63, 46, 10), (65,), (42,), _comp_maxsess2000),
    ("aaa_radius_cache_expiry_range", _b_rcache_exp, P_RCACHE_EXP,
     "/expiry}", "aaa group radius cache expiry-time expiry",
     "uint32 range 0..2147483647",
     (2147483648, 4294967295), (0, 2147483647, 3600, 86400),
     (2147483649,), (424242,), _comp_maxsess2000),
    ("aaa_tacacsplus_cache_expiry_range", _b_tcache_exp,
     P_TCACHE_EXP, "/expiry}", "aaa group tacacsplus cache expiry",
     "uint32 range 0..2147483647",
     (2147483648, 4294967295), (0, 2147483647, 3600, 86400),
     (2147483649,), (424242,), _comp_maxsess2000),
    ("aaa_dynauth_tls_port_range", _b_tls_port, P_TLS_PORT,
     "/port}", "aaa server radius dynamic-author tls port",
     "uint16 range 0..65535",
     (65536, 100000), (0, 65535, 2083, 3799), (65537,), (4242,),
     _comp_maxsess2000),
    ("aaa_proxy_timer_acct_stop_range",
     _pt_builder(["disconnect", "acct-stop"]), P_PT_ACCTSTOP,
     "/acct-stop}", "aaa server radius proxy timer disconnect "
     "acct-stop", "uint16 range 0..43200",
     (43201, 99999), (0, 43200, 100, 3600), (43202,), (4242,),
     _comp_maxsess2000),
    ("aaa_proxy_timer_reauth_fail_range",
     _pt_builder(["disconnect", "reauth-fail"]), P_PT_REAUTH,
     "/reauth-fail}", "aaa server radius proxy timer disconnect "
     "reauth-fail", "uint16 range 0..43200",
     (43201, 99999), (0, 43200, 100, 3600), (43202,), (4242,),
     _comp_maxsess2000),
    ("aaa_proxy_timer_ip_address_range",
     _pt_builder(["ip-address"]), P_PT_IPADDR,
     "/ip-address}", "aaa server radius proxy timer ip-address",
     "uint16 range 0..43200",
     (43201, 99999), (0, 43200, 100, 3600), (43202,), (4242,),
     _comp_maxsess2000),
    ("aaa_proxy_timer_reconnect_range",
     _pt_builder(["reconnect"]), P_PT_RECONN,
     "/reconnect}", "aaa server radius proxy timer reconnect",
     "uint16 range 0..43200",
     (43201, 99999), (0, 43200, 100, 3600), (43202,), (4242,),
     _comp_maxsess2000),
    ("aaa_proxy_timer_request_range",
     _pt_builder(["request"]), P_PT_REQUEST,
     "/request}", "aaa server radius proxy timer request",
     "uint16 range 0..43200",
     (43201, 99999), (0, 43200, 100, 3600), (43202,), (4242,),
     _comp_maxsess2000),
    ("aaa_proxy_timer_roaming_range",
     _pt_builder(["roaming"]), P_PT_ROAMING,
     "/roaming}", "aaa server radius proxy timer roaming",
     "uint16 range 0..43200",
     (43201, 99999), (0, 43200, 100, 3600), (43202,), (4242,),
     _comp_maxsess2000),
    ("aaa_proxy_si_attribute_range", _b_si_attr, P_SI_ATTR,
     "/attribute}", "aaa server radius proxy session-identifier "
     "attribute", "uint8 range 1..255",
     (0, 256), (1, 255, 44, 61), (257,), (99,), _comp_maxsess2000),
    ("aaa_proxy_si_vsa_type_range", _b_si_vsa_type, P_SI_VSA_TYPE,
     "/type}", "aaa server radius proxy session-identifier vsa "
     "type", "uint8 range 1..255",
     (0, 256), (1, 255, 26, 9), (257,), (99,), _comp_maxsess2000),
    ("aaa_proxy_si_vsa_vendor_range", _b_si_vsa_vendor,
     P_SI_VSA_VENDOR, "/vendor}", "aaa server radius proxy "
     "session-identifier vsa vendor", "uint16 range 1..65535",
     (0, 65536), (1, 65535, 9, 10415), (65537,), (4242,),
     _comp_maxsess2000),
    ("aaa_radius_sp_acct_port_range", _b_sp_acct, P_SP_ACCT,
     "/acct-port}", "aaa group radius server-private acct-port",
     "uint16 range 0..65534",
     (65535, 70000), (0, 65534, 1813, 1646), (65536,), (2424,),
     _comp_maxsess2000),
    ("aaa_radius_sp_auth_port_range", _b_sp_auth, P_SP_AUTH,
     "/auth-port}", "aaa group radius server-private auth-port",
     "uint16 range 0..65534",
     (65535, 70000), (0, 65534, 1812, 1645), (65536,), (2424,),
     _comp_maxsess2000),
    ("aaa_radius_sp_retransmit_range", _b_sp_retrans, P_SP_RETRANS,
     "/retransmit}", "aaa group radius server-private retransmit",
     "uint8 range 0..100",
     (101, 200), (0, 100, 3, 5), (102,), (7,), _comp_maxsess2000),
    ("aaa_radius_sp_timeout_range", _b_sp_timeout, P_SP_TIMEOUT,
     "/timeout}", "aaa group radius server-private timeout",
     "uint16 range 1..1000",
     (0, 1001), (1, 1000, 5, 30), (1002,), (42,),
     _comp_maxsess2000),
    ("aaa_tacacsplus_sp_port_range", _b_spt_port, P_SPT_PORT,
     "/port}", "aaa group tacacsplus server-private port",
     "uint16 range 1..65535",
     (0, 65536), (1, 65535, 49, 100), (65537,), (4242,),
     _comp_maxsess2000),
    ("aaa_tacacsplus_sp_timeout_range", _b_spt_timeout,
     P_SPT_TIMEOUT, "/timeout}", "aaa group tacacsplus "
     "server-private timeout", "uint16 range 1..1000",
     (0, 1001), (1, 1000, 30, 60), (1002,), (42,),
     _comp_maxsess2000),
    ("aaa_attribute_type_tag_range", _b_attr_tag, P_ATTR_TAG,
     "/tag}", "aaa attribute list type tag",
     "uint8 range 1..31",
     (0, 32), (1, 31, 5, 10), (33,), (7,), _comp_maxsess2000),
]
TRAIN_CTX = {"grp": GRP_CORE, "srv_r": SRV_R_CORE,
             "srv_t": SRV_T_CORE, "lst": ATTR_CORE,
             "an": "password", "av": "x"}
HOLDOUT_CTX = {"grp": GRP_HO, "srv_r": SRV_R_HO,
               "srv_t": SRV_T_HO, "lst": ATTR_HO,
               "an": "password", "av": "holdout-x"}


def _range_cases(spec, bad_values, valid_values, ctx,
                 companion=None, comp_valid=False):
    """v32/v34 semantics: the companion distinguishes repeated BAD
    values in round B; valids are distinct by value. Holdout calls
    pass comp_valid=True so every holdout state carries the
    holdout companion (plan §2)."""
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

    # duplicate radius server-private key
    for extra in ({"timeout": 5}, {"retransmit": 3}):
        add("aaa_radius_sp_dup_key",
            f"two radius server-private entries both named "
            f"{SRV_R_CORE}",
            _radius_state(GRP_CORE, {"server-private": [
                {"name": SRV_R_CORE},
                dict({"name": SRV_R_CORE}, **extra)]}),
            "invalid",
            "aaa group server radius server-private is a list "
            f"keyed by name; two entries named {SRV_R_CORE} "
            "violate key uniqueness",
            "non-unique-key", P_SP_R + "/name")
    add("aaa_radius_sp_dup_key",
        f"radius server-private entries {SRV_R_CORE} and "
        f"{SRV_R_EDGE}",
        _radius_state(GRP_CORE, {"server-private": [
            {"name": SRV_R_CORE},
            {"name": SRV_R_EDGE, "timeout": 5}]}),
        "valid", None, "non-unique-key", P_SP_R + "/name")
    add("aaa_radius_sp_dup_key",
        f"radius server-private entries {SRV_R_EDGE} and "
        f"{SRV_R_CORE}",
        _radius_state(GRP_CORE, {"server-private": [
            {"name": SRV_R_EDGE},
            {"name": SRV_R_CORE, "retransmit": 3}]}),
        "valid", None, "non-unique-key", P_SP_R + "/name")
    # duplicate tacacsplus server-private key
    for extra in ({"timeout": 30}, {"port": 49}):
        add("aaa_tacacsplus_sp_dup_key",
            f"two tacacsplus server-private entries both named "
            f"{SRV_T_CORE}",
            _tac_state(GRP_CORE, {"server-private": [
                {"name": SRV_T_CORE},
                dict({"name": SRV_T_CORE}, **extra)]}),
            "invalid",
            "aaa group server tacacsplus server-private is a "
            f"list keyed by name; two entries named {SRV_T_CORE} "
            "violate key uniqueness",
            "non-unique-key", P_SP_T + "/name")
    add("aaa_tacacsplus_sp_dup_key",
        f"tacacsplus server-private entries {SRV_T_CORE} and "
        f"{SRV_T_EDGE}",
        _tac_state(GRP_CORE, {"server-private": [
            {"name": SRV_T_CORE},
            {"name": SRV_T_EDGE, "timeout": 30}]}),
        "valid", None, "non-unique-key", P_SP_T + "/name")
    add("aaa_tacacsplus_sp_dup_key",
        f"tacacsplus server-private entries {SRV_T_EDGE} and "
        f"{SRV_T_CORE}",
        _tac_state(GRP_CORE, {"server-private": [
            {"name": SRV_T_EDGE},
            {"name": SRV_T_CORE, "port": 49}]}),
        "valid", None, "non-unique-key", P_SP_T + "/name")
    # duplicate attribute type key pair
    for tag2 in (6, 8):
        add("aaa_attribute_type_dup_key",
            f"two attribute type entries both keyed password/x "
            f"in list {ATTR_CORE}",
            _attr_state(ATTR_CORE, [
                _attr_entry("password", "x", 5),
                _attr_entry("password", "x", tag2)]),
            "invalid",
            "aaa attribute list attribute type is a list keyed "
            "by attr-name and attr-value; two entries keyed "
            "(password, x) violate key uniqueness",
            "non-unique-key", P_ATTR_TYPE + "/attr-name")
    add("aaa_attribute_type_dup_key",
        f"attribute type entries keyed password/x and "
        f"password/y in list {ATTR_CORE}",
        _attr_state(ATTR_CORE, [
            _attr_entry("password", "x", 5),
            _attr_entry("password", "y", 6)]),
        "valid", None, "non-unique-key", P_ATTR_TYPE + "/attr-name")
    add("aaa_attribute_type_dup_key",
        f"attribute type entries keyed password/y and "
        f"password/x in list {ATTR_CORE}",
        _attr_state(ATTR_CORE, [
            _attr_entry("password", "y", 5),
            _attr_entry("password", "x", 6)]),
        "valid", None, "non-unique-key", P_ATTR_TYPE + "/attr-name")
    # duplicate attribute list key
    for with_type in (True, False):
        second = {"name": ATTR_CORE}
        if with_type:
            second["attribute"] = {"type": [
                _attr_entry("password", "x", 5)]}
        add("aaa_attribute_list_dup_key",
            f"two attribute lists both named {ATTR_CORE}",
            _s({Q + "attribute": {"list": [
                {"name": ATTR_CORE}, second]}}),
            "invalid",
            "aaa attribute list is a list keyed by name; two "
            f"entries named {ATTR_CORE} violate key uniqueness",
            "non-unique-key", P_ATTR_LIST + "/name")
    add("aaa_attribute_list_dup_key",
        f"attribute lists {ATTR_CORE} and {ATTR_EDGE}",
        _s({Q + "attribute": {"list": [
            {"name": ATTR_CORE}, {"name": ATTR_EDGE}]}}),
        "valid", None, "non-unique-key", P_ATTR_LIST + "/name")
    add("aaa_attribute_list_dup_key",
        f"attribute lists {ATTR_EDGE} and {ATTR_CORE}",
        _s({Q + "attribute": {"list": [
            {"name": ATTR_EDGE}, {"name": ATTR_CORE}]}}),
        "valid", None, "non-unique-key", P_ATTR_LIST + "/name")
    return cases


def _special_cases_holdout():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    add("aaa_radius_sp_dup_key",
        f"two radius server-private entries both named "
        f"{SRV_R_HO} (holdout)",
        _radius_state(GRP_HO, {"server-private": [
            {"name": SRV_R_HO},
            {"name": SRV_R_HO, "timeout": 5}]}),
        "invalid",
        "aaa group server radius server-private is a list keyed "
        f"by name; two entries named {SRV_R_HO} violate key "
        "uniqueness", "non-unique-key", P_SP_R + "/name")
    add("aaa_radius_sp_dup_key",
        f"radius server-private entries {SRV_R_HO} and "
        f"10.9.9.7 (holdout)",
        _radius_state(GRP_HO, {"server-private": [
            {"name": SRV_R_HO},
            {"name": "10.9.9.7", "timeout": 5}]}),
        "valid", None, "non-unique-key", P_SP_R + "/name")
    add("aaa_tacacsplus_sp_dup_key",
        f"two tacacsplus server-private entries both named "
        f"{SRV_T_HO} (holdout)",
        _tac_state(GRP_HO, {"server-private": [
            {"name": SRV_T_HO},
            {"name": SRV_T_HO, "timeout": 30}]}),
        "invalid",
        "aaa group server tacacsplus server-private is a list "
        f"keyed by name; two entries named {SRV_T_HO} violate "
        "key uniqueness", "non-unique-key", P_SP_T + "/name")
    add("aaa_tacacsplus_sp_dup_key",
        f"tacacsplus server-private entries {SRV_T_HO} and "
        f"10.9.9.6 (holdout)",
        _tac_state(GRP_HO, {"server-private": [
            {"name": SRV_T_HO},
            {"name": "10.9.9.6", "timeout": 30}]}),
        "valid", None, "non-unique-key", P_SP_T + "/name")
    add("aaa_attribute_type_dup_key",
        "two attribute type entries both keyed password/"
        "holdout-x in list ATTR-HOLDOUT (holdout)",
        _attr_state(ATTR_HO, [
            _attr_entry("password", "holdout-x", 5),
            _attr_entry("password", "holdout-x", 6)]),
        "invalid",
        "aaa attribute list attribute type is a list keyed by "
        "attr-name and attr-value; two entries keyed (password, "
        "holdout-x) violate key uniqueness",
        "non-unique-key", P_ATTR_TYPE + "/attr-name")
    add("aaa_attribute_type_dup_key",
        "attribute type entries keyed password/holdout-x and "
        "password/holdout-y in list ATTR-HOLDOUT (holdout)",
        _attr_state(ATTR_HO, [
            _attr_entry("password", "holdout-x", 5),
            _attr_entry("password", "holdout-y", 6)]),
        "valid", None, "non-unique-key", P_ATTR_TYPE + "/attr-name")
    add("aaa_attribute_list_dup_key",
        "two attribute lists both named ATTR-HOLDOUT (holdout)",
        _s({Q + "attribute": {"list": [
            {"name": ATTR_HO}, {"name": ATTR_HO}]}}),
        "invalid",
        "aaa attribute list is a list keyed by name; two entries "
        "named ATTR-HOLDOUT violate key uniqueness",
        "non-unique-key", P_ATTR_LIST + "/name")
    add("aaa_attribute_list_dup_key",
        "attribute lists ATTR-HOLDOUT and ATTR-HOLDOUT-KEEP "
        "(holdout)",
        _s({Q + "attribute": {"list": [
            {"name": ATTR_HO}, {"name": ATTR_HO_KEEP}]}}),
        "valid", None, "non-unique-key", P_ATTR_LIST + "/name")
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
                              companion=_comp_maxsess4242,
                              comp_valid=True)
    cases += _special_cases_holdout()
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair35(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v35/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v35/{inst_subdir}/"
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
                 "before_file": (f"instances_v35/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v35/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _aaa_scenarios(variants):
    """(template, variant, sentence, before, after, edits, edited)"""
    out = []
    for v, var in enumerate(variants):
        grp = var["grp"]
        srv_r, srv_t = var["srv_r"], var["srv_t"]
        lst, an, av = var["lst"], var["an"], var["av"]
        grp_e = {P_RADIUS: {"name": grp}}
        grp_t = {P_TAC: {"name": grp}}
        spr_e = {P_RADIUS: {"name": grp}, P_SP_R: {"name": srv_r}}
        spt_e = {P_TAC: {"name": grp}, P_SP_T: {"name": srv_t}}
        type_e = {P_ATTR_LIST: {"name": lst},
                  P_ATTR_TYPE: {"attr-name": an, "attr-value": av}}

        def set_scen(tname, key, noun, before, after, edit, path):
            old, new = var[key]
            out.append((tname, v,
                        f"Set the {noun} from {old} to {new}. "
                        f"Change nothing else.",
                        before, after, [edit], path))

        old, new = var["dscp"]
        set_scen("aaa_set_radius_dscp_auth", "dscp",
                 f"dscp auth of aaa radius group {grp}",
                 _radius_state(grp, {"dscp": {"auth": old}}),
                 _radius_state(grp, {"dscp": {"auth": new}}),
                 V4._edit(P_DSCP_AUTH, "set", P_RADIUS,
                          {"name": grp}, grp_e, old=old, new=new),
                 P_DSCP_AUTH)
        old, new = var["tls"]
        set_scen("aaa_set_dynauth_tls_port", "tls",
                 "aaa server radius dynamic-author tls port",
                 _srv_state({"dynamic-author": {"tls": {"port": old}}}),
                 _srv_state({"dynamic-author": {"tls": {"port": new}}}),
                 V4._edit(P_TLS_PORT, "set", P_TLS_C, {}, {},
                          old=old, new=new), P_TLS_PORT)
        for key, tname, sub, path, cont, noun in (
                ("pt_acctstop", "aaa_set_proxy_timer_acct_stop",
                 ("disconnect", "acct-stop"), P_PT_ACCTSTOP,
                 P_PT_DISC_C, "acct-stop"),
                ("pt_reauth", "aaa_set_proxy_timer_reauth_fail",
                 ("disconnect", "reauth-fail"), P_PT_REAUTH,
                 P_PT_DISC_C, "reauth-fail"),
                ("pt_ipaddr", "aaa_set_proxy_timer_ip_address",
                 ("ip-address",), P_PT_IPADDR, P_PT_C, "ip-address"),
                ("pt_reconn", "aaa_set_proxy_timer_reconnect",
                 ("reconnect",), P_PT_RECONN, P_PT_C, "reconnect"),
                ("pt_request", "aaa_set_proxy_timer_request",
                 ("request",), P_PT_REQUEST, P_PT_C, "request"),
                ("pt_roaming", "aaa_set_proxy_timer_roaming",
                 ("roaming",), P_PT_ROAMING, P_PT_C, "roaming")):
            old, new = var[key]

            def timer_state(val, sub=sub):
                node = val
                for seg in reversed(sub):
                    node = {seg: node}
                return _srv_state({"proxy": {"timer": node}})

            set_scen(tname, key,
                     f"aaa server radius proxy timer {noun}",
                     timer_state(old), timer_state(new),
                     V4._edit(path, "set", cont, {}, {},
                              old=old, new=new), path)
        old, new = var["si_attr"]
        set_scen("aaa_set_proxy_si_attribute", "si_attr",
                 "aaa server radius proxy session-identifier "
                 "attribute",
                 _srv_state({"proxy": {"session-identifier":
                                       {"attribute": old}}}),
                 _srv_state({"proxy": {"session-identifier":
                                       {"attribute": new}}}),
                 V4._edit(P_SI_ATTR, "set", P_SI_C, {}, {},
                          old=old, new=new), P_SI_ATTR)
        old, new = var["si_type"]
        set_scen("aaa_set_proxy_si_vsa_type", "si_type",
                 "aaa server radius proxy session-identifier vsa "
                 "type",
                 _srv_state({"proxy": {"session-identifier":
                                       {"vsa": {"type": old}}}}),
                 _srv_state({"proxy": {"session-identifier":
                                       {"vsa": {"type": new}}}}),
                 V4._edit(P_SI_VSA_TYPE, "set", P_SI_VSA_C, {}, {},
                          old=old, new=new), P_SI_VSA_TYPE)
        old, new = var["si_vendor"]
        set_scen("aaa_set_proxy_si_vsa_vendor", "si_vendor",
                 "aaa server radius proxy session-identifier vsa "
                 "vendor",
                 _srv_state({"proxy": {"session-identifier":
                                       {"vsa": {"vendor": old}}}}),
                 _srv_state({"proxy": {"session-identifier":
                                       {"vsa": {"vendor": new}}}}),
                 V4._edit(P_SI_VSA_VENDOR, "set", P_SI_VSA_C, {}, {},
                          old=old, new=new), P_SI_VSA_VENDOR)
        old, new = var["rcache"]
        set_scen("aaa_set_radius_cache_expiry", "rcache",
                 f"cache expiry-time expiry of aaa radius group "
                 f"{grp}",
                 _radius_state(grp, {"cache": {
                     "expiry-time": {"expiry": old}}}),
                 _radius_state(grp, {"cache": {
                     "expiry-time": {"expiry": new}}}),
                 V4._edit(P_RCACHE_EXP, "set", P_RADIUS,
                          {"name": grp}, grp_e, old=old, new=new),
                 P_RCACHE_EXP)
        old, new = var["tcache"]
        set_scen("aaa_set_tacacsplus_cache_expiry", "tcache",
                 f"cache expiry of aaa tacacsplus group {grp}",
                 _tac_state(grp, {"cache": {"expiry": old}}),
                 _tac_state(grp, {"cache": {"expiry": new}}),
                 V4._edit(P_TCACHE_EXP, "set", P_TAC,
                          {"name": grp}, grp_t, old=old, new=new),
                 P_TCACHE_EXP)
        old, new = var["sp_acct"]
        set_scen("aaa_set_radius_sp_acct_port", "sp_acct",
                 f"acct-port of radius server-private {srv_r} in "
                 f"group {grp}",
                 _radius_state(grp, {"server-private": [
                     {"name": srv_r, "acct-port": old}]}),
                 _radius_state(grp, {"server-private": [
                     {"name": srv_r, "acct-port": new}]}),
                 V4._edit(P_SP_ACCT, "set", P_SP_R,
                          {"name": srv_r}, spr_e, old=old, new=new),
                 P_SP_ACCT)
        old, new = var["sp_timeout"]
        set_scen("aaa_set_radius_sp_timeout", "sp_timeout",
                 f"timeout of radius server-private {srv_r} in "
                 f"group {grp}",
                 _radius_state(grp, {"server-private": [
                     {"name": srv_r, "timeout": old}]}),
                 _radius_state(grp, {"server-private": [
                     {"name": srv_r, "timeout": new}]}),
                 V4._edit(P_SP_TIMEOUT, "set", P_SP_R,
                          {"name": srv_r}, spr_e, old=old, new=new),
                 P_SP_TIMEOUT)
        old, new = var["spt_port"]
        set_scen("aaa_set_tacacsplus_sp_port", "spt_port",
                 f"port of tacacsplus server-private {srv_t} in "
                 f"group {grp}",
                 _tac_state(grp, {"server-private": [
                     {"name": srv_t, "port": old}]}),
                 _tac_state(grp, {"server-private": [
                     {"name": srv_t, "port": new}]}),
                 V4._edit(P_SPT_PORT, "set", P_SP_T,
                          {"name": srv_t}, spt_e, old=old, new=new),
                 P_SPT_PORT)
        old, new = var["tag"]
        set_scen("aaa_set_attribute_type_tag", "tag",
                 f"tag of the ({an}, {av}) attribute type entry "
                 f"in aaa attribute list {lst}",
                 _attr_state(lst, [_attr_entry(an, av, old)]),
                 _attr_state(lst, [_attr_entry(an, av, new)]),
                 V4._edit(P_ATTR_TAG, "set", P_ATTR_TYPE,
                          {"attr-name": an, "attr-value": av},
                          type_e, old=old, new=new), P_ATTR_TAG)
        # add radius server-private entry
        keep_srv = var["keep_srv"]
        new_srv = var["new_srv"]
        new_entry = {"name": new_srv, "acct-port": 1813}
        out.append(("aaa_add_radius_server_private", v,
                    f"Add the radius server-private entry "
                    f"{new_srv} with acct-port 1813 to aaa radius "
                    f"group {grp}. Change nothing else.",
                    _radius_state(grp, {"server-private": [
                        {"name": keep_srv, "timeout": 5}]}),
                    _radius_state(grp, {"server-private": [
                        {"name": keep_srv, "timeout": 5},
                        new_entry]}),
                    [V4._edit(P_SP_R, "add_entry", P_SP_R,
                              {"name": new_srv}, grp_e,
                              new=new_entry)], P_SP_ACCT))
        # remove radius server-private entry (removed entry
        # carries the variant's acct-port so prompts stay
        # distinct)
        rm_entry = {"name": srv_r, "acct-port": var["sp_acct"][0]}
        out.append(("aaa_remove_radius_server_private", v,
                    f"Remove the radius server-private entry "
                    f"{srv_r} from aaa radius group {grp}. Change "
                    f"nothing else.",
                    _radius_state(grp, {"server-private": [
                        {"name": keep_srv, "timeout": 5},
                        rm_entry]}),
                    _radius_state(grp, {"server-private": [
                        {"name": keep_srv, "timeout": 5}]}),
                    [V4._edit(P_SP_R, "remove_entry", P_SP_R,
                              {"name": srv_r}, grp_e,
                              old=rm_entry)], P_SP_ACCT))
        # add attribute type entry
        an2, av2 = var["an_new"], var["av_new"]
        new_tentry = _attr_entry(an2, av2, 7)
        out.append(("aaa_add_attribute_type", v,
                    f"Add the attribute type entry ({an2}, {av2}) "
                    f"with tag 7 to aaa attribute list {lst}. "
                    f"Change nothing else.",
                    _attr_state(lst, [_attr_entry(an, av,
                                                  var["tag"][0])]),
                    _attr_state(lst, [_attr_entry(an, av,
                                                  var["tag"][0]),
                                      new_tentry]),
                    [V4._edit(P_ATTR_TYPE, "add_entry", P_ATTR_TYPE,
                              {"attr-name": an2, "attr-value": av2},
                              {P_ATTR_LIST: {"name": lst}},
                              new=new_tentry)], P_ATTR_TAG))
        # remove attribute type entry
        keep_entry = _attr_entry(an2, av2, 7)
        rm_tentry = _attr_entry(an, av, var["tag"][0])
        out.append(("aaa_remove_attribute_type", v,
                    f"Remove the attribute type entry ({an}, "
                    f"{av}) from aaa attribute list {lst}. Change "
                    f"nothing else.",
                    _attr_state(lst, [keep_entry, rm_tentry]),
                    _attr_state(lst, [keep_entry]),
                    [V4._edit(P_ATTR_TYPE, "remove_entry",
                              P_ATTR_TYPE,
                              {"attr-name": an, "attr-value": av},
                              {P_ATTR_LIST: {"name": lst}},
                              old=rm_tentry)], P_ATTR_TAG))
    return out


TRAIN_VARIANTS = [
    {"grp": GRP_CORE, "srv_r": SRV_R_CORE, "srv_t": SRV_T_CORE,
     "lst": ATTR_CORE, "an": "password", "av": "x",
     "an_new": "timeout", "av_new": "y",
     "keep_srv": SRV_R_EDGE, "new_srv": "10.0.0.5",
     "dscp": (46, 10), "tls": (2083, 3799),
     "pt_acctstop": (100, 3600), "pt_reauth": (100, 200),
     "pt_ipaddr": (100, 300), "pt_reconn": (100, 400),
     "pt_request": (100, 500), "pt_roaming": (100, 600),
     "si_attr": (44, 61), "si_type": (26, 9),
     "si_vendor": (9, 10415), "rcache": (3600, 86400),
     "tcache": (3600, 7200), "sp_acct": (1813, 1646),
     "sp_timeout": (5, 30), "spt_port": (49, 100),
     "tag": (5, 10)},
    {"grp": GRP_EDGE, "srv_r": SRV_R_EDGE, "srv_t": SRV_T_EDGE,
     "lst": ATTR_EDGE, "an": "timeout", "av": "y",
     "an_new": "password", "av_new": "z",
     "keep_srv": SRV_R_CORE, "new_srv": "10.0.0.6",
     "dscp": (10, 63), "tls": (3799, 0),
     "pt_acctstop": (3600, 0), "pt_reauth": (200, 43200),
     "pt_ipaddr": (300, 0), "pt_reconn": (400, 43200),
     "pt_request": (500, 1), "pt_roaming": (600, 43200),
     "si_attr": (61, 1), "si_type": (9, 255),
     "si_vendor": (10415, 1), "rcache": (86400, 0),
     "tcache": (7200, 2147483647), "sp_acct": (1646, 0),
     "sp_timeout": (30, 1), "spt_port": (100, 1),
     "tag": (10, 1)},
    {"grp": GRP_CORE, "srv_r": SRV_R_CORE, "srv_t": SRV_T_CORE,
     "lst": ATTR_CORE, "an": "password", "av": "z",
     "an_new": "timeout", "av_new": "w",
     "keep_srv": SRV_R_EDGE, "new_srv": "10.0.0.7",
     "dscp": (1, 32), "tls": (0, 65535),
     "pt_acctstop": (0, 43200), "pt_reauth": (0, 100),
     "pt_ipaddr": (43200, 100), "pt_reconn": (0, 100),
     "pt_request": (43200, 100), "pt_roaming": (0, 100),
     "si_attr": (1, 255), "si_type": (1, 26),
     "si_vendor": (1, 65535), "rcache": (0, 2147483647),
     "tcache": (0, 3600), "sp_acct": (0, 65534),
     "sp_timeout": (1, 1000), "spt_port": (1, 65535),
     "tag": (1, 31)},
    {"grp": GRP_EDGE, "srv_r": SRV_R_EDGE, "srv_t": SRV_T_EDGE,
     "lst": ATTR_EDGE, "an": "timeout", "av": "w",
     "an_new": "password", "av_new": "x",
     "keep_srv": SRV_R_CORE, "new_srv": "10.0.0.8",
     "dscp": (63, 46), "tls": (65535, 2083),
     "pt_acctstop": (43200, 100), "pt_reauth": (43200, 200),
     "pt_ipaddr": (100, 43200), "pt_reconn": (43200, 400),
     "pt_request": (100, 43200), "pt_roaming": (43200, 600),
     "si_attr": (255, 44), "si_type": (255, 26),
     "si_vendor": (65535, 9), "rcache": (2147483647, 3600),
     "tcache": (2147483647, 7200), "sp_acct": (65534, 1813),
     "sp_timeout": (1000, 5), "spt_port": (65535, 49),
     "tag": (31, 5)},
]

HOLDOUT_VARIANTS = [
    {"grp": GRP_HO, "srv_r": SRV_R_HO, "srv_t": SRV_T_HO,
     "lst": ATTR_HO, "an": "password", "av": "holdout-x",
     "an_new": "timeout", "av_new": "holdout-y",
     "keep_srv": "10.9.9.7", "new_srv": "10.9.9.5",
     "dscp": (42, 24), "tls": (4242, 2083),
     "pt_acctstop": (4242, 1000), "pt_reauth": (4242, 1000),
     "pt_ipaddr": (4242, 1000), "pt_reconn": (4242, 1000),
     "pt_request": (4242, 1000), "pt_roaming": (4242, 1000),
     "si_attr": (99, 44), "si_type": (99, 26),
     "si_vendor": (4242, 9), "rcache": (424242, 3600),
     "tcache": (424242, 3600), "sp_acct": (2424, 1813),
     "sp_timeout": (42, 5), "spt_port": (4242, 49),
     "tag": (7, 12)},
]


def _apply35(state, edits):
    """Apply-check applier for v35 (generator-side).

    Mirrors V4.apply_edit's transparent-path walk (reusing its
    _child/_select/list-key helpers) with the v30/v32 fix: the
    final leaf of a set/unset may be stored under its qualified
    member name (a direct child of the aaa augment level); the
    existing qualified key is resolved first. Batch verifiers
    re-implement this independently (verify_v35_common.apply_edits).
    """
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
    if not batch_guard("iv_aaa2", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _aaa_iv_cases_train():
        rid = f"V35-IV-{len(records) + 1:04d}"
        records.append(_iv_rec35(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv35:{cls}", "iv35",
            "template_instance_v35"))
    kept, drops = V4.validate4(records, "iv35")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_aaa2.jsonl"))
    assert_train_clean(kept, "iv_aaa2")
    assign_splits(kept, quota=12)
    write_part("iv_aaa2", kept)
    return report("iv_aaa2", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_aaa2", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _aaa_scenarios(TRAIN_VARIANTS):
        sr, te = _srte_pair35(
            f"V35-SR-{len(records) + 1:04d}",
            f"V35-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte35",
            "template_instance_v35", "scen35")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte35",
                               applier=_apply35)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_aaa2.jsonl"))
    assert_train_clean(kept, "srte_aaa2")
    assign_splits(kept, quota=10)
    write_part("srte_aaa2", kept)
    return report("srte_aaa2", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v35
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
        rid = f"V35-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec35(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv35:{cls}",
                      "iv35_holdout", "template_instance_v35_holdout")
        r["split"] = "held_out_v35"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv35_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _aaa_scenarios(HOLDOUT_VARIANTS):
        sr, te = _srte_pair35(
            f"V35-HSR-{len(srte_recs) + 1:03d}",
            f"V35-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte35_holdout",
            "template_instance_v35_holdout", "hscen35")
        for r in (sr, te):
            r["split"] = "held_out_v35"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte35_holdout", applier=_apply35)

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
PART_NAMES = ("iv_aaa2", "srte_aaa2")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v35 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v35]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v35 parts")
    train_add = sorted((r for r in all_v35 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v35 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v35_additions.jsonl", train_add),
                        ("dev_v35_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v35cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 35):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before35.json")
    after = coverage(base_files + [CORPUS / "train_v35_additions.jsonl",
                                   CORPUS / "dev_v35_additions.jsonl"],
                     "after35.json")
    addendum = {
        "corpus": "v35 additions (tranche 33, DEPTH, IV + SR/TE, "
                  "AAA second subtree only; train/dev only; "
                  "benchmark v1, corpora v1-v34 and holdouts "
                  "v3-v34 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v35.py",
        "plan": "yang-learn/CORPUS_V35_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V35_LOG.md",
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
        "held_out_v35": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v35.jsonl",
            "overlap": "zero prompts shared with any v1-v34 "
                       "train/dev file, holdout-v3..v34 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v35_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v35_raw": before["covered_strict_count"],
            "before_v35_normalized":
                before["covered_strict_normalized"],
            "with_v35_additions_raw": after["covered_strict_count"],
            "with_v35_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v34): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v32 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v35_holdout.py, "
                      "verify_v35_iv.py, verify_v35_srte.py); all "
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
            "scope; the v35 rotation uses only AAA second-subtree "
            "classes with no must/when (plan §1).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v35: this tranche is IV/SR/TE "
            "depth only (plan §3)."]}
    (CORPUS / "manifest_v35_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v35": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_aaa2": gen_iv,
           "srte_aaa2": gen_srte}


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
