# Local structure and counting bounds for nearly longest square-grid snakes

**English** · [简体中文](grid-snakes-local-structure.zh-CN.md)

A snake is a nonempty set of cells whose induced edge-adjacency graph is a path. Write $`T_n`$ for the maximum number of cells on the $`n\times n`$ board. The deficit of a snake of length $`L`$ is $`T_n-L`$. Every longest snake has a diagonal staircase pattern in almost every window of any fixed side length at least three. This also holds for every sequence of snakes of deficit $`o(n^2)`$. At fixed deficit, the number of placements, and hence the number of shapes up to congruence, is at most $`\exp(O(n\log n))`$.

## 1. Accounting for vacant edges

On an $`h\times w`$ board let $`e`$ count edges between vacant cells and $`b`$ count unit sides of vacant cells along the exterior. Count each exterior side separately, including when a board dimension equals one. Let $`x`$ count internal edges joining one occupied cell and one vacant cell. The board has $`2hw-h-w`$ internal edges, of which the snake uses $`L-1`$. Counting internal edges and then sides of vacant cells gives

$$
2hw-h-w=(L-1)+x+e,\qquad 4(hw-L)=x+2e+b.
$$

Eliminating $`x`$ yields

$$
3L=2hw+h+w-1-b-e. \qquad (1)
$$

For a nonnegative integer deficit bound $`d`$, define $`E_n(d)=2n^2+2n-1-3T_n+3d`$. Every snake with $`L\ge T_n-d`$ has $`e\le E_n(d)`$. Beluhov's Proposition 8.1 gives $`T_n=2n^2/3+O(n)`$, hence $`E_n(d)\le Cn+3d`$ for an absolute constant $`C`$. His lower construction uses parallel diagonal staircases. The following theorem controls the local patterns in every near-maximizer. [Beluhov, Proposition 8.1](https://ecajournal.haifa.ac.il/Volume2023/ECA2023_S2A16.pdf#page=21)

## 2. Six local patterns

A window has a **diagonal staircase pattern** if, for some $`\sigma\in\{-1,1\}`$ and $`c\in\{0,1,2\}`$, its vacant cells are exactly the cells $`(i,j)`$ with $`j\equiv\sigma i+c\pmod3`$.

**Theorem.** For every $`3\le k\le n`$ and every snake with $`e`$ vacant-vacant edges, at most

$$
4(n-k+1)+(2e+2)(k+2)^2 \qquad (2)
$$

of its $`k\times k`$ windows fail to have a diagonal staircase pattern.

**Proof.** Mark the at most two path endpoints and both ends of each vacant-vacant edge. Mark the unique cell of a singleton snake. Consider a window disjoint from the boundary whose enlargement by one cell on every side contains no mark. Every vacant cell in the window has four occupied neighbours. Every occupied cell $`v`$ has degree two. If both its horizontal neighbours are occupied, the cells above and below $`v`$ are vacant. The right neighbour of $`v`$ already meets $`v`$, so at least one of the cells immediately above and below that neighbour is vacant. This produces a marked vacant-vacant edge above or below $`v`$. The same argument rules out a straight vertical passage. Every occupied cell therefore has one occupied horizontal neighbour and one occupied vertical neighbour. The argument uses only the $`3\times3`$ neighbourhood of $`v`$.

Every horizontal or vertical triple in the window contains exactly one vacancy. Overlapping consecutive triples along a row show that vacancies in row $`i`$ occupy one residue class $`a_i`$ of columns modulo three. All three column residues appear because $`k\ge3`$. The vertical triple rule now implies that any three consecutive row residues are distinct. The first two determine a sign $`\sigma\in\{-1,1\}`$, and every further residue is forced, giving $`a_i=\sigma i+c\bmod3`$. This proves the local description.

There are at most $`4(n-k+1)`$ boundary-touching windows. Each mark belongs to the one-cell enlargement of at most $`(k+2)^2`$ windows. Summing over at most $`2e+2`$ marks proves (2).

For fixed $`k`$ the number of exceptions is $`O_k(n+d)`$ for every snake of deficit at most $`d`$, so their fraction tends to zero whenever $`d=o(n^2)`$. Growing windows are allowed when $`k^2(n+d)=o(n^2)`$. Different windows may have different signs and offsets. Gauthier, Goupil and Toure observed staircase patterns in maximal snakes. Bound (2) quantifies their prevalence for every near-maximizer. [Gauthier, Goupil and Toure, §2.1](https://arxiv.org/html/2603.12400v1#S2.SS1)

## 3. Reconstruction from one row

Let $`A_n(d)`$ count placements of length at least $`T_n-d`$, let $`M=2n(n-1)`$ and put $`r=\min\{M,E_n(d)\}`$. Then

$$
A_n(d)\le 2^n n^4\sum_{s=0}^{r}\binom Ms. \qquad (3)
$$

Record the first row, the two path endpoints, and the set of vacant-vacant edges. Record the unique cell of a singleton twice. We show this data determines the snake. Write $`u_v`$ for the vacancy indicator, extended by zero outside the board. For a cell $`v`$, let $`b_v`$ count its exterior sides, $`e_v`$ its incident recorded edges and $`\eta_v`$ its multiplicity among the recorded endpoints. Then

$$
\sum_{v'\sim v}u_{v'}=(2-b_v)(1-u_v)+\eta_v+e_v. \qquad (4)
$$

At an occupied cell, subtract its $`2-\eta_v`$ occupied neighbours from its $`4-b_v`$ board neighbours. At a vacant cell the left side equals $`e_v`$. Given any row before the last and the row above it, the only missing term in (4) is the indicator immediately below the central cell. This determines each successive row. The row above the first consists of zeros. At most $`2^n`$ first rows, $`n^4`$ choices of endpoints and the indicated choices of edges give (3).

For $`d=O(n)`$ this yields $`\log A_n(d)=O(n\log n)`$. For $`d=o(n^2)`$ we have $`r=o(n^2)`$, and $`\sum_{s\le r}\binom Ms\le(r+1)(\mathrm e M/r)^r`$ for $`1\le r\le M/2`$ gives $`\log A_n(d)=o(n^2)`$. The same upper bounds apply to exact-deficit placements, their shapes under lattice translations, rotations and reflections, and the subset of symmetric shapes. Both board dimensions grow in these assertions. The exact square maximum and the two exact shape counts at arbitrary side length remain open.

[Square symmetry and fixed-height counts](grid-snakes-strip-counts.md)
