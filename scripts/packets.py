#!/usr/bin/env python3
"""Exact arithmetic for cusp Morse packets; this is not an HMS checker."""
from __future__ import annotations
import argparse
import json
from dataclasses import asdict, dataclass
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm, prod

@dataclass(frozen=True)
class Packet:
    exponents: tuple[int, int, int]
    degree: int
    weights: tuple[int, int, int]
    gap: int
    torus_points: int
    points_per_value: int
    distinct_values: int
    group_invariants: tuple[int, int, int]
    milnor_bp: int
    lf_cusp: int
    lf_bp_required: int

def determinant(a: list[list[int]]) -> int:
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * a[0][j] * determinant(
        [row[:j] + row[j+1:] for row in a[1:]]) for j in range(len(a)))

def smith_invariants(a: list[list[int]]) -> tuple[int, int, int]:
    """3x3 Smith factors via gcds of all minors; no floating point."""
    d1 = gcd(*(abs(v) for row in a for v in row))
    minors = [abs(determinant([[a[i][j] for j in cs] for i in rs]))
              for rs in combinations(range(3), 2)
              for cs in combinations(range(3), 2)]
    d2 = gcd(*minors)
    d3 = abs(determinant(a))
    if not d1 or not d2 or not d3:
        raise ValueError('matrix must have full rank')
    return (d1, d2 // d1, d3 // d2)

def packet(p: int, q: int, r: int) -> Packet:
    exponents = (p, q, r)
    if any(type(v) is not int or v < 2 for v in exponents):
        raise ValueError('three integer exponents >= 2 are required')
    degree = lcm(*exponents)
    weights = tuple(degree // v for v in exponents)
    gap = degree - sum(weights)
    if gap <= 0:
        raise ValueError('only the hyperbolic case is implemented')
    a = [[exponents[i] * (i == j) - 1 for j in range(3)] for i in range(3)]
    m = determinant(a)
    assert m == p*q*r - p*q - p*r - q*r
    assert m == (p*q*r // degree) * gap
    mu = prod(v - 1 for v in exponents)
    assert mu + 4 - (p+q+r+3) == m
    return Packet(exponents, degree, weights, gap, m, p*q*r // degree,
                  gap, smith_invariants(a), mu, p+q+r+3, mu+4)

def gap_one() -> list[Packet]:
    """Complete domain, not a guessed cutoff: see main paper Proposition gap-one.
    gap=1 implies 1/p+1/q+2/r >= 1; hence p<=4, q<=6, r<=12.
    """
    result = []
    for p in range(2, 5):
        for q in range(p, 7):
            for r in range(q, 13):
                d = lcm(p, q, r)
                if d - d//p - d//q - d//r == 1:
                    result.append(packet(p, q, r))
    return result

def sl_group_order(p: int, q: int, r: int) -> int:
    """Independent enumeration of determinant-one diagonal roots of unity."""
    return sum((Fraction(i,p)+Fraction(j,q)+Fraction(k,r)).denominator == 1
               for i in range(p) for j in range(q) for k in range(r))

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--triple', nargs=3, type=int)
    args = parser.parse_args()
    rows = [packet(*args.triple)] if args.triple else gap_one()
    if args.json:
        print(json.dumps([asdict(row) for row in rows], ensure_ascii=False, indent=2))
    else:
        print('p,q,r | L | gap | torus | per value | Smith | LF cusp -> required BP')
        for row in rows:
            print(f'{row.exponents} | {row.degree} | {row.gap} | '
                  f'{row.torus_points} | {row.points_per_value} | '
                  f'{row.group_invariants} | {row.lf_cusp} -> {row.lf_bp_required}')
        print('Numerical necessity only: no gluing, surgery, or HMS is certified.')

if __name__ == '__main__':
    main()
