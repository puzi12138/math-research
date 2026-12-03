"""Verify the three maximal-shape growth rates with the public sibling certificates.

Run in proofs/ beside verify_square_residue_two.zip and the sector verifiers.
All calculations use only the Python standard library.
"""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from pathlib import Path
from hashlib import sha256
import json
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
from verify_square_period_six import identity, join, recurrent_sides, sector_graph
from verify_sector_spectrum import lift, six_step
from verify_square_phase_sum import attach_charges, combined_charge

Q = (1, -28, -16)
R = (1, -57, -188, -164, 16)
# Base size: cut, i-j vacancy residue, two terminal matchings, then their
# generating functions as (numerator, denominator), in ascending order.
SPECS = {
    23: (11, 0,
         (((0,38),(3,10),(6,13),(7,39),(32,35),(42,45)),
          ((3,10),(6,13),(7,35),(38,39),(42,45))),
         (((0,2,2),Q),((0,0,16,104,48),R))),
    27: (13, 1,
         (((3,45),(6,13),(7,39),(35,38)),((4,11),(7,36),(39,43))),
         (((0,4,-56,-32),Q),((0,7,-14,-56),R))),
    30: (15, 1,
         (((1,9),(5,12),(7,44),(33,37),(39,41)),
          ((0,32),(6,13),(7,38),(39,45))),
         (((0,10,4,-160,-64),R),((0,0,8),Q))),
}


def clock_labels(sides):
    def fits(mask, residue):
        return (mask >> 7 == (7 % 3 != residue)
                and (not mask & 128 or (mask >> 6) & 1 == (6 % 3 != residue)))
    labels = {}
    for start in sorted(sides):
        if start in labels:
            continue
        a,b = start
        [(s,c)] = [(s,c) for s in (-1,1) for c in range(3)
                   if fits(a,(c-s)%3) and fits(b,c)]
        labels[start] = s*c%3
        todo = [start]
        for u in todo:
            for v in sides[u]:
                value = (labels[u]+1)%6
                if v not in labels:
                    labels[v] = value
                    todo.append(v)
                assert labels[v] == value
    return labels


def assignments(prices, residue):
    count = Counter()
    ceiling = 118 if residue == 5 else 112
    N = residue - 1
    for c0, bits in product(range(3), product((0,1), repeat=4)):
        c,s = c0,1
        sides = []
        shifts = []
        for bit in bits:
            sides.append((s,c))
            shifts.append(s*c+3*bit)
            c,s = (N+s*c)%3,-s
        offsets = tuple((N+shifts[k]+shifts[k+1])%6 for k in (0,2))
        for u,v in combinations_with_replacement(range(12),2):
            locations = (u,v)
            total = 0
            for k,(s,c) in enumerate(sides):
                i,j,e = (locations.count(3*k+h) for h in range(3))
                a = ((residue-8+shifts[k-1])%6)//3
                b = ((8+shifts[k])%6)//3
                label = f"s{s}_c{c}_a{a}_b{b}_i{i}_j{j}"
                total += prices[label][e]-7*(i+j)
            if total <= ceiling:
                count[offsets] += 1
    return count


def corner_data():
    hashes = {"ordinary": "946848414442815cd42a7fe8ed75051b617eccf50c4c5e01836c956b951ece35",
              "pure": "8a68411f6b8f7d6cca94b8233eb41c7c3ed55faad586e9be302c019a4ceca420"}
    tables = []
    with ZipFile(HERE/"verify_square_residue_two.zip") as archive:
        for kind,digest in hashes.items():
            table = json.loads(archive.read(f"data/{kind}_corners.json"))
            canonical = json.dumps(table,sort_keys=True,separators=(",",":")).encode()
            assert len(table)==144 and sha256(canonical).hexdigest()==digest
            tables.append(table)
    assert tables[0]==json.loads((HERE/"square_corner_resource_prices.json").read_text())
    return tables


def check_unpaid_edge(pure):
    """At Q=39 one unrestricted corner and three pure corners cost at least 112."""
    ordinary = json.loads((HERE/"square_corner_resource_prices.json").read_text(encoding="utf8"))
    for residue in (0, 3):
        best = [1000] * 4
        ordinary_minimum = 1000
        for phase, bits in product(range(3), product((0, 1), repeat=4)):
            faces = []
            sign = 1
            for bit in bits:
                faces.append((sign, phase, sign*phase + 3*bit))
                phase, sign = (residue-1+sign*phase) % 3, -sign
            # Position 12 stands for a deficit not paid anywhere in the frame.
            for first, second in combinations_with_replacement(range(13), 2):
                charges = [0] * 13
                charges[first] += 1
                charges[second] += 1
                free, forced = [], []
                for k, (sign, c, shift) in enumerate(faces):
                    i, j, z = charges[3*k:3*k+3]
                    a = ((residue-8+faces[k-1][2]) % 6) // 3
                    b = ((8+shift) % 6) // 3
                    key = f"s{sign}_c{c}_a{a}_b{b}_i{i}_j{j}"
                    free.append(ordinary[key][z] - 7*(i+j))
                    forced.append(pure[key][z] - 7*(i+j))
                ordinary_minimum = min(ordinary_minimum, sum(free))
                if sum(free) <= 112:
                    assert charges[12] == 0
                for k in range(4):
                    best[k] = min(best[k], sum(forced) - forced[k] + free[k])
        assert ordinary_minimum == (112 if residue == 0 else 110)
        assert best == [112] * 4


def pure_core_test(ordinary, pure):
    for n in (0,3):
        for phase in range(3):
            ordinary_min = unused_min = 1000
            mixed = [1000]*4
            for bits in product((0,1),repeat=4):
                general = attach_charges(ordinary,n,phase,bits)
                strict = attach_charges(pure,n,phase,bits)
                ordinary_min = min(ordinary_min,combined_charge(general))
                # With at most one used unit, test the empty assignment as well.
                for used in range(13):
                    counts = [int(h==used) for h in range(12)]
                    cost = sum(q[tuple(counts[3*k:3*k+3])] for k,q in enumerate(general))
                    unused_min = min(unused_min,cost)
                for k in range(4):
                    corners = strict.copy()
                    corners[k] = general[k]
                    mixed[k] = min(mixed[k],combined_charge(corners))
            assert ordinary_min == {0:(122,112,112),3:(124,110,110)}[n][phase]
            assert unused_min == {0:(130,120,120),3:(132,118,118)}[n][phase]
            expected = {0:[130,126,130,126],3:[132,128,132,128]}[n] if phase==0 else [112]*4
            assert mixed==expected
            print("core bounds",n,phase,ordinary_min,unused_min,mixed)

    square = tuple(product(range(7,12),repeat=2))
    unknown = [p for p in square if min(p)<9 and sum(p)<18]
    assert len(unknown)==10
    for (s,c),how_many in {(-1,0):2,(-1,1):2,(1,1):3,(1,2):3}.items():
        baseline = {p:int((p[1]-s*p[0]-c)%3!=0) for p in square}
        accepted = 0
        for chosen in product((0,1),repeat=len(unknown)):
            cells = baseline.copy()
            cells.update(zip(unknown,chosen))
            for (x,y),bit in cells.items():
                row = [cells[q] for q in neighbors((x,y)) if q in cells]
                if 8<=x<=10 and 8<=y<=10:
                    if (bit and sum(row)!=2) or (not bit and 0 in row):
                        break
                if bit and sum(row)>2:
                    break
                if x<11 and y<11 and bit and cells[x+1,y] and cells[x,y+1] and cells[x+1,y+1]:
                    break
            else:
                accepted += 1
                assert all(cells[p]==baseline[p] for p in square if min(p)>=8)
        assert accepted==how_many


def neighbors(p):
    i,j = p
    return ((i+1,j),(i-1,j),(i,j+1),(i,j-1))


def cut_seed(rows):
    n = len(rows)
    cut,c,_,_ = SPECS[n]
    N = n-1
    assert all(len(row)==n and set(row)<=set(".#") for row in rows)
    cells = {(i,j) for i,row in enumerate(rows) for j,ch in enumerate(row) if ch=="#"}
    assert 3*len(cells) == 2*n*n-4*n+(36 if n==23 else 39)
    assert all(((i,j) in cells)==((i-j-c)%3!=0)
               for i,j in product(range(6,n-6),repeat=2))
    assert all(any(p in cells for p in edge) for edge in (
        [(0,t) for t in range(n)], [(N,t) for t in range(n)],
        [(t,0) for t in range(n)], [(t,N) for t in range(n)]))
    degrees = {p:sum(q in cells for q in neighbors(p)) for p in cells}
    ends = sorted(p for p,v in degrees.items() if v==1)
    assert len(ends)==2 and set(degrees.values())=={1,2}
    visited = {ends[0]}
    todo = [ends[0]]
    for p in todo:
        for q in neighbors(p):
            if q in cells and q not in visited:
                visited.add(q)
                todo.append(q)
    assert visited == cells
    forbidden = set()
    ports = defaultdict(list)
    states = []
    for sector in range(2):
        def face(side,x,y):
            i,j = (y,x) if side==0 else (N-x,N-y)
            return (j,i) if sector else (i,j)

        masks = tuple(tuple(sum(1<<y for y in range(8) if face(side,x,y) in cells)
                            for x in (cut-1,cut)) for side in (0,1))
        states.append(((cut+(-c if sector else c))%3,*masks))
        for side,y in product((0,1),range(7)):
            p,q = face(side,cut-1,y),face(side,cut,y)
            if p in cells and q in cells:
                forbidden.update(((p,q),(q,p)))
                ports[p].append(100*sector+7*side+y)
                ports[q].append(100*sector+32+7*side+y)
    for i,p in enumerate(ends):
        ports[p].append(200+i)
    outside = cells.copy()
    exterior = []
    while outside:
        run = [outside.pop()]
        for p in run:
            for q in neighbors(p):
                if q in outside and (p,q) not in forbidden:
                    outside.remove(q)
                    run.append(q)
        paired = tuple(sorted(label for p in run for label in ports[p]))
        assert len(paired)==2
        exterior.append(paired)
    return states, sorted(exterior), ends


def connected(exterior, matchings):
    edges = exterior.copy()
    for i,matching in enumerate(matchings):
        edges.extend((a+100*i,b+100*i) for a,b in matching)
    adj = defaultdict(list)
    for p,q in edges:
        adj[p].append(q)
        adj[q].append(p)
    assert all(len(row)==(1 if p in (200,201) else 2) for p,row in adj.items())
    seen = {200}
    todo = [200]
    for p in todo:
        for q in adj[p]:
            if q not in seen:
                seen.add(q)
                todo.append(q)
    assert seen == set(adj)


def concrete_extension(rows, states, graph):
    """Build one 12-column filling and check the enlarged grid before contraction."""
    base=len(rows)
    cut,c,targets,_=SPECS[base]
    n=base+12
    frame={}
    for sector,(start,pairs) in enumerate(zip(states,targets)):
        frontier={(start,identity(start)):()}
        for _ in range(12):
            following={}
            for (state,wires),word in frontier.items():
                for after,piece in graph[state]:
                    combined=join(wires,piece)
                    if combined is not None:
                        following.setdefault((after,combined),word+((state[1][1],state[2][1]),))
            frontier=following
        word=frontier[start,pairs]
        def face(N,side,x,y):
            i,j=(y,x) if side==0 else (N-x,N-y)
            return (j,i) if sector else (i,j)
        for side,x,y in product((0,1),range(n),range(7)):
            if cut<=x<cut+12:
                val=(word[x-cut][side]>>y)&1
            else:
                i,j=face(base-1,side,x if x<cut else x-12,y)
                val=int(rows[i][j]=="#")
            p=face(n-1,side,x,y)
            if p in frame:
                assert frame[p]==val
            frame[p]=val
    cells={p for p,v in frame.items() if v}
    cells.update((i,j) for i,j in product(range(7,n-7),repeat=2) if (i-j-c)%3)
    assert 3*len(cells)==2*n*n-4*n+(36 if base==23 else 39)
    degrees=Counter(sum(q in cells for q in neighbors(p)) for p in cells)
    assert degrees=={1:2,2:len(cells)-2}
    seen={next(iter(cells))}
    todo=list(seen)
    for p in todo:
        for q in neighbors(p):
            if q in cells and q not in seen:
                seen.add(q)
                todo.append(q)
    assert seen==cells
    return n,len(cells)


def scalar(start, matching, target_fraction, blocks):
    origin,graph = lift(start,blocks)
    target = (start,matching)
    pred = defaultdict(set)
    for x,row in graph.items():
        for y in row:
            pred[y].add(x)
    useful = {target}
    todo = [target]
    for y in todo:
        for x in pred[y]-useful:
            useful.add(x)
            todo.append(x)
    assert origin in useful
    numerator,denominator = target_fraction
    values = []
    vector = Counter({origin:1})
    h = len(useful)
    for _ in range(h+len(numerator)+len(denominator)):
        values.append(vector[target])
        following = Counter()
        for x,c in vector.items():
            for y,w in graph[x].items():
                if y in useful:
                    following[y] += c*w
        vector = following
    coefs = [sum(q*values[k-j] for j,q in enumerate(denominator) if j<=k)
             for k in range(len(values))]
    assert coefs == list(numerator)+[0]*(len(coefs)-len(numerator))
    assert len(values)-max(len(numerator),len(denominator)) >= h
    return h,values[:5]


def main():
    data = json.loads((HERE/"growth_three_residues_data.json").read_text())
    ordinary, pure = corner_data()
    check_unpaid_edge(pure)
    pure_core_test(ordinary,pure)
    sides = recurrent_sides()
    labels = clock_labels(sides)
    assert all((labels[s]+labels[s[::-1]])%6==1 for s in sides)
    graph = sector_graph(sides)
    blocks = six_step(graph)
    for n in sorted(SPECS):
        counts = assignments(pure,n%6)
        exp = (50,24,24) if n==23 else (14,8,8)
        assert counts == {(0,0):exp[0],(3,0):exp[1],(0,3):exp[2]}
        rows = data["seeds"][str(n)]
        states,exterior,ends = cut_seed(rows)
        _,_,targets,series = SPECS[n]
        connected(exterior,targets)
        print("side",n,"offset counts",exp,"endpoints",ends,"exterior",exterior)
        print("  actual enlarged side and cell count",concrete_extension(rows,states,graph))
        for state,target,fraction in zip(states,targets,series):
            print("  start, useful dimension, initial counts",state,scalar(state,target,fraction,blocks))


if __name__=="__main__":
    main()
