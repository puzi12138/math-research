# Exponentially many square-grid snakes at one prescribed length

**English** · [简体中文](grid-snakes-diagonal-family.zh-CN.md)

For $`n\ge3`$ put $`q=\lfloor n/3\rfloor`$, $`m=\lfloor(q-1)/2\rfloor`$ and

$$
B_n=2q(2n-3q-2)+5.
$$

We construct a family of snakes on the $`n\times n`$ board, all with $`B_n`$ cells. The family contains exactly $`4^m`$ placements and $`(4^m+2^m)/2`$ shapes up to congruence. Exactly $`2^m`$ of its shapes admit a nonidentity symmetry, in each case a diagonal reflection. Elijah Beregovsky recorded the length lower bound $`T_n\ge B_n`$ in 2020. The construction below gives a coordinate proof and counts a family at that length. For $`n\ge11`$ all its members have deficit $`0\le T_n-B_n\le(2n+4)/3`$. [OEIS A331968](https://oeis.org/A331968) · [Upper bound for the deficit](grid-snakes-boundary.md)

## Joining pairs of diagonals

Index rows and columns from $`0`$ to $`n-1`$. In the open half-board $`i<j`$, for $`k=0,\ldots,q-1`$ put $`d=1+3k`$ and traverse the two diagonals $`j-i=d,d+1`$ in the order

$$
(0,d),(0,d+1),(1,d+1),(1,d+2),\ldots,(n-1-d,n-1).
$$

This induced path has $`2(n-d)-1`$ cells and endpoints on the top and right edges. Traverse even-indexed bands in the displayed order and odd-indexed bands backwards. Distinct bands have a vacant diagonal between them and hence no common edges or edge-adjacencies.

Delete the last three cells of each nonfinal band and add a connector. For a join at the right edge put $`N=n-1`$. The deleted cells in reverse order are $`(N-d,N),(N-d-1,N),(N-d-1,N-1)`$. The new last cell is $`(N-d-2,N-1)`$. The connector $`(N-d-2,N)`$ is adjacent to this last cell and to the entry cell $`(N-d-3,N)`$ of the next band. Its remaining board neighbour $`(N-d-1,N)`$ has been deleted. Reflecting in the antidiagonal by $`(i,j)\mapsto(N-j,N-i)`$ gives the top-edge join and preserves $`j-i`$. Every nonfinal band has at least nine cells, so its entry survives the three deletions. Distinct connectors differ by at least three in $`j-i`$ and cannot be adjacent. The joined bands therefore form an induced path starting at $`(0,1)`$.

Before joining, the total band length is $`\sum_{k=0}^{q-1}(2n-3-6k)=q(2n-3q)`$. Each of the $`q-1`$ joins costs two cells. Connect the resulting arm and its reflection in the main diagonal through $`(0,0)`$. There are no edges between the two open half-boards. The corner has precisely the two arm entries as neighbours. The full path has $`B_n`$ cells and graph midpoint $`(0,0)`$. The arms reach the right and bottom edges, respectively, so its tight box is the square.

## Independent choices of turns

For every even $`k\le q-3`$ replace the cell $`(1,d+1)`$ by $`(0,d+2)`$ if desired. Both turns join the same two cells $`(0,d+1)`$ and $`(1,d+2)`$ in two steps. The new cell is vacant before the change, its upper neighbour is exterior, and its right neighbour $`(0,d+3)`$ was the top-edge exit of the next band. That band is nonfinal, so the exit was deleted. A preceding connector at the top edge, if present, has difference $`d-1`$ and cannot occupy the new cell or its right neighbour. The outgoing cut on the current band is at the far right edge and $`n-d\ge8`$, so it leaves this turn intact. The substitution therefore preserves inducedness and length.

There are $`m`$ such turns. Their column indices are six apart, so changes at different turns do not interfere. Make the corresponding choices independently on the reflected arm as well. The two open halves stay separated, the same square remains the tight box, and the midpoint stays at its corner. A pair $`(u,v)`$ of binary strings of length $`m`$ uniquely specifies, and can be read back from, a placement in this family.

Every congruence between two family members must carry their common square bounding box to itself and fix their common path midpoint $`(0,0)`$. The only possibilities are the identity and the main diagonal reflection, which exchanges the two strings. Consequently shapes correspond exactly to unordered pairs $`\{u,v\}`$, and precisely those with $`u=v`$ are symmetric. This gives the claimed counts. They are exact for the constructed family. Whether this prescribed length is the maximum is a separate question.

The use of parallel staircase bands and local joins also appears in de Wouters d’Oplinter’s 2015 thesis, Figures 6.18–6.19 and the discussion of Conjectures 6.3.4–6.3.5. The counts above follow from the independent turn substitutions and the common corner midpoint. [Thesis, chapter 6](https://depot-e.uqtr.ca/id/eprint/7700/1/031015002.pdf#page=160)
