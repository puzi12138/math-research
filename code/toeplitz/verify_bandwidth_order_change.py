"""Exact small-order checks accompanying the Toeplitz bandwidth-limit note.

All tests use integer polynomial or Gram coefficients. They check finite
identities only; the limiting multiplier is established analytically.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement


@lru_cache(maxsize=None)
def commutator_diagonal(n, i, j):
    """Column entries of [S_i,S_j] on offset i+j, including zero padding."""
    return tuple(
        (int(0 <= k+j < n) - int(0 <= k+i < n)) if 0 <= k+i+j < n else 0
        for k in range(n)
    )


def half_gram(n, pair, other):
    """One entry of the unnormalized Gram of F/2, from shift multiplication."""
    i, j = pair
    k, l = other
    if i+j != k+l:
        return 0
    first = commutator_diagonal(n, i, j)
    second = commutator_diagonal(n, k, l)
    dot = sum(a*b for a, b in zip(first, second))
    assert dot % 2 == 0
    norm = (n-abs(i))*(n-abs(j)) if pair == other else 0
    return norm - dot//2


def mixed(pair):
    return pair[0] > 0 > pair[1]


def check_order_shrink(n, step):
    # Largest admissible bandwidth with n-b>step; smaller ones restrict it.
    b = n-step-1
    labels = list(range(step+1, b+1)) + list(range(-step-1, -b-1, -1))
    def shrink(i):
        return i-step if i > 0 else i+step
    for p, v in combinations_with_replacement(combinations(labels, 2), 2):
        new_p, new_v = tuple(map(shrink, p)), tuple(map(shrink, v))
        difference = half_gram(n, p, v) - half_gram(n-2*step, new_p, new_v)
        diagonal = 2*n-abs(p[0])-abs(p[1])-step if p == v else 0
        interaction = int(mixed(p) and mixed(v) and sum(p) == sum(v))
        assert difference == step*(diagonal-interaction), (n, step, p, v)


def check_corner_layers(m):
    labels = list(range(1, m+1)) + list(range(-1, -m-1, -1))
    def diagonal(depth):
        return 2*m-depth if depth > 0 else -2*m-depth
    for p, v in combinations_with_replacement(combinations(labels, 2), 2):
        actual = half_gram(2*m, tuple(map(diagonal, p)), tuple(map(diagonal, v)))
        total = 0
        for t in range(min(map(abs, (*p, *v)))):
            if p == v:
                total += abs(p[0])+abs(p[1])-2*t-1
            if mixed(p) and mixed(v) and sum(p) == sum(v):
                total -= 1
        assert actual == total, (m, p, v)


def add_minor_product(poly, first, second, coefficient):
    """Expand two minors in x,y; the key is two x indices and two y indices."""
    i, j = first
    k, l = second
    for xi, yi, s in ((i,j,1), (j,i,-1)):
        for xk, yl, t in ((k,l,1), (l,k,-1)):
            key = tuple(sorted((xi,xk))) + tuple(sorted((yi,yl)))
            poly[key] += coefficient*s*t


def check_plucker(lo, hi):
    # Expand difference-lag squares minus sum-lag squares minus the
    # two pure-wedge sums; every coefficient in the result must vanish.
    poly = Counter()
    depths = range(lo, hi+1)
    pairs = [(r,s) for r in depths for s in depths]
    for r,s in pairs:
        for u,v in pairs:
            factor = int(s-r == v-u) - int(r+s == u+v)
            if factor:
                add_minor_product(poly, (r,-s), (u,-v), factor)
    for gap in range(1, hi-lo+1):
        for r in range(lo, hi-gap+1):
            for s in range(lo, hi-gap+1):
                add_minor_product(poly, (r,r+gap), (-s,-s-gap), -2)
    assert not any(poly.values()), (lo, hi)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable verification checks.")
    for n in range(4, 16):
        for k in range(1, (n-2)//2+1):
            check_order_shrink(n, k)
    for m in range(1, 11):
        check_corner_layers(m)
    for start in range(1, 5):
        for end in range(start, 9):
            check_plucker(start, end)
    print("Verified shift-Gram increments through n=15, corner layers through m=10,")
    print("and every polynomial coefficient in the tested Plucker identities.")
