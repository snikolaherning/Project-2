import unittest
from unittest.mock import patch
from ai_component import make_chat_prompt, check_chat_answer, call_purdue

class ResearchAssistantTests(unittest.TestCase):
    def test_prompt_keeps_financial_boundary(self):
        text=make_chat_prompt('Who are competitors?','PATH mandate blocked','filing','Example evidence')
        self.assertIn('PATH mandate blocked',text)
        self.assertIn('Do not claim calibrated probability',text)
        self.assertIn('Example evidence',text)
    def test_missing_question_and_empty_response_refused(self):
        with self.assertRaises(ValueError): make_chat_prompt('  ','facts')
        with self.assertRaises(ValueError): check_chat_answer('  ')
    def test_no_key_does_not_call_network(self):
        with patch.dict('os.environ',{},clear=True), patch('ai_component.urlopen') as request:
            with self.assertRaises(ValueError): call_purdue('example','example')
            request.assert_not_called()
