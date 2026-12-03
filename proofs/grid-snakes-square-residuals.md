# Six exact corrections for longest square-grid snakes, their symmetries and counts

**English** · [简体中文](grid-snakes-square-residuals.zh-CN.md)

Choose cells of an $`n\times n`$ square so that their edge-adjacency graph is an induced path. Let $`T_n`$ be the greatest possible number of cells and put $`r=n\bmod6`$. For every $`n\ge555`$,

```math
T_n=(2n^2-4n+q_r)/3.
```

The third column gives the first side covered by the proof on each progression. The last side these six bounds leave uncovered is 554, so 555 is a sufficient common onset. The formula gives $`T_{n+6}-T_n=8n+16`$. The correction has least eventual period six because the values on residues one and three differ, as do those on one and four.

| $`r`$ | $`q_r`$ | First covered side | Eventual symmetry deficit $`h_r`$ |
|---:|---:|---:|---:|
| 0 | 39 | 24 | 8 |
| 1 | 35 | 181 | 4 |
| 2 | 33 | 560 | 4 |
| 3 | 39 | 21 | 8 |
| 4 | 38 | 112 | 5 |
| 5 | 36 | 161 | 5 |

## Length bounds and constructions attaining them

**Residues zero and three.** The seeds on sides 27 and 30 have 463 and 573 cells. Insert six columns on all four sides. Contracting each two-diagonal interior staircase to one edge between its sides exposes every port of an inserted block. The first simultaneous insertion gives a path on the full board. Each block composes with itself without changing any port pairing or closing a component, so it can be repeated arbitrarily often. The outer seven layers gain 104 cells, the core gains $`8n-88`$, and the total gain is $`8n+16`$. The eight-row bound gives $`3T_n-2n^2+4n\le42`$. On multiples of three, the only correction above 39 is 42. Equality would force every corner to attain its calibrated price. The only admissible positive-slope phase forces an excluded negative-slope phase at the next corner. Side 21 uses two incoming and three outgoing steps in a separate calibration. Side 24 uses three on both sides. This gives $`T_{21}=279`$ and $`T_{24}=365`$. [Proof, seeds and corner certificates for multiples of three](grid-snakes-residues-zero-three.md)

**Residues one and four.** The six-phase corner bound gives 35 on residue one and an upper bound of 38 on residue four. The four-corner construction attains the first bound. Extending Yi Yang's side-16 example by six layers at fixed ports attains the second. [Six-phase upper bounds](grid-snakes-square-explicit-phase.md) · [Residue-four construction and seed attribution](grid-snakes-residue-four.md)

**Residue two.** Earlier bounds leave 33 and 36, and the four-corner construction attains 33. To attain 36, the number $`u`$ of unpaid vacant edges in the eight-row accounting is at most three, and the four corner charges must sum to at most $`118-2u`$. Leaving 115 positions at either end of a side gives 41 eight-step blocks for $`n\ge559`$. At most 40 are affected by unpaid edges, endpoints or positive slack, so each side has a compatible phase anchor. Charging the incoming and outgoing sides separately leaves only $`u=2`$. Propagation in 447 local systems of cell equations near an isolated unpaid edge leaves three possible depth-seven erasures. Accounting for the one allowed erasure in the 108 surviving allocations raises the minimum price to 126, above the budget of 114. Thus the correction is 33 from side 560 on this progression. [Residue-two upper bound and reproducible corner prices](grid-snakes-residue-two.md) · [Four-corner construction](grid-snakes-improved-corners.md)

**Residue five.** The 334-cell seed on side 23 has a core with a vacant main diagonal. Each two-diagonal staircase joins corresponding boundary positions, and the actual port pairings allow all four sides to grow simultaneously. Each six-layer extension gains $`8n+16`$ cells, yielding correction 36 for every $`n=23+6k`$. The phase upper bound rules out a longer path from side 161 on this progression. As a separate check, tracing complete grids on sides 4137, 4140 and 4139 gives paths with $`11\,404\,343`$, $`11\,420\,893`$ and $`11\,415\,374`$ cells, respectively. [Residue-five construction at all scales](grid-snakes-residue-five.md) · [Phase upper bound](grid-snakes-square-explicit-phase.md) · [Full-grid verifier](verify_square_residual_witness.py)

## Which deficits admit symmetric shapes?

Identify shapes up to translation, rotation and reflection. Let $`S_d(n)`$ count shapes with exactly $`T_n-d`$ cells and a nonidentity lattice symmetry. The number $`h_r`$ in the first table is the excess of $`T_n`$ over the symmetric maximum. For every $`n\ge589`$ and $`0\le d\lt T_n`$, put $`(j_0,j_1,j_2)=(42,40,34)`$. The following criterion is necessary and sufficient.

| Parity of the deficit | Condition for $`S_d(n)\gt 0`$ |
|---|---|
| $`d\equiv h_r\pmod2`$ | $`d\ge h_r`$ |
| $`d\not\equiv h_r\pmod2`$ | $`3d\ge2n+q_r-j_{n\bmod3}`$ |

The odd-length symmetric maximum is $`T_n-h_r`$. The even-length symmetric maximum is $`(2n^2-6n+j_{n\bmod3})/3`$. Removing a cell from each endpoint of either extremizer preserves its symmetry and produces every smaller positive length of the same parity. [The two symmetry maxima and endpoint trimming](grid-snakes-symmetric-maximum.md) · [Even-length symmetric maximum](grid-snakes-even-symmetry-exact.md)

For fixed $`d`$, the second row cannot apply once $`n\ge589`$ and $`2n\gt 3d+5`$. Thus all six symmetric counts vanish for $`d\le3`$. At $`d=4,6`$ the supported residues are one and two. At odd $`d\ge5`$ they are four and five, and at even $`d\ge8`$ they are zero, one, two and three. For every $`d\ge4`$ the support has least eventual period six. At the exact maximum there is an earlier bound: from side 301 every longest shape is asymmetric and has eight placements. For the central half-turn of an odd board the minimum deficits on residues one, three and five are 6, 10 and 5. Larger deficits of the same parity occur down to length one. [Asymmetry of longest shapes](grid-snakes-symmetric-peak.md) · [Odd-square half-turn maximum](grid-snakes-halfturn-maximum.md)

## Recurrences and growth rates

Let $`M_d,F_d,S_d`$ count placements, shapes up to congruence, and the symmetric shapes among them. For a fixed nonnegative integer $`d`$, let $`E`$ advance the side by six within a residue class and put $`\delta=42-q_r+3d`$. From $`n\ge1490+294\delta`$, the integer polynomials below annihilate the indicated sequences. The degrees of $`D_2`$ and $`Z`$ are 44 and 9, respectively. Their coefficients are specified by the fixed polynomials and root products in the linked proof.

| Sequence | Annihilator |
|---|---|
| $`M_d`$ | $`D_2(E)^{4\delta+21}`$ |
| $`S_d`$ | $`Z(E)^{2\delta+13}`$ |
| $`F_d`$ | Product of the two polynomials |

A common sufficient onset is $`4136+882d`$. For central half-turns on odd squares only a power of $`E^2-28E-16`$ is needed. Each recurrence counts paths at the actual length $`T_n-d`$. [Counting proof and polynomial definitions](grid-snakes-compact-square-counts.md) · [Half-turn growth](grid-snakes-halfturn-counts.md) · [Half-turn recurrence orders and onsets](grid-snakes-halfturn-recurrence-bound.md)

Let $`g=14+2\sqrt{53}`$ and let $`\rho`$ be the root of $`t^4-57t^3-188t^2-164t+16`$ in $`(60,61)`$. The $`n`$th root of the longest-shape count has the following limits on the six progressions. Consequently it has no limit on the full sequence.

| $`n\bmod6`$ | Limit of $`F_0(n)^{1/n}`$ |
|---|---|
| 1, 2 | $`\rho^{1/3}=3.91855546\ldots`$ |
| 0, 3, 4, 5 | $`(g\rho)^{1/6}=3.46090695\ldots`$ |

On residues one and two the four-corner construction attains both the maximum length and the upper growth rate. On each remaining residue, at least one of the two sectors in every ordinary interval has matched phases on its two sides. The other sector has growth at most $`\rho`$ per six columns. The lower bounds use complete port matchings that fit the same exterior while leaving the word choices in the two sectors independent. Since each longest shape has eight placements, the same two limits hold for $`M_0`$. [Three progressions and six generating functions](grid-snakes-growth-three-residues.md) · [Residue-four growth](grid-snakes-growth-four-exact.md) · [Growth of the four-corner family](grid-snakes-sector-spectrum.md)

## Literature, finite squares and remaining questions

The OEIS records the square maximum, the number of longest free shapes and the number of symmetric shapes among them. The length entry gives Beregovsky's diagonal lower bound and credits Yi Yang for sides 16 and 17. Table 6.2 of de Wouters d’Oplinter's 2015 thesis gives finite rectangular lengths. Proposition 6.3.1 and Figure 6.12 classify longest placements on three-row boards. Niu treats rectangles of fixed heights through twelve with varying width. [Square lengths, A331968](https://oeis.org/A331968) · [Longest free shapes, A332920](https://oeis.org/A332920) · [Symmetric longest shapes, A332921](https://oeis.org/A332921) · [2015 thesis, Table 6.2](https://depot-e.uqtr.ca/id/eprint/7700/1/031015002.pdf#page=158) · [Three-row classification](https://depot-e.uqtr.ca/id/eprint/7700/1/031015002.pdf#page=154) · [Niu's fixed-height theorem](https://arxiv.org/abs/2611.26640)

The independently checked triples $`(T_n,F_0,S_0)`$ at sides 11 and 12 are $`(77,297,6)`$ and $`(92,144,0)`$. On side 18 the 205-cell construction gives a lower bound. Some sides below the individual thresholds remain open, as do the earliest common onset, the full initial data for the counting recurrences and the minimal recurrence for each fixed deficit. The registered problem asks for all three exact quantities at every side and remains partially proved. [Finite square checks](grid-snakes.md) · [Fixed-height strip counts](grid-snakes-strip-counts.md)
