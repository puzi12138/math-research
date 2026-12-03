# The correction on square grids of side five modulo six

**English** · [简体中文](grid-snakes-residue-five.zh-CN.md) · [Initial 23-square](seed-23-Q36.txt) · [Standalone integer verifier](verify_five_family.py)

Let $`T_n`$ be the greatest number of cells inducing a path on an $`n`$ by $`n`$ board. For all $`n\equiv5\bmod6`$ with $`n\ge161`$,

```math
T_n=\frac{2n^2-4n+36}{3}.
```

The lower construction has this order for every $`n=23+6k`$, $`k\ge0`$. The previous phase-dependent upper bound gives $`3T_n-2n^2+4n\le36`$ on this progression at $`n\ge157`$, whose first eligible member is 161. [Published phase upper bound](grid-snakes-square-explicit-phase.md)

## Four boundary words

Use zero-based coordinates $`0\le i,j\le N=n-1`$. The seed at $`n=23`$ has 334 selected cells and endpoints $`(7,2),(16,0)`$. It was obtained by joining four forest corners to eight boundary halves and checking the induced graph. The final certificate starts with the recorded square and uses integer arithmetic throughout. On depths $`s=0,\ldots,7`$ read four eight-bit words in the following charts, where $`x`$ ranges from 0 to $`N`$.

| Side | Cell $`(i,j)`$ at time $`x`$ and depth $`s`$ | Repeated six masks |
|---|---|---|
| Top | $`(s,N-x)`$ | $`178,219,109,181,221,99`$ |
| Right | $`(x,N-s)`$ | $`182,219,109,183,216,108`$ |
| Bottom | $`(N-s,x)`$ | $`178,219,109,183,216,110`$ |
| Left | $`(N-x,s)`$ | $`183,216,108,182,219,109`$ |

In each seed word insert $`k`$ copies of its six masks before the original mask at time 10. Bit $`s`$ specifies depth $`s`$. At a corner covered by two sides the words agree, since the first and last eight masks were preserved. Fill the side-$`(n-16)`$ interior with all cells for which $`j-i\not\equiv0\bmod3`$. At $`k=0`$ the seed has exactly this core. Each inserted side block has 30 occupied bits, so together they add 120 frame cells. Corner overlaps are unchanged. In the inner square of side $`m=n-16\equiv1\bmod3`$ the template has $`(2m^2-2)/3`$ cells. Increasing $`m`$ by six adds $`8m+24=8n-104`$ cells there. The total gain is $`8n+16`$, which preserves the correction 36.

## Connectivity for arbitrarily many insertions

Retain the true grid vertices of depths zero through eight. In the remaining core the neighbouring occupied difference levels $`d,d+1`$, $`d\equiv1\bmod3`$, form a single staircase. Its coordinate $`i+j`$ increases strictly along the path. Every staircase touches the depth-eight rim at both ends, and all its retained vertices can be ordered by $`i+j`$. Compress the part between consecutive retained vertices to a single edge. This keeps every adjacency to the frame. Expanding each edge recovers a path of degree-two internal cells, so the compressed graph detects connectivity, cycles and endpoints exactly.

Read the graph by layers $`p=|j-i|`$, using a slot $`(\mathrm{sgn}(j-i),\mathrm{sgn}(i+j-N),s)`$ for each selected cell of depth $`s\le8`$. Here the sign of zero is zero. The slots of a layer specify unique cells. Every true unit edge changes $`p`$ by one. A compressed edge joins levels in the same double diagonal, so its two $`p`$ values differ by at most one. Record each edge at the later layer and retain parallel edges. The state after one layer gives the occupied frontier vertices and their degrees, their partition by connection through the scanned portion, the number of completed components, and the number of finalized endpoints. Reject any edge closing a cycle and any finalized degree other than one or two. An empty final layer must leave one completed component and two endpoints.

For $`k\ge8`$ the full layer word has the form $`UW^{\,k-8}V`$, where $`|U|=30`$, $`|W|=6`$ and $`|V|=41`$. To see this directly, in the nearest-side chart a depth-$`s`$ frame cell in layer $`p`$ has time $`x=N-p-s`$. The seed suffix is read when $`p+s\le12`$, the seed prefix when $`N-p-s\le9`$, and elsewhere the six masks depend only on $`p+s\bmod6`$, since $`N\equiv4\bmod6`$. Corner charts agree at ties. In the region $`p,N-p\ge25`$ the slots of all depths and the adjacent layer are on the repeated parts. The core rim cells on difference level $`d`$ have signed longitudinal coordinates $`i+j-N=\pm(N-|d|-16)`$. Thus the order of the rim slots on each two-level staircase is fixed there. Its edges depend only on the sign and the residue of $`d`$ modulo three. All middle layer records consequently repeat every six. At the first end only $`p`$ and its residue affect the slots and their neighbours. At the far end only $`N-p`$ and the residue of $`p`$ affect them, including all coincidences on $`i+j=N`$. Form $`U,V`$ by splitting the word at $`k=8`$ before layer 30. This lies in the middle region even after allowing for adjacent layers. An increase of six in $`n`$ inserts the same six records $`W`$ and leaves the end portions fixed. This proves the asserted word identity for every $`k\ge8`$.

The verifier reads $`U`$ and $`UW`$ and obtains exactly the same state, including the full connection partition and the numbers of closed components and endpoints. The suffix $`V`$ and the empty layer give precisely one component and two endpoints. Induction proves that all the words $`UW^{\,k-8}V`$ produce a single induced path. Direct checks of the full grid and its compressed graph cover $`0\le k\le10`$. The first three lengths are 334, 534 and 782. Together with the upper bound this proves the theorem. [Verifier](verify_five_family.py)
