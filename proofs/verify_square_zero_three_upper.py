"""Generate and check the corner prices excluding Q=42 on multiples of 3 from 21.

Requires NumPy and the published verify_square_corner_calibration.cs (same directory).
Pass --checker PATH to use an already compiled executable; on Windows the default
compiles the existing C# checker. The price computations are integral throughout.
"""
import argparse
from functools import lru_cache
from itertools import product
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import numpy as np


def arcs():
    masks = np.arange(256, dtype=np.int32)
    overlap = masks[:, None] & masks[None, :]
    valid = (overlap & (overlap >> 1)) == 0
    ids = np.full((256, 256), -1, dtype=np.int32)
    ids[valid] = np.arange(valid.sum(), dtype=np.int32)
    population = np.array([v.bit_count() for v in range(256)], dtype=np.int16)
    fields = [[] for _ in range(4)]
    for middle in range(256):
        options = masks[valid[middle]]
        ok = np.ones((len(options), len(options)), dtype=bool)
        deficit = np.zeros(ok.shape, dtype=np.int16)
        for y in range(8):
            if not (middle >> y) & 1:
                continue
            bit = (options >> y) & 1
            neighbours = bit[:, None] + bit[None, :] + ((middle >> (y+1)) & 1)
            if y:
                neighbours += (middle >> (y-1)) & 1
            ok &= neighbours <= 2
            deficit += 2-neighbours if y < 7 else neighbours == 0
        i, j = np.nonzero(ok & (deficit <= 2))
        left, right = options[i], options[j]
        empty = 255 ^ middle
        energy = (empty & 1) + population[empty & (empty >> 1)] + population[empty & (255 ^ right)]
        for field, row in zip(fields, (ids[left,middle], ids[middle,right], energy, deficit[i,j])):
            field.append(row)
    a, b, energy, deficit = (np.concatenate(field) for field in fields)
    assert np.bincount(deficit).tolist() == [709158,1682211,1917480]
    return np.array(np.nonzero(valid)).T, a, b, energy, deficit


def transfer(a, b, weights):
    order = np.argsort(b, kind='stable')
    targets, starts = np.unique(b[order], return_index=True)
    a, weights = a[order], weights[order]
    def step(profile, cap):
        result = np.full_like(profile, cap)
        result[targets] = np.minimum(cap, np.minimum.reduceat(profile[a]+weights, starts))
        return result
    return step


def pockets(slope, intercept):
    square = tuple(product(range(7,12), repeat=2))
    unknown = [p for p in square if min(p)<9 and max(p)<18-min(p)]
    assert len(unknown)==10
    template = {(x,y):int((y-slope*x-intercept)%3 != 0) for x,y in square}
    neighbours = ((0,1),(0,-1),(1,0),(-1,0))
    for choice in product((0,1), repeat=10):
        cells = template.copy()
        cells.update(zip(unknown,choice))
        for (x,y), bit in cells.items():
            seen = [cells.get((x+dx,y+dy)) for dx,dy in neighbours]
            if 8<=x<11 and 8<=y<11:
                if (bit and sum(seen)!=2) or (not bit and 0 in seen):break
            if bit and sum(v or 0 for v in seen)>2:break
            if bit and x<11 and y<11 and cells[x+1,y] and cells[x,y+1] and cells[x+1,y+1]:break
        else:
            yield cells


def pockets_at_21(slope, intercept):
    core_cells=tuple(product(range(8,13),repeat=2))
    free=[p for p in core_cells if min(p)<9 or max(p)>11]
    assert len(free)==16
    core={(x,y):int((y-slope*x-intercept)%3!=0) for x,y in core_cells}
    steps=((0,-1),(0,1),(-1,0),(1,0))
    adjacent={p:[(p[0]+dx,p[1]+dy) for dx,dy in steps] for p in core_cells}
    inside={p:[q for q in adjacent[p] if q in core] for p in core_cells}
    outside={p:[q for q in adjacent[p] if q not in core] for p in core_cells}
    corner=tuple(product(range(7,12),repeat=2))
    result=set()
    for choice in product((0,1),repeat=16):
        core.update(zip(free,choice))
        options=[]
        for p in core_cells:
            occupied=core[p]
            inner=sum(core[q] for q in inside[p])
            outer=outside[p]
            if not occupied and inner!=len(inside[p]):break
            need=2-inner if occupied else len(outer)
            if not 0<=need<=len(outer):break
            if outer:
                options.append([list(zip(outer,values)) for values in product((0,1),repeat=len(outer)) if sum(values)==need])
        else:
            for ring in product(*options):
                cells=core.copy()
                for fragment in ring:cells.update(fragment)
                for values in product((0,1),repeat=4):
                    cells.update(zip(product((7,13),repeat=2),values))
                    for (x,y),bit in cells.items():
                        if not bit:continue
                        if sum(cells.get((x+dx,y+dy),0) for dx,dy in steps)>2:break
                        if cells.get((x+1,y),0) and cells.get((x,y+1),0) and cells.get((x+1,y+1),0):break
                    else:
                        result.add(tuple(cells[p] for p in corner))
    return [dict(zip(corner,values)) for values in sorted(result)]


def make_profiles(directory):
    states, a, b, energy, deficit = arcs()
    w = 2*energy-3+7*deficit
    ordinary = transfer(a,b,w)
    p = np.zeros(len(states),dtype=np.int16)
    for _ in range(100):
        trial=np.minimum(p,ordinary(p,100))
        if np.array_equal(trial,p):break
        p=trial
    else:raise RuntimeError('ordinary potential did not stabilize')
    assert np.all(p[b] <= p[a]+w) and p.min()==-12 and p.max()==0
    left, middle, right = (v.astype(np.uint8) for v in (states[a,0],states[a,1],states[b,1]))
    known = (left>>7)+(right>>7)+((middle>>6)&1)
    ids = 256*states[:,0]+states[:,1]

    @lru_cache(None)
    def prescribed(direction, left7, middle7, right7, middle8):
        inner=2-known.astype(np.int16)-middle8
        actual=deficit+(middle>>7)*(inner-(known==0))
        ok=((left>>7)==left7)&((middle>>7)==middle7)&((right>>7)==right7)
        ok &= ((middle<128)|(inner>=0)) & (actual<=2)
        old, new = (a[ok],b[ok]) if direction==0 else (b[ok],a[ok])
        return transfer(old,new,2*energy[ok]-3+7*actual[ok])

    base=directory/'base21.bin'
    generic=np.full((2,65536),110,dtype=np.int8)
    generic[0,ids]=ordinary(ordinary(p,100),100)
    backward=transfer(b,a,w)
    generic[1,ids]=backward(backward(backward(-p,100),100),100)
    generic.tofile(base)
    files=[base]
    for small,slope,intercept in product((0,1),(-1,1),range(3)):
        allowed=pockets_at_21(slope,intercept) if small else pockets(slope,intercept)
        for j,cells in enumerate(allowed):
            data=np.full((2,65536),110,dtype=np.int8)
            for direction in (0,1):
                v=p.copy() if direction==0 else -p.copy()
                def inside(r,s):return cells[s,r] if direction==0 else cells[r,s]
                radii=(9,8) if small and direction==0 else (10,9,8)
                for r in radii:
                    triple=tuple(inside(t,7) for t in (r-1,r,r+1))
                    if direction==0:triple=triple[::-1]
                    v=prescribed(direction,*triple,inside(r,8))(v,100)
                data[direction,ids]=v
            name=directory/f'h{small}_s{slope}_c{intercept}_p{j}.bin'
            data.tofile(name)
            files.append(name)
    assert len(files)==34
    return files


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--checker',type=Path)
    parser.add_argument('--export',type=Path,help='write the price files for a separate C# run')
    args=parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='square-three-step-') as temporary:
        directory=Path(temporary)
        if args.export:
            args.export.mkdir(parents=True,exist_ok=True)
            make_profiles(args.export)
            return
        files=make_profiles(directory)
        checker=args.checker
        if checker is None:
            compiler=shutil.which('csc') or 'C:/Windows/Microsoft.NET/Framework64/v4.0.30319/csc.exe'
            checker=directory/'corner.exe'
            source=Path(__file__).with_name('verify_square_corner_calibration.cs')
            subprocess.run([str(compiler),'/nologo','/optimize+',f'/out:{checker}',str(source)],check=True)
        log=subprocess.check_output([str(checker.resolve()),'profiles','--forest',*map(str,files)],encoding='utf8',errors='replace')
    assert 'base21.bin; transposed 30, 23, 20; forest True' in log
    entries=re.findall(r'h([01])_s(-?\d+)_c(\d+)_p(\d+)\.bin; transposed (\d+), (\d+), (\d+); forest True',log)
    assert sum(raw[0]=='0' for raw in entries)==15 and sum(raw[0]=='1' for raw in entries)==18
    feasible=[[],[]]
    for raw in entries:
        small,s,c,j,*costs=map(int,raw)
        for z,price in enumerate(costs):
            assert price+7*z>=30
            if price+7*z==30:feasible[small].append((s,c,j,z))
    for group in feasible:
        assert sorted(group)==[(-1,0,1,0),(-1,0,1,1),(1,2,2,0)]
    print('General and side-21 corner equalities (slope, phase, pocket, corner deficit):',sorted(feasible[0]))


if __name__=='__main__':main()
