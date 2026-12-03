"""Standalone finite certificate for side 23+6k, residual 36.

The complete layer partition and cycle test use the same conventions as
the verifier for sides 27+6k and 30+6k. Here the vacancy residue is zero.
Only Python's standard library and seed-23-Q36.txt are needed.
"""
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent
HEIGHT=8
BLOCKS=(
    (10,(178,219,109,181,221,99),(182,219,109,183,216,108)),
    (10,(178,219,109,183,216,110),(183,216,108,182,219,109)),
)

def side_words(seed):
    n=len(seed);N=n-1
    charts=(lambda t,s:(s,N-t),lambda t,s:(t,N-s),lambda t,s:(N-s,t),lambda t,s:(N-t,s))
    return [tuple(sum((seed[i][j]=='#')<<s for s in range(8) for i,j in [chart(t,s)]) for t in range(n)) for chart in charts]


def pattern(seed,k):
    base=len(seed);n=base+6*k;N=n-1
    original=side_words(seed);sides=[]
    for sector,(cut,w,v) in enumerate(BLOCKS):
        for j,b in enumerate((w,v)):
            old=original[2*sector+j]
            assert sum(x.bit_count() for x in b)==30
            sides.append(old[:cut]+b*k+old[cut:])
    def selected(i,j):
        if i<8:return (sides[0][N-j]>>i)&1
        if j>N-8:return (sides[1][i]>>(N-j))&1
        if i>N-8:return (sides[2][j]>>(N-i))&1
        if j<8:return (sides[3][N-i]>>j)&1
        return (i-j)%3!=0
    return n,selected


def brute(seed,k):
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
    assert 3*len(seen)==2*n*n-4*n+36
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
                    assert d%3 in (1,2)
                    tracks[d-(d-1)%3].append((i+j,(p,slot)))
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


def check_family():
    seed=(ROOT/"seed-23-Q36.txt").read_text().splitlines()
    assert len(seed)==23 and all(len(row)==23 and set(row)<=set(".#") for row in seed)
    for k in range(11):
        cells,ends=brute(seed,k)
        assert read(EMPTY,describe(seed,k)+[((),())])==((),(),1,2)
        if k==0: print("Initial square:",cells,"cells; endpoints",ends)

    k0=8
    cut=30
    reference=describe(seed,k0)
    middle=describe(seed,k0+1)
    bigger=describe(seed,k0+2)
    prefix,suffix=reference[:cut],reference[cut:]
    block=middle[cut:cut+6]
    assert middle==prefix+block+suffix
    assert bigger==prefix+block+block+suffix
    live=read(EMPTY,prefix)
    seen={}
    while live not in seen:
        assert read(live,suffix+[((),())])==((),(),1,2)
        seen[live]=len(seen)
        live=read(live,block)
        assert len(seen)<=12
    print("Layer prefix, repeat and suffix lengths:",len(prefix),len(block),len(suffix))
    print("Live-state orbit preperiod and period:",seen[live],len(seen)-seen[live])
    print("Orders at k=0,1,2:",[brute(seed,k)[0] for k in (0,1,2)])


if __name__=="__main__":
    check_family()
