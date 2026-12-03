# Weighted tree colorings with four colors and at most fourteen leaves

**English** · [简体中文](weighted-tree-colorings-fourteen-leaves.zh-CN.md)

For positive color weights $`w_1,\dots,w_4`$, let $`Z_T(w)`$ be the sum of $`\prod_{v\in V(T)}w_{\sigma(v)}`$ over colorings $`\sigma`$ that give adjacent vertices different colors. A branching vertex has degree at least three.

**Theorem.** Let $`T`$ be an $`n`$-vertex tree with at most two branching vertices and at most fourteen leaves. For four colors of arbitrary positive weights,

```math
Z_T(w)\ge Z_{P_n}(w).
```

If at least two color weights differ, equality holds exactly for paths. If all four weights equal $`c`$, every $`n`$-vertex tree has value $`4\cdot 3^{n-1}c^n`$. The theorem allows arbitrary positive segment lengths and repeated weight values among the four colors.

The proof reduces to 32 cases and checks their coefficients with exact integers. [Verification script](../code/verify_weighted_tree_colorings_fourteen_leaves.py)

## Path messages and segment reductions

Set $`A_{ij}=w_j\mathbf1_{i\ne j}`$, $`M_a=A^a\mathbf1`$, and $`\langle f,g\rangle_w=\sum_iw_if_i g_i`$. The message $`M_a(i)`$ is the weight of colorings of a path arm of $`a`$ edges with its starting color fixed at $`i`$, omitting the starting vertex weight. Detailed balance makes $`A`$ self-adjoint in this inner product. We write $`L_j=\langle\mathbf1,A^j\mathbf1\rangle_w=Z_{P_{j+1}}`$.

For $`x=w_i>y=w_j`$, the recursions

```math
\begin{aligned}
M_{a+1}(j)-M_{a+1}(i)&=xM_a(i)-yM_a(j),\\[0pt]
xM_{a+1}(i)-yM_{a+1}(j)
&=(x-y)\sum_{h\ne i,j}w_hM_a(h)+xy\bigl(M_a(j)-M_a(i)\bigr)
\end{aligned}
```

show by induction from $`M_0=\mathbf1`$ that $`M_a(i)<M_a(j)`$ for $`a\ge1`$ and $`xM_a(i)>yM_a(j)`$ for $`a\ge0`$. Equal weights give equal message coordinates. Products of arm messages therefore decrease with the color weight.

If two arms of lengths $`a,b`$ meet at a center, delete the first edge of the $`b`$-arm and reattach its first vertex to the tip of the $`a`$-arm. They become one arm of length $`a+b`$ on the same vertices. If $`J`$ is the remaining factor at that center, the change is

**(1)**

```math
Z_{\rm old}-Z_{\rm new}
=\tfrac12\sum_{i,j}w_i(A^a)_{ij}(J_i-J_j)\bigl(M_b(i)-M_b(j)\bigr).
```

This follows by expanding $`M_aM_b-A^aM_b`$ and swapping $`i,j`$ in half the terms by detailed balance. A spider is a tree with just one branching vertex. In a spider, $`J`$ is a product of arm messages, so (1) allows repeated merging into a path. The first merge for a nonpath spider is strict at unequal weights because another arm remains and $`(A^a)_{ij}>0`$ for $`i\ne j`$. Indeed $`A`$ has positive off-diagonal entries and $`A^2`$ has all entries positive.

For a nonnegative vector $`H`$ that is nonincreasing with the weight, the difference identity

```math
(A^2H)_i-(A^2H)_j
=xy(H_i-H_j)-(x-y)\sum_{h\ne i,j}w_hH_h
```

shows that $`A^2H`$ has the same order and preserves strict inequalities across unequal weights. When a connector between two branching vertices has even length $`d`$, the factor transmitted by it is $`A^dG`$, with $`G`$ the product of the opposite arm messages. It has the required order for (1), so the first merge is strict at unequal weights and further merges reduce to a spider.

For exactly four colors, the determinant lemma applied to $`A=\mathbf1w^{\mathsf T}-\mathrm{diag}(w)`$ gives

```math
\det(tI-A)=t^4-e_2(w)t^2-2e_3(w)t-3e_4(w),
```

where $`e_j(w)`$ is the elementary symmetric polynomial of degree $`j`$ in the four weights. Fix all segments except one, and let $`\Delta_\ell`$ be the tree value minus its same-order path value when that segment has length $`\ell`$. Both values are linear forms in $`A^\ell`$. A segment of length zero identifies its endpoints, counting the merged vertex once. By Cayley–Hamilton,

**(2)**

```math
\Delta_\ell=e_2(w)\Delta_{\ell-2}
+2e_3(w)\Delta_{\ell-3}
+3e_4(w)\Delta_{\ell-4}\qquad(\ell\ge4).
```

The coefficients are positive. Shortening or contracting a segment never increases the number of leaves or branching vertices in this family. Shortening by two edges in (2) preserves a positive segment length and every branching vertex.

At two branching vertices $`u,v`$ joined by a connector of length $`d`$, an arm of length $`d`$ at $`v`$ gives a second reduction. If $`z`$ is its leaf, detach any arm at $`u`$ and reattach its first vertex to $`z`$. The order is preserved and the leaf count decreases by one. Fix the color $`i`$ at $`v`$ and omit the arms at $`u`$. The endpoint colors of the two bare paths to $`u`$ and $`z`$ are independent with common law $`p_i(j)=(A^d)_{ij}/M_d(i)`$. If $`F,G`$ are the products of the retained and moved arm messages at $`u`$, the conditional old-minus-new difference is a positive factor times $`\mathrm{Cov}_{p_i}(F,G)`$. The covariance is nonnegative because both functions decrease with the weight. A choice of $`i`$ different from two unequal-weight colors puts both colors in the support and makes the difference strict. After reattachment, $`u`$ has degree at least two, $`z`$ has degree two, and the result still has at most two branching vertices.

## Restoring equal arms and multiplying arm counts

Fix an odd connector length $`d`$. Allow the arm collection at either marked endpoint to be empty. Let $`F,G`$ be the two products of arm messages and use the symmetric probability law $`\pi_{ij}=w_i(A^d)_{ij}/L_d`$. If $`S`$ is the total external length, put $`r=d+S`$.

Let $`\lambda`$ be the Perron eigenvalue of $`A`$. With $`W=\mathrm{diag}(w)`$ and $`v_i=\sqrt{w_i}`$, the similar symmetric matrix $`W^{1/2}AW^{-1/2}=vv^{\mathsf T}-W`$ has one positive eigenvalue and all others negative. This follows by restricting its quadratic form to $`v^\perp`$. Since $`A^2`$ is positive, each negative eigenvalue $`\theta`$ has $`|\theta|<\lambda`$. The normalized path values satisfy

**(3)**

```math
N_j=\frac{L_j}{\lambda^j}
=C+(-1)^j\sum_{\theta\lt 0}c_\theta\bigl(|\theta|/\lambda\bigr)^j,
```

where $`C>0`$ and $`c_\theta\ge0`$ are squared weighted projection norms of $`\mathbf1`$. Some $`c_\theta>0`$ at unequal weights, since the row sums of $`A`$ vary. Then $`N_j`$ decreases strictly to $`C`$ along even indices and increases strictly to $`C`$ along odd ones. The odd-index formula in (3) also gives a positive, increasing, strictly concave function of a real exponent $`j\ge1`$. Taking its logarithm and adding $`j\log\lambda`$ gives a strictly concave extension of $`\log L_j`$ from odd indices.

If $`T^+`$ adds an arm of length $`b`$ at each end, define

```math
H(i,j)=\tfrac12(F_iG_j+F_jG_i),\qquad Y(i,j)=M_b(i)M_b(j).
```

Order the colors by weight. Both functions are coordinatewise nonincreasing in the sorted endpoint colors. Positive association of the sorted endpoints of an odd connector, proved in the companion note, gives the first inequality below. [Odd-connector association](weighted-tree-colorings-endpoint-association.md)

**(4)**

```math
\frac{Z_{T^+}}{Z_T}
=\frac{\mathbb E_\pi[HY]}{\mathbb E_\pi H}
\ge\mathbb E_\pi Y
=\frac{L_{d+2b}}{L_d}
\ge\frac{L_{r+2b}}{L_r}.
```

The equality for $`\mathbb E_\pi Y`$ follows from self-adjointness of $`A`$. If $`r`$ is odd, the final inequality follows from concavity of the odd-index extension, with strictness when $`r>d`$ and the weights are unequal. If $`r`$ is even and the weights are unequal, the left and right ratios in that final inequality are respectively above and below $`\lambda^{2b}`$ by (3). If $`r=d`$, both trees are paths. In particular, a comparison proved after removing one common arm from each end transfers back through (4).

Let $`T^{(g)}`$ multiply the number of occurrences of every arm at its own endpoint by an integer $`g\ge2`$, with $`S>0`$. The ordered endpoint integrand $`F_iG_j`$ is raised to the power $`g`$, so Jensen's inequality gives

```math
\frac{Z_{T^{(g)}}}{L_d}
\ge\left(\frac{Z_T}{L_d}\right)^g.
```

At unequal weights, $`L_{d+gS}/L_d<(L_{d+S}/L_d)^g`$. For even $`S`$ this is strict concavity at $`d,d+S,d+gS`$. For odd $`S`$, (3) gives $`N_d<C<N_{d+S}`$ and $`N_{d+gS}\le N_{d+S}`$, whether $`g`$ is even or odd. Apply these to $`N_d(N_{d+S}/N_d)^g>N_{d+S}`$ and restore the powers of $`\lambda`$. Thus whenever $`Z_T\ge L_{d+S}`$, the tree $`T^{(g)}`$ is strictly above its own path at unequal weights.

## The reduced cases

Fix unequal positive weights. Among nonpath trees in the theorem with $`Z_T\le Z_{P_n}`$, choose one of least order and then with the fewest leaves at that order, if any exists. Spiders and positive even connectors were handled above. A segment of length at least four contradicts (2), since every shortened tree has lower order and the term $`\Delta_{\ell-2}`$ is for a nonpath. We are left with an odd connector $`d\in\{1,3\}`$ and external arms of lengths at most three.

An external arm of length $`d`$ permits the reattachment above, which decreases both the partition function and the number of leaves at fixed order. A length shared by the two centers can be removed once at each end. The result has fewer vertices, and (4) gives a strict comparison upon restoring the pair because at least one external arm remains at each center. Thus a smallest failure can have neither an arm of length $`d`$ nor a common arm length. There are only two lengths available, $`2`$ and $`4-d`$. The two nonempty arm collections must use different lengths, so one consists of $`m`$ arms of length $`2`$, and the other of $`k`$ arms of length $`4-d`$, where $`m,k\ge2`$.

If $`k`$ is even, the total external length is even and each length occurs at least twice. The odd-connector theorem for repeated arm lengths gives strictness. [Repeated arm lengths](weighted-tree-colorings-endpoint-association.md)

The case $`m\le3`$ follows from a direct message inequality. For $`x=w_i>y=w_j`$, put $`R=\sum_{h\ne i,j}w_h`$ and $`C_0=xy+2e_2((w_h)_{h\ne i,j})>0`$. The two messages are $`M_2(i)=C_0+(x+2y)R`$ and $`M_2(j)=C_0+(2x+y)R`$. If $`\tau=(y/x)^{1/3}`$, then

```math
\frac{M_2(i)}{M_2(j)}
>\frac{x+2y}{2x+y}>\tau,\qquad
\frac{1+2\tau^3}{2+\tau^3}-\tau
=\frac{(1-\tau)^3(1+\tau)}{2+\tau^3}.
```

Consequently $`w_iM_2(i)^m`$ increases with the color weight for $`m\le3`$. For $`H=M_2^m`$, we have $`(AH)_i-(AH)_j=yH_j-xH_i\le0`$. Since $`d`$ is odd, $`A^dH`$ is nonincreasing by the $`A^2`$ difference identity. This gives the required order in (1) for successive merges at the other center until a spider remains. Its branching vertex still has the $`m`$ length-two arms and one arm through the connector, so its path comparison is strict. The same inequality also enters the analytic results for arbitrary multiplicities of color weights. [Four weight values](weighted-tree-colorings-four-values.md)

If $`g=\gcd(m,k)>1`$, a tree with $`m/g`$ and $`k/g`$ arms of the respective lengths has smaller order and satisfies the comparison. The preceding multiplicity argument then gives the strict comparison for the original tree. The remaining profiles have

**(5)**

```math
d\in\{1,3\},\qquad
m\ge4,\qquad k\ge3\text{ odd},\qquad
\gcd(m,k)=1,\qquad m+k\le14.
```

The certificate checks both connector lengths. The $`d=3`$ profiles also admit a strict leaf reattachment proof. [Leaf reattachment across a three-edge connector](weighted-tree-colorings-three-edge-graft.md)

**Arbitrary color multiplicities.** The structural reduction also holds without a leaf bound for exactly four distinct weight values, each shared by any positive number of colors. Use the four-by-four grouped transfer from the analytic proof in place of (2). Its nonnegative recurrence has a positive coefficient at shortening by two, so the minimality argument still applies. The arm messages, association, and path-moment comparisons before (5) hold for any number of colors. Omitting the leaf bound in (5) and applying the three-edge graft leaves only adjacent centers carrying $`m`$ length-two arms and $`k`$ length-three arms under the same coprimality and parity conditions. The coefficient calculation below is for four individual colors.

## Exact coefficient certificate

For each connector length, the admissible values $`k=3,5,7,9`$ give respectively $`6,5,3,2`$ choices for $`m`$ in (5). For all 32 profiles the script compares $`Z_T-Z_{P_n}`$ under the substitution

```math
(w_1,w_2,w_3,w_4)=(x,x+y,x+y+z,x+y+z+t),
\qquad x>0,\quad y,z,t\ge0.
```

The coefficient of a monomial in $`y,z,t`$ determines the exponent of $`x`$ by homogeneity, so the script puts $`x=1`$. It roots the tree and the path and computes their partition functions separately. At each vertex $`v`$, the value with fixed color $`i`$ is

```math
f_v(i)=w_i\prod_{u\ {\rm child\ of}\ v}\sum_{j\ne i}f_u(j).
```

To encode coefficients, take $`h=n+1`$ and take $`B`$ to be a power of $`256`$ greater than $`16^n`$. Substitute $`y=B`$, $`z=B^h`$, and $`t=B^{h^2}`$. The exponent of $`B`$ records the three gap exponents. Every coefficient in either partition function is bounded by its evaluation at unit gaps, which is at most $`4^n4^n=16^n`$ because each of the at most $`4^n`$ colorings has weight at most $`4^n`$. Each coefficient therefore occupies one base-$`B`$ digit, with no carry. The script reads the two integers separately and compares their digits at every exponent triple with sum at most $`n`$. [Integer certificate](../code/verify_weighted_tree_colorings_fourteen_leaves.py)

All coefficients of the differences are nonnegative. The minima of the three pure quadratic gap coefficients over the sixteen profiles of each connector length are

| Connector length | $`x^{n-2}y^2`$ | $`x^{n-2}z^2`$ | $`x^{n-2}t^2`$ |
| --- | ---: | ---: | ---: |
| $`1`$ | 112026102 | 149368136 | 112026102 |
| $`3`$ | 2194962 | 2926616 | 2194962 |

If the four weights are unequal, at least one ordered gap is positive. Its pure quadratic coefficient yields a strict difference for every profile. This contradicts the choice of a smallest failure and proves the theorem. The general weighted path-minimization question is Problem 6.4 of Galvin, Marmorino, McMillon, Nir, and Redlich. [Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)
