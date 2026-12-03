"""Rebuild the tight eight-row graph used by the compact count recurrence.

Run with Python, NumPy and SciPy.  The included rectangular mask generator
constructs all arcs afresh.  No saved component list or price table is read.
"""

from collections import deque

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

def make_arcs(height=8, guard=False):
    order = 1 << height
    masks = np.arange(order, dtype=np.int32)
    ones = np.array([i.bit_count() for i in range(order)], dtype=np.int16)
    both = masks[:, None] & masks[None, :]
    compatible = (both & (both >> 1)) == 0
    indices = np.full((order,order), -1, dtype=np.int32)
    indices[compatible] = np.arange(compatible.sum(), dtype=np.int32)
    begins, ends, weights, deficiencies = [], [], [], []
    for b in range(order):
        # Read in the transpose direction. For a fixed middle mask form a
        # rectangular table indexed independently by masks a and c on its sides.
        possible = masks[compatible[b]]
        size = len(possible)
        valid = np.ones((size,size),dtype=bool)
        deficiency = np.zeros((size,size),dtype=np.int16)
        for y in range(height - 1 + int(guard)):
            if not b & (1 << y): continue
            vertical = int(y > 0 and ((b >> (y-1)) & 1)) + ((b >> (y+1)) & 1)
            front = (possible >> y) & 1
            deg = vertical + front[None,:] + front[:, None]
            valid &= deg <= 2
            if y < height-1:
                deficiency += 2 - deg
            else:
                # A selected cell with known degree zero has deficit at least
                # one regardless of its only unknown neighbour.
                deficiency += deg == 0
        ai,ci = np.nonzero(valid & (deficiency <= 2))
        a,c = possible[ai],possible[ci]
        empty = (order-1) ^ b
        along = int(not (b & 1)) + int(ones[empty & (empty>>1)])
        w = along + ones[empty & ((order-1)^c)]
        begins.append(indices[a,b]); ends.append(indices[b,c]); weights.append(w)
        deficiencies.append(deficiency[ai,ci])
    return list(zip(*np.nonzero(compatible))), tuple(np.concatenate(batch) for batch in (begins,ends,weights,deficiencies))


def potential(n, arcs, numerator=3, denominator=2, surcharge=None, max_rounds=60):
    a,b,w,d = arcs
    if surcharge is None:
        keep = d == 0
        a,b,w = a[keep],b[keep],w[keep]
    else:
        w = w*denominator + surcharge*d - numerator
    if surcharge is None:
        w = denominator*w - numerator
    p = np.zeros(n,dtype=np.int16)
    for t in range(1,max_rounds+1):
        q = p.copy()
        np.minimum.at(q,b,p[a]+w)
        if np.array_equal(p,q):
            assert np.all(p[b] <= p[a]+w)
            return p,t
        p=q
    return None,max_rounds


def condensation(states, arcs, prices):
    source, target, weight, deficit = arcs
    tight = (deficit == 0) & (2 * weight - 3 + prices[source] == prices[target])
    edges = list(zip(source[tight].tolist(), target[tight].tolist()))
    graph = csr_matrix(
        (np.ones(len(edges), dtype=np.uint8), (source[tight], target[tight])),
        shape=(len(states), len(states)),
    )
    count, labels = connected_components(graph, directed=True, connection="strong")
    successors = [set() for _ in range(count)]
    incoming = [0] * count
    critical = set()
    for u, v in edges:
        before, after = labels[u], labels[v]
        if before == after:
            a, b = states[u]
            current_b, c = states[v]
            assert b == current_b
            critical.add((int(a), int(b), int(c)))
        elif after not in successors[before]:
            successors[before].add(after)
            incoming[after] += 1

    depths = [0] * count
    visits = [0] * count
    sizes = np.bincount(labels)
    cyclic_labels = {labels[u] for u, v in edges if labels[u] == labels[v]}
    pending = deque(i for i, degree in enumerate(incoming) if degree == 0)
    visited = 0
    while pending:
        before = pending.popleft()
        visited += 1
        visits[before] += int(before in cyclic_labels)
        for after in successors[before]:
            depths[after] = max(depths[after], depths[before] + 1)
            visits[after] = max(visits[after], visits[before])
            incoming[after] -= 1
            if incoming[after] == 0:
                pending.append(after)
    assert visited == count
    component_sizes = sorted(sizes[i] for i in cyclic_labels)
    return critical, max(depths), len(edges), component_sizes, max(visits)


def confirm_bounds():
    # Coefficients of (1, u, Delta), where u <= Delta.
    one = np.array([1, 0, 0])
    objects = np.array([2, 1, 0])
    irregular = np.array([2, -2, 2])
    intervals = 2 * objects + 2 * irregular + 14 * one
    width = 224 * objects + 22 * irregular + 262 * one
    side = width + 35 * (intervals - one)
    symmetric_intervals = 2 * objects + irregular + 8 * one
    assert side.tolist() == [1489, 110, 184]
    assert (intervals - one).tolist() == [21, -2, 4]
    assert (symmetric_intervals - one).tolist() == [13, 0, 2]
    # Substitute Delta <= 9 + 3d, giving coefficients of (1, d).
    delta = np.array([9, 3])
    const = np.array([1, 0])
    onset = 1490 * const + 294 * delta
    pairs = 21 * const + 4 * delta
    single = 13 * const + 2 * delta
    assert onset.tolist() == [4136, 882]
    assert (44 * pairs).tolist() == [2508, 528]
    assert (9 * single).tolist() == [279, 54]
    assert (44 * pairs + 9 * single).tolist() == [2787, 582]
    # Use the exact residuals to specialize the order and the first valid side.
    residuals = (39, 35, 33, 39, 38, 36)
    cutoffs = tuple(42 - value for value in residuals)
    assert cutoffs == (3, 7, 9, 3, 4, 6)
    halfturn = []
    for residue in (1, 3, 5):
        delta = cutoffs[residue]
        threshold = 1490 + 294*delta
        first = threshold + (residue - threshold) % 6
        exponent = 2*(2*delta+13)
        halfturn.append((first, exponent, 2*exponent))
    assert halfturn == [(3553,54,108), (2373,38,76), (3257,50,100)]
    print("Odd residues: first side, exponent, order at d=0", halfturn)
    print("onset", onset.tolist(), "orders",
          [(44 * pairs).tolist(), (9 * single).tolist(),
           (44 * pairs + 9 * single).tolist()])


def main():
    states, arcs = make_arcs(8, guard=True)
    seven_prices, _ = potential(len(states), arcs, surcharge=7)
    regular_prices, _ = potential(len(states), arcs)
    assert np.bincount(arcs[3]).tolist() == [709158, 1682211, 1917480]
    assert seven_prices is not None and regular_prices is not None
    seven, height, tight_size, sizes, visits = condensation(states, arcs, seven_prices)
    regular, regular_height, regular_tight, regular_sizes, regular_visits = condensation(
        states, arcs, regular_prices
    )
    assert seven == regular == {(c, b, a) for a, b, c in seven}
    assert len(seven) == 90 and sizes == regular_sizes == [33, 33]
    assert (tight_size, height, visits) == (7151, 13, 2)
    assert (regular_tight, regular_height, regular_visits) == (7124, 13, 2)
    print("all-arc coefficient 7: tight arcs, condensation height, cyclic sizes, max visits",
          tight_size, height, sizes, visits)
    print("regular potential: tight arcs, condensation height, cyclic sizes, max visits",
          regular_tight, regular_height, regular_sizes, regular_visits)
    print("common recurrent triples, closed under reversal", len(seven))
    confirm_bounds()


if __name__ == "__main__":
    main()
