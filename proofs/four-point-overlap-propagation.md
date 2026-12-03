# Propagation from a cofactor endpoint to a multiple representation

**English** · [简体中文](four-point-overlap-propagation.zh-CN.md) · [Extremum lemma](four-point-extremal-triple.md)

Let $`E=\{0,u,v,w\}`$ have unit endpoint weights and distinct interior weights in $`(0,1]`$. Suppose $`B`$ is finite and nonnegative with $`B(0)=1`$ and $`PB=C`$ binary. Write $`S=\mathop{\mathrm{supp}}\nolimits B`$. Assume there exists a real embedding under which all weights $`a_e=\sigma(p_e)`$ are positive and the largest $`U=a_d`$ exceeds one. The maximum is unique. Totally positive algebraic integer interior weights suffice for this hypothesis by the [extremum lemma](four-point-extremal-triple.md).

Put $`z_j=\sigma(b_j)`$ on $`S`$. Draw an edge of weight $`a_e`$ from $`j`$ to each $`i=j+d-e\in S`$ with $`e\ne d`$. Let $`T_j`$ be the outgoing weight sum. Physical positivity at $`j+d`$ gives $`Uz_j+\sum_{j\to i}a_e z_i=1`$. No subset of the other three weights sums to $`U`$. The empty set and singletons are excluded by strict maximality. A larger subset contains an endpoint, so its physical sum exceeds one while $`p_d\le1`$.

**Propagation theorem.** Every site with $`z_j\notin[0,1/U]`$ starts a simple directed path ending where $`T_j>U`$. The path alternates sides of the interval with strictly increasing distance. A path may have length zero.

Indeed, at a site with $`T_j<U`$, let the positive distance be $`\delta`$. If $`z_j=1/U+\delta`$, the neighboring weighted sum is $`-U\delta`$, forcing some $`z_i<-\delta`$. If $`z_j=-\delta`$, the sum is $`1+U\delta`$, forcing some $`z_i>1/U+\delta`$ since $`T_j(1/U+\delta)<1+U\delta`$. Strict increase prevents revisiting a site. Finiteness forces termination. Both endpoint coefficients of the cofactor equal one, so each starts such a path; the paths may merge.

If the largest two of the other three weights sum to less than $`U`$, every terminal site has all three outgoing edges. Thus $`n-E\subset S`$ for some $`n`$. In particular, a repeated positive difference in $`E`$ forces one in $`S`$, excluding Sidon cofactor supports. For the two physical interior weights $`3-\sqrt5`$ and $`(7-3\sqrt5)/2`$ in either order, both conjugates exceed one and differ by $`(1+\sqrt5)/2\in(1,2)`$. Thus this fourfold-overlap condition applies while all strict polygon inequalities hold. The proof is independent of the cofactor span and leaves unrestricted fourfold overlaps open.
