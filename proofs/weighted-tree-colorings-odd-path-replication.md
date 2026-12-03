# Replicating rooted trees along an odd path

**English** · [简体中文](weighted-tree-colorings-odd-path-replication.zh-CN.md) · [Overview](weighted-tree-colorings.md)

Fix $`q\ge3`$ colors with positive real weights $`w_1,\ldots,w_q`$. Let $`Z_T`$ be the sum of $`\prod_{v\in V(T)}w_{\sigma(v)}`$ over all proper colorings of $`T`$, and write $`R(T)=Z_T/Z_{P_{|T|}}`$. We extend the replication inequality for path arms at the two ends of an odd connector to arbitrary rooted trees attached anywhere along the path. [Earlier endpoint replication inequality](weighted-tree-colorings-fourteen-leaves.md#restoring-equal-arms-and-multiplying-arm-counts)

## Replication theorem

Start with a path of odd length $`d\ge1`$. At each path vertex attach a finite collection of disjoint rooted trees by adding one edge to the root of each. Let $`S`$ be the total number of vertices in the attached trees, and let $`T_g`$ have $`g`$ disjoint copies of each attached tree at its original attachment vertex. It has $`d+1+gS`$ vertices. For every integer $`g\ge2`$,

```math
 R(T_g)\ \ge\ R(T_1)^g .
```

The inequality is strict whenever $`S\gt 0`$ and the weights are unequal. If $`S=0`$, both trees are paths. If every weight equals $`c`$, any tree on $`n`$ vertices has value $`q(q-1)^{n-1}c^n`$, so both ratios are one.

**Proof.** Set $`L_j=Z_{P_{j+1}}`$, let $`\lambda`$ be the Perron eigenvalue of the transfer matrix $`A_{ij}=w_j\mathbf1_{\{i\ne j\}}`$, and put $`N_j=L_j/\lambda^j`$. Sample a proper coloring $`\sigma`$ of the bare $`d`$-edge path with probability $`\prod_{v}w_{\sigma(v)}/L_d`$. For a rooted tree attached at $`v`$, its conditional contribution is the weight sum of its own proper colorings with root color different from $`\sigma(v)`$. Let $`H(\sigma)`$ be the product of these contributions for one collection of attachments, divided by $`\lambda^S`$. Given $`\sigma`$, the copies can all be colored independently. Thus

```math
 \frac{Z_{T_g}}{\lambda^{d+gS}}=N_d\,\mathbb E H^g,\qquad
 \frac{R(T_g)}{R(T_1)^g}
 =\frac{\mathbb E H^g}{(\mathbb E H)^g}
   \frac{N_{d+S}^g}{N_d^{g-1}N_{d+gS}} .
```

Jensen's inequality bounds the first factor below by one. For the second, $`A`$ is self-adjoint for $`\langle f,h\rangle_w=\sum_i w_if_ih_i`$, and $`L_j=\langle\mathbf1,A^j\mathbf1\rangle_w`$. Its symmetric conjugate is $`zz^{\mathsf T}-\mathrm{diag}(w_i)`$, where $`z_i=\sqrt{w_i}`$. The form is negative definite on $`z^\perp`$, and $`A^2`$ is positive since $`q\ge3`$. Its remaining eigenvalues $`\theta`$ therefore satisfy $`-\lambda\lt \theta\lt 0`$. The spectral expansion gives

```math
 N_j=C+(-1)^j\sum_{\theta\lt 0} c_\theta t_\theta^j,\qquad
 t_\theta=|\theta|/\lambda,\quad 0\lt t_\theta\lt 1.
```

Here $`C\gt 0`$ and $`c_\theta\ge0`$ are squared projection norms of $`\mathbf1`$. At unequal weights $`A\mathbf1`$ is nonconstant, so at least one $`c_\theta`$ is positive. Even moments then decrease strictly to $`C`$ and odd moments increase strictly to $`C`$. For real $`x\ge1`$ the function $`f(x)=C-\sum_{\theta\lt 0}c_\theta t_\theta^x`$ is positive since $`f(1)=N_1\gt 0`$ and $`f`$ increases. Its second derivative is strictly negative, hence $`\log f`$ is strictly concave.

If $`S\gt 0`$ is even, $`d,d+S,d+gS`$ are odd. Apply this strict concavity at their middle argument, using $`d+S=(1-1/g)d+(d+gS)/g`$. It gives $`N_{d+S}^g\gt N_d^{g-1}N_{d+gS}`$. If $`S`$ is odd, $`N_{d+S}\gt C\gt N_d`$. For even $`g`$, $`N_{d+gS}\lt C`$. For odd $`g`$, the two indices $`d+S\lt d+gS`$ are even and $`N_{d+gS}\lt N_{d+S}`$. Thus $`N_d(N_{d+S}/N_d)^g\gt N_{d+S}\gt N_{d+gS}`$ in both cases. This proves strictness for every nonempty collection of attachments.

## Consequences

**Multiplicity restriction.** At fixed unequal weights, let $`T`$ be a least-order tree with $`R(T)\lt 1`$, or a least-order nonpath with $`R(T)\le1`$. For every odd-length path in $`T`$, record the positive multiplicities of its off-path components, indexed by attachment vertex and rooted isomorphism type. Their greatest common divisor is one. Indeed, for a nonpath there is at least one such component. If all multiplicities were divisible by $`g\ge2`$, retaining one copy out of every $`g`$ would give a smaller tree $`T_1`$. The strict inequality $`R(T_1)^g\lt R(T)\le1`$ would give a strict reverse comparison on $`T_1`$, even when $`R(T)=1`$.

**Trees on at most eight vertices.** For every $`q\ge3`$ and every positive weight vector, $`Z_T\ge Z_{P_n}`$ for each tree of order $`n\le8`$. Equality holds precisely when $`T`$ is a path or the weights are all equal.

First consider a nonpath with at most two branching vertices, where a branching vertex has degree at least three. A nonpositive comparison at unequal weights on this fixed tree can be retained at a positive palette with at least three actual colors and at most $`\max\{2,\lfloor(n-1)/2\rfloor\}`$ distinct weight values, with unrestricted multiplicities. For $`n\le12`$ this permits at most five distinct values. The five-value theorem gives a strict comparison on this entire class, so this covers all its trees through order twelve. [Fixed-tree reduction of the number of distinct weights](weighted-tree-colorings-weight-classes.md) · [Five-value theorem for at most two branching vertices](weighted-tree-colorings-five-values.md)

For a tree on at least two vertices with $`b`$ branching vertices and $`\ell`$ leaves, the degree sum gives $`\ell=2+\sum_{\deg(v)\ge3}(\deg(v)-2)\ge b+2`$, so $`n\ge2b+2`$. With $`n\le8`$ and $`b\ge3`$, equality forces $`n=8`$, three branching vertices of degree three, five leaves and no vertex of degree two. The three branching vertices induce a path. Its middle vertex $`u`$ is adjacent to one leaf $`v`$, and each end is adjacent to two leaves. Use $`uv`$ as the one-edge base path. At $`u`$ this tree has two copies of the rooted three-vertex tree whose root has two leaf children. Keeping one copy gives a five-vertex spider with arm lengths $`1,1,2`$, already covered above. The replication theorem now gives $`R(T)\gt R(T_1)^2\ge1`$ at unequal weights.
