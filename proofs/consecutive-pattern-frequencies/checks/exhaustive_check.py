"""Exhaust the original consecutive-pattern avoidance definition for n = 3..10.

Run with: python exhaustive_check.py
The left and right columns count the first and final length-three windows.
For n=3 those two columns refer to the same window.

For every accepted permutation, check the identities from its actual maximal
increasing runs. Compare the entire table indexed by final rank and number of
321 occurrences with the proposed recurrence, initialized by direct
enumeration at n=2 and n=3.
"""

from itertools import permutations


def allowed_pattern(a, b, c):
    """Return the allowed pattern index, or None for a forbidden pattern."""
    if b < a < c:
        return 0
    if c < a < b:
        return 1
    if c < b < a:
        return 2
    return None


def check_increasing_runs(permutation, pattern_counts):
    """Check the three exact identities using the actual maximal runs."""
    run_lengths = []
    start = 0
    for i in range(1, len(permutation)):
        if permutation[i - 1] > permutation[i]:
            run_lengths.append(i - start)
            start = i
    run_lengths.append(len(permutation) - start)

    assert all(length in (1, 2) for length in run_lengths), permutation
    k = run_lengths.count(2)
    s = run_lengths.count(1)
    first_edge_ascending = permutation[0] < permutation[1]
    last_edge_ascending = permutation[-2] < permutation[-1]
    assert pattern_counts[0] == k - first_edge_ascending, permutation
    assert pattern_counts[1] == k - last_edge_ascending, permutation
    assert pattern_counts[2] == s - (run_lengths[0] == 1) - (run_lengths[-1] == 1), permutation


def count_for_length(n):
    total = 0
    occurrences = [0, 0, 0]
    left = [0, 0, 0]
    right = [0, 0, 0]
    # rank_counts[r][m] counts permutations ending at rank r with m occurrences of 321.
    rank_counts = [[0] * (n + 1) for _ in range(n + 1)]

    for permutation in permutations(range(1, n + 1)):
        window_patterns = []
        for i in range(n - 2):
            pattern = allowed_pattern(*permutation[i : i + 3])
            if pattern is None:
                break
            window_patterns.append(pattern)
        else:
            total += 1
            pattern_counts = [window_patterns.count(pattern) for pattern in range(3)]
            check_increasing_runs(permutation, pattern_counts)
            for pattern in range(3):
                occurrences[pattern] += pattern_counts[pattern]
            if window_patterns:
                left[window_patterns[0]] += 1
                right[window_patterns[-1]] += 1
            rank_counts[permutation[-1]][pattern_counts[2]] += 1

    assert sum(occurrences) == (n - 2) * total
    if n >= 3:
        assert sum(left) == total
        assert sum(right) == total
    assert sum(map(sum, rank_counts)) == total
    return total, occurrences, left, right, rank_counts


def add_shifted(destination, source, shift):
    """Add u**shift times a coefficient vector to another vector."""
    for degree, coefficient in enumerate(source):
        destination[degree + shift] += coefficient


def recurrence_table(n, tables):
    """Calculate the proposed polynomial recurrence for every ending rank."""
    table = [[0] * (n + 1) for _ in range(n + 1)]
    add_shifted(table[1], tables[n - 1][1], 1)
    for rank in range(2, n):
        add_shifted(table[1], tables[n - 1][rank], 0)
    for final_rank in range(2, n + 1):
        for rank in range(1, final_rank - 1):
            add_shifted(table[final_rank], tables[n - 2][rank], int(rank == 1))
    return table


def main():
    tables = {2: count_for_length(2)[4]}
    print("n,total,213,231,321,left_213,left_231,left_321,right_213,right_231,right_321")
    for n in range(3, 11):
        total, occurrences, left, right, direct = count_for_length(n)
        if n == 3:
            tables[n] = direct
        else:
            computed = recurrence_table(n, tables)
            for rank in range(1, n + 1):
                for degree in range(n + 1):
                    assert computed[rank][degree] == direct[rank][degree], (
                        n, rank, degree, computed[rank][degree], direct[rank][degree]
                    )
            tables[n] = computed
        row = (n, total, *occurrences, *left, *right)
        print(",".join(map(str, row)), flush=True)


if __name__ == "__main__":
    main()