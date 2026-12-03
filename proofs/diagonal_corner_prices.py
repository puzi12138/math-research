"""Recompute the phase-(+1,0) corner prices directly from the public side graph.

Requires NumPy for the optional rebuild. Run python diagonal_corner_prices.py
to recreate phase_g7_25_s1_c0.bin next to this script.
"""
from array import array
from hashlib import sha256
from pathlib import Path

HASH='a8d85399da568c91cd65a4740a91210525b7b8d216d7b8c828683a4847d27e3f'

def rebuild():
    import numpy as np
    from verify_boundary_eight import COLUMNS, compatible
    from verify_boundary_switches import guarded_arcs
    from verify_square_period_six import recurrent_sides
    states=[(a,b) for a in COLUMNS for b in COLUMNS if compatible(a,b)]
    index={v:i for i,v in enumerate(states)}
    n=len(states)
    dtype=np.dtype([('s','i4'),('t','i4'),('w','i2'),('d','i2')])
    edges=np.fromiter(guarded_arcs(states,index,False),dtype=dtype)
    source,target=edges['s'],edges['t']
    weight=edges['w']+7*edges['d']

    def operator(src,dst,cost):
        order=np.argsort(dst,kind='stable')
        heads,first=np.unique(dst[order],return_index=True)
        src=src[order];cost=cost[order]
        def apply(values,limit):
            out=np.full_like(values,limit)
            out[heads]=np.minimum(limit,np.minimum.reduceat(values[src]+cost,first))
            return out
        return apply

    minimum=operator(source,target,weight)
    potential=np.zeros(n,dtype=np.int16)
    while True:
        nx=np.minimum(potential,minimum(potential,120))
        if np.array_equal(potential,nx):break
        potential=nx
    reduced=weight+potential[source]-potential[target]
    assert int(reduced.min())>=0
    side=recurrent_sides()
    def matches(b,res):
        return bool(b&128)==(7%3!=res) and (not b&128 or bool(b&64)==(6%3!=res))

    def propagate(sign,move,reverse):
        distances=np.full((3,n),25,dtype=np.int16)
        for r in range(3):
            for a,b in side:
                if matches(b,r) and matches(a,(r-sign)%3):distances[r,index[a,b]]=0
        shift=-sign if reverse else sign
        while True:
            following=distances.copy()
            for r in range(3):
                following[r]=np.minimum(distances[r],move(distances[(r-shift)%3],25))
            if np.array_equal(following,distances):return distances
            distances=following
    f=propagate(-1,operator(source,target,reduced),False)
    g=propagate(1,operator(target,source,reduced),True)
    values=np.full((2,65536),120,dtype=np.int8)
    ids=np.asarray([256*a+b for a,b in states])
    values[0,ids]=f[1]+potential
    values[1,ids]=g[2]-potential
    raw=values.tobytes()
    assert sha256(raw).hexdigest()==HASH
    return raw

if __name__=='__main__':
    output=Path(__file__).with_name('phase_g7_25_s1_c0.bin')
    output.write_bytes(rebuild())
    print('Wrote',output.name,HASH)
