# The growth rate and a quadratic recurrence factor for half-turn snakes

**English** · [简体中文](grid-snakes-halfturn-counts.zh-CN.md) · [Integer verifier](verify_halfturn_sector.py)

Let $`T_n`$ be the maximum number of vertices in an induced path of the $`n`$ by $`n`$ square grid. For odd $`n`$, let $`C(n,L)`$ count shapes with $`L`$ vertices that are invariant under the board half-turn, up to translation, rotation and reflection. Put

```math
g=14+2\sqrt{53},\qquad Q(t)=t^2-28t-16 .
```

For every fixed integer $`D\ge0`$ there are positive constants $`c_D,C_D,K_D`$ such that, for all sufficiently large odd $`n`$ and all $`T_n-D\le L\le T_n`$ with $`C(n,L)\gt 0`$,

```math
c_D g^{n/6}\ \le\ C(n,L)\ \le\ C_D n^{K_D}g^{n/6}. \qquad (1)
```

If $`H_n`$ denotes the greatest half-turn length and $`j\ge0`$ is fixed, then $`C(n,H_n-2j)^{1/n}\to g^{1/6}`$ through all odd sides. For any fixed deficit $`d`$ and any $`r=1,3,5`$, let $`a_m=C(6m+r,T_{6m+r}-d)`$. With $`E a_m=a_{m+1}`$,

```math
Q(E)^{10^7(d+1)}a_m=0
\qquad\text{for all sufficiently large }m. \qquad (2)
```

The power accommodates all placements of the exceptional columns. The result identifies the possible nonzero characteristic roots and leaves the exact multiplicities and the initial values open.

## A cut whose parity is determined by the path endpoints

Use zero-based coordinates $`0\le i,j\le N=n-1`$. Reflect once if needed so that the common interior template has vacancies on $`X=j-i\equiv0\bmod3`$. The zero intercept follows from invariance under the half-turn $`X\mapsto-X`$. The clean-ring theorem puts both endpoints within maximum-coordinate distance $`723+30D`$ of the board centre when $`n\ge1467+60D`$. Their values of $`|X|`$ are therefore at most $`P_D=1446+60D`$. At fixed $`D`$ the seven-layer sector description has $`O_D(1)`$ ordinary intervals. Their complement has $`O_D(1)`$ columns. The interior core toggles and their projected positions are recorded outside the intervals and their buffers. [Centre localization](grid-snakes-symmetric-centres.md) · [Ordinary intervals](grid-snakes-square-recurrence.md)

For an ordinary cut $`t`$, with $`15\le t\le N-15`$, enclose the north-east tip in the set

```math
A_t=\{(i,j):j\ge t,\ i\le N-t,\ j-i\ge t-7\}.
```

The cut includes the seven horizontal edges between columns $`t-1,t`$ at rows $`0,\ldots,6`$, and the seven vertical edges between rows $`N-t,N-t+1`$ at columns $`N,N-1,\ldots,N-6`$. Every remaining cut edge lies in $`[7,N-7]^2`$ and joins levels $`X=t-8,t-7`$. Indeed on the first seven rows of the cap its straight boundary is $`j=t`$. On the last seven columns it is $`i=N-t`$. Farther inward only the inequality $`X\ge t-7`$ can separate adjacent cells, including at the two junctions. The restrictions on $`t`$ keep these two seven-edge lists disjoint.

Choose $`t\equiv1`$ or $`2\bmod3`$ inside the ordinary interval with its fixed buffer. Then one of $`X=t-8,t-7`$ is a vacant template diagonal throughout the core. The buffer keeps both projected levels clear of every core toggle. Consequently the only occupied cut edges are the occupied members of the fourteen just listed. Their number modulo two equals the number of actual path endpoints in $`A_t`$, by the degree sum of the path restricted to $`A_t`$. If $`t\gt P_D+7`$, this cap has no endpoints, so the number of occupied cut edges is even.

## Which side states can occur

At a cut let $`(a,b)`$ and $`(a',b')`$ be the two pairs of consecutive eight-bit masks on the top and right sides, each read towards the tip. The outermost cell is bit zero. Their total number of outer-seven cut ports is

```math
h=\mathrm{popcount}(a\mathbin{\&}b\mathbin{\&}127)
 +\mathrm{popcount}(a'\mathbin{\&}b'\mathbin{\&}127).
```

The two moving side states belong to the same 33-state strongly connected component. Its labels advance by one modulo six. The template fixes the label modulo three on both faces, so their label difference is zero or three. On one face, the parity of the left and right port counts of a single column differs exactly when there is a contact from depth six to seven. This follows by summing degrees in that column’s outer seven cells. The contact occurs once in three columns, at $`x\equiv2\bmod3`$. To compare the port parity of any two states of the same template phase, join them by a directed walk in the component. In every six steps the parity changes twice, and in three steps it changes once. The two port counts therefore have equal parity exactly when their labels agree modulo six.

The sector verifier also checks the result directly, retaining every cut edge. Among the 369 starts with at least one move, the numbers of starts with 2, 4 and 6 total ports are 3, 166 and 36. All have equal labels. The 40 starts with 3 ports and 124 starts with 5 have label difference three. Since both labels advance by one at each transition, their difference is constant throughout an ordinary interval. Any sufficiently long interval contains one of the cap cuts above $`P_D+7`$. Thus each such interval of a half-turn snake has equal labels throughout. All other intervals together have $`O_D(1)`$ columns.

## Counting full port matchings

Fix both end states and the complete matching of the labelled ports in one positive-sector interval. Concatenation joins identical ports and discards every internal cycle. The six-step integer transfer on all 205 equal-label moving starts gives a common annihilator $`t^3Q(t)^2`$ for the full pairing-count vectors. On 202 starts the first integer dependence contains $`Q`$ once or twice, and the other three starts have finite support. The checks rebuild the sector graph from its boundary masks and use exact row elimination. [Integer parity and spectrum check](verify_halfturn_sector.py) · [Underlying transfer](grid-snakes-sector-spectrum.md)

Fix a residue $`r`$ of the interval length modulo six. Appending $`r`$ columns to any boundary pairing vector is a fixed linear map. Thus for a fixed signature and lengths $`6k+r`$, the count is eventually

```math
(A+Bk)g^k+(A'+B'k)(14-2\sqrt{53})^k .
```

The other root has absolute value less than one. If the coefficient of $`g^k`$ vanishes identically, the integer count is eventually zero. Otherwise positivity for large $`k`$ gives a lower bound $`c g^k`$ and an upper bound $`C(1+k)g^k`$. There are finitely many possible signatures. Uniform constants and a uniform threshold consequently apply whenever a sufficiently long signature is realized.

Given one half-turn placement of length $`L`$, keep its endpoints, exceptional core cells, exceptional boundary positions, and all interval lengths fixed. In every sufficiently long ordinary interval independently choose any positive-sector word with its original end states and full matching. Use the half-turn image in the other sector. The prescribed matching preserves connectedness and the degrees. The single-side potential for $`3w-13`$, with $`w`$ the outer-seven occupied count of one slice, fixes the area at given ends and length. Choices in different intervals occupy disjoint cells and are recoverable from the masks. The lengths of the variable intervals sum to $`n-O_D(1)`$. Multiplying their lower bounds and allowing at most eight placements per shape proves the lower bound in (1). For the upper bound there are polynomially many choices of exceptional positions at fixed $`D`$, finitely many other local data, and only one free sector in a half-turn placement. Multiplying the corresponding upper bounds gives (1). The established construction has $`T_n-H_n\le33`$ for odd $`n\ge17`$. Removing $`j`$ cells at both ends gives a half-turn snake of length $`H_n-2j`$, so (1) applies with $`D=33+2j`$.

For (2), use the canonical cluster description on a fixed progression. Record the first $`P_d+30`$ columns as fixed data, or add one fixed buffer there. This introduces at most one additional ordinary interval. Each variable gap now has even cut parity and has a single free-sector series in the six-step index, with denominator dividing $`(1-28z-16z^2)^2`$. Finitely many short possibilities can be retained as polynomial terms. The gap series multiply by ordinary convolution, because all gap lengths can vary independently at their fixed residues and matchings. The six-step length theorem keeps the prescribed deficit fixed. The existing interval bound, including the additional cut, is at most $`2\cdot10^6(d+1)+1`$. The sum over the finitely many disjoint descriptions thus has denominator dividing $`(1-28z-16z^2)^{10^7(d+1)}`$. At large sizes each noncollinear half-turn shape fills the board and has exactly four placements, since its stabilizer has order two. This proves the same eventual recurrence for shapes. [Canonical description and interval bound](grid-snakes-square-recurrence.md)

For comparison, the number of shapes at the greatest diagonally symmetric length has $`n`$-th root tending to $`\rho^{1/6}`$, where $`\rho\in(60,61)`$ satisfies $`\rho^4-57\rho^3-188\rho^2-164\rho+16=0`$. At the common symmetric maximum, half-turn shapes occur precisely on $`n\equiv5\bmod6`$ among sufficiently large odd sides. On that progression their fraction of all symmetric maximizers has $`n`$-th root tending to $`(g/\rho)^{1/6}\lt 1`$. On the other two odd progressions they attain their own maximum two cells below the symmetric maximum. [Exact half-turn maximum](grid-snakes-halfturn-maximum.md) · [Diagonally symmetric maximum and its count](grid-snakes-diagonal-optimum.md)

Explicit powers and first covered sides are given in the companion [half-turn count recurrence](grid-snakes-halfturn-recurrence-bound.md). Run `python verify_halfturn_sector.py` to reconstruct all 205 equal-label starts using the Python standard library. [Download the verifiers and their dependencies](grid-snakes-count-certificates.zip)
