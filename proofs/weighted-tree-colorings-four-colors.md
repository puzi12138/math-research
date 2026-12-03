# Four colors: a degree-(4,3) double-spider family

**English** · [简体中文](weighted-tree-colorings-four-colors.zh-CN.md)

Let $w=(w_1,w_2,w_3,w_4)$ be positive color weights. For a tree $T$, write

$$
Z_T(w)=\sum_{\sigma\ {\rm proper}}\prod_{v\in V(T)}w_{\sigma(v)},
$$

where adjacent vertices receive different colors.

## The theorem

Suppose that $T$ has exactly two branching vertices $u,v$, with degrees four and three, joined by a path of length $d\ge1$. Thus $u$ has three external arms and $v$ has two. The arm lengths are arbitrary positive integers. If $T$ has $n$ vertices, then

$$
Z_T(w)\ge Z_{P_n}(w).
$$

Equality holds for all $T$ when $w_1=w_2=w_3=w_4$. If the four weights are not all equal, the inequality is strict.

The theorem covers this degree pair for arbitrary positive four-color weights. The unrestricted four-color tree problem and other degree pairs require separate arguments.

## Transfer notation and elementary reductions

Put

$$
A_{ij}=w_j{\bf1}_{i\ne j},\qquad M_\ell=A^\ell{\bf1},\qquad
\langle f,g\rangle_w=\sum_iw_i f(i)g(i).
$$

Detailed balance gives

$$
w_i(A^\ell)_{ij}=w_j(A^\ell)_{ji}.
$$

If two arms of lengths $a,b$ meet at a vertex and $J$ is the contribution of the rest of the tree at that vertex, detaching the first edge of the $b$-arm and attaching it to the leaf of the $a$-arm gives an arm of length $a+b$. The number of vertices is preserved, and

**(1)**

$$
Z_{\rm old}-Z_{\rm new}
=\frac12\sum_{i,j}w_i(A^a)_{ij}
  (J_i-J_j)(M_b(i)-M_b(j)).
$$

Every positive path message $M_b$ decreases as the color weight increases. The same holds for a product of arm messages. Consequently, (1) is nonnegative whenever $J$ has the same order. This is the standard arm-merging identity used in the [three-color proof](weighted-tree-colorings-three-colors.md#1-path-messages-and-merging-arms).

For an even connector, the $A^2$ difference identity preserves this order and makes it strict across unequal weights. Repeated arm merging at the two centers therefore reduces the tree to a path. This handles every even $d$.

The characteristic polynomial of $A$ is

$$
\det(\lambda I-A)=\lambda^4-e_2\lambda^2-2e_3\lambda-3e_4,
$$

where $e_r$ is the $r$-th elementary symmetric polynomial in the four weights. Cayley–Hamilton gives

**(2)**

$$
A^4=e_2A^2+2e_3A+3e_4I.
$$

Fix all segments except one and let $\Delta_\ell$ be the difference between the decorated tree and the path after that segment has length $\ell$. Both partition functions are linear forms in $A^\ell$, with the path having the same total number of vertices. Hence (2) gives

**(3)**

$$
\Delta_\ell=e_2\Delta_{\ell-2}+2e_3\Delta_{\ell-3}+3e_4\Delta_{\ell-4}
\qquad(\ell\ge4).
$$

All coefficients are positive. It is therefore enough to check segment lengths $0,1,2,3$. A zero arm or zero connector reduces to a path, a spider, or a double-spider with two trivalent centers, covered by the preceding arm and [odd-connector lemmas](weighted-tree-colorings-odd-bridge.md). For a nonpath, the $\Delta_{\ell-2}$ term keeps the segment positive and the branching pattern, so strictness propagates through (3) when the weights are unequal.

## Odd connectors and the matching-arm move

After the reduction, an odd connector has $`d=1`$ or $`d=3`$. Suppose an external arm at $`v`$ has length $`d`$, and let $`z`$ be its leaf. Detach an arm at $`u`$ from its first edge and attach that edge to $`z`$. Fix the color $`i`$ at $`v`$ and first omit the arms at $`u`$. The two bare paths of length $`d`$ then give independent endpoint colors with common law $`p_i(j)=(A^d)_{ij}/M_d(i)`$. Let $`F`$ be the product of the retained arm messages at $`u`$ and $`G`$ the moved arm message. Restoring the arms gives $`\mathbb E_{p_i}[FG]`$ before the move and $`\mathbb E_{p_i}[F]\mathbb E_{p_i}[G]`$ after it, times the same positive factor in both cases. Their difference is therefore a positive factor times the covariance. Both functions decrease in the color weight, so the covariance is nonnegative. With four colors and unequal weights, some conditional law sees two unequal weights, giving strict positivity. If the matched arm is at $`u`$, use the same move with the two centers exchanged.

The move removes one external arm. It leaves a spider when the other center drops below degree three, and otherwise leaves two trivalent centers at odd distance. Thus these cases are covered by the preceding lemmas.

It remains to consider the case where no external arm has length $d$. Since all reduced lengths are in $`\{1,2,3\}`$, the remaining arm lengths are

```math
\{2,3\}\quad(d=1),\qquad \{1,2\}\quad(d=3).
```

There are three arms at one center and two at the other. Up to permutations within each center, this gives $4\cdot3=12$ profiles for each connector length, hence 24 profiles in total.

## Exact certificate for the 24 profiles

Order the weights and write

$$
(w_1,w_2,w_3,w_4)=(x,x+y,x+y+z,x+y+z+t),
$$

with $x>0$ and $y,z,t\ge0$. For each profile, compute $Z_T-Z_{P_n}$ by the transfer matrix, multiply the arm messages at each center, and contract across the connector. Homogeneity lets the certificate store only the exponents of $y,z,t$, with the omitted exponent of $x$ restored from the total degree $n$.

The exact integer-arithmetic certificate [verify_q4_five_leaf.py](../code/verify_q4_five_leaf.py) checks every coefficient in all 24 polynomials. Every coefficient is nonnegative. The coefficients of $x^{n-2}y^2$, $x^{n-2}z^2$, and $x^{n-2}t^2$ are strictly positive in every profile. The minimum values over the 12 profiles at $d=1$ are respectively

$$
(22656,30208,22656),
$$

and the corresponding minima over the 12 profiles at $d=3$ are

$$
(2130,2840,2130).
$$

Thus a positive gap between any two consecutive ordered weights makes the polynomial difference strict. This completes the finite base cases, and (3) completes the reduction for arbitrary arm and connector lengths.

The certificate is a finite exact polynomial proof. Its completeness comes from the characteristic recurrence, the matching-arm move, the even-connector reduction, and the 24-profile enumeration.

When all weights equal $c$, every tree on $n$ vertices has

$$
Z_T(c,c,c,c)=4\cdot3^{n-1}c^n,
$$

so equality is attained.
