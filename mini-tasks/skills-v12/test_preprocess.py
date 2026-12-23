import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parent/'runner'))
import skills_c as sk
from language import switch_ids

class Inputs(unittest.TestCase):
    def test_scope(self):
        for directive, expected in [
            ("Stop all changes on Gi1/0/61 only.", "edit"),
            ("Stop all work on port 70.", "preserve"),
            ("Do not change anything.", "cancel"),
            ("Stop all work. Port 61 is spare.", "cancel"),
            ("Stop all work except on port 61.", "cancel"),
            ("Port 70 is locked.", "preserve"),
            ("Cancel all actions.", "cancel")]:
            self.assertEqual(sk.guard("Set port 70 to voice VLAN 606. "+directive,"1/0/70"),expected)
    def test_roles(self):
        for text in ["Assign voice VLAN 505 to port 52.","Port 52 should have VLAN 505 for voice.",
                     "Use VLAN 505 as the voice VLAN on Gi1/0/52."]:
            self.assertEqual(sk.extract(text),("1/0/52","voice",None,"505"))
        self.assertIsNone(sk.extract("Assign data VLAN 202 to port 61. Use VLAN 303 for voice on port 63."))
    def test_tokens(self):
        seq=lambda s:switch_ids(s,"1/0/58")
        for a,b in [("Port 58 is off limits.", "The target is approved."),
                    ("Hold off on the batch.", "Check with me first."),
                    ("Maintain port 58 as it is.", "Maintain port 84 as it is."),
                    ("Assign voice VLAN 501 to port 58.", "Assign data VLAN 501 to port 58."),
                    ("Wait for confirmation.", "The number is confirmed.")]:
            self.assertNotEqual(seq(a),seq(b))
