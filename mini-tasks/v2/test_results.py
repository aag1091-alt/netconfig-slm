"""Consistency checks on the public aggregate reports. No model required."""
import csv
from pathlib import Path
import unittest

from suite import cases

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / (name+".csv")).open(encoding="utf8",newline="") as f:
        return list(csv.DictReader(f))


class Results(unittest.TestCase):
    def test_paired_deltas(self):
        systems = {r["system"]:r for r in read("systems")}
        self.assertEqual(len(systems),38)
        families = {c.family for c in cases().values()}
        self.assertEqual(max(int(r["exact"]) for n,r in systems.items() if "/" in n),344)
        for r in systems.values():
            value = int(r["exact"])
            self.assertEqual(value,sum(int(r[f]) for f in families))
            for prefix,name in [("lex","lexical"), ("fixed","deny/edit"), ("rules","rules")]:
                self.assertEqual(value-int(systems[name]["exact"]),
                                 int(r[prefix+"_wins"])-int(r[prefix+"_losses"]))
            self.assertLessEqual(2*int(r["pairs"]),value)
        models = {n for n in systems if n[0].isdigit()}
        self.assertEqual(len(models),8)
        for n in models:
            sub = [r for r in read("families") if r["system"]==n]
            self.assertEqual({r["family"] for r in sub},families)
            for key,total in [("called",368),("sensitive",324),("reachable",492),
                              ("exact",int(systems[n]["exact"])),("pairs",int(systems[n]["pairs"]))]:
                self.assertEqual(sum(int(r[key]) for r in sub),total)
            for r in sub:
                self.assertEqual(r["exact"],systems[n][r["family"]])
            enc = {r["subset"]:r for r in read("encoding") if r["system"]==n}
            self.assertEqual(enc["sensitive-novel"]["requests"],"232")
            self.assertEqual(enc["sensitive"]["exact"],systems[n]["sensitive_correct"])
        for r in read("attention"):
            self.assertEqual(int(r["on"])-int(r["off"]), int(r["wins"])-int(r["losses"]))
            if r["domain"] == "all":
                self.assertEqual(r["on"],systems[r["system"]]["exact"])
        for r in read("agreement"):
            self.assertEqual(int(systems[r["first"]]["exact"])-int(systems[r["second"]]["exact"]),
                             int(r["wins"])-int(r["losses"]))
