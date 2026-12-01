#!/usr/bin/env python3
"""Independently check the structural formulas against color propagation.

Run ``python VERIFY_PROOF.py`` from this directory.  It reads the closure
enumeration in closure_counts_12.json and imports the existing forcing
simulator.  The default checks every initial set in the indicated families,
and checks the three-state polynomial for every stored caterpillar through
12 vertices.  Add ``--extended`` to enumerate all caterpillars at orders 13
and 14 by color propagation, which is substantially slower.

All formulas use vertex labels, not isomorphism classes of subsets.  Each
assertion compares two different representations of the same labeled tree.
The numeric checks are finite and do not replace the accompanying proofs.
"""

from argparse import ArgumentParser
from itertools import product
from json import loads
from math import comb
from pathlib import Path

import verify_closure as closure


def plus(*polynomials):
    size = max(map(len, polynomials), default=0)
    result = [0] * size
    for polynomial in polynomials:
        for index, coefficient in enumerate(polynomial):
            result[index] += coefficient
    return result


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def scale(polynomial, scalar):
    return [scalar * coefficient for coefficient in polynomial]


def shifted(polynomial, degree):
    return [0] * degree + list(polynomial)


def canonical(polynomial, n):
    assert len(polynomial) <= n + 1 or all(x == 0 for x in polynomial[n + 1:])
    return (polynomial + [0] * (n + 1))[:n + 1]


def transfer_count(leaves):
    """Count forcing sets by size via the three-state spine recurrence."""
    u, v, w = [1], [0], [0]
    for leaf_count in leaves:
        if leaf_count == 0:
            a, b, c, d = [0, 1], [1], [0], [0]
        elif leaf_count == 1:
            a, b, c, d = [0, 1, 1], [0], [0, 1], [1]
        else:
            a = shifted([1, 1], leaf_count)
            b = [0]
            c = shifted([leaf_count, leaf_count], leaf_count - 1)
            d = [0]
        u, v, w = (
            plus(multiply(c, u), multiply(plus(c, d), v), multiply(a, w)),
            plus(multiply(a, u), multiply(plus(a, b), v)),
            plus(multiply(plus(b, d), u), multiply(b, w)),
        )
    return canonical(plus(u, v), len(leaves) + sum(leaves))


def direct_white_count(adjacent):
    n = len(adjacent)
    full = (1 << n) - 1
    counts = [0] * (n + 1)
    for white in range(full + 1):
        if closure.is_forcing(adjacent, full ^ white):
            counts[white.bit_count()] += 1
    return counts


def spine_graph(leaves):
    n = len(leaves) + sum(leaves)
    return closure.make_tree(n, tuple(leaves))


def make_skeleton_tree(edges, leaves):
    m = len(leaves)
    n = m + sum(leaves)
    adjacent = [0] * n
    clusters = [[] for _ in leaves]

    def add_edge(u, v):
        adjacent[u] |= 1 << v
        adjacent[v] |= 1 << u

    for u, v in edges:
        add_edge(u, v)
    vertex = m
    for i, leaf_count in enumerate(leaves):
        for _ in range(leaf_count):
            add_edge(i, vertex)
            clusters[i].append(vertex)
            vertex += 1
    return adjacent, clusters


def transversal_choices(edges, leaves, clusters, side):
    """Resource choices for one skeleton bipartition side.

    Clusters use separate resources H_i; centers outside the tested low-leaf
    side have private free resources C_i.  The one-leaf low side has an
    additional private resource P_i.  A bare tested center has no P_i.
    """
    m = len(leaves)
    colors = [-1] * m
    neighbors = [[] for _ in leaves]
    for u, v in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)
    colors[0] = 0
    stack = [0]
    while stack:
        u = stack.pop()
        for v in neighbors[u]:
            if colors[v] == -1:
                colors[v] = 1 - colors[u]
                stack.append(v)
            else:
                assert colors[v] != colors[u]
    assert all(color >= 0 for color in colors)
    assert all(leaves[i] > 0 or all(leaves[j] > 0 for j in neighbors[i])
               for i in range(m))

    # Resource indices H_i, C_i, P_i are pairwise disjoint.
    choices = [0] * (m + sum(leaves))
    for i, leaf_count in enumerate(leaves):
        h = 1 << i
        c = 1 << (m + i)
        p = 1 << (2 * m + i)
        if colors[i] == side and leaf_count <= 1:
            resources = sum(1 << j for j in neighbors[i])
            if leaf_count == 1:
                resources |= p
            choices[i] = resources
            for leaf in clusters[i]:
                choices[leaf] = resources
        else:
            choices[i] = c
            for leaf in clusters[i]:
                choices[leaf] = h
    return choices


def is_transversal(white, choices):
    """Use augmenting paths to test a matching covering all white vertices."""
    resource_owner = {}

    def augment(vertex, seen):
        available = choices[vertex]
        while available:
            resource = available & -available
            available ^= resource
            if resource in seen:
                continue
            seen.add(resource)
            owner = resource_owner.get(resource)
            if owner is None or augment(owner, seen):
                resource_owner[resource] = vertex
                return True
        return False

    while white:
        vertex_bit = white & -white
        white ^= vertex_bit
        if not augment(vertex_bit.bit_length() - 1, set()):
            return False
    return True


def check_parity_matroids(edges, leaves):
    adjacent, clusters = make_skeleton_tree(edges, leaves)
    choices = [transversal_choices(edges, leaves, clusters, side) for side in (0, 1)]
    full = (1 << len(adjacent)) - 1
    for white in range(full + 1):
        matched = all(is_transversal(white, choice) for choice in choices)
        forced = closure.is_forcing(adjacent, full ^ white)
        assert matched == forced, (edges, leaves, white, matched, forced)
    return full + 1


def closed_forest(edges, number_of_nodes):
    parent = list(range(number_of_nodes))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for u, v in edges:
        u, v = find(u), find(v)
        if u == v:
            return False
        parent[u] = v
    return True


def graphic_instance(hub_leaves, gaps):
    """Map white vertices to graph edges for gaps of length at most three."""
    m = len(hub_leaves)
    assert len(gaps) == m - 1 and all(0 <= q <= 3 for q in gaps)
    leaves = []
    hub_positions = []
    gap_positions = []
    for i, leaf_count in enumerate(hub_leaves):
        hub_positions.append(len(leaves))
        leaves.append(leaf_count)
        if i < len(gaps):
            gap_positions.append(list(range(len(leaves), len(leaves) + gaps[i])))
            leaves.extend([0] * gaps[i])
    edges = [(i, i + 1) for i in range(len(leaves) - 1)]
    adjacent, clusters = make_skeleton_tree(edges, leaves)

    # Each zero gap separates two components with separate root vertices.
    next_node = m
    roots = [next_node]
    next_node += 1
    for q in gaps:
        if q == 0:
            roots.append(next_node)
            next_node += 1
        else:
            roots.append(roots[-1])
    graph_edges = {}
    for i, position in enumerate(hub_positions):
        for vertex in clusters[position]:
            graph_edges[vertex] = (i, roots[i])
    for i, positions in enumerate(gap_positions):
        if len(positions) == 1:
            graph_edges[positions[0]] = (i, i + 1)
        elif len(positions) >= 2:
            graph_edges[positions[0]] = (i, next_node)
            graph_edges[positions[-1]] = (next_node, i + 1)
            next_node += 1
    return adjacent, graph_edges, next_node


def check_graphic_class(hub_leaves, gaps):
    adjacent, graph_edges, number_of_nodes = graphic_instance(hub_leaves, gaps)
    full = (1 << len(adjacent)) - 1
    for white in range(full + 1):
        chosen_edges = [edge for vertex, edge in graph_edges.items()
                        if white & (1 << vertex)]
        forest = closed_forest(chosen_edges, number_of_nodes)
        forced = closure.is_forcing(adjacent, full ^ white)
        assert forest == forced, (hub_leaves, gaps, white, forest, forced)
    return full + 1


def double_broom_white(a, b, q):
    base = multiply(multiply([1, a], [1, b]), [comb(q, j) for j in range(q + 1)])
    h = [0] * (q + 1)
    if q:
        for j in range(1, q + 1):
            if 0 <= q - j <= j - 1:
                h[j] = comb(j - 1, q - j)
    bad = shifted(scale(h, a * b), 2)
    return canonical(multiply([1, 2, 1], plus(base, scale(bad, -1))), a + b + q + 2)


def is_ultra_log_concave(counts):
    n = len(counts) - 1
    return all(counts[k] ** 2 * comb(n, k - 1) * comb(n, k + 1)
               >= counts[k - 1] * counts[k + 1] * comb(n, k) ** 2
               for k in range(1, n))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true",
                        help="also directly enumerate every caterpillar of order 13 and 14")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    recorded = loads((directory / "closure_counts_12.json").read_text(encoding="utf-8-sig"))
    assert recorded["max_n"] == 12
    transfer_cases = 0
    positive_cases = positive_subsets = 0
    zero_cases = zero_subsets = 0
    non_ulc_cases = []
    for record in recorded["records"]:
        n = record["n"]
        leaves = record["leaves"]
        # The unique trees on one and two vertices can both use a one-point spine.
        if leaves is None:
            leaves = [n - 1]
        expected = record["ordinary"]
        actual = transfer_count(leaves)
        assert actual == expected, (leaves, actual, expected)
        transfer_cases += 1
        if not is_ultra_log_concave(expected):
            non_ulc_cases.append((n, leaves))

        allowed_zeros = all(a > 0 or all(leaves[j] > 0
                            for j in (i - 1, i + 1) if 0 <= j < len(leaves))
                            for i, a in enumerate(leaves))
        if allowed_zeros:
            edges = [(i, i + 1) for i in range(len(leaves) - 1)]
            tested = check_parity_matroids(edges, leaves)
            assert is_ultra_log_concave(expected), (n, leaves, expected)
            if all(a > 0 for a in leaves):
                positive_cases += 1
                positive_subsets += tested
            else:
                zero_cases += 1
                zero_subsets += tested
    print(f"Stored closure vs transfer: {transfer_cases} trees through n=12", flush=True)
    print(f"Positive-leaf transversal intersection: {positive_cases} trees, "
          f"{positive_subsets} sets", flush=True)
    print(f"Pairwise nonadjacent bare sites: {zero_cases} trees, "
          f"{zero_subsets} sets", flush=True)
    print(f"Non-ULC sequences among all stored trees: {len(non_ulc_cases)} "
          f"{non_ulc_cases[:3]}", flush=True)

    nonpath_edges = [(0, 1), (0, 2), (0, 3)]
    nonpath_leaves = [a for a in product(range(3), repeat=4)
                      if sum(a) <= 7 and all(a[u] > 0 or a[v] > 0
                                             for u, v in nonpath_edges)]
    nonpath_sets = sum(check_parity_matroids(nonpath_edges, a) for a in nonpath_leaves)
    print(f"Non-path K1,3 skeleton: {len(nonpath_leaves)} trees, {nonpath_sets} sets", flush=True)

    for edges in ([(0, 1), (0, 2), (0, 3), (0, 4)],
                  [(0, 1), (0, 2), (0, 3), (3, 4)]):
        leaf_vectors = [a for a in product(range(3), repeat=5)
                        if sum(a) <= 5 and all(a[u] > 0 or a[v] > 0
                                               for u, v in edges)]
        tested = sum(check_parity_matroids(edges, a) for a in leaf_vectors)
        print(f"Non-path skeleton {edges}: {len(leaf_vectors)} trees, {tested} sets", flush=True)

    graphic_cases = graphic_sets = 0
    for m in range(1, 4):
        for hub_leaves in product((2, 3), repeat=m):
            for gaps in product(range(4), repeat=m - 1):
                n = m + sum(hub_leaves) + sum(gaps)
                if n > 12:
                    continue
                graphic_sets += check_graphic_class(hub_leaves, gaps)
                graphic_cases += 1
    print(f"Graphic representation, gaps up to 3: {graphic_cases} trees, "
          f"{graphic_sets} sets", flush=True)

    broom_cases = broom_sets = 0
    for a, b, q in product(range(2, 5), range(2, 5), range(7)):
        leaves = [a] + [0] * q + [b]
        adjacent = spine_graph(leaves)
        expected = direct_white_count(adjacent)
        actual = double_broom_white(a, b, q)
        assert expected == actual, (a, b, q, expected, actual)
        broom_cases += 1
        broom_sets += 1 << len(adjacent)
    example = [2, 0, 0, 0, 0, 2]
    example_white = direct_white_count(spine_graph(example))
    assert example_white == double_broom_white(2, 2, 4)
    print(f"Double broom formula: {broom_cases} trees, {broom_sets} sets", flush=True)
    print(f"Example {tuple(example)} white coefficients: {example_white}", flush=True)

    if args.extended:
        for n in (13, 14):
            cases = sets = 0
            for leaves in closure.caterpillar_types(n):
                direct = direct_white_count(spine_graph(leaves))
                predicted = list(reversed(transfer_count(leaves)))
                assert direct == predicted, (leaves, direct, predicted)
                cases += 1
                sets += 1 << n
            print(f"Direct closure vs transfer: n={n} {cases} trees, {sets} sets", flush=True)

    print("All asserted comparisons passed.", flush=True)


if __name__ == "__main__":
    main()
