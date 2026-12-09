import unittest
from unittest.mock import patch
from bridge import evaluate

class BridgeTests(unittest.TestCase):
    def test_known_arithmetic_and_mandate_block(self):
        with patch('bridge.model.load', return_value={'market': {'PATH': {'price': 10}}, 'metadata': {'valuation_date': 'example'}}), patch('bridge.model.run', return_value=({'wacc': .11}, None, {'per_share': 5})):
            r=evaluate(.04,.01)
        self.assertAlmostEqual(r['sleeve_loss'],.02)
        self.assertEqual(r['risk_gate'],'FAIL')
        self.assertIn('BLOCK',r['mandate_gate'])
        self.assertEqual(r['live_allocation'],0)
    def test_invalid_input_is_refused(self):
        for x in [-.01, .11, float('nan')]:
            with self.assertRaises(ValueError): evaluate(x,.01)
    def test_wacc_sensitivity_and_refusal(self):
        low=evaluate(.02,.01, wacc=.10)
        high=evaluate(.02,.01, wacc=.14)
        self.assertLess(high['value'],low['value'])
        self.assertGreater(high['sleeve_loss'],low['sleeve_loss'])
        with self.assertRaises(ValueError): evaluate(.02,.01,wacc=float('nan'))
        with self.assertRaises(ValueError): evaluate(.02,.01,wacc=.21)

    def test_actual_case_and_frozen_price(self):
        r=evaluate(.02,.01)
        self.assertEqual(r['price'],13.03)
        self.assertEqual(r['as_of'],'2026-10-19')
        self.assertGreater(r['sleeve_loss'],0)
        self.assertIn('BLOCK',r['mandate_gate'])

if __name__ == '__main__': unittest.main()

class FundedStressTests(unittest.TestCase):
    def test_funding_and_known_answer(self):
        from bridge import funded_stress
        r=funded_stress(.02,10,5)
        self.assertAlmostEqual(r['bil'],.83)
        self.assertAlmostEqual(r['total'],1)
        self.assertAlmostEqual(r['total_portfolio_change_if_other_holdings_flat'],-.01)
        self.assertIn('BLOCKS',r['mandate'])
        self.assertEqual(r['live_allocation'],0)
    def test_invalid_price_refused(self):
        from bridge import funded_stress
        with self.assertRaises(ValueError): funded_stress(.02,0,5)
