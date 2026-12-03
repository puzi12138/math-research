# The largest even length of a symmetric square-grid snake

**English** · [简体中文](grid-snakes-even-symmetry.zh-CN.md) · [Construction verifier](verify_even_symmetry.py)

An $`n\times n`$ grid snake is a set of cells whose induced edge-adjacency graph is a path. Let $`T_n`$ be its maximum length, counting cells. Let $`E_n`$ be the largest **even** length of a snake on this board whose shape admits a nonidentity lattice isometry. The symmetry may belong to a shape with a proper rectangular bounding box.

**Theorem.** For every $`n\ge18`$,

```math
2n^2-6n+10+2\mathbf{1}_{3\mid n}
\ \le\ 3E_n\ \le\ 2n^2-6n+91.
\qquad (1)
```

Consequently $`|3(T_n-E_n)-2n|\le76`$, so an even symmetric snake of greatest possible length loses $`2n/3+O(1)`$ cells from the unrestricted maximum. An odd symmetric snake exists within 23 cells of $`T_n`$ at every one of these side lengths. [Rectangle and square bounds](grid-snakes-second-term.md) · [Odd symmetric construction](grid-snakes-diagonal-family.md)

## Upper bound from the bounding box

Write $`T(h,w)`$ for the largest length on an $`h\times w`$ rectangle. A proper bounding box on the $`n\times n`$ board fits an $`n\times(n-1)`$ rectangle after a possible quarter-turn. Now suppose the bounding box is the entire square. Every shape symmetry preserves this square and acts faithfully on the path, since there are three noncollinear occupied cells. The only nonidentity automorphism of a path reverses its order. If the path has even length, reversal exchanges the two checkerboard colors.

Both diagonal reflections and the half-turn preserve color on every square. A quarter-turn has order four and cannot act faithfully on a path. On an odd square the horizontal and vertical reflections also preserve color. On an even square the remaining possibility is an axial reflection. After a rotation suppose its axis lies between the two middle columns. Every occupied cell in either of those columns is adjacent to its reflected image. Their common edge is fixed setwise by the path reversal, which fixes only its middle edge. Since the path crosses the axis, the two middle columns each contain a single occupied cell in the same row.

Merge these two columns and their occupied cells. Each neighbour of the merged cell in an outer column was already adjacent to the corresponding old cell. The two outer columns remain separated by the merged column. The induced graph is precisely the former path with its middle edge contracted. In all cases $`E_n\le T(n,n-1)+1`$. For $`n\ge18`$ the uniform rectangle estimate gives $`3T(n,n-1)\le 2n(n-1)-2n-2(n-1)+86=2n^2-6n+88`$, proving the right side of (1). [Eight-row rectangle bound](grid-snakes-second-term.md)

## Half-turn construction

Use an $`(n-1)\times n`$ rectangle, with $`0\le i\le n-2`$, $`0\le j\le N=n-1`$. Its half-turn $`\tau(i,j)=(n-2-i,N-j)`$ sends the difference $`j-i`$ to $`1-(j-i)`$. Occupy the central band of differences $`0,1`$. Its staircase runs from $`(0,0)`$ to $`(n-2,N)`$ and has $`2(n-1)`$ cells. Put $`p=\lfloor(n-2)/3\rfloor`$. On its positive side occupy the bands of differences $`3k,3k+1`$ for $`1\le k\le p`$, and on its negative side occupy their half-turn images. Each positive band has $`2(n-3k)-1`$ cells. Different bands have a vacant diagonal between them.

For $`k=0,\ldots,p-1`$, join band $`k`$ to band $`k+1`$, treating the central band as band 0. Put $`d=3k`$. Perform each join and its half-turn image.

| Side | Three cells deleted from band $`k`$ | Added cell | Its two retained neighbours |
|---|---|---|---|
| Top, even $`k`$ | $`(0,d),(0,d+1),(1,d+1)`$ | $`(0,d+2)`$ | $`(1,d+2),(0,d+3)`$ |
| Right, odd $`k`$, $`a=N-d`$ | $`(a,N),(a-1,N),(a-1,N-1)`$ | $`(a-2,N)`$ | $`(a-2,N-1),(a-3,N)`$ |

The first top join removes the first three cells of the central staircase. Its image removes the last three. For every join, one of the other two neighbours of the added cell lies outside the rectangle and the other was deleted. All inserted cells have differences of the form $`3k+2`$ or $`-3k-1`$. These differences are distinct and at least three apart, so inserted cells from different joins are never adjacent. Every nonfinal positive band has at least nine cells, and the incoming and outgoing joins use opposite ends. The last positive band has at least three cells and keeps its incoming end. The trimmed central band stays connected. Tracing from the last band on one side through the centre to its half-turn image therefore gives a single induced path invariant under $`\tau`$.

Each of the $`2p`$ joins costs two cells. The resulting even length is

```math
L_n=2(n-1)+2\sum_{k=1}^{p}\bigl(2(n-3k)-1\bigr)-4p
=2(n-1)+2p(2n-6-3p).
```

Substitution of the three residues of $`n`$ gives $`3L_n=2n^2-6n+10+2\mathbf{1}_{3\mid n}`$. This proves the lower bound in (1). The verifier builds the cell sets directly and checks every new adjacency, endpoint, degree, connectivity, half-turn and length for $`6\le n\le120`$. The first three constructed lengths in the range of the theorem are $`184,206,230`$ at $`n=18,19,20`$. [Verifier](verify_even_symmetry.py)

Finally, $`2n^2-4n+15\le3T_n\le2n^2-4n+86`$ gives the stated error of at most 76 on subtracting (1). For the odd comparison, the diagonal construction with two reflected arms has odd length $`B_n`$ and satisfies $`0\le T_n-B_n\le23`$. [Square estimate](grid-snakes-second-term.md) · [Diagonal construction](grid-snakes-diagonal-family.md)
