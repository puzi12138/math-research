"""Compute exact two-row bounds for the opposite-parity remainder.

Run with Python 3.8 or newer:
    python -B verify_parity_remainder.py
    python -B verify_parity_remainder.py 100 240 1000
"""

from argparse import ArgumentParser
from collections import deque
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from itertools import accumulate
from math import floor


def next_row(older, previous):
    return [sum(previous), 0, *accumulate(older)]


def row_extrema(totals, marked):
    # Cross-multiply large integers. Only reduce the two extremal ratios.
    low_b, low_a = 1, 1
    high_b, high_a = 0, 1
    for a, b in zip(totals, marked):
        if not a:
            assert not b
            continue
        assert 0 <= b <= a
        if b * low_a < low_b * a:
            low_b, low_a = b, a
        if b * high_a > high_b * a:
            high_b, high_a = b, a
    return Fraction(low_b, low_a), Fraction(high_b, high_a)


def outward(rational, direction):
    with localcontext() as context:
        context.prec = 7
        context.rounding = direction
        return format(Decimal(rational.numerator) / Decimal(rational.denominator), "E")


def affine_range(intercept, slope, low, high):
    ends = (intercept + slope * low, intercept + slope * high)
    return min(ends), max(ends)


def verify(sizes):
    old_a, row_a = [1, 1], [2, 0, 1]
    old_b, row_b = [1, 0], [1, 0, 1]
    previous_row_min, previous_row_max = row_extrema(old_a, old_b)
    previous_interval = (Fraction(0), Fraction(1))
    totals = [1, 1, sum(old_a)]
    recent_widths = deque()
    residuals = {}

    for n in range(3, max(sizes) + 1):
        if n > 3:
            old_a, row_a = row_a, next_row(old_a, row_a)
            old_b, row_b = row_b, next_row(old_b, row_b)
        total, marked = sum(row_a), sum(row_b)
        totals.append(total)
        if n >= 4:
            assert total >= 2 * totals[n - 1]
        row_min, row_max = row_extrema(row_a, row_b)
        low = min(previous_row_min, row_min)
        high = max(previous_row_max, row_max)
        previous_row_min, previous_row_max = row_min, row_max
        assert previous_interval[0] <= low <= high <= previous_interval[1]
        previous_interval = low, high
        width = high - low
        if len(recent_widths) == 3:
            t = n - 3
            shared = Fraction(totals[t - 1], totals[t + 1])
            assert width <= (1 - shared) * recent_widths.popleft()
        recent_widths.append(width)

        if n in sizes:
            p_now = Fraction(marked, total)
            p_before = Fraction(sum(old_b), totals[n - 1])
            ratio = Fraction(totals[n - 1], total)
            change = p_now - p_before
            assert low <= min(p_now, p_before) <= max(p_now, p_before) <= high
            intercept = p_now - 2 * ratio * p_before
            slope = 2 * ratio - 1
            residuals[n] = intercept, slope
            ends = affine_range(intercept, slope, low, high)
            assert max(map(abs, ends)) <= max(1, 2 * ratio) * width
            print(f"n={n}: W <= {outward(width, ROUND_CEILING)};"
                  f" |delta| <= {outward(abs(change), ROUND_CEILING)}")
        if n == 1000:
            scale = 10 ** 79
            digits = floor(scale * low)
            assert digits == floor(scale * high)
            assert width < Fraction(1172325, 10 ** 86)
            print("floor(10^79 p) =", digits)

    print(f"Signed enclosures from rows {max(sizes)-1} and {max(sizes)}")
    for n, (intercept, slope) in residuals.items():
        left, right = affine_range(intercept, slope, low, high)
        print(f"R_{n} in [{outward(left, ROUND_FLOOR)}, {outward(right, ROUND_CEILING)}]")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("sizes", type=int, nargs="*", default=[3, 4, 100, 240, 500, 1000])
    args = parser.parse_args()
    if min(args.sizes) < 3:
        parser.error("each length must be at least three")
    verify(set(args.sizes))
