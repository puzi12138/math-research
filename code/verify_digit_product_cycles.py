#!/usr/bin/env python3
"""Compute exact digit-product cycle maxima for every multiplier cap in range."""

from __future__ import annotations

from argparse import ArgumentParser
from collections import deque
from math import comb, prod


CHUNK_PRODUCTS = tuple(prod(map(int, f"{n:03d}")) for n in range(1000))
LEADING_PRODUCTS = tuple(prod(map(int, str(n))) for n in range(1000))


def digit_product(n: int) -> int:
    """Multiply decimal digits, processing three decimal places at a time."""
    result = 1
    while n >= 1000:
        n, chunk = divmod(n, 1000)
        result *= CHUNK_PRODUCTS[chunk]
        if result == 0:
            return 0
    return result * LEADING_PRODUCTS[n]


def digit_length_bound(multiplier_cap: int) -> int:
    length = 1
    while multiplier_cap * 9**length >= 10**length:
        length += 1
    return length


def product_candidates(length: int) -> set[int]:
    """Return all positive products of at most length decimal digits."""
    twos = [2**a for a in range(3 * length + 1)]
    threes = [3**b for b in range(2 * length + 1)]
    fives = [5**c for c in range(length + 1)]
    sevens = [7**d for d in range(length + 1)]
    products = set()
    for c in range(length + 1):
        for d in range(length - c + 1):
            remaining = length - c - d
            base = fives[c] * sevens[d]
            for b in range(2 * remaining + 1):
                base_with_threes = base * threes[b]
                max_a = (6 * remaining - 3 * b) // 2
                products.update(base_with_threes * twos[a] for a in range(max_a + 1))
    if len(products) != comb(length + 2, 2)**2:
        raise ArithmeticError("Unexpected number of candidate products")
    return products


def transition_graph(
    candidates: set[int], multiplier_cap: int
) -> dict[int, list[tuple[int, int]]]:
    """Keep the positive graph after removing states with no incoming edge."""
    multipliers = [m for m in range(1, multiplier_cap + 1) if m % 10]
    current = {digit_product(m * q) for q in candidates for m in multipliers} - {0}
    while True:
        graph = {}
        reached = set()
        for q in current:
            outgoing = []
            for m in multipliers:
                target = digit_product(m * q)
                if target:
                    outgoing.append((m, target))
                    reached.add(target)
            graph[q] = outgoing
        if reached == current:
            return graph
        current = reached


def cycle_multipliers(
    graph: dict[int, list[tuple[int, int]]],
    cap: int,
    source: int,
    target: int,
    last_multiplier: int,
) -> list[int]:
    """Close a chosen edge, starting the numeric cycle at its label."""
    queue = deque([target])
    arrived_from = {target: None}
    while queue and source not in arrived_from:
        q = queue.popleft()
        for m, r in graph[q]:
            if m <= cap and r not in arrived_from:
                arrived_from[r] = (q, m)
                queue.append(r)
    if source not in arrived_from:
        raise ArithmeticError("Expected a path back to the source")

    multipliers = [last_multiplier]
    position = source
    while position != target:
        position, m = arrived_from[position]
        multipliers.append(m)
    return multipliers[::-1]


def verify_cycle(start: int, multipliers: list[int], cap: int) -> None:
    n = start
    for m in multipliers:
        if not 1 <= m <= cap:
            raise ArithmeticError("Cycle exceeded its claimed multiplier cap")
        n = m * prod(map(int, str(n)))
        if not 1 <= n <= start:
            raise ArithmeticError("Claimed maximum is not the greatest cycle entry")
    if n != start:
        raise ArithmeticError("Computed witness did not return to the start")


def maxima_for_caps(
    graph: dict[int, list[tuple[int, int]]], multiplier_cap: int
) -> list[tuple[int, list[int]]]:
    """Add edges in multiplier order and maintain exact path reachability."""
    values = sorted(graph)
    index = {q: i for i, q in enumerate(values)}
    by_multiplier = [[] for _ in range(multiplier_cap + 1)]
    for q, outgoing in graph.items():
        for m, r in outgoing:
            by_multiplier[m].append((q * m, index[q], index[r], m))

    reach = [1 << i for i in range(len(values))]
    edges = []
    results = []
    previous_maximum = 0
    for cap in range(1, multiplier_cap + 1):
        new_edges = by_multiplier[cap]
        for _, source, target, _ in new_edges:
            if reach[source] & (1 << target):
                continue
            reaches_target = reach[target]
            source_bit = 1 << source
            for i, destinations in enumerate(reach):
                if destinations & source_bit:
                    reach[i] |= reaches_target
        edges.extend(new_edges)

        maximum, source, target, m = max(
            edge for edge in edges if reach[edge[2]] & (1 << edge[1])
        )
        if maximum > previous_maximum:
            multipliers = cycle_multipliers(graph, cap, values[source], values[target], m)
            verify_cycle(maximum, multipliers, cap)
        results.append((maximum, multipliers))
        previous_maximum = maximum
    return results


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cap", nargs="?", type=int, default=13, help="largest cap to check")
    args = parser.parse_args()
    if args.cap < 1:
        parser.error("cap must be positive")

    digit_limit = digit_length_bound(args.cap)
    candidates = product_candidates(digit_limit)
    graph = transition_graph(candidates, args.cap)
    print(f"Digits <= {digit_limit}; {len(candidates):,} products; {len(graph):,} retained states")
    print("Cap | Maximum | Witness multipliers")
    for cap, (maximum, multipliers) in enumerate(maxima_for_caps(graph, args.cap), 1):
        print(f"{cap:>3} | {maximum:>10,} | {','.join(map(str, multipliers))}")


if __name__ == "__main__":
    main()
