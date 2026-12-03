"""Pure-Python certificate for Q=39 square snakes at every n=27+6k or 30+6k."""
from collections import Counter,defaultdict

SEEDS = {
    27: """
.######.###...#####.###.###
##....#.#.###.#...#.#.###.#
#.###.#.##..#.##..#.##...##
#.#.#.##.##.##.##.##.##..#.
#.#.##.##.##.##.##.##.##.##
#.##.##.##.##.##.##.##.##.#
##.##.##.##.##.##.##.##.#.#
.#..##.##.##.##.##.##.###.#
.###.##.##.##.##.##.##...##
...##.##.##.##.##.##.##..#.
###.##.##.##.##.##.##.##.##
#.##.##.##.##.##.##.##.##.#
##.##.##.##.##.##.##.##.#.#
.##.##.##.##.##.##.##.###.#
..##.##.##.##.##.##.##...##
##.##.##.##.##.##.##.##..#.
#...##.##.##.##.##.##.##.##
####.##.##.##.##.##.##.##.#
...##.##.##.##.##.##.##.#.#
###.##.##.##.##.##.##.###.#
#.##.##.##.##.##.##.##...##
#..##.##.##.##.##.##.##..#.
###.##.##.##.#..##.#..##.##
..#..##.##.#.###.#.###.##.#
###...##.###...###...##.#.#
#..###.##...###...###.#.#.#
####.##.#####.#####.###.###
""".split(),
    30: """
###.####...#####.#####.###.###
#.#.#..##..#...#.#...#.#.###.#
#.#.###.##.##..#.##..#.##...##
#.##..##.##.##.##.##.##.###.#.
##.###.##.##.##.##.##.##..#.##
.##..##.##.##.##.##.##.##.##.#
#.###.##.##.##.##.##.##.##.#.#
##..##.##.##.##.##.##.##.###.#
.###.##.##.##.##.##.##.##...##
...##.##.##.##.##.##.##.##..#.
###.##.##.##.##.##.##.##.##.##
#.##.##.##.##.##.##.##.##.##.#
#..##.##.##.##.##.##.##.##.#.#
###.##.##.##.##.##.##.##.###.#
..##.##.##.##.##.##.##.##...##
...##.##.##.##.##.##.##.###.#.
###.##.##.##.##.##.##.##..#.##
#.#..##.##.##.##.##.##.##.##.#
#.###.##.##.##.##.##.##.##.#.#
##..##.##.##.##.##.##.##.###.#
.###.##.##.##.##.##.##.##...##
...##.##.##.##.##.##.##.###.#.
###.##.##.##.##.##.##.##..#.##
#.##.##.##.##.##.##.##.##.##.#
##.#..##.##.##.##.##.##.##.##.
.#.###.##.#..##.#..##.##.##.##
##...##.#.###.#.###.#..##.##.#
#.###.###...###...###...##.#.#
#.#.##...###...###...###.#.#.#
###..#####.#####.#####.###.###
""".split(),
}
HEIGHT=8
SMALL_SEEDS = {
    18: """
######..###.##.###
#....#..#.##.###.#
####.##.##.##...##
...##.##.##.###.#.
###.##.##.##..#.##
#.##.##.##.##.##.#
##.##.##.##.##.###
.#..##.##.##.##...
##...##.##.##.##..
#.###.##.##.##.###
#.#.##.##.##.##..#
#.##.##.##.##.##.#
#..##.##.##.##.#.#
###.##.##.##.#.###
..#..##.##.#.##...
###...##.#.##.####
#..###.#.##.##...#
####.###..##.#####
""".split(),
    21: """
#####.#######.###.###
#...###.....#.#.###.#
####...###..#.##...##
...###.#.##.##.##..#.
###..#.##.##.##.##.##
#.##.##.##.##.##.##.#
##.##.##.##.##.##.#.#
.##.##.##.##.##.###.#
#.##.##.##.##.##...##
#..##.##.##.##.##..#.
##..##.##.##.##.##.##
.###.##.##.##.##.##.#
...##.##.##.##.##.###
###.##.##.##.##.##...
#.##.##.##.##.##.###.
##.##.##.##.##.##..##
.##.##.##.##.#..###.#
..#..##.##.#.###..#.#
###...##.###...####.#
#..###.##...###....##
####.##.#####.######.
""".split(),
    24: """
#####.##.#####...###.###
#...##.###...###.#.###.#
####.##...###..#.##...##
...##.###.#.##.##.###.#.
###.##..#.##.##.##..#.##
#.##.##.##.##.##.##.##.#
##.##.##.##.##.##.##.#.#
.#..##.##.##.##.##.###.#
##...##.##.##.##.##...##
#.###.##.##.##.##.##..#.
#.#.##.##.##.##.##.##.##
#.##.##.##.##.##.##.##.#
##.##.##.##.##.##.##.###
.#..##.##.##.##.##.##...
.###.##.##.##.##.##.####
...##.##.##.##.##.##...#
###.##.##.##.##.##.###.#
#.##.##.##.##.##.##..#.#
##.##.##.##.##.##.##.#.#
.#..##.##.##.##.##.#.###
##...##.#..##.##.#.##...
#.###.###...##.#.##.####
#.#.##...###.#.#..##...#
###..#####.###.###.#####
""".split(),
}
BLOCKS={
    27: ((10,(217,109,183,216,111,177),(219,109,181,221,99,178)),
         (13,(186,203,109,181,221,99),(182,219,109,183,216,108))),
    30: ((10,(217,109,183,216,111,177),(219,109,181,221,99,178)),
         (10,(186,203,109,181,221,99),(179,217,109,183,216,110))),
}


def side_words(seed):
    n=len(seed);N=n-1
    charts=(lambda t,s:(s,N-t),lambda t,s:(t,N-s),lambda t,s:(N-s,t),lambda t,s:(N-t,s))
    return [tuple(sum((seed[i][j]=='#')<<s for s in range(8) for i,j in [chart(t,s)]) for t in range(n)) for chart in charts]


def pattern(seed,k):
    base=len(seed);n=base+6*k;N=n-1
    original=side_words(seed);sides=[]
    for sector,(cut,w,v) in enumerate(BLOCKS[base]):
        for j,b in enumerate((w,v)):
            old=original[2*sector+j]
            assert sum(x.bit_count() for x in b)==30
            sides.append(old[:cut]+b*k+old[cut:])
    def selected(i,j):
        if i<8:return (sides[0][N-j]>>i)&1
        if j>N-8:return (sides[1][i]>>(N-j))&1
        if i>N-8:return (sides[2][j]>>(N-i))&1
        if j<8:return (sides[3][N-i]>>j)&1
        return (i-j-1)%3!=0
    return n,selected


def brute(seed,k):
    if len(seed) in SMALL_SEEDS:
        assert k==0
        n=len(seed)
        at=lambda i,j:seed[i][j]=="#"
    else:
        n,at=pattern(seed,k)
    cells={(i,j) for i in range(n) for j in range(n) if at(i,j)}
    adj={}
    for i,j in cells:
        adj[i,j]=[p for p in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)) if p in cells]
    counts=Counter(map(len,adj.values()))
    assert counts=={1:2,2:len(cells)-2}
    ends=sorted(p for p,v in adj.items() if len(v)==1)
    now=ends[0];seen=set()
    while True:
        seen.add(now);nexts=set(adj[now])-seen
        if not nexts:break
        assert len(nexts)==1
        now=nexts.pop()
    assert len(seen)==len(cells) and now==ends[1]
    assert 3*len(seen)==2*n*n-4*n+39
    return len(cells),ends


def signed(x):return (x>0)-(x<0)


def describe(seed,k):
    n,at=pattern(seed,k);N=n-1;h=HEIGHT
    layers=[[] for _ in range(n)];edges=[[] for _ in range(n)]
    vertices={};tracks=defaultdict(list)
    for p in range(n):
        for s in range(h+1):
            if p+2*s>N:continue
            for i,j in {(s,s+p),(s+p,s),(N-s-p,N-s),(N-s,N-s-p)}:
                if not at(i,j):continue
                slot=(signed(j-i),signed(i+j-N),s)
                assert slot not in layers[p]
                layers[p].append(slot);vertices[i,j]=(p,slot)
                if s==h:
                    d=j-i
                    assert d%3 in (0,1)
                    tracks[d-d%3].append((i+j,(p,slot)))
    def link(a,b):
        p,u=a;t,v=b
        if p>t or p==t and u>v:p,u,t,v=t,v,p,u
        assert t-p in (0,1)
        edges[t].append((p-t,u,v))
    for (i,j),(p,u) in vertices.items():
        for pt in ((i+1,j),(i,j+1)):
            b=vertices.get(pt)
            if b is not None and min(u[2],b[1][2])<h:link((p,u),b)
    for group in tracks.values():
        ends=sorted(group)
        for (_,a),(_,b) in zip(ends,ends[1:]):link(a,b)
    return [(tuple(sorted(row)),tuple(sorted(wires))) for row,wires in zip(layers,edges)]


def advance(value,record):
    old,parts,closed,ends=value
    slots,edges=record
    keys=[(-1,v) for v,_ in old]+[(0,v) for v in slots]
    parent={u:u for u in keys}
    degree={(-1,v):d for v,d in old};degree.update({(0,v):0 for v in slots})
    def find(u):
        while parent[u]!=u:
            parent[u]=parent[parent[u]];u=parent[u]
        return u
    def join(a,b):
        a,b=find(a),find(b)
        if a==b:raise AssertionError('induced cycle')
        parent[a]=b
    for group in parts:
        for v in group[1:]:join((-1,group[0]),(-1,v))
    for d,u,v in edges:
        a,b=(d,u),(0,v)
        assert a in degree and b in degree
        degree[a]+=1;degree[b]+=1;join(a,b)
    assert all(d<=2 for d in degree.values())
    for v,_ in old:
        d=degree[-1,v];assert d in (1,2);ends+=d==1
    live=defaultdict(list)
    for v in slots:live[find((0,v))].append(v)
    closed+=len({find(u) for u in keys}-live.keys())
    return (tuple((v,degree[0,v]) for v in slots),tuple(sorted(tuple(group) for group in live.values())),closed,ends)


EMPTY=((),(),0,0)


def read(state,word):
    for rec in word:state=advance(state,rec)
    return state


def check_family(base):
    seed=SEEDS[base]
    assert len(seed)==base and all(len(row)==base and set(row)<=set('.#') for row in seed)
    P=40;k0=12
    for k in range(k0+2):brute(seed,k)
    reference=describe(seed,k0);middle=describe(seed,k0+1);bigger=describe(seed,k0+2)
    U,V=reference[:P],reference[P:];W=middle[P:P+6]
    assert middle==U+W+V and bigger==U+W+W+V
    # The radius formula in the proof identifies the general word as UW^tV.
    live=read(EMPTY,U);seen={};t=0
    while live not in seen:
        assert read(live,V+[((),())])==((),(),1,2)
        seen[live]=t;t+=1;live=read(live,W)
        assert t<=12
    print('seed',base,brute(seed,0),'word lengths',len(U),len(W),len(V),'orbit prefix and period',seen[live],t-seen[live])


if __name__=='__main__':
    for base, seed in SMALL_SEEDS.items():
        print("finite witness", base, brute(seed,0))
    check_family(27);check_family(30)
