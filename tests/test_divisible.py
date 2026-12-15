"""Finite checks of integer inequalities, resonance and arc data in Sections 24–26."""
from collections import Counter
import unittest

from test_graph_degrees import closed_weights


def divisible_triples():
    for a in range(2, 10):
        for b in range(a - 1, 36, a):
            for c in range(a - 1, 36, a):
                if min(b, c) >= 2:
                    yield a, b, c


def expected(a, b, c):
    yield "U", 1, 0, 0
    yield "uv", (b + 1)//a, 1, 0
    yield "vw", (c + 1)//a, 0, 1
    if a == 2:
        yield "V", b, 2, 0
    if (a, c) in ((2, 3), (3, 2)) and b > 2*c+1:
        yield "v_end", (b - 2*c - 1)//a, 1, -1
    if (a, b) == (3, 2) and c >= 5:
        yield "w_end", (c - 2)//3, -1, 1


class DivisibleTests(unittest.TestCase):
    def test_degree_and_lift(self):
        for a, b, c in divisible_triples():
            m, n = (b+1)//a, (c+1)//a
            result = Counter()
            for j in range(1, 40):
                for part, v, w, y, z, r in closed_weights(b, c, a*j, 40):
                    defect = j + (m-1)*y + (n-1)*z + r
                    self.assertGreaterEqual(defect, 1, (a, b, c, j, v, w))
                    if defect != 1:
                        continue
                    result[part, j, -y, -z] += 1
                    if part.endswith("_end"):
                        sign = 1 if part == "v_end" else -1
                        period = 2*c+1 if sign == 1 else c+2
                        shift = (a*j*c if sign == 1 else -a*j) + b*c*y
                        self.assertEqual(shift + sign*period*r, 0)
                        self.assertEqual(b*c % r, 0)
            self.assertEqual(result, Counter(expected(a, b, c)), (a, b, c))

    def test_nonlinear_terms(self):
        seen = set()
        for a, b, c in divisible_triples():
            rows = list(expected(a, b, c))
            letters = {"U": "t", "uv": "y", "vw": "z", "V": "u",
                       "v_end": "e", "w_end": "f"}
            targets = {(j, p, q): name for name, j, p, q in rows}
            limit = max(j for j, p, q in targets)

            def check(start, weight, p, q, word):
                if len(word) > 1 and (weight, p, q) in targets:
                    seen.add((targets[weight, p, q], word))
                for k in range(start, len(rows)):
                    name, j, r, s = rows[k]
                    if weight + j <= limit:
                        check(k, weight + j, p + r, q + s, word + letters[name])

            check(0, 0, 0, 0, "")
        self.assertEqual(seen, {("uv", "ttze"), ("V", "tyze"), ("V", "tttzzee"),
                                ("uv", "tze"), ("vw", "yf")})

    def test_arc_components(self):
        """Check §25 shear crossings, end weights and boundary incidence only."""
        from math import gcd
        exceptional = set()
        for a, b, c in divisible_triples():
            m, n = (b+1)//a, (c+1)//a
            for period, expected_crossing in [(b, [b] if m == 1 else []), (b*c, [])]:
                self.assertEqual([t for t in range(1, a) if not t % period],
                                 expected_crossing)
            self.assertEqual([t for t in range(1, a)
                              if not (a*c-(c+1)*t) % (b*c)], [c] if n == 1 else [])
            for part, j, p, q in expected(a, b, c):
                if j != 1:
                    continue
                v, w = -b*p-q, -c*q
                self.assertEqual(v+2*w == -a, part == "v_end")
                self.assertEqual(2*v+w == -a, part == "w_end")
                if part.endswith("_end"):
                    exceptional.add((a, b, c, n))
            for turn, step in [(2*c+1, c), (c+2, 1)]:
                count = gcd(b*c, turn)
                # Incidence in the original surface and separating cyclic cover.
                self.assertEqual({(i*step) % count for i in range(count)},
                                 set(range(count)))
                self.assertNotEqual(step % turn, 0)
            if n == 1:
                self.assertEqual(gcd(c+1, b*c), 1)
                self.assertEqual(c*(c+1), a*c)
        self.assertEqual(exceptional, {(2, 9, 3, 2), (3, 8, 2, 1), (3, 2, 5, 2)})

    def test_end_quotient_paths(self):
        """Truncated boundary paths and Euler matrix if (3,8,2) has e_v != 0."""
        from fractions import Fraction

        def rank(matrix):
            rows = [list(map(Fraction, row)) for row in matrix]
            pivot = 0
            for j in range(len(matrix[0])):
                i = next((i for i in range(pivot, len(rows)) if rows[i][j]), None)
                if i is None:
                    continue
                rows[pivot], rows[i] = rows[i], rows[pivot]
                for t in range(pivot+1, len(rows)):
                    k = rows[t][j] / rows[pivot][j]
                    rows[t] = [x-k*y for x, y in zip(rows[t], rows[pivot])]
                pivot += 1
            return pivot

        for d in (5, 6, 9, 10):
            # Work in half turns. Two legs of each lifted arc lie on one end.
            foot = {2*i: i for i in range(16)}
            foot.update({(2*i+2*d+1) % 32: i for i in range(16)})
            dims = [[0]*16 for _ in range(16)]
            euler = [[0]*16 for _ in range(16)]
            for i in range(16):
                starts = [j for j in foot if foot[j] == i]
                self.assertEqual(len(starts), 2)
                for length in range(5):
                    targets = [foot[(j+length) % 32] for j in starts]
                    if length in (0, 4):
                        self.assertEqual(targets[0], targets[1])
                        targets = targets[:1]
                    for target in targets:
                        dims[i][target] += 1
                        euler[i][target] += (-1)**length
                self.assertEqual(dims[i][i], 1)
                self.assertEqual(sum(dims[i]), 8)
                self.assertEqual(sum(euler[i]), 0)
                self.assertEqual(sum(euler[i][::2]), 0)
            self.assertEqual(rank(euler), 14)
