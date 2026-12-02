# A real embedding forces a triple representation at an extremum

**English** · [简体中文](four-point-extremal-triple.zh-CN.md) · [Propagation theorem](four-point-overlap-propagation.md)

Let $`E=\{0,u,v,w\}`$ have endpoint weights one and distinct interior weights $`s,t\in(0,1]`$. Suppose $`B`$ is finite, nonnegative, has $`b_0=1`$, and $`C=PB`$ is binary. Write $`S=\{j:b_j>0\}`$ and $`r(n)=|\{e\in E:n-e\in S\}|`$. The recurrence puts each $`b_j`$ in $`K=\mathbb Q(s,t)`$.

**Theorem.** Suppose a real embedding takes both interior weights to positive numbers and at least one to a number greater than one. Let $`d`$ index the largest conjugate weight $`U`$. Choose any maximizer $`h`$ and minimizer $`l`$ of the conjugate cofactor coefficients on $`S`$. At least one of $`d+h,d+l`$ has three or more representations. In particular $`S`$ contains a triple $`\{n-d,n-e,n-f\}`$ with distinct $`d,e,f\in E`$, without a degree bound on $`B`$.

**Proof.** Put $`M=\sigma(b_h)\ge1`$. Some coefficient must have negative image, since otherwise the contribution $`UM>1`$ at $`d+h`$ is impossible. Write $`\sigma(b_l)=-m<0`$. The largest other weight $`V`$ is strictly smaller than $`U`$ by injectivity and the unit endpoints. In the physical embedding the two coefficients at $`d+h,d+l`$ are both one, since each receives a positive contribution. Their conjugates remain one. If each has at most two representations, deleting the contribution from $`d`$ leaves at most one term at each position. The remainder at the maximum is at least $`-Vm`$; at the minimum it is at most $`VM`$. Thus $`UM\le1+Vm`$ and $`1+Um\le VM`$. Adding gives $`U(M+m)\le V(M+m)`$, impossible.

If both weights are totally positive algebraic integers, every unequal-weight counterexample has such a triple. One weight is less than one and its nonzero integer norm forces a conjugate greater than one; extend that embedding to $`K`$ and use total positivity. More generally, if both positions have at most $`r`$ representations, replace $`V`$ by the sum of the largest $`r-1`$ other weights (empty sum zero). The same bounds imply $`U\le V`$.

For $`s=3-\sqrt5,\ t=(7-3\sqrt5)/2`$, both weights are totally positive algebraic integers in $`(0,1)`$. The nonidentity embedding gives $`U=(7+3\sqrt5)/2,\ V=3+\sqrt5`$, with $`0<U-V=(1+\sqrt5)/2<2`$. Both embeddings pass the strict polygon inequalities, yet the extremum argument excludes every finite cofactor with representation multiplicities at most two. This comparison of necessary tests leaves general triple and quadruple overlaps open.
