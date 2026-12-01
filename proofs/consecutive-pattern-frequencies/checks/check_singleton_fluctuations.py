"""Exact singleton moments and finite checks for singleton runs in consecutive pattern avoidance.

Run: python -B check_singleton_fluctuations.py
All counts and the numerator of the variance are integers. W and displayed
ratios are evaluated only after the exact computations.
"""

from argparse import ArgumentParser
from math import exp, log, sqrt
from check_singleton_leading import by_suffix, by_last_ranks


def positive_w(x):
    w = log(1 + x)
    for _ in range(12):
        w -= (w - x * exp(-w)) / (1 + w)
    return w


def row_totals(row):
    return tuple(map(sum, zip(*row)))


def next_moments(two_earlier, previous):
    # Store total weight, first moment sum, and raw second moment sum by last rank.
    count, first, second = row_totals(previous)
    # Appending a singleton raises S by one; appending a final pair leaves S unchanged.
    result = [(count, first + count, second + 2 * first + count), (0, 0, 0)]
    count = first = second = 0
    for weight, sum_s, sum_s2 in two_earlier:
        count += weight
        first += sum_s
        second += sum_s2
        result.append((count, first, second))
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", nargs="+", type=int, default=[10, 50, 100, 500, 1000])
    args = parser.parse_args()
    if min(args.sizes) < 3:
        parser.error("sizes must be at least 3")
    sizes = set(args.sizes)
    suffix_rows = by_suffix(30)
    rank_rows = by_last_ranks(30)
    previous = [(1, 2, 4), (1, 0, 0)]
    current = [(2, 4, 10), (0, 0, 0), (1, 1, 1)]
    print("n  mean  variance  variance/(2n/log^2 n)  (mean-n/W)/scale")
    for n in range(3, max(30, max(sizes)) + 1):
        if n > 3:
            previous, current = current, next_moments(previous, current)
        count, first, second = row_totals(current)
        if n <= 30:
            assert rank_rows[n] == suffix_rows[n]
            for pos, total in enumerate((count, first, second)):
                assert total == sum(k**pos * v for k, v in rank_rows[n].items()), n
        if n not in sizes:
            continue
        variance_numerator = second * count - first * first
        variance = variance_numerator / (count * count)
        mean = first / count
        scale = sqrt(2 * n) / log(n)
        print(f"{n:4} {mean:13.8f} {variance:13.8f} {variance / scale**2:13.8f}"
              f" {(mean - n / positive_w(2 * n)) / scale:15.8f}")
    print("Both raw moments and counts agree with two full-distribution recurrences for n=3,...,30.")


if __name__ == "__main__":
    main()
