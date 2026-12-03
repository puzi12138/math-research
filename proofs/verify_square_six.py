"""Independent cut-pairing computation for a six-layer square extension.

The default calculation constructs both components of the eight-row graph
from its slice generator. Here pairings use disjoint sets:
inserting an edge into one set would close a cycle, including a double edge.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import sys


def generate_components():
    from verify_boundary_switches import COLUMNS, compatible, guarded_arcs, regular_potential
    slices = [(a,b) for a in COLUMNS for b in COLUMNS if compatible(a,b)]
    number = {s:i for i,s in enumerate(slices)}
    regular = [(s,t,w) for s,t,w,d in guarded_arcs(slices,number,True)]
    phi = regular_potential(len(slices),regular)
    out, back = defaultdict(list), defaultdict(list)
    for s,t,w in regular:
        if phi[s]+w == phi[t]:
            out[s].append(t)
            back[t].append(s)
    live = set(out)|set(back)
    assert (len(live),sum(map(len,out.values()))) == (5036,7124)
    order, seen = [],set()
    for u in live:
        if u in seen:
            continue
        seen.add(u)
        stack=[(u,iter(out[u]))]
        while stack:
            top,targets=stack[-1]
            for v in targets:
                if v not in seen:
                    seen.add(v)
                    stack.append((v,iter(out[v])))
                    break
            else:
                order.append(top)
                stack.pop()
    group, members = {}, []
    for u in reversed(order):
        if u in group:
            continue
        g=len(members)
        group[u]=g
        block=[u]
        for v in block:
            for t in back[v]:
                if t not in group:
                    group[t]=g
                    block.append(t)
        members.append(block)
    components=[]
    distance=[0]*len(members)
    for i,block in enumerate(members):
        if len(block)>1 or block[0] in out[block[0]]:
            comp=[(*slices[u],[slices[t][1] for t in out[u] if group[t]==i]) for u in block]
            assert (len(comp),sum(len(row[2]) for row in comp))==(33,45)
            components.append(comp)
        for u in block:
            for v in out[u]:
                if group[v]!=i:
                    assert group[v]>i
                    distance[group[v]]=max(distance[group[v]],distance[i]+1)
    assert len(components)==2
    assert max(distance)==13
    print("Maximum number of arcs between different components in a tight run:",max(distance))
    return components


def matching(edges, boundary):
    parent = {}
    degree = defaultdict(int)

    def root(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        degree[a] += 1
        degree[b] += 1
        i, j = root(a), root(b)
        if i == j:
            return None
        parent[i] = j
    assert all(degree[p] == 1 for p in boundary)
    assert all(deg == (1 if p in boundary else 2) for p, deg in degree.items())
    classes = defaultdict(list)
    for p in sorted(boundary):
        classes[root(p)].append(p)
    assert all(len(pair) == 2 for pair in classes.values())
    return tuple(sorted(map(tuple, classes.values())))


@lru_cache(None)
def append_matching(old, patch):
    # Left, common, right cuts use ranges [0,14), [16,30), [32,46).
    edges = old + tuple((a+16, b+16) for a, b in patch)
    boundary = {p for e in edges for p in e if p < 16 or p >= 32}
    result = matching(edges, boundary)
    if result is not None:
        return tuple(tuple(p-16 if p >= 32 else p for p in pair) for pair in result)


def single_step(left, right):
    old = left[1:]
    new = right[1:]
    edges, cuts = [], set()
    for side, ((a, b), (other_b, c)) in enumerate(zip(old, new)):
        assert b == other_b
        for y in range(7):
            if not (b >> y) & 1:
                continue
            port = 7*side + y
            site = 64 + port
            if y and (b >> (y-1)) & 1:
                edges.append((site-1, site))
            for mask, offset in ((a, 0), (c, 16)):
                if (mask >> y) & 1:
                    cuts.add(port+offset)
                    edges.append((port+offset, site))
    contacts = [b & 192 == 192 for a,b in old]
    assert contacts[0] == contacts[1]
    if contacts[0]:
        edges.append((70,77))
    return matching(edges, cuts)


def compute(components):
    graph = {(a,b): [(b,c) for c in after] for comp in components for a,b,after in comp}
    assert len(graph) == 66
    height = {}
    for s in graph:
        if s in height:
            continue
        height[s] = 0
        queue = [s]
        for u in queue:
            change = 3*((u[1] & 127).bit_count())-13
            for v in graph[u]:
                if v not in height:
                    height[v] = height[u]+change
                    queue.append(v)
                assert height[v] == height[u]+change

    transfer = {}
    for phase in range(3):
        def bit(offset, depth):
            return int((phase+offset-depth) % 3 != 0)
        valid = []
        for a,b in graph:
            if a >> 7 != bit(-1,7) or b >> 7 != bit(0,7):
                continue
            if b & 128 and sum((bit(-1,7),bit(1,7),bit(0,8),(b>>6)&1)) != 2:
                continue
            valid.append((a,b))
        for s,t in product(valid, repeat=2):
            transfer[phase,s,t] = []
    for src in transfer:
        phase, s, t = src
        for a,b in product(graph[s], graph[t]):
            dst = ((phase+1)%3, a, b)
            if dst in transfer:
                part = single_step(src,dst)
                if part is not None:
                    transfer[src].append((dst,part))
    assert (len(transfer),sum(map(len,transfer.values()))) == (666,677)
    max_size = 0
    for src in transfer:
        identity = tuple((7*j+y,16+7*j+y) for j,(a,b) in enumerate(src[1:])
                         for y in range(7) if ((a&b)>>y)&1)
        layer = {(src,identity)}
        at_sixteen = None
        for length in range(23):
            max_size = max(max_size,len(layer))
            if length == 16:
                at_sixteen = layer
            if length == 22:
                assert layer == at_sixteen, src
                break
            following = set()
            for state, initial in layer:
                for target, patch in transfer[state]:
                    final = append_matching(initial,patch)
                    if final is not None:
                        following.add((target,final))
            layer = following
    print("666 starts, 677 arcs, all full pairing relations at lengths 16 and 22 agree.")
    print("Maximum reachable set checked:",max_size)


if __name__ == "__main__":
    if len(sys.argv)>1:
        compute(json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))["components"])
    else:
        compute(generate_components())
