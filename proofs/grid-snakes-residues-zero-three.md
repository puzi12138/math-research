# The maximum square-grid snake when three divides the side

[简体中文](grid-snakes-residues-zero-three.zh-CN.md) · [Construction certificate, including the seeds](verify_square_zero_three.py) · [Upper-bound certificate](verify_square_zero_three_upper.py)

Let $`T_n`$ denote the largest number of cells inducing a path in the $`n\times n`$ square grid. For every multiple of three with $`n\ge21`$,

```math
T_n=\frac{2n^2-4n+39}{3}.
```

At $`n=21,24,27,30`$ the lengths are $`279,365,463,573`$. The construction also gives $`T_{18}\ge205`$. The previous six-phase upper bound allowed the two corrections $`36,39`$ in $`Q_n=3T_n-2n^2+4n`$. The earlier four-corner construction attained $`36`$. [Earlier upper bound](grid-snakes-square-explicit-phase.md) · [Four-corner lower bound](grid-snakes-improved-corners.md)

## Constructing the paths

Coordinates $`(i,j)`$ start at the top left at $`(0,0)`$, and $`N=n-1`$. Two binary seed boards of sides $`b=27,30`$ are given in the certificate. In their cores $`[8,b-9]^2`$, and in all enlarged cores, the vacant cells are exactly $`i-j\equiv1\pmod3`$. Record each of the four eight-cell side strips as a word of masks, with bit zero on the exterior. Order the faces top, right, bottom, left. Read their tangential coordinates $`t`$ from the north-east corner for the first two and from the south-west corner for the other two. The cells at depth $`s`$ in the four masks are respectively

```math
(s,N-t),\quad(t,N-s),\quad(N-s,t),\quad(N-t,s).
```

For $`n=b+6k`$, insert $`k`$ copies of the indicated six-mask word immediately before seed position $`t`$ on each face. Fill the core by the rule above. The cuts are at least eight positions away from the ends, hence the two copies of each corner square agree. All numerical masks are in decimal.

| Seed | Face | $`t`$ | Repeated masks |
|---:|:---|---:|:---|
|27 or 30|Top|10|217, 109, 183, 216, 111, 177|
|27 or 30|Right|10|219, 109, 181, 221, 99, 178|
|27|Bottom|13|186, 203, 109, 181, 221, 99|
|27|Left|13|182, 219, 109, 183, 216, 108|
|30|Bottom|10|186, 203, 109, 181, 221, 99|
|30|Left|10|179, 217, 109, 183, 216, 110|

Each six-mask word has 30 occupied bits. On increasing $`n`$ by six the four sides gain 120 cells. The core side $`m=n-16`$ grows by six, and its two-in-three template gains $`4m+4(m+6)=8n-104`$ cells. Thus the total increment is $`8n+16`$. The seeds contain 463 and 573 cells and have endpoint pairs $`((15,1),(26,6))`$ and $`((6,0),(23,29))`$, respectively. This gives the claimed length on both progressions.

## Connectivity for every repetition

Retain all selected cells of boundary depth at most eight. In the pure core the pairs of signed differences $`j-i=a,a+1`$, $`a\equiv0\pmod3`$, form disjoint monotone staircases. Increasing $`i+j`$ orders each staircase. Its intersection with the square core is contiguous, and each end has depth eight. On each staircase join consecutive retained cells in this order. Together with every original edge having an endpoint at depth less than eight, this gives a multigraph of which the original induced graph is a subdivision.

Scan in layers $`p=|j-i|`$. A retained cell is identified inside its layer by the two signs of $`j-i,i+j-N`$ and its depth $`s`$. Its possible coordinates are $`(s,s+p),(s+p,s),(N-s-p,N-s),(N-s,N-s-p)`$ with $`2s+p\le N`$ and coincident coordinates identified. Write a layer as the list of its occupied positions and all edges for which it is the last layer. An edge joins positions in the same or consecutive layers, since the contracted edges also involve only two consecutive signed differences. In coordinates $`d=j-i`$ and $`e=i+j-N`$, ordinary grid adjacency is precisely $`|\Delta d|=|\Delta e|=1`$.

Take the reference side $`n_*=b+72`$, and let $`U`$ be its first 40 layers and $`V`$ the remaining $`n_*-40`$. Let $`W`$ be layers $`40,\ldots,45`$ at side $`n_*+6`$. For all $`a\ge0`$ the layer word at $`n_*+6a`$ equals $`UW^aV`$. To verify this identity, the mask at a shell position of depth $`s`$ is read at tangential coordinate $`r=N-p-s`$ on its face, and $`|e|=N-p-2s`$. In the first forty layers and their neighbours, $`p\le40`$ and $`r\ge50`$. The mask lies past the fixed prefix of its side word. Increasing $`n`$ by six preserves its position relative to the fixed suffix or its residue in the repeated word. On the last $`|V|`$ layers, including the preceding layer, $`N-p\le62`$. Here $`r\le62`$ is measured from the fixed prefix and cannot reach the suffix, which starts no earlier than position 82. In intervening layers and their required neighbours, $`p\ge39`$ and $`N-p\ge58`$. Every mask is in its repeated word, with period six. The sign positions and ordinary edges follow from $`d,e`$. For the compressed edges, pair membership depends on $`d\bmod3`$, and consecutive retained cells are sorted by $`e`$. When $`N-p\ge19`$, the two possible ends of a staircase are separated by sign and their order on either end depends only on their layer offsets. Near the far end the exact value of $`N-p`$ fixes all comparisons. These tests give the asserted word for every repetition.

At each cut keep the partition of the last layer by connectivity through the processed graph, the current degree of each of its vertices, the number of completed components and the number of retired degree-one vertices. Read all edges with multiplicity. Reject a cycle or degree above two, and check degree one or two when each vertex retires. The certificate verifies the following complete-state equalities on the two explicit seed words.

| Seed | Lengths of $`U,W,V`$ | Retired endpoints after $`U`$ | Complete state after $`UW`$ | Final components and endpoints after $`UV`$ |
|---:|:---:|---:|:---|:---:|
|27|40, 6, 59|0|equal to the state after $`U`$|1, 2|
|30|40, 6, 62|2|equal to the state after $`U`$|1, 2|

Induction on $`a`$ now proves connectivity and the two endpoint conditions. For all earlier members of both progressions the certificate walks the entire induced graph directly. It does the same for the additional witnesses of sides $`18,21,24`$. [All seeds, masks and state updates](verify_square_zero_three.py)

## Excluding the next length from side 24

For a path of $`L`$ cells write $`Q=3L-2n^2+4n`$ and $`E=6n-1-Q`$, the number of vacant–vacant edges plus vacant exterior sides. We use the published eight-row corner calibration. Each straight side run of length $`n-16`$ has guarded arc weight $`2g-3+7\delta`$, where $`g`$ counts the charged energy and $`\delta`$ bounds its true endpoint deficit from below. Its integer potential $`p`$ gives nonnegative reduced costs. Let $`U_0`$ count uncharged vacant–vacant edges, let $`S`$ sum reduced costs between the initial and final three transitions on each run, and let $`D\le2`$ be the total charged deficit. Each corner with these three steps attached on either side has adjusted charge at least 30, including seven times its corner deficit. Telescoping gives

```math
2E\ge12(n-16)+120-7D+2U_0+S.
```

Consequently $`Q\le42`$. Equality forces $`D=2`$, $`U_0=S=0`$, and adjusted charge exactly 30 separately at every corner. At $`n\ge24`$ the two three-step ends on each run are disjoint. All edges incident to the depth-eight core with two vacant ends are uncharged. No path endpoint can lie in that core since both units of true deficit have already been charged in the frame. [Calibration and energy partition](grid-snakes-square-explicit-phase.md) · [Three-cell rule](grid-snakes-local-structure.md)

Assume $`Q=42`$. All $`3\times3`$ windows centred in $`[10,N-10]^2`$ satisfy the diagonal rule, and overlapping windows fix one common template throughout $`[9,N-9]^2`$. At depth nine the horizontal neighbours and the inward neighbour of an occupied cell uniquely determine its outer neighbour by degree two. At a vacant cell the outer neighbour is occupied because their edge would otherwise be uncharged. This recovers depth eight at tangential distances at least ten from both ends, and then depth seven at distances at least eleven.

In an oriented corner with clockwise outgoing coordinate $`x`$ and inward coordinate $`y`$, write its template as $`y\equiv\sigma x+c`$. In $`[7,11]^2`$ there are only ten positions not fixed by the preceding argument. For minimum coordinate eight the larger coordinate may be eight or nine. For minimum coordinate seven it may be seven through ten. The opposite board sides are far enough since $`N-11\ge12`$. Enumerate these ten bits. Each occupied point of $`[8,10]^2`$ must have degree two and each vacant one must have four occupied neighbours. Known degrees anywhere cannot exceed two and a full unit square cannot occur. In the order $`(\sigma,c)=(-,0),(-,1),(-,2),(+,0),(+,1),(+,2)`$, respectively, $`2,2,1,4,3,3`$ inner patterns survive.

For each surviving pattern the true depth-seven bits in the preceding, middle and following slice and the depth-eight bit of the middle slice are known for each tangential position $`8,9,10`$. Evaluate the actual eighth-cell deficit in these three transitions. Start with $`p`$ on the incoming half-side and $`-p`$ on the outgoing half-side at their distant ends. Minimize across the three prescribed transitions in their respective orientations, replacing values above 100 by 100. This still gives lower bounds. The same relaxation applied at an equal price of 30 can only admit additional patterns. Along the remaining run the original reduced costs are nonnegative. All lower bounds still telescope around the square. For each pair of resulting terminal prices, the published transposed $`8\times8`$ corner enumerator gives the minimum of twice the corner energy plus both prices, separately at corner deficit $`z=0,1,2`$.

| Local template | Corner deficits $`z`$ allowing adjusted charge 30 |
|:---:|:---|
|$`(-,0)`$|0, 1|
|$`(-,1),(-,2),(+,0),(+,1)`$|none|
|$`(+,2)`$|0|

The calculation tests fifteen profiles and three corner deficits in each. The verifier builds them from mask triples and checks the price inequalities. It calls the existing corner enumeration in the geometrically transposed direction. [Profile verifier](verify_square_zero_three_upper.py) · [Transposed corner enumeration](verify_square_corner_calibration.cs)

Reflect the square to give the first corner positive slope. Its successor has phase $`(-\sigma,N+\sigma c\bmod3)`$. When $`3\mid n`$, the four phases are respectively $`(+,0),(-,2),(+,0),(-,2)`$ for initial phase zero, $`(+,1),(-,0),(+,2),(-,1)`$ for phase one, and $`(+,2),(-,1),(+,1),(-,0)`$ for phase two. Each list contains a corner that cannot have charge 30. This excludes $`Q=42`$. Since $`Q`$ is divisible by three, $`Q\le39`$. The constructed paths attain this bound for every multiple of three from 24 on.

## The board of side 21

The run between two eight-cell corners now has length five. Give each corner the last two transitions of its incoming side and the first three of its outgoing side. With the ordinary guarded transitions, starting at $`p`$ and $`-p`$ respectively, the transposed corner checker gives raw minima $`30,23,20`$ for $`z=0,1,2`$. Adding $`7z`$ gives at least 30. All five transitions of each side are accounted for once. The preceding energy inequality again gives $`Q\le42`$, with $`U_0=0`$ and $`D=2`$ at equality.

At equality the single $`3\times3`$ window $`[9,11]^2`$ in the centre has one of the six templates. For each template enumerate the sixteen remaining bits of the $`5\times5`$ core $`[8,12]^2`$. A vacant core cell forces every outside neighbour to be occupied and requires all of its known neighbours occupied. An occupied core cell with $`j`$ known occupied neighbours requires exactly $`2-j`$ occupied outside neighbours. Each cell of the surrounding ring $`[7,13]^2\setminus[8,12]^2`$ is adjacent to exactly one core cell, except for its four extreme corners, whose bits are free. This enumerates every admissible central square. Discard a known degree above two or an occupied unit square, and project each surviving assignment to the local corner $`[7,11]^2`$. The six template counts for distinct projections, in the same order as above, are $`2,2,4,4,3,3`$.

Apply the two incoming and three outgoing prescribed transitions to these eighteen profiles. The only local phases and corner deficits reaching the adjusted charge 30 are again $`(-,0)`$ at $`z=0,1`$ and $`(+,2)`$ at $`z=0`$. The same four-corner comparison excludes $`Q=42`$. The 279-cell witness therefore attains the maximum. [Independent transposed profile calculation](verify_square_zero_three_upper.py)
