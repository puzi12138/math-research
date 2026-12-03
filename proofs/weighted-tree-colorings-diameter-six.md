# The path minimizes weighted proper colorings on trees of diameter at most six

**English** · [简体中文](weighted-tree-colorings-diameter-six.zh-CN.md) · [Diameter-five theorem](weighted-tree-colorings-diameter-five-all.md) · [Overview](weighted-tree-colorings.md)

Fix $`q\ge3`$ positive color weights, allowing repetitions. Write $`Z_T`$ for the sum of vertex-weight products over proper colorings. A tree of diameter six has a unique middle vertex, the common midpoint of its longest paths.

**Theorem.** Every $`n`$-vertex tree $`T`$ of diameter at most six satisfies $`Z_T\ge Z_{P_n}`$. For unequal weights equality holds exactly when $`T`$ is a path. At equal weights $`c`$ all values are $`c^n q(q-1)^{n-1}`$.

For any such base tree replace each edge by a path of the same positive odd length. The resulting tree still satisfies the strict comparison with its same-order path at unequal weights whenever the base tree is a nonpath. More generally choose the lengths independently from the same finitely supported law on positive odd integers. If $`L`$ is their sum and $`T'`$ the resulting tree, then

```math
\mathbb E Z_{T'}\ \ge\ \mathbb E Z_{P_{L+1}} .
```

The inequality of expectations is strict at unequal weights on every indicated nonpath. With all lengths prescribed and even, the path comparison holds for every base tree, since any two consecutive branching vertices are then an even distance apart. This last assertion allows different even lengths. [Even-distance theorem](weighted-tree-colorings-branch-parity.md)

## The root and the two bipartition classes

Initially use the Perron-normalized coloring transfer $`S=A`$ and notation from the diameter-five proof. Write $`g=S{\bf1}, U=S^2{\bf1}, V=S^3{\bf1}, Y=V/g,\ N_j=\int S^j{\bf1}`$. Root the tree at a vertex with at most three descendant layers of sizes $`n_1,n_2,n_3`$. For a tree of diameter six choose its middle vertex, so $`n_1\ge2`$ and $`n_3\gt 0`$. The class opposite the root has $`n_1+n_3`$ vertices and the root class has $`1+n_2`$. Let $`d=n_1-n_2+n_3-1`$.

A child of the root with $`l`$ children and $`t`$ grandchildren has conditional factor at least $`U^t g^{l-t}`$. This follows by Jensen in each normalized row when transferring the terminal leaves. After one more transfer to the root its factor is at least $`V^t U^{l-t}g^{1-l}`$. For $`t\le l`$, the row estimate uses that $`U,g`$ decrease together with color weight and that nonnegative integer powers satisfy Jensen's inequality. For $`t\gt l\ge1`$, Hölder in the row gives $`E[U^t/g^{t-l}]\ge(EU^{t/(t-l+1)})^{t-l+1}/(Eg)^{t-l}`$, followed by Jensen. A leaf child gives $`g`$ exactly. Multiplying the lower bounds yields

**(1)**

```math
Z_T\ \ge\ \int g^{\,1+d} U^{n_1-1-d}Y^{n_3}.
```

If any nonroot vertex has at least two children, the row proof is strict in at least one color at unequal weights. For a parent of terminal leaves this is strict convexity of a power of $`g`$. For a child of the root with $`l\ge2`$ and $`t\le l`$, at least two strictly ordered positive factors occur in the row expectation. For $`t\gt l\ge2`$ the power $`t/(t-l+1)\gt 1`$ gives strictness. Each row witnessing strictness can see two unequal-weight colors by taking a third color, and a strict coordinate propagates to the root with positive weight. If every nonroot vertex has at most one child, the tree is already a path or a spider. The spider comparison is strict on nonpaths. These arguments also apply to the transfer in the last section.

**Positive class difference.** Assume $`d\gt 0`$. Set $`r=n_1-1,\ Q=n_3`$, $`h=\lceil r/d\rceil-1\ge0,\ z=\lceil Q/d\rceil`$. At $`d=1`$ the right side of (1) is exactly $`F(h,z)=\int g^2U^hY^z`$, whose path bound is $`N_{2+2h+2z}`$. For $`d\gt 1`$, the same rounding as in the central-edge proof interpolates to $`F(h,z)`$ from (1) and four odd path moments $`N_1,N_3,N_3,N_5\lt C`$. The seed is at least $`N_{2+2h+2z}\gt C`$. Its edge count is strictly between that of the original tree and a number at most five when the original has at least six edges. If the original edge count is odd, its path moment is already below $`C`$. If even, its path moment is no larger than that of the seed. Thus (1) suffices. A diameter-five tree on five edges is the path itself. [Seed and rounding proof](weighted-tree-colorings-diameter-five-all.md)

**Equal classes.** For $`d=0`$ put $`h=n_1-1,\ z=n_3`$. We prove

**(2)**

```math
\int g U^hY^z\ge N_{1+2h+2z}.
```

Use $`Y=c+(1-c)R/g`$ from the diameter-five proof. Its positive residual $`R`$ is nonincreasing with color weight, and has Perron multiplier one and multiplier $`\rho(t)=t(c-t^2)/(1-c)\gt 0`$ on the $`-t`$ eigenspace. Put $`p_k=\binom zk c^{z-k}(1-c)^k`$. At $`k=0`$, joining ordinary path arms gives at least $`N_{1+2h}`$. At $`k=1`$, retaining $`R`$ gives at least $`\langle R,S^{2h}{\bf1}\rangle`$. At $`k\ge2`$ the term $`\int U^h R^k/g^{k-1}`$ exceeds $`C`$ at unequal weights. Indeed with $`a=\lceil h/k\rceil`$ and $`b=(ka-h)/(k-1)\in[0,1]`$, Hölder gives

```math
\int U^h R^k/g^{k-1}\ \ge\ \frac{(\int U^aR)^k}{(\int gU^b)^{k-1}} .
```

By joining the ordinary arms $`\int U^aR\ge\langle R,S^{2a}{\bf1}\rangle\ge C`$. The latter inequality follows from the nonnegative spectral contributions and also covers $`a=0`$. Logarithmic convexity gives $`\int gU^b\le\max(N_1,N_3)\lt C`$. The first two terms of the full expansion supply a coefficient per negative mode of

```math
-t^{1+2h}\,[c^z-zc^{z-1}(c-t^2)]\ \ge\ -t^{1+2h}(t^2)^z .
```

This is convexity of $`x^z`$ for $`z\ge1`$. For $`z=0`$ only the first term is present. Adding the Perron contribution $`C\sum p_k=C`$ proves (2).

**Negative class difference.** Put $`m=-d\gt 0`$, $`r=n_1-1`$, $`h=1+\lceil r/m\rceil\ge2`$, and $`z=\lceil n_3/m\rceil\ge1`$. We prove, for every such pair of integers at unequal weights,

**(3)**

```math
G(h,z)=\int U^hY^z\gt N_{2h+2z}.
```

Write $`p_i=(1+w_i)^{-1}`$ and $`C=1/\int p^2`$. The secular equation gives $`\int p=1`$, so $`\nu_i=w_i p_i`$ is a probability vector. Each path message $`S^j{\bf1}`$ has mean one under $`\nu`$ by self-adjointness and $`Sp=p`$.

We first show $`\int p\,g/R\le1`$. Work on vectors constant within each class of equal weights. Every negative eigenvalue $`-t`$ of $`A`$ on this subspace has eigenvector $`e_t(i)=(w_i-t)^{-1}`$ with $`\int e_t=1`$. Indeed, the eigenvector equation reads $`(w_i-t)e(i)=\int e`$. At a pole it would force $`\int e=0`$ and support entirely in one weight class, impossible for a nonzero class-constant vector. Orthogonality gives $`\int p e_t=0`$. The values of $`e_t`$ are negative below $`t`$ and positive above $`t`$. Since $`1/R`$ increases with the color weight, subtracting any separator between its two ranges gives $`\int p e_t/R\ge0`$. For $`S=A`$ put $`\sigma(t)=t`$. For the odd mixture below, $`S e_t=-\sigma(t)e_t`$ with $`0\lt \sigma(t)\lt 1`$. The coefficient of $`e_t`$ in $`V-g=(S^3-S){\bf1}`$ is $`\sigma(t)(1-\sigma(t)^2)/\int e_t^2\gt 0`$, and the Perron coefficient vanishes. Hence $`\int p(V-g)/R\ge0`$. Substituting $`V-g=(1-c)(R-g)`$ proves the claim.

For $`k\ge1`$ set $`I_k=\int U^h(R/g)^k`$. If $`h\ge k+2`$, Hölder in $`\nu`$, followed by Jensen, yields

```math
\mathbb E_\nu[U^{h/2}(R/g)^{k/2}]
 \ge \frac{(\mathbb E_\nu U^{h/(k+2)})^{1+k/2}}
           {(\mathbb E_\nu[g/R])^{k/2}}\ge1 .
```

Cauchy–Schwarz in the color weights now gives $`I_k\ge C`$. For $`2\le h\le k+1`$, multiply the integrand of $`I_k`$ by the following $`k`$ functions: one copy of $`gR`$, $`k+1-h`$ copies of $`gU`$, and $`h-2`$ copies of $`g`$. The product is $`(UR)^{k+1}`$. The spectral expansion gives $`\int UR\ge C`$ and $`\int gR\lt C`$, since $`U,g,R`$ have respective negative-mode multipliers $`\sigma(t)^2,-\sigma(t),\rho=\sigma(t)(c-\sigma(t)^2)/(1-c)\gt 0`$, and some mode has nonzero projection at unequal weights. Also $`\int gU=N_3\lt C`$ and $`\int g=N_1\lt C`$. Hölder therefore gives $`I_k\gt C`$ in this second range.

The $`k=0`$ term in the binomial expansion has mass at least $`N_{2h}`$ by the spider comparison. Thus $`G(h,z)\ge C+c^z(N_{2h}-C)\gt N_{2h+2z}`$, since $`c\gt \sigma(t)^2`$ for each active negative mode. This proves (3).

At $`m=1`$, (1) already has the exponents of (3). For $`m\gt 1`$ put $`b=(m(h-1)-r)/(m-1)`$ and $`e=(mz-n_3)/(m-1)`$. Both belong to $`[0,1]`$. In the order $`g,U,Y`$ the exponents satisfy

```math
(0,h,z)=\tfrac1m(1-m,r+m,n_3)+(1-\tfrac1m)(1,b,e).
```

The integral at $`(1,b,e)`$ lies below $`C`$ by log convexity and the four corners $`N_1,N_3,N_3,N_5`$. The integral at $`(0,h,z)`$ exceeds $`N_{2h+2z}\gt C`$, so log convexity puts the right side of (1) strictly above that moment as well. The linear edge count $`(u,v,w)\mapsto u+2v+2w`$ equals the tree's edge count at the first endpoint and is at most five at the second. In particular the seed count is smaller than the tree's when the tree has at least six edges. Even path moments decrease with their index, and every odd moment is below $`C`$, which proves the comparison with the path of the original order. The preceding three cases cover the middle vertex of every diameter-six tree and either central vertex in a diameter-five tree. A five-edge tree of diameter five is itself the path.

## Odd lengths on the edges

Normalize $`A`$ to Perron root one as above. Consider any operator

```math
S=\sum_{\ell\ {\rm odd}}\alpha_\ell A^\ell,\qquad
 \alpha_\ell\ge0,\qquad \sum_\ell\alpha_\ell=1
```

with finite support. It is reversible with the same Perron vector $`p`$ and all its other eigenvalues are $`-\sigma(t)`$, where $`\sigma(t)=\sum_\ell\alpha_\ell t^\ell\in(0,1)`$. Its positive powers applied to $`{\bf1}`$ are mixtures of positive-length path messages and are strictly decreasing across unequal weights. Set $`c_0=e_2(w)`$ in the normalized palette and

```math
c=\left(\sum_\ell\alpha_\ell c_0^{\ell/2}\right)^2,\qquad
 R=(S^3-cS){\bf1}/(1-c).
```

Since $`t^2\lt c_0\lt 1`$, we have $`\sigma(t)^2\lt c\lt 1`$. The vector $`R`$ is positive and nonincreasing. Expand $`S^3-cS`$ using three independent lengths $`u,v,w`$, and put $`b=(v+w)/2`$. Each summand is a positive multiple of

```math
A^u(A^{2b}-c_0^b I)
 = A^{u-1}(A^3-c_0A)\sum_{j=0}^{b-1}c_0^j A^{2(b-1-j)} .
```

The factors commute. Apply $`A^3-c_0A`$ to $`{\bf1}`$ first, giving the positive nonincreasing vector of the diameter-five proof. Every remaining power is even. The identity

```math
(A^2f)_j-(A^2f)_i
 =(w_i-w_j)\sum_{\ell\ne i,j}w_\ell f_\ell+w_iw_j(f_j-f_i)
```

shows that $`A^2`$ preserves nonnegative nonincreasing vectors. Likewise $`2Cp-S{\bf1}=\sum_\ell\alpha_\ell A^{\ell-1}(2Cp-A{\bf1})`$ is nonincreasing. To use this identity the last vector is positive as well: its minimum occurs at a largest color weight $`w_i`$. With $`a_j=w_j/(1+w_j)`$, every $`a_j`$ for $`j\ne i`$ is at most $`1/2`$; thus $`\sum_{j\ne i} w_j\le2(1-a_i)\lt 2C p_i`$, since $`C\gt 1`$.

These are all the specific transfer properties used in the scalar proof. In particular $`R`$ has positive multiplier $`\sigma(t)[c-\sigma(t)^2]/(1-c)`$ on the negative modes. The reversible Dirichlet identity, the Markov-chain reciprocal estimate, the Perron bound, the one-sign-change eigenvector argument and the Taylor argument therefore apply with $`S`$ throughout. This proves (1)–(3) for the averaged transfer. For a base tree of radius at most two, let a central root have $`r`$ children and $`K`$ grandchildren. Its mass is at least $`\int U^K g^{r-K}`$. If $`K\le r`$, this is a spider or a path of the same order. If $`K\gt r\ge1`$, put $`m=K-r,\ a=\lceil K/(m+1)\rceil,\ b=((m+1)a-K)/m`$. Hölder gives a lower bound $`(\int U^a)^{m+1}/(\int gU^b)^m\gt N_{2a}`$, since $`\int U^a\ge N_{2a}\gt C`$ and $`\int gU^b\lt C`$. Here $`2a\le K+r`$, so this also suffices. Strictness in the first case comes from a genuine branching row or the resulting nonpath spider, and the isolated vertex is immediate.

Finally let $`\mu_\ell`$ be the original length probabilities and $`\lambda`$ the Perron root before rescaling the weights. Take $`\alpha_\ell=\mu_\ell\lambda^\ell/\sum_j\mu_j\lambda^j`$. Conditioning on the colors at original vertices and summing the internal colors of each new path gives the $`S`$ recursion. With the normalized root weights, undoing the scaling multiplies both compared expectations by $`\lambda(\sum_j\mu_j\lambda^j)^{|E(T)|}`$. A path with these same edge lengths is precisely $`P_{L+1}`$. This proves the expectation statement, and a point-mass distribution gives the claimed deterministic subdivision theorem. With equal weights, each realization ties its path of the same order.
