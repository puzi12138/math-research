# An explicit quadratic recurrence factor and onset for half-turn shapes on odd squares

English · [简体中文](grid-snakes-halfturn-recurrence-bound.zh-CN.md)

Let $`T_n`$ be the maximum number of cells inducing a path in the $`n\times n`$ square grid. For an odd side $`n=6m+r`$ and a fixed integer $`d\ge0`$, let $`a_{r,d}(m)`$ count shapes with exactly $`T_n-d`$ cells invariant under a half-turn about the board center. Identify shapes up to translation, rotation and reflection. Write $`Ea(m)=a(m+1)`$.

**Corollary.** Put $`Q(t)=t^2-28t-16`$. On each progression the count satisfies $`Q(E)^k a_{r,d}(m)=0`$ from the first side shown below. The table gives sufficient bounds. The relation also holds on progressions where the count vanishes.

| $`r`$ | First covered side | $`k`$ | Upper bound on the order |
|---:|---:|---:|---:|
| 1 | $`3553+882d`$ | $`54+12d`$ | $`108+24d`$ |
| 3 | $`2373+882d`$ | $`38+12d`$ | $`76+24d`$ |
| 5 | $`3257+882d`$ | $`50+12d`$ | $`100+24d`$ |

**Proof.** Take $`c_1=7,c_3=3,c_5=6`$ and set $`\delta=c_r+3d`$ and $`j=2\delta+13`$. The recurrence proof for a specified nonidentity symmetry applies to the board half-turn individually. Each half-turn shape in the applicable range has the full square as its bounding box and has four placements. The same relation therefore applies to $`a=a_{r,d}`$. For $`n\ge1490+294\delta`$ this gives $`Z(E)^j a=0`$, where

```math
Z=VQ^2,\qquad V(t)=(t-4)(t^4-57t^3-188t^2-164t+16).
```

Here the deficit is relative to the actual optimum at side $`n`$. The exact square correction gives $`T_{n+6}-T_n=8n+16`$ for $`n\ge555`$. The independent counting argument gives the uniform onset $`4136+882d`$ for fixed-deficit counts. From this bound the placement, free-shape and symmetric-shape counts on each residue have recurrence orders at most $`2508+528d`$, $`2787+582d`$ and $`279+54d`$, respectively. [Specified symmetries and the recurrence onset](grid-snakes-compact-square-counts.md) · [Residue-three correction 39](grid-snakes-residues-zero-three.md) · [Residue-five correction 36](grid-snakes-square-residuals.md)

The half-turn sector calculation gives $`Q(E)^{10^7(d+1)}a=0`$ for all sufficiently large $`m`$. The discriminant $`16\cdot53`$ makes $`Q`$ irreducible over the rationals. We have $`Q(4)=-112`$, and the quartic factor of $`V`$ leaves remainder $`-28180t-15728`$ on division by $`Q`$. Thus $`V`$ and $`Q`$ are coprime. Because $`2j\le54+12d\lt 10^7(d+1)`$, the two annihilating polynomials have greatest common divisor $`Q^{2j}`$. Applying a polynomial Bézout identity on the common tail shows that $`v=Q(E)^{2j}a`$ eventually vanishes. [Quadratic half-turn sector spectrum](grid-snakes-halfturn-counts.md)

The shift operators commute, so $`Z(E)^jv=0`$ from the original bound $`1490+294\delta`$. Its nonzero constant coefficient lets us solve backwards from the zero tail to the first side covered. The order is $`4j`$. Rounding the side bound up to the specified residue gives the three starting sides, since $`882d`$ is divisible by six.

**Verification.** We rebuilt both tight eight-row graphs and confirmed that they share the same 90 recurrent mask triples. The half-turn certificate recomputed the pairing spectrum for the 205 in-phase starts. For the corner replacement we also checked the induced vertex degrees, connectivity and length on every odd square from 17 through 201. The general upper bound for the half-turn maximum uses the clean square ring and the three-step corner estimates. Let $`q=\lfloor n/3\rfloor`$ and $`B_n=2q(2n-3q-2)+5`$. The maximum half-turn length $`H_n`$ satisfies $`H_n-B_n=0,-2,2`$ on residues $`1,3,5`$ respectively, from sides $`139,183,113`$ on the three progressions. Together they cover every odd $`n\ge179`$. [Half-turn maximum and certificate](grid-snakes-halfturn-maximum.md)

Run `python verify_compact_counts.py` for the three progression bounds and `python verify_halfturn_sector.py` for the quadratic factor. [Download the verifiers and their dependencies](grid-snakes-count-certificates.zip)
