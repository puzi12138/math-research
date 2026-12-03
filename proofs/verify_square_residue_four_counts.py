"""Six-step multiplicities preserving the full signature of the Yang-seed extension."""
from collections import Counter

from verify_square_four_mod_six import occupied
from verify_square_period_six import identity, join, recurrent_sides, sector_graph


def cut(n, x, transpose):
    def mask(t, side):
        points = [(y, t) if side == 0 else (n-1-t, n-1-y) for y in range(8)]
        if transpose:
            points = [(j, i) for i, j in points]
        return sum(int(occupied(n, i, j)) << y for y, (i, j) in enumerate(points))
    return (x % 3, *((mask(x-1, side), mask(x, side)) for side in (0, 1)))


def counts(graph, transpose):
    cuts = [cut(112, x, transpose) for x in range(30, 37)]
    assert cuts[0] == cuts[-1]
    block = identity(cuts[0])
    for s, t in zip(cuts, cuts[1:]):
        [part] = [p for u, p in graph[s] if u == t]
        block = join(block, part)
    assert block is not None and join(block, block) == block
    vector = {(cuts[0], identity(cuts[0])): 1}
    values = [1]
    for k in range(1, 15):
        for _ in range(6):
            following = Counter()
            for (s, wiring), ways in vector.items():
                for t, part in graph[s]:
                    next_pair = join(wiring, part)
                    if next_pair is not None:
                        following[t, next_pair] += ways
            vector = following
        values.append(vector.get((cuts[0], block), 0))
    assert values[:4] == [1, 1, 14, 400]
    assert all(values[k+2] == 28*values[k+1]+16*values[k]
               for k in range(2, len(values)-2))
    return values


if __name__ == '__main__':
    sector = sector_graph(recurrent_sides())
    first, second = counts(sector, False), counts(sector, True)
    assert first == second
    print("Both idempotent seed signatures agree; a1,a2,a3 =", first[1:4])
