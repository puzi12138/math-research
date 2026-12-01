"""Count the three allowed consecutive patterns with exact integer arithmetic.

Run ``python finite_rank_dp.py --check`` to compare with all permutations
through length 9 and display selected larger lengths.  Use ``--sizes`` to
choose other lengths.  The dynamic program uses O(n**3) arithmetic operations
and O(n**2) stored integers up to the largest requested length.
"""

from argparse import ArgumentParser
from itertools import permutations


ZERO = (0, 0, 0, 0)


def extend(states, length):
    """Append one value, keeping the ranks of the last two values.

    Each state stores the number of permutations and total occurrences of
    213, 231 and 321.  Prefix sums over the penultimate rank make each new
    state computable in constant arithmetic operations.
    """
    extended = {}
    for last in range(1, length + 1):
        prefix = [ZERO]
        for previous in range(1, length + 1):
            item = states.get((previous, last), ZERO)
            prefix.append(tuple(prefix[-1][i] + item[i] for i in range(4)))

        for rank in range(1, length + 2):
            if rank > last:
                # 213 requires last < previous < rank.
                total = tuple(prefix[rank - 1][i] - prefix[last][i] for i in range(4))
                if total[0]:
                    extended[last, rank] = (
                        total[0], total[1] + total[0], total[2], total[3]
                    )
            else:
                # 231 has rank <= previous < last; 321 has previous > last.
                first = tuple(prefix[last - 1][i] - prefix[rank - 1][i] for i in range(4))
                second = tuple(prefix[length][i] - prefix[last][i] for i in range(4))
                if first[0] or second[0]:
                    extended[last + 1, rank] = (
                        first[0] + second[0],
                        first[1] + second[1],
                        first[2] + second[2] + first[0],
                        first[3] + second[3] + second[0],
                    )
    return extended


def direct_count(length):
    """Use the definition directly, without using the rank recurrence."""
    totals = [0, 0, 0, 0]
    allowed = {(2, 1, 3): 1, (2, 3, 1): 2, (3, 2, 1): 3}
    for permutation in permutations(range(length)):
        frequencies = [0, 0, 0, 0]
        for i in range(length - 2):
            window = permutation[i : i + 3]
            order = tuple(1 + sum(value > other for other in window) for value in window)
            pattern = allowed.get(order)
            if pattern is None:
                break
            frequencies[pattern] += 1
        else:
            totals[0] += 1
            for i in range(1, 4):
                totals[i] += frequencies[i]
    return tuple(totals)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with all permutations through n=9")
    parser.add_argument("--sizes", type=int, nargs="+", default=[3, 4, 5, 8, 10, 20, 50, 100, 200])
    args = parser.parse_args()
    if min(args.sizes) < 3:
        parser.error("sizes must be at least 3")

    selected = set(args.sizes)
    if args.check:
        selected.update(range(3, 10))
    states = {(1, 2): (1, 0, 0, 0), (2, 1): (1, 0, 0, 0)}
    for length in range(3, max(selected) + 1):
        states = extend(states, length - 1)
        if length not in selected:
            continue
        totals = tuple(sum(item[i] for item in states.values()) for i in range(4))
        count, *occurrences = totals
        denominator = (length - 2) * count
        assert sum(occurrences) == denominator
        assert abs(occurrences[0] - occurrences[1]) <= count
        if args.check and length <= 9:
            assert totals == direct_count(length), (length, totals, direct_count(length))
        probabilities = [f"{value / denominator:.12f}" for value in occurrences]
        print(f"n={length}  count={count}")
        print(f"  213, 231, 321 occurrences = {tuple(occurrences)}")
        print(f"  probabilities = {tuple(probabilities)}")
    if args.check:
        print("Direct enumeration agrees for n=3,...,9.")


if __name__ == "__main__":
    main()
