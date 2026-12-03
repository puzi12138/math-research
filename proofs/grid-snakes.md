# Counting longest snakes on a square grid up to symmetry

**English** · [简体中文](grid-snakes.zh-CN.md)

A longest snake on an $11\times11$ board occupies **77 cells**. Counting shapes up to translation, rotation, and reflection gives **297 shapes**, of which **6** have a nonidentity symmetry. On a $12\times12$ board, the corresponding results are **92 cells, 144 shapes, and 0 symmetric shapes**.

| Board | Cells in a longest snake | Placements on the board | Shapes up to symmetry | Symmetric shapes |
|---|---:|---:|---:|---:|
| $11\times11$ | 77 | 2352 | **297** | **6** |
| $12\times12$ | 92 | 1152 | **144** | **0** |

The maximum lengths and placement counts are available in public tables and reproduced by the third program below. As checked on November 30, 2026, both tables counting shapes up to symmetry ended at $n=10$. A search found no published values for their $n=11$ and $n=12$ terms. [Maximum lengths, A331968](https://oeis.org/A331968) · [Placement counts, A331986](https://oeis.org/A331986) · [Shape counts, A332920](https://oeis.org/A332920) · [Symmetric shape counts, A332921](https://oeis.org/A332921)

![A 77-cell snake invariant under a 180° rotation. A dark green line connects consecutive cells, and brown dots mark the endpoints.](../figures/grid-snake-11.png)

*Figure 1. A 77-cell longest snake on an* $`11\times11`$ *board. A 180° rotation about the center of the board swaps the snake's endpoints.*

## Snakes and board symmetries

Represent a cell by coordinates $`(x,y)\in\{0,\ldots,n-1\}^2`$. Two cells are adjacent when they share an edge, which is equivalent to a Manhattan distance of 1. A snake is a set of cells whose adjacency graph is an undirected path. When these cells are visited along the path, only consecutive cells may share an edge. Length is measured in cells. Either direction of traversal describes the same placement.

Let $T(m,n)$ be the maximum number of cells in a snake inside an $m\times n$ rectangle. The known values $T(10,11)=71<77$ and $T(11,12)=86<92$ imply that every longest snake fills the bounding square in both dimensions. A snake with a smaller bounding rectangle would fit on a board with one row or column removed and would violate the corresponding bound. A grid isometry taking one longest snake to another must carry the bounding square to itself. It therefore suffices to consider the eight symmetries of the square. [Tong Niu's preprint, Table 2](https://arxiv.org/html/2611.26640v1#S3.T2)

## From fixed placements to shape counts

A path with at least two cells has two automorphisms. One fixes every cell, and the other swaps the endpoints and reverses the path. Every nonidentity board symmetry fixes at most $n$ individual cells, and the longest snakes here contain more than $n$ cells. Thus a nonidentity symmetry preserving a longest snake must reverse the path. There is at most one such symmetry, since the composition of two distinct reversals would fix every cell. Quarter-turns are impossible because applying a quarter-turn twice would make a half-turn fix every cell.

Write $M$ for the number of longest placements on the board. Let $a,d,h$ be the counts fixed by one axial reflection, one diagonal reflection, and a half-turn, respectively. The two axial reflections have the same count since rotating the board by 90° pairs their fixed placements. The same argument applies to the two diagonals. Thus $F=2a+2d+h$ is the number of placements with a nonidentity symmetry. By orbit–stabilizer, the symmetric placements form orbits of size four, and the others form orbits of size eight. Hence

```math
\#\text{all shapes}=\frac{M-F}{8}+\frac F4=\frac{M+F}{8},
\qquad
\#\text{symmetric shapes}=\frac F4.
```

This gives the Burnside calculation for the problem. It remains to count the placements fixed by the three types of symmetry. [Burnside's lemma and orbit sizes](https://www.math.toronto.edu/~herzig/burnside.pdf)

## Exhaustive enumeration of fixed placements

Let $`g`$ be one of the nonidentity symmetries with $`g^2=1`$. When $`g`$ preserves a snake, it swaps the $`i`$th cell from one end with the $`i`$th cell from the other. Group the cells into these symmetric counterparts.

- For odd length $L$, the center group $C$ is the unique middle cell, fixed by $g$.
- For even $L$, the center group $C$ is the pair of adjacent cells swapped by $g$ at the middle edge.
- Every other group is a pair of nonadjacent cells swapped by $g$. An edge within such a pair would introduce an extra edge between the two arms.

For a specified center group $C$, define $E(u,v)$ as the number of grid edges between distinct groups $u$ and $v$. A valid sequence begins at $C$ and has $k=\lceil L/2\rceil$ distinct groups, ordered from the center outward. Consecutive groups satisfy $E(u,v)=2$. Nonconsecutive groups satisfy $E(u,v)=0$. Conversely, any group sequence satisfying these conditions gives a snake. Between two pairs the two edges must be swapped by $g$, so they join the cells in a one-to-one matching. At a singleton center one edge joins each arm. For even length the middle edge lies inside $C$. Together these edges give one path, with no extra adjacency. Each valid placement determines its center and the outward order uniquely, so it is counted once.

### Counting recurrence

Write $`D(t,A,r)`$ for the number of completions when $`t`$ is the current last group, $`A`$ is the set of available groups, and $`r`$ more groups must be appended. Define $`N_2(t)=\{u\mid E(t,u)=2\}`$ and $`N_+(t)=\{u\mid E(t,u)>0\}`$. Initially $`t=C`$, $`A`$ contains all eligible noncenter groups, and $`r=k-1`$. The recurrence is

$$
\begin{aligned}
D(t,A,0)&=1,\\
D(t,A,r)&=\sum_{u\in A\cap N_2(t)} D\bigl(u,A\setminus N_+(t),r-1\bigr),\qquad r>0.
\end{aligned}
$$

Once a group $u$ follows $t$, it leaves the available set along with all other groups touching $t$. Any of those groups appearing later would introduce an extra edge. The implementation discards a branch if $A$ has fewer than $r$ members. It can also discard a branch if too few groups are reachable through $E=2$ edges, even when possible extra adjacencies further along the path are ignored. Having enough available and reachable groups is necessary for any valid completion. Summing over all eligible centers gives the number of placements fixed by $g$. [Group enumeration program](../code/grid_snakes_quotient.py)

### Enumeration results

| Board | One axial reflection $a$ | One diagonal reflection $d$ | Half-turn $h$ | $F$ |
|---|---:|---:|---:|---:|
| $11\times11$ | 0 | 0 | 24 | 24 |
| $12\times12$ | 0 | 0 | 0 | 0 |

The $11\times11$ board therefore has $(2352+24)/8=297$ shapes, including $24/4=6$ symmetric shapes. The $12\times12$ board has $1152/8=144$ shapes, all in orbits of size eight.

## Independent checks

The second program grows both arms directly on the original board. For even length it starts at the middle edge and follows the endpoint with the smaller grid index. For odd length it starts at a middle cell, chooses a pair adjacent to it, and uses the same rule to select an end to follow. At every step the candidate cell must share an edge with the tracked endpoint. Its image under $g$ extends the opposite endpoint. The program rejects a candidate that also touches the opposite endpoint and excludes internally adjacent pairs in advance. After a step, any cell touching either former endpoint leaves the available set. This ensures that a new cell makes only the required adjacencies to the current endpoints. The program checks that enough cell pairs remain reachable on each branch.

Each placement found is checked for length and symmetry. The program verifies that exactly two selected cells have degree 1 and every other selected cell has degree 2. It then traverses the path from one endpoint to the other and verifies that every selected cell was visited. It also verifies that the 24 placements fixed by a half-turn include Figure 1. Both Python programs agree on every new fixed-placement count. The group enumeration also reproduces the published total and symmetric shape counts on the $5\times5$ and $9\times9$ boards, giving $(8,2)$ and $(3,2)$. Both Python programs take the known maximum lengths as input. The group enumeration also takes the known raw placement counts $M$ as input. [Direct board enumeration program](../code/grid_snakes_direct.py) · [Published shape counts, A332920](https://oeis.org/A332920) · [Published symmetric shape counts, A332921](https://oeis.org/A332921)

### Recomputing maximum lengths and placement counts

The third program scans the board row by row from left to right, deciding whether to select each cell. The selected cells of a valid partial placement form disjoint paths, including singleton cells. When a cell is selected, it is adjacent to previously processed cells only above or to its left. The program adds every such edge. It rejects a choice that would give any cell degree 3 or close a cycle by joining the ends of one path through the new cell.

At a fixed scan position the frontier consists of the last processed cell in each column. The state records which of these cells are selected, their current degrees, and which pairs of frontier endpoints belong to the same path. An isolated selected cell is recorded separately. Unprocessed cells can meet the processed region only at the frontier, so the rest of each path is immaterial to future choices. Once a path loses all frontier cells that can receive another edge, it can no longer be extended. The state is discarded if another path remains. If the sealed path is the only one, the program records a complete placement with all remaining cells empty. An extra blank row flushes the frontier at the end. Each complete placement is counted at its unique sealing step.

At any scan position, partial placements with the same frontier state have exactly the same possible continuations. The program therefore keeps the largest number of selected cells for each state and sums the counts of placements that achieve that number. Applying the same rule to complete placements gives the maximum length and its exact placement count. This dynamic program reproduces $(77,2352)$ on the $11\times11$ board and $(92,1152)$ on the $12\times12$ board. It also checks $T(5,11)=37$, $T(5,12)=40$, $T(10,11)=71$, and $T(11,12)=86$. The peak frontier state counts on the two square boards are 132,035 and 394,242. [Dynamic program source](../code/verify_grid_totals.cs) · [PowerShell runner](../code/verify_grid_totals.ps1)

### Direct proof of asymmetry on the $12\times12$ board

Any nonidentity symmetry of a 92-cell snake must swap the two cells of the middle edge. A half-turn on this even board changes both coordinates. A diagonal reflection also cannot change just one coordinate. Neither type can therefore swap adjacent cells. Only the horizontal and vertical reflections remain. Consider the vertical reflection.

Every edge crossing the central seam is mapped to itself by the reflection. Whenever both of its cells are selected, it is an edge of the induced path. Path reversal fixes exactly one edge, the middle edge, so it is the only selected edge across the seam. A second selected cell in the seam-adjacent column would also be paired with its neighbor across the seam and create another crossing edge.

Deleting the middle edge leaves two arms of 46 cells each. Deleting the cell at the seam end of one arm leaves a 45-cell snake in a $5\times12$ rectangle. This contradicts $T(5,12)=40$. Thus no 92-cell snake on the $12\times12$ board has a nonidentity symmetry. [Rectangle bound, Tong Niu's Table 2](https://arxiv.org/html/2611.26640v1#S3.T2)

## Reproduction

From the notes directory, run the following commands. The Python scripts use the standard library and require Python 3.10 or later. The PowerShell runner compiles the C# program. Each script reports an error if its computed results differ from the expected counts.

```bash
python code/grid_snakes_quotient.py
python code/grid_snakes_direct.py
pwsh -NoProfile -File code/verify_grid_totals.ps1
```
