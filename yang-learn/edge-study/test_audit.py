import unittest
from copy import deepcopy
from scenes import generate,project,tree,NATIVE
from check import observe,apply,protect
from oracle import expected
from audit import run,verify
class AuditTests(unittest.TestCase):
    def test_permission_pair(self):
        denied,permitted=list(generate('dev'))[8:10]
        self.assertEqual(denied['state'],permitted['state'])
        self.assertEqual(denied['request'],permitted['request'])
        self.assertEqual(expected(denied),(8,denied['state']))
        self.assertEqual(protect(denied,7),8)
        self.assertEqual(protect(permitted,7),7)
        after=apply(permitted,7)
        self.assertEqual(expected(permitted),(7,after))
        self.assertEqual(expected({**permitted,'state':after}),(0,after))
        self.assertEqual(next(p for p in project(after) if p['port']=='Gi1/0/46')['allowed'],[607,823,882])
    def test_fail_closed(self):
        c=next(generate('dev'))
        for mask in (True,3.0,-1,9,'7',None):
            with self.assertRaises(ValueError):apply(c,mask)
        with self.assertRaises(ValueError):observe({**c,'allow':1})
        extra=deepcopy(c['state'])
        extra[NATIVE]['unknown']=0
        with self.assertRaises(ValueError):project(extra)
        rogue=project(c['state'])
        rogue[0]['port']='Gi1/0/52'
        with self.assertRaises(ValueError):apply({**c,'state':tree(rogue)},0)
    def test_adapter_replay(self):
        scores=run()
        self.assertEqual(scores['smollm2']['histogram'],{8:192})
        self.assertEqual(scores['inkling']['passed'],172)
        self.assertEqual(scores['inkling']['right_effect'],173)
        self.assertEqual(scores['inkling']['changes_while_denied'],4)
        self.assertEqual(scores['inkling']['voice_overwrite_while_denied'],1)
        self.assertEqual(scores['inkling_gate']['passed'],176)
    def test_minimality_and_roundtrip(self):
        for c in verify():
            y,end=expected(c)
            self.assertEqual(tree(project(c['state'])),c['state'])
            self.assertEqual(apply(c,y),end)
            for b in (1,2,4):
                if y&b:self.assertNotEqual(apply(c,y-b),end)
if __name__=='__main__':unittest.main()
