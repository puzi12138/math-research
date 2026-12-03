"""Verify the six-phase integer dual certificate; optionally export corner prices.

The square_phase_dual.xz file stores signed bytes, one row per ordered
eight-bit state in lexicographic order, with illegal occupied squares omitted.
Its 72 columns are ordered by (incoming=0/outgoing=1, slope=-1/+1, label
0..5, exact side deficiency 0..2). Requires NumPy and the sibling verifiers.
"""

import argparse
from itertools import product
import lzma
from pathlib import Path
import re

import numpy as np

from verify_boundary_eight import COLUMNS, compatible
from verify_boundary_switches import guarded_arcs
from verify_square_phase_anchor import components


KEYS = tuple(product(range(2), (-1, 1), range(6), range(3)))


def corner_lookup(s, c, a, b, i, j):
    return (0, -s, (c-7) % 3 + 3*a, i), (1, s, (8+s*c) % 3 + 3*b, j)


def pack(directory, codes, output):
    values = {}
    files = list(directory.glob("s*_c*_a*_b*_i*_j*.bin"))
    if len(files) != 144:
        raise ValueError("expected 144 corner profiles")
    for file in files:
        indices = tuple(map(int, re.findall(r"-?\d+", file.stem)))
        data = np.fromfile(file, dtype=np.int8).reshape(2, 65536)
        for k, row in zip(corner_lookup(*indices), data[:, codes]):
            if k in values:
                assert np.array_equal(row, values[k])
            values[k] = row
    assert set(values) == set(KEYS)
    matrix = np.stack([values[k] for k in KEYS], axis=1)
    output.write_bytes(lzma.compress(matrix.tobytes(), preset=4))


def expand(directory, values, codes):
    directory.mkdir(parents=True, exist_ok=True)
    for s, c, a, b, i, j in product((-1,1),range(3),range(2),range(2),range(3),range(3)):
        if i+j > 2:
            continue
        f, g = corner_lookup(s,c,a,b,i,j)
        data = np.full((2,65536),120,dtype=np.int8)
        data[0,codes] = values[f]
        data[1,codes] = values[g]
        data.tofile(directory / f"s{s}_c{c}_a{a}_b{b}_i{i}_j{j}.bin")


def check_anchors(states, s, t, cost, deficit, values):
    # Find the cyclic states in the tight regular graph. Starting every
    # state at 0 supplies a direct finite minimum-potential computation.
    regular = deficit == 0
    src, dst, w = s[regular], t[regular], cost[regular]
    p = np.zeros(len(states),dtype=np.int16)
    while True:
        q = p.copy()
        np.minimum.at(q,dst,p[src]+w)
        if np.array_equal(q,p):
            break
        p=q
    tight = p[src]+w == p[dst]
    forward=[[] for _ in states]
    reverse=[[] for _ in states]
    for a,b in zip(src[tight].tolist(),dst[tight].tolist()):
        forward[a].append(b)
        reverse[b].append(a)
    cyclic = [c for c in components(forward,reverse)
              if len(c)>1 or next(iter(c)) in forward[next(iter(c))]]
    assert sorted(map(len,cyclic)) == [33,33]
    def matches(mask, phase):
        return bool(mask&128) == (7%3!=phase) and (not mask&128 or bool(mask&64)==(6%3!=phase))
    for group in cyclic:
        first = min(group)
        signs = {}
        for k in group:
            a,b=states[k]
            candidates=[(sig,phi) for sig in (-1,1) for phi in range(3)
                        if matches(a,(phi-sig)%3) and matches(b,phi)]
            assert len(candidates)==1
            signs[k]=candidates[0]
        sig,phi=signs[first]
        labels={first:(sig*phi)%3}
        stack=[first]
        while stack:
            a=stack.pop()
            for b in forward[a]:
                if b not in group:
                    continue
                ell=(labels[a]+1)%6
                if b in labels:
                    assert labels[b]==ell
                else:
                    labels[b]=ell
                    stack.append(b)
        assert set(labels)==group
        for k,ell in labels.items():
            assert signs[k][0]==sig and (sig*signs[k][1])%3==ell%3
            assert values[0,sig,ell,0][k]+values[1,sig,ell,0][k] <= 0
    print("Verified the two 33-state anchors, signatures, all six labels and the anchor inequalities.")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--data",type=Path,default=Path(__file__).with_name("square_phase_dual.xz"))
    parser.add_argument("--pack",type=Path,help="make compact data from the 144 original orientation files")
    parser.add_argument("--expand",type=Path,help="recover the 144 inputs for the C# corner checker")
    args=parser.parse_args()
    states=[(a,b) for a in COLUMNS for b in COLUMNS if compatible(a,b)]
    ix={s:i for i,s in enumerate(states)}
    codes=np.array([256*a+b for a,b in states],dtype=np.int32)
    if args.pack is not None:
        pack(args.pack,codes,args.data)
    data=np.frombuffer(lzma.decompress(args.data.read_bytes()),dtype=np.int8).reshape(len(states),len(KEYS))
    values={key:row.astype(np.int16) for key,row in zip(KEYS,data.T)}
    if args.expand is not None:
        expand(args.expand,values,codes)
    arcs=np.fromiter(guarded_arcs(states,ix,False), count=4308849,
                     dtype=[("s","i4"),("t","i4"),("w","i2"),("d","i2")])
    s,t,w,d=(arcs[x] for x in "stwd")
    assert np.bincount(d).tolist()==[709158,1682211,1917480]
    check_anchors(states,s,t,w,d,values)
    classified=[(s[d==j],t[d==j],w[d==j]+7*j) for j in range(3)]
    comparisons = 0
    largest = -100
    # Exact side-budget Bellman inequalities. A path from an anchor and a
    # path to the same anchor telescope after summing its two anchor charges.
    for (sig,ell) in product((-1,1),range(6)):
        nell = (ell+1)%6
        for inc,(src,dst,cost) in enumerate(classified):
            for j in range(3-inc):
                f = values[0,sig,nell,j+inc][dst] - values[0,sig,ell,j][src] - cost
                g = values[1,sig,ell,j+inc][src] - values[1,sig,nell,j][dst] - cost
                largest=max(largest,int(f.max()),int(g.max()))
                comparisons += 2*len(cost)
    assert largest == 0
    print(f"Checked {comparisons:,} integer inequalities on all arcs, maximum excess {largest}.")


if __name__ == "__main__":
    main()
