#!/usr/bin/env python3
"""Corpus v41 generator — DEPTH tranche 39 (IV + SR/TE, SNMP
rest-of-tree).

Plan: yang-learn/CORPUS_V41_PLAN.md. Corpus v1–v40 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v41/*.jsonl, corpus/instances_v41/,
corpus/holdout_v41.jsonl, corpus/train_v41_additions.jsonl,
corpus/dev_v41_additions.jsonl, corpus/manifest_v41_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED,
never relabeled. Holdout-v41 reservations (plan §2) are fixed in
this file's constants and the holdout is generated BEFORE train
parts.

Encoding (plan §1): /native/snmp-server children are QUALIFIED
Cisco-IOS-XE-snmp: members, descendants unqualified; numeric
enumerations in JSON string form. User auth-config states carry
the mandatory password leaf; priv-config aes states carry the
mandatory algorithm + password leaves.
"""
from __future__ import annotations

import copy
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v41"
INST = CORPUS / "instances_v41"
HOLDOUT_FILE = CORPUS / "holdout_v41.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v41

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v41_" not in p.name and p.name != "holdout_v41.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v41":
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
def make_ctx(i: int = 0, ho: bool = False) -> dict:
    if ho:
        return {"grp": "GRP-HOLDOUT", "user": "USER-HOLDOUT",
                "comm": "COMM-HOLDOUT", "ip": "10.99.0.1",
                "ip2": "10.99.0.2", "ctx": "CTX-HOLDOUT",
                "pw": "pw-holdout", "pw2": "pw2-holdout"}
    s = ("CORE", "EDGE", "NORTH", "SOUTH")[i]
    ips = {"CORE": ("10.1.1.1", "10.1.1.2"),
           "EDGE": ("10.1.1.2", "10.1.1.1"),
           "NORTH": ("10.2.2.1", "10.2.2.2"),
           "SOUTH": ("10.2.2.2", "10.2.2.1")}
    ip, ip2 = ips[s]
    return {"grp": f"GRP-{s}", "user": f"USER-{s}",
            "comm": f"COMM-{s}", "ip": ip, "ip2": ip2,
            "ctx": f"CTX-{s}", "pw": f"pw-{s.lower()}",
            "pw2": f"pw2-{s.lower()}"}


CTX0, CTX1 = make_ctx(0), make_ctx(1)
HOCTX = make_ctx(0, ho=True)
HOLDOUT_MARKERS = ("HOLDOUT",)

HEX_T1 = "8000000903001122334455"
HEX_T2 = "800000090300aabbccddeeff"
HEX_T3 = "8000000903001111111111"
HEX_T4 = "8000000903002222222222"
HEX_H1 = "800000090300aabbccdd"
HEX_H2 = "800000090300ddeeff0011"


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ SNMP states
Q = "Cisco-IOS-XE-snmp:"

P_SNMP = "/native/snmp-server"
P_HL = P_SNMP + "/engineID/remote-conf/host-list"
P_HL_ENG = P_HL + "/engine-id"
P_HUL = P_SNMP + "/engineID/remote-conf/host-udp-list"
P_HUL_PORT = P_HUL + "/udp-port"
P_HUL_ENG = P_HUL_PORT + "/engine-id"
P_GRP = P_SNMP + "/group"
P_GCFG = P_GRP + "/v3/security-level-list-config"
P_GCFG_SL = P_GCFG + "/security-level"
P_GCFG_MATCH = P_GCFG + "/match"
P_GCFG_ACL = P_GCFG + "/access-config/standard-acl"
P_GCTX = P_GRP + "/v3/security-level-list-context"
P_GCTX_MATCH = P_GCTX + "/match"
P_GCTX_ACL = P_GCTX + "/access-config/standard-acl"
P_GLIST = P_GRP + "/v3/security-level-list"
P_GLIST_MN = P_GLIST + "/match-node"
P_GLIST_ACL = P_GLIST + "/access-config/standard-acl"
P_HC = P_SNMP + "/host-config/ip-community"
P_HC_VER = P_HC + "/version"
P_HC_SL = P_HC + "/security-level"
P_HC_ENC = P_HC + "/encryption"
P_HCP = P_SNMP + "/host-config/ip-community-port"
P_HCP_VER = P_HCP + "/version"
P_HCP_SL = P_HCP + "/security-level"
P_HCP_ENC = P_HCP + "/encryption"
P_USR = P_SNMP + "/user/names"
P_USR_NAME = P_USR + "/username"
P_UAUTH = P_USR + "/v3/auth-config"
P_UAUTH_ALG = P_UAUTH + "/algorithm"
P_UAUTH_SHA2 = P_UAUTH + "/sha-2"
P_UAUTH_ACL = P_UAUTH + "/access-config/standard-acl"
P_UAES = P_UAUTH + "/priv-config/aes"
P_UAES_ALG = P_UAES + "/algorithm"
P_UAES_ACL = P_UAES + "/access-config/standard-acl"
P_EAUTH = P_USR + "/v3/encrypted/auth-config"
P_EAUTH_ALG = P_EAUTH + "/algorithm"
P_EAUTH_SHA2 = P_EAUTH + "/sha-2"
P_EAUTH_ACL = P_EAUTH + "/access-config/standard-acl"
P_EACL = P_USR + "/v3/encrypted/access-config/standard-acl"
P_EAES = P_EAUTH + "/priv-config/aes"
P_EAES_ALG = P_EAES + "/algorithm"
P_EAES_ACL = P_EAES + "/access-config/standard-acl"
P_SRC = P_SNMP + "/source-interface"
P_SRC_INF = P_SRC + "/informs"
P_SRC_TRP = P_SRC + "/traps"
P_TSRC = P_SNMP + "/trap-source"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _s(inner) -> dict:
    return {ROOT: {"snmp-server": inner}}


def _hl(ip, engid):
    return _s({Q + "engineID": {"remote-conf": {
        "host-list": [{"ip-address": ip, "engine-id": engid}]}}})


def _hl_list(entries):
    return _s({Q + "engineID": {"remote-conf": {
        "host-list": entries}}})


def _hul(ip, port, engid):
    return _s({Q + "engineID": {"remote-conf": {
        "host-udp-list": [{"ip-address": ip, "udp-port": [
            {"port-number": port, "engine-id": engid}]}]}}})


def _hul_list(entries):
    return _s({Q + "engineID": {"remote-conf": {
        "host-udp-list": entries}}})


def _grp(gid, v3key, entries):
    return _s({Q + "group": [{"id": gid, "v3": {v3key: entries}}]})


def _grp_list(entries):
    return _s({Q + "group": entries})


def _hc(listname, entries):
    return _s({Q + "host-config": {listname: entries}})


def _usr(entries):
    return _s({Q + "user": {"names": entries}})


def _uentry(ctx, v3=None):
    e = {"username": ctx["user"], "grpname": ctx["grp"]}
    if v3 is not None:
        e["v3"] = v3
    return e


def _auth(ctx, inner):
    return _usr([_uentry(ctx, {"auth-config": inner})])


def _enc(ctx, inner):
    return _usr([_uentry(ctx, {"encrypted": inner})])


def _src(kind, leaf, v):
    return _s({Q + "source-interface": {kind: {leaf: v}}})


def _tsrc(leaf, v):
    return _s({Q + "trap-source": {leaf: v}})


def _comp_pkt(state):
    state = copy.deepcopy(state)
    state[ROOT]["snmp-server"][Q + "packetsize"] = 1500
    return state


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


def _iv_rec41(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v41/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1. Builders take (value, ctx).
# (cls, builder, path, node, noun, type_text,
#  train_bad, train_valid, holdout_bad, holdout_valid)
def _b_gcfg_acl(v, ctx):
    return _grp(ctx["grp"], "security-level-list-config",
                [{"security-level": "priv",
                  "access-config": {"standard-acl": v}}])


def _b_gctx_acl(v, ctx):
    return _grp(ctx["grp"], "security-level-list-context",
                [{"security-level": "priv", "context": ctx["ctx"],
                  "access-config": {"standard-acl": v}}])


def _b_glist_acl(v, ctx):
    return _grp(ctx["grp"], "security-level-list",
                [{"security-level": "priv",
                  "access-config": {"standard-acl": v}}])


def _b_uauth_acl(v, ctx):
    return _auth(ctx, {"algorithm": "sha", "password": ctx["pw"],
                       "access-config": {"standard-acl": v}})


def _b_uaes_acl(v, ctx):
    return _auth(ctx, {"password": ctx["pw"], "priv-config": {
        "aes": {"algorithm": "128", "password": ctx["pw2"],
                "access-config": {"standard-acl": v}}}})


def _b_eauth_acl(v, ctx):
    return _enc(ctx, {"auth-config": {
        "algorithm": "sha", "password": ctx["pw"],
        "access-config": {"standard-acl": v}}})


def _b_etop_acl(v, ctx):
    return _enc(ctx, {"access-config": {"standard-acl": v},
                      "auth-config": {"algorithm": "sha",
                                      "password": ctx["pw"]}})


def _b_eaes_acl(v, ctx):
    return _enc(ctx, {"auth-config": {
        "password": ctx["pw"], "priv-config": {
            "aes": {"algorithm": "256", "password": ctx["pw2"],
                    "access-config": {"standard-acl": v}}}}})


def _b_src_inf_lb(v, ctx):
    return _src("informs", "Loopback", v)


def _b_src_inf_mfr(v, ctx):
    return _src("informs", "MFR", v)


def _b_src_inf_cemacr(v, ctx):
    return _src("informs", "CEM-ACR", v)


def _b_src_trp_lb(v, ctx):
    return _src("traps", "Loopback", v)


def _b_src_trp_mfr(v, ctx):
    return _src("traps", "MFR", v)


def _b_src_trp_cemacr(v, ctx):
    return _src("traps", "CEM-ACR", v)


def _b_tsrc_lb(v, ctx):
    return _tsrc("Loopback", v)


def _b_tsrc_mfr(v, ctx):
    return _tsrc("MFR", v)


def _b_tsrc_cemacr(v, ctx):
    return _tsrc("CEM-ACR", v)


def _b_tsrc_vlan(v, ctx):
    return _tsrc("Vlan", v)


_ACL = ("uint32 range 1..99", (0, 100), (1, 99, 50, 25), (101,), (42,))
_LB = ("uint32 range 0..2147483647", (2147483648, 3000000000),
       (0, 2147483647, 5, 7), (2147483649,), (4242,))
_CA = ("uint8 range 0..255", (256, 300), (0, 255, 7, 9), (257,), (42,))

RANGE_SPECS = [
    ("snmp2_gcfg_acl_range", _b_gcfg_acl, P_GCFG_ACL,
     "/standard-acl}", "snmp-server group security-level-list-"
     "config standard-acl", *_ACL),
    ("snmp2_gctx_acl_range", _b_gctx_acl, P_GCTX_ACL,
     "/standard-acl}", "snmp-server group security-level-list-"
     "context standard-acl", *_ACL),
    ("snmp2_glist_acl_range", _b_glist_acl, P_GLIST_ACL,
     "/standard-acl}", "snmp-server group security-level-list "
     "standard-acl", *_ACL),
    ("snmp2_uauth_acl_range", _b_uauth_acl, P_UAUTH_ACL,
     "/standard-acl}", "snmp-server user auth-config "
     "standard-acl", *_ACL),
    ("snmp2_uaes_acl_range", _b_uaes_acl, P_UAES_ACL,
     "/standard-acl}", "snmp-server user aes standard-acl",
     *_ACL),
    ("snmp2_eauth_acl_range", _b_eauth_acl, P_EAUTH_ACL,
     "/standard-acl}", "snmp-server user encrypted auth-config "
     "standard-acl", *_ACL),
    ("snmp2_etop_acl_range", _b_etop_acl, P_EACL,
     "/standard-acl}", "snmp-server user encrypted "
     "standard-acl", *_ACL),
    ("snmp2_eaes_acl_range", _b_eaes_acl, P_EAES_ACL,
     "/standard-acl}", "snmp-server user encrypted aes "
     "standard-acl", *_ACL),
    ("snmp2_src_inf_loopback_range", _b_src_inf_lb,
     P_SRC_INF + "/Loopback", "/Loopback}",
     "snmp-server source-interface informs Loopback", *_LB),
    ("snmp2_src_inf_mfr_range", _b_src_inf_mfr, P_SRC_INF + "/MFR",
     "/MFR}", "snmp-server source-interface informs MFR", *_LB),
    ("snmp2_src_inf_cemacr_range", _b_src_inf_cemacr,
     P_SRC_INF + "/CEM-ACR", "/CEM-ACR}",
     "snmp-server source-interface informs CEM-ACR", *_CA),
    ("snmp2_src_trp_loopback_range", _b_src_trp_lb,
     P_SRC_TRP + "/Loopback", "/Loopback}",
     "snmp-server source-interface traps Loopback", *_LB),
    ("snmp2_src_trp_mfr_range", _b_src_trp_mfr, P_SRC_TRP + "/MFR",
     "/MFR}", "snmp-server source-interface traps MFR", *_LB),
    ("snmp2_src_trp_cemacr_range", _b_src_trp_cemacr,
     P_SRC_TRP + "/CEM-ACR", "/CEM-ACR}",
     "snmp-server source-interface traps CEM-ACR", *_CA),
    ("snmp2_tsrc_loopback_range", _b_tsrc_lb, P_TSRC + "/Loopback",
     "/Loopback}", "snmp-server trap-source Loopback", *_LB),
    ("snmp2_tsrc_mfr_range", _b_tsrc_mfr, P_TSRC + "/MFR",
     "/MFR}", "snmp-server trap-source MFR", *_LB),
    ("snmp2_tsrc_cemacr_range", _b_tsrc_cemacr,
     P_TSRC + "/CEM-ACR", "/CEM-ACR}",
     "snmp-server trap-source CEM-ACR", *_CA),
    ("snmp2_tsrc_vlan_range", _b_tsrc_vlan, P_TSRC + "/Vlan",
     "/Vlan}", "snmp-server trap-source Vlan",
     "uint16 range 1..4094", (0, 4095), (1, 4094, 100, 200),
     (4096,), (424,)),
]
# RANGE_SPECS tuple layout: (cls, builder, path, node, noun,
# type_text, train_bad, train_valid, holdout_bad, holdout_valid)


def _range_cases(spec, bad_values, valid_values, ctx, companion=False):
    cls, build, path, node, noun, ttext = spec[:6]
    cases = []
    for bad in bad_values:
        state = build(bad, ctx)
        if companion:
            state = _comp_pkt(state)
        cases.append((cls, f"snmp-server with {noun} {bad}", state,
                      "invalid",
                      f"{noun} is {ttext}; {bad} is outside "
                      f"the range", node, path))
    for good in valid_values:
        cases.append((cls, f"snmp-server with {noun} {good}",
                      build(good, ctx), "valid", None, node, path))
    return cases


# ------------------------------------------------------------ specials
def _pair(cases, cls, path, node, noun, builder, bad, good,
          violated, ctx):
    cases.append((cls, f"snmp-server with {noun} {bad}",
                  builder(bad, ctx), "invalid", violated, node,
                  path))
    cases.append((cls, f"snmp-server with {noun} {good}",
                  builder(good, ctx), "valid", None, node, path))


def _enum_viol(noun, members, bad):
    return (f"{noun} is an enumeration {{{members}}}; "
            f"'{bad}' is not a member")


def _special_cases(ctx_a, ctx_b, holdout=False):
    cases = []
    ctxs = [HOCTX] if holdout else [ctx_a, ctx_b]

    def pairs(cls, path, node, noun, builder, train_pairs,
              ho_pair, viol_fn):
        use = [ho_pair] if holdout else train_pairs
        for ctx, (bad, good) in zip(ctxs, use):
            _pair(cases, cls, path, node, noun, builder, bad, good,
                  viol_fn(bad), ctx)

    # remote host-list engine-id pattern + length
    pairs("snmp2_hl_engine_id_pattern", P_HL_ENG, "/engine-id}",
          "remote host-list engine-id",
          lambda v, ctx: _hl(ctx["ip"], v),
          [("ZZZZZZZZZZZZ", HEX_T1), ("abcd", HEX_T2)],
          ("GGGGGGGGGGGG", HEX_H1),
          lambda bad: ("snmp-server engineID remote host-list "
                       "engine-id length must be 10..64; "
                       f"'{bad}' has length 4"
                       if bad == "abcd" else
                       "snmp-server engineID remote host-list "
                       "engine-id must match the pattern "
                       "[0-9a-fA-F]* (hex digits only); "
                       f"'{bad}' does not match the pattern"))
    # remote host-udp-list engine-id pattern
    pairs("snmp2_hul_engine_id_pattern", P_HUL_ENG, "/engine-id}",
          "remote host-udp-list engine-id",
          lambda v, ctx: _hul(ctx["ip"], 162, v),
          [("ZZZZZZZZZZZZ", HEX_T1), ("GGGGGGGGGGGG", HEX_T2)],
          ("ZZZZZZZZZZZZ", HEX_H1),
          lambda bad: ("snmp-server engineID remote host-udp-list "
                       "engine-id must match the pattern "
                       "[0-9a-fA-F]* (hex digits only); "
                       f"'{bad}' does not match the pattern"))
    # group config match enum
    pairs("snmp2_gcfg_match_enum", P_GCFG_MATCH, "/match}",
          "group security-level-list-config match",
          lambda v, ctx: _grp(ctx["grp"],
                              "security-level-list-config",
                              [{"security-level": "priv",
                                "match": v}]),
          [("bogus", "exact"), ("always", "prefix")],
          ("bogus", "exact"),
          lambda bad: _enum_viol(
              "snmp-server group security-level-list-config match",
              "exact, prefix", bad))
    # group config security-level KEY enum
    pairs("snmp2_gcfg_slkey_enum", P_GCFG_SL, "/security-level}",
          "group security-level-list-config security-level",
          lambda v, ctx: _grp(ctx["grp"],
                              "security-level-list-config",
                              [{"security-level": v}]),
          [("bogus", "priv"), ("always", "auth")],
          ("bogus", "priv"),
          lambda bad: _enum_viol(
              "snmp-server group security-level-list-config "
              "security-level", "auth, noauth, priv", bad))
    # group context match enum
    pairs("snmp2_gctx_match_enum", P_GCTX_MATCH, "/match}",
          "group security-level-list-context match",
          lambda v, ctx: _grp(ctx["grp"],
                              "security-level-list-context",
                              [{"security-level": "priv",
                                "context": ctx["ctx"], "match": v}]),
          [("bogus", "exact"), ("always", "prefix")],
          ("bogus", "prefix"),
          lambda bad: _enum_viol(
              "snmp-server group security-level-list-context "
              "match", "exact, prefix", bad))
    # group list match-node enum
    pairs("snmp2_glist_matchnode_enum", P_GLIST_MN, "/match-node}",
          "group security-level-list match-node",
          lambda v, ctx: _grp(ctx["grp"], "security-level-list",
                              [{"security-level": "priv",
                                "match-node": v}]),
          [("bogus", "exact"), ("always", "prefix")],
          ("bogus", "exact"),
          lambda bad: _enum_viol(
              "snmp-server group security-level-list match-node",
              "exact, prefix", bad))
    # host-config ip-community enums
    pairs("snmp2_hc_version_enum", P_HC_VER, "/version}",
          "host-config ip-community version",
          lambda v, ctx: _hc("ip-community", [{
              "ip-address": ctx["ip"],
              "community-or-user": ctx["comm"], "version": v}]),
          [("bogus", "3"), ("always", "2c")],
          ("bogus", "3"),
          lambda bad: _enum_viol(
              "snmp-server host-config ip-community version",
              "1, 2c, 3", bad))
    pairs("snmp2_hc_security_level_enum", P_HC_SL,
          "/security-level}",
          "host-config ip-community security-level",
          lambda v, ctx: _hc("ip-community", [{
              "ip-address": ctx["ip"],
              "community-or-user": ctx["comm"],
              "security-level": v}]),
          [("bogus", "priv"), ("always", "auth")],
          ("bogus", "priv"),
          lambda bad: _enum_viol(
              "snmp-server host-config ip-community "
              "security-level", "auth, noauth, priv", bad))
    pairs("snmp2_hc_encryption_enum", P_HC_ENC, "/encryption}",
          "host-config ip-community encryption",
          lambda v, ctx: _hc("ip-community", [{
              "ip-address": ctx["ip"],
              "community-or-user": ctx["comm"], "encryption": v}]),
          [("5", "6"), ("bogus", "7")],
          ("5", "6"),
          lambda bad: _enum_viol(
              "snmp-server host-config ip-community encryption",
              "0, 6, 7", bad))
    # host-config ip-community-port enums
    pairs("snmp2_hcp_version_enum", P_HCP_VER, "/version}",
          "host-config ip-community-port version",
          lambda v, ctx: _hc("ip-community-port", [{
              "ip-address": ctx["ip"],
              "community-or-user": ctx["comm"], "udp-port": 162,
              "version": v}]),
          [("bogus", "3"), ("always", "1")],
          ("bogus", "3"),
          lambda bad: _enum_viol(
              "snmp-server host-config ip-community-port version",
              "1, 2c, 3", bad))
    pairs("snmp2_hcp_security_level_enum", P_HCP_SL,
          "/security-level}",
          "host-config ip-community-port security-level",
          lambda v, ctx: _hc("ip-community-port", [{
              "ip-address": ctx["ip"],
              "community-or-user": ctx["comm"], "udp-port": 162,
              "security-level": v}]),
          [("bogus", "priv"), ("always", "noauth")],
          ("bogus", "priv"),
          lambda bad: _enum_viol(
              "snmp-server host-config ip-community-port "
              "security-level", "auth, noauth, priv", bad))
    pairs("snmp2_hcp_encryption_enum", P_HCP_ENC, "/encryption}",
          "host-config ip-community-port encryption",
          lambda v, ctx: _hc("ip-community-port", [{
              "ip-address": ctx["ip"],
              "community-or-user": ctx["comm"], "udp-port": 162,
              "encryption": v}]),
          [("5", "7"), ("bogus", "0")],
          ("5", "7"),
          lambda bad: _enum_viol(
              "snmp-server host-config ip-community-port "
              "encryption", "0, 6, 7", bad))
    # user auth-config algorithm / sha-2
    pairs("snmp2_uauth_algorithm_enum", P_UAUTH_ALG, "/algorithm}",
          "user auth-config algorithm",
          lambda v, ctx: _auth(ctx, {"algorithm": v,
                                     "password": ctx["pw"]}),
          [("bogus", "sha"), ("always", "md5")],
          ("bogus", "sha"),
          lambda bad: _enum_viol(
              "snmp-server user auth-config algorithm",
              "md5, sha", bad))
    pairs("snmp2_uauth_sha2_enum", P_UAUTH_SHA2, "/sha-2}",
          "user auth-config sha-2",
          lambda v, ctx: _auth(ctx, {"sha-2": v,
                                     "password": ctx["pw"]}),
          [("999", "256"), ("111", "512")],
          ("999", "256"),
          lambda bad: _enum_viol(
              "snmp-server user auth-config sha-2",
              "256, 384, 512", bad))
    pairs("snmp2_uaes_algorithm_enum", P_UAES_ALG, "/algorithm}",
          "user aes algorithm",
          lambda v, ctx: _auth(ctx, {
              "password": ctx["pw"], "priv-config": {
                  "aes": {"algorithm": v,
                          "password": ctx["pw2"]}}}),
          [("999", "128"), ("111", "256")],
          ("999", "128"),
          lambda bad: _enum_viol(
              "snmp-server user aes algorithm",
              "128, 192, 256", bad))
    # user encrypted auth-config algorithm / sha-2 / aes
    pairs("snmp2_eauth_algorithm_enum", P_EAUTH_ALG, "/algorithm}",
          "user encrypted auth-config algorithm",
          lambda v, ctx: _enc(ctx, {"auth-config": {
              "algorithm": v, "password": ctx["pw"]}}),
          [("bogus", "sha"), ("always", "md5")],
          ("bogus", "sha"),
          lambda bad: _enum_viol(
              "snmp-server user encrypted auth-config algorithm",
              "md5, sha", bad))
    pairs("snmp2_eauth_sha2_enum", P_EAUTH_SHA2, "/sha-2}",
          "user encrypted auth-config sha-2",
          lambda v, ctx: _enc(ctx, {"auth-config": {
              "sha-2": v, "password": ctx["pw"]}}),
          [("999", "384"), ("111", "512")],
          ("999", "384"),
          lambda bad: _enum_viol(
              "snmp-server user encrypted auth-config sha-2",
              "256, 384, 512", bad))
    pairs("snmp2_eaes_algorithm_enum", P_EAES_ALG, "/algorithm}",
          "user encrypted aes algorithm",
          lambda v, ctx: _enc(ctx, {"auth-config": {
              "password": ctx["pw"], "priv-config": {
                  "aes": {"algorithm": v,
                          "password": ctx["pw2"]}}}}),
          [("999", "256"), ("111", "128")],
          ("999", "256"),
          lambda bad: _enum_viol(
              "snmp-server user encrypted aes algorithm",
              "128, 192, 256", bad))
    # CEM patterns
    for cls, path, noun, build in (
            ("snmp2_src_inf_cem_pattern", P_SRC_INF + "/CEM",
             "source-interface informs CEM",
             lambda v, ctx: _src("informs", "CEM", v)),
            ("snmp2_src_trp_cem_pattern", P_SRC_TRP + "/CEM",
             "source-interface traps CEM",
             lambda v, ctx: _src("traps", "CEM", v)),
            ("snmp2_tsrc_cem_pattern", P_TSRC + "/CEM",
             "trap-source CEM",
             lambda v, ctx: _tsrc("CEM", v))):
        pairs(cls, path, "/CEM}", noun, build,
              [("xyz", "9/8/76"), ("1/2/3", "1/2/34")],
              ("bogus", "0/1/23"),
              lambda bad, noun=noun: (
                  f"snmp-server {noun} must match the pattern "
                  f"([0-9]/){{2}}[0-9]{{2}}; '{bad}' does not "
                  f"match the pattern"))
    # username length
    pairs("snmp2_username_length", P_USR_NAME, "/username}",
          "user username",
          lambda v, ctx: _usr([{"username": v,
                                "grpname": ctx["grp"]}]),
          [("U" * 33, "USER-CORE"), ("V" * 33, "U" * 32)],
          ("W" * 33, "USER-HOLDOUT"),
          lambda bad: ("snmp-server user names username length "
                       f"must be 1..32; the value has length "
                       f"{len(bad)}"))
    cases += _dup_cases(holdout)
    return cases


def _dup_cases(holdout=False):
    cases = []

    def add(cls, path, noun, dup_state, good_state, key_text):
        cases.append((cls, f"two {noun} entries both keyed "
                      f"{key_text}", dup_state, "invalid",
                      f"{noun} is a list keyed by {key_text}; two "
                      f"entries with the same key violate key "
                      f"uniqueness", "non-unique-key", path))
        cases.append((cls, f"{noun} entries with distinct keys",
                      good_state, "valid", None,
                      "non-unique-key", path))

    ctxs = [HOCTX] if holdout else [CTX0, CTX1]
    for ctx in ctxs:
        ip, ip2 = ctx["ip"], ctx["ip2"]
        add("snmp2_hl_dup_key", P_HL + "/ip-address",
            "remote host-list",
            _hl_list([{"ip-address": ip, "engine-id": HEX_T1},
                      {"ip-address": ip, "engine-id": HEX_T2}]),
            _hl_list([{"ip-address": ip, "engine-id": HEX_T1},
                      {"ip-address": ip2, "engine-id": HEX_T1}]),
            f"ip-address {ip}")
        add("snmp2_hul_dup_ip_key", P_HUL + "/ip-address",
            "remote host-udp-list",
            _hul_list([
                {"ip-address": ip, "udp-port": [
                    {"port-number": 162, "engine-id": HEX_T1}]},
                {"ip-address": ip, "udp-port": [
                    {"port-number": 1162, "engine-id": HEX_T1}]}]),
            _hul_list([
                {"ip-address": ip, "udp-port": [
                    {"port-number": 162, "engine-id": HEX_T1}]},
                {"ip-address": ip2, "udp-port": [
                    {"port-number": 162, "engine-id": HEX_T1}]}]),
            f"ip-address {ip}")
        add("snmp2_hul_dup_port_key", P_HUL_PORT + "/port-number",
            "remote host-udp-list udp-port",
            _hul_list([
                {"ip-address": ip, "udp-port": [
                    {"port-number": 162, "engine-id": HEX_T1},
                    {"port-number": 162, "engine-id": HEX_T2}]}]),
            _hul_list([
                {"ip-address": ip, "udp-port": [
                    {"port-number": 162, "engine-id": HEX_T1},
                    {"port-number": 1162, "engine-id": HEX_T2}]}]),
            "port-number 162")
        add("snmp2_group_dup_key", P_GRP + "/id", "group",
            _grp_list([{"id": ctx["grp"]},
                       {"id": ctx["grp"], "v3": {
                           "security-level-list-config": [
                               {"security-level": "priv"}]}}]),
            _grp_list([{"id": ctx["grp"]},
                       {"id": ctx["grp"] + "-B"}]),
            f"id {ctx['grp']}")
        add("snmp2_gcfg_dup_key", P_GCFG_SL,
            "group security-level-list-config",
            _grp(ctx["grp"], "security-level-list-config",
                 [{"security-level": "priv"},
                  {"security-level": "priv", "match": "exact"}]),
            _grp(ctx["grp"], "security-level-list-config",
                 [{"security-level": "priv"},
                  {"security-level": "auth", "match": "exact"}]),
            "security-level priv")
        add("snmp2_gctx_dup_key", P_GCTX + "/security-level",
            "group security-level-list-context",
            _grp(ctx["grp"], "security-level-list-context",
                 [{"security-level": "priv",
                   "context": ctx["ctx"]},
                  {"security-level": "priv",
                   "context": ctx["ctx"], "match": "exact"}]),
            _grp(ctx["grp"], "security-level-list-context",
                 [{"security-level": "priv",
                   "context": ctx["ctx"]},
                  {"security-level": "priv",
                   "context": ctx["ctx"] + "-B"}]),
            f"(security-level, context) (priv, {ctx['ctx']})")
        add("snmp2_hc_dup_key", P_HC + "/ip-address",
            "host-config ip-community",
            _hc("ip-community", [
                {"ip-address": ip,
                 "community-or-user": ctx["comm"], "version": "3"},
                {"ip-address": ip,
                 "community-or-user": ctx["comm"],
                 "version": "1"}]),
            _hc("ip-community", [
                {"ip-address": ip,
                 "community-or-user": ctx["comm"], "version": "3"},
                {"ip-address": ip2,
                 "community-or-user": ctx["comm"],
                 "version": "1"}]),
            f"(ip-address, community-or-user) ({ip}, "
            f"{ctx['comm']})")
        add("snmp2_user_dup_key", P_USR_NAME, "user names",
            _usr([_uentry(ctx),
                  _uentry(ctx, {"auth-config": {
                      "algorithm": "sha",
                      "password": ctx["pw"]}})]),
            _usr([_uentry(ctx),
                  {"username": ctx["user"] + "-B",
                   "grpname": ctx["grp"]}]),
            f"(username, grpname) ({ctx['user']}, {ctx['grp']})")
    return cases


def _snmp2_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[6], spec[7]
        cases += _range_cases(spec, bad, valid[:2], CTX0)
        cases += _range_cases(spec, bad, valid[2:], CTX1,
                              companion=True)
    cases += _special_cases(CTX0, CTX1)
    return cases


def _snmp2_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        cases += _range_cases(spec, spec[8], spec[9], HOCTX)
    cases += _special_cases(HOCTX, HOCTX, holdout=True)
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair41(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v41/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v41/{inst_subdir}/"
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
                 "before_file": (f"instances_v41/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v41/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _apply41(state, edits):
    """Apply-check applier for v41 (generator-side).

    Mirrors V4.apply_edit's transparent-path walk (reusing its
    _child/_select/list-key helpers) with the v30 fix: the final
    leaf of a set/unset may be stored under its qualified member
    name; the existing qualified key is resolved first. Batch
    verifiers re-implement this independently
    (verify_v41_common.apply_edits)."""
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


def _snmp2_scenarios(variants):
    """(template, variant, sentence, before, after, edits, edited)

    Each variant: a make_ctx dict plus per-template (old, new)
    pairs keyed by template stem in var["pairs"]."""
    out = []
    for v, var in enumerate(variants):
        ctx = var
        ip, ip2 = ctx["ip"], ctx["ip2"]
        grp, user, comm = ctx["grp"], ctx["user"], ctx["comm"]
        pr = var["pairs"]
        # set remote host-list engine-id
        old, new = pr["hl"]
        out.append(("snmp2_set_hl_engine_id", v,
                    f"Set the engine-id of the remote host {ip} "
                    f"from {old} to {new}. Change nothing else.",
                    _hl(ip, old), _hl(ip, new),
                    [V4._edit(P_HL_ENG, "set", P_HL,
                              {"ip-address": ip},
                              {P_HL: {"ip-address": ip}},
                              old=old, new=new)], P_HL_ENG))
        # set remote host-udp-list engine-id
        old, new = pr["hul"]
        out.append(("snmp2_set_hul_engine_id", v,
                    f"Set the engine-id of the remote host {ip} "
                    f"port 162 from {old} to {new}. Change "
                    f"nothing else.",
                    _hul(ip, 162, old), _hul(ip, 162, new),
                    [V4._edit(P_HUL_ENG, "set", P_HUL_PORT,
                              {"port-number": 162},
                              {P_HUL: {"ip-address": ip},
                               P_HUL_PORT: {"port-number": 162}},
                              old=old, new=new)], P_HUL_ENG))
        # set group config match
        old, new = pr["gmatch"]
        out.append(("snmp2_set_gcfg_match", v,
                    f"Set the match of group {grp} "
                    f"security-level-list-config priv from {old} "
                    f"to {new}. Change nothing else.",
                    _grp(grp, "security-level-list-config",
                         [{"security-level": "priv", "match": old}]),
                    _grp(grp, "security-level-list-config",
                         [{"security-level": "priv", "match": new}]),
                    [V4._edit(P_GCFG_MATCH, "set", P_GCFG,
                              {"security-level": "priv"},
                              {P_GRP: {"id": grp},
                               P_GCFG: {"security-level": "priv"}},
                              old=old, new=new)], P_GCFG_MATCH))
        # set group config standard-acl
        old, new = pr["gacl"]
        out.append(("snmp2_set_gcfg_acl", v,
                    f"Set the standard-acl of group {grp} "
                    f"security-level-list-config priv from {old} "
                    f"to {new}. Change nothing else.",
                    _b_gcfg_acl(old, ctx), _b_gcfg_acl(new, ctx),
                    [V4._edit(P_GCFG_ACL, "set", P_GCFG,
                              {"security-level": "priv"},
                              {P_GRP: {"id": grp},
                               P_GCFG: {"security-level": "priv"}},
                              old=old, new=new)], P_GCFG_ACL))
        # set group context match
        old, new = pr["gxmatch"]
        out.append(("snmp2_set_gctx_match", v,
                    f"Set the match of group {grp} "
                    f"security-level-list-context priv "
                    f"{ctx['ctx']} from {old} to {new}. Change "
                    f"nothing else.",
                    _grp(grp, "security-level-list-context",
                         [{"security-level": "priv",
                           "context": ctx["ctx"], "match": old}]),
                    _grp(grp, "security-level-list-context",
                         [{"security-level": "priv",
                           "context": ctx["ctx"], "match": new}]),
                    [V4._edit(P_GCTX_MATCH, "set", P_GCTX,
                              {"security-level": "priv",
                               "context": ctx["ctx"]},
                              {P_GRP: {"id": grp},
                               P_GCTX: {"security-level": "priv",
                                        "context": ctx["ctx"]}},
                              old=old, new=new)], P_GCTX_MATCH))
        # set group list match-node
        old, new = pr["glmatch"]
        out.append(("snmp2_set_glist_match_node", v,
                    f"Set the match-node of group {grp} "
                    f"security-level-list priv from {old} to "
                    f"{new}. Change nothing else.",
                    _grp(grp, "security-level-list",
                         [{"security-level": "priv",
                           "match-node": old}]),
                    _grp(grp, "security-level-list",
                         [{"security-level": "priv",
                           "match-node": new}]),
                    [V4._edit(P_GLIST_MN, "set", P_GLIST,
                              {"security-level": "priv"},
                              {P_GRP: {"id": grp},
                               P_GLIST: {"security-level": "priv"}},
                              old=old, new=new)], P_GLIST_MN))
        # set host-config version / security-level / encryption
        old, new = pr["hcver"]
        out.append(("snmp2_set_hc_version", v,
                    f"Set the version of the host {ip} community "
                    f"{comm} from {old} to {new}. Change nothing "
                    f"else.",
                    _hc("ip-community", [{
                        "ip-address": ip, "community-or-user": comm,
                        "version": old}]),
                    _hc("ip-community", [{
                        "ip-address": ip, "community-or-user": comm,
                        "version": new}]),
                    [V4._edit(P_HC_VER, "set", P_HC,
                              {"ip-address": ip,
                               "community-or-user": comm},
                              {P_HC: {"ip-address": ip,
                                      "community-or-user": comm}},
                              old=old, new=new)], P_HC_VER))
        old, new = pr["hcsl"]
        out.append(("snmp2_set_hc_security_level", v,
                    f"Set the security-level of the host {ip} "
                    f"community {comm} from {old} to {new}. "
                    f"Change nothing else.",
                    _hc("ip-community", [{
                        "ip-address": ip, "community-or-user": comm,
                        "security-level": old}]),
                    _hc("ip-community", [{
                        "ip-address": ip, "community-or-user": comm,
                        "security-level": new}]),
                    [V4._edit(P_HC_SL, "set", P_HC,
                              {"ip-address": ip,
                               "community-or-user": comm},
                              {P_HC: {"ip-address": ip,
                                      "community-or-user": comm}},
                              old=old, new=new)], P_HC_SL))
        old, new = pr["hcenc"]
        out.append(("snmp2_set_hc_encryption", v,
                    f"Set the encryption of the host {ip} "
                    f"community {comm} from {old} to {new}. "
                    f"Change nothing else.",
                    _hc("ip-community", [{
                        "ip-address": ip, "community-or-user": comm,
                        "encryption": old}]),
                    _hc("ip-community", [{
                        "ip-address": ip, "community-or-user": comm,
                        "encryption": new}]),
                    [V4._edit(P_HC_ENC, "set", P_HC,
                              {"ip-address": ip,
                               "community-or-user": comm},
                              {P_HC: {"ip-address": ip,
                                      "community-or-user": comm}},
                              old=old, new=new)], P_HC_ENC))
        # set host-config-port version
        old, new = pr["hcpver"]
        out.append(("snmp2_set_hcp_version", v,
                    f"Set the version of the host {ip} community "
                    f"{comm} port 162 from {old} to {new}. Change "
                    f"nothing else.",
                    _hc("ip-community-port", [{
                        "ip-address": ip, "community-or-user": comm,
                        "udp-port": 162, "version": old}]),
                    _hc("ip-community-port", [{
                        "ip-address": ip, "community-or-user": comm,
                        "udp-port": 162, "version": new}]),
                    [V4._edit(P_HCP_VER, "set", P_HCP,
                              {"ip-address": ip,
                               "community-or-user": comm,
                               "udp-port": 162},
                              {P_HCP: {"ip-address": ip,
                                       "community-or-user": comm,
                                       "udp-port": 162}},
                              old=old, new=new)], P_HCP_VER))
        # set user auth algorithm / sha-2 / acl / aes algorithm
        old, new = pr["ualg"]
        out.append(("snmp2_set_uauth_algorithm", v,
                    f"Set the auth-config algorithm of user "
                    f"{user} from {old} to {new}. Change nothing "
                    f"else.",
                    _auth(ctx, {"algorithm": old,
                                "password": ctx["pw"]}),
                    _auth(ctx, {"algorithm": new,
                                "password": ctx["pw"]}),
                    [V4._edit(P_UAUTH_ALG, "set", P_USR,
                              {"username": user, "grpname": grp},
                              {P_USR: {"username": user,
                                       "grpname": grp}},
                              old=old, new=new)], P_UAUTH_ALG))
        old, new = pr["usha2"]
        out.append(("snmp2_set_uauth_sha2", v,
                    f"Set the auth-config sha-2 of user {user} "
                    f"from {old} to {new}. Change nothing else.",
                    _auth(ctx, {"sha-2": old,
                                "password": ctx["pw"]}),
                    _auth(ctx, {"sha-2": new,
                                "password": ctx["pw"]}),
                    [V4._edit(P_UAUTH_SHA2, "set", P_USR,
                              {"username": user, "grpname": grp},
                              {P_USR: {"username": user,
                                       "grpname": grp}},
                              old=old, new=new)], P_UAUTH_SHA2))
        old, new = pr["uacl"]
        out.append(("snmp2_set_uauth_acl", v,
                    f"Set the auth-config standard-acl of user "
                    f"{user} from {old} to {new}. Change nothing "
                    f"else.",
                    _b_uauth_acl(old, ctx), _b_uauth_acl(new, ctx),
                    [V4._edit(P_UAUTH_ACL, "set", P_USR,
                              {"username": user, "grpname": grp},
                              {P_USR: {"username": user,
                                       "grpname": grp}},
                              old=old, new=new)], P_UAUTH_ACL))
        old, new = pr["uaes"]
        out.append(("snmp2_set_uaes_algorithm", v,
                    f"Set the aes algorithm of user {user} from "
                    f"{old} to {new}. Change nothing else.",
                    _auth(ctx, {"password": ctx["pw"],
                                "priv-config": {"aes": {
                                    "algorithm": old,
                                    "password": ctx["pw2"]}}}),
                    _auth(ctx, {"password": ctx["pw"],
                                "priv-config": {"aes": {
                                    "algorithm": new,
                                    "password": ctx["pw2"]}}}),
                    [V4._edit(P_UAES_ALG, "set", P_USR,
                              {"username": user, "grpname": grp},
                              {P_USR: {"username": user,
                                       "grpname": grp}},
                              old=old, new=new)], P_UAES_ALG))
        # set source-interface / trap-source leaves
        old, new = pr["srclb"]
        out.append(("snmp2_set_src_informs_loopback", v,
                    f"Set the source-interface informs Loopback "
                    f"from {old} to {new}. Change nothing else.",
                    _src("informs", "Loopback", old),
                    _src("informs", "Loopback", new),
                    [V4._edit(P_SRC_INF + "/Loopback", "set",
                              P_SRC_INF, {}, {},
                              old=old, new=new)],
                    P_SRC_INF + "/Loopback"))
        old, new = pr["srccemacr"]
        out.append(("snmp2_set_src_traps_cemacr", v,
                    f"Set the source-interface traps CEM-ACR "
                    f"from {old} to {new}. Change nothing else.",
                    _src("traps", "CEM-ACR", old),
                    _src("traps", "CEM-ACR", new),
                    [V4._edit(P_SRC_TRP + "/CEM-ACR", "set",
                              P_SRC_TRP, {}, {},
                              old=old, new=new)],
                    P_SRC_TRP + "/CEM-ACR"))
        old, new = pr["tvlan"]
        out.append(("snmp2_set_tsrc_vlan", v,
                    f"Set the trap-source Vlan from {old} to "
                    f"{new}. Change nothing else.",
                    _tsrc("Vlan", old), _tsrc("Vlan", new),
                    [V4._edit(P_TSRC + "/Vlan", "set", P_TSRC,
                              {}, {}, old=old, new=new)],
                    P_TSRC + "/Vlan"))
        old, new = pr["tlb"]
        out.append(("snmp2_set_tsrc_loopback", v,
                    f"Set the trap-source Loopback from {old} "
                    f"to {new}. Change nothing else.",
                    _tsrc("Loopback", old), _tsrc("Loopback", new),
                    [V4._edit(P_TSRC + "/Loopback", "set", P_TSRC,
                              {}, {}, old=old, new=new)],
                    P_TSRC + "/Loopback"))
        # add / remove host-config entries
        keep = {"ip-address": ip, "community-or-user": comm,
                "version": "3"}
        ncomm = var["new_comm"]
        new_entry = {"ip-address": ip2,
                     "community-or-user": ncomm, "version": "3"}
        out.append(("snmp2_add_host", v,
                    f"Add the host {ip2} community {ncomm} with "
                    f"version 3. Change nothing else.",
                    _hc("ip-community", [keep]),
                    _hc("ip-community", [keep, new_entry]),
                    [V4._edit(P_HC, "add_entry", P_HC,
                              {"ip-address": ip2,
                               "community-or-user": ncomm},
                              {P_HC: {"ip-address": ip2,
                                      "community-or-user": ncomm}},
                              new=new_entry)], P_HC_VER))
        rm_entry = {"ip-address": ip2,
                    "community-or-user": comm,
                    "version": pr["rmver"]}
        out.append(("snmp2_remove_host", v,
                    f"Remove the host {ip2} community {comm}. "
                    f"Change nothing else.",
                    _hc("ip-community", [keep, rm_entry]),
                    _hc("ip-community", [keep]),
                    [V4._edit(P_HC, "remove_entry", P_HC,
                              {"ip-address": ip2,
                               "community-or-user": comm},
                              {P_HC: {"ip-address": ip2,
                                      "community-or-user": comm}},
                              old=rm_entry)], P_HC_VER))
        # add / remove user entries
        keep_u = _uentry(ctx)
        nuser = var["new_user"]
        new_u = {"username": nuser, "grpname": grp}
        out.append(("snmp2_add_user", v,
                    f"Add the user {nuser} in group {grp}. "
                    f"Change nothing else.",
                    _usr([keep_u]), _usr([keep_u, new_u]),
                    [V4._edit(P_USR, "add_entry", P_USR,
                              {"username": nuser, "grpname": grp},
                              {P_USR: {"username": nuser,
                                       "grpname": grp}},
                              new=new_u)], P_USR_NAME))
        rm_u = {"username": var["rm_user"], "grpname": grp}
        out.append(("snmp2_remove_user", v,
                    f"Remove the user {var['rm_user']} in group "
                    f"{grp}. Change nothing else.",
                    _usr([keep_u, rm_u]), _usr([keep_u]),
                    [V4._edit(P_USR, "remove_entry", P_USR,
                              {"username": var["rm_user"],
                               "grpname": grp},
                              {P_USR: {"username": var["rm_user"],
                                       "grpname": grp}},
                              old=rm_u)], P_USR_NAME))
    return out


def _variant(i, ho=False):
    ctx = make_ctx(i, ho=ho)
    if ho:
        ctx.update({
            "new_comm": "COMM-HOLDOUT-NEW",
            "new_user": "USER-HOLDOUT-NEW",
            "rm_user": "USER-HOLDOUT-OLD", "pairs": {
                "hl": (HEX_H1, HEX_H2), "hul": (HEX_H1, HEX_H2),
                "gmatch": ("exact", "prefix"), "gacl": (42, 72),
                "gxmatch": ("prefix", "exact"),
                "glmatch": ("exact", "prefix"),
                "hcver": ("1", "3"), "hcsl": ("noauth", "priv"),
                "hcenc": ("6", "7"), "hcpver": ("1", "3"),
                "ualg": ("md5", "sha"), "usha2": ("256", "384"),
                "uacl": (42, 72), "uaes": ("128", "256"),
                "srclb": (4242, 7777), "srccemacr": (42, 72),
                "tvlan": (424, 724), "tlb": (4242, 7777),
                "rmver": "1"}})
        return ctx
    stems = ("A", "B", "C", "D")
    ctx.update({
        "new_comm": f"COMM-NEW-{stems[i]}",
        "new_user": f"USER-NEW-{stems[i]}",
        "rm_user": f"USER-OLD-{stems[i]}", "pairs": [
            {"hl": (HEX_T1, HEX_T2), "hul": (HEX_T1, HEX_T2),
             "gmatch": ("exact", "prefix"), "gacl": (50, 25),
             "gxmatch": ("exact", "prefix"),
             "glmatch": ("prefix", "exact"),
             "hcver": ("1", "3"), "hcsl": ("noauth", "priv"),
             "hcenc": ("0", "7"), "hcpver": ("1", "3"),
             "ualg": ("md5", "sha"), "usha2": ("256", "512"),
             "uacl": (50, 25), "uaes": ("128", "256"),
             "srclb": (5, 7), "srccemacr": (7, 9),
             "tvlan": (100, 200), "tlb": (5, 7), "rmver": "1"},
            {"hl": (HEX_T2, HEX_T1), "hul": (HEX_T2, HEX_T1),
             "gmatch": ("prefix", "exact"), "gacl": (25, 99),
             "gxmatch": ("prefix", "exact"),
             "glmatch": ("exact", "prefix"),
             "hcver": ("3", "2c"), "hcsl": ("priv", "auth"),
             "hcenc": ("7", "6"), "hcpver": ("3", "1"),
             "ualg": ("sha", "md5"), "usha2": ("512", "384"),
             "uacl": (25, 99), "uaes": ("256", "192"),
             "srclb": (7, 0), "srccemacr": (9, 0),
             "tvlan": (200, 1), "tlb": (7, 0), "rmver": "3"},
            {"hl": (HEX_T3, HEX_T4), "hul": (HEX_T3, HEX_T4),
             "gmatch": ("prefix", "exact"), "gacl": (99, 1),
             "gxmatch": ("exact", "prefix"),
             "glmatch": ("prefix", "exact"),
             "hcver": ("2c", "1"), "hcsl": ("auth", "noauth"),
             "hcenc": ("6", "0"), "hcpver": ("2c", "3"),
             "ualg": ("md5", "sha"), "usha2": ("384", "256"),
             "uacl": (99, 1), "uaes": ("192", "128"),
             "srclb": (0, 2147483647), "srccemacr": (0, 255),
             "tvlan": (1, 4094), "tlb": (0, 2147483647),
             "rmver": "2c"},
            {"hl": (HEX_T4, HEX_T3), "hul": (HEX_T4, HEX_T3),
             "gmatch": ("exact", "prefix"), "gacl": (1, 50),
             "gxmatch": ("prefix", "exact"),
             "glmatch": ("exact", "prefix"),
             "hcver": ("1", "2c"), "hcsl": ("noauth", "auth"),
             "hcenc": ("0", "6"), "hcpver": ("3", "2c"),
             "ualg": ("sha", "md5"), "usha2": ("256", "384"),
             "uacl": (1, 50), "uaes": ("128", "192"),
             "srclb": (2147483647, 5), "srccemacr": (255, 7),
             "tvlan": (4094, 100), "tlb": (2147483647, 5),
             "rmver": "1"},
        ][i]})
    return ctx


TRAIN_VARIANTS = [_variant(i) for i in range(4)]
HOLDOUT_VARIANTS = [_variant(0, ho=True)]


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_snmp_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _snmp2_iv_cases_train():
        rid = f"V41-IV-{len(records) + 1:04d}"
        records.append(_iv_rec41(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv41:{cls}", "iv41",
            "template_instance_v41"))
    kept, drops = V4.validate4(records, "iv41")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_snmp_rest.jsonl"))
    assert_train_clean(kept, "iv_snmp_rest")
    assign_splits(kept, quota=12)
    write_part("iv_snmp_rest", kept)
    return report("iv_snmp_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_snmp_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _snmp2_scenarios(TRAIN_VARIANTS):
        sr, te = _srte_pair41(
            f"V41-SR-{len(records) + 1:04d}",
            f"V41-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte41",
            "template_instance_v41", "scen41")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte41",
                               applier=_apply41)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_snmp_rest.jsonl"))
    assert_train_clean(kept, "srte_snmp_rest")
    assign_splits(kept, quota=10)
    write_part("srte_snmp_rest", kept)
    return report("srte_snmp_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v41
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _snmp2_iv_cases_holdout():
        rid = f"V41-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec41(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv41:{cls}",
                      "iv41_holdout", "template_instance_v41_holdout")
        r["split"] = "held_out_v41"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv41_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _snmp2_scenarios(HOLDOUT_VARIANTS):
        sr, te = _srte_pair41(
            f"V41-HSR-{len(srte_recs) + 1:03d}",
            f"V41-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte41_holdout",
            "template_instance_v41_holdout", "hscen41")
        for r in (sr, te):
            r["split"] = "held_out_v41"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte41_holdout", applier=_apply41)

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
PART_NAMES = ("iv_snmp_rest", "srte_snmp_rest")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v41 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v41]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v41 parts")
    train_add = sorted((r for r in all_v41 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v41 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v41_additions.jsonl", train_add),
                        ("dev_v41_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v41cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 41):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before41.json")
    after = coverage(base_files + [CORPUS / "train_v41_additions.jsonl",
                                   CORPUS / "dev_v41_additions.jsonl"],
                     "after41.json")
    addendum = {
        "corpus": "v41 additions (tranche 39, DEPTH, IV + SR/TE, "
                  "SNMP rest-of-tree only; train/dev only; "
                  "benchmark v1, corpora v1-v40 and holdouts "
                  "v3-v40 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v41.py",
        "plan": "yang-learn/CORPUS_V41_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V41_LOG.md",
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
        "held_out_v41": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v41.jsonl",
            "overlap": "zero prompts shared with any v1-v40 "
                       "train/dev file, holdout-v3..v40 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v41_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v41_raw": before["covered_strict_count"],
            "before_v41_normalized":
                before["covered_strict_normalized"],
            "with_v41_additions_raw": after["covered_strict_count"],
            "with_v41_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v40): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v41_holdout.py, "
                      "verify_v41_iv.py, verify_v41_srte.py); all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope (the same must pattern excludes "
            "snmp-server allow/vrf and, in v41, the remote "
            "host-vrf lists and host-config ip-vrf lists).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v41: SNMP rest-of-tree RS "
            "profiles are deferred to a later tranche "
            "(plan §3)."]}
    (CORPUS / "manifest_v41_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v41": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_snmp_rest": gen_iv,
           "srte_snmp_rest": gen_srte}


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
