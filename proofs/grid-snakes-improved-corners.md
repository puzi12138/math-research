# Adding six or seven cells to a square-grid snake

**English** · [简体中文](grid-snakes-improved-corners.zh-CN.md) · [Construction and verifier](verify_improved_corners.py)

Let $`T_n`$` be the maximum number of cells in a subset of an `$`n\times n`$` square whose edge-adjacency graph is a path. Put `$`q=\lfloor n/3\rfloor`$` and `$`B_n=2q(2n-3q-2)+5`$`. Elijah Beregovsky recorded `$`T_n\ge B_n`$ in 2020. The diagonal construction attaining this lower bound runs two arms through successive pairs of diagonals and joins them at a corner. [OEIS A331968](https://oeis.org/A331968) · [Diagonal construction](grid-snakes-diagonal-family.md)

**Theorem.** For every $`n\ge11`$,

$$
T_n\ \ge\ B_n+6+\mathbf{1}_{3\mid n}.
$$

We give a uniform construction for $`n\ge15`$`. For `$`n=11,12,13,14`$`, Table 6.2 of de Wouters d’Oplinter’s thesis gives `$`77,92,107,123`$, respectively, exactly the four lower bounds in the theorem. [Thesis, Table 6.2](https://depot-e.uqtr.ca/id/eprint/7700/1/031015002.pdf#page=158)

## The two arms

In the triangle $`D_L=\{(x,y)\in\mathbb Z_{\ge0}^2:x+y\le L\}`$` start at `$`(0,L)`$`. For `$`t=L,L-3,\ldots`$` down to `$`t\ge1`$`, the two diagonals `$`x+y=t,t-1`$` form an induced path of `$`2t+1`$` cells from `$`(0,t)`$` to `$`(t,0)`$`. Traverse the bands alternately forwards and backwards. At each nonfinal exit delete its last three cells and append `$`(t-2,0)`$` for a forward band, or `$`(0,t-2)`$` for a backward band. For a forward exit the connector meets the retained cell `$`(t-2,1)`$` and the next entry `$`(t-3,0)`$`. Its remaining board neighbour `$`(t-1,0)`$` was deleted. Interchanging the coordinates gives the other case. Other bands have sums differing from the connector’s sum by at least two. With `$`s=\lceil L/3\rceil`$, the resulting arm has length

$$
F(L)=\sum_{k=0}^{s-1}(2L-6k+1)-2(s-1)=s(2L+2-3s)+2.
$$

For $`L\equiv2\pmod3`$` put `$`a=5`$`, and for `$`L\equiv0\pmod3`$` put `$`a=6`$`. All arms below are in these two classes. Replace the last two bands and their connector in `$`D_a`$` by the following walk starting at `$`(0,a)`$`. Interchange `$`x,y`$` throughout the replacement if the old entry is `$`(a,0)`$`. The letters `$`R,L,D,U`$` denote the local coordinate increments `$`(1,0),(-1,0),(0,1),(0,-1)`$.

| $`a`$` | Steps from `$`(0,a)`$ | Original cells | Replacement cells |
|---:|---|---:|---:|
| 5 | `URUULUURRDRRUR` | 14 | 15 |
| 6 | `UURRUULLUURRRDRRUR` | 18 | 19 |

Both walks stay in $`D_a`$`. Reading the steps shows that each visits distinct cells and has grid edges only between consecutive cells. The preceding connector is the only occupied cell on `$`x+y=a+1`$`. It lies at `$`(0,a+1)`$` or `$`(a+1,0)`$` and has just one neighbour in `$`D_a`$, the entry of the replacement. Each arm thus gains one cell.

## The remaining corners

Write $`N=n-1`$` and use board coordinates `$`(i,j)`$` from `$`0`$` to `$`N`$`. Map an upper arm from `$`D_{L_u}`$` by `$`(x,y)\mapsto(x,N-y)`$` and a lower arm from `$`D_{L_l}`$` by `$`(x,y)\mapsto(N-y,x)`$.

- If $`3\nmid n`$`, take `$`L_u=L_l=n-2`$`. The two arms occupy opposite open half-boards, and their initial cells `$`(0,1)`$` and `$`(1,0)`$` join through `$`(0,0)`$`. The total before the two end replacements is `$`2F(n-2)+1=B_n`$`. At the south-east corner modify the two segments with `$`x+y<7`$` in local coordinates `$`(x,y)=(N-i,N-j)`$.
- If $`3\mid n`$`, take `$`L_u=n-3`$` and `$`L_l=n-1`$`. The upper arm lies in `$`j-i\ge2`$` and the lower in `$`j-i\le0`$`. Delete the first two lower-arm cells `$`(0,0),(1,0)`$` and join its new initial cell `$`(1,1)`$` to the upper initial cell `$`(0,2)`$` through `$`(0,1)`$`. The only other board neighbour of `$`(0,1)`$` is the deleted cell `$`(0,0)`$`. The two arms remain separated everywhere else. The total before the end replacements is `$`F(n-3)+F(n-1)-1=B_n-1`$`. At each of the north-west and south-east corners modify one segment with `$`x+y<4`$`, using `$`(x,y)=(i,j)`$` and `$`(x,y)=(N-i,N-j)`$ respectively.

The table gives the complete old and new walks from each fixed entry to its fixed exit. The last column counts the change in cells.

| Condition | Corner | Entry | Exit | Old steps | New steps | Change |
|---|---|---|---|---|---|---:|
| $`3\nmid n`$` | South-east | `$`(6,1)`$` | `$`(4,3)`$` | `LULLDDRD` | `LULLLLLDDRRRRD` | `$`+6`$ |
| $`3\nmid n`$` | South-east | `$`(3,4)`$` | `$`(1,6)`$` | `LULLDDRD` | `LLLDDR` | `$`-2`$ |
| $`3\mid n`$` | North-west | `$`(1,3)`$` | `$`(2,2)`$` | `LUURRD` | `LUUURRDD` | `$`+2`$ |
| $`3\mid n`$` | South-east | `$`(2,2)`$` | `$`(0,4)`$` | `LLDD` | `UULLDDDD` | `$`+4`$ |

On the cut $`x+y=7`$` in the first case the occupied cells are exactly the four displayed entries and exits. For the two cuts `$`x+y=4`$` the occupied cells are the displayed pair at the north-west corner and the displayed pair together with `$`(4,0)`$` at the south-east corner. Read the first two bands of each arm, whose sums in their own triangle are `$`L,L-1,L-3,L-4`$`, and their connectors. On the ordinary cut `$`x+y=7`$` the third bands could also meet the cut at `$`(7,0)`$` and `$`(0,7)`$`. Each is the right or bottom exit of the third band, which is nonfinal for `$`n\ge15`$`. The three-cell deletion at that exit removes it. All more distant bands have `$`|x-y|>7`$. Checking neighbours among the displayed new walks and these cut cells gives precisely the same entry-exit pairing. In particular the two modified segments at the first cut remain disjoint with no edge between them.

Every modified cell lies at Manhattan distance at most six from its corner. For $`n\ge15`$`, cells modified at different corners are at least `$`N-12\ge2`$` apart, so the four checks apply together. When `$`3\nmid n`$` the two end replacements and the south-east changes give `$`B_n+2+6-2=B_n+6`$`. When `$`3\mid n`$` the total is `$`B_n-1+2+2+4=B_n+7`$`. The construction gives a lower bound on the unrestricted square maximum. The accompanying verifier checks the exact length and every induced adjacency, by default for `$`15\le n\le120`$. [Construction and verifier](verify_improved_corners.py)
