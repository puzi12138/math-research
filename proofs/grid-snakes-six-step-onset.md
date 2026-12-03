# A six-step recurrence for the longest square snake

**English** · [简体中文](grid-snakes-six-step-onset.zh-CN.md) · [Pairing verifier](verify_square_six.py)

Let $`T_n`$ be the maximum number of cells inducing a path on the $`n\times n`$ grid. For every $`n\ge40\,000`$,

```math
T_{n+6}=T_n+8n+16. \qquad (1)
```

Fix an integer deficit $`d\ge0`$. For every $`n\ge40\,000(d+1)`$, a placement of length $`T_n-d`$ with any specified board symmetry exists if and only if such a placement exists at side $`n+6`$ and deficit $`d`$. At these sizes the bounding square is full. We first obtain a larger onset using the eight-row estimate alone and then use the three-step corner bound for the stated onset.

## How many positions have to be protected?

For a path of length $`L\ge T_n-d`$ put $`R=3L-2n^2+4n`$. The four-corner construction gives $`R\ge33-3d`$. The sum $`E`$ of the number of vacant-vacant edges and the exterior unit sides of vacant cells equals $`6n-1-R`$. The eight-row bound charges at least $`6n-87`$ of this energy. Thus at most $`z=53+3d`$ vacant-vacant edges remain uncharged. These include all edges internal to the square remaining after eight rings are removed. They also include the seam from depth seven to depth eight along the middle of each side. Depth starts at zero. [Eight-row bound](grid-snakes-second-term.md) · [Four-corner construction](grid-snakes-improved-corners.md)

Consider window centers in the square remaining after ten rings are removed. A $`3\times3`$ window is bad if expanding it by one cell in all directions reaches a marked endpoint of one of the relevant vacant-vacant edges or of the path. There are at most $`H=25(2z+2)`$ bad centers. Each good window has one of the six diagonal templates, and adjacent good windows have the same template. When the array of centers has side greater than $`H`$, a whole good row and a whole good column exist. Let $`G`$ be their good component. For each four-connected component $`U`$ of the complement of $`G`$, every row it meets contains a bad center belonging to $`U`$: starting in $`U`$, move towards the good column and consider the last cell before first reaching $`G`$. The column version follows by transposition. If $`U`$ contains $`b_U`$ bad centers, both its row and column spans are therefore at most $`b_U`$, and $`\sum b_U\le H`$. The template of $`G`$ covers all remaining centers. [Local template rule](grid-snakes-local-structure.md)

Reflect the square if necessary so that the template vacancies satisfy $`j-i\equiv c\bmod3`$. Write $`N=n-1`$, $`p=|j-i|`$, $`q=N-|i+j-N|`$. All $`p`$ values of a component $`U`$ belong to an interval of at most $`2b_U`$ integer positions; the same holds for $`q`$. All disagreement coordinates in the ten-ring core are consequently covered by at most $`2H`$ intervals of total length at most $`4H`$.

To include the three further layers at depths seven through nine, use the longitudinal coordinate $`x`$ of the folded sides below. On each side mark at most $`H`$ transverse positions from the row or column projection of the bad centers, plus the positions of the ends of uncharged edges and the two path endpoints. There are at most $`H+2z+2`$ marks per side. If $`14\le x\le N-14`$ and $`x`$ has distance greater than three from them, depths ten and eleven agree with the template on enough consecutive cells to recover three layers outwards. At each occupied cell the two horizontal neighbours and the inward neighbour determine the outward neighbour by degree two. At each vacant cell its outward neighbour must be occupied, since a vacant-vacant seam would have been marked. Thus the three new layers agree with the template there. On these layers $`p=x-y,q=x+y`$ for depth $`y`$. The two coordinates of any additional disagreement are within twelve of a mark or within a constant distance of an end of the word.

## The ordinary interval

Read the central part of each side in eight-bit slices, dropping eight positions at either end. The four scans can be oriented separately: their edge charges and degree deficits remain disjoint. Their total slack is at most $`232+6d`$, and at most two other steps have positive degree deficit. The tight zero-deficit graph has exactly two strongly connected components containing cycles, each with 33 vertices and 45 arcs. Its condensation has longest path of length 13. At most

```math
b=234+6d+13(238+6d)=3328+84d
```

steps across all sides fail to be internal to those two components. [Slack calculation](grid-snakes-extremal-entropy.md) · [Independent graph verification](verify_square_six.py)

Choose a common starting time $`x_0`$. Exclude distance 80 about all marked $`p,q`$ positions. The deep intervals exclude at most $`324H`$ positions. The three added layers exclude at most $`4\cdot187(H+2z+2)`$, with 400 further positions reserved for corners and word ends. Exclude distance 40 about each of the $`b`$ exceptional side steps. The resulting bound

```math
324H+4\cdot187(H+2z+2)+400+81b \lt 4\,000\,000(d+1)
```

follows from $`H\le2700(d+1),z\le53(d+1),b\le3328(d+1)`$. Thus some $`x_0`$ permits 22 consecutive ordinary steps, with the required margins.

**Improved onset using the corners.** The three-step corner accounting gives $`R+U\le42`$, where $`U`$ counts unpaid vacant-vacant edges. These include the seam from depth seven to eight in the middle of each side and all deeper edges. Hence $`U\le9+3d`$ and there are at most $`s=20+6d`$ sources (edge ends and path endpoints). Each source covers a connected five-by-five square of bad centers clipped to the center array, entirely in one complementary component. If a component receives the squares of $`a`$ sources, each of its rows and columns belongs to a projection of one of these squares. Its two spans are each at most $`5a`$. Thus the deep projections are covered by at most $`2s`$ intervals of total length at most $`20s`$, costing at most $`340s`$ positions with the 80-position margins. For the three layers reconstructed outwards, if the transverse position is farther than five from every source projection, all seven necessary columns avoid the two-cell neighbourhoods of the sources and lie on clean whole lines through $`G`$. A disagreement in these layers therefore projects within five of a source longitudinally, and its $`p,q`$ differ by at most another nine. Radius $`80+5+9=94`$ about the source positions costs at most $`189s`$ positions on each side. [Three-step corner certificate and accounting](grid-snakes-square-explicit-phase.md)

The bound $`R\ge33-3d`$ also reduces the total slack to $`196+6d`$. There are $`b_0\le198+6d`$ nontight or deficient steps across the four central runs. Their removal gives at most $`b_0+4`$ tight runs. Within each such run the steps internal to a cyclic component form at most two intervals, since the condensation is acyclic and has only two cyclic components. The bad steps in the central runs therefore number at most $`b_0+13(b_0+4)`$ and occupy at most $`2(b_0+4)+4`$ intervals in aggregate. Enlarging each bad interval by 24 possible starts suffices to avoid all bad steps in 22 consecutive columns. The total number of excluded starting positions is at most

```math
340s+4\cdot189s+400+b_0+13(b_0+4)+24[2(b_0+4)+4]\lt 40\,000(d+1).
```

This proves the stated onset. Clockwise corner accounting bounds $`U`$; the four runs in their folded orientations are estimated separately with the original slack potential.

## Preserving the full path

In the positive-difference sector read the top as $`(i,j)=(y,x)`$ and the right as $`(N-x,N-y)`$. Transpose for the negative sector. Read actual placements at depths $`y=0,\ldots,6`$. In the ordinary interval every occupied edge from depth six to seven at the top enters the staircase on the two differences $`x-7,x-6`$. It emerges on the right at exactly the same $`x`$: the antidiagonal reflection exchanges its ends, and alternation on a staircase gives a single such crossing at each end. Contract the intervening part of the staircase to an edge. Each transverse cut now has at most fourteen ports.

The finite check takes the two side states from either of the two cyclic components. It enforces the depth-seven template at phase $`x-c\bmod3`$ and checks degree two at occupied depth-seven cells using their three template neighbours and the depth-six bit. In each step it retains the complete matching of the external ports. Joining two already connected vertices closes a cycle and rejects the concatenation, including a cycle of two parallel edges. There are 666 states and 677 surviving arcs. From each of the 666 starts the sets of possible (end state, external matching) agree exactly for lengths 16 and 22. The largest set seen has 353 elements. On each one-side component $`3|b\cap\{0,\ldots,6\}|-13`$ is a potential difference, also checked on every arc. With fixed ends six extra steps on one side therefore contribute exactly 26 occupied frame cells. [Full certificate](verify_square_six.py)

To see the effect on the rest of the board, mark both $`p`$ and $`q`$ of each core disagreement. Retain the first core ring and all exceptional cells and their neighbours. Along each template track compress each intervening pure path to an edge; a deleted template site is retained as an order barrier. Grid adjacency tests unit differences in the signed coordinates $`j-i,i+j-N`$. Track identity uses equal or neighbouring signed differences and a residue test. Order on a track uses only sign and the order of $`q`$. Frame sites at depth $`y`$ have $`q=p+2y`$ and are read at $`x=p+y`$. [Detailed word encoding and contraction](grid-snakes-square-counts.md)

When an interval gains six steps, move $`N`$ and all marks to its right forward by six; reverse the move for a shortening. The protected margins preserve all orders, residues, and bounded-difference comparisons between marks and exterior slots. Neighbours change each coordinate by at most one, the depth-seven collar uses $`q=p+14`$, and same-track comparisons look at an adjacent layer at most. Every mark is well outside the 22-step patch. The prefix frame remains fixed and the suffix frame shifts by six. Near the word ends, seams between the triangular side charts and any track crossing zero difference retain their original contacts. Hence the outside contracted graph and its ports are preserved. Each sector replacement preserves the state on both cuts and the matching of all ports. Subdividing contracted paths therefore again gives one induced path.

The template in the side-$`m`$ core, $`m=n-14`$, has $`2m^2/3`$ cells plus a function of its residue and phase. The net contribution of disagreements stays fixed. Increasing $`n`$ by six adds $`8n-88`$ template cells and $`4\cdot26=104`$ frame cells. Apply the extension to a maximizer at $`n`$ and the shortening to a maximizer at $`n+6`$ to obtain (1).

For symmetry, uniqueness of the template follows by comparing different patterns on disjoint $`3\times3`$ tiles against at most $`H^2`$ disagreements in the ten-ring core; the given onset suffices. A symmetry changing the slope is impossible. A diagonal reflection perpendicular to the template direction would fix many occupied axis sites: the axis meets each row once and at most $`\sum b_U\le H`$ such sites can be exceptions. A path reversal fixes at most one site. The remaining possibilities, the parallel diagonal reflection and the half-turn, both exchange the two sectors and preserve $`x`$; the half-turn also interchanges their faces. For a symmetric input choose one replacement and take its isometric image in the other sector. Signs on the outside markers commute with the time shift. Applying (1) in each direction preserves the prescribed exact deficit and proves the symmetry assertion.
