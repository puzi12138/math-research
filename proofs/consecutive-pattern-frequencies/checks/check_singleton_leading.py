"""Check singleton-run counts and the 321 endpoint correction.

Run: python -B check_singleton_leading.py
Requires only the Python standard library. Exact integer recurrences are used
for counts. Only the displayed logarithms and ratios are rounded.
"""

from argparse import ArgumentParser
from collections import Counter
from itertools import permutations
from math import comb, log


def by_suffix(limit):
    """Count permutations by length and number of singleton increasing runs."""
    counts = [Counter() for _ in range(limit + 1)]
    counts[0][0] = 1
    for n in range(1, limit + 1):
        if n % 2 == 0:
            counts[n][0] = 1
        for pairs in range((n - 1) // 2 + 1):
            prefix_length = n - 2 * pairs - 1
            ways = comb(prefix_length + pairs, pairs)
            for singletons, count in counts[prefix_length].items():
                counts[n][singletons + 1] += ways * count
    return counts


def by_last_ranks(limit):
    """Append the new value in all possible ranks, using only its new window."""
    states = {(1, 2, 0): 1, (2, 1, 2): 1}
    rows = {}
    for n in range(2, limit + 1):
        row = Counter()
        for (_, _, singletons), count in states.items():
            row[singletons] += count
        rows[n] = row
        if n == limit:
            break
        next_states = Counter()
        for (previous, last, singletons), count in states.items():
            for rank in range(1, n + 2):
                if last < previous < rank:
                    # A new ascent changes n-2*(number of ascents) by -1.
                    next_states[last, rank, singletons - 1] += count
                elif rank <= previous < last or rank <= last < previous:
                    next_states[last + 1, rank, singletons + 1] += count
        states = next_states
    return rows


def by_definition(n):
    row = Counter()
    total_321 = 0
    for word in permutations(range(n)):
        if all(b < a < c or c < a < b or c < b < a
               for a, b, c in zip(word, word[1:], word[2:])):
            ascents = sum(a < b for a, b in zip(word, word[1:]))
            singletons = n - 2 * ascents
            decreasing = sum(a > b > c for a, b, c in zip(word, word[1:], word[2:]))
            assert decreasing == singletons - (word[0] > word[1]) - (word[-2] > word[-1])
            row[singletons] += 1
            total_321 += decreasing
    return row, total_321


def moments(sizes, check_rows, direct_occurrences):
    # Per last rank: (count, total S, total N321).
    old2 = [(1, 2, 0), (1, 0, 0)]
    old1 = [(2, 4, 1), (0, 0, 0), (1, 1, 0)]
    assert sum(count for _, _, count in old2) == direct_occurrences[2]
    for n in range(3, max(max(sizes), len(check_rows) - 1) + 1):
        if n >= 4:
            ways = sum(a for a, _, _ in old1)
            total_s = sum(b for _, b, _ in old1)
            total_321 = sum(c for _, _, c in old1)
            # A final singleton appends a new minimum. The old final descent
            # contributes a new 321 exactly when the old last rank was 1.
            new = [(ways, total_s + ways, total_321 + old1[0][0])]
            ways = total_s = total_321 = 0
            new.append((0, 0, 0))
            # A final pair (1,j) allows precisely prefix ranks r <= j-2.
            for r, (count, singleton_sum, window_sum) in enumerate(old2, 1):
                ways += count
                total_s += singleton_sum
                total_321 += window_sum + (count if r == 1 else 0)
                new.append((ways, total_s, total_321))
            old2, old1 = old1, new
        ways = sum(a for a, _, _ in old1)
        total_s = sum(b for _, b, _ in old1)
        total_321 = sum(c for _, _, c in old1)
        if n < len(check_rows):
            assert ways == sum(check_rows[n].values())
            assert total_s == sum(s * a for s, a in check_rows[n].items())
        if n in direct_occurrences:
            assert total_321 == direct_occurrences[n], n
        assert 0 <= total_s - total_321 <= 2 * ways
        if n in sizes:
            x = total_s / (n * ways)
            probability = total_321 / ((n - 2) * ways)
            print(f"{n:5} {log(n) * x:15.9f} {log(n) * probability:15.9f}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", nargs="+", type=int, default=[20, 100, 200, 1000])
    args = parser.parse_args()
    if min(args.sizes) < 3:
        parser.error("sizes must be at least 3")
    rows = by_suffix(30)
    rank_rows = by_last_ranks(30)
    for n in range(2, 31):
        assert rows[n] == rank_rows[n], n
    direct_occurrences = {}
    for n in range(2, 10):
        direct_row, direct_occurrences[n] = by_definition(n)
        assert rows[n] == direct_row, n
    for n in range(1, 31):
        assert rows[n][n] == 1, ("all singletons", n)
        assert rows[n][0] == (1 if n % 2 == 0 else 0), ("no singletons", n)
        assert all(s <= n and (n - s) % 2 == 0 for s in rows[n]), n
    print("Full singleton distributions agree for n=2,...,30; exhaustive check n=2,...,9.")
    print("Extreme singleton counts and parity agree for n=1,...,30.")
    print("    n   (log n) E[S]/n  (log n) p(321)")
    moments(set(args.sizes), rows, direct_occurrences)


if __name__ == "__main__":
    main()
