# The least recurrence order for square-grid snake counts

**English** · [简体中文](grid-snakes-recurrence-order.zh-CN.md)

Let $`T_n`$ be the greatest number of cells inducing a path on the $`n\times n`$ grid. For each fixed integer $`d\ge0`$, let $`M_d(n),F_d(n),S_d(n)`$ count the placements, congruence classes, and congruence classes with a nonidentity symmetry at length $`T_n-d`$. An eventual recurrence of order $`k`$ is a monic constant-coefficient relation of degree $`k`$ in the forward shift, valid for all sufficiently large $`n`$.

**Theorem.** For each of the three full sequences in $`n`$, the least eventual recurrence order is $`\Theta(d+1)`$ as $`d\to\infty`$. The same holds for $`M_d(6m+r)`$ and $`F_d(6m+r)`$ on every residue $`r`$. Some residues for $`S_d`$ are eventually zero. Throughout the proof $`d`$ is held fixed while the board size grows.

## Local changes with boundedly many preimages

After deleting the outer ten layers, a placement differs from a unique diagonal template in at most $`K_d`$ cells, for some constant $`K_d`$. Tile this core from a fixed corner with disjoint $`28\times28`$ squares, dropping the remainder. At least $`\lfloor(n-20)/28\rfloor^2-K_d-2`$ tiles contain neither a discrepancy nor a path endpoint. In any such tile the six-terminal lemma reconnects three consecutive staircase bands inside its $`26\times26`$ window, preserves the path and its endpoints, and removes exactly eight cells in net. Choose the first legal reconnection in a fixed order. It places a cell on a previously vacant template diagonal. [Common template](grid-snakes-second-term.md) · [Six-terminal lemma and tile coordinates](grid-snakes-bulk-switches.md)

The output still differs from the input template in at most $`K_d+16`$ core cells. Different templates disagree on a positive fraction of the core, so for large $`n`$ the output has that same unique template. Each possible edited tile contains an output discrepancy, and restoring the template on that tile recovers the entire input. There are at most $`K_{d+8}`$ possible tiles. Thus, with $`c_d\gt 0`$,

```math
M_{d+8}(n)\ge c_d n^2 M_d(n).
```

For a symmetric placement use whole tiles in a square of side $`n/100`$ centered at $`(n/7,n/3)`$. This region has distance proportional to $`n`$ from each of its seven nonidentity board images. For large $`n`$ a fixed-deficit symmetric path spans the board, is noncollinear and has odd length. Its unique nonidentity symmetry $`\tau`$ reverses it and fixes its middle vertex. Its template is $`\tau`$-invariant. The quotient path runs from the middle vertex to the orbit of the endpoints. A clean tile disjoint from the endpoints projects its three band portions injectively to that quotient because the tile is disjoint from its image. The six-terminal lemma applies there. Make the chosen change in the tile and its image under $`\tau`$. The two changes are separated, so their induced edges give precisely the prescribed quotient path. Away from the middle vertex the projection is locally bijective. Every lifted vertex can therefore follow the quotient path to the unique middle vertex, proving connectivity. The endpoints and degrees are preserved as required for a path. [Symmetry at fixed deficit](grid-snakes-square-recurrence.md)

This change costs sixteen cells. The output determines its unique symmetry and template. Specifying one discrepant tile in the chosen region recovers both edited tiles and the input. Double counting as above gives the same inequality for symmetric placements with $`d+16`$ on the left. Each symmetric shape has four placements in its full bounding square, so for some $`c'_d\gt 0`$,

```math
S_{d+16}(n)\ge c'_d n^2 S_d(n).
```

## Pole orders on six-step progressions

Let $`\rho\in(60,61)`$ be the root of $`t^4-57t^3-188t^2-164t+16`$. On every progression $`n=6m+r`$ and for $`d\ge1`$, the counts $`M_d,F_d`$ have six-step exponential rate $`\rho^2`$. At this radius $`\rho^2`$ is the unique characteristic root of the sector-product spectrum. Thus either count is asymptotic to $`c m^j\rho^{2m}`$ for some $`c\gt 0`$ and integer $`j\ge0`$. Their exponents agree since $`M_d/8\le F_d\le M_d`$. The switch inequality forces $`j_{d+8,r}\ge j_{d,r}+2`$. Consequently the generating functions in $`m`$ have a pole at $`\rho^{-2}`$ of order at least $`1+2\lfloor(d-1)/8\rfloor`$. [Six-step counting and attained rates](grid-snakes-square-recurrence.md) · [Sector spectrum](grid-snakes-sector-spectrum.md)

Write $`Y_n`$ for the maximum length of a symmetric snake and $`h_r`$ for the eventual gap $`T_n-Y_n`$ on residue $`r`$. A fixed deficit on that residue has symmetric shapes eventually exactly when $`d\ge h_r`$ and $`d\equiv h_r\pmod2`$. On this support one sector is free, with six-step growth rate $`\rho`$ and a unique characteristic root of that modulus. The paired switch therefore gives a pole at $`\rho^{-1}`$ of order at least $`1+2\lfloor(d-h_r)/16\rfloor`$. In particular $`h_1=4`$ supplies a supported residue for every even $`d\ge4`$, and $`h_4=5`$ supplies one for every odd $`d\ge5`$. [Symmetric maximum](grid-snakes-symmetric-maximum.md) · [Exact length corrections](grid-snakes-residue-four.md) · [Symmetric counts](grid-snakes-square-recurrence.md)

A recurrence of order $`k`$ on all side lengths represents each six-step subsequence by the sixth power of a $`k\times k`$ companion matrix. Its generating function can have no pole of order greater than $`k`$. The preceding pole bounds give the claimed linear lower orders. Conversely the explicit common annihilator on the six progressions has degree $`O(d+1)`$. Substituting the sixth power of the full-sequence shift gives the same order bound on all side lengths. [Common recurrence](grid-snakes-square-recurrence.md)
