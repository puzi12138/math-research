# Counting square-grid snakes from the connections at two board sides

**English** · [简体中文](grid-snakes-sector-spectrum.zh-CN.md) · [Sector recurrence certificate](verify_sector_spectrum.py) · [Boundary block certificate](arm_witnesses.py)

Let $`T_n`$ be the maximum length in cells of an induced path on the $`n\times n`$ grid. Write $`q=\lfloor n/3\rfloor`$ and $`H_n=2q(2n-3q-2)+11+\mathbf{1}_{3\mid n}`$. The four-corner construction gives a snake of length $`H_n`$ for every $`n\ge15`$, and $`T_n-H_n`$ stays bounded. At this specified length the number $`F_H(n)`$ of shapes up to translation, rotation and reflection satisfies

```math
\lim_{n\to\infty} F_H(n)^{1/n}=\rho^{1/3}=3.91855546477\ldots ,
\qquad \rho^4-57\rho^3-188\rho^2-164\rho+16=0,\quad 60\lt \rho\lt 61 .
```

At any fixed deficit $`D\ge0`$, the number $`F_D(n)`$ of shapes of length $`T_n-D`$ satisfies $`F_D(n)\le C_D n^{K_D}\rho^{n/3}`$ for constants $`C_D,K_D`$. This upper bound applies to the true maximum length. The lower bound attaining the base $`\rho^{1/3}`$ counts placements of length $`H_n`$. [Four-corner lower bound](grid-snakes-improved-corners.md) · [Uniform perimeter and interior structure](grid-snakes-second-term.md)

## Exact transfer across an interval of diagonals

Fix the direction of the interior staircase pattern. A run without a marked column consists of two opposite ends of the same staircase strands, next to the corresponding two board sides. At each end read seven outward rows and retain the next inward row for the degree constraints. The inner ends of corresponding segments are joined along an unmodified diagonal strand. The outermost row is bit zero of an eight-bit mask. A cut state records the period-three phase and a pair of consecutive masks on each side. The full graph, including both possible orientations of each boundary word before testing the inner degree, has 666 states and 677 single-column arcs. In a segment retain its initial and final cut states and the pairing of **all** selected edges crossing its two outer cuts. Each component joins exactly two exposed ends. Concatenating two segments identifies their common ends, and a closed component is rejected. All of these rules use integer data. [Sector construction and finite transfer](verify_square_period_six.py)

Put

```math
Q(t)=t^2-28t-16,\qquad R(t)=t^4-57t^3-188t^2-164t+16,\qquad
G(t)=(t-4)Q(t)^2R(t).
```

For any fixed start, final state and complete pairing, let $`u_m`$ count the words of length $`6m`$. With $`E u_m=u_{m+1}`$, the **smallest common annihilator** of all of these sequences, starting at $`m=0`$, is $`t^3G(t)`$. Thus $`G(E)u_m=0`$ whenever $`m\ge3`$. The same eventual relation holds for the counts of length $`6m+r`$ with any fixed $`0\le r\lt 6`$. Indeed one can fix each of the finitely many raw length-$`r`$ prefixes and compose its pairing with each suffix signature. This is a linear operation on the vector of all suffix counts. The fact that $`r=0`$ is included preserves minimality for the joint collection.

Here is an integer verification of minimality. For each of the 666 starts, append six columns at a time and keep the accumulated pairing from its initial cut to the current cut. This yields a weighted finite matrix $`M`$ for that start. The coordinates of $`e,eM,eM^2,\ldots`$, where $`e`$ selects the initial identity pairing, count exactly the prescribed words. Use division-free row elimination, cancelling integer common factors, until the first linear dependence. It is the monic annihilating polynomial of least degree for the complete count vector. Taking the least common multiple over all starts gives the factor multiplicities

```math
\begin{array}{c|rrrr}
\text{factor}&t&t-4&Q&R\\ \hline
\text{maximum multiplicity}&3&1&2&1 .
\end{array}
```

Exactly 300 starts have finite support on this six-step sampling. The test includes every cut phase. It requires only the Python standard library. [First-dependence certificate](verify_sector_spectrum.py)

Among the recurrent six-column boundary pairs, the two local six-step clocks can be in phase or offset by three. In phase, the nonzero eigenvalues come from $`Q`$, with positive root $`g=14+2\sqrt{53}`$. With offset three they come from $`t-4`$ and $`R`$. Direct decomposition by strongly connected component gives recurrent sizes and characteristic polynomials $`4:t^2Q`$, $`2:t(t-4)`$ and $`28:t^{24}R`$. Each such component has a self-loop. At a cut at which the first side lies in its three-state cyclic class, there are 36 possible starts. For either reversed description of the diagram, 117 initial-to-final signatures have exponential rate $`g`$, 48 have rate $`4`$, and 1479 have rate $`\rho`$. The remaining signatures counted in these reachable graphs have finite support. These are rates per six columns, with a possible polynomial factor for the repeated factor $`Q`$. In the fixed coordinate orientation for the physical bulk template, the additional sector states outside the compatible recurrent orientation cannot contribute further eigenvalues. The full 666-start certificate checks this directly.

## Upper bound for every fixed deficit

The common-phase and boundary estimates imply that, at fixed deficit, one can specify the template, all exceptional interior cells, the endpoints and the positions of the boundedly many exceptional boundary arcs in $`n^{O_D(1)}`$ ways. After removing a bounded number of additional columns near corners, endpoints, exceptions and run ends, separate the grid by the signed diagonal difference $`j-i`$. Both signs give sectors. In each uninterrupted interval the two boundary words have the same period-three interior pattern and are joined by pure staircase strands; their eligible pairs of fillings are counted by the sector transfer above. Cuts at the marked positions preserve the full external pairing. The total length in columns of these two sectors is at most $`2n+O_D(1)`$. There are only $`O_D(1)`$ intervals. [Interior phase and exceptional cells](grid-snakes-second-term.md) · [Reconstruction and cut encoding](grid-snakes-square-counts.md)

All roots of $`Q`$ and $`t-4`$ have modulus smaller than $`\rho`$. Direct substitution gives $`R(60)=-38624`$ and $`R(301/5)=4349216/625\gt 0`$. Take a root $`60\lt \rho\lt 301/5`$. The quotient by $`t-\rho`$ is $`t^3+(\rho-57)t^2+(164/\rho-16/\rho^2)t-16/\rho`$. For $`|t|\ge4`$, the sum of the absolute values of its last three terms divided by $`|t|^3`$ is bounded above by $`[16(16/5)+4(164/60)+16/60]/64=39/40\lt 1`$. This puts its other three roots inside the circle of radius four and proves that $`\rho`$ is simple. The recurrence now bounds a sector of $`\ell`$ columns by $`O((1+\ell)^K\rho^{\ell/6})`$ for an absolute $`K`$. Summing over the polynomially many exceptional specifications and multiplying the bounded number of interval counts gives the stated upper bound. Since $`T_n-H_n`$ lies in a fixed finite set of deficits, the same bound, with fixed constants, applies at length $`H_n`$.

## An attained base at the prescribed length

An arm of the four-corner construction is contained in $`D_L=\{(x,y):x,y\ge0,\ x+y\le L\}`$. In either type of square let $`L_u,L_l`$ be the parameters of the two arms, so $`L_u+L_l=2n-4`$. On the two sides of one arm use $`m=\lfloor(L-25)/6\rfloor`$ blocks of six columns, for $`L\ge25`$. The first side reads from $`y=L-11`$ toward smaller $`y`$ and the other from $`x=L-14`$ toward smaller $`x`$. Only inward depths $`0,\ldots,5`$ are edited. Hence the corner patches, the ends and all intervening staircase strands are fixed. The old boundary words are the repeated word $`(183,109,219,182,108,216)`$, starting at the indicated cuts. This follows by reading the two consecutive diagonals with sums $`L-3k,L-3k-1`$ and their alternating joins. [Arm in triangle coordinates](grid-snakes-improved-corners.md)

For this explicit family use the following three states at six-column boundaries:

```math
A=(216,183),\qquad B=(221,181),\qquad C=(221,183).
```

The letters $`p,q`$ denote the inner ports in columns 1 and 4. $`L_i,R_i`$ are the left and right crossing edges at depth $`i`$.

| Start and end | Number | Complete local pairing |
|---|---:|---|
| $`AA`$ | 7 | $`pL_4,\ qR_4`$ |
| $`AB,AC`$ | 2 each | $`pL_4,\ qR_0,\ R_2R_4`$ |
| $`BA`$ | 7 | $`pL_4,\ qL_2,\ L_0R_4`$ |
| $`BB,BC`$ | 2 each | $`pL_4,\ qL_2,\ L_0R_0,\ R_2R_4`$ |
| $`CA`$ | 1 | $`pL_4,\ qR_4,\ L_0L_2`$ |

A block from $`X`$ to $`Y`$ has $`22+\mathbf{1}_{Y\ne A}-\mathbf{1}_{X\ne A}`$ cells in its outer six rows. Along a word from $`A`$ to $`A`$ the differences telescope, preserving the total area. The verifier gives the 23 mask words with prescribed start and end states and checks every listed pairing. Distinct fillings can be read from the board, because every cut state is the actual pair of consecutive masks. [Block masks and geometric checks](arm_witnesses.py)

The shift of three columns between the two sides moves the strand index by one. In block $`i`$ starting from zero the four ports $`p,q`$ on the first and second side correspond respectively to diagonal strands numbered $`(2i,2i+1)`$ and $`(2i+1,2i+2)`$. At the initial cut, strand 0 attaches to the second side’s depth-4 port, leaving the first side’s depth-4 port as the arm’s exterior entry. At the final cut the first side's depth-4 port attaches to strand $`2m`$, and the second side’s depth-4 port is the exterior exit. These connections follow by noting that in an unchanged $`AA`$ block the earlier inner port connects left and the later one right.

The state keeps the two current cut states and the complete pairing of the exposed ends. In each paired block glue the previous outstanding strand to the first side’s $`p`$, glue its $`q`$ to the second side’s $`p`$, and keep the latter side’s $`q`$ as the new outstanding strand. Reject a cycle immediately. At the final cut require both side states to be $`A`$ and apply the stated final connection. This leaves a single open component precisely when no cycle was closed. The resulting weighted transfer has 18 reachable states and one accepting state. For example the pair of state words $`AAA,ABA`$ creates a closed component in two blocks. Thus choices on the two sides require the pairing test.

Writing $`a_m`$ for the number of accepted fillings gives

```math
\begin{aligned}
(a_0,a_1,a_2,a_3)&=(1,49,2797,168429),
\\ a_m&=57a_{m-1}+188a_{m-2}+164a_{m-3}-16a_{m-4}\qquad(m\ge4),
\\ \sum_{m\ge0}a_m z^m&=\frac{1-8z-184z^2-376z^3}{1-57z-188z^2-164z^3+16z^4}.
\end{aligned}
```

Computing 22 terms from the 18-state integer matrix gives 18 consecutive zero remainders for the displayed recurrence. Cayley–Hamilton proves the identity for all $`m`$. The numerator is positive on $`[0,1/60]`$, so $`a_m=\Theta(\rho^m)`$. The two arms vary independently, giving $`a_{\lfloor(L_u-25)/6\rfloor}a_{\lfloor(L_l-25)/6\rfloor}=\Omega(\rho^{n/3})`$ placements of length $`H_n`$. Their bounding box remains the full square, since the fixed end chambers meet its sides. At most eight of these placements define the same shape. Combined with the upper bound, this proves the claimed exponential base. [Paired-arm transfer](arm_wiring.py) · [Integer recurrence and whole-board checks](arm_witnesses.py)
