#!/usr/bin/env python3
"""Corpus v49 generator — DEPTH tranche 47 (IV + SR/TE, policy
new ground).

Plan: yang-learn/CORPUS_V49_PLAN.md. Corpus v1–v48 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v49/*.jsonl, corpus/instances_v49/,
corpus/holdout_v49.jsonl, corpus/train_v49_additions.jsonl,
corpus/dev_v49_additions.jsonl, corpus/manifest_v49_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only; the isg-class classes are NO-GO for the same reason —
Cisco-IOS-XE-isg is absent from the library). Intended labels
yangson disagrees with are DROPPED, never relabeled.
Holdout-v49 reservations (plan §2) are fixed in this file's
constants and the holdout is generated BEFORE train parts.

Builders are generic and chain-driven: each class in CLASSES
carries its pyang schema chain (containers/lists/keys, choice
and case nodes elided in instance JSON exactly as yangson
expects), and states are built by walking the chain — the same
shapes the plan §1 probes arbitrated.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v49"
INST = CORPUS / "instances_v49"
HOLDOUT_FILE = CORPUS / "holdout_v49.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v49

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v49_" not in p.name and p.name != "holdout_v49.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v49":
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
# Plan §2: train names are the v26/v47 TRAIN names; holdout names
# are NEW HOLDOUT49 names — never in any train record.
CM_CORE, CM_EDGE = "CM-CORE", "CM-EDGE"
PM_CORE, PM_EDGE = "PM-CORE", "PM-EDGE"
CM_HO, PM_HO = "CM-HOLDOUT49", "PM-HOLDOUT49"
HOLDOUT_MARKERS = ("HOLDOUT49",)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ class table
CLASSES = json.loads(r'''[{"cls": "policy49_class_map_match_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_source_list_source", "transp": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source", "full": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source", "rel": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_source_list_vendor_str_name", "transp": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "full": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "rel": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_version_list_vendor_str_name", "transp": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "full": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "rel": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-version-list[vendor-str-name version]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_version_source_list_source", "transp": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source", "full": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source", "rel": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_version_source_list_vendor_name", "transp": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "full": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "rel": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:vendor-name"], "kind": "leaf", "noun": "class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-name", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_cisco_phone_conf_cisco_phone_version_conf_version_version_name_source_list_source", "transp": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source", "full": "/native/policy/class-map/match/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source", "rel": "class-map/match/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:version-conf", "container:version", "list:version-name-source-list[version-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_h323_conf_h323_vendor_conf_vendor_vendor_name_source_list_source", "transp": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source", "full": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source", "rel": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_h323_conf_h323_vendor_conf_vendor_vendor_name_source_list_vendor_str_name", "transp": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "full": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "rel": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_h323_conf_h323_vendor_conf_vendor_vendor_name_version_list_vendor_str_name", "transp": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "full": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "rel": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-version-list[vendor-str-name version]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_h323_conf_h323_vendor_conf_vendor_vendor_name_version_source_list_source", "transp": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source", "full": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source", "rel": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_h323_conf_h323_vendor_conf_vendor_vendor_name_version_source_list_vendor_name", "transp": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "full": "/native/policy/class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "rel": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:vendor-name"], "kind": "leaf", "noun": "class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-name", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_h323_conf_h323_version_conf_version_version_name_source_list_source", "transp": "/native/policy/class-map/match/application/h323-conf/h323/version-conf/version/version-name-source-list/source", "full": "/native/policy/class-map/match/application/h323-conf/h323/version-conf/version/version-name-source-list/source", "rel": "class-map/match/application/h323-conf/h323/version-conf/version/version-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:h323-conf", "container:h323", "container:version-conf", "container:version", "list:version-name-source-list[version-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/h323-conf/h323/version-conf/version/version-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_source_list_source", "transp": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source", "full": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source", "rel": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_source_list_vendor_str_name", "transp": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "full": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "rel": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_version_list_vendor_str_name", "transp": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "full": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "rel": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-version-list[vendor-str-name version]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_version_source_list_source", "transp": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source", "full": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source", "rel": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_version_source_list_vendor_name", "transp": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "full": "/native/policy/class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "rel": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:vendor-name"], "kind": "leaf", "noun": "class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-name", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_rtsp_conf_rtsp_version_conf_version_version_name_source_list_source", "transp": "/native/policy/class-map/match/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source", "full": "/native/policy/class-map/match/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source", "rel": "class-map/match/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:rtsp-conf", "container:rtsp", "container:version-conf", "container:version", "list:version-name-source-list[version-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_sip_conf_sip_vendor_conf_vendor_vendor_name_source_list_source", "transp": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source", "full": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source", "rel": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_sip_conf_sip_vendor_conf_vendor_vendor_name_source_list_vendor_str_name", "transp": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "full": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "rel": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_sip_conf_sip_vendor_conf_vendor_vendor_name_version_list_vendor_str_name", "transp": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "full": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "rel": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-version-list[vendor-str-name version]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_sip_conf_sip_vendor_conf_vendor_vendor_name_version_source_list_source", "transp": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source", "full": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source", "rel": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_application_sip_conf_sip_vendor_conf_vendor_vendor_name_version_source_list_vendor_name", "transp": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "full": "/native/policy/class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "rel": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:vendor-name"], "kind": "leaf", "noun": "class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-name", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_application_sip_conf_sip_version_conf_version_version_name_source_list_source", "transp": "/native/policy/class-map/match/application/sip-conf/sip/version-conf/version/version-name-source-list/source", "full": "/native/policy/class-map/match/application/sip-conf/sip/version-conf/version/version-name-source-list/source", "rel": "class-map/match/application/sip-conf/sip/version-conf/version/version-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:application", "container:sip-conf", "container:sip", "container:version-conf", "container:version", "list:version-name-source-list[version-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/application/sip-conf/sip/version-conf/version/version-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_access_group_index", "transp": "/native/policy/class-map/match/not/access-group/index", "full": "/native/policy/class-map/match/not/access-group/index", "rel": "class-map/match/not/access-group/index", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:access-group", "leaf:index"], "kind": "leaf", "noun": "class-map/match/not/access-group/index", "type_text": "union {uint16 range 1..199, uint16 range 1300..2699} -> union {uint16 range 1..199, uint16 range 1300..2699}", "node": "/index}", "train_bad": [200, 0], "train_valid": [1, 199, 100], "holdout_bad": [201], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 200, "probe_good": 1}, {"cls": "policy49_class_map_match_not_access_group_index_list", "transp": "/native/policy/class-map/match/not/access-group/index_list", "full": "/native/policy/class-map/match/not/access-group/index_list", "rel": "class-map/match/not/access-group/index_list", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:access-group", "leaf-list:index_list"], "kind": "leaf-list", "noun": "class-map/match/not/access-group/index_list", "type_text": "union {uint16 range 1..199, uint16 range 1300..2699} -> union {uint16 range 1..199, uint16 range 1300..2699}", "node": "/index_list", "train_bad": [200, 0], "train_valid": [1, 199, 100], "holdout_bad": [201], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 200, "probe_good": 1}, {"cls": "policy49_class_map_match_not_access_group_input_input_choice_index_index", "transp": "/native/policy/class-map/match/not/access-group/input/index", "full": "/native/policy/class-map/match/not/access-group/input/input-choice/index/index", "rel": "class-map/match/not/access-group/input/input-choice/index/index", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:access-group", "container:input", "choice:input-choice", "case:index", "leaf:index"], "kind": "leaf", "noun": "class-map/match/not/access-group/input/input-choice/index/index", "type_text": "uint32 range 1..2799", "node": "/index}", "train_bad": [2800, 0], "train_valid": [1, 2799, 1400], "holdout_bad": [2801], "holdout_valid": [2], "key_target": false, "choice_form": true, "app": false, "generate": true, "probe_bad": 2800, "probe_good": 1}, {"cls": "policy49_class_map_match_not_access_group_output_input_choice_index_index", "transp": "/native/policy/class-map/match/not/access-group/output/index", "full": "/native/policy/class-map/match/not/access-group/output/input-choice/index/index", "rel": "class-map/match/not/access-group/output/input-choice/index/index", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:access-group", "container:output", "choice:input-choice", "case:index", "leaf:index"], "kind": "leaf", "noun": "class-map/match/not/access-group/output/input-choice/index/index", "type_text": "uint32 range 1..2799", "node": "/index}", "train_bad": [2800, 0], "train_valid": [1, 2799, 1400], "holdout_bad": [2801], "holdout_valid": [2], "key_target": false, "choice_form": true, "app": false, "generate": true, "probe_bad": 2800, "probe_good": 1}, {"cls": "policy49_class_map_match_not_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_source_list_source", "transp": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source", "full": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source", "rel": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_source_list_vendor_str_name", "transp": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "full": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "rel": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_version_list_vendor_str_name", "transp": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "full": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "rel": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-version-list[vendor-str-name version]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_version_source_list_source", "transp": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source", "full": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source", "rel": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_cisco_phone_conf_cisco_phone_vendor_conf_vendor_vendor_name_version_source_list_vendor_name", "transp": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "full": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "rel": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:vendor-name"], "kind": "leaf", "noun": "class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-name", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_cisco_phone_conf_cisco_phone_version_conf_version_version_name_source_list_source", "transp": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source", "full": "/native/policy/class-map/match/not/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source", "rel": "class-map/match/not/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:cisco-phone-conf", "container:cisco-phone", "container:version-conf", "container:version", "list:version-name-source-list[version-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_h323_conf_h323_vendor_conf_vendor_vendor_name_source_list_source", "transp": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source", "full": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source", "rel": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_h323_conf_h323_vendor_conf_vendor_vendor_name_source_list_vendor_str_name", "transp": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "full": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "rel": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_h323_conf_h323_vendor_conf_vendor_vendor_name_version_list_vendor_str_name", "transp": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "full": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "rel": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-version-list[vendor-str-name version]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_h323_conf_h323_vendor_conf_vendor_vendor_name_version_source_list_source", "transp": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source", "full": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source", "rel": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_h323_conf_h323_vendor_conf_vendor_vendor_name_version_source_list_vendor_name", "transp": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "full": "/native/policy/class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "rel": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:h323-conf", "container:h323", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:vendor-name"], "kind": "leaf", "noun": "class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-name", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_h323_conf_h323_version_conf_version_version_name_source_list_source", "transp": "/native/policy/class-map/match/not/application/h323-conf/h323/version-conf/version/version-name-source-list/source", "full": "/native/policy/class-map/match/not/application/h323-conf/h323/version-conf/version/version-name-source-list/source", "rel": "class-map/match/not/application/h323-conf/h323/version-conf/version/version-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:h323-conf", "container:h323", "container:version-conf", "container:version", "list:version-name-source-list[version-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/h323-conf/h323/version-conf/version/version-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_source_list_source", "transp": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source", "full": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source", "rel": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_source_list_vendor_str_name", "transp": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "full": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "rel": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_version_list_vendor_str_name", "transp": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "full": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "rel": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-version-list[vendor-str-name version]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_version_source_list_source", "transp": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source", "full": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source", "rel": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_rtsp_conf_rtsp_vendor_conf_vendor_vendor_name_version_source_list_vendor_name", "transp": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "full": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "rel": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:rtsp-conf", "container:rtsp", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:vendor-name"], "kind": "leaf", "noun": "class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-name", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_rtsp_conf_rtsp_version_conf_version_version_name_source_list_source", "transp": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source", "full": "/native/policy/class-map/match/not/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source", "rel": "class-map/match/not/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:rtsp-conf", "container:rtsp", "container:version-conf", "container:version", "list:version-name-source-list[version-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_sip_conf_sip_vendor_conf_vendor_vendor_name_source_list_source", "transp": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source", "full": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source", "rel": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_sip_conf_sip_vendor_conf_vendor_vendor_name_source_list_vendor_str_name", "transp": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "full": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "rel": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-source-list[vendor-str-name source]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_sip_conf_sip_vendor_conf_vendor_vendor_name_version_list_vendor_str_name", "transp": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "full": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "rel": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-version-list[vendor-str-name version]", "leaf:vendor-str-name"], "kind": "leaf", "noun": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-str-name}", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_sip_conf_sip_vendor_conf_vendor_vendor_name_version_source_list_source", "transp": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source", "full": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source", "rel": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_application_sip_conf_sip_vendor_conf_vendor_vendor_name_version_source_list_vendor_name", "transp": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "full": "/native/policy/class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "rel": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:sip-conf", "container:sip", "container:vendor-conf", "container:vendor", "list:vendor-name-version-source-list[vendor-name version source]", "leaf:vendor-name"], "kind": "leaf", "noun": "class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name", "type_text": "enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo}", "node": "/vendor-name", "train_bad": ["bogus-value"], "train_valid": ["Axis", "Cisco"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Panasonic"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Axis"}, {"cls": "policy49_class_map_match_not_application_sip_conf_sip_version_conf_version_version_name_source_list_source", "transp": "/native/policy/class-map/match/not/application/sip-conf/sip/version-conf/version/version-name-source-list/source", "full": "/native/policy/class-map/match/not/application/sip-conf/sip/version-conf/version/version-name-source-list/source", "rel": "class-map/match/not/application/sip-conf/sip/version-conf/version/version-name-source-list/source", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:application", "container:sip-conf", "container:sip", "container:version-conf", "container:version", "list:version-name-source-list[version-str-name source]", "leaf:source"], "kind": "leaf", "noun": "class-map/match/not/application/sip-conf/sip/version-conf/version/version-name-source-list/source", "type_text": "enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}", "node": "/source}", "train_bad": ["bogus-value"], "train_valid": ["cli", "cube"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["msp"], "key_target": true, "choice_form": false, "app": true, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "cli"}, {"cls": "policy49_class_map_match_not_cos", "transp": "/native/policy/class-map/match/not/cos", "full": "/native/policy/class-map/match/not/cos", "rel": "class-map/match/not/cos", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "leaf-list:cos"], "kind": "leaf-list", "noun": "class-map/match/not/cos", "type_text": "uint8 range 0..7", "node": "/cos[", "train_bad": [8], "train_valid": [0, 7, 3], "holdout_bad": [9], "holdout_valid": [1], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 8, "probe_good": 0}, {"cls": "policy49_class_map_match_not_current_method_priority_equal", "transp": "/native/policy/class-map/match/not/current-method-priority/equal", "full": "/native/policy/class-map/match/not/current-method-priority/equal", "rel": "class-map/match/not/current-method-priority/equal", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:current-method-priority", "leaf-list:equal"], "kind": "leaf-list", "noun": "class-map/match/not/current-method-priority/equal", "type_text": "uint8 range 1..254", "node": "/equal[", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_class_map_match_not_current_method_priority_greater_than", "transp": "/native/policy/class-map/match/not/current-method-priority/greater-than", "full": "/native/policy/class-map/match/not/current-method-priority/greater-than", "rel": "class-map/match/not/current-method-priority/greater-than", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:current-method-priority", "leaf-list:greater-than"], "kind": "leaf-list", "noun": "class-map/match/not/current-method-priority/greater-than", "type_text": "uint8 range 1..254", "node": "/greater-than[", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_class_map_match_not_current_method_priority_less_than", "transp": "/native/policy/class-map/match/not/current-method-priority/less-than", "full": "/native/policy/class-map/match/not/current-method-priority/less-than", "rel": "class-map/match/not/current-method-priority/less-than", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:current-method-priority", "leaf-list:less-than"], "kind": "leaf-list", "noun": "class-map/match/not/current-method-priority/less-than", "type_text": "uint8 range 1..254", "node": "/less-than[", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_class_map_match_not_destination_address_mac", "transp": "/native/policy/class-map/match/not/destination-address/mac", "full": "/native/policy/class-map/match/not/destination-address/mac", "rel": "class-map/match/not/destination-address/mac", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:destination-address", "leaf-list:mac"], "kind": "leaf-list", "noun": "class-map/match/not/destination-address/mac", "type_text": "yang:mac-address pattern -> string pattern", "node": "/mac[", "train_bad": ["not-a-mac"], "train_valid": ["00:11:22:33:44:55", "aa:bb:cc:dd:ee:ff"], "holdout_bad": ["zz:11:22:33:44:55"], "holdout_valid": ["00:99:22:33:44:55"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "not-a-mac", "probe_good": "00:11:22:33:44:55"}, {"cls": "policy49_class_map_match_not_discard_class", "transp": "/native/policy/class-map/match/not/discard-class", "full": "/native/policy/class-map/match/not/discard-class", "rel": "class-map/match/not/discard-class", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "leaf-list:discard-class"], "kind": "leaf-list", "noun": "class-map/match/not/discard-class", "type_text": "uint8 range 0..7", "node": "/discard-class[", "train_bad": [8], "train_valid": [0, 7, 3], "holdout_bad": [9], "holdout_valid": [1], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 8, "probe_good": 0}, {"cls": "policy49_class_map_match_not_dscp", "transp": "/native/policy/class-map/match/not/dscp", "full": "/native/policy/class-map/match/not/dscp", "rel": "class-map/match/not/dscp", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "leaf-list:dscp"], "kind": "leaf-list", "noun": "class-map/match/not/dscp", "type_text": "union {uint8 range 0..63, enumeration {af11, af12, af13, af21, af22, af23, af31, af32, af33, af41, af42, af43, cs1, cs2, cs3, cs4, cs5, cs6, cs7, default, dscp, ef, precedence}} -> union {uint8 range 0..63, enumeration {af11, af12, af13, af21, af22, af23, af31, af32, af33, af41, af42, af43, cs1, cs2, cs3, cs4, cs5, cs6, cs7, default, dscp, ef, precedence}}", "node": "/dscp", "train_bad": [64], "train_valid": [0, 63, 31, "af11"], "holdout_bad": [65], "holdout_valid": [1], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "af11"}, {"cls": "policy49_class_map_match_not_fr_dlci", "transp": "/native/policy/class-map/match/not/fr-dlci", "full": "/native/policy/class-map/match/not/fr-dlci", "rel": "class-map/match/not/fr-dlci", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "leaf-list:fr-dlci"], "kind": "leaf-list", "noun": "class-map/match/not/fr-dlci", "type_text": "uint16 range 16..1007", "node": "/fr-dlci[", "train_bad": [1008, 15], "train_valid": [16, 1007, 511], "holdout_bad": [1009], "holdout_valid": [17], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 1008, "probe_good": 16}, {"cls": "policy49_class_map_match_not_identity_source_user", "transp": "/native/policy/class-map/match/not/identity/source/user", "full": "/native/policy/class-map/match/not/identity/source/user", "rel": "class-map/match/not/identity/source/user", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:identity", "container:source", "leaf-list:user"], "kind": "leaf-list", "noun": "class-map/match/not/identity/source/user", "type_text": "string length 1..255", "node": "/user[", "train_bad": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"], "train_valid": ["alice", "bob"], "holdout_bad": ["hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh"], "holdout_valid": ["holdout-user"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "probe_good": "alice"}, {"cls": "policy49_class_map_match_not_identity_source_user_group", "transp": "/native/policy/class-map/match/not/identity/source/user-group", "full": "/native/policy/class-map/match/not/identity/source/user-group", "rel": "class-map/match/not/identity/source/user-group", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:identity", "container:source", "leaf-list:user-group"], "kind": "leaf-list", "noun": "class-map/match/not/identity/source/user-group", "type_text": "string length 1..255", "node": "/user-group[", "train_bad": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"], "train_valid": ["alice", "bob"], "holdout_bad": ["hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh"], "holdout_valid": ["holdout-user"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "probe_good": "alice"}, {"cls": "policy49_class_map_match_not_ip_dscp", "transp": "/native/policy/class-map/match/not/ip/dscp", "full": "/native/policy/class-map/match/not/ip/dscp", "rel": "class-map/match/not/ip/dscp", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:ip", "leaf-list:dscp"], "kind": "leaf-list", "noun": "class-map/match/not/ip/dscp", "type_text": "union {uint8 range 0..63, enumeration {af11, af12, af13, af21, af22, af23, af31, af32, af33, af41, af42, af43, cs1, cs2, cs3, cs4, cs5, cs6, cs7, default, dscp, ef, precedence}} -> union {uint8 range 0..63, enumeration {af11, af12, af13, af21, af22, af23, af31, af32, af33, af41, af42, af43, cs1, cs2, cs3, cs4, cs5, cs6, cs7, default, dscp, ef, precedence}}", "node": "/dscp", "train_bad": [64], "train_valid": [0, 63, 31, "af11"], "holdout_bad": [65], "holdout_valid": [1], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "af11"}, {"cls": "policy49_class_map_match_not_ip_precedence", "transp": "/native/policy/class-map/match/not/ip/precedence", "full": "/native/policy/class-map/match/not/ip/precedence", "rel": "class-map/match/not/ip/precedence", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:ip", "leaf-list:precedence"], "kind": "leaf-list", "noun": "class-map/match/not/ip/precedence", "type_text": "union {uint8 range 0..7, enumeration {critical, flash, flash-override, immediate, internet, network, priority, routine}} -> union {uint8 range 0..7, enumeration {critical, flash, flash-override, immediate, internet, network, priority, routine}}", "node": "/precedence", "train_bad": [8], "train_valid": [0, 7, 3, "critical"], "holdout_bad": [9], "holdout_valid": [1], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "critical"}, {"cls": "policy49_class_map_match_not_ip_rtp_port1", "transp": "/native/policy/class-map/match/not/ip/rtp/port1", "full": "/native/policy/class-map/match/not/ip/rtp/port1", "rel": "class-map/match/not/ip/rtp/port1", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:ip", "list:rtp[port1 port2]", "leaf:port1"], "kind": "leaf", "noun": "class-map/match/not/ip/rtp/port1", "type_text": "uint16 range 2000..65535", "node": "/port1}", "train_bad": [65536, 1999], "train_valid": [2000, 65535, 33767], "holdout_bad": [65537], "holdout_valid": [2001], "key_target": true, "choice_form": false, "app": false, "generate": true, "probe_bad": 65536, "probe_good": 2000}, {"cls": "policy49_class_map_match_not_ip_rtp_port2", "transp": "/native/policy/class-map/match/not/ip/rtp/port2", "full": "/native/policy/class-map/match/not/ip/rtp/port2", "rel": "class-map/match/not/ip/rtp/port2", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:ip", "list:rtp[port1 port2]", "leaf:port2"], "kind": "leaf", "noun": "class-map/match/not/ip/rtp/port2", "type_text": "uint16 range 0..16383", "node": "/port2}", "train_bad": [16384], "train_valid": [0, 16383, 8191], "holdout_bad": [16385], "holdout_valid": [1], "key_target": true, "choice_form": false, "app": false, "generate": true, "probe_bad": 16384, "probe_good": 0}, {"cls": "policy49_class_map_match_not_mpls_experimental_topmost", "transp": "/native/policy/class-map/match/not/mpls/experimental/topmost", "full": "/native/policy/class-map/match/not/mpls/experimental/topmost", "rel": "class-map/match/not/mpls/experimental/topmost", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:mpls", "container:experimental", "leaf-list:topmost"], "kind": "leaf-list", "noun": "class-map/match/not/mpls/experimental/topmost", "type_text": "uint8 range 0..7", "node": "/topmost[", "train_bad": [8], "train_valid": [0, 7, 3], "holdout_bad": [9], "holdout_valid": [1], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 8, "probe_good": 0}, {"cls": "policy49_class_map_match_not_packet_tag_packet_tag_pak_mask", "transp": "/native/policy/class-map/match/not/packet-tag/packet-tag/pak-mask", "full": "/native/policy/class-map/match/not/packet-tag/packet-tag/pak-mask", "rel": "class-map/match/not/packet-tag/packet-tag/pak-mask", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:packet-tag", "list:packet-tag[pak-type pak-value pak-mask]", "leaf:pak-mask"], "kind": "leaf", "noun": "class-map/match/not/packet-tag/packet-tag/pak-mask", "type_text": "uint32 range 0..65535", "node": "/pak-mask}", "train_bad": [65536], "train_valid": [0, 65535, 32767], "holdout_bad": [65537], "holdout_valid": [1], "key_target": true, "choice_form": false, "app": false, "generate": true, "probe_bad": 65536, "probe_good": 0}, {"cls": "policy49_class_map_match_not_packet_tag_packet_tag_pak_type", "transp": "/native/policy/class-map/match/not/packet-tag/packet-tag/pak-type", "full": "/native/policy/class-map/match/not/packet-tag/packet-tag/pak-type", "rel": "class-map/match/not/packet-tag/packet-tag/pak-type", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:packet-tag", "list:packet-tag[pak-type pak-value pak-mask]", "leaf:pak-type"], "kind": "leaf", "noun": "class-map/match/not/packet-tag/packet-tag/pak-type", "type_text": "uint8 range 1..8", "node": "/pak-type}", "train_bad": [9, 0], "train_valid": [1, 8, 4], "holdout_bad": [10], "holdout_valid": [2], "key_target": true, "choice_form": false, "app": false, "generate": true, "probe_bad": 9, "probe_good": 1}, {"cls": "policy49_class_map_match_not_packet_tag_packet_tag_pak_value", "transp": "/native/policy/class-map/match/not/packet-tag/packet-tag/pak-value", "full": "/native/policy/class-map/match/not/packet-tag/packet-tag/pak-value", "rel": "class-map/match/not/packet-tag/packet-tag/pak-value", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:packet-tag", "list:packet-tag[pak-type pak-value pak-mask]", "leaf:pak-value"], "kind": "leaf", "noun": "class-map/match/not/packet-tag/packet-tag/pak-value", "type_text": "uint32 range 0..65535", "node": "/pak-value}", "train_bad": [65536], "train_valid": [0, 65535, 32767], "holdout_bad": [65537], "holdout_valid": [1], "key_target": true, "choice_form": false, "app": false, "generate": true, "probe_bad": 65536, "probe_good": 0}, {"cls": "policy49_class_map_match_not_packet_length_max", "transp": "/native/policy/class-map/match/not/packet/length/max", "full": "/native/policy/class-map/match/not/packet/length/max", "rel": "class-map/match/not/packet/length/max", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:packet", "container:length", "leaf:max"], "kind": "leaf", "noun": "class-map/match/not/packet/length/max", "type_text": "uint16 range 1..2000", "node": "/max}", "train_bad": [2001, 0], "train_valid": [1, 2000, 1000], "holdout_bad": [2002], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 2001, "probe_good": 1}, {"cls": "policy49_class_map_match_not_packet_length_min", "transp": "/native/policy/class-map/match/not/packet/length/min", "full": "/native/policy/class-map/match/not/packet/length/min", "rel": "class-map/match/not/packet/length/min", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:packet", "container:length", "leaf:min"], "kind": "leaf", "noun": "class-map/match/not/packet/length/min", "type_text": "uint16 range 1..2000", "node": "/min}", "train_bad": [2001, 0], "train_valid": [1, 2000, 1000], "holdout_bad": [2002], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 2001, "probe_good": 1}, {"cls": "policy49_class_map_match_not_precedence", "transp": "/native/policy/class-map/match/not/precedence", "full": "/native/policy/class-map/match/not/precedence", "rel": "class-map/match/not/precedence", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "leaf-list:precedence"], "kind": "leaf-list", "noun": "class-map/match/not/precedence", "type_text": "union {uint8 range 0..7, enumeration {critical, flash, flash-override, immediate, internet, network, priority, routine}} -> union {uint8 range 0..7, enumeration {critical, flash, flash-override, immediate, internet, network, priority, routine}}", "node": "/precedence", "train_bad": [8], "train_valid": [0, 7, 3, "critical"], "holdout_bad": [9], "holdout_valid": [1], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "critical"}, {"cls": "policy49_class_map_match_not_qos_group", "transp": "/native/policy/class-map/match/not/qos-group", "full": "/native/policy/class-map/match/not/qos-group", "rel": "class-map/match/not/qos-group", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "leaf-list:qos-group"], "kind": "leaf-list", "noun": "class-map/match/not/qos-group", "type_text": "uint16 range 0..99", "node": "/qos-group[", "train_bad": [100], "train_valid": [0, 99, 49], "holdout_bad": [101], "holdout_valid": [1], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 100, "probe_good": 0}, {"cls": "policy49_class_map_match_not_service_efp", "transp": "/native/policy/class-map/match/not/service/efp", "full": "/native/policy/class-map/match/not/service/efp", "rel": "class-map/match/not/service/efp", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "list:service[efp]", "leaf:efp"], "kind": "leaf", "noun": "class-map/match/not/service/efp", "type_text": "uint16 range 1..4000", "node": "/efp}", "train_bad": [4001, 0], "train_valid": [1, 4000, 2000], "holdout_bad": [4002], "holdout_valid": [2], "key_target": true, "choice_form": false, "app": false, "generate": true, "probe_bad": 4001, "probe_good": 1}, {"cls": "policy49_class_map_match_not_source_address_mac", "transp": "/native/policy/class-map/match/not/source-address/mac", "full": "/native/policy/class-map/match/not/source-address/mac", "rel": "class-map/match/not/source-address/mac", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:source-address", "leaf-list:mac"], "kind": "leaf-list", "noun": "class-map/match/not/source-address/mac", "type_text": "yang:mac-address pattern -> string pattern", "node": "/mac[", "train_bad": ["not-a-mac"], "train_valid": ["00:11:22:33:44:55", "aa:bb:cc:dd:ee:ff"], "holdout_bad": ["zz:11:22:33:44:55"], "holdout_valid": ["00:99:22:33:44:55"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "not-a-mac", "probe_good": "00:11:22:33:44:55"}, {"cls": "policy49_class_map_match_not_traffic_class", "transp": "/native/policy/class-map/match/not/traffic-class", "full": "/native/policy/class-map/match/not/traffic-class", "rel": "class-map/match/not/traffic-class", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "leaf-list:traffic-class"], "kind": "leaf-list", "noun": "class-map/match/not/traffic-class", "type_text": "uint8 range 1..7", "node": "/traffic-class[", "train_bad": [8, 0], "train_valid": [1, 7, 4], "holdout_bad": [9], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 8, "probe_good": 1}, {"cls": "policy49_class_map_match_not_vlan_inner", "transp": "/native/policy/class-map/match/not/vlan/inner", "full": "/native/policy/class-map/match/not/vlan/inner", "rel": "class-map/match/not/vlan/inner", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:vlan", "leaf-list:inner"], "kind": "leaf-list", "noun": "class-map/match/not/vlan/inner", "type_text": "union {uint16 range 1..4094, string}", "node": "/inner", "train_bad": [4095, 0], "train_valid": [1, 4094, 2047], "holdout_bad": [4096], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 4095, "probe_good": 1}, {"cls": "policy49_class_map_match_not_vlan_value", "transp": "/native/policy/class-map/match/not/vlan/value", "full": "/native/policy/class-map/match/not/vlan/value", "rel": "class-map/match/not/vlan/value", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:match", "container:not", "container:vlan", "leaf-list:value"], "kind": "leaf-list", "noun": "class-map/match/not/vlan/value", "type_text": "union {uint16 range 1..4094, string}", "node": "/value", "train_bad": [4095, 0], "train_valid": [1, 4094, 2047], "holdout_bad": [4096], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 4095, "probe_good": 1}, {"cls": "policy49_class_map_no_match_authorization_failure", "transp": "/native/policy/class-map/no-match/authorization-failure", "full": "/native/policy/class-map/no-match/authorization-failure", "rel": "class-map/no-match/authorization-failure", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "leaf-list:authorization-failure"], "kind": "leaf-list", "noun": "class-map/no-match/authorization-failure", "type_text": "enumeration {domain-change-failed, linksec-failed, tunnel-return}", "node": "/authorization-failure[", "train_bad": ["bogus-value"], "train_valid": ["domain-change-failed", "linksec-failed"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["tunnel-return"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "domain-change-failed"}, {"cls": "policy49_class_map_no_match_authorizing_method_priority_equal", "transp": "/native/policy/class-map/no-match/authorizing-method-priority/equal", "full": "/native/policy/class-map/no-match/authorizing-method-priority/equal", "rel": "class-map/no-match/authorizing-method-priority/equal", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "container:authorizing-method-priority", "leaf-list:equal"], "kind": "leaf-list", "noun": "class-map/no-match/authorizing-method-priority/equal", "type_text": "uint8 range 1..254", "node": "/equal[", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_class_map_no_match_authorizing_method_priority_greater_than", "transp": "/native/policy/class-map/no-match/authorizing-method-priority/greater-than", "full": "/native/policy/class-map/no-match/authorizing-method-priority/greater-than", "rel": "class-map/no-match/authorizing-method-priority/greater-than", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "container:authorizing-method-priority", "leaf-list:greater-than"], "kind": "leaf-list", "noun": "class-map/no-match/authorizing-method-priority/greater-than", "type_text": "uint8 range 1..254", "node": "/greater-than[", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_class_map_no_match_authorizing_method_priority_less_than", "transp": "/native/policy/class-map/no-match/authorizing-method-priority/less-than", "full": "/native/policy/class-map/no-match/authorizing-method-priority/less-than", "rel": "class-map/no-match/authorizing-method-priority/less-than", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "container:authorizing-method-priority", "leaf-list:less-than"], "kind": "leaf-list", "noun": "class-map/no-match/authorizing-method-priority/less-than", "type_text": "uint8 range 1..254", "node": "/less-than[", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_class_map_no_match_client_type_list", "transp": "/native/policy/class-map/no-match/client-type-list", "full": "/native/policy/class-map/no-match/client-type-list", "rel": "class-map/no-match/client-type-list", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "leaf-list:client-type-list"], "kind": "leaf-list", "noun": "class-map/no-match/client-type-list", "type_text": "enumeration {data, switch, video, voice}", "node": "/client-type-list[", "train_bad": ["bogus-value"], "train_valid": ["data", "switch"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["video"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "data"}, {"cls": "policy49_class_map_no_match_current_method_priority_eq", "transp": "/native/policy/class-map/no-match/current-method-priority/eq", "full": "/native/policy/class-map/no-match/current-method-priority/eq", "rel": "class-map/no-match/current-method-priority/eq", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "container:current-method-priority", "leaf-list:eq"], "kind": "leaf-list", "noun": "class-map/no-match/current-method-priority/eq", "type_text": "uint8 range 1..254", "node": "/eq[", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_class_map_no_match_current_method_priority_gt", "transp": "/native/policy/class-map/no-match/current-method-priority/gt", "full": "/native/policy/class-map/no-match/current-method-priority/gt", "rel": "class-map/no-match/current-method-priority/gt", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "container:current-method-priority", "leaf-list:gt"], "kind": "leaf-list", "noun": "class-map/no-match/current-method-priority/gt", "type_text": "uint8 range 1..254", "node": "/gt[", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_class_map_no_match_current_method_priority_lt", "transp": "/native/policy/class-map/no-match/current-method-priority/lt", "full": "/native/policy/class-map/no-match/current-method-priority/lt", "rel": "class-map/no-match/current-method-priority/lt", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "container:current-method-priority", "leaf-list:lt"], "kind": "leaf-list", "noun": "class-map/no-match/current-method-priority/lt", "type_text": "uint8 range 1..254", "node": "/lt[", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_class_map_no_match_day", "transp": "/native/policy/class-map/no-match/day", "full": "/native/policy/class-map/no-match/day", "rel": "class-map/no-match/day", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "leaf-list:day"], "kind": "leaf-list", "noun": "class-map/no-match/day", "type_text": "enumeration {Daily, Fri, Mon, Sat, Sun, Thurs, Tue, Wed, Weekdays, Weekends}", "node": "/day[", "train_bad": ["bogus-value"], "train_valid": ["Daily", "Fri"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["Mon"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "Daily"}, {"cls": "policy49_class_map_no_match_ip_address_list", "transp": "/native/policy/class-map/no-match/ip-address-list", "full": "/native/policy/class-map/no-match/ip-address-list", "rel": "class-map/no-match/ip-address-list", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "leaf-list:ip-address-list"], "kind": "leaf-list", "noun": "class-map/no-match/ip-address-list", "type_text": "inet:ipv4-address pattern -> string pattern", "node": "/ip-address-list[", "train_bad": ["not-an-ip"], "train_valid": ["10.0.0.1", "192.168.0.1"], "holdout_bad": ["not-an-address"], "holdout_valid": ["172.16.0.1"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "not-an-ip", "probe_good": "10.0.0.1"}, {"cls": "policy49_class_map_no_match_ipv6_address_list", "transp": "/native/policy/class-map/no-match/ipv6-address-list", "full": "/native/policy/class-map/no-match/ipv6-address-list", "rel": "class-map/no-match/ipv6-address-list", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "leaf-list:ipv6-address-list"], "kind": "leaf-list", "noun": "class-map/no-match/ipv6-address-list", "type_text": "inet:ipv6-address pattern -> string pattern", "node": "/ipv6-address-list[", "train_bad": ["not-an-ipv6"], "train_valid": ["2001:db8::1", "fe80::1"], "holdout_bad": ["gggg::1"], "holdout_valid": ["2001:db8::99"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "not-an-ipv6", "probe_good": "2001:db8::1"}, {"cls": "policy49_class_map_no_match_join_time_of_day_end_time", "transp": "/native/policy/class-map/no-match/join-time-of-day/end-time", "full": "/native/policy/class-map/no-match/join-time-of-day/end-time", "rel": "class-map/no-match/join-time-of-day/end-time", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "list:join-time-of-day[start-time end-time]", "leaf:end-time"], "kind": "leaf", "noun": "class-map/no-match/join-time-of-day/end-time", "type_text": "ios-types:hhmm-type pattern -> string pattern", "node": "/end-time}", "train_bad": ["99:99"], "train_valid": ["23:59", "12:00"], "holdout_bad": ["88:88"], "holdout_valid": ["22:45"], "key_target": true, "choice_form": false, "app": false, "generate": true, "probe_bad": "25:00", "probe_good": "12:30"}, {"cls": "policy49_class_map_no_match_join_time_of_day_start_time", "transp": "/native/policy/class-map/no-match/join-time-of-day/start-time", "full": "/native/policy/class-map/no-match/join-time-of-day/start-time", "rel": "class-map/no-match/join-time-of-day/start-time", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "list:join-time-of-day[start-time end-time]", "leaf:start-time"], "kind": "leaf", "noun": "class-map/no-match/join-time-of-day/start-time", "type_text": "ios-types:hhmm-type pattern -> string pattern", "node": "/start-time}", "train_bad": ["25:00"], "train_valid": ["12:30", "00:00"], "holdout_bad": ["99:99"], "holdout_valid": ["06:15"], "key_target": true, "choice_form": false, "app": false, "generate": true, "probe_bad": "25:00", "probe_good": "12:30"}, {"cls": "policy49_class_map_no_match_mac_address_list", "transp": "/native/policy/class-map/no-match/mac-address-list", "full": "/native/policy/class-map/no-match/mac-address-list", "rel": "class-map/no-match/mac-address-list", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "leaf-list:mac-address-list"], "kind": "leaf-list", "noun": "class-map/no-match/mac-address-list", "type_text": "ios-types:cisco-mac-address-type pattern -> string pattern", "node": "/mac-address-list[", "train_bad": ["not-a-mac"], "train_valid": ["0011.2233.4455", "aabb.ccdd.eeff"], "holdout_bad": ["not-a-mac-address"], "holdout_valid": ["0099.2233.4455"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "not-a-mac", "probe_good": "0011.2233.4455"}, {"cls": "policy49_class_map_no_match_oui_list", "transp": "/native/policy/class-map/no-match/oui-list", "full": "/native/policy/class-map/no-match/oui-list", "rel": "class-map/no-match/oui-list", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "leaf-list:oui-list"], "kind": "leaf-list", "noun": "class-map/no-match/oui-list", "type_text": "ios-types:cisco-mac-address-type pattern -> string pattern", "node": "/oui-list[", "train_bad": ["not-a-mac"], "train_valid": ["0011.2233.4455", "aabb.ccdd.eeff"], "holdout_bad": ["not-a-mac-address"], "holdout_valid": ["0099.2233.4455"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "not-a-mac", "probe_good": "0011.2233.4455"}, {"cls": "policy49_class_map_no_match_port_type_list", "transp": "/native/policy/class-map/no-match/port-type-list", "full": "/native/policy/class-map/no-match/port-type-list", "rel": "class-map/no-match/port-type-list", "chain": ["container:native", "container:policy", "list:class-map[name]", "container:no-match", "leaf-list:port-type-list"], "kind": "leaf-list", "noun": "class-map/no-match/port-type-list", "type_text": "enumeration {dot11-port, l2-port, l3-port}", "node": "/port-type-list[", "train_bad": ["bogus-value"], "train_valid": ["dot11-port", "l2-port"], "holdout_bad": ["not-a-real-value"], "holdout_valid": ["l3-port"], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": "bogus-value-xyz", "probe_good": "dot11-port"}, {"cls": "policy49_policy_map_event_class_number_action_number_activate_service_template_config_precedence", "transp": "/native/policy/policy-map/event/class-number/action-number/activate/service-template-config/precedence", "full": "/native/policy/policy-map/event/class-number/action-number/activate/service-template-config/precedence", "rel": "policy-map/event/class-number/action-number/activate/service-template-config/precedence", "chain": ["container:native", "container:policy", "list:policy-map[name]", "list:event[event-type]", "list:class-number[number]", "list:action-number[number]", "container:activate", "container:service-template-config", "leaf:precedence"], "kind": "leaf", "noun": "policy-map/event/class-number/action-number/activate/service-template-config/precedence", "type_text": "uint8 range 1..254", "node": "/precedence}", "train_bad": [255, 0], "train_valid": [1, 254, 127], "holdout_bad": [256], "holdout_valid": [2], "key_target": false, "choice_form": false, "app": false, "generate": true, "probe_bad": 255, "probe_good": 1}, {"cls": "policy49_policy_map_pppoe_service_name", "transp": "/native/policy/policy-map/pppoe/service/name", "full": "/native/policy/policy-map/pppoe/service/name", "rel": "policy-map/pppoe/service/name", "chain": ["container:native", "container:policy", "list:policy-map[name]", "container:pppoe", "list:service[name]", "leaf:name"], "kind": "leaf", "noun": "policy-map/pppoe/service/name", "type_text": "string pattern", "node": "/name}", "train_bad": ["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"], "train_valid": ["svc1", "svc2"], "holdout_bad": ["yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy"], "holdout_valid": ["holdout-svc"], "key_target": true, "choice_form": false, "app": false, "generate": true, "probe_bad": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "probe_good": "svc1"}]''')
CLS_BY_NAME = {c["cls"]: c for c in CLASSES}

CMQ = "Cisco-IOS-XE-policy:class-map"
PMQ = "Cisco-IOS-XE-policy:policy-map"
P_CM = "/native/policy/class-map"
P_PM = "/native/policy/policy-map"

KEY_DUMMY = {
    "name": "DUMMY", "event": "account-logon",
    "event-type": "session-started", "number": 10,
    "vendor-str-name": "Axis", "vendor-name": "Axis",
    "source": "cli", "version": "v1", "version-str-name": "v1",
    "start-time": "12:30", "end-time": "23:59",
    "pak-type": 4, "pak-value": 100, "pak-mask": 255,
    "port1": 2000, "port2": 2001, "action-number": 1,
}


def _parse_chain(chain):
    out = []
    for c in chain:
        m = re.match(r"([\w-]+):([^\[]+)(?:\[(.*)\])?", c)
        out.append((m.group(1), m.group(2),
                    m.group(3).split() if m.group(3) else []))
    return out


def build_state(cls: dict, value, ctx: dict) -> dict:
    """Chain-driven state builder (the plan §1 probe shapes)."""
    chain = _parse_chain(cls["chain"])
    leaf_name = chain[-1][1]
    leaf_val = [value] if cls["kind"] == "leaf-list" else value
    nodes = chain[2:-1]
    top_name = chain[2][1]
    if top_name == "class-map":
        entry = {"name": ctx["cm"], "prematch": "match-all"}
        root = {CMQ: [entry]}
    elif top_name == "policy-map":
        entry = {"name": ctx["pm"]}
        root = {PMQ: [entry]}
    else:
        raise ValueError(top_name)
    cursor = entry
    for kw, name, keys in nodes[1:]:
        if kw in ("choice", "case"):
            continue
        if kw == "container":
            nxt = {}
            cursor[name] = nxt
            cursor = nxt
        elif kw == "list":
            e = {}
            for k in keys:
                e[k] = KEY_DUMMY.get(k, "v1")
                if k == "name":
                    e[k] = ctx["cm"]
            cursor[name] = [e]
            cursor = e
        else:
            raise ValueError(kw)
    cursor[leaf_name] = leaf_val
    return {ROOT: {"policy": root}}


def _companion(state: dict) -> dict:
    pol = state[ROOT]["policy"]
    for q in (CMQ, PMQ):
        if q in pol:
            pol[q][0]["description"] = "round-b companion"
    return state


def _remove_leaf(state: dict, cls: dict) -> dict:
    """After-state for an unset: leaf removed, parents remain."""
    chain = _parse_chain(cls["chain"])
    leaf_name = chain[-1][1]
    nodes = chain[2:-1]
    top_name = chain[2][1]
    q = CMQ if top_name == "class-map" else PMQ
    cursor = state[ROOT]["policy"][q][0]
    for kw, name, keys in nodes[1:]:
        if kw in ("choice", "case"):
            continue
        cursor = cursor[name]
        if isinstance(cursor, list):
            cursor = cursor[0]
    cursor.pop(leaf_name, None)
    return state


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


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


def _iv_rec49(rid, cls, label, state, intended, violated, facts, revs,
              group, inst_subdir, origin) -> dict:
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
                 "expected_node": cls["node"],
                 "constraint_class": cls["cls"],
                 "instance_file": (f"instances_v49/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": cls["transp"]},
        "source": _src_for(cls["transp"], facts, revs),
        "validation": None,
        "_instance": state}


def _fmt(v) -> str:
    return str(v)


def _iv_cases(cls, bad_values, valid_values, ctx, companion=False):
    cases = []
    for bad in bad_values:
        state = build_state(cls, bad, ctx)
        if companion:
            state = _companion(state)
        cases.append((cls, f"policy with {cls['noun']} {_fmt(bad)}",
                      state, "invalid",
                      f"policy {cls['noun']} is {cls['type_text']}; "
                      f"{_fmt(bad)} is outside the constraint"))
    for good in valid_values:
        cases.append((cls, f"policy with {cls['noun']} {_fmt(good)}",
                      build_state(cls, good, ctx), "valid", None))
    return cases


def _iv_cases_train():
    cases = []
    for cls in CLASSES:
        if cls["app"]:
            # one bad + one valid per class (plan §1 sizing)
            cases += _iv_cases(cls, cls["train_bad"][:1],
                               cls["train_valid"][:1],
                               {"cm": CM_CORE, "pm": PM_CORE})
        else:
            cases += _iv_cases(cls, cls["train_bad"],
                               cls["train_valid"][:2],
                               {"cm": CM_CORE, "pm": PM_CORE})
            cases += _iv_cases(cls, cls["train_bad"],
                               cls["train_valid"][2:],
                               {"cm": CM_CORE, "pm": PM_CORE},
                               companion=True)
    return cases


def _iv_cases_holdout():
    cases = []
    for cls in CLASSES:
        if cls["app"] and "/sip-conf/" not in cls["rel"]:
            continue  # holdout app coverage: sip family, both sides
        cases += _iv_cases(cls, cls["holdout_bad"],
                           cls["holdout_valid"],
                           {"cm": CM_HO, "pm": PM_HO})
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair49(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v49/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v49/{inst_subdir}/"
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
                 "before_file": (f"instances_v49/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v49/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _srte_pool(cls) -> list:
    """Five distinct yangson-valid values for SR/TE variants."""
    t = cls["type_text"]
    tl = t.lower()
    if "cisco-mac-address" in tl:
        return ["0011.2233.4455", "aabb.ccdd.eeff", "1122.3344.5566",
                "2233.4455.6677", "0011.2233.4455"]
    if "mac-address" in tl:
        return ["00:11:22:33:44:55", "aa:bb:cc:dd:ee:ff",
                "11:22:33:44:55:66", "22:33:44:55:66:77",
                "00:11:22:33:44:55"]
    if "ipv6" in tl:
        return ["2001:db8::1", "fe80::1", "2001:db8::2", "fe80::2",
                "2001:db8::3"]
    if "ipv4" in tl:
        return ["10.0.0.1", "192.168.0.1", "172.16.0.1", "10.0.0.2",
                "192.168.0.2"]
    if "length" in tl:
        return ["alice", "bob", "carol", "dave", "erin"]
    m = re.search(r"enumeration \{([^}]*)\}", t)
    if m and "range" not in tl:
        vals = [v.strip() for v in m.group(1).split(",")]
        return [vals[i % len(vals)] for i in range(5)]
    m = re.search(r"range (-?\d+)\.\.(\d+)", t)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        cand = [a, b, (a + b) // 2, a + 1, b - 1, a + 2, b - 2]
        out = []
        for v in cand:
            if a <= v <= b and v not in out:
                out.append(v)
        if "enumeration" in tl and len(out) < 5:
            out.append(re.search(r"enumeration \{([^}]*)\}", t)
                       .group(1).split(",")[0].strip())
        return (out * 2)[:5]
    raise ValueError(cls["cls"])


def _cls_by_rel(rel):
    for c in CLASSES:
        if c["rel"] == rel:
            return c
    raise KeyError(rel)


SET_RELS = [
    "class-map/no-match/authorization-failure",
    "class-map/no-match/authorizing-method-priority/greater-than",
    "class-map/no-match/day",
    "class-map/match/not/cos",
    "class-map/match/not/ip/dscp",
    "class-map/match/not/fr-dlci",
    "class-map/match/not/qos-group",
    "class-map/no-match/mac-address-list",
]
ADD_RELS = [
    "class-map/no-match/ipv6-address-list",
    "class-map/match/not/identity/source/user",
    "class-map/match/not/traffic-class",
    "class-map/no-match/port-type-list",
    "class-map/match/not/vlan/value",
]
UNSET_RELS = [
    "class-map/no-match/current-method-priority/eq",
    "class-map/match/not/mpls/experimental/topmost",
    "class-map/match/not/packet/length/min",
    "class-map/match/not/source-address/mac",
]
VARIANT_CTXS = [
    {"cm": CM_CORE, "pm": PM_CORE},
    {"cm": CM_EDGE, "pm": PM_EDGE},
    {"cm": CM_CORE, "pm": PM_CORE},
    {"cm": CM_EDGE, "pm": PM_EDGE},
]


def _wrap(cls, v):
    return [v] if cls["kind"] == "leaf-list" else v


def _scenarios(ctx, set_pairs, add_vals, unset_vals, variant):
    out = []
    for cls, old, new in set_pairs:
        before = build_state(cls, old, ctx)
        after = build_state(cls, new, ctx)
        if variant >= 2:
            before = _companion(before)
            after = _companion(after)
        keys = {P_CM: {"name": ctx["cm"]}}
        out.append((f"pol49_set_{cls['cls'].split('_', 1)[1]}", variant,
                    f"Set the {cls['noun']} from {_fmt(old)} to "
                    f"{_fmt(new)}. Change nothing else.",
                    before, after,
                    [V4._edit(cls["transp"], "set", P_CM,
                              {"name": ctx["cm"]}, keys,
                              old=_wrap(cls, old),
                              new=_wrap(cls, new))], cls["transp"]))
    for cls, new in add_vals:
        before = {ROOT: {"policy": {CMQ: [
            {"name": ctx["cm"], "prematch": "match-all"}]}}}
        after = build_state(cls, new, ctx)
        keys = {P_CM: {"name": ctx["cm"]}}
        out.append((f"pol49_add_{cls['cls'].split('_', 1)[1]}", variant,
                    f"Configure the {cls['noun']} to {_fmt(new)}. "
                    f"Change nothing else.",
                    before, after,
                    [V4._edit(cls["transp"], "set", P_CM,
                              {"name": ctx["cm"]}, keys,
                              new=_wrap(cls, new))], cls["transp"]))
    for cls, old in unset_vals:
        before = build_state(cls, old, ctx)
        after = _remove_leaf(build_state(cls, old, ctx), cls)
        keys = {P_CM: {"name": ctx["cm"]}}
        out.append((f"pol49_unset_{cls['cls'].split('_', 1)[1]}",
                    variant,
                    f"Remove the {cls['noun']} setting (currently "
                    f"{_fmt(old)}) so it returns to its default. "
                    f"Change nothing else.",
                    before, after,
                    [V4._edit(cls["transp"], "unset", P_CM,
                              {"name": ctx["cm"]}, keys,
                              old=_wrap(cls, old))], cls["transp"]))
    return out


def _train_scenarios():
    out = []
    pools = {}
    for rel in SET_RELS + ADD_RELS + UNSET_RELS:
        pools[rel] = _srte_pool(_cls_by_rel(rel))
    for v in range(4):
        pairs = [(_cls_by_rel(rel), pools[rel][v], pools[rel][v + 1])
                 for rel in SET_RELS]
        adds = [(_cls_by_rel(rel), pools[rel][v]) for rel in ADD_RELS]
        unsets = [(_cls_by_rel(rel), pools[rel][v])
                  for rel in UNSET_RELS]
        out += _scenarios(VARIANT_CTXS[v], pairs, adds, unsets, v)
    return out


HO_SCEN = [
    ("set", "class-map/no-match/authorization-failure",
     "tunnel-return", "linksec-failed"),
    ("set", "class-map/match/not/cos", 3, 6),
    ("set", "class-map/no-match/mac-address-list",
     "0099.2233.4455", "0011.2233.4455"),
    ("set", "class-map/no-match/day", "Daily", "Weekdays"),
    ("add", "class-map/match/not/identity/source/user",
     None, "holdout-user"),
    ("add", "class-map/match/not/fr-dlci", None, 500),
    ("unset", "class-map/match/not/qos-group", 42, None),
]


def _holdout_scenarios():
    out = []
    for op, rel, old, new in HO_SCEN:
        cls = _cls_by_rel(rel)
        if op == "set":
            out += _scenarios({"cm": CM_HO, "pm": PM_HO},
                              [(cls, old, new)], [], [], 0)
        elif op == "add":
            out += _scenarios({"cm": CM_HO, "pm": PM_HO},
                              [], [(cls, new)], [], 0)
        else:
            out += _scenarios({"cm": CM_HO, "pm": PM_HO},
                              [], [], [(cls, old)], 0)
    return out


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_policy_new", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated in _iv_cases_train():
        rid = f"V49-IV-{len(records) + 1:04d}"
        records.append(_iv_rec49(
            rid, cls, label, state, intended, violated, facts, revs,
            f"iv49:{cls['cls']}", "iv49", "template_instance_v49"))
    kept, drops = V4.validate4(records, "iv49")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_policy_new.jsonl"))
    assert_train_clean(kept, "iv_policy_new")
    assign_splits(kept, quota=16)
    write_part("iv_policy_new", kept)
    return report("iv_policy_new", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_policy_new", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _train_scenarios():
        sr, te = _srte_pair49(
            f"V49-SR-{len(records) + 1:04d}",
            f"V49-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte49",
            "template_instance_v49", "scen49")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte49",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_policy_new.jsonl"))
    assert_train_clean(kept, "srte_policy_new")
    assign_splits(kept, quota=10)
    write_part("srte_policy_new", kept)
    return report("srte_policy_new", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v49
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated in _iv_cases_holdout():
        rid = f"V49-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec49(rid, cls, label, state, intended, violated,
                      facts, revs, f"hiv49:{cls['cls']}",
                      "iv49_holdout", "template_instance_v49_holdout")
        r["split"] = "held_out_v49"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv49_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _holdout_scenarios():
        sr, te = _srte_pair49(
            f"V49-HSR-{len(srte_recs) + 1:03d}",
            f"V49-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte49_holdout",
            "template_instance_v49_holdout", "hscen49")
        for r in (sr, te):
            r["split"] = "held_out_v49"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte49_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_policy_new", "srte_policy_new")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v49 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v49]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v49 parts")
    train_add = sorted((r for r in all_v49 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v49 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v49_additions.jsonl", train_add),
                        ("dev_v49_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v49cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 49):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before49.json")
    after = coverage(base_files + [CORPUS / "train_v49_additions.jsonl",
                                   CORPUS / "dev_v49_additions.jsonl"],
                     "after49.json")
    addendum = {
        "corpus": "v49 additions (tranche 47, DEPTH, IV + SR/TE, "
                  "policy new ground only; train/dev only; "
                  "benchmark v1, corpora v1-v48 and holdouts "
                  "v3-v48 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v49.py",
        "plan": "yang-learn/CORPUS_V49_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V49_LOG.md",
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
        "held_out_v49": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v49.jsonl",
            "overlap": "zero prompts shared with any v1-v49 "
                       "train/dev file, holdout-v3..v48 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v49_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v49_raw": before["covered_strict_count"],
            "before_v49_normalized":
                before["covered_strict_normalized"],
            "with_v49_additions_raw": after["covered_strict_count"],
            "with_v49_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v48): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v49_holdout.py, "
                      "verify_v49_iv.py, verify_v49_srte.py); all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done. "
            "The same applies to Cisco-IOS-XE-isg: the 9 "
            "isg-class candidates in the v49 probe set were "
            "NO-GO (RawMemberError at /isg-class).",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v49: RS profiles over the "
            "v49 classes are deferred to v50 (plan §5)."]}
    (CORPUS / "manifest_v49_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v49": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_policy_new": gen_iv,
           "srte_policy_new": gen_srte}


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
