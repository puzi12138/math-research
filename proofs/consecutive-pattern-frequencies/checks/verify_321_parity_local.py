"""Recompute the 321 parity certificate and local probabilities by final rank.

Place check_321_endpoint_law.py beside this file and run with Python 3.8 or newer:
    python -B verify_321_parity_local.py
"""

from collections import Counter
from itertools import accumulate
from math import comb, exp, log, pi, sqrt

from check_321_endpoint_law import DENOMINATOR, LOWER_NUMERATOR, joint_rows, left_counts


def rank_totals(row_two, row_three, limit):
    totals = [1, 1, sum(row_two), sum(row_three)]
    previous, current = row_two, row_three
    for _ in range(4, limit + 1):
        previous, current = current, [sum(current), 0, *accumulate(previous)]
        totals.append(sum(current))
    return totals


def rank_certificate():
    totals = rank_totals([1, 1], [2, 0, 1], 241)
    marked = rank_totals([1, 0], [1, 0, 1], 241)
    assert (totals, marked) == left_counts(241)
    quotients = []
    for side in ("lower", "upper"):
        if side == "lower":
            constant = -LOWER_NUMERATOR
            residual = [DENOMINATOR * b + constant * a for a, b in zip(totals, marked)]
        else:
            constant = LOWER_NUMERATOR + 1
            residual = [constant * a - DENOMINATOR * b for a, b in zip(totals, marked)]
        for base in (240, 241):
            deficit = max(0, -constant) if base % 2 == 0 else 0
            for m in range((base - 1) % 2, base - 1, 2):
                ways = comb((base + m - 1) // 2, m)
                deficit += ways * max(0, -residual[m])
            assert residual[base - 1] >= deficit > 0
            quotients.append(residual[base - 1] // deficit)
    assert quotients == [21184, 1070, 362, 226]
    print("Certificate quotients from final ranks:", *quotients)


def next_states(two_earlier, previous):
    # At final rank one a new minimum appends a singleton. A final pair adds none.
    trailing_one = Counter()
    for table in previous:
        for (s, left), count in table.items():
            trailing_one[s + 1, left] += count
    result = [trailing_one, Counter()]
    running = Counter()
    for table in two_earlier:
        running.update(table)
        result.append(running.copy())
    return result


def positive_w(x):
    """Solve w + log(w) = log(x) for the table, where x is at least 100."""
    log_x = log(x)
    w = log_x - log(log_x)
    for _ in range(8):
        w -= (w + log(w) - log_x) * w / (1 + w)
    return w


def gaussian_error(n, counts, total):
    center = n / positive_w(2 * n)
    scale = sqrt(2 * n) / log(n)
    weight = (2 * LOWER_NUMERATOR + 1) / (2 * DENOMINATOR)
    assert 0 <= center <= n - 2
    largest = 0.0
    # Include the first unsupported point of each parity beyond each end.
    for j in range(-2, n + 1):
        parity_weight = weight if (n - j) % 2 else 1 - weight
        z = (j - center) / scale
        density = exp(-z * z / 2) / sqrt(2 * pi)
        scaled_mass = scale * (counts[j] / total)
        largest = max(largest, abs(scaled_mass - 2 * parity_weight * density))
    return largest


def main():
    rank_certificate()
    reference = joint_rows(100)
    previous = [Counter({(2, 1): 1}), Counter({(0, 0): 1})]
    current = [Counter({(3, 1): 1, (1, 0): 1}), Counter(), Counter({(1, 1): 1})]
    previous_m = Counter({1: 1, 0: 1})
    print("  n       P(first)        P(last)    P(opposite)   max scaled error")
    for n in range(3, 201):
        if n > 3:
            previous, current = current, next_states(previous, current)
        joint = Counter()
        for rank, table in enumerate(current, 1):
            for (s, left), count in table.items():
                joint[s, left, int(rank == 1)] += count
        if n <= 100:
            assert joint == reference[n], n
        counts_m, counts_n = Counter(), Counter()
        left_total = right_total = 0
        for (s, left, right), count in joint.items():
            assert (s - n) % 2 == 0
            counts_m[s - left] += count
            counts_n[s - left - right] += count
            left_total += left * count
            right_total += right * count
        assert set(counts_n) == set(range(n - 1))
        assert right_total == sum(previous_m.values())
        for j in range(-1, n + 1):
            assert counts_n[j] - counts_m[j] == previous_m[j] - previous_m[j - 1]
        if n in (50, 99, 100, 199, 200):
            total = sum(counts_n.values())
            opposite = sum(count for j, count in counts_n.items() if (n - j) % 2)
            print(f"{n:3}  {left_total/total:.12f}  {right_total/total:.12f}"
                  f"  {opposite/total:.12f}  {gaussian_error(n, counts_n, total):.12f}")
        previous_m = counts_m
    print("All joint counts agree for n=3,...,100. The signed difference holds through n=200.")


if __name__ == "__main__":
    main()
