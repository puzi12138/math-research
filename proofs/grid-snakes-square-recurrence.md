# An explicit recurrence for counts of square snakes at fixed deficit

**English** · [简体中文](grid-snakes-square-recurrence.zh-CN.md) · [Integer verifier](verify_square_period_six.py)

Let $`T_n`$ be the greatest number of cells inducing a path in the $`n\times n`$ square. Fix a nonnegative integer $`d`$. Let $`M_d(n),F_d(n),S_d(n)`$ count placements, shapes up to grid isometry, and symmetric shapes of order exactly $`T_n-d`$. The following single polynomial gives an explicit recurrence for all three sequences on every progression $`n=6m+r`$. Write $`E`$ for the forward shift $`m\mapsto m+1`$. Define the monic integer polynomials

```math
A(t)=(t-4)(t^2-28t-16)(t^4-57t^3-188t^2-164t+16),
```

```math
H(t)=A(t)\prod_{A(\alpha)=0}\prod_{A(\beta)=0}(t-\alpha\beta).
```

Each product runs over the seven complex roots with multiplicity. Equivalently the product is the characteristic polynomial of the tensor square of the companion matrix of $`A`$. Thus $`H`$ is a specified integer polynomial of degree 56, without an unknown parameter. For each of the three sequences $`a(m)`$ and every sufficiently large $`m`$,

```math
H(E)^{10^7(d+1)}a(m)=0.
```

The exponent is a conservative bound on the number of exceptional intervals. This common recurrence leaves the shortest recurrence, its initial conditions and the active characteristic roots to be determined. The six progressions and the polynomial factors arise from counts of full port pairings, including multiplicities. [Length recurrence and sector geometry](grid-snakes-six-step.md)

## A recurrence for one interval

A sector cut carries two ordered side states and labelled terminals. A word of length $`\ell`$ has a final state and a matching on its start and end terminals. Count separately every word of a given matching that has no closed component. For each fixed starting state the result is a vector $`v_\ell`$. Appending one column composes the matching with each admissible arc, discards internal cycles, and adds counts for equal results. This integer linear map is fixed for all $`\ell`$. The phase is part of the state.

For $`U v_\ell=v_{\ell+6}`$, the verifier checks the full vector identity

```math
(U-4)(U^2-28U-16)^2(U^4-57U^3-188U^2-164U+16)v_{30}=0
```

at every one of the 666 starts. It generates the states from the eight-row graph and computes the vectors by integer addition. Commutation with the one-column map proves the same relation at every $`\ell\ge30`$. In particular, for every fixed endpoint, matching and residue of $`\ell`$ modulo six, every sufficiently long sequence entry is a sum of terms $`p(k)\alpha^k`$, $`k=(\ell-r)/6`$, with $`A(\alpha)=0`$ and $`\deg p\le1`$. Indeed $`A`$ is squarefree (a Euclidean algorithm gives $`\gcd(A,A')=1`$) and only the quadratic factor was squared in the vector identity. [Sector and multiplicity verifier](verify_square_period_six.py) · [Sector spectra and a constructed family](grid-snakes-sector-spectrum.md)

For an ordinary interval with fixed full signatures in **both** sectors, the two choices are independent at the same length. The resulting count is their termwise product. Each exponential base is then $`\alpha\beta`$ and each polynomial degree is at most two. For invariance under a symmetry exchanging the two sectors only one sector is free. Both cases have ordinary series in $`k`$ with denominator dividing the reciprocal polynomial of $`H^3`$. A finite prefix is harmless here and below. Changing the first or last cut by a fixed number of columns only changes the initial or final vectors.

## Canonical exceptional intervals

For every sufficiently large board the common template is unique. Record its slope and, for the slope with vacancy lines $`i+j\equiv c\pmod3`$, apply the fixed reflection $`(i,j)\mapsto(i,N-j)`$, where $`N=n-1`$. The recorded slope recovers the original orientation. Fix the resulting vacancy residue and $`n\bmod6`$. In zero-based coordinates put $`X=j-i`$, $`Y=i+j-N`$, $`p=|X|`$ and $`q=N-|Y|`$. Choose the positive sign at zero. Encode the outer seven layers and record every core cell whose occupancy differs from the template, and each of the two actual endpoints, by $`(p,q,\mathrm{sgn}X,\mathrm{sgn}Y)`$ and its type. Order the labels lexicographically by these fields, with a fixed type order for ties. An endpoint that also differs from the template has both types. This ordering survives every order-preserving shift of the marked positions.

Use as event positions the $`p,q`$ marks of the exceptional cells and endpoints, the times of frame endpoints, and every time at which a side transition fails to lie inside one of the two recurrent tight components. This last test uses the actual ordered triple of physical side masks. Include also the fixed times $`0,\ldots,40`$ and $`N-40,\ldots,N`$ guarding the corners of the four sides. A position may carry several ordered labels. Every event and label is determined by the placement.

Two event positions belong to the same cluster if successive event positions between them are at most 160 apart. Specify the exact pattern and letters within each cluster and keep, on either side bordering a long gap, the next 40 columns as buffers. Explicitly, between event positions $`a\lt b`$ of adjacent clusters keep columns $`a+1,\ldots,a+40`$ and $`b-40,\ldots,b-1`$. The ordinary interval consists of columns $`a+41,\ldots,b-41`$ and has length $`b-a-81\ge80`$. Record its length modulo six, its two initial and final sector states, and its two full matchings. The stored masks at either cut agree with the corresponding fields of its end state. These prescriptions and the relative order of the event labels constitute one finite description for fixed $`d`$. Every placement contributes to just one description.

In this finite description a cell's $`p`$ and $`q`$ fields reference their respective events in the ordered list. The actual numerical coordinates are recovered once the gap lengths are supplied. Repeated references to an event keep every incidence and its field name.

Here is a bound on the number of intervals which suffices for the stated power. In the proof of the common phase let $`z=71+3d`$ and $`h_0=25(2z+2)`$. There are at most $`h_0`$ bad centres in the array of $`3\times3`$ windows. Choose a completely clean row and column. The connected component of clean centres containing them has one phase. Each other connected component of clean centres lies on one side of the chosen column. In every row it meets, charge the closest centre of that component to the next centre towards the clean column, which is bad. These charges are distinct over the components and rows: a charged centre has just one neighbour farther from the clean column in its own row. Therefore the sum of the row spans is at most $`h_0`$. The analogous column spans also sum to at most $`h_0`$. The earlier bound on the array dimensions ensures existence of the clean row and column. A component of height $`a`$ and width $`b`$ has at most $`a+b-1`$ distinct $`p`$ values and at most $`a+b-1`$ distinct $`q`$ values. Each original bad centre adds at most one value of each. Hence the union of the two position sets for all deep discrepancies has size at most $`6h_0`$.

In passing to depth seven, every new discrepancy away from a $`20\times20`$ corner is within bounded grid distance of a deep discrepancy, an endpoint, or an endpoint of an uncharged vacant-vacant edge. In the reconstruction from depths ten and eleven the possible horizontal displacement is at most three and the vertical displacement at most four. In the corner neighbourhoods the corresponding $`p,q`$ positions are within 40 of $`0`$ or $`N`$. Thus all exceptional positions are in the radius-40 neighbourhood of at most $`6h_0+4z+6`$ positions. The tight graph's condensation has longest path of 13 arcs, checked by topological order in the verifier. With $`b=234+6d`$, at most $`b+13(b+4)`$ additional times fail the recurrent-side test across the four runs. Even allowing 200 further corner and endpoint marks, the number of long gaps plus one is at most

```math
81(6h_0+4z+6)+b+13(b+4)+202 \lt  2\cdot10^6(d+1).
```

## Summing the descriptions

Fix one description that occurs for some sufficiently large board. In a long gap use only internal recurrent arcs, and require exactly its recorded matching and end states. Its core contains no toggles. The full-degree test is part of the sector graph, the recurrent arcs are tested on the actual consecutive masks, and the two end states retain the neighbouring masks at the interfaces. Consequently new letters in the gap introduce no events. The set of exceptional core cells remains the prescribed set of toggles. Their ordering, equality, parity, feasibility, signed neighbour tests and the order along their tracks depend only on the stored labels, short offsets and residue data. A coordinate comparison across a long gap has fixed order for all its allowed lengths. These are precisely the checks in the interval replacement lemma. In particular an exceptional track can have its ordered markers in different clusters. Its compressed links are part of the *fixed exterior graph*, so an intervening ordinary interval contributes no additional choice on that track. Gluing the same recorded matchings to the same exterior preserves connectedness, degrees and the two endpoints.

It follows that the gap lengths may be chosen independently subject to their individual minima and recorded residues, with the positions $`p,q`$ to the right translated accordingly. This translation strictly preserves order and residues, and repeated labels at one position remain together. The prescribed states test the actual triples at each seam, and every internal arc is recurrent. Reading the new placement therefore recovers exactly the translated events and the same cluster partition.

Use $`B_n=2q(2n-3q-2)+5`$, where here $`q=\lfloor n/3\rfloor`$. The six-step area potential fixes the outer-seven-layer counts for a given gap length and its end states. Increasing one gap by $`6s`$ adds $`104s`$ frame cells across the four sides. For an increase of six, the core template of side $`n-14`$ gains $`8(n-14)+24`$ cells, while the signed count of exceptional cells is unchanged. Thus the total gain is $`8n+16=B_{n+6}-B_n`$. Iteration keeps $`L-B_n`$ fixed regardless of the sector fillings or the distribution of gap lengths. The [six-step theorem](grid-snakes-six-step.md) fixes $`T_n-B_n`$ on the given residue at all sufficiently large sizes. One can therefore retain or discard a whole description according to its exact deficit, without imposing another condition on the individual fillings.

For a prescribed nonidentity symmetry, test the exterior for that symmetry and require the two matchings to correspond. One sector word then determines the other at every time. The longitudinal order of markers imposes no further condition on gap lengths. The transverse diagonal reflection fixes many occupied core cells and cannot reverse a path. For each slope the remaining possibilities exchange sectors. The fixed sets for distinct nonidentity symmetries are disjoint at large sizes, because the path is noncollinear and has just one nonidentity automorphism.

Write $`\ell_i=\ell_i^0+6k_i`$, where $`\ell_i^0`$ is the first allowed length and $`k_i\ge0`$. Then $`m=m_0+\sum_i k_i`$. Filling the marked intervals gives one placement; conversely, the placement determines its template, exact event positions, every gap length, both boundary mask words at every gap, and their actual matchings. Thus two different length vectors, fillings, or realized descriptions cannot produce the same placement. If $`u_i(k)`$ is the number of fillings of gap $`i`$ at its given length, the generating series for one description is, up to a finite initial polynomial,

```math
z^{m_0}\prod_i\left(\sum_{k\ge0}u_i(k)z^k\right).
```

Here $`u_i(k)`$ is the termwise product of the two sector counts in an unrestricted gap, or the one free sector count under the specified symmetry. The product over *different* gaps is ordinary multiplication, whose coefficient sums over all actual ordered length vectors. With $`H^*(z)=z^{56}H(1/z)`$, the denominator divides $`(H^*)^{3g}`$ for $`g`$ gaps. An empty product is one. The finite sum over disjoint descriptions keeps the common denominator, and the finite initial corrections change only its numerator. The bound on $`g`$ gives the announced exponent.

Finally, every fixed-deficit placement eventually spans the whole square, and a noncollinear path has at most one nonidentity symmetry. If $`J`$ denotes the number of symmetric placements at the prescribed deficit and $`M`$ the total, the shape counts are $`F=(M+J)/8`$ and $`S=J/4`$. These rational linear combinations preserve the asserted annihilator. [Full-box and orbit argument](grid-snakes-square-counts.md)

## A squarefree recurrence on 35 candidate roots

On each progression $`n=6m+r`$, every fixed-deficit sequence $`a(m)`$ in the theorem satisfies the stronger eventual recurrence

```math
J(E)^{20\,000(d+1)}a(m)=0.
```

Here $`J`$ is the monic squarefree polynomial whose roots are the seven single-sector candidates and all their unordered pairwise products, including squares. Its degree is exactly 35. Actual roots in a specified whole-board count may form a proper subset.

Write $`L=t-4`$, $`Q=t^2-28t-16`$, and $`R=t^4-57t^3-188t^2-164t+16`$, so $`A=LQR`$. The single-sector factors are $`L,Q,R`$. The table gives all eight additional monic factors for the two sectors. Coefficients run from the leading coefficient to the constant term. In the first column, $`q_i`$ are the two roots of $`Q`$ and $`r_i`$ the four roots of $`R`$.

| Products of roots | Coefficients |
| --- | --- |
| $`4^2`$ | 1, −16 |
| $`4q_i`$ | 1, −112, −256 |
| $`4r_i`$ | 1, −228, −3008, −10496, 4096 |
| $`q_1q_2`$ | 1, 16 |
| $`q_i^2`$ | 1, −816, 256 |
| $`q_i r_j`$ | 1, −1596, −205392, −8621312, −102353920, 560939008, −738525184, 300941312, 16777216 |
| $`r_i^2`$ | 1, −3625, 16680, −32912, 256 |
| $`r_i r_j,\ i\lt j`$ | 1, 188, 9332, −84896, 149312, 48128, 4096 |

Let $`P`$ be the product of the eight polynomials in the table. Two independent integer calculations give $`J=AP`$. For the first, take the companion matrix $`C`$ of $`A`$. On the 28 basis monomials $`e_i e_j`$ with $`1\le i\le j\le7`$, form the columns $`(Ce_i)(Ce_j)`$, identifying $`e_u e_v=e_v e_u`$. The characteristic polynomial of this symmetric-square matrix is $`P`$. For the second, take the monic squarefree part of $`\mathrm{Res}_u(A(u),u^7A(t/u))`$. It gives the same $`P`$. Integer Euclidean division gives $`\gcd(P,P')=\gcd(A,P)=\gcd(A,A')=1`$. Thus its 28 roots and the seven roots of $`A`$ are distinct. An ordinary interval contributes at most a quadratic polynomial in its length parameter times each exponential, so a single interval denominator divides the cube of the reciprocal of $`J`$.

The three-step corner estimate gives at most $`U\le9+3d`$ unpaid vacant-vacant edges. Their ends and the path endpoints give at most $`s=20+6d`$ sources. The two coordinate projections of all disagreements in the ten-ring core occupy at most $`20s`$ integer positions in total. On each of the four sides, reconstruction at depths seven through nine puts both projected positions of each new disagreement within 14 of a longitudinal source position, apart from corners. This adds at most $`4\cdot29s`$ positions. All corner positions occur within 40 of either end of the word. The 82 guard positions, the at most four coordinates of the two endpoints, and their at most two frame times fit within the allowance of 400 further positions. At most $`3328+84d`$ side transitions fail the recurrent-component condition. Counting distinct event positions bounds the number of long gaps, since different gaps start at different events. With two extra positions allowed, their number $`g`$ satisfies

```math
g\le 136s+400+3328+84d+2=6450+900d.
```

The 40-column buffers shorten each existing gap without increasing their number. The full denominator divides the reciprocal of $`J^{3g}`$ and $`3g\le20\,000(d+1)`$, as asserted. [Source projections and three-layer reconstruction](grid-snakes-six-step-sharper.md) · [Nonrecurrent side transitions](grid-snakes-six-step.md)

**An explicit counting onset.** The displayed recurrence holds at every starting side length $`n=6m+r\ge1\,200\,000(d+1)`$. The preceding count bounds the number of distinct event positions by $`e\le6450+900d`$, including $`0`$ and $`N=n-1`$. Consecutive events within a cluster are at distance at most 160. Between clusters, choose the smallest distance greater than 160 in the prescribed residue modulo six. It lies between 161 and 166, so the corresponding ordinary interval has length between 80 and 85. The resulting base side length $`n_0=6m_0+r`$ satisfies $`n_0\le1+166(e-1)\lt 1\,200\,000(d+1)`$. The sector identity holds from length 30, so each gap count, including zero entries, is an exponential polynomial from its first index $`k=0`$. Its series is strictly proper, as is the product over any positive number $`g`$ of gaps. Hence the series shifted by $`z^{m_0}`$ satisfies the forward recurrence with $`J(E)^{3g}`$ from $`m=m_0`$. A description with no gaps contributes only at $`n_0`$. Select descriptions from actual placements at $`n\ge13\,047+3\,306d`$, where the unique-template and full-box conclusions hold and $`T_n-B_n`$ is constant on each residue. Every filling preserves $`L-B_n`$, so at those sizes the selected descriptions give exactly the desired deficit, independently of the deficit at the base size. The stated onset exceeds both thresholds and applies to the placement and orbit counts. [Geometric thresholds and the length recurrence](grid-snakes-six-step-sharper.md)

## The attained exponential rate at every positive fixed deficit

Let $`\rho`$ be the root in $`(60,61)`$ of $`R(t)=t^4-57t^3-188t^2-164t+16`$. For every fixed integer $`d\ge0`$,

```math
\limsup_{n\to\infty}F_d(n)^{1/n}\le\rho^{1/3}.
```

For every fixed $`d\ge1`$ the limit exists and equals $`\rho^{1/3}=3.91855546477\ldots`$. On the progression $`n\equiv1\pmod6`$ the longest shapes themselves attain the same rate, which also gives the upper limit over all side lengths,

```math
\lim_{m\to\infty}F_0(6m+1)^{1/(6m+1)}=\limsup_{n\to\infty}F_0(n)^{1/n}=\rho^{1/3}.
```

Let $`q=\lfloor n/3\rfloor`$ and $`H_n=2q(2n-3q-2)+11+\mathbf{1}_{3\mid n}`$ be the length of the four-corner construction. The explicit phase theorem gives $`0\le T_n-H_n\le b_r`$ for all sufficiently large $`n\equiv r\pmod6`$, with $`(b_0,\ldots,b_5)=(1,0,1,1,1,1)`$. Indeed the six constructed values of $`3H_n-2n^2+4n`$ are $`(36,35,33,36,35,33)`$ and the corresponding upper bounds for $`Q_n=3T_n-2n^2+4n`$ are $`(39,35,36,39,38,36)`$. The phase theorem gives $`T_n=H_n`$ for $`n\equiv1\pmod6`$ from $`n=253`$ onward. The sector counting theorem gives the displayed upper bound for each fixed $`d`$ and at least a constant times $`\rho^{n/3}`$ different shapes at length $`H_n`$. [Explicit phase bounds and their onsets](grid-snakes-square-explicit-phase.md) · [Sector spectra and the counted four-corner family](grid-snakes-sector-spectrum.md)

Fix $`d\ge b_r`$ and take $`n`$ in that residue. From one end of each shape of order $`H_n`$, delete $`s=d-(T_n-H_n)`$ cells. This gives exactly $`T_n-d`$ cells, with $`0\le s\le d`$. Fix a representative of any resulting shape. Every possible original shape is obtained by growing $`s`$ cells from one of its two ends, using at most four choices at each step. Thus each result has at most $`2\cdot4^d`$ parents, independent of $`n`$. This proves the matching lower bound and the asserted limits.

At deficit zero the exponential rate depends on the residue. For $`g=14+2\sqrt{53}`$, the growth separation theorem bounds the upper limit on $`n\equiv4\pmod6`$ by $`(\rho g)^{1/6}\lt \rho^{1/3}`$. Together with the exact rate on $`n\equiv1\pmod6`$, this shows that $`F_0(n)^{1/n}`$ has no limit over all side lengths. [Growth separation for longest shapes](grid-snakes-growth-split.md)

## Existence and growth of symmetric shapes at fixed deficit

Write $`Y_n=B_n+2\mathbf{1}_{3\nmid n}`$ for the maximum length with a nonidentity symmetry, valid for $`n\ge1000`$. For every fixed $`d\ge0`$ and all sufficiently large $`n`$,

```math
S_d(n)\gt 0\quad\Longleftrightarrow\quad (T_n-d\le Y_n)\ \land\ (T_n-d\equiv1\pmod2).
```

In fact each surviving symmetry of a fixed-deficit path is a diagonal reflection or a half-turn. Both preserve checkerboard colour. Reversing an even-order path would interchange its adjacent, differently coloured middle cells. Conversely $`Y_n`$ is odd. If the two conditions hold, set $`s=(Y_n-(T_n-d))/2`$ and delete $`s`$ cells from each end of a symmetric maximizer. A nonidentity symmetry reverses this path, so the remaining path is symmetric and has precisely the target order. For fixed $`d`$ that order tends to infinity. In particular the deletion leaves its midpoint and both sides of the midpoint. [Allowed isometries at fixed deficit](grid-snakes-six-step.md) · [Exact symmetric maximum](grid-snakes-symmetric-maximum.md)

Along every infinite subsequence on which $`S_d(n)\gt 0`$, its $`n`$th root tends to $`\rho^{1/6}`$. For the lower bound the attaining diagonal construction at length $`Y_n`$ gives at least a constant times $`\rho^{n/6}`$ shapes. Delete $`s`$ cells from each end of each one. With a representative of the resulting shape fixed, every parent shape can be recovered by adjoining an ordered path of $`s`$ cells to each end, with at most four choices per cell. Thus at most $`4^{2s}\le4^d`$ parents have the same image. For the upper bound each ordinary interval uses only one sector. All roots of $`A`$ have modulus at most $`\rho`$, and the sum of the free interval lengths is at most $`n`$. For fixed $`d`$ there are finitely many descriptions, each with polynomially many choices of its interval lengths on a board of side $`n`$. Thus $`S_d(n)\le C_d n^{K_d}\rho^{n/6}`$ for suitable constants $`C_d,K_d`$. [Counted diagonal maximizers](grid-snakes-diagonal-optimum.md)

For every $`n\ge1000`$ one has $`T_n-Y_n\ge H_n-Y_n\ge4`$, hence $`S_d(n)=0`$ for $`0\le d\le3`$. At the maximum this gives $`M_0(n)=8F_0(n)`$. On the progressions $`n\equiv1,4\pmod6`$ the exact values of $`T_n`$ are eventually $`H_n,H_n+1`$, respectively. Thus the corresponding gaps $`T_n-Y_n`$ are 4 and 5. For every fixed $`d\ge4`$ one of these two progressions satisfies the existence criterion and the other fails its parity condition. Consequently

```math
\liminf_{n\to\infty}S_d(n)^{1/n}=0,\qquad \limsup_{n\to\infty}S_d(n)^{1/n}=\rho^{1/6}\qquad(d\ge4).
```

On the positive subsequence the $`n`$th root of the fraction $`S_d(n)/F_d(n)`$ tends to $`\rho^{-1/6}`$, by the unrestricted limit. Its lower and upper limits over all $`n`$ are therefore $`0`$ and $`\rho^{-1/6}`$ for each fixed $`d\ge4`$. [Exact length on the progression one modulo six](grid-snakes-square-explicit-phase.md) · [Attaining length on the progression four modulo six](grid-snakes-residue-four.md)
