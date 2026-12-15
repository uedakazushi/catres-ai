"""Finite checks of the integer inequalities and resonance list in Section 24."""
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
