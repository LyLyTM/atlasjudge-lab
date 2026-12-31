import unittest
from fractions import Fraction
import atlasjudge_lab as L

class T(unittest.TestCase):
    def test_inflation_points(self): self.assertEqual(L.inflation()["points"], Fraction(77,10))
    def test_inflation_ratio(self): self.assertEqual(L.inflation()["ratio"], Fraction(177,100))
    def test_circular_share(self): self.assertAlmostEqual(float(L.inflation()["circular_share"]), 0.4350, places=4)
    def test_rounding_band(self):
        b=L.inflation_rounding_band(); self.assertEqual(b["points"],(Fraction(36,5),Fraction(41,5)))
    def test_unconditional(self): self.assertEqual(L.unconditional_gain(Fraction(1,2)), Fraction(5))
    def test_sign_11(self): self.assertAlmostEqual(float(L.sign_test_p(11)), 470/16384, places=10)
    def test_sign_12(self): self.assertAlmostEqual(float(L.sign_test_p(12)), 106/16384, places=10)
    def test_min_positive(self): self.assertEqual(L.min_positive_for_alpha(), 11)
    def test_cluster_ratio(self): self.assertAlmostEqual(L.cluster_se_ratio(), 2.1602, places=4)
    def test_tas(self):
        g=L.tas_gap(); self.assertEqual(g["points"],Fraction(79,100)); self.assertEqual(g["topic_ratio"],Fraction(77,8))
    def test_tas_se(self): self.assertAlmostEqual(L.tas_implied_se_max(),0.2401,places=4)
    def test_tas_sd(self): self.assertAlmostEqual(L.tas_implied_sd_max_topic_unit(),0.6463,places=4)
    def test_cost(self):
        c=L.cost_band(); self.assertEqual(c["width_ratio"],Fraction(213,71))
        self.assertAlmostEqual(float(c["saving_lo"]),0.9859,places=4)
    def test_projection(self):
        p=L.projection_factor(); self.assertEqual(p["vs_max_dataset"],Fraction(50)); self.assertEqual(p["hours_linear"],Fraction(10))
    def test_baseline(self):
        self.assertEqual(L.max_baseline(),Fraction(823,10))
        rows=dict((b,(e,r)) for b,e,r in L.baseline_scenarios())
        self.assertAlmostEqual(float(rows[80][1]),0.885,places=6)
    def test_selection(self): self.assertAlmostEqual(L.selection_bias_factor(),1.71,places=2)

if __name__=="__main__": unittest.main()
