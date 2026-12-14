"""Independent finite tests of weight, winding and factorization identities only."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
import unittest


def deck_data(a, b, c, e):
    """Represent a sheet by the two phases of x,y in units of 1/det E."""
    det = a*b-c*e
    steps = ((b, -e), (-c, a))
    start = (0, 0)
    pending = [start]
    lifts = {start: (0, 0)}
    while pending:
        g = pending.pop()
        for i, step in enumerate(steps):
            target = tuple((x+y) % det for x, y in zip(g, step))
            if target not in lifts:
                lifts[target] = (lifts[g][0]+(i == 0), lifts[g][1]+(i == 1))
                pending.append(target)
    return det, steps, lifts


def multiply(p, q):
    """Products over Z[t,y], keys (t degree, y degree)."""
    out = Counter()
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            out[i+k, j+l] += a*b
    return {k: v for k, v in out.items() if v}


class RamificationTests(unittest.TestCase):
    def test_weight_lifts_and_arrow_degrees(self):
        for a, b, c, e in product(range(2, 8), range(2, 8), range(2), range(2)):
            det, steps, lifts = deck_data(a, b, c, e)
            self.assertEqual(len(lifts), det)
            weight = lambda g: Fraction((b-e)*lifts[g][0]+(a-c)*lifts[g][1], det)
            for j, step in enumerate(steps):
                count = gcd(b, e) if j == 0 else gcd(a, c)
                remaining = set(lifts)
                cycles = 0
                while remaining:
                    cycles += 1
                    start = g = min(remaining)
                    total, length = 0, 0
                    while True:
                        remaining.remove(g)
                        f = tuple((x+y) % det for x, y in zip(g, step))
                        # Class difference E*m in the lattice gives sum(m)*chi.
                        u = lifts[f][0]-lifts[g][0]-(j == 0)
                        v = lifts[f][1]-lifts[g][1]-(j == 1)
                        p, q = b*u-c*v, a*v-e*u
                        self.assertEqual((p % det, q % det), (0, 0))
                        degree = 1+2*((p+q)//det)
                        self.assertEqual(degree, 1+2*(weight(f)-weight(g)-Fraction(sum(step), det)))
                        total += degree
                        length += 1
                        g = f
                        if g == start:
                            break
                    self.assertEqual(length, det//count)
                    self.assertEqual(total, length-2*(sum(step)//count))
                    if (e if j == 0 else c) == 0:
                        self.assertEqual(total, length-2)
                self.assertEqual(cycles, count)

    def test_factorization_and_equivariance(self):
        for r in range(2, 11):
            for coeff in ({}, {1: 1}, {2: 1}, {1: 1, 2: -2, 3: 1}, {1: -2, 4: 3}):
                lower = {(n*r-1-i, i): v for n, v in coeff.items() for i in range(n*r)}
                for t, y in lower:
                    self.assertEqual((t+y+1) % r, 0)
                expected = {(n*r, 0): v for n, v in coeff.items()}
                expected.update({(0, n*r): -v for n, v in coeff.items()})
                self.assertEqual(multiply({(1, 0): 1, (0, 1): -1}, lower), expected)

    def test_auxiliary_chain(self):
        matrix = [(2, 1, 0), (0, 3, 1), (0, 0, 7)]
        columns = list(zip(*matrix))
        self.assertEqual(list(map(sum, columns)), [2, 4, 8])
        self.assertEqual(gcd(*map(sum, columns)), 2)
        self.assertTrue(all(0 in col for col in columns))
