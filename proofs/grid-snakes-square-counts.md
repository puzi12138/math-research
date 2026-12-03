# Eventual periodicity and rational counting functions for square-grid snakes

**English** · [简体中文](grid-snakes-square-counts.zh-CN.md)

A snake is a nonempty set of cells whose induced edge-adjacency graph is a path. Let $`T_n`$ be the largest number of cells in a snake on an $`n\times n`$ board. A placement records its cell set on the board. A shape identifies placements under lattice translations, rotations and reflections. A symmetric shape admits a nonidentity lattice isometry.

**Theorem.** There is an integer $`P\ge1`$, divisible by three, and there are integers $`r_0,\ldots,r_{P-1}`$ with $`15\le r_j\le86`$ such that, for every sufficiently large $`n`$,

$$
3T_n=2n^2-4n+r_{n\bmod P}.
$$

For every fixed nonnegative integer $`D`$, let $`M_D(n),F_D(n),S_D(n)`$ count the placements, shapes, and symmetric shapes respectively of length exactly $`T_n-D`$. Each of their three ordinary generating functions in the side length $`n`$ is rational over $`\mathbb Q`$. In particular, for each fixed $`D`$, the set of side lengths admitting a symmetric shape of this length is eventually periodic. The theorem gives effective finite descriptions in principle. The residues of the length correction, the smallest period, and the coefficients of the counting functions remain to be computed.

## The geometric inputs

Write $`B_n`$ for the length attained by the diagonal construction. For $`n\ge3`$ it satisfies

$$
3B_n=2n^2-4n+15+2\mathbf{1}_{n\equiv1\ (3)}.
$$

The eight-row boundary estimate gives $`0\le T_n-B_n\le C=23`$ for $`n\ge17`$. Its interior stability theorem gives $`h=10`$ and $`K=[25(2(71+3D)+2)]^2`$ such that, for each fixed $`D`$ and all sufficiently large $`n`$, the concentric $`(n-2h)\times(n-2h)`$ core of **every** snake of length at least $`T_n-D`$ differs in at most $`K`$ cells from one of the six templates. The vacancies of a template satisfy $`j\equiv\sigma i+c\pmod3`$, with $`\sigma=\pm1`$ and $`c\in\{0,1,2\}`$. [Perimeter bound and common interior phase](grid-snakes-second-term.md) · [The diagonal construction](grid-snakes-diagonal-family.md)

## A word encoding with boundedly many exceptional cells

Write $`N=n-1`$, with board coordinates $`0\le i,j\le N`$. After a fixed quarter-turn for the templates of the other slope, the template vacancies are $`x=j-i\equiv c\pmod3`$. For this slope introduce the coordinates

$$
x=j-i,\quad y=i+j-N,\quad p=|x|,\quad q=N-|y|.
$$

A cell is described uniquely by positions $`0\le p\le q\le N`$ of the same parity and the two signs of $`x,y`$. Use a fixed canonical sign when the corresponding signed coordinate vanishes. Indeed $`i=(N+y-x)/2`$ and $`j=(N+y+x)/2`$. Its distance in grid steps to the nearest board side is $`(q-p)/2`$. Two cells are adjacent precisely when $`|x-x'|=|y-y'|=1`$.

Use a word on positions $`0,\ldots,N`$. At position $`p`$, for each sign pair and each $`s=0,\ldots,h-1`$, store the occupancy of the frame cell with $`q=p+2s`$ when it exists. Invalid slots are forced to zero. At most $`K`$ further labels mark the exceptional cells in the core. Label $`t`$ has two marker positions $`p_t,q_t`$ and two sign bits, stored at its $`p_t`$ marker. Require $`q_t-p_t\ge2h`$, parity equality, and canonical signs. Use the first $`k`$ labels for some $`0\le k\le K`$. They are strictly ordered by the tuple $`(p_t,q_t,\mathrm{sgn}x_t,\mathrm{sgn}y_t)`$. All unused marks and bits take fixed values. For the positive slope under consideration, the first letter stores $`c`$. Decisions of membership in one of finitely many residue classes can be made while reading a word. All requirements above define a regular language.

The encoding is injective for a fixed template. It is injective across all six templates at large $`n`$. On every aligned $`3\times3`$ core tile, distinct templates differ in at least four cells. Once $`4\lfloor(n-2h)/3\rfloor^2>2K`$, a placement cannot be within $`K`$ cells of two templates. A fixed quarter-turn gives a bijection between the two slope classes, and preserves deficit and the property of having a nonidentity symmetry. Thus one can work with the positive slope and double the two eventual placement counts (all placements, and the subset having some symmetry).

## Recognizing a single induced path

Retain as potential vertices every frame cell, every cell in the first layer of the core (depth $`h`$), every exceptional cell, and all its board neighbours. The union is taken before filtering by occupancy. There are finitely many copies of word positions for the first two classes, since their offsets $`s`$ are bounded. The last two classes use at most $`5K`$ additional named slots. Eliminate duplicate representations by using the first slot in a fixed order that represents a given cell. For each retained cell, its two position coordinates and two signs are first-order definable once position residues are provided. In particular, a neighbour of a labelled cell has its signed $`x,y`$ each changed by one. These changes are bounded successor or predecessor tests on $`p,q`$, with the zero cases at $`p=0`$ and $`q=N`$ handled by their signs. There is no unbounded sum of two input positions to test. Signed $`y`$ order is also definable. In a positive-sign half it is the reverse of $`q`$ order, in the negative half it is $`q`$ order, and comparisons between halves use the signs.

The template in the core consists of tracks on $`x=a,a+1`$ for $`a\equiv c+1\pmod3`$. Along a track the coordinate $`y`$ runs through successive integers, with exactly one vertex for each $`y`$. Indeed the parity constraints alternate the two $`x`$ values. In the direction of increasing $`y`$ the original row and column coordinates are both nondecreasing, so intersection with the square core is again a path interval. Each nonempty interval has both endpoints in the first core layer, possibly at the same cell. Templates on different tracks have no common edge.

Construct a graph on the occupied retained cells. Include all ordinary grid edges between them. Include a further edge between two occupied retained template cells in the core if they lie on the same track, there is a gap of at least one intermediate $`y`$ value, and no other **potentially retained template cell** of that track lies strictly between them. Same-track membership compares the two signed $`x`$ values by equality or by successor and one residue test. The gap condition, signed $`y`$ order, and the exclusion of a third retained vertex are all first-order tests on the slots.

Every skipped intermediate cell is an unchanged occupied cell with exactly its two template neighbours. It is outside the first core layer and is not a neighbour of any exception, so it has no extra edges. Every long interval has occupied endpoints. An exceptional vacancy at an original track site is itself retained, and its immediate track neighbours are also retained, preventing a long interval from ending at a deleted cell. Every nonempty template track meets the retained collar at its ends. These facts show that the true induced graph is a subdivision of the graph just constructed. The extra edges never duplicate an ordinary edge, because their endpoints are separated by more than one in $`y`$. Distinct template tracks have disjoint vertices.

The graph on these slots is consequently a path precisely when the true induced graph is. Connectedness can be written by quantifying over subsets of its vertices and requiring every proper nonempty subset to meet its complement across an edge. Together with a nonempty vertex set, maximum degree at most two and existence of a vertex of degree at most one, this recognizes paths including singletons. A set of retained vertices is represented by one unary set of word positions for each of the finitely many slot types. Thus the path requirement translates to a monadic second-order formula on the word. The finite-word equivalence of monadic second-order logic and regular languages yields a regular language of precisely these path encodings. The underlying theorem is effective. [Büchi, *Weak Second-Order Arithmetic and Finite Automata* (1960)](https://doi.org/10.1002/malq.19600060105)

## Keeping the exact lengths and counting all words

Let $`A_c(m)`$ be the number of template-occupied cells in a square core of side $`m=n-2h`$. For $`m=3u+v`$ the row and column residue vectors both have the form $`(u,u,u)`$ plus an indicator vector of size $`v`$. Counting the cells in the one vacant residue class shows that $`3A_c(m)-2m^2`$ depends only on $`m\bmod3`$ and $`c`$. The top-left corner of the concentric core has equal coordinates, so the common row and column offset has no effect on this conclusion.

For a coded word let $`W`$ be its occupied frame size plus its signed change in core size. Charge each exceptional addition $`+1`$ and deletion $`-1`$ at its $`p`$ marker. Then $`W`$ is a sum of integer letter/finite-state weights and $`L=A_c(n-2h)+W`$ is the true number of selected cells. On each residue and phase, $`3(L-B_n)`$ differs from

$$
S=3W-(8h-4)n
$$

by a fixed integer. Every word in the path language has $`L\le B_n+C`$, including words with large deficit. Consequently all accepting paths in a trimmed deterministic automaton for this language have adjusted integer weight $`S`$ bounded above. Any positive-weight directed cycle would contradict the bound after it is repeated between an entry path and an accepting exit. Thus each state's greatest path weight $`P(v)`$ from the start exists. Give an edge $`u\to v`$ of adjusted weight $`w`$ the nonnegative integer cost $`P(v)-P(u)-w`$. The sum along an accepted word of adjusted weight $`S`$ and final state $`f`$ is $`P(f)-P(\mathrm{start})-S`$.

For any fixed target $`S`$, a finite cost counter, with overflow rejected, now recognizes exactly the words of that weight. This argument applies separately to all finitely many phases and length residues, or to their product states. It proves that each fixed offset language $`L=B_n+s`$ is regular among the encoded paths. For the maximum it suffices to use $`0\le s\le C`$. Project every letter to a single symbol. The word-length set for each offset is a unary regular language and hence ultimately periodic. The global maximum has an encoding at every sufficiently large side length. The largest attainable offset is therefore $`T_n-B_n`$, which is ultimately periodic. Taking a common multiple with three and using the rectangle estimate $`3T_n-2n^2+4n\le86`$ gives the stated formula for $`T_n`$.

To recognize a fixed deficit $`D`$, take the finite union of the offset languages $`s\in[-D,C]`$, each restricted to those side lengths with $`B_n+s=T_n-D`$. Those side lengths form regular unary languages. With the bound $`K(D)`$, this recognizes every placement at the requested deficit. For a deterministic finite automaton with letter-count transition matrix $`A`$, start row $`u`$ and accepting column $`v`$, its word counts have generating function $`u(I-zA)^{-1}v`$. It counts each encoded placement once. A finite initial segment contributes a polynomial correction.

## The congruence and symmetry counts

For $`n\ge18`$, the rectangle upper bound gives $`3T(n,n-1)\le2n^2-6n+88`$. Since $`3(T_n-D)\ge2n^2-4n+15-3D`$, every placement at fixed deficit $`D`$ spans the square in both directions once $`2n>73+3D`$. An intrinsic congruence must therefore carry the bounding square to itself. An axial reflection or a quarter-turn would exchange the two slopes while preserving the concentric core, contradicting uniqueness of its template at large $`n`$.

Within a fixed slope, reflection in the principal diagonal changes the sign of $`x`$, reflection in the other diagonal changes the sign of $`y`$, and half-turn changes both signs. None changes $`p`$ or $`q`$. A placement invariant under such a transformation must have invariant template for large $`n`$ by uniqueness. This requires $`c=-c\pmod3`$ when the transformation negates $`x`$. Every $`c`$ is compatible when it fixes $`x`$. For a compatible template it suffices to check the frame bits and the set of exceptional markers under the sign change. These are regular requirements. Their union recognizes the symmetric placements. Doubling by the rotation bijection accounts for the other slope, including when principal and other diagonals trade roles.

A noncollinear path contains three noncollinear points, so its stabilizer acts faithfully on its path graph. Its only possible nonidentity action reverses the path. With $`M_D(n)`$ total placements and $`J_D(n)`$ symmetric placements at the prescribed deficit, asymmetric orbits have size eight and symmetric orbits have size four. Thus $`F_D(n)=(M_D(n)+J_D(n))/8`$ and $`S_D(n)=J_D(n)/4`$ for all sufficiently large $`n`$. Both counting functions have rational ordinary generating functions. Projecting the language of symmetric placements to its lengths gives the eventual periodicity assertion for their existence.

Together with the four-corner construction, the bounds give $`6+\mathbf{1}_{3\mid n}\le T_n-B_n\le23`$ for $`n\ge17`$. The improved explicit path is therefore at most seventeen cells short of optimal. [Four-corner construction](grid-snakes-improved-corners.md)

[Independent geometric proof for maximum lengths](grid-snakes-square-periodicity.md) · [Checks of the coordinates and contracted tracks](check_square_word_graph.py)
