# The exact eventual maximum for even symmetric square-grid snakes

**English** · [简体中文](grid-snakes-even-symmetry-exact.zh-CN.md) · [Construction and corner-phase verifier](verify_even_symmetry_correction.py)

Let $`J_n`$ be the largest even number of cells in an induced grid path with a nonidentity lattice symmetry that fits in an $`n\times n`$ square. Symmetry refers to the shape, whose tight bounding box may be smaller than the square. Write $`T(h,w)`$ for the unrestricted rectangular maximum.

**Theorem.** For every $`n\ge182`$,

```math
3J_n=2n^2-6n+
\begin{cases}
42,&n\equiv0\pmod3,
\\ 40,&n\equiv1\pmod3,
\\ 34,&n\equiv2\pmod3 .
\end{cases}
\qquad (1)
```

The least eventual period of the residual is three, and $`J_{n+3}=J_n+4n`$. Formula (1) already holds for $`n\ge23`$ in both classes $`n\equiv0,1\pmod3`$. A uniform onset for all three classes is $`n\ge182`$. For every $`n\ge11`$, each maximizer for $`J_n`$ has tight box $`n\times(n-1)`$ up to transposition, and its sole nonidentity symmetry is a half-turn about the center of that box. In particular, $`J_{11},J_{12},J_{13},J_{14}`$ are $`70,86,100,114`$, respectively.

## Construction

Use rows $`0\le i\le n-2`$ and columns $`0\le j\le N=n-1`$. The rectangle's half-turn is $`\tau(i,j)=(n-2-i,N-j)`$. Start with the central staircase $`j-i=0,1`$, the positive-side staircases $`j-i=3a,3a+1`$ for $`1\le a\le\lfloor(n-2)/3\rfloor`$, and their half-turn images. Consecutive staircases have alternating top and right joins. This gives an initial length $`L_0`$ satisfying $`3L_0=2n^2-6n+10+2\mathbf{1}_{3\mid n}`$. [Initial construction and join coordinates](grid-snakes-even-symmetry.md)

At the north-west corner replace $`(0,2),(1,2),(2,2)`$ by

```math
(0,2),(0,1),(0,0),(1,0),(2,0),(2,1),(2,2).
```

The original central join had removed $`(0,0),(0,1),(1,1)`$. The half-turn images of the three cells trimmed from the right end of the first positive staircase are $`(2,0),(3,0),(3,1)`$. The two cells $`(1,0),(2,1)`$ lie on the empty difference line $`-1`$, whose one original joining cell is near the south-east corner. These vacancies and the edge of the board show that the detour keeps both old attachments and its internal vertices acquire precisely the two consecutive neighbors. Make its half-turn image at the south-east corner, gaining four cells at each corner.

At the north-east corner put $`(x,y)=(i,N-j)`$. The positive arm starts at $`(0,n-4)`$ in $`x+y\le n-4`$ and visits consecutive diagonal pairs. For $`n\equiv0,1\pmod3`$, replace its last two pairs by the previously verified triangular ends in $`x+y\le5,6`$, respectively. Their step words from $`(0,5),(0,6)`$ are $`\mathtt{URUULUURRDRRUR}`$ and $`\mathtt{UURRUULLUURRRDRRUR}`$, with $`R,D`$ increasing $`x,y`$. Transpose when the entrance is transposed. Each replacement gains one cell and the previous joining cell has only the entrance as a neighbor inside the triangle. Use the half-turn image at the south-west corner. For $`n\equiv2\pmod3`$ keep both triangular ends. The central-join edits lie within distance three of their corners and the end edits within distance six of theirs. They are therefore independent for $`n\ge15`$. The four boards $`11\le n\le14`$ are checked directly by the accompanying verifier. The resulting length is $`L_0+8+2\mathbf{1}_{n\not\equiv2\ (3)}`$, one third of the right side of (1). [Triangular ends and attachments](grid-snakes-improved-corners.md) · [Full coordinate verification](verify_even_symmetry_correction.py)

## Tight boxes and symmetries

An isometry fixing a noncollinear path acts faithfully on it, so a nonidentity symmetry reverses its order. For an even path the reversal exchanges checkerboard colors. A collinear path has at most $`n`$ cells. If the two box dimensions together fall at least two short of their respective square dimensions, the path fits in $`(n-1)\times(n-1)`$ or $`n\times(n-2)`$. The five-row bound $`3T(h,w)\le2hw-h-w+19`$ shows that three times these maxima is at most $`2n^2-6n+23`$ or $`2n^2-6n+21`$ when $`n\ge13`$. Both are below our construction. For $`n=11,12`$ the larger of the two maxima is $`64,77`$, respectively. [Five-row bound](grid-snakes-boundary.md) · [Niu, Tables 2–3](https://arxiv.org/html/2611.26640v1#S3.T2)

Both diagonal reflections and the half-turn of a full square preserve color, and quarter-turns have order four. In either a full square or a rectangle short by one layer, a color-exchanging axial reflection has its mirror between two consecutive columns or rows. Each occupied cell in one middle column is adjacent to its image, and reversing the path fixes just its middle edge setwise. These two columns therefore contain one cell each. After deleting them, either remaining arm has at most $`T(n,\lfloor n/2\rfloor-1)`$ cells. For $`n\ge24`$ the five-row bound gives $`3L\le2n^2-7n+46`$, below our construction. The exact narrow-strip formulas of Niu give the following bounds $`2+2T(n,\lfloor n/2\rfloor-1)`$ for the smaller boards. [Niu, Theorem 2 and Tables 1–3](https://arxiv.org/html/2611.26640v1#S1.SS2)

| $`n`$ | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Axial upper bound | 62 | 82 | 88 | 112 | 120 | 146 | 154 | 184 | 194 | 230 | 240 | 280 | 292 |
| Half-turn construction | 70 | 86 | 100 | 114 | 134 | 152 | 170 | 194 | 216 | 238 | 266 | 292 | 318 |

Only the half-turn of the tight $`(n-1)\times n`$ rectangle remains. For $`n=11,12,13,14`$, the rectangular maxima are $`71,86,100,115`$. The largest even integer below or equal to each maximum agrees with our construction. [De Wouters d’Oplinter, Table 6.2](https://depot-e.uqtr.ca/id/eprint/7700/1/031015002.pdf#page=158)

## Matching the four corner phases

Set $`h=n-1,\ w=n`$ and $`Q=3J_n-2hw+2h+2w`$. The residual in (1) is $`Q+2`$. The eight-row, three-step corner certificate gives $`Q\le42`$ whenever $`h,w\ge22`$. Our construction gives $`Q\ge32`$. Since $`3J_n-2n^2+6n\equiv-2n^2\pmod6`$, the candidates for $`n\ge23`$ on the three classes are already $`42,\ 40,\ \{34,40\}`$. [Eight-row corner verifier](verify_square_corner_calibration.cs)

It suffices to exclude the higher candidate in the class $`n\equiv2\pmod3`$, for which $`Q=38`$. The following argument applies to any rectangular snake with $`Q\ge38`$. Let $`E`$ count empty-empty edges and unit edges from an empty cell out of the board. Edge counting gives $`E=3(h+w)-Q-1`$. If $`E_*`$ is the actual number of edges charged by the three-step corner certificate, its proof gives $`E_*\ge3(h+w)-43`$. Put $`\Delta=42-Q`$, so $`U=E-E_*\le\Delta\le4`$. The uncharged edges include all empty-empty edges wholly inside the rectangle with the outer eight layers removed, and all empty-empty seam edges from depth seven to depth eight on the central parts of the sides. Mark the endpoints of uncharged empty-empty edges and both path ends, at most $`2U+2\le10`$ cells in total.

For centers at depth at least ten, use $`3\times3`$ windows extended one cell on each side. Every window in a center column whose horizontal coordinate differs from every mark's by more than two obeys the triple rule. Consecutive windows overlap in two rows or columns, which determine the whole template. The same holds for center rows, so all the good whole rows and columns agree on a single template. At most $`5(2U+2)`$ coordinates are excluded in either direction. To compare this template with its half-turn image one may take an interior column good in both configurations, excluding at most twice that many coordinates, and compare on at least three rows. After reflecting the rectangle take the vacancies to satisfy $`j-i\equiv c\pmod3`$. The half-turn sends $`j-i`$ to $`1-(j-i)`$, so the common template has $`c\equiv1-c\pmod3`$, namely **$`c=2`$**. [Triple rule and common template](grid-snakes-second-term.md)

On a clockwise side, take $`t`$ at least fourteen cells from both ends and at projected distance greater than six from every mark. The template on depths nine and ten then propagates out to depth seven and, wherever the depth-seven cell is occupied, to its depth-six neighbor. This holds simultaneously in slices $`t-1,t`$. An occupied cell has degree two and the three known neighbors determine the fourth. For a vacant cell the next edge, if empty-empty, would have been marked. If depth seven is vacant only that cell needs checking. These are exactly the two-slice tests used by the phase-sensitive side potentials. [Two-slice criterion and critical-state certificate](grid-snakes-phase-anchor-audit.md)

To obtain a recurrent state at such a cut, assign the first and last three steps of each central side to their adjacent corners. Let $`S`$ sum the remaining integer slacks $`s=2g-3+7\delta'+p_7(\mathrm{in})-p_7(\mathrm{out})\ge0`$. Each compensated corner price plus seven times its deficit is at least 30, and the total charged deficit is at most two. Retaining the uncharged energy and the middle slacks in the sum gives

```math
2E+14\ge3[2(h+w)-64]+120+2U+S,\qquad 2U+S\le2\Delta .
```

After deleting the two cyclic components from the tight regular graph, its longest directed path has seven edges, so eight consecutive regular tight edges meet a recurrent state. Along a side of length $`m`$ there are $`\lfloor(m-29)/8\rfloor`$ consecutive eight-edge blocks starting from position fourteen, with only endpoint states shared between adjacent blocks. The projections of the two ends of each uncharged edge differ by at most one, so their combined radius-six neighborhoods meet at most three blocks. The two path ends affect at most six additional blocks and cover the positive-deficit steps. At most $`S`$ other blocks contain a positive slack. Altogether $`S+3U+6\le3\Delta+6`$ blocks can be spoiled. For $`\Delta\le4`$ this is at most 18, whereas $`m\ge181`$ gives at least 19 blocks. Every side therefore has the required cut for $`n\ge182`$. We will also use the case $`\Delta\le1`$, when the ten blocks for $`m\ge109`$ exceed the maximum of nine spoiled blocks. [Tight-side certificate and block count](grid-snakes-phase-anchor-audit.md) · [Tight graph verifier](verify_square_phase_anchor.py)

Take corner coordinates with $`x`$ pointing clockwise away from the corner and $`y`$ pointing into the board. For a template with empty line $`y\equiv\sigma x+c_0\pmod3`$, the certified compensated corner costs, including seven times the local degree deficit, are

```math
(H_{+,0},H_{+,1},H_{+,2})=(34,31,31),\qquad
(H_{-,0},H_{-,1},H_{-,2})=(30,32,34).
```

Summing the four corners and the $`2(h+w)-64`$ central steps, with total degree deficit at most two, yields

```math
2E\ge3[2(h+w)-64]+\sum H-14,\qquad Q\le102-\tfrac12\sum H .
```

At the north-west corner $`x=j,\ y=i`$, so the global vacancy phase $`j-i\equiv2`$ gives $`(\sigma,c_0)=(+,1)`$. At the north-east corner $`x=i,\ y=n-1-j`$, giving $`y\equiv-x+n\pmod3`$. The south-east and south-west local phases are their respective half-turn images. The three cases follow.

| $`n\bmod3`$ | $`\sum H`$ | Upper bound on $`Q+2`$ | Rounded modulo six |
|---:|---:|---:|---:|
| 0 | 122 | 43 | 42 |
| 1 | 126 | 41 | 40 |
| 2 | 130 | 39 | 34 |

All three upper bounds meet the construction. The three different residuals force least eventual period three, and replacing $`n`$ by $`n+3`$ gives the stated recurrence. [Phase-sensitive corner table and energy bound](grid-snakes-square-explicit-phase.md) · [Independent coordinate check of the corner phases](verify_even_symmetry_correction.py)

## Two exact families of unrestricted rectangular maxima

The same argument determines the unrestricted rectangular maximum in two residue classes.

```math
T(n-1,n)=J_n\quad
\begin{cases}n\ge23,&n\equiv0\pmod3,\\n\ge110,&n\equiv1\pmod3.\end{cases}
```

Let $`C_n`$ denote the explicit constructed length, one third of the right side of (1). In the third class $`C_n+1\le T(n-1,n)\le C_n+2`$ for $`n\ge110`$. In the first class the unconditional bound $`Q\le42`$ rounds to $`Q\le40`$, attained by the half-turn construction. In the other two classes a violation of $`Q\le38`$ would require $`Q\ge41`$ by congruence. Hence $`\Delta\le1`$ and a shorter side of at least 109 gives a phase-sensitive cut on every side. Write the north-west phase as $`(+,c)`$, allowing the three offsets. The north-east, south-east and south-west phases are $`(-,n-1+c),(+,-1-c),(-,n-2-c)`$, with offsets modulo three. For $`c=0,1,2`$ the four-corner sums in the three size classes are $`(131,122,131),(129,126,129),(127,130,127)`$. Since $`Q\le102-\sum H/2`$ and $`Q\equiv-2(n-1)n+2(n-1)+2n\pmod3`$, the upper bounds over all phases are $`40,38,38`$. This excludes the putative violation. The half-turn construction has $`Q=40,38,32`$, respectively.

In the third class write $`n=3q+2`$. Place two triangular arms $`D_{n-2}`$ and $`D_{n-3}`$ in the two strict half-boards by $`(x,y)\mapsto(x,n-1-y)`$ and $`(x,y)\mapsto(n-2-y,x)`$. Join them at $`(0,0)`$. Their original lengths are $`3q^2+2q+2`$ and $`3q^2+2`$, and each triangular end gains one cell. At the south-east corner use inward coordinates $`(u,v)=(n-2-i,n-1-j)`$. The old four-by-four occupancy rows are `....`, `....`, `###.`, `#.##`, with `#` occupied. They follow by reading the first two bands of both arms and their joins. All farther bands have $`|j-i|\ge7`$ and miss this corner. Replace $`(2,0),(2,1),(2,2)`$ by $`(2,0),(1,0),(0,0),(0,1),(0,2),(1,2),(2,2)`$. The rows show that both external attachments survive and there are no other contacts. The edited corners are disjoint with no adjacent changes when $`n\ge15`$. The detour gains four, giving a total length $`6q^2+2q+11=C_n+1`$. [Unrestricted construction verifier](verify_even_symmetry_correction.py)
