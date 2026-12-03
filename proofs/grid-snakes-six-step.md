# A six-step recurrence for the longest induced path on a square

**English** · [简体中文](grid-snakes-six-step.zh-CN.md) · [Exact sector verifier](verify_square_period_six.py)

Let $`T_n`$ denote the greatest number of cells inducing a path in the $`n\times n`$ edge grid. For all sufficiently large $`n`$,

```math
T_{n+6}=T_n+8n+16.
```

In particular the bounded correction to the known quadratic has period dividing six. For each fixed integer $`d\ge0`$, the existence of a symmetric shape of length $`T_n-d`$ also repeats every six side lengths. The assertion holds separately for each square isometry.

Both assertions hold whenever

```math
n\ge 4{,}000{,}000(d+1).
```

Use $`d=0`$ for the longest-length recurrence. The proof below gives replacements in both directions that preserve the full pairing of the exterior path ends. A subsequent argument reduces this onset to $`40{,}000(d+1)`$. The correction $`3T_n-2n^2+4n`$ has least eventual period exactly six. Its value is 35 on residue one from side 181, and 38 on residue four from side 112. [Improved onset](grid-snakes-six-step-onset.md) · [Exact residue four and least period](grid-snakes-residue-four.md) · [Residue one](grid-snakes-phase-anchor-audit.md) The sharper exclusion count gives the sufficient onset $`13{,}047+3{,}306d`$. [Sharper onset](grid-snakes-six-step-sharper.md)

## A seven-cell frame around a nearly pure core

Put $`N=n-1`$, $`q_0=\lfloor n/3\rfloor`$, and let $`B_n=2q_0(2n-3q_0-2)+5`$. Thus $`B_{n+6}-B_n=8n+16`$. For $`n\ge17`$ the perimeter estimate gives $`B_n\le T_n\le B_n+23`$. At deficit at most $`d`$ the square after its ten outer rings are removed differs from one diagonal template in at most

```math
K=[25(2(71+3d)+2)]^2\le 12{,}960{,}000(d+1)^2
```

cells, provided the array of window centres has side length exceeding $`25(2(71+3d)+2)`$. This is the common-phase theorem. Reflect the board once if necessary so the template vacancies have $`j-i\equiv c\pmod3`$. [Perimeter and common phase](grid-snakes-second-term.md) · [Geometric word encoding](grid-snakes-square-counts.md)

The same description with more exceptions holds after just seven rings are removed. The inner seam of the eight-row certificate requires one further check. In its full horizontal and shortened vertical scans, the distinct charged edges and vacant exterior sides have total at least $`6n-87`$. The total energy is at most $`6n-16+3d`$, so at most $`71+3d`$ uncharged vacant-vacant edges remain. In the middle of each side these include the seam joining depths seven and eight and all edges farther inward. Depth counts from zero at the board boundary. Starting with the two template rows at depths ten and eleven, recover depth nine, then eight, then seven. At an occupied cell of degree two the three specified neighbours determine the fourth. At a vacant cell with no incident vacant-vacant edge the fourth neighbour is occupied. Discard the columns within three positions of any participating exception, uncharged edge endpoint or path endpoint, and a constant number of cells at the corners. All the remaining reconstructed cells are precisely those of the template. The same argument applies on the other three sides.

We need a bound on the positions of these exceptions. Put $`H=25(2(71+3d)+2)=3600+150d`$. In the square array of three-by-three window centres, let $`S`$ be the set of at most $`H`$ bad centres in the common-phase proof. Choose a wholly clean row and column. Their joint connected component has a single template, since side-adjacent clean windows agree on their overlap. Each other connected component $`A`$ of clean centres lies entirely on one side of that column. In each row meeting $`A`$, take the site closest to the clean column. The next site towards the column is bad. Charges to such bad sites are distinct over all choices of $`A`$ and row, since the bad site's side of the clean column determines its unique charging neighbour. Thus the sum of the row spans of all these components is at most $`H`$. The same argument with the clean row bounds the sum of their column spans by $`H`$. Connectivity makes each span equal to the number of rows or columns met.

For the two indices $`p=|j-i|`$ and $`q=N-|i+j-N|`$, each projection of a component has at most its row span plus its column span many distinct values. Bad centres themselves contribute at most $`H`$ values. Every discrepancy in the ten-ring core occurs at a bad centre or in one of the components just counted. Consequently the set of all its $`p`$ indices has size at most $`3H`$, and the same holds for its $`q`$ indices. This linear projection bound will protect the seven-ring core after the three row propagations above.

## Four long side words

Use the inner end of each eight-bit mask as bit seven. In the open positive sector $`j\gt i`$ read two boundary regions. On the top side their coordinates $`(x,y)`$ are $`(j,i)`$ and on the right side they are $`(N-i,N-j)`$. In both cases $`x-y=j-i`$. In the negative sector use $`(i,j)`$ on the left and $`(N-j,N-i)`$ on the bottom. There $`x-y=i-j`$. Use the seven outer cells $`0\le y\le6`$ for the actual frame. The eighth bit records the first core row. A fixed neighbourhood of each corner is treated separately.

Read each side towards increasing $`x`$. As in the boundary-switch proof, omit eight columns at either end. The four runs charge disjoint edges and degree deficits for these orientations as well. A final seam of a run enters a corner and is never a seam in another run. At most $`b=234+6d`$ arcs across all runs have nonzero slack or positive local degree deficit. The graph of the remaining tight arcs has $`44{,}631`$ possible states and exactly two cyclic strongly connected components, each with 33 states and 45 internal arcs. In a tight run each transition outside a cyclic component crosses an edge of the acyclic graph obtained by contracting its strongly connected components. The longest path in that graph has 13 edges, as verified by assigning unit weight to each intercomponent edge and computing longest distances in topological order. There are at most $`b+4`$ tight runs. Hence at most $`b+13(b+4)=3328+84d`$ transitions across the four sides lie outside the two cyclic components. [Tight-arc certificate](verify_boundary_switches.py) · [Critical side graph](verify_boundary_spectrum.py) · [Condensation height and sector verification](verify_square_period_six.py)

Consider an interval of ordinary times, away from exceptional cells, endpoints, corners and all these nonrecurrent transitions. In either sector the positive difference in its local coordinates has a single vacancy residue. Each pair of consecutive occupied differences gives a staircase in the square core. Along the staircase both grid coordinates are monotone and consecutive vertices advance alternately in the two coordinate directions. For an interval away from the ends of the sector, the staircase touches the frame along one grid edge on each of its two sides. Reflection across the transverse diagonal exchanges those sides and preserves this staircase. In local coordinates the top and right contacts (or the left and bottom contacts) have the **same $`x`$**. Concretely, when depths six and seven in a column are both occupied, the differences there are $`x-6,x-7`$, the two occupied residues. The edge into depth seven leads along exactly that staircase to the contact at the same $`x`$ on the other side. We may compress the intervening path to one edge. It is important to keep both distinct contacts when performing this operation.

## The finite two-sided computation

At the cut before column $`x`$ a sector state has the form $`(k,(a,b),(a',b'))`$, where the pairs of consecutive masks belong to the cyclic side components and $`k=x-c'\bmod 3`$. Here $`c'=c`$ or $`-c`$ according to the sector. Bit seven of the preceding and current masks must agree with the core pattern. At an occupied cell of depth seven check degree two using the two horizontal template neighbours, the inward template neighbour and bit six. These rules give 666 possible states. A move chooses the next mask on each side along the respective tight arcs. Include the induced edges of the two seven-cell columns and the compressed edge exactly when both sides meet the core staircase. Left and right terminals are individual cut edges, with labels for the side and the depth. An internal cycle invalidates the move. There are 677 admissible directed transitions.

A segment records the **ordered pair of boundary states and the complete matching on its labelled left and right terminals**. To append a column, identify terminals on the common cut in pairs, trace all paths, and reject any closed component. An empty interval uses the identity matching. These operations preserve every exterior completion because, once all ports at depths zero through six have been matched, the replaced components subdivide the same abstract edges. Both alternatives induce all grid adjacencies, and neither contains a hidden cycle.

Let $`\mathcal R_t(u)`$ be the set of final-state and matching pairs from the start state $`u`$ in $`t`$ steps. Starting with the identity and appending all possible moves certifies

```math
\mathcal R_t(u)=\mathcal R_{t+6}(u)\qquad(t\ge16,\ \text{every }u).
```

For each of the 666 starts, equality first holds for some comparison ending at length at most 22. The largest reachable set encountered before equality has 353 elements. Equality propagates because appending one column applies the same map to both sets, with phase included in the state. The verifier also assigns a potential to each of the two one-sided components. On every internal arc, the potential difference is $`3w-13`$, where $`w`$ counts occupied cells in bits zero through six of the current mask. Consequently, increasing a side segment by six columns at fixed ends increases its occupied count by exactly 26. All computations use integers. [Verifier including the side graph reconstruction](verify_square_period_six.py)

## Inserting and deleting on the full square

We give the placement argument explicitly because increasing the board size also lengthens staircases that lie far from the chosen interval. Use diamond coordinates

```math
X=j-i,\qquad Y=i+j-N,\qquad p=|X|,\qquad q=N-|Y|.
```

A cell is represented by a pair of positions $`0\le p\le q\le N`$ of the same parity and two canonical signs. The frame at depth $`y`$ has $`q=p+2y`$. For both sectors the straight-side time of this frame cell is $`x=p+y`$. Forbid the $`p,q`$ indices of the ten-ring discrepancies, of both ends of every uncharged vacant-vacant edge in the full horizontal and shortened vertical scans, and of the two path endpoints. Also forbid the frame times of endpoints on the frame and the nonrecurrent side times. The number of forbidden integers is at most

```math
6H+4(71+3d)+4+2+3328+84d\ \le\ 25{,}300+1000d .
```

After discarding the first and last 40 positions, take disjoint blocks of length 120. The stated onset exceeds $`80+120(25{,}301+1000d)`$, so one of the blocks contains no forbidden point. Use its middle 30 positions and leave at least forty positions on each side. Each seven-ring discrepancy arising from row propagation outside the corners has a marked ten-ring discrepancy, edge end or endpoint within grid distance at most six, by the three successive neighbour computations. Both $`p`$ and $`q`$ change by at most one per grid step. The corners removed in reconstruction lie within forty positions of an end in both coordinates. Thus no seven-ring discrepancy has either coordinate in the protected middle interval or in its requisite collar. The four words there use recurrent transitions, all intermediate core tracks are undisturbed, and the segment contains no path endpoint.

Replace the middle interval, simultaneously in both sectors, by 36 columns or by 24 columns, choosing the original terminal states and matching. The equality of supports applies in both directions. Before the interval retain all positions. After it translate the remaining positions by $`+6`$ or $`-6`$, also translating $`N`$ and **both** markers $`p,q`$ that are to its right. Preserve the signs at these markers and all frame bits outside the changed segments. The new occupied set uses precisely the translated exceptional cells as toggles of its core template.

To check the interfaces, retain in the core its outermost ring, every exceptional cell and its grid neighbours. The signed coordinates of neighbouring cells differ by one in both $`X,Y`$. Along an unchanged core track, successive retained template vertices in the signed $`Y`$ order have a compressed edge between them unless a deleted vertex intervenes. Deleted vertices remain ordering barriers. These are the contraction rules of the [square counting theorem](grid-snakes-square-counts.md). On either side of the protected interval, equality, order, bounded offsets and residues of the retained marks are preserved. In particular, comparisons with frame marks $`q=p+2y`$ use only offsets of at most fourteen. Comparisons of two signed $`Y`$ values use the order of their $`q`$ marks and their signs. The fixed buffer exceeds all these offsets, including the neighbours of toggled cells. Therefore the contracted exterior graph and all its edge attachments survive unchanged. An exceptional track may cross the cut in its longitudinal coordinate $`q`$ even if its $`p`$ mark is far away. Its consecutive retained sites are still in the same order, and the stretch only changes the number of suppressed degree-two cells between them. All ordinary tracks meeting the two modified side intervals supply the equal-time connections just checked. Near a cut the two preserved masks on each side specify exactly the same incident edges for the old and new segments. Thus the new induced graph is a path.

For insertion, the four segments add $`4\cdot26=104`$ occupied frame cells. In a square core of side $`m=n-14`$, the number of occupied template cells is $`2m^2/3`$ plus a bounded correction depending only on $`m\bmod3`$ and the template. Increasing $`m`$ by six adds $`8m+24=8n-88`$. The number of added and deleted exceptional core cells is preserved, including its sign for each toggle. Altogether insertion adds $`8n+16=B_{n+6}-B_n`$. Deletion is the reverse length calculation.

Insert in a longest placement on side $`n`$ and delete in one on side $`n+6`$. The two inequalities prove the recurrence with no monotonicity assumption on the old correction sequence. Applied at fixed deficit after this recurrence, the operations preserve $`L-T_n`$.

## Symmetric existence

At the stated onset the square is the tight bounding box of every snake of deficit $`d`$. Indeed, $`3T(n,n-1)\le2n^2-6n+88`$, whereas $`3(T_n-d)\ge2n^2-4n+15-3d`$. Distinct templates disagree in at least four cells of every three-by-three tile, so the template is unique once $`4\lfloor(n-20)/3\rfloor^2\gt 2H^2`$, which holds here. A lattice isometry fixing the noncollinear shape acts faithfully on its path graph. A nonidentity element reverses the path and fixes at most one vertex. An axial reflection or quarter-turn exchanges the slopes. The transverse diagonal reflection fixes the line $`Y=0`$. Its part in the ten-ring core contains at least $`\lfloor2(n-20)/3\rfloor`$ template-occupied cells, because $`X`$ changes by two at each step along that diagonal. At most $`6H`$ of those sites can be discrepancies, since each $`p`$ accounts for at most two sites and at most $`3H`$ different $`p`$ values occur. At least two fixed occupied cells remain at the stated onset. This excludes the transverse reflection.

The remaining reflection $`X\mapsto-X`$ and the half-turn both exchange the two sectors. They preserve $`p,q`$ and the time $`x`$. The half-turn also exchanges the two faces of the sectors. For an invariant placement make the replacement in one sector and prescribe its image in the other. The unaltered exterior stays invariant, including the transported exceptional cells. Insert or delete as above. This proves that each individual symmetry-existence predicate, as well as their union, has six as a period after the stated onset. The actual subset of residues may be empty.
