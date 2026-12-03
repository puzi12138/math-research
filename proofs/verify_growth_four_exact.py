"""Rebuild the 40-square witness, its exterior, and both scalar recurrences."""

from collections import Counter, defaultdict
from pathlib import Path
import sys

# These three earlier certificates can also be placed beside this file.
peer = Path(__file__).resolve().parents[2] / "m017-grid-snakes-progress-2" / "outputs"
if peer.is_dir():
    sys.path.append(str(peer))
from verify_square_four_mod_six import occupied, neighbors
from verify_square_period_six import recurrent_sides, sector_graph
from verify_sector_spectrum import six_step, lift


TOP = (
    30,3,29,21,13,27,22,13,11,26,3,29,21,13,11,26,3,29,21,13,
    11,26,3,29,21,13,27,22,13,27,22,12,24,23,13,11,26,3,29,23,
)
MATCH = (
    ((0,2),(4,11),(8,32),(34,36),(40,43)),
    ((1,33),(4,11),(8,36),(40,43)),
)
EXTERIOR = (
    (0,200),(2,4),(8,104),(11,101),(32,34),(36,43),
    (40,201),(108,111),(133,140),(136,143),
)


def component(todo):
    stack = [todo.pop()]
    part = set(stack)
    while stack:
        nearby = todo.intersection(neighbors(*stack.pop()))
        todo.difference_update(nearby)
        part.update(nearby)
        stack.extend(nearby)
    return part


def board_and_cuts():
    n, t, h = 40, 18, 7
    N = n - 1
    cells = {(i,j) for i in range(n) for j in range(n)
             if (bool(TOP[j] >> i & 1) if i < 5 else occupied(n,i,j))}
    assert len(cells) == 1026 and component(cells.copy()) == cells
    degree = {p:len(cells.intersection(neighbors(*p))) for p in cells}
    ends = sorted(p for p,d in degree.items() if d == 1)
    assert set(degree.values()) == {1,2} and ends == [(0,7),(0,28)]
    core = {(i,j) for i in range(h,n-h) for j in range(h,n-h)}
    assert core & cells == {p for p in core if (p[1]-p[0])%3}

    removed, crossings, starts = set(), {}, []
    for sector in range(2):
        def orient(i,j):
            return (j,i) if sector else (i,j)
        def face(side,x,y):
            return orient(y,x) if side == 0 else orient(N-x,N-y)
        def cut(x):
            pairs = []
            for side in (0,1):
                pair = tuple(sum(1<<y for y in range(8) if face(side,col,y) in cells)
                             for col in (x-1,x))
                pairs.append(pair)
            return (x%3,*pairs)
        starts.append(cut(t))
        assert cut(t) == cut(t+6)
        for side in (0,1):
            for x in range(t,t+6):
                removed.update(face(side,x,y) for y in range(h))
            for outside,inside,end in ((t-1,t,0),(t+6,t+5,32)):
                for y in range(h):
                    p,q = face(side,outside,y), face(side,inside,y)
                    if p in cells and q in cells:
                        crossings[p,q] = 100*sector + end + h*side + y
        tracks = set()
        for x in range(t,t+6):
            if orient(6,x) in cells and orient(7,x) in cells:
                tracks.update((x-7,x-6))
        removed.update(orient(i,j) for i,j in core if j-i in tracks)
    removed &= cells
    outside = cells - removed
    assert set(crossings) == {(w,v) for v in removed for w in neighbors(*v) if w in outside}
    ports = defaultdict(list)
    for (p,q),label in crossings.items():
        ports[p].append(label)
    for i,p in enumerate(ends):
        ports[p].append(200+i)
    pairs = []
    while outside:
        part = component(outside)
        pair = sorted(label for p in part for label in ports[p])
        assert len(pair) == 2
        pairs.append(tuple(pair))
    assert tuple(sorted(pairs)) == EXTERIOR
    return starts


def check_gluing():
    edges = EXTERIOR + MATCH[0] + tuple((a+100,b+100) for a,b in MATCH[1])
    adjacency = defaultdict(list)
    for a,b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    seen = {200}
    stack = [200]
    while stack:
        for v in adjacency[stack.pop()]:
            if v not in seen:
                stack.append(v)
                seen.add(v)
    assert set(adjacency) == seen
    assert all(len(adj) == (1 if u in (200,201) else 2) for u,adj in adjacency.items())


def check_series(state, target, blocks, denominator, numerator, expected):
    start, graph = lift(state,blocks)
    finish = (state,target)
    backward = defaultdict(set)
    for u,row in graph.items():
        for v in row:
            backward[v].add(u)
    useful = {finish}
    stack = [finish]
    while stack:
        new = backward[stack.pop()] - useful
        useful.update(new)
        stack.extend(new)
    assert start in useful
    size = len(useful)
    vector = Counter({start:1})
    values = []
    for _ in range(size+len(denominator)+len(numerator)):
        values.append(vector[finish])
        following = Counter()
        for u,ways in vector.items():
            for v,mult in graph[u].items():
                if v in useful:
                    following[v] += ways*mult
        vector = following
    assert values[:len(expected)] == expected
    # A scalar output of a size-dimensional integer transfer satisfies its
    # characteristic recurrence. After the start, so do its fixed differences.
    coefs = [sum(d*values[k-j] for j,d in enumerate(denominator) if j<=k)
             for k in range(len(values))]
    assert coefs == list(numerator) + [0]*(len(values)-len(numerator))
    assert len(values)-max(len(numerator),len(denominator)) >= size
    print(len(graph), "reachable states;", size, "on walks to the target;", expected)


if __name__ == "__main__":
    states = board_and_cuts()
    check_gluing()
    blocks = six_step(sector_graph(recurrent_sides()))
    check_series(states[0],MATCH[0],blocks,(1,-61,40,588,672,-64),
                 (0,0,98,400,360,-32),[0,0,98,6378,385498,23202602])
    check_series(states[1],MATCH[1],blocks,(1,-28,-16),
                 (0,1,-14,-8),[0,1,14,400,11424,326272])
    print("Verified the seed, all exterior incidences, the joined path and both generating functions.")
