import unittest
from corporate import model

class WaccWorkupTests(unittest.TestCase):
    def test_conditional_cost_of_equity(self):
        self.assertAlmostEqual(.0509 + 1.3 * .05, .1159)
    def test_joint_downside_below_base(self):
        data=model.load()
        base=model.run(data,'base',override={'wacc':.1159})[2]['per_share']
        down=model.run(data,'downside',override={'wacc':.1309})[2]['per_share']
        self.assertAlmostEqual(base,4.298828,places=5)
        self.assertAlmostEqual(down,2.523542,places=5)
        self.assertLess(down,base)

if __name__ == '__main__': unittest.main()
