"""Exact five-row and four-corner certificate for 3T(h,w) <= 2hw-h-w+19.

Run with Python 3.10 or later. A set bit denotes an occupied cell. In
each five-cell slice, bit 0 is closest to the exterior of the board.
Only the Python standard library is used.
"""

from collections import Counter
from functools import cache


WIDTH = 5
MASK = (1 << WIDTH) - 1
COLUMNS = range(MASK + 1)


def bit(column, row):
    return (column >> row) & 1


def compatible(left, right):
    """Consecutive slices cannot contain a fully occupied unit square."""
    occupied_in_both = left & right
    return (occupied_in_both & (occupied_in_both >> 1)) == 0


def seam(left, right):
    """Number of empty-empty edges between two adjacent slices."""
    return (MASK & ~(left | right)).bit_count()


def slice_energy(column):
    """Exterior empty incidence and empty-empty edges within one slice."""
    empty = MASK ^ column
    return (empty & 1) + (empty & (empty >> 1)).bit_count()


def first_four_deficit(left, middle, right):
    """Sum 2-degree over selected cells in the outer four rows."""
    deficit = 0
    for row in range(WIDTH - 1):
        if bit(middle, row):
            degree = bit(left, row) + bit(right, row) + bit(middle, row + 1)
            if row > 0:
                degree += bit(middle, row - 1)
            if degree > 2:
                return None
            deficit += 2 - degree
    return deficit


def side_certificate():
    states = [(a, b) for a in COLUMNS for b in COLUMNS if compatible(a, b)]
    transitions = {state: [] for state in states}
    for a, b in states:
        for c in COLUMNS:
            if compatible(b, c):
                deficit = first_four_deficit(a, b, c)
                if deficit is not None:
                    transitions[a, b].append((c, deficit))

    arc_count = sum(map(len, transitions.values()))
    regular_arc_count = sum(
        deficit == 0 for options in transitions.values() for _, deficit in options
    )
    assert (len(states), arc_count, regular_arc_count) == (819, 19120, 5624)

    potential = dict.fromkeys(states, 0)
    for round_number in range(1, 9):
        following = potential.copy()
        for (a, b), options in transitions.items():
            for c, deficit in options:
                cost = slice_energy(b) + seam(b, c) + 2 * deficit - 1
                following[b, c] = min(following[b, c], potential[a, b] + cost)
        if round_number == 8:
            assert following == potential
        potential = following

    assert Counter(potential.values()) == {0: 719, -1: 66, -2: 28, -3: 6}
    # A cyclic endpoint-free pattern attaining mean side energy 1.
    period = (21, 13, 27, 18, 27, 13)
    periodic_energy = 0
    for i, b in enumerate(period):
        a = period[i - 1]
        c = period[(i + 1) % len(period)]
        assert (c, 0) in transitions[a, b]
        periodic_energy += slice_energy(b) + seam(b, c)
    assert periodic_energy == len(period)
    return transitions, potential


def corner_certificate(transitions, potential):
    """Enumerate the upper-right corner, with x increasing leftwards.

    The incoming top side advances from x=6 to x=5. The outgoing right
    side advances from y=5 to y=6, with y increasing downwards. The
    corner consists of 1 <= x,y <= 5. Its two adjacent slices are called
    U (x=6) and V (y=6). The rest of the board can only restrict the
    corner patterns checked here.
    """
    @cache
    def outgoing_seam(row4, row5, last_neighbour):
        # Row 5 remains to be checked. Its last cell sees bit 4 of U.
        # For each exact deficit in row 5, minimize the outgoing seam
        # energy minus the starting potential of the outgoing side.
        best = [None, None, None]
        for v in COLUMNS:
            if not compatible(row5, v):
                continue
            deficit = 0
            for x in range(WIDTH):
                if bit(row5, x):
                    degree = bit(row4, x) + bit(v, x)
                    if x > 0:
                        degree += bit(row5, x - 1)
                    degree += bit(row5, x + 1) if x + 1 < WIDTH else last_neighbour
                    if degree > 2:
                        break
                    deficit += 2 - degree
            else:
                if deficit <= 2:
                    value = seam(row5, v) - potential[row5, v]
                    if best[deficit] is None or value < best[deficit]:
                        best[deficit] = value
        return best

    minimum = [None, None, None]
    prefix_counts = Counter()

    def extend(a, b, column_count, deficit, energy, row4, row5):
        # Appending c certifies degrees in the first four cells of b.
        for c, added_deficit in transitions[a, b]:
            used = deficit + added_deficit
            if used > 2:
                continue
            if column_count < WIDTH:
                extend(
                    b, c, column_count + 1, used,
                    energy + slice_energy(c) + seam(b, c),
                    row4 | (bit(c, 3) << column_count),
                    row5 | (bit(c, 4) << column_count),
                )
            else:
                # c is now U, outside the corner. The incoming side
                # already charged seam(U,b); its final state is (U,b).
                prefix_counts[used] += 1
                incoming_value = energy + potential[c, b]
                for last_deficit, tail in enumerate(outgoing_seam(row4, row5, bit(c, 4))):
                    total_deficit = used + last_deficit
                    if total_deficit <= 2 and tail is not None:
                        value = incoming_value + tail
                        if minimum[total_deficit] is None or value < minimum[total_deficit]:
                            minimum[total_deficit] = value

    for first in COLUMNS:
        # The x=0 neighbour is exterior. All empty cells of x=1 have
        # one exterior incidence there, including the corner cell.
        initial_energy = slice_energy(first) + (MASK ^ first).bit_count()
        extend(0, first, 1, 0, initial_energy, bit(first, 3), bit(first, 4))

    assert prefix_counts == {0: 72628, 1: 725368, 2: 3382534}
    assert minimum == [6, 4, 3]
    return minimum


if __name__ == "__main__":
    transitions, potential = side_certificate()
    minimum = corner_certificate(transitions, potential)
    print("819 states; 19120 arcs, 5624 endpoint-free; potential fixed at round 7.")
    print("Minimum of corrected corner energy at deficits 0, 1, 2:", minimum)
    print("Verified rectangle bound for h,w >= 11: 3T(h,w) <= 2hw-h-w+19.")
