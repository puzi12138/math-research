"""Check the four corner improvements for the even half-turn and odd diagonal paths."""
from itertools import pairwise


STEPS = {"R": (1, 0), "L": (-1, 0), "D": (0, 1), "U": (0, -1)}
TIP = {5: "URUULUURRDRRUR", 6: "UURRUULLUURRRDRRUR"}


def neighbours(cell):
    x, y = cell
    return {(x + dx, y + dy) for dx, dy in STEPS.values()}


def triangle_arm(length, improve):
    walk = []
    for index, t in enumerate(range(length, 0, -3)):
        band = []
        for x in range(t + 1):
            band.append((x, t - x))
            if x < t:
                band.append((x, t - x - 1))
        if index % 2:
            band.reverse()
        if t > 3:
            connector = (0, t - 2) if index % 2 else (t - 2, 0)
            band = band[:-3] + [connector]
        walk.extend(band)
    a = {0: 6, 1: None, 2: 5}[length % 3]
    if improve and a is not None:
        assert length >= a
        pivot = next(i for i, v in enumerate(walk) if sum(v) <= a)
        tail = [(0, a)]
        for letter in TIP[a]:
            x, y = tail[-1]
            dx, dy = STEPS[letter]
            tail.append((x + dx, y + dy))
        if walk[pivot] == (a, 0):
            tail = [(y, x) for x, y in tail]
        assert tail[0] == walk[pivot] and len(tail) == len(walk) - pivot + 1
        assert all(x >= 0 and y >= 0 and x + y <= a for x, y in tail)
        walk[pivot:] = tail
    return walk


def half_turn_rectangle(n):
    """The old central band with two improved triangle arms and two central-corner reroutings."""
    last_i, last_j = n - 2, n - 1
    turn = lambda v: (last_i - v[0], last_j - v[1])
    central = [(i, j) for i in range(n - 1) for j in (i, i + 1)]
    arm = [(x, last_j - y) for x, y in triangle_arm(n - 4, True)]
    walk = arm[::-1] + [(0, 2)] + central[3:-3] + [turn((0, 2))] + [turn(v) for v in arm]
    old = [(0, 2), (1, 2), (2, 2)]
    new = [(0, 2), (0, 1), (0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
    for before, after in ((old, new), ([turn(v) for v in old[::-1]], [turn(v) for v in new[::-1]])):
        index = walk.index(before[0])
        assert walk[index:index + len(before)] == before
        walk[index:index + len(before)] = after
    assert walk == [turn(v) for v in walk[::-1]]
    assert 3 * len(walk) == 2 * n * n - 6 * n + (42, 40, 34)[n % 3]
    return walk


def diagonal_square(n):
    arm = [(x, n - 1 - y) for x, y in triangle_arm(n - 2, True)]
    walk = arm[::-1] + [(0, 0)] + [(j, i) for i, j in arm]
    q = n // 3
    assert len(walk) == 2 * q * (2 * n - 3 * q - 2) + 5 + 2 * (n % 3 != 0)
    return walk


def unrestricted_third_class(n):
    assert n % 3 == 2
    R, N = n - 2, n - 1
    up = [(x, N-y) for x, y in triangle_arm(n - 2, True)]
    low = [(R-y, x) for x, y in triangle_arm(n - 3, True)]
    walk = up[::-1] + [(0, 0)] + low
    old = [(2, 0), (2, 1), (2, 2)]
    new = [(2, 0), (1, 0), (0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
    local = [(R-i, N-j) for i, j in walk]
    if local.index(old[0]) > local.index(old[-1]):
        old.reverse()
        new.reverse()
    at = local.index(old[0])
    assert local[at:at+3] == old
    local[at:at+3] = new
    walk = [(R-x, N-y) for x, y in local]
    assert len(walk) == len(half_turn_rectangle(n)) + 1
    return walk


def verify_walk(walk, h, w):
    cells = set(walk)
    assert len(cells) == len(walk)
    assert all(0 <= i < h and 0 <= j < w for i, j in walk)
    assert all(b in neighbours(a) for a, b in pairwise(walk))
    assert all(neighbours(v) & cells == set(walk[max(0, i-1):i] + walk[i+1:i+2])
               for i, v in enumerate(walk))
    assert {i for i, _ in cells} == set(range(h))
    assert {j for _, j in cells} == set(range(w))


def check_corner_phases(n):
    """Identify the four local templates from actual coordinates at each corner."""
    h, w = n - 1, n
    maps = (lambda x, y: (y, x), lambda x, y: (x, w - 1 - y),
            lambda x, y: (h - 1 - y, w - 1 - x), lambda x, y: (h - 1 - x, y))
    corner_costs = {1: (34, 31, 31), -1: (30, 32, 34)}
    phases = []
    for coordinates in maps:
        def is_vacant(x, y):
            i, j = coordinates(x, y)
            return (j - i) % 3 == 2
        matches = [(sign, c) for sign in (-1, 1) for c in range(3)
                   if all(is_vacant(x, y) == ((y - sign*x - c) % 3 == 0)
                          for x in range(3) for y in range(3))]
        assert len(matches) == 1
        phases.extend(matches)
    assert phases == [(1, 1), (-1, n % 3)] * 2
    total = sum(corner_costs[sign][c] for sign, c in phases)
    assert total == (122, 126, 130)[n % 3]
    upper = 104 - total // 2
    rounded = next(r for r in range(upper, upper - 6, -1) if (2*n*n + r) % 6 == 0)
    assert rounded == (42, 40, 34)[n % 3]
    all_costs = []
    for first_c in range(3):
        phases = []
        for coordinates in maps:
            def empty_in_rectangle(x, y):
                i, j = coordinates(x, y)
                return (j - i + first_c) % 3 == 0
            (phase,) = [(sign, c) for sign in (-1, 1) for c in range(3)
                        if all(empty_in_rectangle(x, y) == ((y-sign*x-c) % 3 == 0)
                               for x in range(3) for y in range(3))]
            phases.append(phase)
        all_costs.append(sum(corner_costs[sign][c] for sign, c in phases))
    assert tuple(all_costs) == ((131, 122, 131), (129, 126, 129), (127, 130, 127))[n % 3]


def check_small_exclusions():
    # Niu, Theorem 2, Tables 1-3. Only the below-onset entries queried here are needed.
    formulas = {4: (8, (1, 4, 6)), 5: (22, (2, 5, 8, 11, 14, 17, 21)),
                6: (15, (2, 6, 10, 14)), 7: (26, (3, 7, 12, 16, 20, 24)),
                8: (39, (3, 8, 13, 18, 23, 28, 32, 38)), 9: (22, (4, 9, 16, 21))}
    early = {(5, 12): 40, (10, 22): 139, (10, 23): 145}
    axial = []
    for n in range(11, 24):
        half = n // 2 - 1
        if (half, n) in early:
            best = early[half, n]
        else:
            shift, offsets = formulas[half]
            q, r = divmod(n, len(offsets))
            best = q*shift + offsets[r]
        axial.append(2*best + 2)
        assert axial[-1] < len(half_turn_rectangle(n))
    assert axial == [62, 82, 88, 112, 120, 146, 154, 184, 194, 230, 240, 280, 292]
    known_rectangles = (71, 86, 100, 115)
    assert [len(half_turn_rectangle(n)) for n in range(11, 15)] == [
        maximum - maximum % 2 for maximum in known_rectangles]


if __name__ == "__main__":
    check_small_exclusions()
    assert (182 - 1 - 29) // 8 == 19 and 3*(42-38) + 6 == 18
    assert (110 - 1 - 29) // 8 == 10 and 3*(42-41) + 6 == 9
    for n in range(11, 151):
        verify_walk(half_turn_rectangle(n), n - 1, n)
        verify_walk(diagonal_square(n), n, n)
        check_corner_phases(n)
        if n >= 15 and n % 3 == 2:
            verify_walk(unrestricted_third_class(n), n-1, n)
    for n in range(11, 24):
        print(n, len(half_turn_rectangle(n)), len(diagonal_square(n)))
    print("Verified both constructions, the four rectangular phases, and finite exclusions.")
