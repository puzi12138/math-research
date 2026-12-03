# The bounded correction to the longest square snake is eventually periodic

**English** · [简体中文](grid-snakes-square-periodicity.zh-CN.md)

Let $`T_n`$` be the maximum number of cells inducing a path on the `$`n\times n`$` grid. Write `$`q=\lfloor n/3\rfloor`$` and `$`B_n=2q(2n-3q-2)+5`$`. There exist effectively computable integers `$`P,n_0`$` and a list `$`a_0,\ldots,a_{P-1}`$` in `$`\{0,\ldots,23\}`$ such that

$$
T_n=B_n+a_{n\bmod P}\qquad(n\ge n_0).
$$

In particular, $`T_n`$` is eventually a quadratic quasipolynomial with quadratic coefficient `$`2/3`$` and linear coefficient `$`-4/3`$. This proof gives a finite construction for the correction table. Its period, onset and entries have yet to be evaluated. For related fixed-height length formulas see [Blondin Massé and Goupil](https://arxiv.org/abs/2606.13155) and [Niu](https://arxiv.org/abs/2611.26640).

## Moving discrepancies towards the boundary

We use two consequences of the [eight-row boundary estimate](grid-snakes-second-term.md). First, $`B_n\le T_n\le B_n+23`$` for `$`n\ge17`$`. Second, for all effectively sufficiently large `$`n`$`, every optimizer agrees on `$`[a,b]^2`$`, `$`a=10`$`, `$`b=n-1-a`$`, with a single diagonal pattern apart from at most `$`M=[25(2\cdot71+2)]^2`$` cells. Reflect the board if needed. Its reference vacancies now satisfy `$`r=j-i\equiv c\pmod3`$.

Use every diagonal $`r\equiv c`$` with no discrepancy in the core as a vacant wall. Allow all such lines outside the core as virtual walls. Consecutive walls `$`r_0,r_1`$` differ by at most `$`D=3(M+1)`$`, since each missing wall contains a discrepancy. Handle each strip between them separately. The rows in which the *whole* section from `$`r_0`$` through `$`r_1`$ lies in the core form the integer interval

$$
J=[\max(a,a-r_0),\ \min(b,b-r_1)].
$$

On a clean row the interior of the section contains the same mask, consisting of pairs of consecutive $`r`$` values between consecutive reference vacancies. Two successive clean rows contain one edge between the rows per pair. In `$`(i,r)`$` coordinates a downward edge maps `$`r`$` to `$`r-1`$. It joins the upper larger entry to the lower smaller entry of the same pair. All within-row edges of that pair join its two entries.

Consider a run of at least three clean rows in $`J`$`. Suppressing an interior row shortens each of these disjoint paths by two vertices, preserving the incidences at the first and last rows. Inserting a clean row between two clean rows is the inverse operation. Formally we edit the ordered sequence of masks with its interface rule `$`r\mapsto r-1`$, placing the resulting sequence back in the original interval once its length is restored. The two end masks of the interval stay fixed. Every edge across a lateral wall would need an occupied wall vertex. Edges leaving the core at a tip are untouched, since interior rows of a full section have both wall cells in the core and its first and last rows keep their interfaces. Thus these replacements preserve the fact that the induced graph is one path even if the displaced section contains a path endpoint.

There are at most $`M`$` rows with a discrepancy in `$`J`$`. Retain the first and last row of each clean run, or its only row if the run has length one. Place all removed rows in one run that originally had at least three rows. All insertions and deletions use the same clean mask in this strip, so the total number of occupied cells is unchanged. All nonclean rows now occur within `$`3M+2`$` rows of one of the ends of `$`J`$`. If no run permitted a deletion, the whole interval has at most `$`3M+2`$ rows.

For clarity, if a core cell has depth greater than $`D+t`$` from the boundary of the core, changing its `$`r`$` coordinate anywhere in its strip moves its column by at most `$`D`$`. Moving its row index and column together by up to `$`t`$` then stays inside the core. Its row index is consequently in `$`J`$` at distance at least `$`t`$` from both ends. This also handles empty or short full sections and strips near the extreme diagonals. Applying the replacements in every strip gives an optimizer that agrees *everywhere* on `$`[W,n-1-W]^2`$` with the reference pattern, for instance with `$`W=a+D+3M+10`$. The operation proves existence of a representative of the optimal length. It may send different placements to the same one.

## A finite word for the boundary

Fix $`W,c`$` and `$`n>2W+10`$`. Require the square core of side `$`m=n-2W`$ to follow the reference pattern exactly. Its occupied count is

$$
Q_c(m)=m^2-\sum_{t=0}^{2} b_t b_{(t+c)\bmod3},
\qquad b_t=\lfloor m/3\rfloor+\mathbf{1}_{t<m\bmod3}.
$$

Here residues are relative to the first row and column of the core. Thus $`Q_c(m)=2m^2/3+O(1)`$`, with the bounded term depending only on `$`m\bmod3,c`$.

We describe a finite automaton whose letters specify the chosen cells of the frame. Its length is exactly $`n`$`. At position `$`k=0,\ldots,n-1`$` read the diagonals `$`r=k`$` and `$`r=-k`$`, reading the zero diagonal only once. On each diagonal use the coordinate `$`u=\min(i,j)`$`, which ranges from zero to `$`n-1-k`$`. The frame comprises precisely the first and last `$`W`$` positions of this interval, or the entire interval if these ends overlap. The two descriptions are identified where they coincide. A letter therefore has at most `$`4W`$ occupancy bits.

Inside the core, each nonempty pair $`r=p,p+1`$` with `$`p\equiv c+1\pmod3`$` induces a single staircase. In order of increasing `$`i+j`$ its vertices have consecutive values, one cell at each value, including when the staircase is a singleton. This follows by alternating between the two differences and clipping at the square boundary. Replace each staircase by one vertex, keeping every edge to the frame as a separate incidence. Mark also which original core cells these edges meet, to test their degrees. Each staircase meets the core's outermost ring in only a bounded number of cells, since its row and column increase alternately. Internal core cells already have degree at most two. Connectedness and cycle rank are unchanged by contraction of disjoint trees. Consequently the nonempty contracted multigraph must be connected and acyclic, and all original degrees, including those at frame contacts, must be at most two.

Here are details making the finite scan independent of $`n`$`. Assign a staircase to layer `$`|p|`$`; an extreme singleton can use the adjacent layer outside the ordinary range, covered by a fixed final padding. Each staircase touches frame cells in layers differing from its own by at most two. Frame edges join consecutive unsigned layers. Apart from a bounded number of initial and terminal layers there are four separate frame intervals of exactly `$`W`$` cells per layer. On each positive or negative diagonal their local coordinates are `$`u=t`$` or `$`u=n-1-k-t`$` for `$`0\le t<W`$`. The neighbouring layers use these same formulas with `$`k`$` increased or decreased by one. The core contacts are obtained by allowing `$`t=W`$` and testing the four original grid neighbours. In a middle layer these tests use only the sign, the end of the interval, `$`t`$` and `$`k\bmod3`$`. The cutoff layers where signs or ends meet are determined by `$`\min(k,C),\min(n-1-k,C)`$` for fixed `$`C=2W+6`$`, and the residues of `$`k,n`$ modulo three. These tags form a regular language: for each terminal residue there are fixed end words and a periodic middle. They are uniquely determined by the word length.

A state stores the active vertices and their partial connectivity partition, original degrees at contacts, and whether a connected component has finished. Each new edge within an existing component would create a cycle, including a pair of parallel edges. On forgetting the last vertex of a component, forbid a second component from surviving or being created later. All tests involve a bounded number of recent layers. This gives an effective finite automaton. Give every letter the integer weight equal to its number of occupied frame cells.

## Extracting an eventual period

The pairs $`(n,v)`$ of word length and total weight of accepted words form an effective semilinear set. For example, turn the automaton into a regular expression and take its commutative image. Finite union, vector addition and generated submonoid preserve effective semilinearity. Presburger-definable sets admit effective intersection and projection. [Ginsburg and Spanier](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-p.pdf)

For $`s=0,\ldots,23`$` and for each residue of `$`n`$ modulo three impose

$$
v=B_n+s-Q_c(n-2W).
$$

On this residue the right side is affine in $`n`$`, since the quadratic terms cancel. Project onto `$`n`$` and take the union over `$`c`$`. A one-dimensional semilinear set is effectively eventually periodic. For all sufficiently large `$`n`$` at least one of these 24 tests succeeds, by the compression of an optimizer. Every success specifies an actual induced path. Hence the largest successful `$`s`$` is exactly `$`T_n-B_n`$. Taking a common period and onset proves the theorem. Direct finite enumeration covers the omitted prefix.

[All three square counts at fixed deficit](grid-snakes-square-counts.md)
