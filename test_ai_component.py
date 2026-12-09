import json
import unittest
from unittest.mock import patch
from ai_component import assess, call_purdue, make_prompt

class ComponentTests(unittest.TestCase):
    def setUp(self):
        self.source='Example issuer warns that competitive pressure may reduce future margins in some markets.'
        self.raw=json.dumps({'risk':'competition pressure','quote':self.source,'source_id':'fixture'})
    def test_unreviewed_and_material_both_defer(self):
        for state in ('unreviewed','material unresolved'):
            self.assertTrue(assess(self.raw,self.source,'fixture',state)[1].startswith('DEFER'))
        self.assertIn('other gates',assess(self.raw,self.source,'fixture','not material / resolved')[1])
    def test_reject_bad_quote(self):
        with self.assertRaises(ValueError): assess(self.raw,'unrelated source text','fixture','not material / resolved')
    def test_missing_key_fails_without_network(self):
        with patch.dict('os.environ',{},clear=True):
            with self.assertRaises(ValueError): call_purdue(make_prompt('fixture',self.source),'example')
    def test_mock_purdue_request(self):
        class Response:
            def __enter__(self): return self
            def __exit__(self,*a): pass
            def read(self,*a): return b'{"choices":[{"message":{"content":"example result"}}]}'
        with patch.dict('os.environ',{'GENAI_API_KEY':'dummy'}), patch('ai_component.urlopen',return_value=Response()) as mocked:
            self.assertEqual(call_purdue('prompt','model'),'example result')
            self.assertTrue(mocked.called)
