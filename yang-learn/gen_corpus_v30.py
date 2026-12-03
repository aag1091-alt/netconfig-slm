#!/usr/bin/env python3
"""Corpus v30 generator — DEPTH tranche 28 (IV + SR/TE, SNMP).

Plan: yang-learn/CORPUS_V30_PLAN.md. Corpus v1–v29 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v30/*.jsonl, corpus/instances_v30/,
corpus/holdout_v30.jsonl, corpus/train_v30_additions.jsonl,
corpus/dev_v30_additions.jsonl, corpus/manifest_v30_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED, never
relabeled. Holdout-v30 reservations (plan §2) are fixed in this
file's constants and the holdout is generated BEFORE train parts.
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
PARTS = CORPUS / "parts_v30"
INST = CORPUS / "instances_v30"
HOLDOUT_FILE = CORPUS / "holdout_v30.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v30

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v30_" not in p.name and p.name != "holdout_v30.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v30":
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
COMM_CORE, COMM_EDGE = "COMM-CORE", "COMM-EDGE"
VIEW_CORE, VIEW_EDGE = "VIEW-CORE", "VIEW-EDGE"
CTX_CORE, CTX_EDGE = "CTX-CORE", "CTX-EDGE"
COMM_HO, COMM_HO_KEEP = "COMM-HOLDOUT", "COMM-HOLDOUT-KEEP"
HOLDOUT_MARKERS = ("HOLDOUT",)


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
QO = "Cisco-IOS-XE-ospf:"
QO3 = "Cisco-IOS-XE-ospfv3:"

P_SNMP = "/native/snmp-server"
P_PACKETSIZE = P_SNMP + "/packetsize"
P_QUEUE = P_SNMP + "/queue-length"
P_IP = P_SNMP + "/ip"
P_DSCP = P_IP + "/dscp"
P_PREC = P_IP + "/precedence"
P_MGR = P_SNMP + "/manager"
P_MGR_TO = P_MGR + "/session-timeout"
P_TRAP = P_SNMP + "/trap"
P_TRAP_TO = P_TRAP + "/timeout"
P_SUB = P_SNMP + "/subagent"
P_SUB_CACHE = P_SUB + "/cache"
P_SUB_CACHE_TO = P_SUB_CACHE + "/timeout"
P_SUB_DATA_TO = P_SUB + "/datastage/timeout"
P_SUB_FETCHC = P_SUB + "/fetch"
P_SUB_FETCH = P_SUB_FETCHC + "/count"
P_TRAPS = P_SNMP + "/enable/enable-choice/traps"
P_ATM_PVC = P_TRAPS + "/atm/pvc"
P_ATM_INTERVAL = P_ATM_PVC + "/interval"
P_ATM_FAIL = P_ATM_PVC + "/fail-interval"
P_SUBIF_COUNT = P_TRAPS + "/atm/subif/count"
P_SUBIF_INTERVAL = P_TRAPS + "/atm/subif/interval"
P_ERR = P_TRAPS + "/errdisable"
P_ERR_RATE = P_ERR + "/notification-rate"
P_PS_RATE = P_TRAPS + "/port-security/trap-rate"
P_OSPF = P_TRAPS + "/ospf-config"
P_OSPF_RL = P_OSPF + "/rate-limit"
P_OSPF_MAX = P_OSPF_RL + "/max-traps"
P_OSPF_WIN = P_OSPF_RL + "/window-size"
P_OSPFV3 = P_TRAPS + "/ospfv3-config"
P_OSPFV3_RL = P_OSPFV3 + "/rate-limit"
P_OSPFV3_MAX = P_OSPFV3_RL + "/max-traps"
P_OSPFV3_WIN = P_OSPFV3_RL + "/window-size"
P_MIBVER = P_ATM_PVC + "/extension/mibversion"
P_ENGINEID = P_SNMP + "/engineID"
P_ENGINE = P_ENGINEID + "/local"
P_COMM = P_SNMP + "/community-config"
P_COMM_NAME = P_COMM + "/name"
P_COMM_PERM = P_COMM + "/permission"
P_COMM_ENC = P_COMM + "/encryption"
P_COMM_VIEW = P_COMM + "/view"
P_COMM_IPV6 = P_COMM + "/ipv6"
P_VIEW = P_SNMP + "/view"
P_VIEW_NAME = P_VIEW + "/name"
P_VIEW_INCE = P_VIEW + "/inc-exl"
P_CTX = P_SNMP + "/context"
P_CTX_NAME = P_CTX + "/name"
P_FT = P_SNMP + "/file-transfer/access-group-with-protocol"
P_FT_PROTO = P_FT + "/protocol"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _s(inner) -> dict:
    return {ROOT: {"snmp-server": inner}}


def _leaf(qkey, v) -> dict:
    return _s({Q + qkey: v})


def _ip_state(leaf, v) -> dict:
    return _s({Q + "ip": {leaf: v}})


def _mgr_state(v) -> dict:
    return _s({Q + "manager": {"session-timeout": v}})


def _trapto_state(v) -> dict:
    return _s({Q + "trap": {"timeout": v}})


def _sub_state(kind, leaf, v) -> dict:
    return _s({Q + "subagent": {kind: {leaf: v}}})


def _traps_state(inner) -> dict:
    return _s({Q + "enable": {"enable-choice": {"traps": inner}}})


def _ospf_state(leaf, v, q=QO, name="ospf-config") -> dict:
    return _traps_state({q + name: {"rate-limit": {leaf: v}}})


def _engine_state(v) -> dict:
    return _s({Q + "engineID": {"local": v}})


def _comm_state(entries) -> dict:
    return _s({Q + "community-config": entries})


def _comm1(entry) -> dict:
    return _comm_state([entry])


def _view_state(entries) -> dict:
    return _s({Q + "view": entries})


def _ctx_state(entries) -> dict:
    return _s({Q + "context": entries})


def _ft_state(entries) -> dict:
    return _s({Q + "file-transfer": {
        "access-group-with-protocol": entries}})


# ------------------------------------------------------------ IV records
def _src_for(path, facts, revs):
    if path in facts:
        return {"modules": V4.src_modules([path], facts, revs)}
    return {"modules": V4.src_modules_any([path], revs)}


def _iv_rec30(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v30/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1. Builders take (value, ctx).
# (cls, builder, path, node, noun, type_text,
#  train_bad, train_valid, holdout_bad, holdout_valid, comp)
def _b_pkt(v, ctx):
    return _leaf("packetsize", v)


def _b_queue(v, ctx):
    return _leaf("queue-length", v)


def _b_dscp(v, ctx):
    return _ip_state("dscp", v)


def _b_prec(v, ctx):
    return _ip_state("precedence", v)


def _b_mgrto(v, ctx):
    return _mgr_state(v)


def _b_trapto(v, ctx):
    return _trapto_state(v)


def _b_subcache(v, ctx):
    return _sub_state("cache", "timeout", v)


def _b_subdata(v, ctx):
    return _sub_state("datastage", "timeout", v)


def _b_fetch(v, ctx):
    return _sub_state("fetch", "count", v)


def _b_atmint(v, ctx):
    return _traps_state({"atm": {"pvc": {"interval": v}}})


def _b_atmfail(v, ctx):
    return _traps_state({"atm": {"pvc": {"fail-interval": v}}})


def _b_subifcount(v, ctx):
    return _traps_state({"atm": {"subif": {"count": v}}})


def _b_subifint(v, ctx):
    return _traps_state({"atm": {"subif": {"interval": v}}})


def _b_errrate(v, ctx):
    return _traps_state({"errdisable": {"notification-rate": v}})


def _b_psrate(v, ctx):
    return _traps_state({"port-security": {"trap-rate": v}})


def _b_ospfmax(v, ctx):
    return _ospf_state("max-traps", v)


def _b_ospfwin(v, ctx):
    return _ospf_state("window-size", v)


def _b_ospfv3max(v, ctx):
    return _ospf_state("max-traps", v, q=QO3, name="ospfv3-config")


def _b_ospfv3win(v, ctx):
    return _ospf_state("window-size", v, q=QO3, name="ospfv3-config")


def _comp_pkt1500(state):
    state[ROOT]["snmp-server"][Q + "packetsize"] = 1500
    return state


def _comp_queue777(state):
    state[ROOT]["snmp-server"][Q + "queue-length"] = 777
    return state


def _comp_comm_view(state):
    entry = state[ROOT]["snmp-server"][Q + "community-config"][0]
    entry["view"] = "VIEW-COMP"
    return state


def _comp_comm_ipv6(state):
    entry = state[ROOT]["snmp-server"][Q + "community-config"][0]
    entry["ipv6"] = "ACL6-COMP"
    return state


RANGE_SPECS = [
    ("snmp_packetsize_range", _b_pkt, P_PACKETSIZE, "packetsize}",
     "snmp-server packetsize", "uint32 range 484..17892",
     (483, 17893), (484, 17892, 1000, 5000), (17894,), (4242,),
     _comp_queue777),
    ("snmp_queue_length_range", _b_queue, P_QUEUE, "queue-length}",
     "snmp-server queue-length", "uint16 range 1..5000",
     (0, 5001), (1, 5000, 100, 2500), (5002,), (4242,),
     _comp_pkt1500),
    ("snmp_ip_dscp_range", _b_dscp, P_DSCP, "/dscp}",
     "snmp-server ip dscp", "uint8 range 0..63",
     (64, 100), (0, 63, 46, 10), (101,), (42,), _comp_pkt1500),
    ("snmp_ip_precedence_range", _b_prec, P_PREC, "/precedence}",
     "snmp-server ip precedence", "uint8 range 0..7",
     (8, 100), (0, 7, 5, 3), (101,), (6,), _comp_pkt1500),
    ("snmp_manager_session_timeout_range", _b_mgrto, P_MGR_TO,
     "/session-timeout}", "snmp-server manager session-timeout",
     "uint32 range 10..2147483",
     (9, 2147484), (10, 2147483, 300, 3600), (8,), (4242,),
     _comp_pkt1500),
    ("snmp_trap_timeout_range", _b_trapto, P_TRAP_TO, "/timeout}",
     "snmp-server trap timeout", "uint16 range 1..1000",
     (0, 1001), (1, 1000, 30, 300), (1002,), (42,), _comp_pkt1500),
    ("snmp_subagent_cache_timeout_range", _b_subcache,
     P_SUB_CACHE_TO, "/timeout}", "snmp-server subagent cache "
     "timeout", "uint8 range 0..100",
     (101, 200), (0, 100, 30, 60), (201,), (42,), _comp_pkt1500),
    ("snmp_subagent_datastage_timeout_range", _b_subdata,
     P_SUB_DATA_TO, "/timeout}", "snmp-server subagent datastage "
     "timeout", "uint8 range 0..100",
     (101, 200), (0, 100, 5, 45), (201,), (43,), _comp_pkt1500),
    ("snmp_subagent_fetch_count_range", _b_fetch, P_SUB_FETCH,
     "/count}", "snmp-server subagent fetch count",
     "uint8 range 1..100",
     (0, 101), (1, 100, 25, 50), (102,), (42,), _comp_pkt1500),
    ("snmp_traps_atm_pvc_interval_range", _b_atmint, P_ATM_INTERVAL,
     "/interval}", "snmp-server traps atm pvc interval",
     "uint16 range 1..3600",
     (0, 3601), (1, 3600, 60, 300), (3602,), (42,), _comp_pkt1500),
    ("snmp_traps_atm_pvc_fail_interval_range", _b_atmfail, P_ATM_FAIL,
     "/fail-interval}", "snmp-server traps atm pvc fail-interval",
     "uint16 range 0..3600",
     (3601, 7200), (0, 3600, 30, 600), (3602,), (42,),
     _comp_pkt1500),
    ("snmp_traps_atm_subif_count_range", _b_subifcount, P_SUBIF_COUNT,
     "/count}", "snmp-server traps atm subif count",
     "uint16 range 1..1000",
     (0, 1001), (1, 1000, 10, 100), (1002,), (42,), _comp_pkt1500),
    ("snmp_traps_atm_subif_interval_range", _b_subifint,
     P_SUBIF_INTERVAL, "/interval}", "snmp-server traps atm "
     "subif interval", "uint16 range 0..3600",
     (3601, 7200), (0, 3600, 45, 900), (3602,), (42,),
     _comp_pkt1500),
    ("snmp_traps_errdisable_rate_range", _b_errrate, P_ERR_RATE,
     "/notification-rate}", "snmp-server traps errdisable "
     "notification-rate", "uint16 range 0..10000",
     (10001, 20000), (0, 10000, 100, 1000), (10002,), (4242,),
     _comp_pkt1500),
    ("snmp_traps_port_security_rate_range", _b_psrate, P_PS_RATE,
     "/trap-rate}", "snmp-server traps port-security trap-rate",
     "uint16 range 0..1000",
     (1001, 2000), (0, 1000, 10, 100), (1002,), (42,),
     _comp_pkt1500),
    ("snmp_traps_ospf_max_traps_range", _b_ospfmax, P_OSPF_MAX,
     "/max-traps}", "snmp-server traps ospf-config rate-limit "
     "max-traps", "uint16 range 0..300",
     (301, 500), (0, 300, 10, 100), (302,), (42,), _comp_pkt1500),
    ("snmp_traps_ospf_window_range", _b_ospfwin, P_OSPF_WIN,
     "/window-size}", "snmp-server traps ospf-config rate-limit "
     "window-size", "uint8 range 2..60",
     (1, 61), (2, 60, 30, 45), (62,), (42,), _comp_pkt1500),
    ("snmp_traps_ospfv3_max_traps_range", _b_ospfv3max, P_OSPFV3_MAX,
     "/max-traps}", "snmp-server traps ospfv3-config rate-limit "
     "max-traps", "uint16 range 0..300",
     (301, 500), (0, 300, 20, 200), (302,), (43,), _comp_pkt1500),
    ("snmp_traps_ospfv3_window_range", _b_ospfv3win, P_OSPFV3_WIN,
     "/window-size}", "snmp-server traps ospfv3-config rate-limit "
     "window-size", "uint8 range 2..60",
     (1, 61), (2, 60, 15, 50), (62,), (43,), _comp_pkt1500),
]
TRAIN_CTX = {"comm": COMM_CORE}
HOLDOUT_CTX = {"comm": COMM_HO}


def _range_cases(spec, bad_values, valid_values, ctx, companion=None):
    cls, build, path, node, noun, ttext = spec[:6]
    comp = spec[10]
    cases = []
    for bad in bad_values:
        state = build(bad, ctx)
        if companion:
            state = comp(state)
        cases.append((cls, f"snmp-server with {noun} {bad}", state,
                      "invalid",
                      f"snmp-server {noun} is {ttext}; {bad} is "
                      f"outside the range", node, path))
    for good in valid_values:
        cases.append((cls, f"snmp-server with {noun} {good}",
                      build(good, ctx), "valid", None, node, path))
    return cases


def _special_cases_train():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    # community permission enumeration
    for comm, bad in ((COMM_CORE, "bogus"), (COMM_EDGE, "write")):
        add("snmp_community_permission_enum",
            f"community {comm} with permission {bad}",
            _comm1({"name": comm, "permission": bad}), "invalid",
            "snmp-server community-config permission is an "
            f"enumeration {{ro, rw}}; '{bad}' is not a member",
            "/permission}", P_COMM_PERM)
    for comm, good in ((COMM_CORE, "ro"), (COMM_EDGE, "rw")):
        add("snmp_community_permission_enum",
            f"community {comm} with permission {good}",
            _comm1({"name": comm, "permission": good}), "valid",
            None, "/permission}", P_COMM_PERM)
    # community encryption enumeration (string form)
    for comm, bad in ((COMM_CORE, "5"), (COMM_EDGE, "bogus")):
        add("snmp_community_encryption_enum",
            f"community {comm} with encryption {bad}",
            _comm1({"name": comm, "encryption": bad}), "invalid",
            "snmp-server community-config encryption is an "
            f"enumeration {{0, 6, 7}}; '{bad}' is not a member",
            "/encryption}", P_COMM_ENC)
    for comm, good in ((COMM_CORE, "0"), (COMM_EDGE, "7")):
        add("snmp_community_encryption_enum",
            f"community {comm} with encryption {good}",
            _comm1({"name": comm, "encryption": good}), "valid",
            None, "/encryption}", P_COMM_ENC)
    # view inc-exl enumeration
    for view, mib, bad in ((VIEW_CORE, "ifMib", "bogus"),
                           (VIEW_EDGE, "systemMib", "both")):
        add("snmp_view_inc_exl_enum",
            f"view {view} {mib} with inc-exl {bad}",
            _view_state([{"name": view, "mib": mib,
                          "inc-exl": bad}]), "invalid",
            "snmp-server view inc-exl is an enumeration "
            f"{{excluded, included}}; '{bad}' is not a member",
            "/inc-exl}", P_VIEW_INCE)
    for view, mib, good in ((VIEW_CORE, "ifMib", "included"),
                            (VIEW_EDGE, "systemMib", "excluded")):
        add("snmp_view_inc_exl_enum",
            f"view {view} {mib} with inc-exl {good}",
            _view_state([{"name": view, "mib": mib,
                          "inc-exl": good}]), "valid", None,
            "/inc-exl}", P_VIEW_INCE)
    # file-transfer protocol enumeration
    for proto_bad, ag in (("bogus", "ACL-A"), ("http", "ACL-B")):
        add("snmp_file_transfer_protocol_enum",
            f"file-transfer with protocol {proto_bad}",
            _ft_state([{"protocol": proto_bad,
                        "access-group": ag}]), "invalid",
            "snmp-server file-transfer protocol is an "
            "enumeration {tftp, rcp, scp, ftp, sftp}; "
            f"'{proto_bad}' is not a member",
            "/protocol}", P_FT_PROTO)
    for proto_good, ag in (("tftp", "ACL-A"), ("scp", "ACL-B")):
        add("snmp_file_transfer_protocol_enum",
            f"file-transfer with protocol {proto_good}",
            _ft_state([{"protocol": proto_good,
                        "access-group": ag}]), "valid", None,
            "/protocol}", P_FT_PROTO)
    # traps atm mibversion enumeration (string form)
    for bad in ("3", "9"):
        add("snmp_traps_mibversion_enum",
            f"traps atm pvc extension with mibversion {bad}",
            _traps_state({"atm": {"pvc": {
                "extension": {"mibversion": bad}}}}), "invalid",
            "snmp-server traps atm pvc extension mibversion is "
            f"an enumeration {{1, 2}}; '{bad}' is not a member",
            "/mibversion}", P_MIBVER)
    for good in ("1", "2"):
        add("snmp_traps_mibversion_enum",
            f"traps atm pvc extension with mibversion {good}",
            _traps_state({"atm": {"pvc": {
                "extension": {"mibversion": good}}}}), "valid",
            None, "/mibversion}", P_MIBVER)
    # engineID local pattern + length
    add("snmp_engine_local_pattern",
        "engineID with local ZZZZZZZZZZZZ",
        _engine_state("ZZZZZZZZZZZZ"), "invalid",
        "snmp-server engineID local must match the pattern "
        "[0-9a-fA-F]* (hex digits only); 'ZZZZZZZZZZZZ' does "
        "not match the pattern", "/local}", P_ENGINE)
    add("snmp_engine_local_pattern",
        "engineID with local abcd",
        _engine_state("abcd"), "invalid",
        "snmp-server engineID local length must be 10..64; "
        "'abcd' has length 4", "/local}", P_ENGINE)
    for good in ("8000000903001122334455",
                 "800000090300aabbccddeeff"):
        add("snmp_engine_local_pattern",
            f"engineID with local {good}",
            _engine_state(good), "valid", None, "/local}", P_ENGINE)
    # community view length
    add("snmp_community_view_length",
        f"community {COMM_CORE} with empty view",
        _comm1({"name": COMM_CORE, "view": ""}), "invalid",
        "snmp-server community-config view length must be "
        "1..214; the empty string has length 0",
        "/view}", P_COMM_VIEW)
    add("snmp_community_view_length",
        f"community {COMM_EDGE} with a 215-character view",
        _comm1({"name": COMM_EDGE, "view": "v" * 215}), "invalid",
        "snmp-server community-config view length must be "
        "1..214; the value has length 215",
        "/view}", P_COMM_VIEW)
    for comm, good in ((COMM_CORE, "VIEW-A"), (COMM_EDGE, "VIEW-B")):
        add("snmp_community_view_length",
            f"community {comm} with view {good}",
            _comm1({"name": comm, "view": good}), "valid", None,
            "/view}", P_COMM_VIEW)
    # community ipv6 length
    add("snmp_community_ipv6_length",
        f"community {COMM_CORE} with empty ipv6",
        _comm1({"name": COMM_CORE, "ipv6": ""}), "invalid",
        "snmp-server community-config ipv6 length must be "
        "1..219; the empty string has length 0",
        "/ipv6}", P_COMM_IPV6)
    add("snmp_community_ipv6_length",
        f"community {COMM_EDGE} with a 220-character ipv6",
        _comm1({"name": COMM_EDGE, "ipv6": "a" * 220}), "invalid",
        "snmp-server community-config ipv6 length must be "
        "1..219; the value has length 220",
        "/ipv6}", P_COMM_IPV6)
    for comm, good in ((COMM_CORE, "ACL6-A"), (COMM_EDGE, "ACL6-B")):
        add("snmp_community_ipv6_length",
            f"community {comm} with ipv6 {good}",
            _comm1({"name": comm, "ipv6": good}), "valid", None,
            "/ipv6}", P_COMM_IPV6)
    # duplicate community-config key
    for extra in ({"permission": "rw"}, {"view": "VIEW-A"}):
        add("snmp_community_dup_key",
            f"two communities both named {COMM_CORE}",
            _comm_state([{"name": COMM_CORE},
                         dict({"name": COMM_CORE}, **extra)]),
            "invalid",
            "snmp-server community-config is a list keyed by "
            f"name; two entries named {COMM_CORE} violate key "
            f"uniqueness", "non-unique-key", P_COMM_NAME)
    add("snmp_community_dup_key",
        f"communities {COMM_CORE} and {COMM_EDGE}",
        _comm_state([{"name": COMM_CORE},
                     {"name": COMM_EDGE, "permission": "rw"}]),
        "valid", None, "non-unique-key", P_COMM_NAME)
    add("snmp_community_dup_key",
        f"communities {COMM_EDGE} and {COMM_CORE}",
        _comm_state([{"name": COMM_EDGE},
                     {"name": COMM_CORE, "view": "VIEW-A"}]),
        "valid", None, "non-unique-key", P_COMM_NAME)
    # duplicate view key (name + mib)
    add("snmp_view_dup_key",
        f"two views both named {VIEW_CORE} for ifMib",
        _view_state([{"name": VIEW_CORE, "mib": "ifMib"},
                     {"name": VIEW_CORE, "mib": "ifMib",
                      "inc-exl": "included"}]), "invalid",
        "snmp-server view is a list keyed by name and mib; "
        f"two entries ({VIEW_CORE}, ifMib) violate key "
        "uniqueness", "non-unique-key", P_VIEW_NAME)
    add("snmp_view_dup_key",
        f"two views both named {VIEW_EDGE} for systemMib",
        _view_state([{"name": VIEW_EDGE, "mib": "systemMib",
                      "inc-exl": "excluded"},
                     {"name": VIEW_EDGE, "mib": "systemMib"}]),
        "invalid",
        "snmp-server view is a list keyed by name and mib; "
        f"two entries ({VIEW_EDGE}, systemMib) violate key "
        "uniqueness", "non-unique-key", P_VIEW_NAME)
    add("snmp_view_dup_key",
        f"views {VIEW_CORE} for ifMib and systemMib",
        _view_state([{"name": VIEW_CORE, "mib": "ifMib"},
                     {"name": VIEW_CORE, "mib": "systemMib",
                      "inc-exl": "excluded"}]), "valid", None,
        "non-unique-key", P_VIEW_NAME)
    add("snmp_view_dup_key",
        f"views {VIEW_CORE} and {VIEW_EDGE} for ifMib",
        _view_state([{"name": VIEW_CORE, "mib": "ifMib"},
                     {"name": VIEW_EDGE, "mib": "ifMib",
                      "inc-exl": "included"}]), "valid", None,
        "non-unique-key", P_VIEW_NAME)
    # duplicate context key (second pair carries a companion
    # packetsize so the two invalid prompts stay distinct)
    add("snmp_context_dup_key",
        f"two contexts both named {CTX_CORE}",
        _ctx_state([{"name": CTX_CORE}, {"name": CTX_CORE}]),
        "invalid",
        "snmp-server context is a list keyed by name; two "
        f"entries named {CTX_CORE} violate key uniqueness",
        "non-unique-key", P_CTX_NAME)
    dup2 = _ctx_state([{"name": CTX_EDGE}, {"name": CTX_EDGE}])
    dup2 = _comp_pkt1500(dup2)
    add("snmp_context_dup_key",
        f"two contexts both named {CTX_EDGE}",
        dup2, "invalid",
        "snmp-server context is a list keyed by name; two "
        f"entries named {CTX_EDGE} violate key uniqueness",
        "non-unique-key", P_CTX_NAME)
    add("snmp_context_dup_key",
        f"contexts {CTX_CORE} and {CTX_EDGE}",
        _ctx_state([{"name": CTX_CORE}, {"name": CTX_EDGE}]),
        "valid", None, "non-unique-key", P_CTX_NAME)
    add("snmp_context_dup_key",
        f"contexts {CTX_EDGE} and {CTX_CORE}",
        _ctx_state([{"name": CTX_EDGE}, {"name": CTX_CORE}]),
        "valid", None, "non-unique-key", P_CTX_NAME)
    # duplicate file-transfer protocol key
    for p1, a1, p2, a2 in (("tftp", "ACL-A", "tftp", "ACL-B"),
                           ("scp", "ACL-A", "scp", "ACL-C")):
        add("snmp_file_transfer_dup_key",
            f"two file-transfer entries both with protocol {p1}",
            _ft_state([{"protocol": p1, "access-group": a1},
                       {"protocol": p2, "access-group": a2}]),
            "invalid",
            "snmp-server file-transfer access-group-with-protocol "
            "is a list keyed by protocol; two entries with "
            f"protocol {p1} violate key uniqueness",
            "non-unique-key", P_FT_PROTO)
    add("snmp_file_transfer_dup_key",
        "file-transfer entries with protocols tftp and scp",
        _ft_state([{"protocol": "tftp", "access-group": "ACL-A"},
                   {"protocol": "scp", "access-group": "ACL-B"}]),
        "valid", None, "non-unique-key", P_FT_PROTO)
    add("snmp_file_transfer_dup_key",
        "file-transfer entries with protocols ftp and rcp",
        _ft_state([{"protocol": "ftp", "access-group": "ACL-A"},
                   {"protocol": "rcp", "access-group": "ACL-B"}]),
        "valid", None, "non-unique-key", P_FT_PROTO)
    return cases


def _special_cases_holdout():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    add("snmp_community_permission_enum",
        "community COMM-HOLDOUT with permission bogus (holdout)",
        _comm1({"name": COMM_HO, "permission": "bogus"}), "invalid",
        "snmp-server community-config permission is an "
        "enumeration {ro, rw}; 'bogus' is not a member",
        "/permission}", P_COMM_PERM)
    add("snmp_community_permission_enum",
        "community COMM-HOLDOUT with permission rw (holdout)",
        _comm1({"name": COMM_HO, "permission": "rw"}), "valid",
        None, "/permission}", P_COMM_PERM)
    add("snmp_community_encryption_enum",
        "community COMM-HOLDOUT with encryption 5 (holdout)",
        _comm1({"name": COMM_HO, "encryption": "5"}), "invalid",
        "snmp-server community-config encryption is an "
        "enumeration {0, 6, 7}; '5' is not a member",
        "/encryption}", P_COMM_ENC)
    add("snmp_community_encryption_enum",
        "community COMM-HOLDOUT with encryption 6 (holdout)",
        _comm1({"name": COMM_HO, "encryption": "6"}), "valid",
        None, "/encryption}", P_COMM_ENC)
    add("snmp_view_inc_exl_enum",
        "view VIEW-HOLDOUT ifMib with inc-exl bogus (holdout)",
        _view_state([{"name": "VIEW-HOLDOUT", "mib": "ifMib",
                      "inc-exl": "bogus"}]), "invalid",
        "snmp-server view inc-exl is an enumeration {excluded, "
        "included}; 'bogus' is not a member",
        "/inc-exl}", P_VIEW_INCE)
    add("snmp_view_inc_exl_enum",
        "view VIEW-HOLDOUT ifMib with inc-exl excluded (holdout)",
        _view_state([{"name": "VIEW-HOLDOUT", "mib": "ifMib",
                      "inc-exl": "excluded"}]), "valid", None,
        "/inc-exl}", P_VIEW_INCE)
    add("snmp_file_transfer_protocol_enum",
        "file-transfer with protocol bogus (holdout)",
        _ft_state([{"protocol": "bogus",
                    "access-group": "ACL-HOLDOUT"}]), "invalid",
        "snmp-server file-transfer protocol is an enumeration "
        "{tftp, rcp, scp, ftp, sftp}; 'bogus' is not a member",
        "/protocol}", P_FT_PROTO)
    add("snmp_file_transfer_protocol_enum",
        "file-transfer with protocol ftp (holdout)",
        _ft_state([{"protocol": "ftp",
                    "access-group": "ACL-HOLDOUT"}]), "valid", None,
        "/protocol}", P_FT_PROTO)
    add("snmp_traps_mibversion_enum",
        "traps atm pvc extension with mibversion 0 (holdout)",
        _traps_state({"atm": {"pvc": {
            "extension": {"mibversion": "0"}}}}), "invalid",
        "snmp-server traps atm pvc extension mibversion is an "
        "enumeration {1, 2}; '0' is not a member",
        "/mibversion}", P_MIBVER)
    mib_valid = _traps_state({"atm": {"pvc": {
        "extension": {"mibversion": "2"}}}})
    mib_valid = _comp_pkt1500(mib_valid)
    add("snmp_traps_mibversion_enum",
        "traps atm pvc extension with mibversion 2 (holdout)",
        mib_valid, "valid", None, "/mibversion}", P_MIBVER)
    add("snmp_engine_local_pattern",
        "engineID with local GGGGGGGGGGGG (holdout)",
        _engine_state("GGGGGGGGGGGG"), "invalid",
        "snmp-server engineID local must match the pattern "
        "[0-9a-fA-F]* (hex digits only); 'GGGGGGGGGGGG' does "
        "not match the pattern", "/local}", P_ENGINE)
    add("snmp_engine_local_pattern",
        "engineID with local 800000090300aabbccdd (holdout)",
        _engine_state("800000090300aabbccdd"), "valid", None,
        "/local}", P_ENGINE)
    add("snmp_community_view_length",
        "community COMM-HOLDOUT with a 216-character view "
        "(holdout)",
        _comm1({"name": COMM_HO, "view": "v" * 216}), "invalid",
        "snmp-server community-config view length must be "
        "1..214; the value has length 216",
        "/view}", P_COMM_VIEW)
    add("snmp_community_view_length",
        "community COMM-HOLDOUT with view VIEW-HOLDOUT (holdout)",
        _comm1({"name": COMM_HO, "view": "VIEW-HOLDOUT"}),
        "valid", None, "/view}", P_COMM_VIEW)
    add("snmp_community_ipv6_length",
        "community COMM-HOLDOUT with a 221-character ipv6 "
        "(holdout)",
        _comm1({"name": COMM_HO, "ipv6": "a" * 221}), "invalid",
        "snmp-server community-config ipv6 length must be "
        "1..219; the value has length 221",
        "/ipv6}", P_COMM_IPV6)
    add("snmp_community_ipv6_length",
        "community COMM-HOLDOUT with ipv6 ACL6-HOLDOUT (holdout)",
        _comm1({"name": COMM_HO, "ipv6": "ACL6-HOLDOUT"}),
        "valid", None, "/ipv6}", P_COMM_IPV6)
    add("snmp_community_dup_key",
        "two communities both named COMM-HOLDOUT (holdout)",
        _comm_state([{"name": COMM_HO},
                     {"name": COMM_HO, "permission": "rw"}]),
        "invalid",
        "snmp-server community-config is a list keyed by name; "
        "two entries named COMM-HOLDOUT violate key uniqueness",
        "non-unique-key", P_COMM_NAME)
    add("snmp_community_dup_key",
        "communities COMM-HOLDOUT and COMM-HOLDOUT-KEEP (holdout)",
        _comm_state([{"name": COMM_HO},
                     {"name": COMM_HO_KEEP, "permission": "rw"}]),
        "valid", None, "non-unique-key", P_COMM_NAME)
    add("snmp_view_dup_key",
        "two views both named VIEW-HOLDOUT for ifMib (holdout)",
        _view_state([{"name": "VIEW-HOLDOUT", "mib": "ifMib"},
                     {"name": "VIEW-HOLDOUT", "mib": "ifMib",
                      "inc-exl": "included"}]), "invalid",
        "snmp-server view is a list keyed by name and mib; two "
        "entries (VIEW-HOLDOUT, ifMib) violate key uniqueness",
        "non-unique-key", P_VIEW_NAME)
    add("snmp_view_dup_key",
        "views VIEW-HOLDOUT for ifMib and systemMib (holdout)",
        _view_state([{"name": "VIEW-HOLDOUT", "mib": "ifMib"},
                     {"name": "VIEW-HOLDOUT", "mib": "systemMib",
                      "inc-exl": "excluded"}]), "valid", None,
        "non-unique-key", P_VIEW_NAME)
    add("snmp_context_dup_key",
        "two contexts both named CTX-HOLDOUT (holdout)",
        _ctx_state([{"name": "CTX-HOLDOUT"},
                    {"name": "CTX-HOLDOUT"}]), "invalid",
        "snmp-server context is a list keyed by name; two "
        "entries named CTX-HOLDOUT violate key uniqueness",
        "non-unique-key", P_CTX_NAME)
    add("snmp_context_dup_key",
        "contexts CTX-HOLDOUT and CTX-CORE (holdout)",
        _ctx_state([{"name": "CTX-HOLDOUT"},
                    {"name": "CTX-CORE"}]), "valid", None,
        "non-unique-key", P_CTX_NAME)
    add("snmp_file_transfer_dup_key",
        "two file-transfer entries both with protocol tftp "
        "(holdout)",
        _ft_state([{"protocol": "tftp",
                    "access-group": "ACL-HOLDOUT"},
                   {"protocol": "tftp",
                    "access-group": "ACL-HOLDOUT-B"}]), "invalid",
        "snmp-server file-transfer access-group-with-protocol "
        "is a list keyed by protocol; two entries with protocol "
        "tftp violate key uniqueness",
        "non-unique-key", P_FT_PROTO)
    add("snmp_file_transfer_dup_key",
        "file-transfer entries with protocols tftp and ftp "
        "(holdout)",
        _ft_state([{"protocol": "tftp",
                    "access-group": "ACL-HOLDOUT"},
                   {"protocol": "ftp",
                    "access-group": "ACL-HOLDOUT"}]), "valid", None,
        "non-unique-key", P_FT_PROTO)
    return cases


def _snmp_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[6], spec[7]
        cases += _range_cases(spec, bad, valid[:2], TRAIN_CTX)
        cases += _range_cases(spec, bad, valid[2:], TRAIN_CTX,
                              companion=True)
    cases += _special_cases_train()
    return cases


def _snmp_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        cases += _range_cases(spec, spec[8], spec[9], HOLDOUT_CTX)
    cases += _special_cases_holdout()
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair30(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v30/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v30/{inst_subdir}/"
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
                 "before_file": (f"instances_v30/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v30/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _snmp_scenarios(variants):
    """(template, variant, sentence, before, after, edits, edited)

    Each variant: dict with keys comm, comm_keep, new_comm,
    view_keep (name, mib), new_view (name, mib), and (old, new)
    pairs pkt, queue, dscp, prec, mgrto, trapto, subcache, fetch,
    atmint, errrate, ospfmax, engine, perm, enc."""
    out = []
    for v, var in enumerate(variants):
        comm, commk = var["comm"], var["comm_keep"]
        comm_e = {P_COMM: {"name": comm}}
        old, new = var["pkt"]
        out.append(("snmp_set_packetsize", v,
                    f"Set the snmp-server packetsize from {old} "
                    f"to {new}. Change nothing else.",
                    _leaf("packetsize", old),
                    _leaf("packetsize", new),
                    [V4._edit(P_PACKETSIZE, "set", P_SNMP, {}, {},
                              old=old, new=new)], P_PACKETSIZE))
        old, new = var["queue"]
        out.append(("snmp_set_queue_length", v,
                    f"Set the snmp-server queue-length from {old} "
                    f"to {new}. Change nothing else.",
                    _leaf("queue-length", old),
                    _leaf("queue-length", new),
                    [V4._edit(P_QUEUE, "set", P_SNMP, {}, {},
                              old=old, new=new)], P_QUEUE))
        old, new = var["dscp"]
        out.append(("snmp_set_ip_dscp", v,
                    f"Set the snmp-server ip dscp from {old} to "
                    f"{new}. Change nothing else.",
                    _ip_state("dscp", old), _ip_state("dscp", new),
                    [V4._edit(P_DSCP, "set", P_IP, {}, {},
                              old=old, new=new)], P_DSCP))
        old, new = var["prec"]
        out.append(("snmp_set_ip_precedence", v,
                    f"Set the snmp-server ip precedence from {old} "
                    f"to {new}. Change nothing else.",
                    _ip_state("precedence", old),
                    _ip_state("precedence", new),
                    [V4._edit(P_PREC, "set", P_IP, {}, {},
                              old=old, new=new)], P_PREC))
        old, new = var["mgrto"]
        out.append(("snmp_set_manager_timeout", v,
                    f"Set the snmp-server manager session-timeout "
                    f"from {old} to {new}. Change nothing else.",
                    _mgr_state(old), _mgr_state(new),
                    [V4._edit(P_MGR_TO, "set", P_MGR, {}, {},
                              old=old, new=new)], P_MGR_TO))
        old, new = var["trapto"]
        out.append(("snmp_set_trap_timeout", v,
                    f"Set the snmp-server trap timeout from {old} "
                    f"to {new}. Change nothing else.",
                    _trapto_state(old), _trapto_state(new),
                    [V4._edit(P_TRAP_TO, "set", P_TRAP, {}, {},
                              old=old, new=new)], P_TRAP_TO))
        old, new = var["subcache"]
        out.append(("snmp_set_subagent_cache_timeout", v,
                    f"Set the snmp-server subagent cache timeout "
                    f"from {old} to {new}. Change nothing else.",
                    _sub_state("cache", "timeout", old),
                    _sub_state("cache", "timeout", new),
                    [V4._edit(P_SUB_CACHE_TO, "set", P_SUB_CACHE,
                              {}, {}, old=old, new=new)],
                    P_SUB_CACHE_TO))
        old, new = var["fetch"]
        out.append(("snmp_set_subagent_fetch_count", v,
                    f"Set the snmp-server subagent fetch count "
                    f"from {old} to {new}. Change nothing else.",
                    _sub_state("fetch", "count", old),
                    _sub_state("fetch", "count", new),
                    [V4._edit(P_SUB_FETCH, "set", P_SUB_FETCHC, {}, {},
                              old=old, new=new)], P_SUB_FETCH))
        old, new = var["atmint"]
        out.append(("snmp_set_traps_atm_interval", v,
                    f"Set the snmp-server traps atm pvc interval "
                    f"from {old} to {new}. Change nothing else.",
                    _traps_state({"atm": {"pvc": {"interval": old}}}),
                    _traps_state({"atm": {"pvc": {"interval": new}}}),
                    [V4._edit(P_ATM_INTERVAL, "set", P_ATM_PVC, {}, {},
                              old=old, new=new)], P_ATM_INTERVAL))
        old, new = var["errrate"]
        out.append(("snmp_set_traps_errdisable_rate", v,
                    f"Set the snmp-server traps errdisable "
                    f"notification-rate from {old} to {new}. "
                    f"Change nothing else.",
                    _traps_state({"errdisable": {
                        "notification-rate": old}}),
                    _traps_state({"errdisable": {
                        "notification-rate": new}}),
                    [V4._edit(P_ERR_RATE, "set", P_ERR, {}, {},
                              old=old, new=new)], P_ERR_RATE))
        old, new = var["ospfmax"]
        out.append(("snmp_set_traps_ospf_max", v,
                    f"Set the snmp-server traps ospf-config "
                    f"rate-limit max-traps from {old} to {new}. "
                    f"Change nothing else.",
                    _ospf_state("max-traps", old),
                    _ospf_state("max-traps", new),
                    [V4._edit(P_OSPF_MAX, "set", P_OSPF_RL, {}, {},
                              old=old, new=new)], P_OSPF_MAX))
        old, new = var["engine"]
        out.append(("snmp_set_engine_local", v,
                    f"Set the snmp-server engineID local from "
                    f"{old} to {new}. Change nothing else.",
                    _engine_state(old), _engine_state(new),
                    [V4._edit(P_ENGINE, "set", P_ENGINEID, {}, {},
                              old=old, new=new)], P_ENGINE))
        old, new = var["perm"]
        out.append(("snmp_set_community_permission", v,
                    f"Set the permission of snmp-server community "
                    f"{comm} from {old} to {new}. Change nothing "
                    f"else.",
                    _comm1({"name": comm, "permission": old}),
                    _comm1({"name": comm, "permission": new}),
                    [V4._edit(P_COMM_PERM, "set", P_COMM,
                              {"name": comm}, comm_e,
                              old=old, new=new)], P_COMM_PERM))
        old, new = var["enc"]
        out.append(("snmp_set_community_encryption", v,
                    f"Set the encryption of snmp-server community "
                    f"{comm} from {old} to {new}. Change nothing "
                    f"else.",
                    _comm1({"name": comm, "encryption": old}),
                    _comm1({"name": comm, "encryption": new}),
                    [V4._edit(P_COMM_ENC, "set", P_COMM,
                              {"name": comm}, comm_e,
                              old=old, new=new)], P_COMM_ENC))
        # add community (pre-existing entry in-state)
        ncomm = var["new_comm"]
        new_entry = {"name": ncomm, "permission": "rw"}
        out.append(("snmp_add_community", v,
                    f"Add the snmp-server community {ncomm} with "
                    f"permission rw. Change nothing else.",
                    _comm_state([{"name": commk}]),
                    _comm_state([{"name": commk}, new_entry]),
                    [V4._edit(P_COMM, "add_entry", P_COMM,
                              {"name": ncomm},
                              {P_COMM: {"name": ncomm}},
                              new=new_entry)], P_COMM_PERM))
        # remove community (removed entry carries the variant's
        # permission so prompts stay distinct across variants)
        rm_entry = {"name": comm, "permission": var["perm"][0]}
        out.append(("snmp_remove_community", v,
                    f"Remove the snmp-server community {comm}. "
                    f"Change nothing else.",
                    _comm_state([{"name": commk}, rm_entry]),
                    _comm_state([{"name": commk}]),
                    [V4._edit(P_COMM, "remove_entry", P_COMM,
                              {"name": comm},
                              {P_COMM: {"name": comm}},
                              old=rm_entry)], P_COMM_PERM))
        # add view (pre-existing entry in-state)
        vk_name, vk_mib = var["view_keep"]
        nv_name, nv_mib = var["new_view"]
        new_ventry = {"name": nv_name, "mib": nv_mib,
                      "inc-exl": "included"}
        out.append(("snmp_add_view", v,
                    f"Add the snmp-server view {nv_name} for mib "
                    f"{nv_mib} with inc-exl included. Change "
                    f"nothing else.",
                    _view_state([{"name": vk_name, "mib": vk_mib}]),
                    _view_state([{"name": vk_name, "mib": vk_mib},
                                 new_ventry]),
                    [V4._edit(P_VIEW, "add_entry", P_VIEW,
                              {"name": nv_name, "mib": nv_mib},
                              {P_VIEW: {"name": nv_name,
                                        "mib": nv_mib}},
                              new=new_ventry)], P_VIEW_INCE))
    return out


TRAIN_VARIANTS = [
    {"comm": COMM_CORE, "comm_keep": COMM_EDGE,
     "new_comm": "COMM-NEW-A",
     "view_keep": ("VIEW-KEEP-A", "systemMib"),
     "new_view": ("VIEW-NEW-A", "ifMib"),
     "pkt": (1000, 5000), "queue": (100, 2500),
     "dscp": (46, 10), "prec": (5, 3),
     "mgrto": (300, 3600), "trapto": (30, 300),
     "subcache": (30, 60), "fetch": (25, 50),
     "atmint": (60, 300), "errrate": (100, 1000),
     "ospfmax": (10, 100),
     "engine": ("8000000903001122334455",
                "800000090300aabbccddeeff"),
     "perm": ("ro", "rw"), "enc": ("0", "7")},
    {"comm": COMM_EDGE, "comm_keep": COMM_CORE,
     "new_comm": "COMM-NEW-B",
     "view_keep": ("VIEW-KEEP-B", "systemMib"),
     "new_view": ("VIEW-NEW-B", "ifMib"),
     "pkt": (5000, 484), "queue": (2500, 1),
     "dscp": (10, 63), "prec": (3, 0),
     "mgrto": (3600, 10), "trapto": (300, 1),
     "subcache": (60, 0), "fetch": (50, 1),
     "atmint": (300, 1), "errrate": (1000, 0),
     "ospfmax": (100, 0),
     "engine": ("800000090300aabbccddeeff",
                "8000000903001122334455"),
     "perm": ("rw", "ro"), "enc": ("7", "6")},
    {"comm": COMM_CORE, "comm_keep": COMM_EDGE,
     "new_comm": "COMM-NEW-C",
     "view_keep": ("VIEW-KEEP-C", "systemMib"),
     "new_view": ("VIEW-NEW-C", "ifMib"),
     "pkt": (484, 17892), "queue": (1, 5000),
     "dscp": (0, 63), "prec": (0, 7),
     "mgrto": (10, 2147483), "trapto": (1, 1000),
     "subcache": (0, 100), "fetch": (1, 100),
     "atmint": (1, 3600), "errrate": (0, 10000),
     "ospfmax": (0, 300),
     "engine": ("8000000903001111111111",
                "8000000903002222222222"),
     "perm": ("rw", "ro"), "enc": ("6", "0")},
    {"comm": COMM_EDGE, "comm_keep": COMM_CORE,
     "new_comm": "COMM-NEW-D",
     "view_keep": ("VIEW-KEEP-D", "systemMib"),
     "new_view": ("VIEW-NEW-D", "ifMib"),
     "pkt": (17892, 1000), "queue": (5000, 100),
     "dscp": (63, 46), "prec": (7, 5),
     "mgrto": (2147483, 300), "trapto": (1000, 30),
     "subcache": (100, 30), "fetch": (100, 25),
     "atmint": (3600, 60), "errrate": (10000, 100),
     "ospfmax": (300, 10),
     "engine": ("8000000903002222222222",
                "8000000903001111111111"),
     "perm": ("ro", "rw"), "enc": ("0", "6")},
]

HOLDOUT_VARIANTS = [
    {"comm": COMM_HO, "comm_keep": COMM_HO_KEEP,
     "new_comm": "COMM-HOLDOUT-NEW",
     "view_keep": ("VIEW-HOLDOUT-KEEP", "systemMib"),
     "new_view": ("VIEW-HOLDOUT-NEW", "ifMib"),
     "pkt": (4242, 7777), "queue": (4242, 777),
     "dscp": (42, 20), "prec": (6, 2),
     "mgrto": (4242, 8888), "trapto": (42, 142),
     "subcache": (42, 72), "fetch": (42, 72),
     "atmint": (42, 142), "errrate": (4242, 7777),
     "ospfmax": (42, 142),
     "engine": ("800000090300aabbccdd",
                "800000090300ddeeff0011"),
     "perm": ("ro", "rw"), "enc": ("6", "7")},
]


def _apply30(state, edits):
    """Apply-check applier for v30 (generator-side).

    Mirrors V4.apply_edit's transparent-path walk (reusing its
    _child/_select/list-key helpers) with one fix: the final leaf
    of a set/unset may be stored under its qualified member name
    (Cisco-IOS-XE-snmp:packetsize is a top-level augmented leaf);
    V4.apply_edit assigns the raw segment and would create an
    unqualified duplicate key. Here the existing qualified key is
    resolved first. Batch verifiers re-implement this
    independently (verify_v30_common.apply_edits)."""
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
    if not batch_guard("iv_snmp", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _snmp_iv_cases_train():
        rid = f"V30-IV-{len(records) + 1:04d}"
        records.append(_iv_rec30(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv30:{cls}", "iv30",
            "template_instance_v30"))
    kept, drops = V4.validate4(records, "iv30")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_snmp.jsonl"))
    assert_train_clean(kept, "iv_snmp")
    assign_splits(kept, quota=12)
    write_part("iv_snmp", kept)
    return report("iv_snmp", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_snmp", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _snmp_scenarios(TRAIN_VARIANTS):
        sr, te = _srte_pair30(
            f"V30-SR-{len(records) + 1:04d}",
            f"V30-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte30",
            "template_instance_v30", "scen30")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte30",
                               applier=_apply30)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_snmp.jsonl"))
    assert_train_clean(kept, "srte_snmp")
    assign_splits(kept, quota=10)
    write_part("srte_snmp", kept)
    return report("srte_snmp", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v30
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _snmp_iv_cases_holdout():
        rid = f"V30-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec30(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv30:{cls}",
                      "iv30_holdout", "template_instance_v30_holdout")
        r["split"] = "held_out_v30"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv30_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _snmp_scenarios(HOLDOUT_VARIANTS):
        sr, te = _srte_pair30(
            f"V30-HSR-{len(srte_recs) + 1:03d}",
            f"V30-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte30_holdout",
            "template_instance_v30_holdout", "hscen30")
        for r in (sr, te):
            r["split"] = "held_out_v30"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte30_holdout", applier=_apply30)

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
PART_NAMES = ("iv_snmp", "srte_snmp")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v30 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v30]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v30 parts")
    train_add = sorted((r for r in all_v30 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v30 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v30_additions.jsonl", train_add),
                        ("dev_v30_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v30cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 30):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before30.json")
    after = coverage(base_files + [CORPUS / "train_v30_additions.jsonl",
                                   CORPUS / "dev_v30_additions.jsonl"],
                     "after30.json")
    addendum = {
        "corpus": "v30 additions (tranche 28, DEPTH, IV + SR/TE, "
                  "SNMP only; train/dev only; benchmark v1, "
                  "corpora v1-v29 and holdouts v3-v29 frozen, "
                  "untouched; no new combined file — the v3 "
                  "combined train remains the checkpoint)",
        "generator": "gen_corpus_v30.py",
        "plan": "yang-learn/CORPUS_V30_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V30_LOG.md",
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
        "held_out_v30": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v30.jsonl",
            "overlap": "zero prompts shared with any v1-v30 "
                       "train/dev file, holdout-v3..v29 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v30_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v30_raw": before["covered_strict_count"],
            "before_v30_normalized":
                before["covered_strict_normalized"],
            "with_v30_additions_raw": after["covered_strict_count"],
            "with_v30_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v29): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v30_holdout.py, "
                      "verify_v30_iv.py, verify_v30_srte.py); all "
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
            "snmp-server allow/vrf in v30).",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v30: SNMP RS profiles need "
            "new declarative predicate design (plan §3)."]}
    (CORPUS / "manifest_v30_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v30": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_snmp": gen_iv,
           "srte_snmp": gen_srte}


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
