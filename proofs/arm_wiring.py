"""Collapse six-column critical blocks and the intervening diagonal strands."""
from itertools import product

RULES={
    'AA':(7,[('p','L4'),('q','R4')]),
    'AB':(2,[('p','L4'),('q','R0'),('R2','R4')]),
    'AC':(2,[('p','L4'),('q','R0'),('R2','R4')]),
    'BA':(7,[('p','L4'),('q','L2'),('L0','R4')]),
    'BB':(2,[('p','L4'),('q','L2'),('L0','R0'),('R2','R4')]),
    'BC':(2,[('p','L4'),('q','L2'),('L0','R0'),('R2','R4')]),
    'CA':(1,[('p','L4'),('q','R4'),('L0','L2')]),
}

def paths(k, start='A', end='A'):
    if not k:
        if start==end: yield start,1
        return
    for (a,b),(mult,matching) in RULES.items():
        if a==start:
            for seq,w in paths(k-1,b,end):
                yield start+seq,w*mult

class Wiring:
    def __init__(self):
        self.par={}
    def root(self,x):
        if x not in self.par: self.par[x]=x
        y=self.par[x]
        if y!=x: self.par[x]=self.root(y)
        return self.par[x]
    def edge(self,a,b):
        x=self.root(a);y=self.root(b)
        if x==y: return False
        self.par[x]=y
        return True

def terminal(side,k,term):
    if term in ('p','q'):
        return 2*k+int(term=='q')+side
    return (side,k+int(term[0]=='R'),int(term[1]))

def valid(top,bot):
    k=len(top)-1;g=Wiring()
    for side,seq in enumerate((top,bot)):
        for i,(a,b) in enumerate(zip(seq,seq[1:])):
            for l,r in RULES[a+b][1]:
                if not g.edge(terminal(side,i,l),terminal(side,i,r)):
                    return False
    # At either end one unchanged ordinary top entry and one opposite entry are
    # connected to the rest of the open arm. The first top and last bottom p/q
    # fall on diagonal strands entering from outside these paired intervals.
    if not g.edge((1,0,4),0):return False
    if not g.edge((0,k,4),2*k):return False
    return True

def transfer():
    from collections import Counter
    # T and D denote the two caps, and E is the exterior entry.
    start=('A','A',(('E','T4'),('D4','U')))
    def step(state,a,b):
        u,v,pair=state
        if u+a not in RULES or v+b not in RULES:return None
        g=Wiring()
        for l,r in pair:
            assert g.edge(l,r)
        def cv(side,x):
            if x=='p':return 'VP' if side=='D' else 'U'
            if x=='q':return 'W' if side=='D' else 'VP'
            return ('X' if x[0]=='R' else '')+side+x[1]
        for side,code in [('T',u+a),('D',v+b)]:
            for l,r in RULES[code][1]:
                if not g.edge(cv(side,l),cv(side,r)):return None
        terminals=['E','W']+['XT'+str(j) for j in ((4,) if a=='A' else (0,2,4))]+['XD'+str(j) for j in ((4,) if b=='A' else (0,2,4))]
        parts={}
        for x in terminals:
            new='U' if x=='W' else x.removeprefix('X')
            parts.setdefault(g.root(x),[]).append(new)
        assert all(len(z)==2 for z in parts.values())
        return a,b,tuple(sorted(tuple(sorted(z)) for z in parts.values()))
    start=(start[0],start[1],tuple(sorted(start[2])))
    todo=[start];seen=set(todo);edges={}
    while todo:
        u=todo.pop()
        out=Counter()
        for a,b in product('ABC',repeat=2):
            new=step(u,a,b)
            if new is not None:
                out[new]+=RULES[u[0]+a][0]*RULES[u[1]+b][0]
                if new not in seen:seen.add(new);todo.append(new)
        edges[u]=out
    final=set()
    for u in seen:
        if u[:2]!=('A','A'):continue
        if ('T4','U') not in u[2]:
            final.add(u)
    return start,edges,final

if __name__ == "__main__":
    for k in range(1, 7):
        states = list(paths(k))
        total = sum(u*v for first,u in states for second,v in states if valid(first,second))
        print(f"{k} paired blocks: {total} connected fillings")
