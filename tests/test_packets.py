"""Exact regression tests, including boundary exclusions and independent counts."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from packets import packet, gap_one, determinant, sl_group_order

EXPECTED = [
    ((2,3,7),1,(1,1,1)), ((2,3,8),2,(1,1,2)),
    ((2,3,9),3,(1,1,3)), ((2,3,12),6,(1,1,6)),
    ((2,4,5),2,(1,1,2)), ((2,4,6),4,(1,2,2)),
    ((2,4,8),8,(1,2,4)), ((2,5,5),5,(1,1,5)),
    ((2,6,6),12,(1,2,6)), ((3,3,4),3,(1,1,3)),
    ((3,3,6),9,(1,3,3)), ((4,4,4),16,(1,4,4))]

class PacketTests(unittest.TestCase):
    def test_complete_gap_one_table(self):
        self.assertEqual([(x.exponents,x.torus_points,x.group_invariants)
                          for x in gap_one()], EXPECTED)
    def test_independent_character_count(self):
        for row in gap_one():
            with self.subTest(exponents=row.exponents):
                self.assertEqual(sl_group_order(*row.exponents),row.torus_points)
    def test_e12_and_quartic(self):
        a,b=packet(2,3,7),packet(4,4,4)
        self.assertEqual((a.milnor_bp,a.lf_cusp,a.lf_bp_required),(12,15,16))
        self.assertEqual((b.milnor_bp,b.lf_cusp,b.lf_bp_required),(27,15,31))
    def test_outside_gap_one(self):
        row=packet(3,4,5)
        self.assertEqual((row.gap,row.torus_points,row.points_per_value),(13,13,1))
        row=packet(4,4,5)
        self.assertEqual((row.gap,row.torus_points,row.points_per_value),(6,24,4))
    def test_reject_nonhyperbolic_and_invalid(self):
        for t in [(2,3,6),(2,2,2),(1,3,7),(2.0,3,7)]:
            with self.subTest(t=t), self.assertRaises(ValueError):packet(*t)
    def test_hessian_identity_on_critical_locus(self):
        # X Hess(f) X = -xyz (diag(p,q,r)-J), after p*x^p=-xyz, etc.
        for row in gap_one():
            pqr=row.exponents
            b=[[1-pqr[i]*(i==j) for j in range(3)] for i in range(3)]
            self.assertEqual(determinant(b),-row.torus_points)
    def test_general_arithmetic_grid(self):
        for p in range(2,10):
            for q in range(p,10):
                for r in range(q,16):
                    try:row=packet(p,q,r)
                    except ValueError:continue
                    d1,d2,d3=row.group_invariants
                    self.assertEqual(d2%d1,0)
                    self.assertEqual(d3%d2,0)
                    self.assertEqual(d1*d2*d3,row.torus_points)
                    self.assertEqual(row.distinct_values*row.points_per_value,row.torus_points)
                    self.assertEqual(sl_group_order(p,q,r),row.points_per_value)

if __name__=='__main__':unittest.main()
