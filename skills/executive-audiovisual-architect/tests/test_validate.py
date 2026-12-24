import copy, json, pathlib, sys, unittest
root=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
from validate import validate, WEIGHTS
class TestManifest(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((root/'templates'/'manifest.json').read_text())
        self.m['checks']['essential_complete']=True
        self.m['scores']={k:5 for k in WEIGHTS}
    def test_weights(self): self.assertEqual(sum(WEIGHTS.values()),100)
    def test_ready(self): self.assertEqual(validate(self.m)['state'],'READY')
    def test_p0(self):
        self.m['scenes'][0]['disclosure']=False
        self.assertEqual(validate(self.m)['state'],'BLOCKED')
    def test_rights(self):
        self.m['scenes'][0]['rights']='pending'
        self.assertEqual(validate(self.m)['state'],'BLOCKED')
    def test_provisional(self):
        self.m['checks']['essential_complete']=False
        self.assertEqual(validate(self.m)['state'],'PROVISIONAL')
    def test_p1(self):
        self.m['checks']['p1']=True
        self.assertEqual(validate(self.m)['state'],'CONDITIONAL')
    def test_captions(self):
        self.m['audio']='voice'
        self.assertEqual(validate(self.m)['state'],'CONDITIONAL')
    def test_timing(self):
        self.m['scenes'][0]['start']=1
        with self.assertRaises(ValueError): validate(self.m)
    def test_invalid_score(self):
        self.m['scores']['sound']=True
        with self.assertRaises(ValueError): validate(self.m)
    def test_duration(self):
        self.m['duration_seconds']=11
        with self.assertRaises(ValueError): validate(self.m)
    def test_classification(self):
        for n,state in [(4,'CONDITIONAL'),(3,'NOT READY'),(2,'REBUILD')]:
            self.m['scores']={k:n for k in WEIGHTS}; self.assertEqual(validate(self.m)['state'],state)
    def test_p0_beats_provisional(self):
        self.m['checks'].update(p0=True,essential_complete=False)
        self.assertEqual(validate(self.m)['state'],'BLOCKED')
    def test_missing_source(self):
        self.m['scenes'][0]['source']=''
        self.assertEqual(validate(self.m)['state'],'CONDITIONAL')
    def test_placement_pending(self):
        self.m['placement']='pending'
        self.assertEqual(validate(self.m)['state'],'PROVISIONAL')
if __name__=='__main__': unittest.main()
