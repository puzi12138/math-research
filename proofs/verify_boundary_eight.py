"""Exact eight-row boundary certificate for induced paths in grid rectangles.

Run with Python 3.10 or newer. Bit 0 of each column is the exterior row.
Masks and path costs use only integers. No third-party packages are needed.
"""

from collections import Counter


DEPTH = 8
FULL = (1 << DEPTH) - 1
OUTER = (1 << (DEPTH - 1)) - 1
COLUMNS = range(FULL + 1)


def compatible(a, b):
    both = a & b
    return not (both & (both >> 1))


def slice_energy(b, c):
    """Exterior vacant side, vacant edges in b and across the seam to c."""
    vacant = FULL ^ b
    return (vacant & 1) + (vacant & (vacant >> 1)).bit_count() + (vacant & ~c).bit_count()


def arcs(states, index, regular):
    """Generate exactly the locally admissible arcs of deficit 0, or at most 2.

    For an occupied cell of b in rows 0,...,6, the three already known
    possible neighbours are represented by a, b<<1 and b>>1. The fourth
    possible neighbour is in c. The bottom row is exempt from degree tests.
    """
    for s, (a, b) in enumerate(states):
        selected = b & OUTER
        up, down = b << 1, b >> 1
        if selected & a & up & down:
            continue
        zero = selected & ~(a | up | down)
        one = selected & (a ^ up ^ down)
        if regular:
            if zero:
                continue
            required = one
            free = FULL ^ selected
        else:
            # Cells with two known neighbours force a zero in c.
            required = 0
            free = FULL & (~selected | zero | one)
        subset = free
        while True:
            c = required | subset
            if compatible(b, c):
                deficit = 2 * zero.bit_count() + one.bit_count() - (c & (zero | one)).bit_count()
                if deficit <= 2:
                    yield s, index[b, c], 2 * slice_energy(b, c) - 3, deficit
            if subset == 0:
                break
            subset = (subset - 1) & free


def certificate():
    states = [(a, b) for a in COLUMNS for b in COLUMNS if compatible(a, b)]
    index = {pair: s for s, pair in enumerate(states)}
    regular_arcs = [(s, t, cost) for s, t, cost, deficit in arcs(states, index, True)]
    assert (len(states), len(regular_arcs)) == (44631, 792856)

    potential = [0] * len(states)
    for step in range(1, 20):
        following = potential.copy()
        for s, t, cost in regular_arcs:
            value = potential[s] + cost
            if value < following[t]:
                following[t] = value
        if following == potential:
            break
        potential = following
    assert step == 19 and following == potential
    assert (min(potential), max(potential)) == (-13, 0)

    counts = Counter()
    violation = [None, None, None]
    for s, t, cost, deficit in arcs(states, index, False):
        counts[deficit] += 1
        loss = potential[t] - potential[s] - cost
        if violation[deficit] is None or loss > violation[deficit]:
            violation[deficit] = loss
    assert violation[0] == 0 and counts[0] == len(regular_arcs)
    penalty = max(violation[1], (violation[2] + 1) // 2)
    assert tuple(counts[i] for i in range(3)) == (792856, 1790548, 1953476)
    assert tuple(violation) == (0, 13, 16) and penalty == 13

    # An optimal cyclic pattern in the local relaxation. Its six bottom
    # rows continue as the same diagonal pattern at every further depth.
    period = (183, 109, 219, 182, 108, 216)
    periodic_costs = []
    for j, b in enumerate(period):
        a, c = period[j - 1], period[(j + 1) % len(period)]
        assert compatible(a, b) and compatible(b, c)
        for y in range(DEPTH - 1):
            if b & (1 << y):
                degree = sum((mask >> y) & 1 for mask in (a, c, b << 1, b >> 1))
                assert degree == 2
        periodic_costs.append(slice_energy(b, c))
    assert periodic_costs == [0, 0, 0, 2, 4, 3]
    assert 2 * sum(periodic_costs) == 3 * len(period)

    print('Number of states:', len(states))
    print('Arcs of deficits 0, 1, 2:', tuple(counts[i] for i in range(3)))
    print('Strict potential updates:', step - 1, 'with range', (min(potential), max(potential)))
    print('Maximum of p(t)-p(s)-(2e-3) at deficits 0, 1, 2:', tuple(violation))
    print('Endpoint penalty:', penalty)
    print('Period-six witness has costs', periodic_costs, 'and mean 3/2.')
    # Two full horizontal strips and the middle h-16 slices on each vertical
    # side give 2(h+w)-32 steps, with at most four potential drops and two
    # endpoint deficits. Divide the resulting doubled energy bound by two.
    energy_allowance = (3 * 32 + 4 * 13 + 2 * penalty) // 2
    assert energy_allowance == 87
    print('For h,w >= 17: 3T(h,w) <= 2hw-2h-2w+86.')
    return states, index, potential, penalty


if __name__ == '__main__':
    certificate()
