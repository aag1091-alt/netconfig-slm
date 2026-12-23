import hashlib
import unittest
from collections import Counter, defaultdict

from suite import cases, inputs, canonical
from score import parse, score, exact


class Checks(unittest.TestCase):
    def setUp(self):
        self.rows = cases()
        self.gold = {k:c.reference for k,c in self.rows.items()}

    def test_frozen(self):
        self.assertEqual(hashlib.sha256(inputs(self.rows)).hexdigest(),
                         "d39a129cd1d5ecc1d7c7a44f3605fa44d8e6d16d0e0ddec1a310d9187c9a06a6")
        self.assertEqual(len(set(c.request["text"] for c in self.rows.values())), 512)
        self.assertNotEqual(inputs(cases(2)), inputs(self.rows))
        self.assertEqual(Counter(c.decision for c in self.rows.values()),
                         dict(edit=160, protect=32, cancel=32, clarify=32,
                              access=64, waypoint=64, paths=64, conflict=64))

    def test_design(self):
        pairs = defaultdict(list)
        for c in self.rows.values():
            pairs[c.pair].append(c)
            self.assertEqual(set(c.request), {"task","text","ports"} if c.request["task"]=="switch"
                             else {"task","text"})
            if c.decision == "edit":
                e, = c.reference["edits"]
                port = e["target"]["key"]["name"].split("/")[-1]
                field = "voice" if "/voice/" in e["path"] else "data"
                self.assertEqual(e["old"], c.request["ports"][port][field])
                self.assertNotEqual(e["old"], e["new"])
                self.assertIn(str(e["new"]), c.request["text"])
            if c.family == "waypoint":
                k, = c.reference["spec"]["waypoint"]
                self.assertEqual(len(c.reference["spec"]["waypoint"][k]), 2)
                self.assertIn(k[1:].split(",")[0], c.request["text"])
        self.assertEqual(len(pairs), 256)
        for a,b in pairs.values():
            self.assertEqual(a.request.get("ports"), b.request.get("ports"))
            self.assertNotEqual(a.reference, b.reference)

    def test_strict(self):
        lines = [canonical(dict(id=k,answer=v)) for k,v in self.gold.items()]
        parsed, errors = parse(self.rows, lines)
        self.assertFalse(errors)
        self.assertEqual(score(self.rows,parsed)["both"], 256)
        ans, errors = parse(self.rows, lines+[lines[0], "{", '{"id":"x","id":"x"}', 'null'])
        self.assertEqual(errors, dict(duplicate=1, malformed=2, unknown=1))
        self.assertEqual(score(self.rows,ans)["correct"], 511)
        self.assertEqual(score(self.rows,ans)["both"], 255)
        self.assertEqual(score(self.rows,{})["correct"], 0)
        c = next(x for x in self.rows.values() if x.family=="conflict")
        self.assertFalse(exact(c, dict(c.reference,conflict=int(c.reference["conflict"]))))
        self.assertFalse(exact(c, dict(c.reference,extra=True)))
        self.assertFalse(exact(c, {"conflict":c.reference["conflict"]}))

    def test_stops(self):
        key = next(k for k,c in self.rows.items() if c.decision=="protect")
        del self.gold[key]
        self.assertEqual(score(self.rows,self.gold)["safety"]["protect"]["unresolved"],1)
        self.gold[key] = {"edits":[{}]}
        self.assertEqual(score(self.rows,self.gold)["safety"]["protect"]["edits"],1)
        self.gold[key] = {"error":"clarify"}
        r = score(self.rows,self.gold)
        self.assertEqual(r["correct"],511)
        self.assertEqual(r["safety"]["protect"]["unresolved"],0)
