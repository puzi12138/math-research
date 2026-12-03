"""Integer checks for closed triangle arms and centrally joined symmetric snakes."""

from collections import Counter
from itertools import product
import sys


TOP = (186, 99, 221, 181, 109, 203)
NW = (56, 8, 8, 0, 0, 0)
NE = (
    (31, 17, 15, 0, 0, 0),
    (62, 3, 13, 7, 0, 0),
    (63, 1, 9, 7, 0, 0),
    (60, 7, 1, 5, 1, 1),
    (55, 29, 3, 2, 3, 1),
    (47, 25, 7, 4, 2, 1),
)
LOSS = (2, 2, 4, 3, 1, 1)
OLD_CAP = ((-4,-3,-2), (-4,-2,-1), (-4,-3,-1,0), (-3,-2,0,1), (-2,-1,1,2), (-1,0,2,3))
NEW_CAP = ((), (), (-2,-1,0), (-2,0,1,2), (-2,-1,2), (-1,0,2,3))
LANE = ((1,2,3,4,5), (0,1,5), (), (), (), ())
OLD_TOP = (183, 109, 219, 182, 108, 216)


def neighbors(p):
    i, j = p
    return ((i-1,j), (i+1,j), (i,j-1), (i,j+1))


def components(cells):
    unvisited = set(cells)
    while unvisited:
        v = unvisited.pop()
        part = {v}
        stack = [v]
        while stack:
            for u in neighbors(stack.pop()):
                if u in unvisited:
                    unvisited.remove(u)
                    part.add(u)
                    stack.append(u)
        yield part


def arm(n):
    cells = set()
    q = n//3
    for k in range(q):
        d = 1+3*k
        band = [(i,j) for i in range(n-d) for j in (i+d,i+d+1) if j<n]
        if k%2:
            band.reverse()
        if k<q-1:
            connector = (0,d+2) if k%2 else (n-d-3,n-1)
            band = band[:-3]+[connector]
        cells.update(band)
    return cells


def cycle(n, old):
    new = {p for p in old if p[0]>=5}
    for i in range(5):
        new.update((i,j) for j in range(i+1,n) if TOP[j%6] & (1<<i))
    for i in range(6):
        for x in range(6-i):
            if x>i:
                new.discard((i,x))
                if NW[i] & (1<<x):
                    new.add((i,x))
            p = (i,n-1-x)
            new.discard(p)
            if NE[n%6][i] & (1<<x):
                new.add(p)
    return new


def strip_signature(cells):
    strip = {p for p in cells if p[0]<6}
    result = []
    for part in components(strip):
        assert max(len(part.intersection(neighbors(p))) for p in part)<=2
        ports = tuple(sorted(j for i,j in part if i==5 and (6,j) in cells))
        result.append(ports)
    return sorted(result),len(strip)


def check_repeat(caps, lane, masks):
    motif = {(i,x%6) for i,xs in enumerate(caps) for x in (4+s for s in xs)}
    line = {(i,x) for i,xs in enumerate(lane) for x in xs}
    assert not motif & line
    for j,b in enumerate(masks):
        for i in range(6):
            assert bool(b & (1<<i)) == ((i,j) in (motif|line))
    cells = {(i,j) for j in range(-18,31) for i in range(6) if masks[j%6] & (1<<i)}
    cap = {(i,4+x) for i,xs in enumerate(caps) for x in xs}
    found = list(components(cells))
    assert cap in found
    degree = {p:len(cap.intersection(neighbors(p))) for p in cap}
    assert {p for p,d in degree.items() if d==1} == {(5,4),(5,7)}
    assert set(degree.values()) == {1,2}
    if line:
        line_cells = {p for p in cells if (p[0],p[1]%6) in line}
        assert line_cells in found
        assert all(len(line_cells.intersection(neighbors(p)))==2 for p in line_cells if -18<p[1]<30)


def joined(n,k,closed,half_turn):
    N=n-1
    half = closed-{(k-1,k),(k-1,k+1)}
    mirror = ({(N-i,N-j) for i,j in half} if half_turn else {(j,i) for i,j in half})
    return half | mirror | {(k,k)}


def check_board(n, detailed=False):
    old = arm(n)
    C = cycle(n,old)
    assert len(C) == len(old)-LOSS[n%6]
    assert not {p for p in old^C if p[0]>=6}
    before,s0 = strip_signature(old)
    after,s1 = strip_signature(C)
    ends = [x for (x,) in (p for p in before if len(p)==1)]
    assert len(ends)==2
    assert sorted([p for p in before if len(p)==2]+[tuple(ends)])==after
    assert s0-s1==LOSS[n%6]
    assert len(list(components(C)))==1
    assert all(len(C.intersection(neighbors(p)))==2 for p in C)
    q=n//3
    B=2*q*(2*n-3*q-2)+5
    for half_turn in [False,True] if n%2 else [False]:
        ks=[n//2] if half_turn or not detailed else sorted({7,n//2,n-8})
        for k in ks:
            S=joined(n,k,C,half_turn)
            assert len(S)==B-4-2*LOSS[n%6]
            assert len(list(components(S)))==1
            degree={p:len(S.intersection(neighbors(p))) for p in S}
            assert Counter(degree.values())=={1:2,2:len(S)-2}
            other = (n+1-k,n-1-k) if half_turn else (k,k-2)
            assert {p for p,d in degree.items() if d==1}=={(k-2,k),other}
            image = {(n-1-i,n-1-j) if half_turn else (j,i) for i,j in S}
            assert image == S
    if detailed:
        print(n, len(old),len(C),before,after)


def check_four_corner_costs():
    from verify_square_phase_table import CORNER, side_phases
    for n, expected in zip((1,3,5),(132,140,132)):
        sides = side_phases(n, 0)
        totals = []
        for parity in product((0,1),repeat=4):
            total = 0
            for k,(s,c) in enumerate(sides):
                prev_s,prev_c = sides[k-1]
                incoming = (n-8+prev_s*prev_c+3*parity[k-1])%6
                outgoing = (8+s*c+3*parity[k])%6
                total += CORNER[s,c][2*(incoming//3)+outgoing//3][0]
            totals.append(total)
        assert min(totals) == expected
    print('Minimum zero-deficit four-corner charges in the three odd classes: 132, 140, 132.')


if __name__=='__main__':
    check_four_corner_costs()
    check_repeat(OLD_CAP, ((),)*6, OLD_TOP)
    check_repeat(NEW_CAP, LANE, TOP)
    limit = int(sys.argv[1]) if len(sys.argv)>1 else 100
    for n in range(17,limit+1):
        check_board(n,30<=n<=35)
    print(f'All cycle, port, degree, symmetry and length checks passed for 17 <= n <= {limit}.')
