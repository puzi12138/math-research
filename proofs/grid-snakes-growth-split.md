# Longest square snakes have different exponential growth rates on two residue classes

**English** · [简体中文](grid-snakes-growth-split.zh-CN.md) · [Finite check](verify_square_growth_split.py)

Let $`F_0(n)`$ count congruence classes of longest induced paths on the $`n`$ by $`n`$ grid. Let $`g=14+2\sqrt{53}`$ and let $`\rho`$ be the unique root in $`(60,61)`$ of $`t^4-57t^3-188t^2-164t+16`$. Then

```math
\lim_{m\to\infty}F_0(6m+1)^{1/(6m+1)}=\rho^{1/3},\qquad
\limsup_{m\to\infty}F_0(6m+4)^{1/(6m+4)}\le(g\rho)^{1/6}\lt \rho^{1/3}.
```

In particular $`F_0(n)^{1/n}`$ has no limit. For every positive fixed deficit $`d`$, in contrast, the number of shapes of length exactly $`T_n-d`$ has $`n`$th root tending to $`\rho^{1/3}`$ on the full sequence. On residue one the four-corner construction is optimal and its independent arms attain that rate. The sector estimate gives the matching upper bound. [Fixed-deficit growth and recurrence](grid-snakes-square-recurrence.md) · [Counted construction](grid-snakes-sector-spectrum.md)

## The simultaneous four-side restriction

For $`n\equiv4\pmod6`$ and $`n\ge109`$, the unrestricted maximum has $`Q=3T_n-2n^2+4n=38`$. For sufficiently large such $`n`$ the pure-core refinement forces the initial corner offset $`c=0`$ after fixing the positive template slope. Because $`n-1`$ is divisible by three, all four clockwise corner offsets then vanish; the slopes alternate. On each side choose any critical anchor whose two deepest slices meet the required template test. The four choices may be made independently. The two segments running from each anchor toward its two corners then satisfy the certified price inequalities for that anchor's six-step label. [Residue-four construction](grid-snakes-residue-four.md) · [Corner and anchor inequalities](grid-snakes-square-explicit-phase.md)

Write $`b=(b_T,b_R,b_B,b_L)`$ for the four bits in clockwise order, so that an anchor at clockwise coordinate $`t`$ has label $`t+3b_i\pmod6`$. Twice the total energy minus $`12(n-16)`$ equals 114. The least corner price for the specified bits, summed with total deficit at most two, must therefore be at most 114. Evaluating the 24 published corner triples on the 16 possible bit vectors gives, in binary lexicographic order,

```math
116,120,114,116,\quad120,124,116,120,\quad
114,116,114,114,\quad116,120,114,116.
```

Thus the permitted vectors consist of $`(1,0,1,0)`$ and its four one-bit changes. Every permitted vector has at least one unequal pair among $`(b_T,b_R)`$ and $`(b_B,b_L)`$. This applies to any set of four suitable anchors, including four chosen at a common folded cut deep inside any ordinary interval. [Integer evaluation and clock check](verify_square_growth_split.py)

## Counting the two sectors at one cut

An ordinary interval avoids the finitely many exceptional coordinates and nonrecurrent boundary transitions. In its interior the folded side states lie in the cyclic regular components and satisfy the template test. Reversing a mask pair exchanges the scanning direction. Reversing a periodic mask word changes the outgoing seam to the incoming seam and preserves the total cost. A zero-cost regular cycle is tight for any feasible potential, since its nonnegative reduced costs sum to zero. Thus both readings on these components supply genuine clockwise anchors for the corner estimate.

Use the canonical label from the corner proof, assigning the least-indexed state of each component the representative of its prescribed residue in $`\{0,1,2\}`$. Each step increments the label by one. For every one of the 66 cyclic states the reversed pair satisfies $`\ell(v,u)\equiv1-\ell(u,v)\pmod6`$. This is a finite check from the mask transitions. Writing $`N=n-1`$, the direct face at folded time $`x`$ has clockwise coordinate $`x`$; the reversed pair on the other face is a clockwise state at $`N-x+1`$. Therefore the two folded clocks have phase difference $`N+3(b_T-b_R)`$ in the first sector, up to sign; the bottom and left bits give the same rule in the second. Since $`N\equiv3\pmod6`$, opposite bits mean equal folded clocks. The integer verifier also checks this correspondence directly for every moving sector state and both possible lifts of $`x\bmod3`$.

For equal clocks, every complete port matching grows at most polynomially times $`g^k`$ in $`k`$ blocks of six columns. This follows from the integer transfer for the paired sides: its equal-clock starts have no quartic factor in the minimal polynomial. Unequal clocks have the general upper bound polynomially times $`\rho^k`$. A bounded prefix handles cuts in other positions of the six-step clock. [Sector spectra](grid-snakes-sector-spectrum.md)

At every ordinary interval at least one of the two sectors has equal clocks. The clock differences stay fixed inside that interval. Its number of joint fillings, even when all possible end matchings are allowed, is at most a polynomial in its length $`\ell`$ times $`(g\rho)^{\ell/6}`$. There are boundedly many intervals and polynomially many choices of all exceptional positions, exterior data, and states at their ends. The sum of their common lengths is at most $`n+O(1)`$. Multiplying and summing gives $`F_0(n)\le C n^K(g\rho)^{n/6}`$ for constants $`C,K`$ on this progression. The exact exponential rate on residue four is not required for the separation. [Ordinary-interval decomposition](grid-snakes-square-recurrence.md)

## Two remaining rates on residue four

Write $`n=64+6k`$. In the explicit residue-four construction, fold its seed frame as in the six-step theorem. On both sectors the common columns $`30,\ldots,30+6k-1`$ are $`k`$ copies of the same six-step word for that sector. Indeed their tangential distances to both corners exceed 20 and the depth-zero-through-seven masks in the seed extension depend there only on the tangential coordinate modulo six. The two cuts of each word have the same state. Its complete port matching is idempotent: joining two copies gives the same matching without an internal cycle. For either sector let $`a_k`$ count words of length $`6k`$ having that same start, end and full matching. Direct integer transfer gives $`a_1=1,\ a_2=14,\ a_3=400`$ and

```math
a_{k+2}=28a_{k+1}+16a_k\qquad(k\ge2).
```

For the infinite check, at $`k\ge3`$ the vector of six-step entries satisfies the degree-nine annihilator from the sector theorem. The same holds for the difference of the two sides of this proposed recurrence. The verifier checks that difference at $`k=2`$ and at nine consecutive indices starting at $`k=3`$, proving the recurrence for all $`k\ge2`$. Thus $`a_k=\Theta(g^k)`$. Keeping the two complete matchings and end states preserves the global path and its order. Independently choosing words in the two sectors gives $`F_0(n)\ge a_k^2/8`$ wherever this construction is optimal. [Geometric seed extension](grid-snakes-residue-four.md) · [Idempotent signatures and exact counts](verify_square_residue_four_counts.py)

The explicit counting recurrence expresses $`F_0(6m+4)`$ eventually as a sum of polynomial multiples of powers of single-sector roots and products of two such roots. Apart from $`g`$ and $`\rho`$, all single-sector roots have modulus at most four. Among the possible moduli from $`g^2`$ through $`g\rho`$ the only ones are the positive real roots $`g^2,g\rho`$, each alone on its circle. The lower bound above and the two-sector upper bound therefore imply that $`F_0(6m+4)^{1/(6m+4)}`$ has a limit, equal to either $`g^{1/3}`$ or $`(g\rho)^{1/6}`$. An independently verified five-row modification of the seed attains the larger value. [Exact limit on residue four](grid-snakes-growth-four-exact.md) [Candidate roots of the counting recurrence](grid-snakes-square-recurrence.md)
