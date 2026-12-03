# A uniform construction of long induced paths in rectangles

**English** · [简体中文](grid-snakes-rectangle-construction.zh-CN.md)

Let $`T(h,w)`$ be the maximum number of vertices of an induced path in the $`h\times w`$ grid. For every $`h,w\ge4`$, the construction below gives

$$
3T(h,w)\ \ge\ 2hw-2h-2w+K_{r,s},\qquad
r=h\bmod3,\quad s=w\bmod3,
$$

where the rows and columns of the following matrix are indexed by $`0,1,2`$ in that order.

```math
(K_{r,s})=\begin{pmatrix}15&17&16\\17&17&17\\16&17&15\end{pmatrix}.
```

In particular the same additive constant $`15`$ works for every aspect ratio. On squares this construction realizes Beregovsky's lower bound. De Wouters d'Oplinter described the diagonal method and anticipated the rectangular perimeter term in Conjecture 6.3.5. Its proposed lower expression is $`\lfloor(2hw+2)/3\rfloor-2\lfloor(h+w-8)/3\rfloor+2`$. The constants proved here follow from the explicit turns below. Beluhov used the same infinite diagonal pattern to prove $`T(h,w)=2hw/3+O(h+w)`$. [Beregovsky, OEIS A331968](https://oeis.org/A331968) · [de Wouters d'Oplinter, thesis, printed p. 149](https://depot-e.uqtr.ca/id/eprint/7700/1/031015002.pdf#page=162) · [Beluhov, §8, grid graphs](https://ecajournal.haifa.ac.il/Volume2023/ECA2023_S2A16.pdf#page=21)

## Two staircase arms

Transpose the board if needed so that $`h\le w`$. Put $`R=h-1`$, $`C=w-1`$, $`D=C-R`$, $`p=\lfloor h/3\rfloor`$ and $`q=\lfloor w/3\rfloor`$. A cell is $`(i,j)`$ with $`0\le i\le R`$ and $`0\le j\le C`$.

In the region $`j>i`$, take $`q`$ bands. Band $`k`$, for $`0\le k<q`$, consists of all cells satisfying $`j-i\in\{d,d+1\}`$, with $`d=1+3k`$. In increasing order of $`i+j`$, each band is an induced staircase starting at $`(0,d)`$. Its other endpoint is $`(R,R+d+1)`$ on the bottom side if $`d<D`$, and $`(C-d,C)`$ on the right side if $`d\ge D`$. Bands have a vacant diagonal between them.

Start band $`0`$ at $`(0,1)`$. Join band $`k`$ to band $`k+1`$ at their bottom or right endpoints when $`k`$ is even, and at their top endpoints when $`k`$ is odd. Thus each internal band uses opposite ends for its two joins. All deletions described below are measured on the original, untrimmed bands. At each join put $`A`$ for band $`k`$ and $`B`$ for band $`k+1`$.

* **Top.** Delete the first three cells of $`A`$ at its top end. Add $`(0,d+2)`$ between the new end $`(1,d+2)`$ of $`A`$ and the top end $`(0,d+3)`$ of $`B`$.
* **Right to right, $`d\ge D`$.** Set $`a=C-d`$. Delete the final three cells of $`A`$ at its right end. Add $`(a-2,C)`$ between the new end $`(a-2,C-1)`$ of $`A`$ and the right end $`(a-3,C)`$ of $`B`$.
* **Bottom to bottom, $`d+3<D`$.** Set $`b=R+d+1`$. Delete the final three cells of $`B`$ at its bottom end, namely $`(R,b+3),(R,b+2),(R-1,b+2)`$. Add $`(R,b+1)`$ between the bottom end $`(R,b)`$ of $`A`$ and the new end $`(R-1,b+1)`$ of $`B`$.

Each of these joins costs two cells. If $`d<D\le d+3`$, let $`u=D-d`$. The bottom endpoint of $`A`$ and the right endpoint of $`B`$ approach the bottom-right corner. All three possible configurations are given in the table. The final column counts the change from the two unjoined bands.

| $`u`$ | Deleted cells | Added cell | Its two retained neighbours | Change |
|---:|---|---|---|---:|
| 1 | $`(R,C),(R,C-1)`$ of $`A`$ | $`(R-1,C)`$ | $`(R-1,C-1),(R-2,C)`$ | $`-1`$ |
| 2 | none | $`(R,C)`$ | $`(R,C-1),(R-1,C)`$ | $`+1`$ |
| 3 | $`(R,C),(R-1,C)`$ of $`B`$ | $`(R,C-1)`$ | $`(R,C-2),(R-1,C-1)`$ | $`-1`$ |

Every added cell has $`j-i=d+2`$, so it can meet only $`A`$ and $`B`$. In the three same-side cases one additional neighbour is outside the board and the other is a deleted cell. The same check applies in rows 1 and 3 of the table. In row 2 the corner has only the two displayed neighbours. Added cells at different joins have differences at least three apart, so they never meet.

The trims leave the required band ends intact. Every nonfinal bottom-ending band has $`2h\ge8`$ cells, and every nonfinal right-ending band has $`2(w-d)-1\ge9`$. Each end loses at most three, leaving the path between the new ends. The first band keeps its top entry. The last band has $`d=3q-2\ge D`$ because $`h\ge4`$ and $`s\le2`$. An incoming join can trim it only in row 3 of the table, where $`d`$ for this last band equals $`D`$ and its original length is $`2h-1\ge7`$. This also covers the last bands of length three or five, which need no trimming. When $`q=1`$ there are no joins within the arm. We have obtained one induced path in $`j>i`$ starting at $`(0,1)`$.

Construct the positive arm on the $`h\times h`$ square and transpose it into $`i>j`$ to give the other arm, with $`p`$ bands and entry $`(1,0)`$. The two open regions have no edge between them. Join the entries through $`(0,0)`$, whose only two board neighbours are those entries. The union is one induced path.

## Length

Let $`A_0`$ be the number of cells with $`j-i\not\equiv0\pmod3`$. Write $`h=3p+r`$ and $`w=3q+s`$. The numbers of rows and columns in residue class $`a\in\{0,1,2\}`$ are $`p+\mathbf{1}_{a<r}`$ and $`q+\mathbf{1}_{a<s}`$. Their products, summed over $`a`$, count the complementary cells. Hence

$$
A_0=\frac{2hw+rs}{3}-\min(r,s).
$$

The chosen bands cover these $`A_0`$ cells except for the top-right singleton when $`s=2`$ and the bottom-left singleton when $`r=2`$. Indeed, the next omitted positive band would start at $`d=3q+1`$, which is at most $`C`$ precisely when $`s=2`$, in which case $`d=C`$. Apply the same argument to the transposed triangle.

There are $`(p-1)+(q-1)`$ joins within the two arms. Each costs at most two, and joining the two arms adds one cell. The resulting length $`L`$ satisfies

$$
L\ge A_0-\mathbf{1}_{r=2}-\mathbf{1}_{s=2}-2(p+q-2)+1 .
$$

Multiplying by three gives the stated matrix, with

$$
K_{r,s}=15+rs-3\min(r,s)+2(r+s)-3\mathbf{1}_{r=2}-3\mathbf{1}_{s=2}.
$$

If an even-indexed join passes from bottom to right, the path has an additional $`1,3,1`$ cells above this last lower bound for $`L`$ when $`u=1,2,3`$, respectively. Otherwise the stated lower bound for $`L`$ is attained by the construction. In particular $`D=0`$ on a square, giving $`3L=2h^2-4h+15+2\mathbf{1}_{h\equiv1\pmod3}`$. The [square construction](grid-snakes-diagonal-family.md) counts independent modifications at that length.
