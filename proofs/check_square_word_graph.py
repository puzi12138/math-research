"""Finite checks on the bijection, symmetry actions, and track contraction."""

from collections import defaultdict
from itertools import combinations
from random import Random


def adjacent(cell, board):
    i, j = cell
    return {(i-1, j), (i+1, j), (i, j-1), (i, j+1)} & board


def coords(cell, top):
    i, j = cell
    x, y = j-i, i+j-top
    return abs(x), top-abs(y), (x > 0)-(x < 0), (y > 0)-(y < 0)


def check_coordinates(top):
    board = {(i, j) for i in range(top+1) for j in range(top+1)}
    real = {coords(cell, top): cell for cell in board}
    assert len(real) == (top+1)**2
    for p in range(top+1):
        for q in range(p, top+1, 2):
            for sx in ((-1, 1) if p else (0,)):
                for sy in ((-1, 1) if q < top else (0,)):
                    i, j = real[p, q, sx, sy]
                    assert (q-p)//2 == min(i, j, top-i, top-j)
                    assert real[p, q, -sx, sy] == (j, i)
                    assert real[p, q, sx, -sy] == (top-j, top-i)
                    assert real[p, q, -sx, -sy] == (top-i, top-j)
                    neighbours = set()
                    for dx in (-1, 1):
                        for dy in (-1, 1):
                            x, y = sx*p+dx, sy*(top-q)+dy
                            other = real.get((abs(x), top-abs(y),
                                              (x > 0)-(x < 0), (y > 0)-(y < 0)))
                            if other is not None:
                                neighbours.add(other)
                    assert neighbours == adjacent((i, j), board)


def edge(u, v):
    return (u, v) if u < v else (v, u)


def check_contraction(board, depth, first, template, changed, frame, residue):
    selected = (template ^ changed) | frame
    keep = {u for u in board if depth[u] <= first} | changed
    for u in changed:
        keep.update(adjacent(u, board))
    retained = keep & selected
    target = {edge(u,v) for u in retained for v in adjacent(u, retained)}
    tracks = defaultdict(list)
    for i, j in keep & template:
        x = j-i
        track = x-((x-residue-1) % 3)
        tracks[track].append((i+j, (i,j)))
    for vertices in tracks.values():
        vertices.sort()
        for (y1,u), (y2,v) in zip(vertices, vertices[1:]):
            if y2-y1 >= 2 and u in retained and v in retained:
                target.add(edge(u,v))

    observed = set()
    visited = set(retained)
    for u in retained:
        for w in adjacent(u, selected):
            previous = u
            while w not in retained:
                assert w != u
                visited.add(w)
                onward = adjacent(w, selected) - {previous}
                assert len(onward) == 1
                previous, w = w, next(iter(onward))
            assert w != u
            observed.add(edge(u,w))
    assert visited == selected
    assert target == observed


def main():
    random = Random(230017)
    for top in range(61):
        check_coordinates(top)
    count = 0
    for n in range(4, 16):
        top = n-1
        board = {(i,j) for i in range(n) for j in range(n)}
        depth = {(i,j): min(i,j,top-i,top-j) for i,j in board}
        for first in (1,2):
            core = {u for u in board if depth[u] >= first}
            border = sorted(board-core)
            core_list = sorted(core)
            if n <= 8:
                samples = [set(pair) for k in (0,1,2) for pair in combinations(core_list,k)]
            else:
                samples = [set(random.sample(core_list,random.randint(0,min(10,len(core)))))
                           for _ in range(100)]
            for residue in range(3):
                template = {(i,j) for i,j in core if (j-i) % 3 != residue}
                for changed in samples:
                    frame = {v for v in border if random.randrange(2)}
                    check_contraction(board,depth,first,template,changed,frame,residue)
                    count += 1
    print('Coordinate bijection, four-neighbour identity and three symmetry actions for n=1,...,61.')
    print(f'Exact contracted edges and coverage agreed in all {count} generated configurations.')


if __name__ == '__main__':
    main()
