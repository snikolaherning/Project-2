import json
import unittest
from ai_guard import validate_extraction

class GuardTests(unittest.TestCase):
    def setUp(self):
        self.source='Example issuer warns that competitive pressure may reduce future margins in some markets.'
        self.good={'risk':'Margin pressure from competition', 'quote':self.source, 'source_id':'fixture'}
    def test_matching_quote_passes_for_review(self):
        self.assertEqual(validate_extraction(json.dumps(self.good),self.source,'fixture')['risk'],self.good['risk'])
    def test_fabricated_quote_and_wrong_source_fail(self):
        for update in ({'quote':'A quote that does not occur in the source text.'}, {'source_id':'different'}):
            with self.assertRaises(ValueError):
                validate_extraction(json.dumps(dict(self.good,**update)),self.source,'fixture')
    def test_missing_fields_and_malformed_json_fail(self):
        for value in ('not JSON', '{"risk":"only"}', '[]'):
            with self.assertRaises(ValueError): validate_extraction(value,self.source,'fixture')

if __name__ == '__main__': unittest.main()

class EvidenceGateTests(unittest.TestCase):
    def test_missing_unreviewed_and_unsupported_reason_hold(self):
        from ai_guard import evidence_status
        source='Example issuer warns that competitive pressure may reduce future margins in some markets.'
        raw=json.dumps({'risk':'Margin pressure','quote':source,'source_id':'fixture'})
        for args in [('',source,'fixture','not material / resolved','long enough rationale here'),(raw,source,'fixture','unreviewed','long enough rationale here'),(raw,source,'fixture','not material / resolved','short')]:
            self.assertTrue(evidence_status(*args).startswith('HOLD'))
        self.assertTrue(evidence_status(raw,source,'fixture','material unresolved','long enough rationale here').startswith('HOLD'))
        self.assertTrue(evidence_status(raw,source,'fixture','not material / resolved','Reviewed full filing, risk sufficiently addressed.').startswith('AI EVIDENCE REVIEWED'))
    def test_wrong_quote_cannot_clear_gate(self):
        from ai_guard import evidence_status
        raw=json.dumps({'risk':'risk','quote':'This invented quote is long enough but not in source','source_id':'fixture'})
        self.assertTrue(evidence_status(raw,'A different and sufficiently long source passage','fixture','not material / resolved','Reviewed original source and found no issue.').startswith('HOLD'))
