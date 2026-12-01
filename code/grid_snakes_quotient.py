"""Count grid snakes fixed by board symmetries via their groups of paired cells.

Run with Python 3.10 or later. No dependencies beyond the standard library.
Known maximum lengths and labelled counts: https://oeis.org/A331968 and
https://oeis.org/A331986. See the accompanying proof for the recurrence.
"""

from itertools import product
from time import perf_counter


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def adjacent(first, second):
    return abs(first[0] - second[0]) + abs(first[1] - second[1]) == 1


def count_from_center(center, pairs, target_groups):
    groups = [center, *pairs]
    touches = [0] * len(groups)
    follows = [0] * len(groups)
    for i, left in enumerate(groups):
        for j in range(i):
            edges = sum(adjacent(u, v) for u, v in product(left, groups[j]))
            if edges:
                touches[i] |= 1 << j
                touches[j] |= 1 << i
            if edges == 2:
                follows[i] |= 1 << j
                follows[j] |= 1 << i

    def enough_reachable(tail, available, needed):
        reached = 0
        frontier = follows[tail] & available
        while frontier:
            reached |= frontier
            if reached.bit_count() >= needed:
                return True
            next_frontier = 0
            for vertex in indices(frontier):
                next_frontier |= follows[vertex]
            frontier = next_frontier & available & ~reached
        return False

    def search(tail, available, remaining):
        if remaining == 0:
            return 1
        if available.bit_count() < remaining:
            return 0
        choices = follows[tail] & available
        # Any later group touching this tail would introduce an extra edge.
        next_available = available & ~touches[tail]
        total = 0
        for vertex in indices(choices):
            if remaining >= 6 and remaining % 3 == 0:
                if not enough_reachable(vertex, next_available, remaining - 1):
                    continue
            total += search(vertex, next_available, remaining - 1)
        return total

    return search(0, (1 << len(groups)) - 2, target_groups - 1)


def count_fixed(side, length, transform):
    pairs = []
    centers = []
    for cell in product(range(side), repeat=2):
        other = transform(*cell)
        if cell < other:
            if not adjacent(cell, other):
                pairs.append((cell, other))
            elif length % 2 == 0:
                centers.append((cell, other))
        elif cell == other and length % 2:
            centers.append((cell,))
    return sum(count_from_center(center, pairs, (length + 1) // 2) for center in centers)


def symmetry_counts(side, length, total):
    edge = side - 1
    axis = count_fixed(side, length, lambda x, y: (edge - x, y))
    diagonal = count_fixed(side, length, lambda x, y: (y, x))
    half_turn = count_fixed(side, length, lambda x, y: (edge - x, edge - y))
    # Two axial and two diagonal reflections. Each symmetric snake has
    # just one nonidentity symmetry and lies in an orbit of size four.
    fixed = 2 * axis + 2 * diagonal + half_turn
    if (total + fixed) % 8 or fixed % 4:
        raise RuntimeError("Fixed counts are incompatible with the labelled count")
    return (axis, diagonal, half_turn), ((total + fixed) // 8, fixed // 4)


def main():
    for side, length, total, expected_fixed, expected_classes in [
        (5, 17, 56, (2, 0, 4), (8, 2)),
        (9, 53, 16, (0, 0, 8), (3, 2)),
        (11, 77, 2352, (0, 0, 24), (297, 6)),
        (12, 92, 1152, (0, 0, 0), (144, 0)),
    ]:
        start = perf_counter()
        fixed, classes = symmetry_counts(side, length, total)
        if (fixed, classes) != (expected_fixed, expected_classes):
            raise RuntimeError(f"Unexpected result for n={side}: {fixed}, {classes}")
        print(f"n={side}, length={length}, fixed (one axis, one diagonal, half-turn)"
              f" = {fixed}, classes={classes[0]}, symmetric classes={classes[1]}"
              f" ({perf_counter() - start:.2f} s)")


if __name__ == "__main__":
    main()
