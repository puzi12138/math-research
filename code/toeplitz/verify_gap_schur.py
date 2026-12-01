"""Certify the 124/125 depth window using Python's exact integer arithmetic."""

from fractions import Fraction
from itertools import accumulate


GRID = 500
MIN_SUM = 8
DIFFERENCES = GRID - MIN_SUM // 2
SUMS = 2 * DIFFERENCES
RECIPROCAL_SCALE = 10**7
TRANSFER_SCALE = 10**4
PURE_BOUND = Fraction(199, 200)
MIXED_BOUND = Fraction(497, 500)
ORDER = 500_000


def ceil_ratio(numerator, denominator):
    return (numerator + denominator - 1) // denominator


def prefix(values):
    return list(accumulate(values, initial=0))


def gap_profile(reciprocals):
    reciprocal_prefix = prefix(reciprocals)
    breaks = []
    position = 0
    level = 0
    while position < DIFFERENCES:
        mass = reciprocal_prefix[SUMS - position] - reciprocal_prefix[position]
        cap = PURE_BOUND * 2 * RECIPROCAL_SCALE * TRANSFER_SCALE / mass
        new_level = min(TRANSFER_SCALE, cap.numerator // cap.denominator)
        assert new_level >= level
        assert Fraction(new_level * mass, 2 * RECIPROCAL_SCALE * TRANSFER_SCALE) <= PURE_BOUND
        if position and new_level > level:
            breaks.append((position, new_level - level))
        level = new_level
        if level == TRANSFER_SCALE:
            break
        position += ceil_ratio(position + MIN_SUM, 8)
    return level, breaks


def verify():
    reciprocals = [ceil_ratio(RECIPROCAL_SCALE, MIN_SUM + k) for k in range(SUMS)]
    final_transfer, breaks = gap_profile(reciprocals)
    sum_intervals = [
        [(delta, max(0, k - 2 * q), min(SUMS, k + 2 * q + 1)) for q, delta in breaks]
        for k in range(SUMS)
    ]
    difference_intervals = [
        [
            (
                delta,
                max(0, j - 2 * q + 1),
                min(DIFFERENCES, j + 2 * q),
                max(0, min(DIFFERENCES, 2 * q - 1 - j)),
            )
            for q, delta in breaks
        ]
        for j in range(DIFFERENCES)
    ]

    def upper_step(weights):
        diff_prefix = [
            prefix(value * reciprocal for value, reciprocal in zip(row, reciprocals))
            for row in weights
        ]
        sum_prefix = [
            prefix(weights[j][k] for j in range(DIFFERENCES)) for k in range(SUMS)
        ]
        next_weights = []
        for j, diff_row in enumerate(diff_prefix):
            next_row = [0] * SUMS
            diff_base = (TRANSFER_SCALE - final_transfer) * diff_row[-1]
            near_differences = difference_intervals[j]
            for k in range(j, SUMS - j):
                sum_row = sum_prefix[k]
                diff_num = diff_base + sum(
                    delta * (diff_row[high] - diff_row[low])
                    for delta, low, high in sum_intervals[k]
                )
                same_sum_base = 2 * final_transfer * sum_row[-1]
                sum_num = same_sum_base - sum(
                    delta * (sum_row[high] - sum_row[low] + sum_row[opposite_high])
                    for delta, low, high, opposite_high in near_differences
                )
                next_row[k] = ceil_ratio(
                    diff_num, 2 * RECIPROCAL_SCALE * TRANSFER_SCALE
                ) + ceil_ratio(sum_num, 2 * (MIN_SUM + k) * TRANSFER_SCALE)
            next_weights.append(next_row)
        return next_weights

    weights = [
        [0] * j + [2 * 10**6] * (SUMS - 2 * j) + [0] * j for j in range(DIFFERENCES)
    ]
    for _ in range(6):
        weights = upper_step(weights)
    after = upper_step(weights)
    for j in range(DIFFERENCES):
        for k in range(j, SUMS - j):
            assert 0 < weights[j][k]
            assert MIXED_BOUND.denominator * after[j][k] <= MIXED_BOUND.numerator * weights[j][k]

    order_factor = 1 + Fraction(2 * GRID, ORDER)
    assert order_factor * max(PURE_BOUND, MIXED_BOUND) < Fraction(499, 500)
    print(
        f"Verified {DIFFERENCES * (DIFFERENCES + 1)} cells and {len(breaks)} gap thresholds."
    )
    print("Pure and mixed normalized blocks are bounded by 499/500 for n >= 500000.")


if __name__ == "__main__":
    verify()
