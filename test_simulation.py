import unittest
from corporate import model
from simulation import simulate, case_overrides

class SimulationTests(unittest.TestCase):
    def test_endpoints_match_named_scenarios(self):
        d=model.load()
        for factor, case in [(-1,'downside'),(0,'base'),(1,'upside')]:
            a=model.run(d,override=case_overrides(d,factor,.11))[2]['per_share']
            b=model.run(d,case,override={'wacc':.11})[2]['per_share']
            self.assertAlmostEqual(a,b,places=8)
    def test_reproducible_and_count_conservation(self):
        a=simulate(20,42); b=simulate(20,42)
        self.assertEqual(a,b)
        self.assertEqual(a['n'],sum(a[k] for k in ('undervalued_count','near_count','overvalued_count','invalid_count')))
    def test_invalid_inputs(self):
        for n in (0,10001):
            with self.assertRaises(ValueError): simulate(n)
        with self.assertRaises(ValueError): simulate(10,tolerance=0)

class ConfigurableScenarioTests(unittest.TestCase):
    def test_bounds_and_seed_are_preserved(self):
        r=simulate(12,42,factor_min=-.5,factor_max=.3,wacc_min=.08,wacc_max=.12)
        self.assertEqual((r['n'],r['seed'],r['factor_min'],r['factor_max'],r['wacc_min'],r['wacc_max']),(12,42,-.5,.3,.08,.12))
        self.assertEqual(r,simulate(12,42,factor_min=-.5,factor_max=.3,wacc_min=.08,wacc_max=.12))
    def test_inverted_bounds_rejected(self):
        with self.assertRaises(ValueError): simulate(10,factor_min=.8,factor_max=-.8)
        with self.assertRaises(ValueError): simulate(10,wacc_min=.15,wacc_max=.09)
