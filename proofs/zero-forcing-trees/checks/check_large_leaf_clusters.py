"""Check the fixed-white-rank argument for large pendant leaf clusters.

Enumerate all labeled simple base graphs of orders 1--4 and all nonempty
sets of distinguished vertices. The base may be disconnected. For each
mark set I, every marked hub has one specified white leaf and every other
extra leaf is blue. Two new leaves at each hub suffice to compute the
conditional counts at any leaf multiplicities >= 2. Counts come from
literal color changes, independently of a spine transfer.
"""
from collections import Counter
from itertools import combinations
from math import comb

from verify_closure import is_forcing


def graph_with_leaves(base, hubs):
    adjacency = list(base) + [0] * (2 * len(hubs))
    for i, hub in enumerate(hubs):
        for vertex in (len(base) + 2 * i, len(base) + 2 * i + 1):
            adjacency[hub] |= 1 << vertex
            adjacency[vertex] = 1 << hub
    return adjacency


def conditional_counts(base, hubs):
    adjacency = graph_with_leaves(base, hubs)
    b, h = len(base), len(hubs)
    full = (1 << len(adjacency)) - 1
    rows = []
    for marks in range(1 << h):
        leaf_mask = sum(1 << (b + 2 * i) for i in range(h) if marks >> i & 1)
        row = [0] * (b + h + 1)
        for centers in range(1 << b):
            if is_forcing(adjacency, full ^ (leaf_mask | centers)):
                row[marks.bit_count() + centers.bit_count()] += 1
        rows.append(row)
    return rows


def scaled_ulc(row, order):
    return all(k * (order-k) * row[k]**2 >=
               (k+1) * (order-k+1) * row[k-1] * row[k+1]
               for k in range(1, len(row)-1))


def surviving_base_counts(base, hubs):
    b = len(base)
    others = [v for v in range(b) if v not in hubs]
    adjacency = [sum(1 << j for j, w in enumerate(others) if base[v] >> w & 1)
                 for v in others]
    full = (1 << len(others)) - 1
    row = [0] * (len(others) + 1)
    for white in range(full + 1):
        if not white or is_forcing(adjacency, full ^ white):
            row[white.bit_count()] += 1
    return row


def audit_graph(base, hubs, stats):
    b, h = len(base), len(hubs)
    hub_mask = sum(1 << v for v in hubs)
    outside_degrees = [(base[v] & ~hub_mask).bit_count() for v in hubs]
    rows = conditional_counts(base, hubs)
    stats["base-and-hub choices"] += 1
    stats["conditional white sets"] += 1 << (b+h)
    for marks, row in enumerate(rows):
        l = marks.bit_count()
        assert row[l] == 1 and not any(row[:l])
        for i in range(h):
            if marks >> i & 1:
                continue
            added = rows[marks | (1 << i)]
            degree = outside_degrees[i]
            for j in range(l, len(row)):
                shifted = added[j+1] if j+1 < len(row) else 0
                assert shifted <= row[j] <= shifted + degree * added[j], (base, hubs, marks, i, j)
                stats["two-rank switch inequalities"] += 1
            for j in range(l+1, len(row)):
                assert row[j] <= b * added[j], (base, hubs, marks, i, j)
                stats["fixed-rank switch inequalities"] += 1

    rem = surviving_base_counts(base, hubs)
    leading = [0] * (b+h+1)
    for j, value in enumerate(rem):
        for t in range(h+1):
            leading[h+j+t] += value * comb(h, t)
    assert leading == rows[-1]
    if not scaled_ulc(rem, b-h):
        return
    stats["eligible base-and-hub choices"] += 1
    bounds = {8*h*b*b, (2*sum(outside_degrees)+1)*(b+h+1)}
    if all(base[v].bit_count() <= 2 for v in hubs):
        bounds.add(4*(b+1)**2)
    # Exact, highly unequal multiplicities also exercise the true total order.
    choices = {sizes for bound in bounds for sizes in
               ((bound,) * h, tuple(bound * (10**(3*i)) for i in range(h)))}
    for sizes in choices:
        row = [0] * (b+h+1)
        for marks, conditional in enumerate(rows):
            weight = 1
            for i, multiplicity in enumerate(sizes):
                if marks >> i & 1:
                    weight *= multiplicity
            for k, value in enumerate(conditional):
                row[k] += weight * value
        assert scaled_ulc(row, b + sum(sizes)), (base, hubs, sizes)
        stats["weighted specializations"] += 1


def main():
    stats = Counter()
    for b in range(1, 5):
        edges = list(combinations(range(b), 2))
        for word in range(1 << len(edges)):
            base = [0] * b
            for i, (v, w) in enumerate(edges):
                if word >> i & 1:
                    base[v] |= 1 << w
                    base[w] |= 1 << v
            for mask in range(1, 1 << b):
                hubs = [v for v in range(b) if mask >> v & 1]
                audit_graph(base, hubs, stats)
    for label, total in stats.items():
        print(f"{label}: {total}")


if __name__ == "__main__":
    main()
