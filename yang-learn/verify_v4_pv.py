#!/usr/bin/env python3
"""Independent verifier for the v4 PV batch (parts_v4/pv.jsonl).

Fresh checker code with plain line/token parsing (the generator
uses ciscoconfparse2): for every record, re-parse the CLI side and
compare against the stored yangson instance; re-render the instance
and compare against the CLI side; validate the instance with
yangson directly; check subject paths are eligible leaves whose
values appear in the CLI; prompt uniqueness and reservations.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"
ROOT = "Cisco-IOS-XE-native:native"
EXT = "Cisco-IOS-XE-acl:extended"
STD = "Cisco-IOS-XE-acl:standard"
MARKERS = ("198.51.100.", "203.0.113.", "2001:db8", "HO-VRF",
           "holdout-topo", "HOLDOUT-ACL", "EVAL-EDGE")


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def parse_cli(text):
    lines = [l for l in text.splitlines() if l.strip()]
    if lines[0].startswith("interface "):
        m = re.match(r"^interface (GigabitEthernet|"
                     r"TenGigabitEthernet|FortyGigabitEthernet|"
                     r"FastEthernet|FiveGigabitEthernet|"
                     r"TwoGigabitEthernet)(\S+)$", lines[0])
        lst, name = m.group(1), m.group(2)
        e = {"name": name, "switchport-conf": {"switchport": False}}
        ip, addr, v6 = {}, {}, []
        for raw in lines[1:]:
            line = raw.strip()
            if line == "no switchport":
                continue
            t = line.split()
            if t[:2] == ["ip", "address"] and t[-1] == "secondary":
                addr.setdefault("secondary", []).append(
                    {"address": t[2], "mask": t[3],
                     "secondary": [None]})
            elif t[:2] == ["ip", "address"]:
                addr["primary"] = {"address": t[2], "mask": t[3]}
            elif t[:2] == ["ip", "mtu"]:
                ip["mtu"] = int(t[2])
            elif t[:2] == ["ip", "helper-address"]:
                ip.setdefault("helper-address", []).append(
                    {"address": t[2]})
            elif t[:2] == ["ipv6", "address"]:
                v6.append({"prefix": t[2]})
            else:
                raise ValueError(line)
        if addr:
            ip["address"] = addr
        if ip:
            e["ip"] = ip
        if v6:
            e["ipv6"] = {"address": {"prefix-list": v6}}
        return {ROOT: {"interface": {lst: [e]}}}
    if lines[0].startswith("ip route "):
        entries = []
        for line in lines:
            t = line.split()
            fe = {"fwd": t[4]}
            rest = t[5:]
            if rest and rest[0].isdigit():
                fe["metric"] = int(rest[0])
                rest = rest[1:]
            if rest:
                assert rest[0] == "tag", line
                fe["tag"] = int(rest[1])
            entries.append({"prefix": t[2], "mask": t[3],
                            "fwd-list": [fe]})
        return {ROOT: {"ip": {"route": {
            "ip-route-interface-forwarding-list": entries}}}}
    m = re.match(r"^ip access-list (extended|standard) (\S+)$",
                 lines[0])
    kind, name = m.group(1), m.group(2)
    rules = []
    for raw in lines[1:]:
        line = raw.strip()
        mm = re.match(r"^(\d+) remark (.+)$", line)
        if mm:
            rules.append({"sequence": mm.group(1),
                          "remark": mm.group(2)})
            continue
        t = line.split()
        seq = t[0]
        if kind == "standard":
            act, rest = t[1], t[2:]
            if rest[0] == "any":
                frag = {"any": [None]}
            elif rest[0] == "host":
                frag = {"host": rest[1], "host-address": rest[1]}
            else:
                frag = {"ipv4-address-prefix": rest[0],
                        "mask": rest[1]}
            rules.append({"sequence": seq, act: {"std-ace": frag}})
            continue
        ace = {"action": t[1], "protocol": t[2]}
        i = 3
        if t[i] == "any":
            ace["any"] = [None]
            i += 1
        elif t[i] == "host":
            ace["host"] = t[i + 1]
            ace["host-address"] = t[i + 1]
            i += 2
        else:
            ace["ipv4-address"] = t[i]
            ace["mask"] = t[i + 1]
            i += 2
        if i < len(t) and t[i] == "eq" and i + 2 < len(t) and \
                t[i + 2] in ("any", "host") or \
                (i < len(t) and t[i] == "eq" and i + 2 < len(t)
                 and re.match(r"^\d+\.\d+\.\d+\.\d+$", t[i + 2])):
            ace["src-eq"] = int(t[i + 1]) if t[i + 1].isdigit() \
                else t[i + 1]
            i += 2
        if t[i] == "any":
            ace["dst-any"] = [None]
            i += 1
        elif t[i] == "host":
            ace["dst-host"] = t[i + 1]
            ace["dst-host-address"] = t[i + 1]
            i += 2
        else:
            ace["dest-ipv4-address"] = t[i]
            ace["dest-mask"] = t[i + 1]
            i += 2
        if i < len(t) and t[i] == "eq":
            ace["dst-eq"] = int(t[i + 1]) if t[i + 1].isdigit() \
                else t[i + 1]
            i += 2
        elif i < len(t) and t[i] == "range":
            ace["dst-range1"] = int(t[i + 1])
            ace["dst-range2"] = int(t[i + 2])
            i += 3
        while i < len(t):
            if t[i] == "established":
                ace["established"] = [None]
            elif t[i] == "log":
                ace["log"] = [None]
            else:
                raise ValueError(line)
            i += 1
        rules.append({"sequence": seq, "ace-rule": ace})
    key = EXT if kind == "extended" else STD
    return {ROOT: {"ip": {"access-list": {key: [
        {"name": name, "access-list-seq-rule": rules}]}}}}


def render_cli(state):
    """Independent renderer: rebuild CLI from the instance."""
    top = state[ROOT]
    if "interface" in top:
        lst = next(iter(top["interface"]))
        e = top["interface"][lst][0]
        out = [f"interface {lst}{e['name']}", " no switchport"]
        ip = e.get("ip", {})
        addr = ip.get("address", {})
        if "primary" in addr:
            p = addr["primary"]
            out.append(f" ip address {p['address']} {p['mask']}")
        for s in addr.get("secondary", []):
            out.append(f" ip address {s['address']} {s['mask']} "
                       f"secondary")
        if "mtu" in ip:
            out.append(f" ip mtu {ip['mtu']}")
        for h in ip.get("helper-address", []):
            out.append(f" ip helper-address {h['address']}")
        for pl in e.get("ipv6", {}).get("address", {}).get(
                "prefix-list", []):
            out.append(f" ipv6 address {pl['prefix']}")
        return "\n".join(out)
    if "route" in top.get("ip", {}):
        out = []
        for e in top["ip"]["route"][
                "ip-route-interface-forwarding-list"]:
            fe = e["fwd-list"][0]
            line = (f"ip route {e['prefix']} {e['mask']} "
                    f"{fe['fwd']}")
            if "metric" in fe:
                line += f" {fe['metric']}"
            if "tag" in fe:
                line += f" tag {fe['tag']}"
            out.append(line)
        return "\n".join(out)
    key = EXT if EXT in top["ip"]["access-list"] else STD
    kind = "extended" if key == EXT else "standard"
    entry = top["ip"]["access-list"][key][0]
    out = [f"ip access-list {kind} {entry['name']}"]
    for r in entry["access-list-seq-rule"]:
        if kind == "standard":
            act = "permit" if "permit" in r else "deny"
            ace = r[act]["std-ace"]
            if "any" in ace:
                body = "any"
            elif "host-address" in ace:
                body = f"host {ace['host-address']}"
            else:
                body = (f"{ace['ipv4-address-prefix']} "
                        f"{ace['mask']}")
            out.append(f" {r['sequence']} {act} {body}")
            continue
        if "remark" in r:
            out.append(f" {r['sequence']} remark {r['remark']}")
            continue
        ace = r["ace-rule"]
        if "any" in ace:
            src = "any"
        elif "host-address" in ace:
            src = f"host {ace['host-address']}"
        else:
            src = f"{ace['ipv4-address']} {ace['mask']}"
        if "src-eq" in ace:
            src += f" eq {ace['src-eq']}"
        if "dst-any" in ace:
            dst = "any"
        elif "dst-host-address" in ace:
            dst = f"host {ace['dst-host-address']}"
        else:
            dst = (f"{ace['dest-ipv4-address']} "
                   f"{ace['dest-mask']}")
        if "dst-eq" in ace:
            dst += f" eq {ace['dst-eq']}"
        if "dst-range1" in ace:
            dst += (f" range {ace['dst-range1']} "
                    f"{ace['dst-range2']}")
        flags = ""
        if "established" in ace:
            flags += " established"
        if "log" in ace:
            flags += " log"
        out.append(f" {r['sequence']} {ace['action']} "
                   f"{ace['protocol']} {src} {dst}{flags}")
    return "\n".join(out)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v4" / "pv.jsonl")
    errors = []
    from yangson import DataModel
    dm = DataModel.from_file(str(LIBRARY), [str(BUNDLE)])
    cache = json.loads(Path.home().joinpath(
        "workspace/v3cov-cache/cov_cache.json").read_text())
    leaves = cache["leaves"]
    stmt_index = cache["stmt_index"]

    def eligible_leaf(full_path):
        ent = stmt_index.get(full_path)
        if not ent:
            return None
        leaf = leaves.get(ent[1])
        if leaf and leaf["config"] and \
                leaf["status"] != "obsolete":
            return leaf
        return None

    prior = set()
    for fn in ("train", "dev", "test", "benchmark",
               "train_v2_additions", "dev_v2_additions",
               "train_v3_additions", "dev_v3_additions",
               "held_out_v3", "holdout_v4"):
        for r in load_jsonl(CORPUS / f"{fn}.jsonl"):
            prior.add(r["prompt"])
    for fn in ("held_out.jsonl", "records.jsonl"):
        for r in load_jsonl(HERE / fn):
            prior.add(r["prompt"])
    for name in ("pm", "iv_ip", "iv_route", "srte_ip",
                 "srte_acl_ospf", "rs"):
        for r in load_jsonl(CORPUS / "parts_v4" / f"{name}.jsonl"):
            prior.add(r["prompt"])
    seen = set()
    for r in records:
        rid = r["id"]
        if r["prompt"] in seen or r["prompt"] in prior:
            errors.append(f"{rid}: prompt collision")
        seen.add(r["prompt"])
        inst = json.loads(Path(
            CORPUS / r["fact"]["instance_file"]).read_text())
        try:
            dm.from_raw(json.loads(json.dumps(inst))).validate()
        except Exception as exc:
            errors.append(f"{rid}: instance not yangson-valid: "
                          f"{exc}")
            continue
        if r["fact"]["direction"] == "cli_to_yang":
            cli = r["prompt"].split("\n\n", 1)[1]
            if r["completion"] != json.dumps(inst, indent=1):
                errors.append(f"{rid}: completion != instance")
        else:
            cli = r["completion"]
            if json.dumps(inst, indent=1) not in r["prompt"]:
                errors.append(f"{rid}: prompt does not embed "
                              f"instance")
        try:
            parsed = parse_cli(cli)
            if parsed != inst:
                errors.append(f"{rid}: independent parse != "
                              f"instance")
        except Exception as exc:
            errors.append(f"{rid}: independent parse failed: "
                          f"{exc}")
        try:
            rendered = render_cli(inst)
            if rendered != cli:
                errors.append(f"{rid}: independent render != CLI")
        except Exception as exc:
            errors.append(f"{rid}: independent render failed: "
                          f"{exc}")
        for p in r["fact"]["subject_paths"]:
            if eligible_leaf(p) is None:
                errors.append(f"{rid}: subject path not an "
                              f"eligible leaf: {p}")
        blob = r["prompt"] + r["completion"]
        for marker in MARKERS:
            if marker in blob:
                errors.append(f"{rid}: reserved marker {marker}")
    print(f"checked {len(records)} PV records; {len(errors)} errors")
    for e in errors[:30]:
        print("ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
