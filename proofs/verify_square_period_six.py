"""Six-column support of loop-free sector diagrams on a square grid.

Python 3.10+. Run beside the eight-row, switch and boundary-spectrum certificates.
No precomputed side data or external packages are required.
"""
from collections import defaultdict
from functools import lru_cache

from verify_boundary_eight import COLUMNS, compatible
from verify_boundary_switches import guarded_arcs, regular_potential
from verify_boundary_spectrum import components_with_cycles

OFFSET = 32  # larger than the 14 labels on either vertical cut


def check_transient_length(graph, components):
    """Collapse the two nontrivial components and topologically bound transitions."""
    label = list(range(len(graph)))
    for group in components:
        for v in group:
            label[v] = group[0]
    outgoing = {v:set() for v in label}
    indegree = {v:0 for v in label}
    for s,targets in enumerate(graph):
        u = label[s]
        for t in targets:
            v = label[t]
            if v!=u and v not in outgoing[u]:
                outgoing[u].add(v)
                indegree[v] += 1
    queue = [u for u,deg in indegree.items() if not deg]
    length = dict.fromkeys(indegree,0)
    for u in queue:
        for v in outgoing[u]:
            length[v] = max(length[v],length[u]+1)
            indegree[v] -= 1
            if not indegree[v]:
                queue.append(v)
    assert len(queue)==len(outgoing) and max(length.values())==13



def recurrent_sides():
    pairs = [(a,b) for a in COLUMNS for b in COLUMNS if compatible(a,b)]
    indices = {p:i for i,p in enumerate(pairs)}
    edges = [(s,t,w) for s,t,w,_ in guarded_arcs(pairs,indices,True)]
    potential = regular_potential(len(pairs),edges)
    graph = [[] for _ in pairs]
    for s,t,w in edges:
        if potential[t] - potential[s] == w:
            graph[s].append(t)
    assert sum(map(len,graph)) == 7124
    components = components_with_cycles(graph)
    assert sorted(map(len,components)) == [33,33]
    check_transient_length(graph,components)
    sides = {}
    for component in components:
        inside = set(component)
        root = component[0]
        area_potential = {root:0}
        visited = [root]
        for s in visited:
            a,b = pairs[s]
            targets = [t for t in graph[s] if t in inside]
            sides[a,b] = tuple(pairs[t] for t in targets)
            for t in targets:
                expected = area_potential[s] + 3*(b & 127).bit_count() - 13
                if t not in area_potential:
                    area_potential[t] = expected
                    visited.append(t)
                assert area_potential[t] == expected
        assert len(visited)==33 and sum(len(sides[pairs[t]]) for t in visited)==45
    return sides


def pairing(edges, ends):
    """Trace each component of a multigraph from a port. Reject closed components."""
    adjacent = defaultdict(list)
    for i,(a,b) in enumerate(edges):
        adjacent[a].append((i,b))
        adjacent[b].append((i,a))
    assert ends <= adjacent.keys()
    assert all(len(nbrs)==(1 if v in ends else 2) for v,nbrs in adjacent.items())
    used = set()
    result = []
    for start in sorted(ends):
        first = adjacent[start][0][0]
        if first in used:
            continue
        v = start
        while True:
            forward = [(i,w) for i,w in adjacent[v] if i not in used]
            if not forward:
                break
            [(i,w)] = forward
            used.add(i)
            v = w
        assert v in ends and start < v
        result.append((start,v))
    return tuple(result) if len(used)==len(edges) else None


@lru_cache(maxsize=None)
def join(left,right):
    edges = left + tuple((a+OFFSET,b+OFFSET) for a,b in right)
    ends = {p for edge in edges for p in edge if p<OFFSET or p>=2*OFFSET}
    result = pairing(edges,ends)
    if result is None:
        return None
    def number(p):
        return p if p<OFFSET else p-OFFSET
    return tuple((number(a),number(b)) for a,b in result)


def identity(state):
    ports = [7*s+y for s,(a,b) in enumerate(state[1:]) for y in range(7) if (a&b)>>y&1]
    return tuple((p,p+OFFSET) for p in ports)


def single_column(state,target):
    edges = []
    ends = set()
    for side,((a,b),(other,c)) in enumerate(zip(state[1:],target[1:])):
        assert b==other
        for y in range(7):
            if not (b>>y&1):
                continue
            port = 7*side + y
            v = 3*OFFSET + port
            if a>>y&1:
                edges.append((port,v))
                ends.add(port)
            if c>>y&1:
                edges.append((v,OFFSET+port))
                ends.add(OFFSET+port)
            if y<6 and (b>>(y+1)&1):
                edges.append((v,v+1))
    crosses = [(b>>6)==3 for a,b in state[1:]]
    assert crosses[0] == crosses[1]
    if crosses[0]:
        edges.append((3*OFFSET+6,3*OFFSET+13))
    return pairing(edges,ends)


def sector_graph(sides):
    graph = {}
    for phase in range(3):
        def pure(offset,depth):
            return int((phase+offset-depth)%3!=0)
        allowed = []
        for a,b in sides:
            if (a>>7,b>>7)!=(pure(-1,7),pure(0,7)):
                continue
            if pure(0,7) and pure(-1,7)+pure(1,7)+pure(0,8)+((b>>6)&1)!=2:
                continue
            allowed.append((a,b))
        for first in allowed:
            for second in allowed:
                graph[phase,first,second] = []
    for state, options in graph.items():
        phase,first,second = state
        for u in sides[first]:
            for v in sides[second]:
                target = ((phase+1)%3,u,v)
                if target in graph:
                    wiring = single_column(state,target)
                    if wiring is not None:
                        options.append((target,wiring))
    assert len(graph)==666 and sum(map(len,graph.values()))==677
    return graph


def check_support(graph):
    last_comparison = 0
    max_size = 0
    for start in graph:
        current = {(start,identity(start))}
        history = []
        for length in range(23):
            if length>=6 and current==history[length%6]:
                last_comparison = max(last_comparison,length)
                break
            if length<6:
                history.append(current)
            else:
                history[length%6] = current
            following = set()
            for u,previous in current:
                for v,piece in graph[u]:
                    wiring = join(previous,piece)
                    if wiring is not None:
                        following.add((v,wiring))
            current = following
            max_size = max(max_size,len(current))
        else:
            raise AssertionError(start)
    assert (last_comparison,max_size)==(22,353)
    print("All 666 starts, 677 arcs. Last six-step equality at length 22.")
    print("For every t >= 16 the attainable end states and full port pairings at t and t+6 coincide.")



def polynomial_product(left,right):
    result = [0]*(len(left)+len(right)-1)
    for i,a in enumerate(left):
        for j,b in enumerate(right):
            result[i+j] += a*b
    return result


def check_counts(graph):
    factors = [(-4,1),(-16,-28,1),(-16,-28,1),(16,-164,-188,-57,1)]
    polynomial = [1]
    for factor in factors:
        polynomial = polynomial_product(polynomial,factor)
    for start in graph:
        current = {(start,identity(start)):1}
        total = defaultdict(int)
        for length in range(31+6*(len(polynomial)-1)):
            if length>=30 and (length-30)%6==0:
                coef = polynomial[(length-30)//6]
                for key,value in current.items():
                    total[key] += coef*value
            following = defaultdict(int)
            for (u,previous),count in current.items():
                for v,piece in graph[u]:
                    wiring = join(previous,piece)
                    if wiring is not None:
                        following[v,wiring] += count
            current = following
        assert all(x==0 for x in total.values()),start
    print("For all 666 starts the full multiplicity vector at length 30")
    print("is annihilated by (E-4)(E^2-28E-16)^2(E^4-57E^3-188E^2-164E+16), E = six steps.")


if __name__ == "__main__":
    graph = sector_graph(recurrent_sides())
    check_support(graph)
    check_counts(graph)
