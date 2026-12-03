# M027 Cross-products of rank-gap counts after adjoining an independent chain

[简体中文](independent-chain-cross-products.zh-CN.md) · [Three marks in a width-two base](width-two-base-chain-insertion.md) · [Catalog](../README.md#m027)

Let $`Q`$ be a finite poset, let $`C_m=(c_1<\cdots<c_m)`$ be a chain, and form the disjoint union $`P=Q\sqcup C_m`$. Thus every element of the chain is incomparable with every element of $`Q`$. Fix three distinct marks $`x,y,z`$. For positive integers $`a,b`$, let $`F(a,b)`$ count the linear extensions $`L`$ of $`P`$ with $`L(y)-L(x)=a`$ and $`L(z)-L(y)=b`$.

**Theorem.** For every chain length $`m\ge0`$ and all positive integers $`a<a'`$, $`b<b'`$,

```math
F(a',b)F(a,b')\ \ge\ F(a,b)F(a',b')
```

under any of the following hypotheses.

1. At least two marks belong to $`C_m`$.
2. All three marks belong to $`Q`$, and $`y`$ has the same rank in every linear extension of $`Q`$ in which $`x,y,z`$ occur in this order.
3. All three marks belong to $`Q`$, and the difference between the ranks of $`z`$ and $`x`$ is constant over those same extensions.

Here $`Q`$ may have any width. In cases 2 and 3 one may replace $`C_m`$ by any independent component with $`m`$ elements. For $`Q`$ of width at most two and $`a'=a+1,\ b'=b+1`$, the theorem gives cases of the width-three cross-product problem. The general width-three statement remains open. [Chan–Pak–Panova, width-two theorem](https://arxiv.org/abs/2104.09009) · [Their bounds for general posets](https://arxiv.org/abs/2306.09240)

## Two-by-two minors and rank counts

Call a nonnegative matrix **TP₂** if all its two-by-two minors on increasing row and column indices are nonnegative. Call it **RR₂** if they are nonpositive. The theorem asserts that $`F`$ is RR₂. By the two-by-two Cauchy–Binet formula, a TP₂ matrix times a TP₂ matrix is TP₂, and a TP₂ matrix times an RR₂ matrix is RR₂. Reversing one index order reverses the sign of the minors. All matrices can be restricted to the finite index ranges of the counts.

We set $`\binom uv=0`$ unless $`0\le v\le u`$ are integers. The Pascal matrix $`\binom uv`$, with row $`u`$ and column $`v`$, is TP₂. Indeed, for $`r<s`$ the ratio $`\binom us/\binom ur`$ increases weakly with $`u`$ on the common positive support, and the support of column $`s`$ starts later. If $`v_j`$ is log-concave with interval support, the difference kernel $`v_{j-i}`$ is TP₂ and the sum kernel $`v_{i+j}`$ is RR₂. Both facts follow by multiplying the inequalities between successive ratios inside the support. When an outer product on the right of the required log-concavity comparison is positive, both intermediate indices are in the support.

Let $`N_k`$ count extensions putting a given element of a finite poset at rank $`k`$, starting at 1. Its support is an interval. The earliest and latest possible ranks are one plus the number of strict predecessors and the size of the poset minus the number of strict successors. Adjacent swaps of incomparable elements connect all linear extensions and change each rank by at most one. We use Stanley's log-concavity of $`N_k`$ and the following stronger one-mark inequality in Virtanen's preprint, Theorem 1.2(3). Both apply to every finite poset, including its order dual. [Stanley, Theorem 3.1](https://math.mit.edu/~rstan/pubs/pubfiles/48.pdf) · [Virtanen, Theorem 1.2(3), version 1](https://arxiv.org/html/2610.25227v1#S1.Thm1)

```math
kN_k^2\ \ge\ (k-1)N_{k-1}N_{k+1}+N_kN_{k+1}.
```

## Three marks in the original poset

Put $`n=|Q|`$ and $`N=n+m`$. Impose $`x<y<z`$ on $`Q`$ and take the transitive closure. If this creates a cycle, every positive-gap count is zero. Otherwise this preserves all the counts in question. Write $`f(i,j)`$ for the two-gap count in the resulting poset before adjoining the chain.

**Insertion formula.** Fix an extension counted by $`f(i,j)`$. Of its $`n+1`$ insertion slots, $`i`$ are between $`x`$ and $`y`$, and $`j`$ are between $`y`$ and $`z`$. The remaining $`n+1-i-j`$ slots include the two ends. Distribute respectively $`a-i`$, $`b-j`$, and $`m-(a-i)-(b-j)`$ chain elements among these groups. The occupancy of each slot uniquely specifies the shuffle, since the chain order is fixed. Counting weak compositions gives

```math
F(a,b)=\sum_{\substack{i,j\ge1\\ i+j\le n-1}}
 f(i,j)\binom{a-1}{i-1}\binom{b-1}{j-1}\binom{N-a-b}{n-i-j}.
```

The binomial convention includes vanishing counts at either end and when the requested gaps need too many chain elements. Replacing the independent chain by a poset $`T`$ of the same size multiplies every entry by the number of extensions of $`T`$, since we can first choose that extension and then shuffle the two words.

**Fixed middle rank.** For a marked element $`w`$ in a poset $`S`$ of size $`s`$, let $`H(k,h)`$ be its rank-$`k`$ count in $`S\sqcup C_h`$. Insert a distinguished free point and relabel the chain elements in their order of appearance. Each output has $`h+1`$ preimages, one choice of the distinguished point among the chain elements. Insertion after or before $`w`$ gives

```math
(h+1)H(k,h+1)=(s+h+1-k)H(k,h)+(k-1)H(k-1,h).
```

Write $`H_k=H(k,h)`$. Substitution shows that $`h+1`$ times the minor on rows $`k,k+1`$ and columns $`h,h+1`$ is

```math
kH_k^2-(k-1)H_{k-1}H_{k+1}-H_kH_{k+1}\ \ge\ 0.
```

The inequality is the one-mark bound applied to $`S\sqcup C_h`$. If the rank interval in $`S`$ is $`[\ell,r]`$, the support of column $`h`$ is $`[\ell,r+h]`$. When both antidiagonal entries of a rectangle are positive, its entire rectangle is positive by these support bounds. Multiplication of the adjacent-cell ratio inequalities proves that its minor is nonnegative. A zero antidiagonal product gives the same sign immediately. Hence $`H`$ is TP₂ on arbitrary rows and columns.

A fixed rank for $`y`$ means that its earliest and latest ranks coincide. By the rank bounds above, every other element is comparable with $`y`$. Write the poset as the ordinal sum $`L\oplus\{y\}\oplus R`$. Take $`A`$ to be the preceding kernel for $`x`$ in the dual $`L^{\mathrm{op}}`$, and take $`B`$ to be the kernel for $`z`$ in $`R`$. If $`h`$ elements of the independent chain occur before $`y`$, the reversed prefix places $`x`$ at rank $`a`$ and the suffix places $`z`$ at rank $`b`$. The two words can be chosen independently. Thus

```math
F(a,b)=\sum_{h=0}^m A(a,h)B(b,m-h).
```

The second factor reverses the chain-length order. Cauchy–Binet gives a nonpositive minor for every rectangle, proving case 2.

**Fixed total gap.** Suppose that $`f(i,j)`$ is supported on $`i+j=D`$. The insertion formula becomes

```math
F(a,b)=\binom{N-a-b}{n-D}
 \sum_{i=1}^{D-1}\binom{a-1}{i-1}f(i,D-i)\binom{b-1}{D-i-1}.
```

The sum is the product of a Pascal kernel, a nonnegative diagonal matrix and a Pascal kernel with its inner index reversed. Hence it is RR₂. The prefactor is RR₂ in $`a,b`$ because $`t\mapsto\binom{N-t}{n-D}`$ is log-concave on an interval. Multiplying the two cross-product inequalities proves case 3, including zero entries. For instance, the outer marks can be the least and greatest elements of $`Q`$ while the middle mark varies in rank.

## Two outer marks on the chain

Suppose $`x=c_i`$, $`z=c_j`$ and $`y\in Q`$. Positive gaps require $`i<j`$. Put $`A=a-1`$, $`B=b-1`$, $`\ell=i-1`$, $`h=j-i-1`$, $`k=m-j`$, and $`D=n-1+h`$. Write $`w_r`$ for the number of extensions of $`Q`$ with exactly $`r`$ elements before $`y`$, extended by zero. Write $`g_d(t)=\binom{t+d}{d}`$ for $`t\ge0`$ and zero otherwise.

In a shuffle let $`s`$ be the number of chain elements strictly between $`x`$ and $`y`$, and let $`H`$ be this number plus the number of elements of $`Q`$ before $`y`$. There are $`H-A`$ elements of $`Q`$ before $`x`$ and $`D-H-B`$ after $`z`$. Choosing the chain positions in the two gaps and interleaving the two outer segments gives

```math
F(a,b)=\sum_{s=0}^h\sum_{H=0}^{D}
 \binom As g_\ell(H-A)\,w_{H-s}\binom B{h-s}g_k(D-H-B).
```

Consider the product order on $`(A,s,H,-B)`$. Each of the five factors, as a function of its two active coordinates, is TP₂. The first is the Pascal kernel. The second and third are difference kernels of the log-concave sequences $`g_\ell`$ and $`w`$. In the fourth, the row index $`B`$ and column index $`h-s`$ are both reversed. The last is the difference kernel $`g_k(D+(-B)-H)`$. Each factor therefore satisfies the lattice inequality

```math
G(u)G(v)\ \le\ G(u\wedge v)G(u\vee v),
```

where meet and join take coordinatewise minima and maxima in the chosen order. This inequality survives products and summation over a coordinate. For the latter, fix $`u,v`$ in the remaining coordinates and apply the four-functions theorem to the four slices at $`u,v,u\wedge v,u\vee v`$ on the finite chain of indices being summed. Summing over $`s,H`$ gives TP₂ in $`(A,-B)`$, which is RR₂ in $`(a,b)`$. [Ahlswede–Daykin, four-functions theorem](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/ahlswede_daykin.pdf)

## Two consecutive marks on the chain

Let $`x=c_i`$, $`y=c_j`$ and $`z\in Q`$, again with $`i<j`$. Put $`p=a-(j-i)`$, $`B=b-1`$ and $`t=m-j`$. Here $`p`$ counts the elements of $`Q`$ between $`x`$ and $`y`$. Let $`w_r`$ count the extensions of $`Q`$ with exactly $`r`$ elements before $`z`$. Write its support as $`[L,R]\subseteq[0,n-1]`$.

For $`0\le H<n`$, reserve the first $`H`$ letters of an extension of $`Q`$ for the part before $`y`$. If $`z`$ is in the remaining suffix, shuffle that suffix with a chain of $`t`$ elements. Let $`K_t(H,B)`$ count all such choices in which $`z`$ is at suffix rank $`B+1`$, including the choice of the original extension. Thus $`K_0(H,B)=w_{H+B}`$ and

```math
K_t(H,B)=\sum_{r=H}^{n-1} w_r\binom B{r-H}\binom{n-1-H+t-B}{n-1-r}
\qquad(B\ge0).
```

The row is zero for $`H>R`$. For $`H\le R`$ its support in $`B`$ is $`[\max(0,L-H),R-H+t]`$ since $`r-H`$ old elements and any number from 0 through $`t`$ of the chain elements can precede $`z`$. Before $`x`$ there are $`H-p`$ old elements and $`i-1`$ chain elements. In the first gap we choose the positions of the $`j-i-1`$ chain elements. Consequently

```math
F(a,b)=\binom{a-1}{j-i-1}\sum_{H=0}^{n-1}g_{i-1}(H-p)K_t(H,B).
```

The prefactor is zero when $`p<0`$. The difference kernel in $`(p,H)`$ is TP₂. It remains to show that $`K_t`$ is RR₂ in $`(H,B)`$.

Write $`f\preceq g`$ when all minors of the two-column matrix $`[f,g]`$ are nonnegative. Regard each row $`K_t(H,\cdot)`$ as a column indexed by $`B`$. For a suffix of length $`d=n-H+t`$, the same distinguished-point insertion as above gives

```math
(t+1)K_{t+1}(H,\cdot)=T_dK_t(H,\cdot),
\qquad (T_df)_B=(d-B)f_B+Bf_{B-1}.
```

Use zero entries outside the input support. On input indices $`0,\ldots,d`$ and output indices $`0,\ldots,d+1`$, the matrix of $`T_d`$ is nonnegative and lower bidiagonal. Its last diagonal entry is zero and its last row has only a subdiagonal entry. It is TP₂ and so preserves $`\preceq`$.

**Comparison at equal suffix length.** For every $`0\le H<n-1`$ we first prove

```math
K_{t+1}(H+1,\cdot)\preceq K_t(H,\cdot).
```

At $`t=0`$, wherever the right column is positive, set $`r=H+B`$. By the insertion recurrence the ratio of the left column to the right is

```math
B+(n-1-r)\frac{w_{r+1}}{w_r}.
```

Apply the one-mark inequality to the dual of $`Q`$, with zero-based rank counts $`v_s=w_{n-1-s}`$. For adjacent positive entries, dividing that inequality by their product shows that $`s v_{s-1}/v_s`$ increases by at least 1 at each step. Thus $`(n-1-r)w_{r+1}/w_r`$ decreases by at least 1 when $`r`$ increases by 1, and the displayed ratio is nonincreasing. Outside the support of the right column the left column can be positive only when $`r=L-1`$, below that support. This proves the comparison at $`t=0`$, including zero columns. Both suffixes in the comparison have length $`n-H+t`$. Applying the same $`T_{n-H+t}`$ to both columns proves the next comparison, since the normalizing constants are positive. Induction proves it for all $`t`$.

**Comparison at equal chain length.** We now prove

```math
K_t(H+1,\cdot)\preceq K_t(H,\cdot).
```

At $`t=0`$ this follows from log-concavity and interval support of $`w`$. Suppose it holds at $`t`$, put $`d=n-H+t`$, and write $`f=K_t(H+1,\cdot)`$, $`g=K_t(H,\cdot)`$. The induction hypothesis gives $`T_{d-1}f\preceq T_{d-1}g`$. The equal-suffix-length comparison gives $`T_{d-1}f\preceq g`$. The minors are linear in their second column, so

```math
T_{d-1}f\ \preceq\ T_{d-1}g+g=T_dg .
```

The formulas hold through the last row because $`g`$ vanishes beyond index $`d-1`$. The insertion recurrence proves the equal-chain-length comparison at $`t+1`$. As $`H`$ increases both endpoints of each nonzero row support decrease weakly. If both diagonal corners of a rectangle are positive, the whole rectangle is positive and the adjacent-row inequalities can be multiplied there. With a zero diagonal product the desired sign follows directly. Thus $`K_t`$ is RR₂. Cauchy–Binet in the formula for $`F`$ proves the result for $`x,y`$ on the chain. Passing to the dual and exchanging $`x,z`$ transposes the gap matrix and covers $`y,z`$ on the chain.

## Three marks on the chain

The counts vanish unless the marks occur in chain order. In that order write them as $`c_i,c_j,c_k`$ and put $`u=j-i,\ v=k-j`$. Each fixed extension of $`Q`$ is one word to insert into the slots of the chain. If $`e(Q)`$ denotes the number of extensions of $`Q`$, the same slot count as above gives

```math
F(a,b)=e(Q)\binom{a-1}{u-1}\binom{b-1}{v-1}\binom{N-a-b}{m-u-v}.
```

The two single-gap factors scale rows and columns. The remaining factor is a log-concave sequence in $`a+b`$ with interval support and is therefore RR₂. This completes case 1 for every placement of at least two marks on the independent chain.
