import copy
import json
import unittest
from demonstrator import HERE, closure, decide, evaluate, validate

class DemonstratorTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((HERE/'SCENARIOS.json').read_text())
        self.ref = json.loads((HERE/'REFERENCE-JUDGMENTS.json').read_text())
        self.cases = {c['id']:c for c in self.data['cases']}
    def test_graph_transitive(self):
        self.assertIn('runtime',closure(self.data['nodes'], ['implementation']))
        self.assertEqual(decide(self.data,self.cases['S02'],'graph')['state'],'REVIEW')
    def test_unrelated(self):
        self.assertEqual(decide(self.data,self.cases['S03'],'graph')['state'],'NO_TRIGGER')
    def test_hold_with_review_reason(self):
        r=decide(self.data,self.cases['S11'],'graph')
        self.assertEqual(r['state'],'HOLD'); self.assertTrue(r['review_reasons'])
    def test_missing_provenance(self):
        self.assertEqual(decide(self.data,self.cases['S06'],'graph')['state'],'HOLD')
    def test_unknown_node(self):
        self.assertEqual(decide(self.data,self.cases['S12'],'graph')['state'],'HOLD')
    def test_scope_incomplete(self):
        self.assertEqual(decide(self.data,self.cases['S13'],'graph')['state'],'HOLD')
    def test_cycle_rejected(self):
        self.data['nodes']['runtime']=['implementation']
        with self.assertRaises(ValueError): validate(self.data)
    def test_dangling_edge_rejected(self):
        self.data['nodes']['runtime']=['missing']
        with self.assertRaises(ValueError): validate(self.data)
    def test_invalid_change_rejected(self):
        self.data['cases'][0]['changes'][0]['kind']='secure'
        with self.assertRaises(ValueError): validate(self.data)
    def test_duplicate_change_rejected(self):
        self.data['cases'][0]['changes']*=2
        with self.assertRaises(ValueError): validate(self.data)
    def test_reference_separation_and_immutability(self):
        before=copy.deepcopy(self.data); result=evaluate(self.data,self.ref)
        self.ref['judgments'][0]['expected']='HOLD'; other=evaluate(self.data,self.ref)
        self.assertEqual(result['cases'][0]['decisions'], other['cases'][0]['decisions']); self.assertEqual(before,self.data)
    def test_missing_reference_rejected(self):
        self.ref['judgments'].pop()
        with self.assertRaises(ValueError): evaluate(self.data,self.ref)
    def test_known_failure_preserved(self):
        result=evaluate(self.data,self.ref)['metrics']
        self.assertEqual(result['challenge']['graph']['missed_escalations'],2)
        self.assertEqual(result['nominal']['graph']['exact_matches'],16)
        self.assertEqual(result['all']['graph'], result['all']['flat'])
    def test_deterministic(self):
        self.assertEqual(evaluate(self.data,self.ref),evaluate(self.data,self.ref))

if __name__=='__main__': unittest.main()
