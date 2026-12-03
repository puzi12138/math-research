# Shape counts at prescribed lengths on square grids

**English** · [简体中文](grid-snakes-bulk-switches.zh-CN.md)

Let $`T_n`$ be the maximum number of cells of an induced path on the $`n\times n`$ square grid. Let $`H_n(L)`$ count its shapes of length exactly $`L`$, identifying translations, rotations and reflections. Write $`H_n^{\rm sym}(L)`$ for the number of these shapes admitting a nonidentity lattice isometry. All logarithms below are natural.

**Theorem.** For every $`1\le L\le T_n`$, with $`d=T_n-L`$,

$$
\log(1+H_n(L))=\Theta\!\left(\min\{L,\ n+d\log(\mathrm e n^2/\max(1,d))\}\right). \qquad (1)
$$

The constants are absolute. The same estimate holds for $`H_n^{\rm sym}(L)`$ whenever $`L`$ is odd and $`L\le B_n`$, where

$$
q=\lfloor n/3\rfloor,\qquad B_n=2q(2n-3q-2)+5\quad(n\ge3).
$$

In particular, the logarithm of the number of symmetric shapes with deficit **at most** $`d`$ has order $`n+d\log(\mathrm e n^2/d)`$ uniformly for $`23\le d\le n^2`$ and all sufficiently large $`n`$. The theorem gives orders of logarithmic growth. The exact shape counts at the maximum and the number of symmetric maximizers remain open. The lower construction for unrestricted shapes below starts from an arbitrary maximizer and preserves both its endpoints.

## 1. Reconnecting three adjacent diagonal bands

Use coordinates $`(i,j)`$ increasing downwards and to the right. In a region whose vacant cells are one residue of $`j-i`$ modulo three, consider two consecutive occupied bands. At level $`u`$ their four cells are

$$
a_u=(u,u+h),\quad b_u=(u,u+h+1),\quad
c_u=(u,u+h+3),\quad f_u=(u,u+h+4).
$$

The first band runs in the order $`a_u,b_u,a_{u+1},b_{u+1},\ldots`$ and the second in the order $`c_u,f_u,c_{u+1},f_{u+1},\ldots`$. For an interior level $`t`$, delete

$$
a_{t+1},b_{t+1},a_{t+2},\quad f_{t-1},c_t,f_t
$$

and insert $`z_t,z_{t+1}`$, where $`z_u=(u,u+h+2)`$. The four neighbours of $`z_u`$ are $`b_u,b_{u+1},c_{u-1},c_u`$. The surviving neighbours of $`z_t`$ are $`b_t,c_{t-1}`$ and those of $`z_{t+1}`$ are $`b_{t+2},c_{t+1}`$. The two inserted cells have Manhattan distance two. Thus the operation makes a path joining the two parts coming from smaller levels and another joining the parts coming from larger levels. It loses four cells. Deletion creates no extra edge, and the neighbour list accounts for every new edge.

Now take three consecutive bands $`A,B,C`$ in that order. Write $`A_l,A_r`$, and correspondingly for $`B,C`$, for terminals at a smaller and larger level. Originally the interior portions connect equal band names, giving the matching $`I`$. Reconnect $`A,B`$ at an earlier level and $`B,C`$ at a later level at least six rows away. Denote the resulting matching by $`X`$. Interchanging the two band pairs gives $`Y`$. Tracing the three path pieces gives

| Matching | Three pairs of terminals |
|:--|:--|
| $`I`$ | $`A_l A_r,\ B_l B_r,\ C_l C_r`$ |
| $`X`$ | $`A_l B_l,\ B_r C_r,\ C_l A_r`$ |
| $`Y`$ | $`B_l C_l,\ A_r B_r,\ A_l C_r`$ |

For $`X`$, the last connection runs from $`C_l`$ to the later reconnection, backwards along the middle band to the earlier reconnection, then forward to $`A_r`$. This accounts for all the intervening paths and leaves no internal cycle. Reversing the band names gives the statement for $`Y`$. Either operation loses exactly eight cells.

**Six-terminal lemma.** Suppose the original shape is one path and both its endpoints lie outside the interiors of these three portions. At least one of $`X,Y`$ still gives one path with the original endpoints.

Remove the three interiors, keeping their terminals. The exterior contains two paths between terminals and two paths leading to the original endpoints. Pair the terminals of the latter two paths by an abstract edge. The resulting perfect matching $`M`$ on six terminals records the exterior after joining the original endpoints. The union of two perfect matchings on six terminals is one alternating six-cycle exactly when the two matchings have no pair in common. Common pairs count as two-edge components. Thus $`I`$ and $`M`$ have no common pair.

In the order $`A_l,B_l,C_l,C_r,B_r,A_r`$, the nine edges of $`I,X,Y`$ partition all edges between the three odd and three even positions. A perfect matching between those two classes that avoids $`I`$ is a derangement of three elements and equals $`X`$ or $`Y`$. The other choice avoids it. If $`M`$ contains a same-class pair, it has exactly one edge between the classes, so at least one of $`X,Y`$ avoids $`M`$ again. Removing the abstract edge from the alternating six-cycle recovers a single path between the original endpoints. The proof uses no hypothesis about the relative order in which the original path visits the three bands.

## 2. Starting from every maximizer

For $`n\ge20000`$ let $`M_0=\lfloor n^2/2000\rfloor`$. For every $`0\le s\le M_0`$ and $`0\le j\le7`$,

$$
H_n(T_n-8s-j)\ \ge\ \tfrac18\binom{M_0}{s}. \qquad (2)
$$

In fact each chosen maximum placement yields this construction. Let $`e`$ be the number of edges joining two vacant cells. The side-count identity gives $`e\le2n^2+2n-1-3T_n\le6n`$, using $`T_n\ge B_n`$. Tile the top-left $`28\lfloor n/28\rfloor`$ square by $`28\times28`$ blocks. Each contains an interior $`26\times26`$ window whose one-cell enlargement is the block. Mark both endpoints of the path and both ends of every vacant-vacant edge. Every block avoiding the marks has a window in one of the six diagonal patterns. This is the local three-consecutive-cells rule. Exclude also the blocks meeting the first eight vertices from a designated endpoint. At least

$$
\lfloor n/28\rfloor^2-12n-10\ \ge\ M_0
$$

windows remain. Here the blocks are disjoint and each excluded block contains a mark or one of the eight protected vertices. [Edge identity and local pattern theorem](grid-snakes-local-structure.md) · [Construction of length $`B_n`$](grid-snakes-diagonal-family.md)

Inside each such window reflect coordinates if necessary so that the vacant residue is a residue of $`j-i`$. With window coordinates $`0,\ldots,25`$, choose $`h\in\{1,2,3\}`$ for which $`h-1`$ is the vacant residue. Take the bands starting at differences $`h,h+3,h+6`$, their portions from the first cell of row 1 to the second cell of row 13, and reconnections at rows 4 and 10. All these cells and the neighbours of the inserted cells lie in the window. The endpoints of the original snake are outside the portions.

Fix $`M_0`$ qualifying windows. Activate any $`s`$ of them in a fixed order. At each window the six-terminal lemma gives a legal choice for the current full path. The untouched windows still have their original cells. After the last operation, remove the first $`j`$ cells of the protected initial segment. These vertices and its first eight-vertex order were unchanged. For fixed $`j`$ all resulting paths have the same two endpoints. The activated windows are exactly those differing from the original placement among the $`M_0`$ candidate windows. Therefore distinct subsets give distinct placements. An isometry between two resulting placements fixes the midpoint of their common endpoint pair. Its linear part has at most eight choices, each determining the translation. This proves (2).

## 3. Explicit symmetric families

For $`n\ge64`$ set $`p=\lfloor n/64\rfloor`$, $`M=p^2`$ and $`m=\lfloor(q-1)/2\rfloor`$. For every $`0\le s\le M`$, put $`R=2^m\binom Ms`$. There is a family at the single length $`B_n-16s`$ containing exactly $`(R^2+R)/2`$ shapes, of which exactly $`R`$ have a nonidentity symmetry.

Start with the diagonal construction of length $`B_n`$. In the open upper half $`i<j`$, its band $`k`$ starts at difference $`h_k=1+3k`$, $`0\le k<q`$. It traverses an even band towards larger row levels and an odd band towards smaller ones. It joins consecutive bands alternately at the right and top edges. Its arm starts at $`(0,1)`$, and its reflection in the main diagonal attaches to it at $`(0,0)`$. Each arm allows $`m`$ independent choices replacing $`(1,h_k+1)`$ by $`(0,h_k+2)`$ at even $`k\le q-3`$. These choices preserve the length, the endpoints and the four contacts of the two-arm shape with its bounding square. [Band coordinates, joins and boundary choices](grid-snakes-diagonal-family.md)

For $`0\le u,v<p`$, use the triple of bands $`k,k+1,k+2`$ with $`k=4u`$, and the two levels $`t=8+16v`$, $`t+6`$. At an activated pair $`(u,v)`$ apply the matching $`X`$. Its changes have row coordinates between $`7`$ and $`16p\le n/4`$ and original or inserted diagonal differences at most $`12p-4`$. Thus they are in the interior of the original bands, away from the top- and right-edge joins and from the boundary choices. Different triples use disjoint bands with an unused band between them. Within a triple, the changes at consecutive candidate pairs have disjoint rows.

Passing three straight bands through an inactive portion leaves their names unchanged. Following an $`X`$ portion by another $`X`$ has the same outer matching $`X`$ and produces no closed component. Indeed the first portion joins $`B_r`$ to $`C_r`$ on the common cut, the second joins $`A_l`$ to $`B_l`$, and together these connect the arriving $`A`$ to the departing $`C`$ across that cut. The two outer same-side pairs and the one through path survive. Inductively any nonempty set of activated portions in the triple has matching $`X`$. At its boundary the original construction joins $`A_r`$ to $`B_r`$ and $`B_l`$ to $`C_l`$. Together with $`X`$ these trace one path

$$
A_l,\ B_l,\ C_l,\ A_r,\ B_r,\ C_r.
$$

With no activation the original traversal also connects $`A_l`$ to $`C_r`$ in a single path. Thus all chosen triples preserve the full arm and its endpoints.

Select any $`s`$ out of the $`M`$ pairs independently of the $`m`$ boundary choices. The added vacancy-diagonal cells at the earlier reconnection identify each activated pair. The resulting $`R`$ arms are distinct and all lose exactly $`8s`$ cells. Choose two arms independently and reflect the second. They meet through their common midpoint $`(0,0)`$ and have the full square as bounding box. A congruence between two placements must preserve this corner and this square. Its only possibilities are the identity and interchange of the two arms by the main diagonal reflection. The shapes are the unordered pairs of arms and the symmetric shapes the identical pairs, proving the stated counts.

## 4. Uniform estimates

The eight-row boundary estimate and the boundary-switch count for maximizers give the following inputs, for absolute $`C,\alpha>0`$ and sufficiently large $`n`$. First, $`0\le T_n-B_n\le23`$. Second, the number of placements with deficit at most $`d`$ is at most $`\exp(C[n+d\log(\mathrm e n^2/\max(1,d))])`$ for $`0\le d\le n^2`$. Third, $`H_n(T_n)\ge\exp(\alpha n)`$. The first two estimates use the bounded energy in the interior after accounting for the four sides. The third uses independent changes along an optimal boundary. [Square second term and interior estimates](grid-snakes-second-term.md) · [Length-preserving boundary changes](grid-snakes-extremal-entropy.md)

An oriented path of length $`L`$ from a fixed origin has at most $`4^L`$ direction words. This and the placement bound give the upper bound of (1), also for symmetric shapes. Write $`\rho=1/1000`$. For $`8\le d\le\rho n^2`$ use (2) with $`s=\lfloor d/8\rfloor`$. Then $`s\le M_0/3`$ for all sufficiently large $`n`$, and $`\binom{M_0}{s}\ge(M_0/s)^s`$. Its logarithm is at least a positive constant times $`d\log(\mathrm e n^2/d)`$. To retain an exponential-in-$`n`$ lower bound at the very top, truncate $`d`$ cells from one endpoint of each maximum shape. A resulting shape has at most $`2\cdot4^d`$ possible parents, by choosing the endpoint and the successive extension directions. Thus $`\log(1+H_n(T_n-d))\ge c n`$ when $`d\le c' n`$ for some $`c,c'>0`$. For $`d>c'n`$ in the preceding range, the binomial lower bound already dominates a constant times $`n`$. This proves (1) throughout $`d\le\rho n^2`$.

For $`d>\rho n^2`$ and sufficiently large $`L`$, take $`b=\lfloor\sqrt{L/(2/3-\rho/4)}\rfloor`$. Beluhov's leading estimate $`T_b=2b^2/3+O(b)`$ implies

$$
\rho b^2/8\le T_b-L\le \rho b^2/2.
$$

Also $`b\le n`$ for sufficiently large $`n`$, since $`L\le(2/3-\rho)n^2+O(n)`$. Applying the preceding binomial bound on the $`b\times b`$ board gives $`\log(1+H_n(L))\ge c b^2\ge c'L`$. For bounded $`L`$, truncating a longest snake gives at least one shape, which suffices after decreasing the constant. Finitely many remaining board sizes are absorbed in the constants. [Beluhov, Proposition 8.1](https://ecajournal.haifa.ac.il/Volume2023/ECA2023_S2A16.pdf#page=21)

For the exact symmetric statement write $`a=B_n-L`$, an even nonnegative integer. When $`a\le \rho' n^2`$, with $`\rho'=1/10000`$, choose $`s=\lfloor a/16\rfloor`$ and $`j=(a-16s)/2\in\{0,\ldots,7\}`$. For large $`n`$ this gives $`s\le M/3`$. The $`R`$ symmetric shapes of Section 3 give symmetric shapes of length $`L`$ on removing $`j`$ cells from both ends. The diagonal reflection interchanges the endpoints and is retained. A resulting shape has at most $`2\cdot 4^{2j}`$ parents, so this loses at most a constant factor. Since $`m`$ grows linearly with $`n`$, the binomial bound and $`|a-d|\le23`$ give the required lower order. If $`a>\rho'n^2`$, choose $`b`$ as above using $`\rho'`$ in place of $`\rho`$. The explicit $`B_b=2b^2/3+O(b)`$ is odd, and $`B_b-L`$ lies between $`\rho'b^2/8`$ and $`\rho'b^2/2`$ for large $`L`$. The same construction in the smaller square gives $`\exp(\Omega(L))`$ symmetric shapes. For bounded odd $`L`$, a straight path supplies a symmetric shape on every sufficiently large board.

Finally, for $`23\le d\le n^2`$ the cumulative symmetric count contains the $`R`$ shapes of Section 3 with $`s=\min\{\lfloor(d-23)/16\rfloor,\lfloor M/2\rfloor\}`$. The boundary choices supply the term of order $`n`$. Before $`s`$ reaches $`\lfloor M/2\rfloor`$, the binomial factor supplies the term of order $`d\log(\mathrm e n^2/d)`$ whenever $`d`$ exceeds a sufficiently large constant. At saturation it supplies a term of order $`n^2`$. This proves the cumulative assertion.

## Prior work

Beregovsky recorded the length $`B_n`$ in 2020. Beluhov proved the leading square-grid density by joining parallel staircases. Gauthier, Goupil and Toure studied staircase patterns and computational generation of candidate maxima, and Blondin Massé and Goupil gave exact maximum lengths through height five. The counting argument here uses the two local reconnections, the six-terminal completion test and independent choices in a quadratic number of interior locations. [OEIS A331968](https://oeis.org/A331968) · [Beluhov](https://ecajournal.haifa.ac.il/Volume2023/ECA2023_S2A16.pdf#page=21) · [Gauthier, Goupil and Toure](https://arxiv.org/abs/2603.12400) · [Blondin Massé and Goupil](https://arxiv.org/abs/2606.13155)
