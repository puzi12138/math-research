"""Independently check the rational Schur iteration by integer matrix products."""

from fractions import Fraction

import numpy as np


GRID = 500
MIN_SUM = 8
NUM_DIFFS = GRID - MIN_SUM // 2
NUM_SUMS = 2 * NUM_DIFFS
RECIPROCAL_SCALE = 10**7
TRANSFER_SCALE = 10**4
PURE_CAP = Fraction(199, 200)
MIXED_CAP = Fraction(497, 500)
INT64_MAX = int(np.iinfo(np.int64).max)


def ceilings(values, denominators):
    quotient, remainder = np.divmod(values, denominators)
    return quotient + (remainder > 0)


def verify():
    recip = [(RECIPROCAL_SCALE - 1) // (MIN_SUM + k) + 1 for k in range(NUM_SUMS)]
    active = 0
    change_at = 0
    transfer = []
    for j in range(NUM_DIFFS):
        mass = sum(recip[j : NUM_SUMS - j])
        if j == change_at:
            level = PURE_CAP * (2 * RECIPROCAL_SCALE * TRANSFER_SCALE) / mass
            active = min(TRANSFER_SCALE, int(level))
            change_at += (j + MIN_SUM - 1) // 8 + 1
        assert Fraction(active * mass, 2 * RECIPROCAL_SCALE * TRANSFER_SCALE) <= PURE_CAP
        transfer.append(active)
    transfer.extend([transfer[-1]] * 2)
    levels = np.asarray(transfer, dtype=np.int64)
    j = np.arange(NUM_DIFFS, dtype=np.int64)
    k = np.arange(NUM_SUMS, dtype=np.int64)
    sum_distance = abs(k[:, None] - k)
    diff_distance = abs(j[:, None] - j)
    diff_sum = j[:, None] + j
    diff_kernel = TRANSFER_SCALE - levels[np.maximum(0, (sum_distance - 1) // 2)]
    sum_kernel = levels[diff_distance // 2] + levels[(diff_sum + 1) // 2]

    valid = (j[:, None] <= k) & (j[:, None] + k < NUM_SUMS)
    weights = np.where(valid, np.int64(2_000_000), np.int64(0))
    reciprocal_array = np.asarray(recip, dtype=np.int64)
    for step in range(7):
        bound = int(weights.max())
        diff_bound = TRANSFER_SCALE * sum(recip) * bound
        sum_bound = 2 * TRANSFER_SCALE * NUM_DIFFS * bound
        assert max(diff_bound, sum_bound) <= INT64_MAX
        diff_values = (weights * reciprocal_array) @ diff_kernel
        sum_values = sum_kernel @ weights
        diff_denom = 2 * RECIPROCAL_SCALE * TRANSFER_SCALE
        sum_denom = 2 * TRANSFER_SCALE * (MIN_SUM + k)
        next_bound = (diff_bound // diff_denom + 1) + (sum_bound // int(sum_denom.min()) + 1)
        assert max(bound, next_bound) * MIXED_CAP.denominator <= INT64_MAX
        after = np.where(valid, ceilings(diff_values, diff_denom) + ceilings(sum_values, sum_denom), 0)
        assert np.all(weights[valid] > 0)
        if step == 6:
            assert np.all(MIXED_CAP.denominator * after <= MIXED_CAP.numerator * weights)
        weights = after

    assert Fraction(501, 500) * PURE_CAP < Fraction(499, 500)
    assert Fraction(501, 500) * MIXED_CAP < Fraction(499, 500)
    print(f"Verified {int(valid.sum())} cells by direct kernel multiplication.")


if __name__ == "__main__":
    verify()
