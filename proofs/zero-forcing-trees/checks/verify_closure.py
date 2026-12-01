#!/usr/bin/env python3
"""Enumerate zero forcing sets by direct color changes on small caterpillars.

Run ``python verify_closure.py --max-n 12 --output closure_counts_12.json``.
Add ``--verify-enumeration`` to compare the generated caterpillar types with
NetworkX's nonisomorphic tree generator, ``--verify-forts`` to compare
each color-change outcome with independently enumerated fort obstructions,
and ``--verify-spine`` to compare with a spine-only forcing process. The rest
uses only the Python standard library. A coefficient list includes its
constant term, at index zero.

For n >= 3, a type is described by the number of original leaves adjacent
to each vertex of the path obtained by deleting all leaves simultaneously.
This path is unique, up to reversal. Its endpoints have at least one attached
leaf when its length is at least two. The single-vertex and edge trees are
recorded separately. Vertex labels place spine vertices first in path order,
and then attach leaves in spine order. They make sets and counts reproducible.
"""

import argparse
from math import comb
import json
from pathlib import Path


def weak_compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in weak_compositions(total - first, length - 1):
            yield (first,) + rest


def caterpillar_types(n):
    if n <= 2:
        yield None
        return
    yield (n - 1,)
    for length in range(2, n - 1):
        for reduced in weak_compositions(n - length - 2, length):
            leaves = list(reduced)
            leaves[0] += 1
            leaves[-1] += 1
            leaves = tuple(leaves)
            if leaves <= leaves[::-1]:
                yield leaves


def make_tree(n, leaves):
    if n == 1:
        return [0]
    if n == 2:
        return [2, 1]
    assert leaves is not None
    length = len(leaves)
    adjacent = [0] * n

    def add_edge(u, v):
        adjacent[u] |= 1 << v
        adjacent[v] |= 1 << u

    for u in range(length - 1):
        add_edge(u, u + 1)
    next_vertex = length
    for u, count in enumerate(leaves):
        for _ in range(count):
            add_edge(u, next_vertex)
            next_vertex += 1
    assert next_vertex == n
    return adjacent


def is_forcing(adjacent, initial):
    """Apply one available legal force per round until none remains."""
    full = (1 << len(adjacent)) - 1
    blue = initial
    while blue != full:
        white = full ^ blue
        candidates = blue
        while candidates:
            vertex_bit = candidates & -candidates
            vertex = vertex_bit.bit_length() - 1
            white_neighbors = adjacent[vertex] & white
            if white_neighbors and white_neighbors & (white_neighbors - 1) == 0:
                blue |= white_neighbors
                break
            candidates ^= vertex_bit
        else:
            return False
    return True


def is_connected(adjacent, selected):
    if not selected:
        return False
    reached = selected & -selected
    frontier = reached
    while frontier:
        vertex_bit = frontier & -frontier
        frontier ^= vertex_bit
        vertex = vertex_bit.bit_length() - 1
        new = adjacent[vertex] & selected & ~reached
        reached |= new
        frontier |= new
    return reached == selected


def white_sets_containing_forts(adjacent):
    """Mark white sets containing a nonempty fort, using subset propagation."""
    n = len(adjacent)
    contains_fort = [False] * (1 << n)
    for white in range(1, 1 << n):
        for vertex in range(n):
            if white & (1 << vertex):
                continue
            neighbors = adjacent[vertex] & white
            if neighbors and neighbors & (neighbors - 1) == 0:
                break
        else:
            contains_fort[white] = True
    for vertex in range(n):
        bit = 1 << vertex
        for white in range(1 << n):
            if white & bit and contains_fort[white ^ bit]:
                contains_fort[white] = True
    return contains_fort


def is_forcing_spine(n, leaves, initial):
    """Test forcing after absorbing all initially blue leaves into the spine."""
    if n <= 2:
        return bool(initial)
    length = len(leaves)
    active = [False] * length
    unblocked = [False] * length
    next_vertex = length
    for vertex, count in enumerate(leaves):
        leaf_bits = (initial >> next_vertex) & ((1 << count) - 1)
        blue_leaves = leaf_bits.bit_count()
        white_leaves = count - blue_leaves
        if white_leaves > 1:
            return False
        active[vertex] = bool(initial & (1 << vertex)) or blue_leaves > 0
        unblocked[vertex] = white_leaves == 0
        next_vertex += count
    while True:
        changed = False
        for vertex in range(length):
            if not active[vertex] or not unblocked[vertex]:
                continue
            white_neighbors = []
            if vertex > 0 and not active[vertex - 1]:
                white_neighbors.append(vertex - 1)
            if vertex + 1 < length and not active[vertex + 1]:
                white_neighbors.append(vertex + 1)
            if len(white_neighbors) == 1:
                active[white_neighbors[0]] = True
                changed = True
        if not changed:
            return all(active)


def count_sets(adjacent, leaves, verify_forts=False, verify_spine=False):
    n = len(adjacent)
    full = (1 << n) - 1
    contains_fort = white_sets_containing_forts(adjacent) if verify_forts else None
    ordinary = [0] * (n + 1)
    connected = [0] * (n + 1)
    for initial in range(1 << n):
        forcing = is_forcing(adjacent, initial)
        if contains_fort is not None:
            assert forcing == (not contains_fort[full ^ initial]), (adjacent, initial)
        if verify_spine:
            assert forcing == is_forcing_spine(n, leaves, initial), (leaves, initial)
        if forcing:
            size = initial.bit_count()
            ordinary[size] += 1
            if is_connected(adjacent, initial):
                connected[size] += 1
    return ordinary, connected


def is_unimodal(values):
    descending = False
    for previous, current in zip(values, values[1:]):
        if current < previous:
            descending = True
        if descending and current > previous:
            return False
    return True


def choose(n, k):
    return comb(n, k) if n >= 0 and 0 <= k <= n else 0


def check_path_and_star(n, leaves, ordinary, connected):
    # A path set fails exactly when it is an independent set of internal
    # vertices, giving C(n - 1 - k, k) nonforcing sets of size k.
    is_path = n <= 2 or leaves == (2,) or leaves == (1,) + (0,) * (n - 4) + (1,)
    if is_path:
        expected = [choose(n, k) - choose(n - 1 - k, k) for k in range(n + 1)]
        assert ordinary == expected, (n, leaves, ordinary, expected)
        if n == 1:
            expected_connected = [0, 1]
        else:
            expected_connected = [0, 2] + [n - k + 1 for k in range(2, n + 1)]
        assert connected == expected_connected, (n, leaves, connected, expected_connected)

    # In K_1,r (r >= 2), at most one leaf may be white initially.
    if n >= 3 and leaves == (n - 1,):
        r = n - 1
        expected = [0] * (n + 1)
        expected[r - 1], expected[r], expected[r + 1] = r, r + 1, 1
        assert ordinary == expected, (n, leaves, ordinary, expected)
        expected_connected = [0] * (n + 1)
        if r == 2:
            expected_connected[1] = 2
        expected_connected[r], expected_connected[r + 1] = r, 1
        assert connected == expected_connected, (n, leaves, connected, expected_connected)


def verify_enumeration(n, generated):
    try:
        import networkx as nx
    except ImportError as error:
        raise SystemExit("--verify-enumeration requires NetworkX") from error
    if n == 1:
        assert generated == [None]
        return
    discovered = set()
    for tree in nx.generators.nonisomorphic_trees(n):
        core = [vertex for vertex in tree if tree.degree[vertex] > 1]
        core_graph = tree.subgraph(core)
        if any(core_graph.degree[vertex] > 2 for vertex in core):
            continue
        if not core:
            discovered.add(None)
            continue
        current = next((vertex for vertex in core if core_graph.degree[vertex] <= 1), None)
        previous = None
        leaves = []
        while current is not None:
            leaves.append(tree.degree[current] - core_graph.degree[current])
            next_vertices = [vertex for vertex in core_graph[current] if vertex != previous]
            previous, current = current, next_vertices[0] if next_vertices else None
        leaves = tuple(leaves)
        discovered.add(min(leaves, leaves[::-1]))
    assert len(generated) == len(set(generated))
    assert discovered == set(generated), (n, discovered ^ set(generated))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify-enumeration", action="store_true")
    parser.add_argument("--verify-forts", action="store_true")
    parser.add_argument("--verify-spine", action="store_true")
    args = parser.parse_args()
    if args.max_n < 1:
        parser.error("--max-n must be positive")

    records = []
    for n in range(1, args.max_n + 1):
        types = list(caterpillar_types(n))
        if args.verify_enumeration:
            verify_enumeration(n, types)
        failures = 0
        for leaves in types:
            adjacent = make_tree(n, leaves)
            ordinary, connected = count_sets(adjacent, leaves, args.verify_forts, args.verify_spine)
            check_path_and_star(n, leaves, ordinary, connected)
            if not is_unimodal(ordinary):
                failures += 1
            records.append({"n": n, "leaves": leaves,
                            "ordinary": ordinary, "connected": connected})
        print(f"n={n:2d} caterpillars={len(types):4d} nonunimodal={failures}", flush=True)
    if args.output:
        data = {
            "description": "Zero forcing counts, by k from 0 through n. "
                           "A null leaves value denotes the unique tree on 1 or 2 vertices.",
            "max_n": args.max_n,
            "records": records,
        }
        args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
