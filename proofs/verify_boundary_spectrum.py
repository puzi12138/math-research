"""Exact critical components, characteristic polynomials, and a six-column patch.

Run with Python 3.10 or later alongside verify_boundary_eight.py and
verify_boundary_switches.py. Only the Python standard library is used.
"""

from verify_boundary_eight import COLUMNS, compatible
from verify_boundary_switches import guarded_arcs, regular_potential


def components_with_cycles(graph):
    """Kosaraju's two searches, using stacks to avoid recursion depth limits."""
    reverse = [[] for _ in graph]
    for source, targets in enumerate(graph):
        for target in targets:
            reverse[target].append(source)
    seen = set()
    finish = []
    for root in range(len(graph)):
        if root in seen:
            continue
        stack = [(root, False)]
        while stack:
            vertex, returning = stack.pop()
            if returning:
                finish.append(vertex)
            elif vertex not in seen:
                seen.add(vertex)
                stack.append((vertex, True))
                stack.extend((target, False) for target in graph[vertex] if target not in seen)
    seen.clear()
    cyclic = []
    for root in reversed(finish):
        if root in seen:
            continue
        component = []
        stack = [root]
        seen.add(root)
        while stack:
            vertex = stack.pop()
            component.append(vertex)
            for target in reverse[vertex]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
        if len(component) > 1 or root in graph[root]:
            cyclic.append(sorted(component))
    return cyclic


def characteristic_polynomial(outgoing):
    """Compute traces of positive powers by walk counts, then Newton identities."""
    n = len(outgoing)
    ways = [[int(i == j) for j in range(n)] for i in range(n)]
    traces = [0]
    coefficients = [1]
    for k in range(1, n + 1):
        following = [[0] * n for _ in range(n)]
        for i, row in enumerate(ways):
            for j, value in enumerate(row):
                if value:
                    for dst in outgoing[j]:
                        following[i][dst] += value
        ways = following
        traces.append(sum(ways[i][i] for i in range(n)))
        numerator = -sum(coefficients[k-j] * traces[j] for j in range(1, k+1))
        assert numerator % k == 0
        coefficients.append(numerator // k)
    return coefficients


def patch_signature(columns):
    """Count the upper six rows of a block and pair their ports."""
    width = len(columns) - 2
    occupied = {(x, y) for x in range(width) for y in range(6)
                if columns[x + 1] & (1 << y)}
    neighbors = {z: set() for z in occupied}
    for x, y in occupied:
        for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            w = x + dx, y + dy
            if w in occupied:
                neighbors[x, y].add(w)
    ports = {}
    for y in range(6):
        if (columns[0] & columns[1]) & (1 << y): ports['L'+str(y)] = (0, y)
        if (columns[width] & columns[width+1]) & (1 << y): ports['R'+str(y)] = (width-1, y)
    for x in range(width):
        if columns[x+1] & 96 == 96: ports['B'+str(x)] = (x, 5)
    for port, vertex in ports.items():
        neighbors[vertex].add(port)
        neighbors[port] = {vertex}
    assert all(len(neighbors[z]) == 2 for z in occupied)
    visited = set()
    pairs = []
    for port in sorted(ports):
        if port in visited:
            continue
        previous, current = port, ports[port]
        visited.add(port)
        while current in occupied:
            assert current not in visited
            visited.add(current)
            nxt, = neighbors[current] - {previous}
            previous, current = current, nxt
        visited.add(current)
        pairs.append(tuple(sorted((port, current))))
    assert visited == set(neighbors), 'The patch also contains a closed path.'
    return len(occupied), tuple(sorted(pairs))


def certificate():
    states = [(a, b) for a in COLUMNS for b in COLUMNS if compatible(a, b)]
    index = {s: i for i, s in enumerate(states)}
    regular = [(i, j, w) for i, j, w, _ in guarded_arcs(states, index, True)]
    p = regular_potential(len(states), regular)
    graph = [[] for _ in states]
    for i, j, w in regular:
        if w == p[j] - p[i]:
            graph[i].append(j)
    assert sum(map(len,graph)) == 7124
    critical = components_with_cycles(graph)
    assert len(critical) == 2
    anchor = [(216, 183), (221, 181), (221, 183)]
    reflected = [tuple(reversed(z)) for z in anchor]
    trimmed = None
    for comp in critical:
        inside = set(comp)
        adjacency = {i:[j for j in graph[i] if j in inside] for i in comp}
        position = {v: i for i, v in enumerate(comp)}
        small = [[position[j] for j in adjacency[i]] for i in comp]
        assert len(comp) == 33 and sum(map(len,small)) == 45
        assert {33-k: c for k,c in enumerate(characteristic_polynomial(small)) if c} \
               == {33: 1, 27: -9, 21: -2}
        if index[anchor[0]] in inside:
            trimmed = adjacency
            assert all(index[s] in inside for s in anchor)
        else:
            assert all(index[s] in inside for s in reflected)
    assert trimmed is not None

    def block_walks(pair):
        frontier = [(index[pair], list(pair))]
        for _ in range(6):
            frontier = [(j, cols + [states[j][1]])
                        for i, cols in frontier for j in trimmed[i]]
        return frontier

    groups = {(a,b): [] for a in range(3) for b in range(3)}
    for a, state in enumerate(anchor):
        for end, cols in block_walks(state):
            groups[a,anchor.index(states[end])].append(cols)
    assert [[len(groups[a,b]) for b in range(3)] for a in range(3)] \
           == [[7,2,2],[7,2,2],[1,0,0]]
    assert {tuple(c >> 5 for c in cols) for vals in groups.values() for cols in vals} \
           == {(6,5,3,6,5,3,6,5)}
    for (a,b), vals in groups.items():
        if vals:
            assert len({patch_signature(cols) for cols in vals}) == 1
    blocks = groups[0,0]
    assert len(blocks) == 7 and len({tuple(z) for z in blocks}) == 7
    assert {tuple(c >> 5 for c in cols) for cols in blocks} == {(6,5,3,6,5,3,6,5)}
    assert {patch_signature(cols) for cols in blocks} == {(22,(('B1','L4'),('B4','R4')))}
    word = (183,109,219,182,108,216)
    assert [216, *word, 183] in blocks
    print('The tight graph has 7124 arcs and exactly two components containing a cycle.')
    print('Each has 33 states, 45 arcs and characteristic polynomial x^21(x^12-9x^6-2).')
    print('Seven six-column patches of size 22 have the same exterior edge pairings.')
    for cols in sorted(blocks):
        print(' '.join(map(str,cols[1:7])))

    # The three anchors do not have equivalent wiring. Two different
    # 12-column walks which return to exactly the same anchor illustrate it.
    example = {}
    for b in range(3):
        left, right = groups[0,b][0], groups[b,0][0]
        assert left[-2:] == right[:2]
        example[b] = patch_signature(left + right[2:])
        print('Two-block return via anchor',b,example[b])
    assert example[0] == example[2] and example[0] != example[1], example
    assert example[0] == (44,(('B1','L4'),('B10','R4'),('B4','B7')))
    assert example[1] == (44,(('B1','L4'),('B10','B7'),('B4','R4')))
    double = [left[:-2] + right for left in groups[0,2] for right in groups[2,0]]
    assert all(patch_signature(w) == example[0] for w in double)
    return word, blocks, double


if __name__ == '__main__':
    certificate()
