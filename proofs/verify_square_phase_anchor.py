"""Finite bound for seeing a critical state in a tight regular side walk."""

from collections import Counter, deque
import sys

from verify_boundary_eight import COLUMNS, compatible
from verify_boundary_switches import guarded_arcs, regular_potential


def components(forward, backward):
    n = len(forward)
    order = []
    seen = set()
    for first in range(n):
        if first in seen:
            continue
        seen.add(first)
        stack = [(first, iter(forward[first]))]
        while stack:
            vertex, adj = stack[-1]
            nb = next(adj, None)
            if nb is None:
                order.append(vertex)
                stack.pop()
            elif nb not in seen:
                seen.add(nb)
                stack.append((nb, iter(forward[nb])))
    seen.clear()
    for first in reversed(order):
        if first in seen:
            continue
        reached = {first}
        seen.add(first)
        stack = [first]
        while stack:
            for nb in backward[stack.pop()]:
                if nb not in seen:
                    seen.add(nb)
                    reached.add(nb)
                    stack.append(nb)
        yield reached


def main():
    states = [(a, b) for a in COLUMNS for b in COLUMNS if compatible(a, b)]
    ix = {s: i for i, s in enumerate(states)}
    regular = [(u, v, w) for u, v, w, _ in guarded_arcs(states, ix, True)]
    if "--seven" in sys.argv[1:]:
        # Optional sharper anchor: use exactly the same all-arc potential
        # (and hence the same total slack) as the three-step corner bound.
        import numpy as np
        edges = np.fromiter(guarded_arcs(states, ix, False), count=4308849,
                            dtype=[("s", "i4"), ("t", "i4"), ("w", "i2"), ("d", "i2")])
        source, target = edges["s"], edges["t"]
        weight = edges["w"] + 7*edges["d"]
        p = np.zeros(len(states), dtype="i2")
        for step in range(100):
            q = p.copy()
            np.minimum.at(q, target, p[source]+weight)
            if np.array_equal(p, q):
                break
            p = q
        assert step == 14 and int(p.min()) == -12
        assert np.all(weight+p[source] >= p[target])
        p = p.tolist()
    else:
        p = regular_potential(len(states), regular)
    forward = [[] for _ in states]
    backward = [[] for _ in states]
    for u, v, w in regular:
        if p[u] + w == p[v]:
            forward[u].append(v)
            backward[v].append(u)
    cyclic = [c for c in components(forward, backward)
              if len(c) > 1 or next(iter(c)) in forward[next(iter(c))]]
    critical = set.union(*cyclic)
    outside = set(range(len(states))) - critical
    indegree = {v: sum(u in outside for u in backward[v]) for v in outside}
    length = dict.fromkeys(outside, 0)
    queue = deque(v for v in outside if indegree[v] == 0)
    removed = 0
    while queue:
        u = queue.popleft()
        removed += 1
        for v in forward[u]:
            if v in outside:
                length[v] = max(length[v], length[u] + 1)
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)
    assert removed == len(outside)
    print("Cyclic SCC sizes", sorted(map(len, cyclic)), "tight edges", sum(map(len, forward)))
    print("Longest tight regular walk avoiding all cyclic states, in arcs", max(length.values()))
    # The two last bits need agree with a pure bulk phase at row 7;
    # row 6 is required only when the row-7 cell is occupied.
    def matches(mask, phase):
        return bool(mask & 128) == (7 % 3 != phase) and (
            not mask & 128 or bool(mask & 64) == (6 % 3 != phase)
        )
    signatures = Counter()
    for u in critical:
        a, b = states[u]
        pairs = [(sig, phase) for sig in (-1, 1) for phase in range(3)
                 if matches(b, phase) and matches(a, (phase-sig) % 3)]
        assert len(pairs) == 1
        signatures.update(pairs)
    print("Critical signs and phases", sorted(signatures.items()))


if __name__ == "__main__":
    main()
