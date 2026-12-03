"""Exact reflection-constrained corner minima by direct symmetric column enumeration.

Run python verify_diagonal_reflection.py next to the supplied signed-byte phase
table, or pass an alternative path. No search thresholds or forest filter.
"""
from array import array
from functools import cache
from hashlib import sha256
from pathlib import Path
import sys

def enumerate_symmetric(profile):
    full=255
    masks=range(256)
    raw=Path(profile).read_bytes()
    assert sha256(raw).hexdigest()=='a8d85399da568c91cd65a4740a91210525b7b8d216d7b8c828683a4847d27e3f'
    prices=array('b',raw)
    assert len(prices)==2*65536
    own=[((~b)&1)+((~b)&((~b)>>1)&127).bit_count() for b in masks]
    seam=[[((~(a|b))&full).bit_count() for b in masks] for a in masks]
    chosen=[0]*9
    minima=[[10**6,10**6],[10**6,10**6]]
    count=0

    @cache
    def last_column(left,cur,deficit):
        result=[10**6,10**6]
        for u in masks:
            overlap=u & cur
            if overlap & (overlap>>1):continue
            # At cells (7,i), i<7, the transpose cell (i,7) has identical
            # degree and has not yet been charged. The (7,7) cell is single.
            inside=(left,(cur<<1)&full,cur>>1,u)
            too_many=((inside[0]&inside[1]&inside[2])|(inside[0]&inside[1]&inside[3])|
                      (inside[0]&inside[2]&inside[3])|(inside[1]&inside[2]&inside[3]))
            if too_many&cur&127:continue
            d=deficit+4*(cur&127).bit_count()-2*sum((v&cur&127).bit_count() for v in inside)
            if cur&128:
                deg=2*int(bool((cur&64)))+2*int(bool(u&128))
                if deg>2:continue
                d+=2-deg
            if d not in (0,2):continue
            val=(2*seam[u][cur]+prices[u*256+cur]+prices[65536+cur*256+u])
            result[d//2]=min(result[d//2],val)
        return result

    def extend(x,left,cur,diag,deficit,energy):
        nonlocal count
        # The previous seven-cell row has now been fixed by transpose.
        # For each occupied cell of cur, the three neighbours other than right
        # are collectively known except the outside row 8, which is U=V.
        # x<8, so bit x of U is not yet fixed by the corner's earlier columns.
        diag+= (cur>>x)&1
        if diag>1:return
        chosen[x]=cur
        if x==7:
            # Every U shares both roles as exterior cut. The whole 8x8 is now known.
            prior=2*(energy+own[cur]+seam[left][cur])
            tail=last_column(left,cur,deficit)
            for j in (0,1):
                minima[diag][j]=min(minima[diag][j],prior+tail[j])
            count+=1
            return
        # A new column must agree with the transposed earlier columns in its
        # first x+1 bits. The square test and exact degree of cur's first seven
        # cells are safe here. Energy omits the yet-unread outgoing seam.
        fixed=sum(((chosen[j]>>(x+1))&1)<<j for j in range(x+1))
        for hi in range(1<<(7-x)):
            nxt=fixed | (hi<<(x+1))
            overlap=cur&nxt
            if overlap&(overlap>>1):continue
            up=(cur<<1)&full
            down=cur>>1
            triples=(left&up&down)|(left&up&nxt)|(left&down&nxt)|(up&down&nxt)
            if triples&cur&127:continue
            degsum=sum((t&cur&127).bit_count() for t in (left,up,down,nxt))
            d=deficit+2*(cur&127).bit_count()-degsum
            if d<=2:
                extend(x+1,cur,nxt,diag,d,energy+own[cur]+seam[left][cur])

    for first in masks:extend(0,0,first,0,0,0)
    assert minima==[[58,44],[40,26]],minima
    print('Completed symmetric corner prefixes:',count)
    print('Minima by selected diagonal count 0/1 and corner deficit 0/2:',minima)
    return minima

if __name__=='__main__':
    from verify_improved_corners import old_arm, improved_arm
    for n in range(15,61):
        N=n-1
        upper=[(x,N-y) for x,y in (improved_arm(n-2) if n%3 else old_arm(n-2))]
        walk=upper[::-1]+[(0,0)]+[(y,x) for x,y in upper]
        grid={u:i for i,u in enumerate(walk)}
        assert len(grid)==len(walk)==2*(n//3)*(2*n-3*(n//3)-2)+5+2*int(n%3!=0)
        for u,i in grid.items():
            x,y=u
            assert 0<=x<n and 0<=y<n and (y,x) in grid
            adj={grid[v] for v in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)) if v in grid}
            assert adj=={k for k in (i-1,i+1) if 0<=k<len(grid)}
    print('Explicit reflected lower bounds verified for 15 through 60.')
    default=Path(__file__).with_name('phase_g7_25_s1_c0.bin')
    enumerate_symmetric(sys.argv[1] if len(sys.argv)>1 else default)
