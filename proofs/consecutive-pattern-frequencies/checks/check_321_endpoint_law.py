"""Check the 321 window law by suffix deletion and direct enumeration.

Run with Python 3.8 or newer:
    python -B check_321_endpoint_law.py
"""

from collections import Counter
from decimal import Decimal, localcontext
from itertools import permutations
from math import comb


LOWER_NUMERATOR = 6412034904721642123379057
DENOMINATOR = 10 ** 25


def extension_count(n, m):
    """Extensions from length m by one singleton and a suffix of pairs."""
    return comb((n + m - 1) // 2, m)


def left_counts(limit):
    # The empty ordinary prefix has first-singleton flag one.
    totals, marked = [1], [1]
    for n in range(1, limit + 1):
        total = int(n % 2 == 0)
        left = 0
        for m in range((n - 1) % 2, n, 2):
            ways = extension_count(n, m)
            total += ways * totals[m]
            left += ways * marked[m]
        totals.append(total)
        marked.append(left)
    return totals, marked


def certify(totals, marked):
    """Return the four integer quotients in the all-length certificate."""
    lower = [DENOMINATOR * b - LOWER_NUMERATOR * a for a, b in zip(totals, marked)]
    upper = [(LOWER_NUMERATOR + 1) * a - DENOMINATOR * b for a, b in zip(totals, marked)]
    quotients = []
    for residual, source in ((lower, -LOWER_NUMERATOR), (upper, LOWER_NUMERATOR + 1)):
        for base in (240, 241):
            pivot = base - 1
            deficit = max(0, -source) if base % 2 == 0 else 0
            for m in range(pivot % 2, pivot, 2):
                deficit += extension_count(base, m) * max(0, -residual[m])
            assert residual[pivot] >= deficit > 0
            quotients.append(residual[pivot] // deficit)
    assert quotients == [21184, 1070, 362, 226]
    return quotients


def joint_rows(limit):
    """Count by (singleton runs, first singleton, last singleton)."""
    rows = [Counter({(0, 1, 0): 1})]
    for n in range(1, limit + 1):
        row = Counter()
        if n % 2 == 0:
            row[0, 0, 0] = 1
        for pairs in range((n - 1) // 2 + 1):
            m = n - 1 - 2 * pairs
            ways = extension_count(n, m)
            for (s, left, _), count in rows[m].items():
                row[s + 1, left, int(pairs == 0)] += ways * count
        rows.append(row)
    return rows


def enumerate_row(n):
    row = Counter()
    for word in permutations(range(n)):
        triples = zip(word, word[1:], word[2:])
        if not all(b < a < c or c < a < b or c < b < a for a, b, c in triples):
            continue
        ascents = sum(a < b for a, b in zip(word, word[1:]))
        s = n - 2 * ascents
        left = int(word[0] > word[1])
        right = int(word[-2] > word[-1])
        windows = sum(a > b > c for a, b, c in zip(word, word[1:], word[2:]))
        assert windows == s - left - right
        row[s, left, right] += 1
    return row


def main():
    totals, marked = left_counts(241)
    print("Certificate quotients from suffix deletion:", *certify(totals, marked))
    previous_m = Counter({0: 1})  # S - first singleton at length one.
    for n, row in enumerate(joint_rows(100)):
        if n < 2:
            continue
        if n <= 9:
            assert row == enumerate_row(n)
        assert sum(row.values()) == totals[n]
        assert sum(count * left for (_, left, _), count in row.items()) == marked[n]
        assert sum(count * right for (_, _, right), count in row.items()) == totals[n - 1]
        count_m, count_n = Counter(), Counter()
        for (s, left, right), count in row.items():
            count_m[s - left] += count
            count_n[s - left - right] += count
        opposite = sum(count for j, count in count_n.items() if (n - j) % 2)
        assert opposite == marked[n] + totals[n - 1] - 2 * marked[n - 1]
        assert set(count_n) == set(range(n - 1))
        for j in range(-1, n + 1):
            assert count_n[j] - count_m[j] == previous_m[j] - previous_m[j - 1]
        previous_m = count_m
    with localcontext() as context:
        context.prec = 65
        probability = Decimal(opposite) / Decimal(totals[100])
        print(f"Opposite parity at n=100: {opposite}/{totals[100]}")
        print(f"To twelve decimal places: {probability:.12f}")
        assert f"{probability:.12f}" == "0.601270817775"
    print("Direct enumeration agrees through n=9. The exact endpoint identities hold through n=100.")


if __name__ == "__main__":
    main()
