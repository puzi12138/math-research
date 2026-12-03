"""Integer certificate for independent turns on the side of a longest grid snake.

Run with Python 3.10 or newer, keeping verify_boundary_eight.py in the same
directory. The scripts use only the standard library. Bit zero of a column is
the cell on the exterior side of the board. All counts refer to directed arcs.
"""

from collections import deque

from verify_boundary_eight import COLUMNS, DEPTH, arcs, compatible


def guarded_arcs(states, index, regular):
    """Add the degree information visible at a selected eighth-row cell."""
    bottom = 1 << (DEPTH - 1)
    for source, target, cost, deficit in arcs(states, index, regular):
        a, b = states[source]
        if b & bottom:
            c = states[target][1]
            known = bool(a & bottom) + bool(c & bottom) + bool(b & (bottom >> 1))
            if known > 2:
                continue
            # At most one more neighbour is available, in the ninth row.
            deficit += int(known == 0)
        if deficit <= (0 if regular else 2):
            yield source, target, cost, deficit


def regular_potential(state_count, edges):
    potential = [0] * state_count
    for step in range(1, 16):
        following = potential.copy()
        for source, target, cost in edges:
            value = potential[source] + cost
            if value < following[target]:
                following[target] = value
        if following == potential:
            assert step == 15 and (min(potential), max(potential)) == (-12, 0)
            return potential
        potential = following
    raise AssertionError('The advertised regular potential did not stabilize.')


def has_switch(a, b, c):
    """Can a turn be moved to a vacant cell w in the middle column b?

    Let near denote the column of the old turn v and far the opposite column.
    A 2 by 2 square must contain w and three occupied cells, including v
    diagonally opposite w. Both unused board neighbours of w must be vacant.
    The two common neighbours of v and w are retained. They already supply
    the two occupied neighbours of v in any genuine snake. We require v and
    w to be in rows 0 through 6, so all neighbours of w are visible.
    """
    for y in range(DEPTH - 1):
        row = 1 << y
        if b & row:
            continue
        for dy in (-1, 1):
            if not 0 <= y + dy < DEPTH - 1:
                continue
            adjacent = 1 << (y + dy)
            if not (b & adjacent):
                continue
            if y - dy >= 0 and (b & (1 << (y - dy))):
                continue
            square_side = row | adjacent
            for near, far in ((a, c), (c, a)):
                if (near & square_side) == square_side and not (far & row):
                    return True
    return False


def longest_acyclic_walk(outgoing):
    # Removing sources in topological order also proves absence of cycles.
    incoming = [0] * len(outgoing)
    for options in outgoing:
        for target in options:
            incoming[target] += 1
    queue = deque(i for i, degree in enumerate(incoming) if degree == 0)
    longest = [0] * len(outgoing)
    removed = 0
    while queue:
        source = queue.popleft()
        removed += 1
        for target in outgoing[source]:
            longest[target] = max(longest[target], longest[source] + 1)
            incoming[target] -= 1
            if incoming[target] == 0:
                queue.append(target)
    assert removed == len(outgoing), 'A switch-free zero-slack cycle was found.'
    return max(longest)


def certificate():
    states = [(a, b) for a in COLUMNS for b in COLUMNS if compatible(a, b)]
    index = {pair: i for i, pair in enumerate(states)}
    regular = [(s, t, cost) for s, t, cost, _ in guarded_arcs(states, index, True)]
    assert (len(states), len(regular)) == (44631, 709158)
    potential = regular_potential(len(states), regular)

    # cost is twice the local side energy minus three. For every arc taking
    # part in a genuine snake, cost + 12*deficit >= p(target)-p(source).
    counts = [0, 0, 0]
    maximum_loss = [None, None, None]
    for s, t, cost, deficit in guarded_arcs(states, index, False):
        counts[deficit] += 1
        loss = potential[t] - potential[s] - cost
        previous = maximum_loss[deficit]
        if previous is None or loss > previous:
            maximum_loss[deficit] = loss
    assert counts == [709158, 1682211, 1917480]
    assert maximum_loss == [0, 12, 15]

    outgoing = [[] for _ in states]
    switch_arcs = 0
    for s, t, cost in regular:
        slack = cost + potential[s] - potential[t]
        assert slack >= 0
        if slack == 0:
            a, b = states[s]
            c = states[t][1]
            if has_switch(a, b, c):
                switch_arcs += 1
            else:
                outgoing[s].append(t)
    without_switch = sum(map(len, outgoing))
    assert (switch_arcs, without_switch) == (2407, 4717)
    longest = longest_acyclic_walk(outgoing)
    assert longest == 17

    print('Guarded states:', len(states))
    print('Guarded arcs of deficits 0, 1, 2:', tuple(counts))
    print('Regular potential: 14 strict updates, range [-12,0].')
    print('Maximum loss at deficits 0, 1, 2:', tuple(maximum_loss))
    print('Zero-slack regular arcs:', switch_arcs + without_switch)
    print('With a switch:', switch_arcs, 'without a switch:', without_switch)
    print('Switch-free zero-slack regular graph is acyclic; longest walk:', longest)


if __name__ == '__main__':
    certificate()
