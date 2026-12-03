# M027 Inserting a chain into a width-two poset with three marked elements

[简体中文](width-two-base-chain-insertion.zh-CN.md) · [Independent-chain cases](independent-chain-cross-products.md) · [Catalog](../README.md#m027)

**Theorem.** Let $`Q`$ be a finite poset of width at most two, let $`C_m=(c_1<\cdots<c_m)`$ be an independent chain of any length $`m\ge0`$, and let $`x,y,z`$ be distinct elements of $`Q`$. For positive integers $`a,b`$, write $`F(a,b)`$ for the number of linear extensions $`L`$ of $`Q\sqcup C_m`$ in which $`L(y)-L(x)=a`$ and $`L(z)-L(y)=b`$. For all positive integers $`a<a'`$ and $`b<b'`$,

```math
F(a',b)F(a,b')\ \ge\ F(a,b)F(a',b').
```

The marks may initially be incomparable, and all three ranks may vary. At $`m=0`$ this specializes to the width-two rectangle inequality of Chan, Pak and Panova. At general $`m`$ it proves the cross-product inequality for this family of width-three posets. The general width-three problem remains open. [Width-two theorem](https://arxiv.org/abs/2104.09009) · [Results for general posets](https://arxiv.org/abs/2306.09240)

## Cutting an extension at the middle mark

Impose $`x<y<z`$ in $`Q`$ and take the transitive closure. A cycle makes all positive-gap counts zero. Otherwise the new poset still has width at most two and has exactly the extensions of $`Q`$ in the specified order. Use $`Q`$ for this poset. Let $`D`$ and $`E`$ be the strict lower and upper sets of $`y`$, and put $`d=|D|`$. The elements incomparable with $`y`$ form a chain $`u_1<\cdots<u_r`$, since two incomparable members would form a three-element antichain with $`y`$.

If $`t`$ of these elements precede $`y`$, the elements of $`Q`$ before $`y`$ form the ideal $`D_t=D\cup\{u_1,\ldots,u_t\}`$. The old elements after $`y`$ form $`E\cup\{u_{t+1},\ldots,u_r\}`$. Every $`0\le t\le r`$ is feasible. Choose a partition of $`Q`$ into two chains, allowing an empty chain. Write $`A`$ for the chain containing $`y`$ and $`B`$ for the other one. All $`u_i`$ belong to $`B`$. The element $`u_{t+1}`$ added to $`D_t`$ is maximal in $`D_{t+1}`$ and is the new top of its $`B`$ chain. Indeed, an element below any element of $`D`$ is below $`y`$. The predecessors of $`u_{t+1}`$ in the $`A`$ chain of $`D_t`$ therefore constitute a prefix, and it has no successors there.

Let $`h`$ be the number of elements of $`C_m`$ before $`y`$ and set $`s=t+h`$. Let $`A_x(a,s,t)`$ count the extensions of the left segment in which $`x`$ has rank $`a`$ from the end. In terms of the ordinary rank in a linear extension,

```math
A_x(a,s,t)=\#\{L\in\mathrm{LE}(D_t\sqcup C_{s-t}):L(x)=d+s+1-a\}.
```

Set the count to zero unless $`0\le t\le r`$ and $`s\ge t`$. In the dual $`Q^{\mathrm{op}}`$, define $`B_z(b,s',t')`$ by the same construction before $`y`$, with mark $`z`$. Reading the dual prefix backwards gives the original suffix, in which the forward rank of $`z`$ is precisely $`b`$. At a given cut the prefixes of both chains are specified, and every left extension can be concatenated with every right extension. Hence

```math
F(a,b)=\sum_{t=0}^{r}\sum_{s=0}^{r+m}
 A_x(a,s,t)\,B_z(b,r+m-s,r-t).
```

The supports impose $`0\le s-t\le m`$. The purpose of using $`s`$ is that it fixes the entire left length at $`d+s`$. Increasing $`t`$ at fixed $`s`$ replaces one free chain element by one element with specified predecessors.

## Lattice inequalities

A nonnegative function $`G`$ on a product of ordered integer intervals is **MTP₂** if

```math
G(v)G(w)\ \le\ G(v\wedge w)G(v\vee w),
```

where meet and join are coordinatewise minimum and maximum. In two coordinates this is **TP₂**, meaning that all two-by-two minors on increasing rows and columns are nonnegative. Products preserve MTP₂. Summing out a coordinate also preserves it. Indeed, with two values of the retained coordinates fixed, apply the four-functions theorem to the slices over the summed coordinate at those two values, their meet and their join. All sums in the proof use finite intervals. The indicator of a sublattice is MTP₂. In particular its uniform law is positively associated by the FKG inequality. [Ahlswede–Daykin four-functions theorem](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/ahlswede_daykin.pdf)

We use three TP₂ kernels. The Pascal kernel $`\binom uv`$ is TP₂ in $`(u,v)`$, with the convention that it vanishes unless $`0\le v\le u`$ are integers. On the common positive support the ratio of successive rows, $`(u+1)/(u+1-v)`$, is increasing in $`v`$. A difference kernel $`w_{j-i}`$ is TP₂ whenever $`w`$ is log-concave with interval support, by multiplication of its successive ratio inequalities. The support conventions give both assertions across a zero boundary. Matrix multiplication preserves TP₂ by the two-by-two Cauchy–Binet formula.

The third kernel is the **one-mark rank count** $`H(k,h)`$ for an element of $`R`$ at rank $`k`$ in $`R\sqcup C_h`$. It is TP₂ in $`(k,h)`$. To see this, let $`N=|R|+h`$ and $`n_k=H(k,h)`$. Insert one distinguished free element, then relabel the entire external chain in order. Each output has $`h+1`$ preimages. Splitting according to which side of the mark receives the new element gives

```math
(h+1)H(k,h+1)=(N+1-k)n_k+(k-1)n_{k-1}.
```

The adjacent minor multiplied by $`h+1`$ is consequently

```math
kn_k^2-(k-1)n_{k-1}n_{k+1}-n_kn_{k+1}\ \ge\ 0.
```

The inequality is Theorem 1.2(3) of Virtanen's preprint, applied to the marked poset $`R\sqcup C_h`$. If the mark has $`d_0`$ strict predecessors and $`e_0`$ strict successors in $`R`$, the rank support is $`[1+d_0,N-e_0]`$. Both endpoints are attainable, and adjacent incomparable swaps connect all extensions, giving every intermediate rank. The left endpoint is constant and the right endpoint increases with $`h`$. Thus positive antidiagonal entries of any rectangle force its whole interior to be positive, where the adjacent inequalities can be multiplied in ratio form. With a zero antidiagonal product the minor is already nonnegative. [Virtanen, Theorem 1.2(3), version 1](https://arxiv.org/html/2610.25227v1#S1.Thm1) · [Rank-kernel proof and other independent-chain cases](independent-chain-cross-products.md)

## The three two-coordinate comparisons

We prove that $`A_x(a,s,t)`$ is MTP₂. First fix $`t`$. This leaves the one-mark rank kernel for $`R=D_t^{\mathrm{op}}`$, with $`k=a`$ and $`h=s-t`$. Thus the $`(a,s)`$ matrix is TP₂, including its zero columns for $`s<t`$.

### Fix the rank from the end

Fix $`a`$. In $`D_r`$, let $`J`$ be the strict predecessors of $`x`$. The elements incomparable with $`x`$ form a chain $`v_1<\cdots<v_e`$. The sets that may occur before $`x`$ are exactly $`I_l=J\cup\{v_1,\ldots,v_l\}`$, for $`0\le l\le e`$. Put $`K_l=I_l\cup\{x\}`$ and $`i_l=|I_l|=|J|+l`$. This cut is feasible in $`D_t`$ precisely when $`K_l\subseteq D_t`$, since $`D_t`$ is an ideal of $`D_r`$. In that case write $`S_{lt}=D_t\setminus K_l`$ and $`j_{lt}=|S_{lt}|=d+t-1-i_l`$. Let $`e(S)`$ count the extensions of the induced order on $`S`$, including $`e(\varnothing)=1`$.

There are $`d+s-a`$ positions before $`x`$ and $`a-1`$ positions after it. Choosing which positions belong to the two old words gives

```math
\begin{aligned}
A_x(a,s,t)&=\sum_{l=0}^e U(s,l)W(l,t),\\
U(s,l)&=e(I_l)\binom{d+s-a}{i_l},\\
W(l,t)&=e(S_{lt})\binom{a-1}{j_{lt}} .
\end{aligned}
```

Set $`W(l,t)=0`$ when the cut is infeasible. If $`s<t`$ there are fewer positions than old elements, so every summand vanishes. The matrix $`U`$ is a Pascal kernel times a positive column factor.

To prove that $`W`$ is TP₂, normalize the extension counts by setting $`V(S)=e(S)/|S|!`$. This is the volume of the order polytope of $`S`$, consisting of coordinates in $`[0,1]`$ with $`u_i\le u_j`$ whenever $`i<_S j`$. Indeed, each extension corresponds to a simplex of volume $`1/|S|!`$, and these simplices have disjoint interiors. Set $`V_{lt}=V(S_{lt})`$ on feasible cuts and zero elsewhere.

Consider an adjacent rectangle of $`V_{lt}`$ with positive antidiagonal product. Then $`K_{l+1}\subseteq D_t`$. Let $`T=D_t\setminus K_{l+1}`$, let $`p`$ be the element of $`K_{l+1}\setminus K_l`$, and let $`q=u_{t+1}`$. In row order the four posets are $`(T+p,T+p+q)`$ and $`(T,T+q)`$, where the plus sign means adjoining the indicated element with its induced relations. The element $`p`$ is minimal after it is adjoined, $`q`$ is maximal, and $`q<p`$ is impossible. Given a point of the order polytope of $`T`$, the available coordinate interval for $`p`$ has length $`\phi`$, the minimum of its successors' coordinates, with empty minimum 1. The interval for $`q`$ has length $`\psi`$, one minus the maximum of its predecessors' coordinates, with empty maximum 0.

The function $`\phi`$ is increasing and $`\psi`$ decreasing. The order polytope is closed under coordinatewise meet and join, so FKG for its uniform law gives $`\mathbb E(\phi\psi)\le\mathbb E\phi\,\mathbb E\psi`$. For example, apply finite-lattice FKG to the uniform law on the polytope's equally spaced grid points and take the Riemann-sum limit. When $`T`$ is empty the expectation is over a single point. Any further constraint $`p<q`$ can only reduce the simultaneous two-coordinate area. Integration now gives

```math
V(T+p+q)V(T)\ \le\ V(T+p)V(T+q).
```

This is the required adjacent minor. For any rectangle, feasibility at the larger $`l`$ and smaller $`t`$ forces feasibility throughout, since both families $`K_l`$ and $`D_t`$ are nested. Multiplying the adjacent inequalities inside such a rectangle gives TP₂ for $`V_{lt}`$, with a zero antidiagonal product again immediate.

Finally $`W(l,t)=V_{lt}(a-1)_{\underline{j_{lt}}}`$, where $`(a-1)_{\underline j}=(a-1)!/(a-1-j)!`$ for $`0\le j\le a-1`$ and zero elsewhere. This sequence of falling factorials is log-concave, and $`j_{lt}`$ is $`t-l`$ plus a constant. The second factor is therefore a TP₂ difference kernel. Its entrywise product with $`V_{lt}`$ is TP₂. Cauchy–Binet applied to $`UW`$ proves TP₂ in $`(s,t)`$ at fixed $`a`$.

### Fix the length before the middle mark

Fix $`s`$ and compare $`t`$ with $`t+1`$ for $`0\le t<r`$ and $`h=s-t\ge1`$. Put $`R=D_t`$, $`R_+=D_{t+1}`$, and $`w=u_{t+1}`$. Let $`R_{\mathrm f}=R\sqcup\{w\}`$ have the same underlying set with $`w`$ free. Write $`n_T(k)`$ for the forward rank-$`k`$ count of $`x`$ in $`T`$. For every $`k<k'`$ we claim

```math
n_{R_+}(k)n_{R_{\mathrm f}}(k')\ \ge\
 n_{R_{\mathrm f}}(k)n_{R_+}(k').
```

Restrict the two chains $`A,B`$ to $`R`$, and denote their lengths by $`p,j`$. Recall that $`w`$ is added to the top of $`B`$ in $`R_+`$.

**When the mark lies on $`A`$.** Partition the extensions of $`R_{\mathrm f}`$ by the number $`i`$ of old $`B`$ elements before $`w`$, for $`0\le i\le j`$. Within layer $`i`$, insert $`w`$ at this specified position of $`B`$, forming a chain $`B'`$. Encode the extension by the vector whose coordinate $`H_c`$ counts the elements of $`B'`$ before $`A_c`$. For the old poset, the height vectors are exactly the weakly increasing integer vectors between the coordinate bounds $`L_c,U_c`$. Here $`L_c`$ is the number of $`B`$ predecessors of $`A_c`$, and $`U_c`$ is $`j`$ minus its number of $`B`$ successors. Each vector specifies the positions of the $`A`$ elements among the $`B`$ elements and hence specifies the extension. After inserting $`w`$, deleting it sends $`H_c`$ to $`H_c-\mathbf 1_{\{H_c>i\}}`$. The exact new bounds are

```math
L_c+\mathbf 1_{\{L_c>i\}}\ \le\ H_c\ \le\ U_c+\mathbf 1_{\{U_c\ge i\}} .
```

Both endpoints are nonincreasing in $`i`$. The constraints for $`R_+`$ are those of the last layer $`i=j`$, together with $`H_c\le j`$ for each $`A_c`$ required to precede $`w`$. Its coordinate intervals thus have both endpoints weakly below the corresponding endpoints of any free layer.

Compare $`R_+`$ to one fixed free layer, labeling them 0 and 1, respectively. The set of pairs (label, height vector) is a sublattice. For a vector from each layer, their coordinatewise minimum obeys the lower layer's bounds and their maximum obeys the upper layer's bounds. Both vectors remain weakly increasing, and the same-layer check follows from the interval bounds. The indicator is MTP₂. Sum it over all heights except $`H_c`$ for $`x=A_c`$. The marginal counts are TP₂ in label and $`H_c`$. Since the forward rank of $`x`$ is $`c+H_c`$, this proves the rank comparison against that free layer. Summing over its labels $`i=0,\ldots,j`$ proves the comparison against $`R_{\mathrm f}`$.

**When the mark lies on $`B`$.** Write $`x=B_k`$ and encode the extensions of $`R`$ by the counts $`G_i`$ of $`A`$ elements before $`B_i`$. The same height-vector description gives a sublattice. The joint counts of $`(G_k,G_j)`$ are therefore TP₂ by marginalization. For $`k=j`$ the two coordinates coincide and their joint matrix is diagonal. It follows that the conditional distribution of $`G_j`$ increases stochastically with $`G_k`$. Indeed, for any threshold, sum the two-by-two inequalities over pairs of $`G_j`$ values lying respectively below and at or above that threshold, then divide by the two positive row sums.

Let $`c`$ be the number of predecessors of $`w`$ in $`A`$. In a fixed old extension, $`w`$ must follow the final $`B_j`$ and the first $`c`$ elements of $`A`$. This leaves exactly $`p+1-\max(G_j,c)`$ insertion slots, all after $`x`$. Thus on the positive support of $`n_R`$,

```math
\frac{n_{R_+}(k')}{n_R(k')}=
 \mathbb E\!\left[p+1-\max(G_j,c)\,\middle|\,G_k=k'-k\right].
```

This ratio is nonincreasing in $`k'`$. The ratio $`n_{R_{\mathrm f}}(k')/n_R(k')`$ is positive and nondecreasing there by the one-mark rank kernel for adjoining a free point. Their quotient gives the asserted comparison on that support. Appending $`w`$ at the end is always allowed in $`R_+`$, and deleting it preserves the rank of $`x`$ because $`x<w`$. Hence $`n_{R_+}`$ has exactly the support of $`n_R`$. The support of $`n_{R_{\mathrm f}}`$ extends one rank further at the upper end. This gives the rank comparison at the boundaries as well.

**Restoring the other free elements.** For posets of the same size $`n`$, adjoining an independent chain of length $`\ell`$ transforms forward rank counts by the same kernel. Choosing the old positions before and after the mark gives

```math
n_{\rm new}(k')=\sum_k\binom{k'-1}{k-1}\binom{n+\ell-k'}{n-k}\,n_{\rm old}(k).
```

The kernel in $`(k',k)`$ is the entrywise product of two Pascal kernels, with both index orders reversed in the second. It is TP₂, so applying it to both columns of the rank comparison preserves the sign of all two-by-two minors. Use $`\ell=h-1`$. On the $`R_{\mathrm f}`$ side the new rank counts are $`h`$ times those in $`D_t\sqcup C_h`$, since $`w`$ may occupy any of the $`h`$ positions among the external elements. On the $`R_+`$ side the result is $`D_{t+1}\sqcup C_{h-1}`$. Both posets have size $`d+s`$. Changing the forward rank $`k'`$ to the rank $`a=d+s+1-k'`$ from the end gives TP₂ in $`(a,t)`$ on adjacent columns.

The feasible columns at fixed $`s`$ form an interval. Their rank supports have a common upper endpoint, since every predecessor of $`x`$ already lies in $`D`$. The lower endpoint, one plus the number of successors of $`x`$ in $`D_t`$, is nondecreasing. Thus positive antidiagonal corners force the entire rectangle to be positive. Multiplication of the adjacent comparisons yields TP₂ for all columns.

## Joint support and the gap inequality

Let $`p_x`$ be the number of strict predecessors of $`x`$ in $`D`$, and put $`L(t)=1+|\{v\in D_t:x<v\}|`$. This is nondecreasing in $`t`$. The rank interval shows that $`A_x(a,s,t)>0`$ precisely when

```math
0\le t\le r,\qquad t\le s,\qquad L(t)\le a\le d+s-p_x .
```

This set is closed under coordinatewise minimum and maximum. We verify explicitly that the three two-coordinate comparisons imply the full three-coordinate lattice inequality on this support. Take two positive incomparable points and let $`v`$ be their meet and $`w`$ their join. In three dimensions, one of the two points differs from $`v`$ in just one coordinate, say $`i`$. Starting at $`v`$, increase the other coordinates to obtain the other point. In parallel, make the same increases starting from the point with its $`i`$ coordinate raised, thus ending at $`w`$.

On each path increase coordinates in the order $`s,a,t`$, skipping the coordinate held fixed. Raising $`s`$ relaxes the upper bound on $`a`$ and the bound $`t\le s`$. Raising $`a`$ then respects the upper bound at the endpoint. Raising $`t`$ last respects both bounds involving $`t`$ because the endpoint is feasible and $`L(t)`$ is nondecreasing. All path values are therefore positive. At each step TP₂ in coordinates $`i`$ and the changing coordinate shows that the ratio of the high-$`i`$ value to the low-$`i`$ value increases weakly. Multiplying the comparisons proves the lattice inequality between the two original points. Comparable points give equality and a zero product on the left gives the inequality directly. Thus $`A_x`$ is MTP₂ jointly in $`(a,s,t)`$.

Duality gives the same result for $`B_z`$. In the ordered coordinates $`(a,-b,s,t)`$, the left factor in the cut formula is MTP₂. For the right factor $`B_z(b,r+m-s,r-t)`$, all three active coordinates have had their orders reversed. This exchanges meet with join and preserves the lattice inequality. The product is MTP₂. Summation over the finite rectangle of $`s,t`$ now gives TP₂ in $`(a,-b)`$, which is exactly the claimed cross-product inequality for every positive rectangle.

## Comparisons between the chain and the middle mark

The argument also permits cross-relations generated by comparisons between individual $`c_i`$ and $`y`$. Take the transitive closure of the two component orders and these comparisons. Each requirement $`c_i<y`$ imposes $`h\ge i`$, and each $`y<c_j`$ imposes $`h\le j-1`$. Intersecting with $`0\le h\le m`$ gives an interval $`[\ell,u]`$, possibly empty. If it is empty there are no compatible extensions. Otherwise the same cut formula holds after multiplication of its summand by

```math
\mathbf 1_{\{\ell\le s-t\le u\}} .
```

The strip $`t+\ell\le s\le t+u`$ is a sublattice, so its indicator is MTP₂. The final product and marginalization argument applies unchanged. This covers the transitive consequences of all the generating comparisons as well.

**One mark on the inserted chain.** Suppose the middle mark is $`y=c_j`$, while $`x,z`$ lie in the original width-two poset $`Q`$. Impose $`x<z`$ in $`Q`$ and take its transitive closure, with all positive counts zero if a cycle results. In this enlarged order use the inclusive principal ideal $`\downarrow x`$ and filter $`\uparrow z`$. If

```math
Q\setminus\bigl((\downarrow x)\cup(\uparrow z)\bigr)
\quad\text{is a chain},
```

then the rectangle inequality holds for every $`1\le j\le m`$. To see this, move $`y`$ into the base poset and impose $`x<y<z`$. Exactly the displayed set is incomparable with $`y`$ in this base. An antichain containing $`y`$ therefore has size at most two, and an antichain omitting $`y`$ already belonged to $`Q`$. The remaining $`m-1`$ external elements form a chain whose first $`j-1`$ elements must precede $`y`$ and whose other elements must follow it. The preceding interval argument with $`\ell=u=j-1`$ gives the conclusion.
