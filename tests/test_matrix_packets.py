"""Exact checks for Proposition matrix-packet, not a proof of HMS or generation."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from packets import determinant, gap_one


def transpose(a):
    return [list(row) for row in zip(*a)]


def inverse(a):
    n = len(a)
    b = [[Q(x) for x in row] + [Q(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if b[i][j]), None)
        if pivot is None:
            raise ValueError('singular matrix')
        b[j], b[pivot] = b[pivot], b[j]
        v = b[j][j]
        b[j] = [x / v for x in b[j]]
        for i in range(n):
            if i != j:
                v = b[i][j]
                b[i] = [x - v*y for x, y in zip(b[i], b[j])]
    return [row[n:] for row in b]


def data(e):
    n = len(e)
    inv = inverse(e)
    q = [sum(row) for row in inv]
    qt = [sum(row) for row in transpose(inv)]
    delta = 1 - sum(q)
    if delta <= 0 or min(q + qt) <= 0:
        raise ValueError('positive weights and positive gap are required')
    d = lcm(*(x.denominator for x in qt))
    weights = [int(d*x) for x in qt]
    b = [[e[i][j]-1 for j in range(n)] for i in range(n)]
    m = abs(determinant(b))
    h = d - sum(weights)
    return q, qt, delta, d, weights, b, m, h


CHAIN = [[2,1,0],[0,3,1],[0,0,7]]


class MatrixPacketTests(unittest.TestCase):
    def test_chain_and_transpose(self):
        q, qt, delta, d, w, b, m, h = data(CHAIN)
        self.assertEqual(q, [Q(5,14),Q(2,7),Q(1,7)])
        self.assertEqual(qt, [Q(1,2),Q(1,6),Q(5,42)])
        self.assertEqual((delta,d,w,m,h), (Q(3,14),42,[21,7,5],9,9))
        self.assertEqual(data(transpose(CHAIN))[-2:], (9,3))

    def test_diagonal_recovery(self):
        for row in gap_one():
            e = [[row.exponents[i]*int(i==j) for j in range(3)] for i in range(3)]
            self.assertEqual(data(e)[-2:], (row.torus_points,row.distinct_values))

    def test_determinants_hessian_and_character_order(self):
        # 30 matrices: diagonal, chain and loop in dimensions 2--6, and transposes.
        for n in range(2,7):
            for kind in range(3):
                e = [[(n+2+i)*int(i==j) for j in range(n)] for i in range(n)]
                if kind:
                    for i in range(n-1):e[i][i+1]=1
                if kind==2:e[-1][0]=1
                for a in (e,transpose(e)):
                    q,qt,delta,d,w,b,m,h = data(a)
                    self.assertEqual(sum(q),sum(qt))
                    self.assertEqual(m,abs(determinant(a))*delta)
                    self.assertEqual(gcd(*w),1)
                    self.assertEqual(m % h,0)
                    hess = [[sum(a[k][i]*qt[k]*a[k][j] for k in range(n))-1
                             for j in range(n)] for i in range(n)]
                    self.assertEqual(determinant(hess),determinant(a)**2*prod(qt)*delta)
                    # Independent image of product character on H from columns B^{-1}.
                    column_sums = [sum(row) for row in transpose(inverse(b))]
                    self.assertEqual(lcm(*(x.denominator for x in column_sums)),h)

    def test_direct_finite_group_enumeration(self):
        for e in (CHAIN,transpose(CHAIN)):
            *_,b,m,h = data(e)
            points=[]
            for v in product(range(m),repeat=3):
                if all(sum(b[i][j]*v[j] for j in range(3))%m==0 for i in range(3)):
                    points.append(v)
            values={sum(v)%m for v in points}
            self.assertEqual(len(points),m)
            self.assertEqual(len(values),h)
            self.assertTrue(all(sum(sum(v)%m==s for v in points)==m//h for s in values))

    def test_value_relation_exponents(self):
        for e in (CHAIN,transpose(CHAIN)):
            q,qt,delta,d,w,b,m,h=data(e)
            self.assertEqual([sum(e[i][j]*w[i] for i in range(3)) for j in range(3)], [d]*3)
            self.assertEqual([sum(b[i][j]*w[i] for i in range(3)) for j in range(3)], [h]*3)

    def test_excluded_cases(self):
        for e in ([[2,0],[0,2]], [[1,1],[1,1]], [[1,0],[0,2]]):
            with self.assertRaises(ValueError):data(e)

if __name__ == '__main__':unittest.main()
