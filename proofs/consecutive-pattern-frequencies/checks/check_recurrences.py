"""Cross-check published counts and the marked last-rank recurrence.

Run ``python -B check_recurrences.py``.  For every n=2,...,20 and each
last rank j, compare every coefficient of the polynomial marking 321 windows
against a separate recurrence on the last two ranks.  For every
n=2,...,100, compare the rank DP with Kitaev's count recurrence.
All comparisons use exact integers.
"""

from collections import defaultdict
from math import comb

from finite_rank_dp import extend


def extend_marked(states, length):
    """Append a value by its new rank, tracking the number of 321 windows."""
    result = defaultdict(int)
    for (previous, last, degree), count in states.items():
        for rank in range(1, length + 2):
            if rank > last and last < previous < rank:
                result[last, rank, degree] += count
            elif rank <= last and rank <= previous < last:
                result[last + 1, rank, degree] += count
            elif rank <= last < previous:
                result[last + 1, rank, degree + 1] += count
    return result


def proof_recurrence(length, previous, two_previous):
    """Compute the marked last-rank recurrence using (rank, degree) keys."""
    result = defaultdict(int)
    for (rank, degree), count in previous.items():
        result[1, degree + (rank == 1)] += count
    for (rank, degree), count in two_previous.items():
        for final_rank in range(rank + 2, length + 1):
            result[final_rank, degree + (rank == 1)] += count
    return result


def kitaev_counts(limit):
    """Evaluate Kitaev's recurrence, including its even-length term."""
    counts = [1, 1]
    for n in range(2, limit + 1):
        count = int(n % 2 == 0)
        for i in range((n - 1) // 2 + 1):
            count += comb(n - i - 1, i) * counts[n - 2 * i - 1]
        counts.append(count)
    return counts


def main():
    marked_limit = 20
    count_limit = 100
    kitaev = kitaev_counts(count_limit)
    rank_states = {(1, 2): (1, 0, 0, 0), (2, 1): (1, 0, 0, 0)}
    marked_states = {(1, 2, 0): 1, (2, 1, 0): 1}
    proof_tables = {
        2: {(1, 0): 1, (2, 0): 1},
        3: {(1, 0): 1, (1, 1): 1, (3, 0): 1},
    }

    for n in range(2, count_limit + 1):
        if n > 2:
            rank_states = extend(rank_states, n - 1)
        total = sum(item[0] for item in rank_states.values())
        assert total == kitaev[n], (n, total, kitaev[n])

        if n > marked_limit:
            continue
        if n > 2:
            marked_states = extend_marked(marked_states, n - 1)
        by_last = defaultdict(int)
        for (_, last, degree), count in marked_states.items():
            by_last[last, degree] += count
        if n >= 4:
            proof_tables[n] = proof_recurrence(n, proof_tables[n - 1], proof_tables[n - 2])
        for last in range(1, n + 1):
            for degree in range(n - 1):
                actual = by_last.get((last, degree), 0)
                proposed = proof_tables[n].get((last, degree), 0)
                assert actual == proposed, (n, last, degree, actual, proposed)

        marked_total = sum(by_last.values())
        marked_occurrences = sum(degree * count for (_, degree), count in by_last.items())
        occurrences = sum(item[3] for item in rank_states.values())
        assert (marked_total, marked_occurrences) == (total, occurrences), n

    print(f"Kitaev counts agree with the last-two-ranks DP for every n=2,...,{count_limit}.")
    print(f"Every marked coefficient for each last rank agrees for every n=2,...,{marked_limit}.")
    print(f"Marked totals and 321 occurrence totals also agree for n=2,...,{marked_limit}.")
    print(f"a_100 = {kitaev[100]}")


if __name__ == "__main__":
    main()
