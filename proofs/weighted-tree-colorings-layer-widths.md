# Path minimality from nondecreasing layer sizes

**English** · [简体中文](weighted-tree-colorings-layer-widths.zh-CN.md) · [Overview](weighted-tree-colorings.md)

Give $`q\ge3`$ colors arbitrary positive weights $`w_i`$, with repetitions allowed. Write $`Z_T`$ for the sum, over all proper colorings of $`T`$, of the product of the vertex weights, and $`P_n`$ for the $`n`$-vertex path.

**Theorem.** Let $`T`$ have even order $`n`$. Either of the following conditions gives $`Z_T\ge Z_{P_n}`$.

1. Choose a path of positive odd length whose interior vertices have degree two. Count the vertices at each positive distance from the path, combining both ends. The nonempty layer sizes satisfy $`2\le c_1\le\cdots\le c_h`$.
2. There is a vertex from which the nonempty positive-distance layers have nondecreasing sizes. The vertex can be a leaf.

At unequal weights every covered nonpath satisfies the strict inequality. At equal weights $`w_i=c`$, the common value is $`q(q-1)^{n-1}c^n`$. Vertices in one layer can have different numbers of children, including zero. The two ends in the first condition can have different rooted subtrees.

## Averaging a whole layer

Put $`A_{ij}=w_j{\bf1}_{i\ne j}`$, let $`\lambda`$ be its Perron eigenvalue, and use $`Q=A/\lambda`$ and $`\langle f,g\rangle_w=\sum_iw_i f_i g_i`$. For a $`t`$-edge path set

```math
N_t=\langle{\bf1},Q^t{\bf1}\rangle_w
    =\lambda^{-t} Z_{P_{t+1}},\qquad
B_t(f,g)=\langle f,Q^t g\rangle_w,\qquad b_t(f)=B_t(f,f)/N_t .
```

Orient the exterior edges away from the chosen path. Let $`H_v`$ be the conditional contribution below $`v`$, excluding its own color weight and divided by $`\lambda`$ for each edge below it. The recursion is $`H_v=\prod_{u\text{ child of }v} QH_u`$, with leaf value $`{\bf1}`$. All products, powers and inequalities between vectors are coordinatewise. Let $`g_j`$ be the geometric mean of the $`H_v`$ over layer $`j`$. Each next-layer vertex has exactly one parent, so

**(1)**

```math
g_j=
\left(\prod_{u\text{ in layer }j+1}(QH_u)^{1/c_{j+1}}\right)^{c_{j+1}/c_j}
\ge (Qg_{j+1})^{c_{j+1}/c_j}.
```

For each row of $`Q`$, generalized Hölder gives $`Q(\prod H_u^{1/m})\le\prod(QH_u)^{1/m}`$, with $`m=c_{j+1}`$. Leaves in layer $`j`$ contribute empty products. Define $`f_h={\bf1}`$ and $`f_j=(Qf_{j+1})^{c_{j+1}/c_j}`$ for $`1\le j\lt h`$. Thus $`g_j\ge f_j`$ for any positive layer sizes.

Let $`d`$ be the length of the chosen path, $`S=\sum_jc_j`$, and let $`F,G`$ be its two endpoint products. Under the symmetric law $`\pi_t(i,j)=w_i(Q^t)_{ij}/N_t`$, the arithmetic–geometric mean inequality on the two orientations gives

**(2)**

```math
\frac{Z_T}{\lambda^{d+S}N_d}
=\mathbb E_{\pi_d}[F(I)G(J)]
\ge b_d(\sqrt{FG})
\ge b_d\!\left((Qf_1)^{c_1/2}\right).
```

Indeed $`FG=\prod_{u\text{ in layer }1}QH_u`$, so the last step is Hölder again. The one-dimensional recursion and (2) apply to arbitrary positive layer sizes, including decreasing ones.

## Comparing the reflected expression with the path

Under $`\pi_t`$, $`b_t(Y)=\mathbb E[Y(I)Y(J)]`$. For a real exponent $`a\ge1`$, Jensen gives $`b_t(Y^a)\ge b_t(Y)^a`$. Self-adjointness gives $`b_t(QY)=(N_{t+2}/N_t)b_{t+2}(Y)`$. Under the first condition of the theorem, all exponents in (2) and in the recursion for $`f_j`$ are at least one. Applying the two formulas down the layers yields

**(3)**

```math
\log\frac{Z_T}{\lambda^{d+S}N_d}
\ge \frac12\sum_{j=0}^{h-1} c_{j+1}\,\Delta_j,\qquad
\Delta_j=\log\frac{N_{d+2j+2}}{N_{d+2j}} .
```

For odd $`d`$, the $`\Delta_j`$ are nonnegative and nonincreasing. Indeed $`Q`$ is similar to $`(vv^{\mathsf T}-\mathrm{diag}(w))/\lambda`$, $`v_i=\sqrt{w_i}`$, with one positive eigenvalue $`1`$. Positivity of $`Q^2`$ puts the other eigenvalues in $`(-1,0)`$. Hence $`N_{d+2x}=C-\sum_\nu a_\nu u_\nu^{2x}`$ at integer $`x\ge0`$, with $`C\gt 0,\ a_\nu\ge0,\ 0\lt u_\nu\lt 1`$. This positive, nondecreasing, concave continuation has concave logarithm, giving the claim. For real $`m_j\ge0`$ with total $`S=2K`$, partial summation now gives

**(4)**

```math
\sum_{j\lt r}m_j\ge\min(2r,S)\quad(r\ge1)
\quad\Longrightarrow\quad
\tfrac12\sum_jm_j\Delta_j\ge\sum_{j\lt K}\Delta_j
=\log(N_{d+S}/N_d).
```

Here and below depth indices begin at zero and $`r`$ in (4) is an integer. Since $`n=d+S+1`$ is even, $`S`$ is even. Every nonempty layer has width at least two, so (4) applies to the coefficients in (3).

**Strictness.** A positive-length path message $`Q^\ell{\bf1}`$ is strictly decreasing across unequal weights. This follows by simultaneous induction that $`M_\ell=A^\ell{\bf1}`$ is decreasing and $`w_iM_\ell(i)`$ increasing in $`w_i`$. For $`w_i\gt w_j`$, the latter difference at the next step contains the strictly positive term $`(w_i-w_j)\sum_{k\ne i,j}w_kM_\ell(k)`$. For any odd $`t\ge1`$, the product of such a message at the two endpoints is nonconstant under $`\pi_t`$, as can be seen by pairing each of two different-weight colors with the same third color. Both resulting states have positive mass.

If any exponent in $`c_1/2,c_2/c_1,\ldots,c_h/c_{h-1}`$ exceeds one, at the last such exponent the input is a positive-length path message. Jensen is strict there. If all exponents are one, every width equals two. In a nonpath choose a deepest vertex with at least two exterior children. If it lies in a positive layer, it has exactly two children and the other vertex in its layer is a leaf. Their contributions are $`H`$, a product of two positive-length path messages, and $`{\bf1}`$. Thus $`H`$ differs at two unequal-weight colors. In the row of $`Q`$ indexed by a third color, Cauchy–Schwarz gives a strict inequality $`Q\sqrt H\lt \sqrt{(QH)(Q{\bf1})}`$. This strictness enters the preceding layer in (1), or the last step of (2) at layer one. A strict coordinate propagates to some coordinate at each application of $`Q`$, and strictly increases $`b_d`$ on positive vectors. If all branching occurs at the path endpoints, one endpoint carries both path arms and the other none. Their product on the occupied side is nonconstant, so the orientation average in (2) is strict on an off-diagonal pair. This proves the first assertion.

## Layers about a vertex

Now choose a vertex of degree $`r\ge2`$ and write $`n_1=r\le n_2\le\cdots\le n_h`$ for its layer sizes. Use the same recursion for $`f_j`$ with widths $`n_j`$. Hölder at the root gives

```math
\lambda^{-(n-1)}Z_T\ge\sum_i w_i(Qf_1)_i^r
 =B_1\big((Qf_1)^{r-1},f_1\big).
```

For positive $`U,V`$ and odd $`t`$, $`B_t(U,V)/N_t\ge\sqrt{b_t(U)b_t(V)}`$. The form has one positive direction and is negative definite on the $`B_t`$-orthogonal complement of $`U`$, which proves this reverse Cauchy–Schwarz inequality. On the two factors, use Jensen for $`r-1`$ and the layer ratios, and apply the edge formula as in (3). The resulting depth coefficients are

```math
m_j=\frac{(r-1)n_{j+1}+n_{j+2}}{r}\quad(j\ge0),
```

with out-of-range layer sizes zero. The two summands count the factors from $`(Qf_1)^{r-1}`$ and $`f_1`$, respectively. Their sum over $`j`$ is $`n-2`$, and every layer before the last has $`m_j\ge r\ge2`$. On reaching the last layer the whole total has been counted. Formula (4) applies with $`d=1`$. If some layer ratio exceeds one, its last occurrence gives strict Jensen. Otherwise $`n=1+rh`$ is even, so $`r\ge3`$ and $`r-1\gt 1`$ gives strict Jensen at the root.

Finally suppose the chosen vertex is a leaf. In a nonpath follow the initial chain of length $`e\ge1`$ to the first branching vertex $`v`$. The forward widths beyond $`v`$ form a nondecreasing sequence $`a_1,\ldots,a_h`$ with $`a_1\ge2`$. When $`e`$ is odd, take the whole chain as the base path. When $`e`$ is even, start the base one edge past the leaf and end at $`v`$, leaving a single exterior leaf on the near side. In both cases use reverse Cauchy–Schwarz on the two endpoints. On the $`v`$ side apply (1) to its forward layers and Jensen with exponents $`a_1,a_2/a_1,\ldots,a_h/a_{h-1}`$. The near side contributes either $`1`$ or one exact edge factor. Thus the depth coefficients are $`a_{j+1}`$, plus one at $`j=0`$ in the even-chain case. Every nonempty layer reaches two, so (4) applies. At least the first forward exponent exceeds one, and the last such exponent gives strictness as before. A tree with no branching is already a path.

[Diameter at most four and even-order diameter five](weighted-tree-colorings-diameter.md) · [Depth comparison by reflection](weighted-tree-colorings-odd-connector-reflection.md) · [Galvin et al., Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)
