"""Check the finite arithmetic of §§16–17 and 20–22. No Floer operations are tested."""
from collections import Counter
from math import gcd
import unittest


def triples():
    for a in range(2, 9):
        for b in range(2*a-1, 61, a):
            for c in range(2*a-1, 61, a):
                if min(gcd(b*c, 2*c+1), gcd(b*c, c+2)) >= 3:
                    yield a, b, c


def closed_weights(b, c, d, turns):
    """Enumerate shifts downstairs, then select closed lifts of z^c=w, y^b=v/z."""
    def shifts():
        yield 'U', 0, 0, 0
        yield 'V', -d, 0, 0
        yield 'W', 0, -d, 0
        for m in range(1, d):
            yield 'uv', -m, 0, 0
            yield 'uw', 0, -m, 0
            yield 'vw', -d+m, -m, 0
        for r in range(1, turns+1):
            yield 'u_end', r, r, r
            yield 'v_end', -d-2*r, r, r
            yield 'w_end', r, -d-2*r, r

    for part, v, w, r in shifts():
        z, rem = divmod(w, c)
        if rem:
            continue
        y, rem = divmod(v-z, b)
        if not rem:
            yield part, v, w, y, z, r


class GraphDegreeTests(unittest.TestCase):
    def test_first_returns(self):
        for a, b, c in triples():
            by, bz = (b+1)//a, (c+1)//a
            nv, nw = gcd(b*c, 2*c+1), gcd(b*c, c+2)
            predicted = {'uv': by, 'vw': bz, 'v_end': nv, 'w_end': nw}
            first = min(predicted.values())
            for j in range(1, first+1):
                # One full sheet period suffices to detect each end at this iterate.
                found = {w[0] for w in closed_weights(b, c, a*j, b*c)}
                self.assertEqual(found-{'U', 'u_end'},
                                 {part for part, n in predicted.items() if n == j},
                                 (a, b, c, j))

    def test_residue_grading(self):
        for a, b, c in triples():
            by, bz = (b+1)//a, (c+1)//a
            expected = Counter([('U', 1, 0, 0), ('uv', by, -b, 0),
                                ('vw', bz, -1, -c)])
            if a == 2:
                expected['V', b, -2*b, 0] += 1
                if c == 3:
                    expected['v_end', (b-7)//2, 1-b, 3] += 1
            observed = Counter()
            for j in range(1, 65):
                for part, v, w, y, z, r in closed_weights(b, c, a*j, 120):
                    phase = (1-by)*y + (1-bz)*z - r
                    self.assertLess(phase, j, (a, b, c, part, j, v, w))
                    if phase == j-1:
                        observed[part, j, v, w] += 1
            self.assertEqual(observed, expected, (a, b, c))

    def test_local_orbits_and_crossings(self):
        for a, b, c in triples():
            d = (c + 1) // a
            e = gcd(b, d)
            remaining = set(range(d))
            lengths = []
            while remaining:
                start = point = min(remaining)
                length = 0
                while True:
                    remaining.remove(point)
                    length += 1
                    point = (point - b) % d
                    if point == start:
                        break
                lengths.append(length)
                turns, remainder = divmod(length * b, d)
                self.assertEqual(remainder, 0)
                self.assertEqual(turns * c, b * c // e)
                self.assertNotEqual(c % (turns * c), 0)
            self.assertEqual(lengths, [d // e] * e)
            m = (b + 1) // a
            for k in range(m + 1):
                closed = [q for q in range(1, k * a) if c * q % (b * c) == 0]
                self.assertEqual(closed, [b] if k == m else [])


class HolonomyTests(unittest.TestCase):
    def test_conjugacy_obstruction(self):
        from itertools import product

        signs = [(i, j, i*j) for i, j in product([1, -1], repeat=2)]
        group = list(product(product(range(3), repeat=3), signs))

        def mul(g, h):
            v, s = g
            w, t = h
            return (tuple((i + a*j) % 3 for i, a, j in zip(v, s, w)),
                    tuple(a*b for a, b in zip(s, t)))

        unit = ((0, 0, 0), (1, 1, 1))
        generators = [((1, 1, 0), (-1, -1, 1)), ((0, 0, 1), (-1, 1, -1)),
                      ((0, 0, 0), (1, -1, -1))]
        end = unit
        for gen in generators:
            self.assertEqual(mul(gen, gen), unit)
            self.assertNotEqual(gen[1], unit[1])
            end = mul(end, gen)
        self.assertEqual(end, ((1, 1, 1), (1, 1, 1)))
        orbit = set()
        for g in group:
            inverse, = [h for h in group if mul(g, h) == unit]
            orbit.add(mul(mul(g, end), inverse))
        self.assertEqual(len(orbit), 4)
        self.assertNotIn(unit, {mul(g, h) for g, h in product(orbit, repeat=2)})
