"""Realize paired cap words on the induced path and verify the abstract connectivity test."""
from collections import Counter
from random import Random
from arm_wiring import RULES, paths, valid, transfer
from verify_improved_corners import improved_arm, construct

A_MASKS = ('b765ddb16fd8','b765ddb36ed8','b76dd9b16fd8','b76dd9b36ed8',
           'b76dd9b76cd8','b76ddbb26ed8','b76ddbb66cd8')
B_MASKS = ('b76dcbba63dd','b76ddbb263dd')
def words(a,b):
    if a=='C': return [bytes.fromhex('b760dfb16fd8')]
    return [bytes.fromhex(('b7' if a=='A' else 'b5') + w[2:]) for w in
            (A_MASKS if b=='A' else B_MASKS)]
ANCHORS={'A':(216,183),'B':(221,181),'C':(221,183)}
DIR=((1,0),(-1,0),(0,1),(0,-1))

def verify_letters():
    for (a,b),(w,matching) in RULES.items():
        base=words(a,b)
        assert len(base)==len(set(base))==w
        for word in base:
            assert word[0]==ANCHORS[a][1] and word[-1]==ANCHORS[b][0]
            assert all(x&192==y&192 for x,y in zip(word,bytes.fromhex(A_MASKS[-1])))
            local={(x,y) for x in range(6) for y in range(6) if word[x]>>y&1}
            assert len(local)==22+(b!='A')-(a!='A')
            G={v:[] for v in local}
            for x,y in local:
                for dx,dy in DIR:
                    nei=(x+dx,y+dy)
                    if nei in local:G[x,y].append(nei)
                ports=[]
                if x==0 and ANCHORS[a][0]>>y&1:ports+=['L'+str(y)]
                if x==5 and ANCHORS[b][1]>>y&1:ports+=['R'+str(y)]
                if y==5 and word[x]&64:
                    assert x in (1,4)
                    ports+=['p' if x==1 else 'q']
                for lab in ports:
                    G[x,y].append(lab);G[lab]=[(x,y)]
                assert len(G[x,y])==2
            seen=set()
            for lab,exit in matching:
                cur=lab;prev=None
                while cur not in seen:
                    seen.add(cur)
                    options=[v for v in G[cur] if v!=prev]
                    if not options:break
                    prev,cur=cur,options[0]
                assert cur==exit
            assert len(seen)==len(G)

def side_signature(seq):
    from arm_wiring import Wiring
    g=Wiring(); ports=[]
    for i,(a,b) in enumerate(zip(seq,seq[1:])):
        def tag(x):
            return (x,i) if x in ('p','q') else (x[1],i+int(x[0]=='R'))
        for l,r in RULES[a+b][1]:
            assert g.edge(tag(l),tag(r))
        ports.extend([('p',i),('q',i)])
    for k,b in ((0,seq[0]),(len(seq)-1,seq[-1])):
        ports.extend((x,k) for x in ('4' if b=='A' else '024'))
    groups={}
    for x in ports:groups.setdefault(g.root(x),[]).append(x)
    assert all(len(k)==2 for k in groups.values())
    return {frozenset(k) for k in groups.values()}

def place(s,L,top,bot,choices=None):
    # Both sides read from their first (longest) diagonal strand towards the tip.
    # Editable side cells have inward distance 0--5; coordinates run towards 0.
    for h,seq in enumerate((top,bot)):
        start=L-(11 if not h else 14)
        for j,(a,b) in enumerate(zip(seq,seq[1:])):
            w=words(a,b)
            word=w[0 if choices is None else choices.randrange(len(w))]
            for xx,mask in enumerate(word):
                u=start-6*j-xx
                for i in range(6):
                    pos=(i,u) if h==0 else (u,i)
                    if mask>>i&1:s.add(pos)
                    else:s.discard(pos)
    return s

def is_path(s):
    nbs={u:[(u[0]+dx,u[1]+dy) for dx,dy in DIR if (u[0]+dx,u[1]+dy) in s] for u in s}
    end=[u for u,ns in nbs.items() if len(ns)==1]
    assert len(end)==2 and all(1<=len(ns)<=2 for ns in nbs.values())
    cur=end[0];prev=None;count=1
    while True:
        nxt=[u for u in nbs[cur] if u!=prev]
        if not nxt: break
        prev,cur=cur,nxt[0];count+=1
    return count==len(s)

def check_recurrence():
    st,g,accept=transfer()
    assert len(g)==18 and len(accept)==1
    seq=[];c=Counter({st:1})
    for j in range(22):
        seq.append(sum(c[x] for x in accept))
        nex=Counter()
        for u,v in c.items():
            for t,w in g[u].items():nex[t]+=v*w
        c=nex
    assert seq[:4]==[1,49,2797,168429]
    # Cayley--Hamilton: each scalar walk count has recurrence of order at most
    # the 18-state matrix size. Eighteen successive zero remainders suffice.
    assert all(seq[i]==57*seq[i-1]+188*seq[i-2]+164*seq[i-3]-16*seq[i-4]
               for i in range(4,22))
    return seq

if __name__=='__main__':
    verify_letters()
    for first in 'AB':
        assert side_signature(first+'CA')==side_signature(first+'AA')
    print('Seven block types and all masks checked.',flush=True)
    seq=check_recurrence()
    rng=Random(44)
    for m in range(1,4):
        L=6*m+25
        old=set(improved_arm(L))
        ss=list(paths(m))
        for t,a in ss:
            for b,z in ss:
                new=place(old.copy(),L,t,b,rng)
                assert len(new)==len(old)
                assert is_path(new)==valid(t,b),(t,b)
        assert sum(a*z for t,a in ss for b,z in ss if valid(t,b))==seq[m]
    for n in (48,49,50,51,52,53,54):
        old=set(construct(n)); new=old.copy()
        N=n-1; phase=int(n%3==0)
        for h,L in [(0,n-2-phase),(1,n-2+phase)]:
            m=min(3,(L-25)//6)
            ws=list(paths(m))
            t,b=next((t,b) for t,_ in ws[::-1] for b,_ in ws[::-1] if valid(t,b))
            old_arm=set(improved_arm(L));new_arm=place(old_arm.copy(),L,t,b,rng)
            def cv(v):
                x,y=v
                return (x,N-y) if not h else (N-y,x)
            new.difference_update(map(cv,old_arm-new_arm))
            new.update(map(cv,new_arm-old_arm))
        assert len(new)==len(old) and is_path(new)
    print('Local connectivity, the order-four recurrence and full boards checked.')
