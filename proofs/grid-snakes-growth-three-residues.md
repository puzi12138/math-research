# Exact exponential rates for longest square-grid snakes on three progressions

**English** · [简体中文](grid-snakes-growth-three-residues.zh-CN.md) · [Integer verifier](verify_growth_three_residues.py) · [Three witness grids](growth_three_residues_data.json)

Let $`M_0(n)`$ count maximum-cardinality induced paths in the $`n\times n`$ grid, and let $`F_0(n)`$ count their shapes up to translation, rotation and reflection. Put $`g=14+2\sqrt{53}`$ and let $`\rho\in(60,61)`$ be the largest root of $`t^4-57t^3-188t^2-164t+16`$. For each $`r\in\{0,3,5\}`$,

```math
\lim_{m\to\infty}F_0(6m+r)^{1/(6m+r)}
=\lim_{m\to\infty}M_0(6m+r)^{1/(6m+r)}
=(g\rho)^{1/6}=3.46090695\ldots .
```

Together with the previously determined residue-four rate, and the equality of the true maximum and the four-corner construction length $`H_n`$ on residues one and two, this determines the rates on all six progressions.

|$`n\bmod6`$|Exponential rate per unit side length|
|---|---|
|$`1,2`$|$`\rho^{1/3}=3.91855546\ldots`$|
|$`0,3,4,5`$|$`(g\rho)^{1/6}=3.46090695\ldots`$|

The two entries are the lower and upper limits of $`F_0(n)^{1/n}`$ and $`M_0(n)^{1/n}`$, with the smaller value on residues $`0,3,4,5`$.

For $`q=\lfloor n/3\rfloor`$, the construction length is $`H_n=2q(2n-3q-2)+11+\mathbf{1}_{3\mid n}`$. Its known shape count attains $`\rho^{1/3}`$, which also bounds the fixed-deficit count from above. Thus the count at $`H_n`$ supplies the maximum-length lower bound on residues one and two. [Rate at the four-corner length](grid-snakes-sector-spectrum.md) · [Residue-two length proof](grid-snakes-residue-two.md) · [Exact residue-four rate](grid-snakes-growth-four-exact.md)

## Purity at correction 39

Use zero-based coordinates, $`N=n-1`$ and $`Q=3L-2n^2+4n`$ for a path of length $`L`$. Let $`U`$ count vacant–vacant edges incident to $`[8,N-8]^2`$, the edges left out of the four clockwise side runs and corner squares. If the four-corner price is $`C`$, the energy identity and the six-phase estimate give $`C+2U\le112`$ when $`Q=39`$. We prove the assertions needed for counting at all sufficiently large multiples of three. [Energy and corner prices](grid-snakes-square-explicit-phase.md) · [Ordinary and pure price generators](verify_square_residue_two.zip)

Fix the root intercept $`c=0,1,2`$ after reflecting the common deep template to slope $`+1`$. Minimize the ordinary four-corner sum over the two choices of clock on each side and allocations of at most two units of degree deficit. The minima in intercept order are $`(122,112,112)`$ on residue zero and $`(124,110,110)`$ on residue three. Allowing at most one used unit instead gives $`(130,120,120)`$ and $`(132,118,118)`$. Thus the intercept is 1 or 2, both true endpoint deficits occur in the frame, and $`U=0`$ except possibly for a single edge on residue three. [Published ordinary corner table](square_corner_resource_prices.json) · [Price allocation and pocket checks](verify_growth_three_residues.py)

Suppose that single edge exists. In the square of window centres $`[10,N-10]^2`$ the $`3\times3`$ windows have one common diagonal template outside the rectangle of centres within two coordinate units of its endpoints. That rectangle has side lengths at most six. Its complement is edge-connected for large $`n`$, and adjacent good windows have a $`2\times3`$ or $`3\times2`$ overlap which fixes the template. Along any side, at a position $`14\le t\le N-14`$, a strict transition is valid whenever neither endpoint of the edge lies in $`[t-6,t+6]\times[7,12]`$ in tangential and inward coordinates. Indeed the depth-nine and depth-ten rows needed near $`t`$ are then determined by good windows. At depths nine and eight the three known neighbours determine the fourth at a selected cell by degree two. At a vacant cell the outward neighbour must be selected because their edge is uncharged. This supplies the depth-seven bits at $`t-1,t,t+1`$ and the depth-eight bit at $`t`$. The six steps nearest either corner retain the ordinary rule. [Local template](grid-snakes-local-structure.md)

Choose the four anchors in the central half of their sides. There are arbitrarily many disjoint eight-step blocks there as $`n`$ grows. The slack bound $`2U+S\le2(42-Q)=6`$ leaves at most four positive-slack blocks per side in this case. The two path endpoints and the single vacant edge each exclude only a bounded number of further blocks. Every surviving block contains a recurrent state with the common template. On one affected side, the exceptional positions form one interval and the anchor can be chosen outside it. If two sides are affected they are adjacent: the edge is within 13 of their common corner and the affected positions within 19. Consequently it suffices to use ordinary prices at one corner and pure-interface prices at the other three. These prices use the same label, anchor potential and deficit convention. [Eight-step anchor argument](grid-snakes-phase-anchor-audit.md)

For either viable intercept and each of the four choices of the ordinary corner, the least mixed price is 112 on both progressions, including every unused-deficit allowance. This contradicts $`C\le110`$ for $`U=1`$. Hence $`U=0`$. Now the single template occupies all of $`[9,N-9]^2`$. Outward recovery gives the pure depth-eight row at tangential coordinates $`10,\ldots,N-10`$, and the pure depth-seven row at $`11,\ldots,N-11`$. The remaining depth-eight corner cells also follow the template. In each $`[7,11]^2`$ corner one may vary only the ten positions with minimum coordinate less than nine and coordinate sum less than 18. At every point of $`[8,10]^2`$ impose degree two for a selected cell and four selected neighbours for a vacancy. Impose also visible degree at most two and no occupied unit square. For the possible local slope/intercept pairs $`(-,0),(-,1),(+,1),(+,2)`$ the numbers of surviving assignments are $`2,2,3,3`$, and every survivor agrees with the template on $`[8,11]^2`$. This proves purity of the entire depth-eight core. [Integer checks](verify_growth_three_residues.py)

## A matched pair of clocks in each ordinary interval

Write $`N=n-1`$ and $`Q_n=3T_n-2n^2+4n`$. For large sides in residues zero and three the maximum has $`Q_n=39`$. On residue five it has $`Q_n=36`$. On all three progressions each maximizer has no unpaid vacant-vacant edge in the clockwise eight-row accounting, a pure interior, and both endpoint deficits charged to the four corners or the central side runs. The pure-interface price tables therefore apply, allowing six unrestricted steps next to each corner. Each corner receives three labelled deficit budgets, on the incoming and outgoing half-sides and in the corner itself. [Residues zero and three](grid-snakes-residues-zero-three.md) · [Purity on residue five](grid-snakes-residue-two.md) · [Residue-five length](grid-snakes-residue-five.md)

Normalize the template vacancies to $`i-j=c_0\bmod3`$. Number the top, right, bottom and left sides $`0,1,2,3`$ in clockwise order. Start with $`\sigma_0=1`$ and put $`\sigma_{k+1}=-\sigma_k`$, $`c_{k+1}=N+\sigma_kc_k\bmod3`$, taking representatives $`0,1,2`$. Choose **any** ordinary interval in the canonical counting decomposition and any interior folded time giving four recurrent cuts there. Use these cuts as the four side anchors. The forward and backward pure potentials from the chosen cut on each side bound its two halves up to the adjacent corners because the purity condition holds on the entire central side and the six corner guards are included in the tables. The four-corner price and endpoint restrictions therefore hold for this very choice of four cuts. Apply the argument afresh on each ordinary interval. Its clock differences need remain constant only within that interval.

At clockwise side coordinate $`x`$, the clock label is $`x+a_k\bmod6`$ with $`a_k=\sigma_kc_k+3b_k`$ and $`b_k\in\{0,1\}`$. Reversing the two masks at a cut changes its label $`\ell`$ to $`1-\ell\bmod6`$. In the positive sector the direct face is at clockwise coordinate $`x`$ and the reverse cut on the other face is at $`N-x+1`$. In the negative sector the bottom face is the direct one. The two folded differences are thus

```math
(N+a_0+a_1,\ N+a_2+a_3)\pmod6 .
```

Both entries belong to $`\{0,3\}`$. For the given side residue, root intercept and bits, allocate two endpoint deficits among the twelve labelled budgets. The total corner price must be at most $`112`$ on residues zero and three, and $`118`$ on residue five. Summing the necessary allocations gives the table. The residue-five row includes all allocations before colour restrictions, including coincident budget positions. [Clocks and corner accounting](grid-snakes-square-explicit-phase.md) · [Ordinary and pure resource prices](verify_square_residue_two.zip)

|Residue|$`(0,0)`$|$`(3,0)`$|$`(0,3)`$|$`(3,3)`$|
|---|---:|---:|---:|---:|
|0|14|8|8|0|
|3|14|8|8|0|
|5|50|24|24|0|

For a sector with matched clocks, the word count at a given complete port matching is bounded by $`g^k`$ times a polynomial in $`k`$ per $`k`$ six-column blocks. For an arbitrary sector the corresponding bound is $`\rho^k`$ times a polynomial. Every ordinary interval has at least one matched sector, and both sectors have the same length. The total ordinary length is at most $`n`$, the number of intervals is bounded, and choosing their locations, the exceptions and their cut data costs a polynomial factor. Hence $`M_0(n)\le Cn^K(g\rho)^{n/6}`$ on the three progressions. [Sector spectrum by clock offset](grid-snakes-sector-spectrum.md) · [Ordinary-interval counting](grid-snakes-square-recurrence.md)

## Three exterior matchings and their six scalar series

The supplied boards of sides $`23,27,30`$ have $`334,463,573`$ occupied cells. Their whole cores $`[7,N-7]^2`$ agree exactly with $`i-j\not\equiv c\pmod3`$ for $`c=0,1,1`$, respectively. The verifier checks the induced graph and both endpoints from the recorded cells. On each board make a zero-width cut in both folded sectors at the common time $`x=11,13,15`$, respectively. The positive sector uses $`(i,j)=(y,x),(N-x,N-y)`$ at its two faces for $`0\le y\le6`$, and the negative sector uses their transposes. Cut the occupied frame edges between $`x-1`$ and $`x`$. The two-mask boundary state includes depths zero through seven. Insert a word of length $`6k`$ with its end state equal to the starting cut state and its complete port pairing fixed in each sector. [Seed data](growth_three_residues_data.json) · [Cut reconstruction and verification](verify_growth_three_residues.py)

An incoming port on face $`s\in\{0,1\}`$ at depth $`y`$ has label $`7s+y`$. Add $`32`$ for an outgoing port and add $`100`$ to all labels in the second sector. Denote the original path endpoints by $`200,201`$. Every component left by the cuts carries exactly two ports or original endpoints. Joining this recovered exterior to the two target pairings in the verifier gives a single path from $`200`$ to $`201`$ visiting every port on each board.

Keep the frame prefix on each face and shift the suffix and $`N`$ by $`6k`$. On the three seeds even depth six agrees with the template. Put $`h=7`$ and $`D=N-2h`$. On the positive side, each track occupies differences $`j-i=a,a+1`$ with $`0\le a\le D`$ and $`a\equiv1-c\pmod3`$. Its $`2(D-a)+1`$ core vertices run from $`(h,h+a)`$ to $`(N-h-a,N-h)`$. Its contacts on the two paired faces have the same folded coordinate $`x=h+a`$. The negative side is obtained by transposition with $`c`$ replaced by $`-c`$. For $`c=1`$ the positive sector includes the track $`a=0`$, and for $`c=0`$ the centre line is vacant. An extremal track with $`a=D`$ has one vertex with two distinct frame edges. All contacts outside the insertion interval remain in the fixed prefixes or move with their suffixes. This leaves precisely the exterior pairing recovered at zero width. Inside the interval the degree test at depth seven fixes the inward connection at every occupied depth-seven cell. No modified column touches a corner overlap. The two-mask end states account for every crossing edge, and the target pairings give a single induced path for every admitted word pair. For each six-column block the fixed cut states give $`26`$ extra frame cells per face, and the template core gains $`8n-88`$ cells. Thus $`Q`$ stays fixed. These fillings attain the true maximum at every sufficiently large side in each progression. [Port contraction and area potential](grid-snakes-six-step.md)

With $`q(z)=1-28z-16z^2`$ and $`v(z)=1-57z-188z^2-164z^3+16z^4`$, the ordinary generating functions for the sector fillings by number $`k`$ of six-column blocks are as follows.

|Seed side|First sector|Second sector|
|---:|---|---|
|23|$`(2z+2z^2)/q(z)`$|$`(16z^2+104z^3+48z^4)/v(z)`$|
|27|$`(4z-56z^2-32z^3)/q(z)`$|$`(7z-14z^2-56z^3)/v(z)`$|
|30|$`(10z+4z^2-160z^3-64z^4)/v(z)`$|$`8z^2/q(z)`$|

Start from the identity matching, advancing six columns at a time and retaining the multiplicity of every word having the same state and complete pairing. Restrict each reachable matrix to states that can reach the specified output. The dimensions are $`(29,41),(15,29),(40,15)`$ in the displayed order. After multiplying the scalar outputs by their claimed denominators, the verifier checks the numerator coefficients followed by at least the useful matrix dimension many zero coefficients. Beyond the numerator these coefficients are scalar outputs of the same finite matrix, so Cayley–Hamilton extends each identity to all orders.

As an additional direct check, take $`k=2`$, extract actual twelve-column words for each of the six prescribed signatures and construct the three enlarged boards. Checking every grid edge, degree and component gives $`782`$ cells at side $`35`$, $`975`$ at side $`39`$ and $`1133`$ at side $`42`$.

All six numerators are positive at the corresponding $`1/g`$ or $`1/\rho`$. For the first fraction at side 27 use $`28/g+16/g^2=1`$. For the quartic fractions use $`1/\rho\lt 1/60`$. At side 30 the numerator factors as $`(10z+4z^2)(1-16z^2)`$. The quadratic has a unique dominant positive characteristic root. The cubic cofactor of the quartic has all its roots inside $`|t|\lt 4`$, so $`\rho`$ is simple and unique at its modulus. The product of the two sector counts is therefore asymptotic to $`C(g\rho)^k`$ with $`C\gt 0`$. The two independently chosen words can be read back from the disjoint frame interiors. The fixed frame cells still meet all four sides, so a shape has at most eight placements in its full bounding square. Writing $`n=n_0+6k`$ and using the upper estimate proves the asserted limits. [Root bounds](grid-snakes-sector-spectrum.md)

For a direct check, run `python verify_growth_three_residues.py` in the public proofs directory. It reads the three seed grids, recomputes all six scalar series and checks the ordinary and pure resource prices in the companion archive. The archive includes the instructions and sources for rebuilding those tables from the strip graph and checking them by the transposed corner enumeration. [Witness grids](growth_three_residues_data.json) · [Growth verifier](verify_growth_three_residues.py) · [Price certificate](verify_square_residue_two.zip)
