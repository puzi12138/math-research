"""Explicit square snakes with B_n+6+[3 divides n] cells for n >= 15.

The formulas construct placements directly. No optimization package is used.
Positive X moves right and positive Y moves down in the triangle word.
"""
from itertools import pairwise

MOVES = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
ENDS = {5: "URUULUURRDRRUR", 6: "UURRUULLUURRRDRRUR"}

# Each tuple gives the two unchanged ports, then the replacement inner walk.
CORNER = {
    (0, "SE"): (7, [
        ((6, 1), (4, 3), [(5, 1), (5, 0), (4, 0), (3, 0), (2, 0),
                         (1, 0), (0, 0), (0, 1), (0, 2), (1, 2),
                         (2, 2), (3, 2), (4, 2)]),
        ((3, 4), (1, 6), [(2, 4), (1, 4), (0, 4), (0, 5), (0, 6)])]),
    (1, "NW"): (4, [
        ((1, 3), (2, 2), [(0, 3), (0, 2), (0, 1), (0, 0),
                         (1, 0), (2, 0), (2, 1)])]),
    (1, "SE"): (4, [
        ((2, 2), (0, 4), [(2, 1), (2, 0), (1, 0), (0, 0),
                         (0, 1), (0, 2), (0, 3)])]),
}


def triangle_word(a):
    result = [(0, a)]
    for move in ENDS[a]:
        dx, dy = MOVES[move]
        x, y = result[-1]
        result.append((x + dx, y + dy))
    assert all(x >= 0 and y >= 0 and x+y <= a for x, y in result)
    return result


def old_arm(length):
    bands = list(range(length, 0, -3))
    result = []
    for k, t in enumerate(bands):
        strip = []
        for x in range(t + 1):
            strip.append((x, t - x))
            if x < t:
                strip.append((x, t - x - 1))
        if k % 2:
            strip.reverse()
        if k + 1 < len(bands):
            connector = (0, t - 2) if k % 2 else (t - 2, 0)
            strip = strip[:-3] + [connector]
        result.extend(strip)
    return result


def improved_arm(length):
    a = {0: 6, 1: None, 2: 5}[length % 3]
    path = old_arm(length)
    if a is None:
        return path
    cut = next(k for k, p in enumerate(path) if sum(p) <= a)
    old_tail = path[cut:]
    assert all(sum(p) <= a for p in old_tail)
    tail = triangle_word(a)
    if old_tail[0] == (a, 0):
        tail = [(y, x) for x, y in tail]
    assert tail[0] == old_tail[0] and len(tail) == len(old_tail) + 1
    return path[:cut] + tail


def add_corners(n, phase, walk):
    N = n-1
    for (c, name), (a, replacements) in CORNER.items():
        if phase != c:
            continue
        to_local = (lambda p: p) if name == "NW" else (lambda p: (N-p[0], N-p[1]))
        local = [to_local(point) for point in walk]
        for left, right, inside in replacements:
            i, j = local.index(left), local.index(right)
            if i > j:
                i, j = j, i
                inside = list(reversed(inside))
            assert all(sum(p) < a for p in local[i+1:j])
            local[i+1:j] = inside
        walk = [to_local(point) for point in local]
    return walk


def construct(n):
    if n < 15:
        raise ValueError("The uniform four-corner construction requires n >= 15.")
    N = n - 1
    phase = int(n % 3 == 0)
    lu, ll = n-2-phase, n-2+phase
    up = [(x, N-y) for x, y in improved_arm(lu)]
    low = [(N-y, x) for x, y in improved_arm(ll)]
    combined = list(reversed(up)) + [(0, phase)] + low[2*phase:]
    return add_corners(n, phase, combined)


def check(n, walk):
    score = 2*(n//3)*(2*n-3*(n//3)-2)+5+6+int(n%3==0)
    assert len(walk) == len(set(walk)) == score, (n, len(walk), score)
    assert all(0 <= x < n and 0 <= y < n for x, y in walk), n
    assert all(abs(x-xx)+abs(y-yy) == 1 for (x,y),(xx,yy) in pairwise(walk)), n
    pos = {p: i for i, p in enumerate(walk)}
    for i, (x,y) in enumerate(walk):
        for dx,dy in MOVES.values():
            j = pos.get((x+dx,y+dy))
            if j is not None:
                assert abs(i-j) == 1, (n, (x,y), (x+dx,y+dy))


if __name__ == "__main__":
    import sys
    sizes = list(map(int, sys.argv[1:])) or list(range(15, 121))
    if min(sizes) < 15:
        sys.exit("Use side lengths n >= 15. Published exact values cover 11 through 14.")
    for n in sizes:
        check(n, construct(n))
    print(f"Verified the induced path and stated length at {len(sizes)} board sizes.")
