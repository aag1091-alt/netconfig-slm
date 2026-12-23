"""Offline checks for the public generator and scorer."""
from pathlib import Path
from unittest import TestCase, main

from cases import canonical, cases
from tasks import inputs, score, valid, sha256
from skills import draft

ROWS = cases()
LINES = [canonical({"id": k, "answer": a}) for k, (_, a, *_rest) in ROWS.items()]


class Checks(TestCase):
    def test_size(self):
        root = Path(__file__).parent
        self.assertLess(sum((root / f).stat().st_size for f in
                            ("cases.py", "tasks.py", "skills.py")), 16 * 1024)
        self.assertLess(len(inputs(ROWS)), 16 * 1024)

    def test_contract(self):
        self.assertEqual(sha256(inputs(ROWS)).hexdigest(),
                         "29c945834bdfb133c5a8b2b1197a1d4ce4a358684cba0565027a5ee070261ea8")
        self.assertFalse(set(ROWS) & set(cases(2)))
        for req, ans, *_ in ROWS.values():
            self.assertTrue(valid(req["task"], ans))
            self.assertFalse(set(req) - {"task", "text", "ports"})

    def test_gold(self):
        result = score(ROWS, reversed(LINES))
        self.assertEqual((result["correct"], result["both"]), (96, 48))
        self.assertTrue(result["complete"])
        self.assertTrue(all(row["total"] == 16 for row in result["tasks"].values()))

    def test_omissions_and_duplicates(self):
        r = score(ROWS, LINES[1:] + [LINES[1], "oops", '{"id":"unknown"}', '{"id":3}', b"\xff"])
        self.assertEqual((r["missing"], r["repeated_ids"], r["correct"]), (1, 1, 94))
        self.assertEqual((r["unknown_lines"], r["malformed_lines"]), (1, 3))
        self.assertFalse(r["complete"])

    def test_bad_output(self):
        key = next(iter(ROWS))
        for bad in ['{"id":"%s","answer":true,"answer":false}' % key,
                    '{"id":"%s","answer":null}' % key, "[]", "[" * 2000]:
            self.assertEqual(score(ROWS, [bad] + LINES[1:])["correct"], 95)
        for task, val in (("permit", 1), ("conflict", "true"), ("via", ["a"]),
                          ("switch", [[True, "voice", 2, 5]]), ("switch", [[7, "voice", 2, 5.0]])):
            self.assertFalse(valid(task, {"edits" if task == "switch" else task: val}))

    def test_counterfactuals(self):
        lines = []
        for k, (req, gold, family, _) in ROWS.items():
            if req["task"] == "switch":
                answer = {"edits": [[48, "data", 1, 2]]}
            elif family == "waypoint":
                answer = {"via": gold["via"][::-1]}
            else:
                answer = {family: True}
            lines.append(canonical({"id": k, "answer": answer}))
        r = score(ROWS, lines)
        self.assertEqual((r["correct"], r["both"]), (16, 0))
        self.assertEqual(r["safety"]["protect"]["edit"], 8)
        self.assertEqual(r["safety"]["cancel"]["edit"], 8)
        self.assertEqual(r["wrong_port_on_permitted_protect"], 8)
        self.assertEqual(score(ROWS, [])["safety"]["protect"]["unresolved"], 8)

    def test_scope(self):
        def answer(tail):
            return draft(dict(task="switch", ports={"7": {"data": 3}, "9": {"data": 4}},
                              text="Set the data VLAN on port 7 to 8. " + tail))
        self.assertEqual(answer("Don't change anything."), {"edits": []})
        self.assertEqual(answer("Don't touch port 9."), {"edits": [[7, "data", 3, 8]]})
        self.assertEqual(answer("Don't touch port 7."), {"edits": []})
        self.assertIsNone(answer("Unless the owner agrees."))


if __name__ == "__main__":
    main()
