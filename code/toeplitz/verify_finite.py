#!/usr/bin/env python3
"""Verify the four-fifths bandwidth theorem for 11 <= n <= 999.

All bounds use integers and exact fractions. The scale in block_below only
controls precision. Rounding is outward, so it can only reject a valid bound.
"""

from fractions import Fraction as Q


def ceil_div(numerator, denominator):
    return -((-numerator) // denominator)


def block_below(n, b, offset, bound):
    """Certify lambda_max(H_offset) < bound by lower bounds on LDL pivots."""
    if bound <= 0:
        return False
    if offset >= b:
        return True
    length = n - offset
    last = min(b - offset, length // 2)
    scale = 10**16
    pivot = 0
    for r in range(1, last + 1):
        # Indices j in 1..b-offset with min(j, length-j) = r.
        w = Q(1, (length - r) * (n - r))
        other = length - r
        if r < other <= b - offset:
            w += Q(1, (length - other) * (n - other))
        diag_cost = w / bound
        diagonal = (1 if r == last else 2) * scale
        diagonal -= ceil_div(scale * diag_cost.numerator, diag_cost.denominator)
        if r > 1:
            diagonal -= ceil_div(scale * scale, pivot)
        pivot = diagonal
        if pivot <= 0:
            return False
    return True


def verify_order(n):
    b = 4 * n // 5
    c = n - b
    theta = Q(2, 5)
    first_gap = ceil_div(3 * n, 25)
    source_max = 7 * n // 200
    short = first_gap - 1
    if not (first_gap > 2 * source_max and short <= b - 1 and c >= short + 1):
        raise AssertionError(f"Transfer geometry failed at order {n}")
    row_bound = Q(short, c + short) + Q(short + 1, 2) * (
        Q(1, c + short) + Q(1, c + 2 * short)
    )
    perturbation = theta * Q(2 * source_max + 1, c + first_gap)
    source_limit = (1 - theta * row_bound) / (1 - theta)
    checks = (
        (0, source_limit),
        (source_max + 1, Q(1)),
        (first_gap - source_max, 1 - perturbation),
    )
    for offset, bound in checks:
        if not block_below(n, b, offset, bound):
            raise AssertionError(f"Block test failed at n={n}, offset={offset}")


if __name__ == "__main__":
    for order in range(11, 1000):
        verify_order(order)
    print("Verified all 989 orders from 11 through 999 using rational bounds.")
