"""Check rank-conditioned bounds by deleting the entire final singleton suffix.

Run with Python 3.8 or newer:
    python -B check_parity_rank_suffix.py

All certificates and sign tests below use integers or exact rational arithmetic.
"""

from fractions import Fraction
from itertools import accumulate
from math import comb, floor


def suffix_totals(limit):
    totals, marked = [1], [1]
    for n in range(1, limit + 1):
        all_words, first_singleton = int(n % 2 == 0), 0
        for m in range((n - 1) % 2, n, 2):
            ways = comb((n + m - 1) // 2, m)
            all_words += ways * totals[m]
            first_singleton += ways * marked[m]
        totals.append(all_words)
        marked.append(first_singleton)
    return totals, marked


def suffix_row(n, totals, marked):
    # A pure-pair word is the additional even branch; its last value is n.
    counts, first = [0] * n, [0] * n
    counts[0], first[0] = totals[n - 1], marked[n - 1]
    if n % 2 == 0:
        counts[-1] += 1
    for pairs in range(1, (n - 1) // 2 + 1):
        m = n - 1 - 2 * pairs
        for j in range(2 * pairs + 1, n + 1):
            ways = comb(j - pairs - 2, pairs - 1)
            counts[j - 1] += ways * totals[m]
            first[j - 1] += ways * marked[m]
    return counts, first


def main():
    totals, marked = suffix_totals(1000)
    old_a, row_a = [1, 1], [2, 0, 1]
    old_b, row_b = [1, 0], [1, 0, 1]
    assert suffix_row(2, totals, marked) == (old_a, old_b)
    for n in range(3, 242):
        if n > 3:
            old_a, row_a = row_a, [sum(row_a), 0, *accumulate(old_a)]
            old_b, row_b = row_b, [sum(row_b), 0, *accumulate(old_b)]
        assert suffix_row(n, totals, marked) == (row_a, row_b), n
    print("Both methods give identical terminal-rank counts from n=2 through n=241.")

    ratios = []
    for n in (999, 1000):
        counts, first = suffix_row(n, totals, marked)
        assert (sum(counts), sum(first)) == (totals[n], marked[n])
        ratios.extend(Fraction(b, a) for a, b in zip(counts, first) if a)
    lower, upper = min(ratios), max(ratios)
    digits = floor(10 ** 79 * lower)
    expected = 6412034904721642123379057555378167340558098962575713232454065109185979621254632
    assert digits == floor(10 ** 79 * upper) == expected
    assert upper - lower < Fraction(1172325, 10 ** 86)
    print("floor(10^79 p) =", digits)
    print("W_1000 < 1.172325e-80")

    for n, lo, hi, exponent in ((100, -2581516, -2581515, 20),
                                (240, 2635609, 2635610, 33),
                                (1000, -3733882, 6721327, 87)):
        ratio = Fraction(totals[n - 1], totals[n])
        intercept = Fraction(marked[n] - 2 * marked[n - 1], totals[n])
        ends = [intercept + (2 * ratio - 1) * x for x in (lower, upper)]
        assert Fraction(lo, 10 ** exponent) <= min(ends) <= max(ends) <= Fraction(hi, 10 ** exponent)
    print("Exact signed enclosures confirm R_100 < 0 < R_240.")


if __name__ == "__main__":
    main()
