"""Finite checks of the incidence, branching and length computations in §§37–38."""
from itertools import product
from math import comb
from unittest import TestCase


def monomial_derivatives(row, point):
    return tuple(power * monomial([d - (i == j) for j, d in enumerate(row)], point)
                 if power else 0 for i, power in enumerate(row))


def monomial(row, point):
    result = 1
    for x, d in zip(point, row):
        result *= x ** d
    return result


class RamifiedBaseTests(TestCase):
    def test_chain_visible_terms(self):
        # Nonvanishing witnesses in {0,1}^3. An exhaustive proof uses §29.
        for a, b, c in ((3, 2, 2), (4, 3, 7), (2, 3, 7)):
            rows = [(a, 0, 0), (1, b, 0), (0, 1, c)]
            for q in product((0, 1), repeat=3):
                visible = set()
                for z in product((0, 1), repeat=3):
                    if monomial((1, 1, 1), z):
                        continue
                    for t in (-1, 0):
                        pairs = list(zip(q, rows)) + [(t, (1, 1, 1))]
                        if sum(coeff * monomial(row, z) for coeff, row in pairs):
                            continue
                        grad = [sum(coeff * monomial_derivatives(row, z)[i]
                                    for coeff, row in pairs) for i in range(3)]
                        if not any(grad):
                            visible.update(i for i, row in enumerate(rows)
                                           if monomial(row, z))
                self.assertEqual(visible, {i for i, value in
                                 enumerate((q[0], q[0] + q[1], q[2])) if not value})

    def test_six_variable_branch(self):
        # Exact differentiation of the total polynomial including (s,u,v).
        # Variable order A,B,C,D,E,F,t,s,u,v.
        terms = [(1, (1, 1, 1, 1, 1, 1, 1, 0, 0, 0)),
                 (1, (0, 2, 1, 0, 0, 0, 0, 0, 0, 0)),
                 (1, (0, 0, 2, 0, 0, 0, 0, 0, 0, 0))]
        for i in range(3):
            left, right = [0] * 10, [0] * 10
            left[0], left[1], left[7 + i] = 2, 1, 1
            right[3 + i], right[7 + i] = 2, 1
            terms.extend([(-1, left), (1, right)])
        for d, e, f in product((-1, 1), repeat=3):
            t = -d * e * f
            point = (1, 1, 0, d, e, f, t, 0, 0, 0)
            self.assertEqual(sum(c * monomial(row, point) for c, row in terms), 0)
            self.assertEqual([sum(c * monomial_derivatives(row, point)[i]
                                  for c, row in terms) for i in range(10)], [0] * 10)

    def test_extra_length_from_common_direction(self):
        for dim in range(3, 9):
            for n in range(1, 16):
                # Total exponent j in the last dim-1 variables, exponent i in the first.
                count = sum(comb(j + dim - 2, dim - 2)
                            for i in range(3*n) for j in range(3*n)
                            if i + j >= 2*n and i + 2*j < 3*n)
                self.assertEqual(count, comb(n + dim - 1, dim))
