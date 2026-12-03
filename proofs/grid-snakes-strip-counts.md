# Longest grid snakes on squares and strips

**English** · [简体中文](grid-snakes-strip-counts.zh-CN.md)

A snake is a nonempty set of cells whose full edge-adjacency graph is a path. Its length is its number of cells. Write $`T(h,w)`$ for the greatest length on an $`h\times w`$ board. A placement records the cell set on that board. A shape identifies placements under lattice translations, rotations and reflections. A symmetric shape admits a nonidentity lattice isometry.

Every longest snake meets all four sides of its board. On an even square, a longest snake can have only a diagonal reflection as a nonidentity symmetry, and then its length is odd. These conclusions hold at every scale. We also derive the symmetry counts for the known three-row classification and give rational generating functions for three counts at any fixed height and fixed deficit. The exact maximum and the two shape counts for arbitrary square boards remain open. The verified $`11\times11`$ and $`12\times12`$ counts have a separate proof. [Square counts](https://github.com/puzi12138/math-research/blob/main/proofs/grid-snakes.md)

## 1. Inserting a column and the cost of missing a side

**Cut lemma.** In the tight bounding box of a snake, choose any cut between successive columns. Its crossing edges occur in a nonempty set of rows. Two consecutive rows cannot both cross, since the four cells would form a cycle. Insert a column at the cut and occupy precisely those rows. Each inserted cell has exactly its two intended horizontal neighbours. All other old adjacencies survive except the crossing edges themselves. The new induced graph subdivides each crossing edge once. Thus the length increases by exactly the number of crossings. For a one-column snake, a single new cell beside an endpoint extends the path. Transposition gives the corresponding row operation.

Consequently $`T(h,w+1)>T(h,w)`$ and $`T(h+1,w)>T(h,w)`$ for all positive dimensions. Indeed, apply the operation in the actual box of an optimizer and embed it in the larger board. More generally, let $`t\times m`$ be the tight box in the board orientation and $`d=T(h,w)-L`$ the deficit of a snake of length $`L`$. Extend its box one row or column at a time. Each extension gains at least one cell, so

$$
(h-t)+(w-m)\le d.
$$

In particular all longest snakes span both dimensions. Congruence on a square board is therefore exactly the action of its eight symmetries on longest placements. This also identifies the maximum over contained snakes with the maximum over snakes required to meet all four sides in Blondin Massé and Goupil's definition. [Definitions and small-height maxima](https://arxiv.org/html/2606.13155v1#S3)

**Square stability.** Put $`T_n=T(n,n)`$ and $`k=(n-t)+(n-m)`$. For $`n\ge3`$,

$$
(n-2+2k)d\ \ge\ k(2T_n-n^2).
$$

To see this, a row of width $`u`$ containing $`s`$ occupied cells has at most $`u-s+1`$ occupied runs. It has at least $`2s-u-1`$ horizontal edges. Thus a snake of length $`L'`$ in a $`v\times u`$ box has at least $`2L'-v(u+1)`$ horizontal edges. If $`2L\le n^2`$, the claimed inequality follows from $`(n-2)d\ge k(2L-n^2)`$. Otherwise neither dimension can equal one. At each width extension $`u\le n-1`$, $`v\le n`$, and $`L'\ge L`$. There are at most $`n-2`$ cuts, so some cut gains at least $`(2L-n^2)/(n-2)`$ cells. The same estimate holds at every height extension. After $`k`$ extensions the total gain is at most $`d`$. Substitution of $`L=T_n-d`$ proves the assertion.

Let $`\Delta_n=T_n-T(n,n-1)`$. A longest snake on the narrower board has $`k=1`$ in the square, hence

$$
\Delta_n\ \ge\ \left\lceil\frac{2T_n-n^2}{n}\right\rceil.
$$

Beluhov's Proposition 8.1 gives $`T_n=2n^2/3+O(n)`$ for edge adjacency (his length counts edges, a difference of one). Hence $`\Delta_n\ge n/3-O(1)`$. For each $`0<\varepsilon<1/3`$, all snakes with $`d\le(1/3-\varepsilon)n`$ meet all four sides for all sufficiently large $`n`$. More generally, for each fixed positive integer $`r`$, a snake missing at least $`r`$ rows and columns in total has deficit at least $`rn/3-O_r(1)`$. This follows by monotonicity of $`k/(n-2+2k)`$ when $`2T_n-n^2>0`$. [Beluhov, Proposition 8.1](https://ecajournal.haifa.ac.il/Volume2023/ECA2023_S2A16.pdf#page=21)

**Symmetry on even squares.** For even $`n\ge4`$, there exists a snake of length at least $`\lfloor(n+1)^2/2\rfloor-1=n^2/2+n-1`$ by Theorem 1 of Blondin Massé, Goupil and Lapointe. The preceding inequality gives $`\Delta_n\ge2`$. [Construction and theorem](https://lapointemelodie.github.io/gascom2014.pdf#page=2)

A longest snake spans the square and is noncollinear for $`n\ge2`$ (an L along two sides already has $`2n-1`$ cells). An isometry that fixes it pointwise is the identity. Hence a nonidentity stabilizer element reverses the path, and there is at most one such element. A quarter-turn is excluded by squaring. A half-turn of an even square has neither a fixed cell nor a pair of adjacent cells that it interchanges, whereas path reversal fixes the middle cell or interchanges the two cells of the middle edge.

For a vertical reflection of an even square there are no fixed cells. The reflection would exchange the endpoints of the middle edge. Every selected cell in a central column has a selected reflected neighbour across the seam. Each such pair gives an invariant edge, and a path reversal has exactly one. Both central columns therefore contain only this pair, in the same row. Delete one central column and slide the board together. Its surviving central cell acquires exactly the former outer neighbour of the deleted cell, if present. All other adjacencies are preserved. This contracts one edge and produces a snake of length $`L-1`$ on the narrower board. Thus $`L\le T(n,n-1)+1<T_n`$. Horizontal reflection is excluded by transposition. For $`n=2`$ the longest snakes are the four three-cell L placements. Finally a diagonal reflection preserves checkerboard color and cannot exchange adjacent cells. Its invariant path must have odd length. In particular **every even-length longest snake on an even square is asymmetric**. For all sufficiently large even squares, the same exclusions hold for $`d\le(1/3-\varepsilon)n`$, since these snakes span the board and $`d<\Delta_n-1`$.

## 2. Equality on three rows

Jérôme de Wouters d’Oplinter established the maximum, all equality configurations and their placement count in Proposition 6.3.1 and Figure 6.12 of his 2015 thesis. We give an independent column proof and derive the congruence and symmetry counts from it. [Thesis, printed pp. 141–142](https://depot-e.uqtr.ca/id/eprint/7700/1/031015002.pdf#page=154)

**Classification.** For every $`n\ge6`$, $`T(3,n)=2n+2`$. There are $`2(n-5)`$ longest placements and $`\lfloor(n-4)/2\rfloor`$ shapes. Exactly one shape has a nonidentity symmetry when $`n`$ is even, namely a half-turn. When $`n`$ is odd every shape is asymmetric.

Encode a column by the sum of the labels $`1,2,4`$ on its occupied top, middle and bottom cells. The complete list of extremal words is

```math
7\,5^a\,3\,6\,5^b\,7
\quad\text{or}\quad
7\,5^a\,6\,3\,5^b\,7,
\qquad a,b\ge1,\quad a+b=n-4.
```

In the $`m`$ occupied columns let $`f`$ be the number of full columns and $`s`$ the number of singletons. The length is $`2m+f-s`$. An internal full column cannot have a horizontal neighbour at its middle cell. Its top and bottom cells can each have at most one horizontal neighbour, and connectivity requires crossings on each side. Its two neighbours are therefore singleton columns on opposite rows. For a nonempty set $`I`$ of internal full-column indices, the shifted sets $`I-1`$ and $`I+1`$ are distinct and have the same size. Their union contains at least $`|I|+1`$ singleton indices. Then $`f-s\le1`$. If $`I`$ is empty, $`f-s\le2`$. Equality at length $`2n+2`$ forces $`m=n`$, both end columns full and every interior column of size two. The two columns next to full ends are $`5`$.

The other two-cell patterns are $`3`$ and $`6`$. Identical consecutive patterns of either type give a cycle. Three alternating patterns give the central middle cell degree three. A single $`3`$ flanked by $`5`$'s gives its top cell degree three, and a single $`6`$ gives the reflected obstruction. Hence the non-$`5`$ interior columns form $`r`$ runs, each $`36`$ or $`63`$. The vertical edge count is $`4+2r`$. Of the $`n-1`$ gaps, three distinct gaps per run have one horizontal edge each, and the others have two. The total number of edges is $`2n+2-r`$, forcing $`r=1`$. Conversely, for the $`36`$ word start at the right end of the left bottom segment, go around the left full column and along the top segment, cross via the two middle cells, then go around the right full column to the end of the right top segment. These are all induced edges. Reflection gives the $`63`$ word.

The ordered pairs $`(a,b)`$ and two switch orientations give the placement count. Top-bottom reflection interchanges the switch orientations. Left-right reflection also interchanges $`a,b`$. The half-turn simply interchanges $`a,b`$. Thus a shape is specified by the unordered pair, and only $`a=b`$ gives a symmetry. The maximum and an attaining family were given by Blondin Massé and Goupil. Earlier finite placement data appear in Tables 1–2 of Blondin Massé, Goupil and Lapointe and in Howroyd's rectangular array. [Height-three maximum](https://arxiv.org/html/2606.13155v1#S5) · [Finite tables](https://lapointemelodie.github.io/gascom2014.pdf#page=9) · [OEIS A360916](https://oeis.org/A360916)

| Width | Maximum | Placements | Shapes | Symmetric shapes |
|---:|---:|---:|---:|---:|
| 1 | 3 | 1 | 1 | 1 |
| 2 | 5 | 2 | 1 | 1 |
| 3 | 7 | 8 | 2 | 2 |
| 4 | 9 | 14 | 4 | 1 |
| 5 | 11 | 18 | 6 | 3 |

The small table can be reproduced by growing a path from each cell. A new cell must be adjacent to the last cell and to no other selected cell. Every ordered path occurs by its prefixes. Deduplicate the longest cell sets, normalize the eight transformed copies of each by subtracting both coordinate minima and take the least copy in lexicographic order. Fewer than eight distinct copies indicate a nonidentity symmetry.

## 3. Counting at fixed height and fixed deficit

**Theorem.** Fix integers $`h\ge1`$ and $`d\ge0`$. For width $`n\ge1`$ take all snakes of exactly $`T(h,n)-d`$ cells, with zero counts if that number is nonpositive. The ordinary generating functions in $`n`$ for placements, shapes, and symmetric shapes are all effectively constructible rational functions. There is a computable rational slope $`\lambda>0`$ and explicit integers $`P,K`$ depending only on $`h`$ such that

$$
T(h,n+P)=T(h,n)+P\lambda\qquad(n\ge K).
$$

### The column automaton and nonnegative costs

Read one column mask at a time. Store the partial degrees of occupied cells in the last column and their partition into connected components in the processed prefix. Add every new vertical and crossing edge. Reject a cycle or a degree above two. If a component leaves the frontier, reject unless it is the only component of the entire processed graph, including the new column. In the latter case enter a finished state admitting only empty columns. A separate initial state allows empty leading columns. Accept a finished path or a single component at the final frontier. This deterministic partial automaton accepts exactly the placements, including singletons, since it enforces connectivity, acyclicity and degree at most two. Each cell set gives one word. Compare earlier column methods for extremal values. [Niu, transfer system](https://arxiv.org/html/2611.26640v1#S2)

Retain states reachable from the start and able to reach acceptance. On each edge put weight $`w(e)`$ equal to the size of its new column. Let $`\lambda=p/q`$ in lowest terms be the largest mean weight of a directed cycle. Enumerating simple cycles suffices. A repeatable horizontal row ensures $`\lambda\ge1`$. All cycles have nonnegative cost for the edge costs $`p-qw(e)`$. The shortest cost $`D(v)`$ from the start is attained on a simple path, with $`D(\mathrm{start})=0`$. For $`e:u\to v`$ set

$$
c(e)=p-qw(e)+D(u)-D(v)\ge0.
$$

These are integers. An accepting walk of length $`n`$, weight $`W`$ and final state $`f`$ has total new cost $`pn-qW-D(f)`$. Let $`\beta(n)=pn-qT(h,n)`$.

If a mask occupies $`s`$ rows, its vertical adjacencies are known. One bit per selected row gives its left neighbour and determines its partial degree. Its component partition is noncrossing in frontier order: two disjoint connected subgraphs in the processed rectangle cannot join alternating pairs of boundary points. The number of noncrossing partitions is the Catalan number $`C_s\le4^s`$. Thus at most $`V=2+9^h`$ states suffice, since $`\sum_s\binom hs2^s4^s=9^h`$. A maximizing simple cycle gives $`q\le V`$ and $`p\le hV`$. Original edge costs have absolute value at most $`hV`$, so $`|D(v)|\le hV^2`$.

Take simple entry and exit paths to and from a vertex of a maximizing cycle. For every length at least their combined length, traverse that cycle as often as possible and supply fewer than $`V`$ remaining steps by leading empty columns. The original cost is at most $`3hV^2`$. Shorter positive lengths satisfy the same bound since $`pn\le2hV^2`$. Hence every optimal accepting walk has total new cost at most $`4hV^2`$ and every prefix does too. Keep a running counter up to this bound, discarding higher costs. Set

$$
K=V(4hV^2+1),\qquad P=\mathrm{lcm}(1,2,\ldots,V)
$$

The enlarged graph has at most $`K`$ states. We use $`P`$ as a common period.

For $`n\ge K`$, an optimal walk contains a simple cycle in the enlarged graph. On that cycle the counter is constant, so the projected cycle has zero cost and length $`\ell\le V`$. Inserting $`P/\ell`$ copies gives $`\beta(n+P)\le\beta(n)`$. For the reverse inequality take an optimal walk at $`n+P`$ and a base vertex $`v`$ of such a cycle. Split the walk at an occurrence of $`v`$. In each piece delete intervals between repeated pairs (original state, length residue modulo $`\ell`$) until none repeat. The two pieces still meet at $`v`$, have no greater new cost, and retain their length residues. Their total length $`B`$ is at most $`2V\ell-2\le K\le n`$. Since $`B\equiv n\bmod\ell`$, insert $`(n-B)/\ell`$ copies of the zero-cost cycle at $`v`$. This constructs an accepting walk of length $`n`$ at the same final state with no greater cost. Thus $`\beta(n)=\beta(n+P)`$ and $`P\lambda`$ is an integer. The bounds are sufficient, without any claim of minimality. Niu gives much smaller certified periods and onsets separately for each height through twelve. [Niu, Theorem 2 and §8](https://arxiv.org/html/2611.26640v1#S8) · [General max-plus background](https://doi.org/10.1016/S0024-3795(00)00013-6)

The values of $`\beta`$ on the finite prefix and one full period are computable by ordinary dynamic programming. For any candidate $`j`$ there, the lengths with $`\beta(n)=j`$ form an effective unary regular language. Intersect its length condition with the condition $`pn-qW=j+qd`$. For this second test accumulate the nonnegative cost up to $`j+qd-\min_f D(f)`$ and require the final counter to equal $`j+qd-D(f)`$. The finite union over $`j`$ recognizes the desired placements. If $`M`$ sums the letter transition matrices of a deterministic automaton for this language, the count at length $`n`$ is $`\alpha M^n\omega`$ for its initial row and accepting column. The generating function is rational by the geometric matrix series.

### Translation and symmetry in the actual box

Write $`t\times m`$ for the tight box, with $`j=n-m`$. Section 1 gives $`0\le j\le d`$ and $`1\le t\le h`$. When $`n>h^2+d`$, the snake has at least $`n-d>h^2`$ cells, so $`m>h\ge t`$. Every admissible orientation now has its long axis horizontal. For each $`t,j`$, normalize a pattern to the top left of its box. Require the two end columns to be nonempty and both extreme rows to occur. Embed its column letters into the top $`t`$ rows of the strip and test the placement automaton after appending exactly $`j`$ empty columns. These finite-state tests define a regular language of box words. Each translation-normalized pattern has a unique $`t,j`$ at each board width.

Within a nonsquare box the remaining transformations are top-bottom reflection $`H`$, left-right reflection $`V_0`$, and their product. Let $`A`$ count the words of a given length, $`S`$ sum the three fixed-word counts, and $`C`$ count words fixed by the whole four-element group. The shape count is $`(A+S)/4`$ by Burnside's lemma. The union of the three fixed sets has size $`S-2C`$ because each pair intersects in the whole-group fixed set. On this union the three fixed counts still sum to $`S`$. Its orbit count, the number of symmetric shapes, is $`(S-C)/2`$. This also counts a line fixed pointwise by reflection.

For $`H`$ retain only individually fixed column letters. For either transformation reversing the column order, fixed words satisfy $`x=\tau(\mathrm{rev}x)`$, where $`\tau`$ is the identity or top-bottom reflection on letters. Write $`M_a`$ for the transition matrix of $`a`$. Start with $`B=I`$ for an even center and $`B=\sum_{\tau(a)=a}M_a`$ for an odd center. Wrap one pair at a time by

$$
B\ \longmapsto\ \sum_a M_a B M_{\tau(a)}.
$$

Every such word has a unique outer pair and center decomposition. Multiplying by the initial and accepting vectors selects exactly the admissible words. The operator is linear on a finite-dimensional matrix space, so each parity subsequence has a rational generating function, with each wrapping contributing $`z^2`$ and an odd center contributing $`z`$. Restrict to $`H`$-fixed letters in the ordinary palindrome count to obtain $`C`$. Sum the finitely many box contributions with factors $`z^j`$. For $`n\le h^2+d`$ directly normalize all eight transformed copies as in Section 2 and replace the corresponding finite prefix. This proves all three rationality assertions.

The known fixed-height length formulas, finite placement tables and the square density estimate answer different questions. None provides the three square-board sequences at arbitrary side length. The classifications and counting arguments above carry no literature-priority claim.

[Local structure and counting bounds on growing squares](grid-snakes-local-structure.md)
