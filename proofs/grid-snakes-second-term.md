# The perimeter term and a common interior phase for induced grid paths

**English** · [简体中文](grid-snakes-second-term.zh-CN.md) · [Eight-row integer certificate](verify_boundary_eight.py)

Let $`T(h,w)`$ be the maximum number of vertices of an induced path in the $`h\times w`$ grid. For **every pair** $`h,w\ge17`$,

$$
15\le 3T(h,w)-2hw+2h+2w\le86. \qquad (1)
$$

Thus the second term for squares is $`-4n/3`$, with a bounded remainder. Each fixed strip height $`h\ge17`$ has exact limiting slope $`\lim_{w\to\infty}T(h,w)/w=(2h-2)/3`$, with the same error constants in (1) at every height. De Wouters d’Oplinter anticipated a constructive lower bound with this perimeter coefficient in the discussion of Conjecture 6.3.5 in 2015. Beluhov proved $`T(h,w)=2hw/3+O(h+w)`$. Inequality (1) identifies the coefficient by matching uniform bounds. [Thesis, chapter 6](https://depot-e.uqtr.ca/id/eprint/7700/1/031015002.pdf#page=162) · [Beluhov, Proposition 8.1](https://ecajournal.haifa.ac.il/Volume2023/ECA2023_S2A16.pdf#page=21) · [Five-row precursor](grid-snakes-boundary.md)

## Eight cells perpendicular to a side

For a snake of length $`L`$, let $`E`$ count vacant-vacant edges and exterior unit sides of vacant cells. Counting the three kinds of internal edges, then the four sides of vacant cells, gives

$$
3L=2hw+h+w-1-E. \qquad (2)
$$

The degree deficits $`2-\deg`$ of occupied vertices sum to two, including for a singleton. Read eight-cell slices perpendicular to a side, with the exterior cell in bit zero. States $`(a,b)`$ and $`(b,c)`$ are compatible successive pairs of masks, each pair containing no fully occupied $`2\times2`$ square. Let $`g(b,c)`$ count vacant-vacant edges within $`b`$, the exterior unit side if its outermost cell is vacant, and vacant-vacant edges crossing to $`c`$. Let $`\delta`$ be the degree deficit of the occupied cells in the outer seven positions of $`b`$, determined by $`a,b,c`$. Retain degrees at most two and $`\delta\le2`$.

An integer potential with values in $`[-13,0]`$ satisfies, on every retained transition,

$$
2g(b,c)+13\delta\ge3+p(b,c)-p(a,b). \qquad (3)
$$

The certificate enumerates 44,631 states. Starting all potentials at zero, relax the $`\delta=0`$ arcs with cost $`2g-3`$ by synchronous minimum updates, retaining the old value when smaller. After 18 strict updates the next round is stationary. Substitution of the resulting potential into every arc gives the following finite certificate for (3). [Standard-library verifier](verify_boundary_eight.py)

| $`\delta`$ | Number of arcs | Maximum of $`p(b,c)-p(a,b)-(2g-3)`$ |
|---:|---:|---:|
| 0 | 792,856 | 0 |
| 1 | 1,790,548 | 13 |
| 2 | 1,953,476 | 16 |

The regular cycle with masks $`183,109,219,182,108,216`$ has successive energies $`0,0,0,2,4,3`$. It realizes local mean $`3/2`$.

## Summing four runs

Use all $`w`$ slices along both the top and bottom sides, from left to right. On the left and right sides use the central $`h-16`$ slices, from top to bottom. This gives $`2(h+w)-32`$ steps. Pad each full horizontal run with a zero mask at either end for the degree test. Edges to the final zero mask are charged to actual exterior unit sides along the right boundary.

All charged sides and edges are distinct. A top or bottom run counts internal edges in its strip, the exterior sides along its long side, and exterior sides in its last slice facing right. The last seam of a vertical run crosses into the bottom strip and has not been counted inside it. The degree deficits also come from four disjoint sets. Each potential change is at least $`-13`$ and the total degree deficit is at most two. Consequently

$$
2E\ge3[2(h+w)-32]-4\cdot13-2\cdot13
=6(h+w)-174. \qquad (4)
$$

Substitute (4) into (2) for the upper bound. For the lower bound, pair neighbouring diagonals into staircases and join them in order. The [rectangle construction](grid-snakes-rectangle-construction.md) includes the mixed turns at the two corners and the rounding calculation giving 15.

For squares put $`q=\lfloor n/3\rfloor`$ and $`B_n=2q(2n-3q-2)+5`$, Beregovsky's recorded lower bound. Since $`3B_n=2n^2-4n+15+2\mathbf{1}_{n\equiv1\bmod3}`$, we have $`0\le T(n,n)-B_n\le23`$ for $`n\ge17`$. The known explicit family therefore supplies exponentially many shapes and exponentially many symmetric shapes within a fixed deficit budget of 23. [OEIS A331968](https://oeis.org/A331968) · [Explicit equal-length family](grid-snakes-diagonal-family.md)

## A common phase in the interior

Index the square from zero. Removing its eight outer rings leaves the core $`R=[8,n-9]^2`$. For any snake of deficit at most $`d`$, the number $`e_R`$ of vacant-vacant edges with both ends in $`R`$ satisfies

$$
e_R\le71+3d. \qquad (5)
$$

These edges were never charged in (4), so $`E-e_R\ge6n-87`$. The lower bound $`L\ge B_n-d`$ gives $`E\le6n-16+3d`$ by (2).

Put $`z=71+3d`$ and $`H=25(2z+2)`$. Consider all $`3\times3`$ windows whose one-cell enlargements are inside $`R`$. Mark both ends of the $`e_R`$ edges and the snake endpoints. At most $`H`$ enlarged windows contain any mark. In all other windows the [three-cell rule](grid-snakes-local-structure.md) gives the vacancy pattern $`j\equiv\sigma i+c\bmod3`$, with $`\sigma=\pm1`$. The witness edge that rules out a straight passage lies entirely in the enlarged window, hence in $`R`$.

Two side-adjacent clean windows overlap in a $`2\times3`$ or $`3\times2`$ rectangle that determines the sign and offset uniquely. If the array of window centres has side length greater than $`H`$, it has an entirely clean row and an entirely clean column. All entirely clean rows and columns meet one another through these lines and share a single phase. The remaining centres lie in the product of the at most $`H`$ contaminated rows and $`H`$ contaminated columns. Thus for each fixed $`d`$ and all sufficiently large $`n`$, after removing the ten outer rings, the whole square agrees with **one** diagonal phase except at at most $`H^2`$ cells.

## Counting near-maximizers

Let $`A_n(d)`$ count placements with length at least $`T(n,n)-d`$. Record the outer nine rings, both path endpoints, and the vacant-vacant edges internal to $`R`$. The ring and endpoint records take $`O(n)`$ bits. These data determine the snake row by row. At an occupied cell its degree gives the number of vacant neighbours. At a vacant cell the recorded edges give its number of vacant neighbours in $`R`$, and any neighbours outside $`R`$ are known. Subtracting the contributions from above, left and right determines the cell below. The first core row and both ends of every core row are recorded. [Row reconstruction identity](grid-snakes-local-structure.md)

At most $`71+3d`$ edges must be recorded from at most $`2n(n-1)`$ possible edges. The binomial sum yields, for $`0\le d\le n^2`$,

```math
\log A_n(d)=O\!\left(n+(d+1)\log\frac{\mathrm e n^2}{d+1}\right).
```

For $`d`$ comparable to the area the elementary bound $`2^{n^2}`$ suffices. In particular, the number of placements and shapes at every fixed deficit is at most $`\exp(O(n))`$. For the matching lower bound at exact optimality and the proportion of symmetric shapes see [the extremal counting theorem](grid-snakes-extremal-entropy.md).
