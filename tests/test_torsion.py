"""Checks for the free product and boundary results in Sections 27 and 28."""
from functools import lru_cache
from itertools import product
import unittest

from test_divisible import divisible_triples, expected


def noncrossing_cost(orders, k):
    """Partition from the block containing the first unprocessed letter."""
    c = len(orders)

    @lru_cache(None)
    def cost(start, length):
        if not length:
            return 0
        order = orders[start]
        best = length
        for mask in range(1 << ((length - 1)//c)):
            block = [0] + [c*(i+1) for i in range(mask.bit_length()) if mask >> i & 1]
            current = int(len(block) % order != 0)
            for left, right in zip(block, block[1:] + [length]):
                current += cost((start+1) % c, right-left-1)
            best = min(best, current)
        return best
    return cost(0, k*c)


class TorsionChecks(unittest.TestCase):
    def test_exact_lengths(self):
        for c in range(2, 5):
            for orders in product(range(2, 6), repeat=c):
                p, q = sorted(orders)[:2]
                for k in range(1, 9):
                    r = k//p
                    s = (k-1-(p-1)*r)//(q-1)
                    self.assertEqual(noncrossing_cost(orders, k),
                                     (c-1)*k+1-r-s, (orders, k))

    def test_disk_bounds_and_degenerations(self):
        for a, b, c in divisible_triples():
            m, n = (b+1)//a, (c+1)//a
            gap = m*c+n
            for k in range(1, 31):
                for r in range((k-1)//(a-1)+1):
                    winding = r + m*(c*k-a*r) + n*k
                    self.assertEqual(winding, gap*k-b*r)
                    self.assertEqual(winding <= gap, (k, r) == (1, 0))
            # End exponent d and scalings of the other coordinates.
            if (a, c) in [(2, 3), (3, 2)] and b > 2*c+1:
                d = (b-2*c-1)//a
                self.assertTrue(1 <= d < m < gap)
                for part, j, y, z in expected(a, b, c):
                    self.assertEqual(j-d*y <= 0, part == "v_end")
            if a == 2:
                self.assertTrue(b < gap)
                for part, j, y, z in expected(a, b, c):
                    if part != "v_end":
                        self.assertEqual(2*j-b*y <= 0, part == "V")


    def test_equal_initial_and_stable_lengths(self):
        """Check the arithmetic of Example 6 and both dual witnesses."""
        from fractions import Fraction

        def length(p, q, k):
            first = k//p
            return k+1-first-(k-1-(p-1)*first)//(q-1)

        for p, q, power, witness, minimum in [
                (5, 10, 3, Fraction(2), Fraction(3)),
                (3, 5, 4, Fraction(5, 3), Fraction(19, 6))]:
            self.assertEqual(length(p, q, power), 4)
            self.assertEqual(power*(1-Fraction(q, p*(q-1))), Fraction(7, 3))
            for d in range(1, 901):
                f = length(p, q, d*power)
                if p == 3:
                    self.assertEqual(f, 7*(d//3)+(2, 4, 7)[d % 3])
                lower = min(1, witness/2) + (f-witness)/d
                self.assertGreaterEqual(lower, minimum)
                if d == 1:
                    self.assertEqual(lower, minimum)
