# An exact square residue and the least period of six

**English** · [简体中文](grid-snakes-residue-four.zh-CN.md) · [Integer verifier](verify_square_four_mod_six.py)

Let $`T_n`$ be the greatest number of selected cells inducing a path in the $`n\times n`$ grid. For every $`n=16+6k`$, $`k\ge0`$, there is such a path with

```math
L=\frac{2n^2-4n+38}{3}
```

cells. The phase-sensitive upper bound matches it for every $`n\equiv4\pmod6`$ with $`n\ge109`$, starting at $`n=112`$. At each such side length $`T_n`$ equals the displayed value and the symmetric longest-shape count is zero. The bounded correction $`3T_n-2n^2+4n`$ has least eventual period **six**. [Phase-sensitive upper bound](grid-snakes-phase-anchor-audit.md) · [Symmetry of even squares](grid-snakes-strip-counts.md)

## The construction

The starting $`16\times16`$ placement of 162 cells appeared in a September 2022 forum post under the name KeyTo9_Fans. OEIS credits the 16th and 17th maximum lengths to Yi Yang. Its endpoints in row-column coordinates starting at zero are $`(0,7),(0,10)`$. Within rows and columns $`4,\ldots,11`$ its vacant cells satisfy $`j-i\equiv0\pmod3`$. The accompanying verifier gives the sixteen rows as binary masks written with occupied and vacant symbols. [Yang's unrestricted-endpoint placement, post 93024](https://bbs.emath.ac.cn/forum.php?extra=&mobile=no&mod=viewthread&page=3&tid=18542#pid93024) · [OEIS A331968](https://oeis.org/A331968)

Index the new board by $`0,\ldots,N=n-1`$. In the following instructions the indices of the seed and block boundaries start at zero.

1. Immediately before row 4 insert $`k`$ copies of the six seed rows $`4,5,\ldots,9`$, with all sixteen seed columns. This produces an $`n\times16`$ array.
2. Immediately before column 4 insert $`6k`$ columns. For each group of six inserted columns, read from left to right. At the top use five-bit masks $`(5,29,17,15,24,23)`$, with bit zero in the top row. At the bottom use $`(27,13,23,24,12,22)`$, with bit zero in the bottom row. In the intervening rows of these columns occupy precisely $`j-i\not\equiv0\pmod3`$, using the final board coordinates. Retain all cells outside the inserted columns.

The inserted six-row block has $`11+11+9+10+10+9=60`$ occupied cells. Each six-column block adds 18 in its upper five rows and 18 in its lower five rows, plus four per remaining row. Thus

```math
L=162+60k+k(4n-4)=162+120k+24k^2.
```

This is the required length.

## Contracting the core

The core of depth at least five, including its boundary, is the pure template $`j-i\not\equiv0\pmod3`$. This holds by definition in the inserted columns. Elsewhere, for $`k\ge1`$, a core cell comes from seed row and column between 4 and 10 after removing multiples of six from its coordinates. The known seed pattern therefore applies. For $`k=0`$ the same assertion follows directly from the seed.

Retain all occupied cells of depth at most $`h=5`$. In the core, cells of positive differences $`a,a+1`$ form a single staircase whenever $`a\equiv1\pmod3`$. On such a staircase the last retained cell on its top boundary is $`(h,h+a+1)`$. Its partner on the right boundary is $`(N-h-a-1,N-h)`$. If $`N-(a+1)-2h\ge1`$, the monotone run between them contains only unretained cells and can be contracted to an edge. This accounts for every removed cell. If the inequality fails, the core section meets no unretained cell. Transposition gives the negative-difference staircases. Contraction subdivides neither branch nor cycle and preserves the degrees of the retained endpoints. The exact uncontracted induced graph is a subdivision of the resulting graph.

Read this graph in layers $`p=|j-i|`$. Label a retained vertex by $`(\mathrm{sgn}(j-i),\mathrm{sgn}(i+j-N),s)`$, where $`s`$ is its depth and zero has sign zero. These three quantities and $`p`$ determine the cell. Indeed $`|i+j-N|=N-p-2s`$. Ordinary grid edges join consecutive layers. The two possible contracted edges in a layer occur precisely at $`p\equiv2\pmod3`$ and $`N-p-2h\ge1`$. For each nonzero first sign they join the slots at depth $`h`$ with second signs $`-1,+1`$.

The description of a layer consists of its occupied slots, its ordinary edges going to the preceding layer, and its contracted edges. For $`n=52+6t`$ the full sequence has the form

```math
U W^t V,\qquad |U|=28,\quad |W|=6,\quad |V|=24.
```

Here $`U`$ is formed by layers $`0,\ldots,27`$ at $`n=52`$, $`V`$ by the last 24 layers of that same board, and $`W`$ by layers $`28,\ldots,33`$ at $`n=58`$.

To check this decomposition for arbitrary $`t`$, the four possible positions at fixed $`p,s`$ are $`(s,p+s),(p+s,s),(N-s-p,N-s),(N-s,N-s-p)`$, with coincident positions identified. The construction tests fixed distances from the near or far sides, and uses residues modulo six between those cutoffs. For the first 28 layers, $`p+s\le32`$ and $`N\ge51`$. Such a tangential coordinate can never enter the opposite eleven-cell end segment. For the final 24 layers, $`N-p\le23`$; including the preceding layer uses only distances at most 24 from the same end. The same constant-distance tests are preserved under $`n\mapsto n+6`$ there. In the intervening layers $`p\ge28,\ N-p\ge24`$, and both tangential coordinates stay at least 19 cells away from the opposite ends. Their masks depend only on the layer modulo six. Existence and ordinary adjacency of slots have the same invariance by the four coordinate formulas. This proves the claimed word identity for every $`t`$.

## Verifying a single path for every size

For each processed prefix record the connectivity partition of its last layer, the current degree of each live cell, the number of components already disjoint from the last layer and the number of degree-one cells already left behind. On adding a layer, join exactly the specified edges. Every retiring cell must have final degree one or two. The empty final layer makes every cell retire. One finished component and two degree-one cells certify a path.

The following data give a finite certificate for all repetitions of $`W`$. Immediately after $`U`$ the five surviving slots, in order, are

```math
a=(-,-,0),\quad b=(-,+,0),\quad c=(+,-,0),\quad d=(+,-,2),\quad e=(+,+,0).
```

Their partition is $`\{a,c,d\},\{b,e\}`$, their degrees are $`(1,1,1,2,1)`$, and neither a component nor an endpoint has retired. Reading one $`W`$ gives exactly the same complete state. Its six layers have the following sizes.

| | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Occupied slots |18|21|6|18|20|5|
| Ordinary edges to the preceding layer |4|32|6|6|30|6|
| Contracted edges within the layer |0|2|0|0|2|0|

Reading $`V`$ and an empty layer from this state ends with one component and two endpoints. Thus all words $`UW^tV`$ are paths by induction. These finite checks enumerate the fixed masks from the seed and the two rows of six integer masks above. The square boards $`n=16,22,28,34,40,46`$ are checked directly through their full grid adjacency. As an additional verification the program also traverses all cells for the progression up to $`n=112`$. [Reproducible finite certificate](verify_square_four_mod_six.py)

For $`n\equiv4\pmod6`$ and $`n\ge109`$, an upper-bound violation would require $`3T_n-2n^2+4n\ge41`$. The independent phase-anchor certificate rules this out. The constructed value attains it. In the exact formula $`L=162+120k+24k^2`$ the length is even. On an even square the earlier symmetry theorem permits only diagonal reflection for a longest shape, and such a reflection preserves checkerboard colour and cannot reverse an even-length path. The symmetric longest-shape count therefore vanishes on this progression.

## The least period of the square correction

Write $`Q_n=3T_n-2n^2+4n`$. The established six-step recurrence gives $`Q_{n+6}=Q_n`$ for sufficiently large $`n`$. The least eventual period therefore divides six. The phase bound gives $`Q_n=35`$ for $`n\equiv1\pmod6`$, $`n\ge181`$, whereas the construction and matching upper bound give $`Q_n=38`$ for $`n\equiv4\pmod6`$, $`n\ge109`$. These two classes exclude period three. On $`n\equiv3\pmod6`$ the only possible values are $`36,39`$, each different from $`35`$ on the odd class $`n\equiv1\pmod6`$. This excludes period two and hence period one. Thus the least eventual period of $`Q_n`$ is exactly six. [Six-step recurrence](grid-snakes-six-step.md) · [Explicit residue bounds](grid-snakes-square-explicit-phase.md)

The same least period holds for $`T_n-B_n`$, where $`3B_n=2n^2-4n+15+2\mathbf{1}_{n\equiv1\pmod3}`$. Its values on residues $`1,4\pmod6`$ are respectively $`6,7`$, and the possible values on residue $`3\pmod6`$ are $`7,8`$. The same comparisons exclude both proper candidate periods.
