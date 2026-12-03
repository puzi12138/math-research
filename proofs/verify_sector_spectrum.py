"""Integer spectrum of all complete seven-layer sector interfaces.

Run beside verify_square_period_six.py or in the local research workspace.
Only the standard library is needed. The previous verifier supplies the
666-state sector generator and its fully specified pairing of every cut.
"""
from collections import Counter
from functools import cache
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
if not (here/'verify_square_period_six.py').is_file():
    sys.path.insert(0,str(here.parents[1]/'outputs'))
from verify_square_period_six import identity, join, recurrent_sides, sector_graph


FACTORS=((0,1),(-4,1),(-16,-28,1),(16,-164,-188,-57,1))


def divide(poly, factor):
    """Exact division by a monic polynomial, coefficients in ascending order."""
    rem=list(poly)
    quotient=[0]*(len(poly)-len(factor)+1)
    while len(rem)>=len(factor):
        scale=rem[-1]
        degree=len(rem)-len(factor)
        quotient[degree]=scale
        for i,coeff in enumerate(factor):rem[degree+i]-=scale*coeff
        while rem and rem[-1]==0:rem.pop()
    return tuple(quotient) if not rem else None


def multiplicities(poly):
    result=[]
    for f in FACTORS:
        e=0
        while len(poly)>=len(f):
            q=divide(poly,f)
            if q is None:break
            poly=q;e+=1
        result.append(e)
    assert poly==(1,)
    return tuple(result)


def scaled_sum(row, scale, basis, coefficient):
    return [scale*x-coefficient*y for x,y in zip(row,basis)]


def primitive(row,poly):
    from math import gcd
    scale=0
    for x in row+poly:scale=gcd(scale,x)
    if scale>1:
        return [x//scale for x in row],[x//scale for x in poly]
    return row,poly


def first_dependence(graph, start):
    """Find the first exact relation in e_start, e_start M, e_start M^2, ... ."""
    nodes=list(graph)
    idx={z:i for i,z in enumerate(nodes)}
    edges=[[(idx[y],w) for y,w in graph[x].items()] for x in nodes]
    dim=len(nodes)
    vector=[0]*dim;vector[idx[start]]=1
    pivots=[]
    for m in range(dim+1):
        r=vector.copy();pol=[0]*m+[1]
        for p,d,base,bp in pivots:
            c=r[p]
            if c:
                r=scaled_sum(r,d,base,c)
                pol=scaled_sum(pol,d,bp+[0]*(len(pol)-len(bp)),c)
                r,pol=primitive(r,pol)
        pivot=next((i for i,x in enumerate(r) if x),None)
        if pivot is None:
            lead=pol[-1];assert lead and all(a%lead==0 for a in pol)
            return tuple(a//lead for a in pol)
        pivots.append((pivot,r[pivot],r,pol))
        nxt=[0]*dim
        for x,ports in enumerate(edges):
            for y,w in ports:nxt[y]+=vector[x]*w
        vector=nxt
    raise AssertionError('No integer dependence within the dimension.')


def six_step(graph):
    @cache
    def block(source):
        layer=Counter({(source,identity(source)):1})
        for _ in range(6):
            out=Counter()
            for (u,p),w in layer.items():
                for v,q in graph[u]:
                    s=join(p,q)
                    if s is not None:out[v,s]+=w
            layer=out
        return tuple(layer.items())
    return block


def lift(source, blocks):
    start=(source,identity(source))
    stack=[start];seen={start};g={}
    while stack:
        u,p=stack.pop();opts=Counter()
        for (v,wiring),w in blocks(u):
            sig=join(p,wiring)
            if sig is None:continue
            key=(v,sig);opts[key]+=w
            if key not in seen:seen.add(key);stack.append(key)
        g[u,p]=opts
    return start,g


def classify(graph):
    blocks=six_step(graph)
    hist=Counter()
    for u in graph:
        st,g=lift(u,blocks)
        f=multiplicities(first_dependence(g,st))
        hist[f]+=1
    common=tuple(max(p[i] for p in hist) for i in range(4))
    print('All first-dependence factors in order t, t-4, Q, R:',sorted(hist.items()))
    print('Smallest common factor exponents for all 666 starts:',common,flush=True)
    assert sum(hist.values())==666
    assert common==(3,1,2,1)
    assert sum(n for (e,a,b,c),n in hist.items() if not (a or b or c))==300
    return hist,common


def anchors(graph):
    """Find the true recurrent side orientation and its unique three-state cut."""
    moving=[(u,v) for u,options in graph.items() for v,_ in options]
    side={}
    for u,v in moving:
        side.setdefault(u[1],set()).add(v[1])
    assert len(side)==33
    src=next(iter(side))
    phases={src:0};queue=[src]
    for u in queue:
        for v in side[u]:
            value=(phases[u]+1)%6
            if v not in phases:phases[v]=value;queue.append(v)
            assert phases[v]==value
    sizes=Counter(phases.values())
    cls=[c for c,n in sizes.items() if n==3]
    assert len(cls)==1 and len(phases)==33
    sources=[u for u in graph if graph[u] and phases[u[1]]==cls[0]]
    assert len(sources)==36
    return phases,sources


def square_matrix_product(a,b):
    n=len(a)
    out=[[0]*n for _ in range(n)]
    for i,row in enumerate(a):
        for k,count in enumerate(row):
            if count:
                for j,x in enumerate(b[k]):out[i][j]+=x*count
    return out


def characteristic(matrix):
    """Ascending coefficients using exact traces and Newton's identities."""
    n=len(matrix)
    power=[[int(i==j) for j in range(n)] for i in range(n)]
    traces=[0];coeff=[1]
    for k in range(1,n+1):
        power=square_matrix_product(power,matrix)
        traces.append(sum(power[i][i] for i in range(n)))
        numerator=-sum(coeff[k-j]*traces[j] for j in range(1,k+1))
        assert numerator%k==0
        coeff.append(numerator//k)
    return tuple(reversed(coeff))


def signature_growth(g):
    """Rate of every target from the prescribed start, ordered as finite,4,g,rho."""
    reach={}
    for x in g:
        seen={x};stack=[x]
        while stack:
            for y in g[stack.pop()]:
                if y not in seen:seen.add(y);stack.append(y)
        reach[x]=seen
    unassigned=set(g);rates={}
    while unassigned:
        u=next(iter(unassigned))
        c={v for v in reach[u] if u in reach[v]}
        unassigned-=c
        if len(c)==1 and u not in g[u]:continue
        ordered=sorted(c)
        matrix=[[g[i][j] for j in ordered] for i in ordered]
        factors=multiplicities(characteristic(matrix))
        expected={2:(1,1,0,0),4:(2,0,1,0),28:(24,0,0,1)}
        assert factors==expected[len(c)] and any(g[z][z] for z in c)
        for z in c:rates[z]={2:1,4:2,28:3}[len(c)]
    return Counter(max([0]+[r for z,r in rates.items() if target in reach[z]]) for target in g)


def check_growth(graph):
    phases,sources=anchors(graph);blocks=six_step(graph);result=Counter()
    for source in sources:
        offset=(phases[source[2]]-phases[source[1]])%6
        _,g=lift(source,blocks)
        for level,n in signature_growth(g).items():result[offset,level]+=n
    expected={(0,0):10,(0,2):117,(3,0):27,(3,1):48,(3,3):1479}
    assert result==expected
    print('Six-column signature rates by clock offset (finite, 4, g, rho):', sorted(result.items()))


if __name__=='__main__':
    graph=sector_graph(recurrent_sides())
    counts,exponents=classify(graph)
    check_growth(graph)
