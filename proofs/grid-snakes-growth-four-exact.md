# The exact growth rate of longest shapes for side four modulo six

**English** · [简体中文](grid-snakes-growth-four-exact.zh-CN.md) · [Integer verifier](verify_growth_four_exact.py)

Let $`F_0(n)`$ count longest induced paths in the $`n\times n`$ square, up to translations, rotations and reflections. Write $`g=14+2\sqrt{53}`$ and let $`\rho`$ be the root of $`R(t)=t^4-57t^3-188t^2-164t+16`$ in $`(60,61)`$. Then

```math
\lim_{m\to\infty} F_0(6m+4)^{1/(6m+4)}=(g\rho)^{1/6}.
```

The same limit holds for placements. The four-corner phase bound gives $`F_0(n)\le Cn^K(g\rho)^{n/6}`$ on this class. On every ordinary interval, at least one sector has equal six-step labels on its two sides. We construct longest paths that realize the quadratic and quartic growth rates simultaneously. The corresponding rate at side one modulo six is $`\rho^{1/3}`$. [Upper bounds on both classes](grid-snakes-growth-split.md)

## A square of side forty and its cuts

Take the known extension of the size-sixteen witness to side forty. Replace its top five rows by the following forty column masks, with the top cell in the least significant bit.

```text
30  3 29 21 13 27 22 13 11 26  3 29 21 13 11 26  3 29 21 13
11 26  3 29 21 13 27 22 13 27 22 12 24 23 13 11 26  3 29 23
```

The result contains 1026 cells and its endpoints are $`(0,7),(0,28)`$. Direct inspection of all grid edges gives degree two at every other occupied cell and one connected component. After removing the seven outer layers, the occupied core cells are exactly those with $`j-i\not\equiv0\pmod3`$. [Original witness and extension rule](grid-snakes-residue-four.md)

Put $`N=n-1`$. In the positive sector read the top and right faces at $`(i,j)=(y,x),(N-x,N-y)`$, respectively, and transpose both coordinates for the negative sector. Choose the interval $`18\le x\lt 24`$, retaining the seven outer cells $`0\le y\lt 7`$ of each face as variables. Whenever $`(6,x)`$ and $`(7,x)`$ are both occupied, the core staircase on difference lines $`x-7,x-6`$ connects the same $`x`$ on the two faces. Contract that staircase to an edge, and likewise in the negative sector. Each cut state records the two consecutive masks through depth seven on each face. The two starting states are $`(0,(221,181),(219,178))`$ and $`(0,(219,178),(219,182))`$, where the first coordinate is $`x\bmod3`$. Both return to their starting state after six columns.

Label each left port in a sector by $`7s+y`$, where $`s=0,1`$ names its face. Add 32 at the right cut. When joining the sectors, add 100 to every negative-sector port. Label the original endpoints 200 and 201. Remove both six-column pieces and their core staircases from the square. Tracing the remaining paths gives the following ten exterior pairs.

```text
(0,200) (2,4) (8,104) (11,101) (32,34) (36,43)
(40,201) (108,111) (133,140) (136,143)
```

Prescribe the following two matchings inside the sectors. The second row uses local port numbers, before adding 100.

```text
(0,2) (4,11) (8,32) (34,36) (40,43)
(1,33) (4,11) (8,36) (40,43)
```

Together these three lists make a single path from 200 to 201 through all ports. The positive-sector matching matters here. Keeping the matching from the starting board gives a smaller family.

## Extension and enumeration

Replace each six-column interval by $`6k`$ columns with the prescribed cut states and matching, admitting only words with no closed component. The new side is $`n=34+6k`$. Retain the four face prefixes and shift the suffixes by $`6(k-1)`$. At a corner, overlapping descriptions within the seven-layer frame move together. Fill the entire inner square with the pure template. Each ordinary positive-difference staircase has its two outer contacts at the same time on the top and right faces. The retained staircases move with their ports, with only the lengths of the subdivided edges changing. The two cuts separate the retained tracks from the inserted tracks. The short tracks at the far corners and the frame near difference zero keep their original incidences. Consequently the ten exterior pairs apply for every $`k\ge1`$. Every induced adjacency is accounted for by a sector, a retained piece, or their common cuts, and the glued graph is a path. [Staircase contraction and full cut matchings](grid-snakes-six-step-onset.md)

Increasing the interval by six adds $`8n-88`$ occupied cells to the pure core of side $`n-14`$. Each of the four faces gains 26 cells by the side potential identity for fixed cut states. Thus every admissible pair of words gives $`(2n^2-4n+38)/3`$ cells, the exact maximum for $`n\equiv4\pmod6`$, $`n\ge112`$. Let $`b_k,a_k`$ count the prescribed positive- and negative-sector words. Both words can be read from the placement. The tight bounding box is the full square, so a shape accounts for at most eight placements. Hence

```math
F_0(34+6k)\ge b_k a_k/8\qquad(k\ge13).
```

The two generating functions are

```math
\sum_{k\ge0}b_k z^k=
\frac{2z^2(49+200z+180z^2-16z^3)}
{(1-4z)(1-57z-188z^2-164z^3+16z^4)},\qquad
\sum_{k\ge0}a_k z^k=\frac{z-14z^2-8z^3}{1-28z-16z^2}.
```

The verifier takes six columns per step and counts each word with its multiplicity for the given terminal state and complete matching. After restricting to states reachable from the start and able to reach the target, the two transfers have 47 and 61 states, respectively. Multiplication of each scalar series by its displayed denominator gives the displayed numerator, followed by at least as many verified zero coefficients as there are states. Past the degree of the denominator, these coefficients are a scalar output of the same integer matrix. Cayley–Hamilton therefore gives zero at all later indices. [Exact calculations](verify_growth_four_exact.py)

The numerators are positive at $`1/\rho`$ and $`1/g`$, respectively, and the positive pole is simple and unique on its circle in each case. For the quartic, Descartes' rule of signs together with $`R(1/20)\gt 0\gt R(1/10)`$ and $`R(60)\lt 0\lt R(61)`$ gives exactly two positive roots $`s,\rho`$, both simple. For $`u\ge4`$ we have $`R(-u)=u^4+u^2(57u-188)+164u+16\gt 0`$. If the remaining roots are nonreal, their squared modulus is $`16/(s\rho)\lt 16/3`$. Thus all three roots other than $`\rho`$ have modulus less than four. Partial fractions yield $`b_k\sim c\rho^k`$ and $`a_k\sim c'g^k`$ for positive constants $`c,c'`$. Combining the lower and upper bounds proves the limit along the full residue class.
