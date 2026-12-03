"""Square-grid witnesses for n=16+6k and their finite connectivity certificate."""
from collections import defaultdict


SEED = (
    "######.##.##.###",
    "#....##.##.###.#",
    "#.###.##.##...##",
    "#.#.##.##.##..#.",
    "#.##.##.##.##.##",
    "##.##.##.##.##.#",
    ".#..##.##.##.#.#",
    "##...##.##.###.#",
    "#.###.##.##...##",
    "#.#.##.##.##..#.",
    "#.##.##.##.##.##",
    "##.##.##.##.##.#",
    ".#..##.##.#..#.#",
    "##...##.#.#.##.#",
    "#.###.#.#.#.#.##",
    "###.###.###.###.",
)
TOP = (5, 29, 17, 15, 24, 23)
BOTTOM = (27, 13, 23, 24, 12, 22)
H = 5


def occupied(n, i, j):
    k = (n - 16) // 6
    if 4 <= j < 4 + 6 * k:
        r = (j - 4) % 6
        if i < H:
            return bool(TOP[r] & (1 << i))
        if n - 1 - i < H:
            return bool(BOTTOM[r] & (1 << (n - 1 - i)))
        return (j-i) % 3 != 0
    old_j = j if j < 4 else j - 6 * k
    if i < 4:
        old_i = i
    elif i < 4 + 6 * k:
        old_i = 4 + (i - 4) % 6
    else:
        old_i = i - 6 * k
    return SEED[old_i][old_j] == "#"


def real_cells(n):
    return {(i,j) for i in range(n) for j in range(n) if occupied(n,i,j)}


def neighbors(i, j):
    return ((i-1,j), (i+1,j), (i,j-1), (i,j+1))


def verify_direct(n):
    cells = real_cells(n)
    assert 3*len(cells)==2*n*n-4*n+38
    graph={p:set(neighbors(*p)) & cells for p in cells}
    endpoints=sorted(p for p in cells if len(graph[p])==1)
    assert endpoints==[(0,n-9),(0,n-6)]
    assert all(len(ns) in (1,2) for ns in graph.values())
    seen={endpoints[0]}
    stack=list(seen)
    while stack:
        for p in graph[stack.pop()]:
            if p not in seen:
                seen.add(p)
                stack.append(p)
    assert seen==cells


def frame_cell(n, p, sx, sy, depth):
    N=n-1
    mag=N-p-2*depth
    return ((N+sy*mag-sx*p)//2,(N+sy*mag+sx*p)//2)


def letters(n):
    N=n-1
    prev={}
    result=[]
    for p in range(n):
        cells={}
        for depth in range(H+1):
            if N-p-2*depth<0:
                continue
            for sx in ((0,) if p==0 else (-1,1)):
                for sy in ((0,) if N==p+2*depth else (-1,1)):
                    pos=frame_cell(n,p,sx,sy,depth)
                    if occupied(n,*pos):
                        cells[pos]=(sx,sy,depth)
        back=tuple(sorted((prev[u],v) for pos,v in cells.items() for u in neighbors(*pos) if u in prev))
        bridges=[]
        if p%3==2 and N-p-2*H>=1:
            for sx in (-1,1):
                bridges.append(((sx,-1,H),(sx,1,H)))
        result.append((tuple(sorted(cells.values())),back,tuple(bridges)))
        prev=cells
    return result


def step(state,letter):
    part,degree,closed,ends=state
    nodes,back,inside=letter
    previous={x for block in part for x in block}
    old_deg=dict(degree)
    new_deg={x:0 for x in nodes}
    parents={(0,x):(0,x) for x in previous}
    parents.update({(1,x):(1,x) for x in nodes})
    def root(v):
        while parents[v]!=v:
            parents[v]=parents[parents[v]]
            v=parents[v]
        return v
    def union(v,w):
        v,w=root(v),root(w)
        if v!=w:parents[v]=w
    for block in part:
        for x in block[1:]:union((0,block[0]),(0,x))
    for u,v in back:
        old_deg[u]+=1
        new_deg[v]+=1
        union((0,u),(1,v))
    for u,v in inside:
        new_deg[u]+=1
        new_deg[v]+=1
        union((1,u),(1,v))
    assert all(v in (1,2) for v in old_deg.values())
    ends+=sum(v==1 for v in old_deg.values())
    closed+=len({root((0,x)) for x in previous}-{root((1,x)) for x in nodes})
    groups=defaultdict(list)
    for x in nodes:groups[root((1,x))].append(x)
    # Sorting removes all dependence on representatives and row indices.
    part=tuple(sorted(tuple(sorted(g)) for g in groups.values()))
    return part,tuple(sorted(new_deg.items())),closed,ends


def run(word, initial=((),(),0,0)):
    st=initial
    for letter in word:
        st=step(st,letter)
    return st


if __name__=="__main__":
    for n in range(16,113,6):
        verify_direct(n)
        assert run(letters(n)+[((),(),())])==((),(),1,2)
    word52=letters(52)
    word58=letters(58)
    pre,post=word52[:28],word52[28:]
    block=word58[28:34]
    assert word58==pre+block+post
    for n in (64,70,76,82,88,94,100,106,112):
        assert letters(n)==pre+block*((n-52)//6)+post
    a,b=run(pre),run(pre+block)
    x=(-1,-1,0)
    y=(-1,1,0)
    z=(1,-1,0)
    u=(1,-1,2)
    v=(1,1,0)
    expected=(((x,z,u),(y,v)),((x,1),(y,1),(z,1),(u,2),(v,1)),0,0)
    assert a==b==expected
    sizes=[tuple(len(part) for part in letter) for letter in block]
    assert sizes==[(18,4,0),(21,32,2),(6,6,0),(18,6,0),(20,30,2),(5,6,0)]
    assert run(post+[((),(),())],a)==((),(),1,2)
    print("Initial and terminal pieces, six-level insertion and all graph checks passed.")
