# The remainder in the opposite-parity mass of 321 windows

[简体中文](parity-remainder.zh-CN.md) · [Parity-weighted local limit theorem](window-321-local.md)

In a uniform permutation of $`[n]`$ consecutively avoiding $`123,132,312`$, let $`N_n`$ be the number of consecutive $`321`$ windows. The probability $`Q_n=\Pr(N_n\not\equiv n\pmod2)`$ has a limiting value $`p`$ and a first correction coming from the last increasing run. How accurately do those two terms determine the total probability of the opposite parity class?

Write $`A_n`$ for the number of allowed permutations, $`B_n`$ for the number whose first maximal increasing run is a singleton, $`p_n=B_n/A_n`$, and $`r_n=A_{n-1}/A_n`$. The endpoint identity gives $`p=\lim_n p_n`$ and $`Q_n=p_n+r_n(1-2p_{n-1})`$. Therefore, with $`e_n=p_n-p`$ and $`\Delta_n=p_n-p_{n-1}`$, the remainder is exactly

```math
R_n=Q_n-p-(1-2p)r_n
=e_n-2r_ne_{n-1}
=(1-2r_n)e_n+2r_n\Delta_n .
```

If $`S_n`$ counts singleton runs and $`U_\ell,U_r`$ indicate that the first and last runs are singletons, then for $`n\ge2`$ we have $`N_n=S_n-U_\ell-U_r`$ and $`S_n\equiv n\pmod2`$. Thus $`Q_n`$ is the probability that exactly one endpoint run is a singleton. Conditional on $`U_r=1`$, an event of probability $`r_n`$, deleting the final minimum leaves a uniform permutation of length $`n-1`$ and preserves the first-run mark, giving $`\mathrm{Cov}(U_\ell,U_r)=r_n(p_{n-1}-p_n)=-r_n\Delta_n`$.

**Theorem.** The rational width $`W_t`$ defined from two consecutive rows below bounds $`|e_n|,|\Delta_n|,|R_n|`$ simultaneously for all $`n\ge\max(t,4)`$. In particular,

```math
\sup_{n\ge1000}|R_n|\le W_{1000}\lt 1.172325\times10^{-80}.
```

For each fixed $`0\lt \kappa\lt \pi^2`$, with natural logarithms,

```math
W_n+|e_n|+|\Delta_n|+|R_n|
=O_\kappa\!\left(\exp\!\left[-\frac{\kappa n}{(\log n)^2}\right]\right).
```

Within each parity of the length $`n`$, $`e_n`$ is positive infinitely often and negative infinitely often. Over all lengths, the same sign-change conclusion holds for $`\Delta_n`$ and $`R_n`$. The estimates concern the total mass $`Q_n`$. The pointwise local theorem, including the signed effect of the last run on individual lattice probabilities, is given separately. [Local theorem and endpoint identities](window-321-local.md)

## 1. Two rank rows control all later lengths

Let $`A_{v,j},B_{v,j}`$ be the two counts conditional on final rank $`j`$, before division by any total. For $`D=A`$ and $`D=B`$ the same recurrence holds for $`v\ge4`$,

```math
D_{v,1}=\sum_iD_{v-1,i},\qquad D_{v,2}=0,\qquad
D_{v,j}=\sum_{i=1}^{j-2}D_{v-2,i}\quad(3\le j\le v).
```

The initial rows are $`A_{2,\bullet}=(1,1),B_{2,\bullet}=(1,0)`$ and $`A_{3,\bullet}=(2,0,1),B_{3,\bullet}=(1,0,1)`$, where the tuple denotes the rank row. Deleting a final minimum gives the first column. In every other nonempty column the final two entries are $`(1,j)`$. Deleting them gives all standardized prefixes with final rank at most $`j-2`$. These operations preserve the first-run indicator on the nonempty prefixes in the recurrence.

For $`t\ge3`$, take the least and greatest ratios in the two rows $`t-1,t`$,

```math
\ell_t=\min_{\substack{v\in\{t-1,t\},\,j\\ A_{v,j}>0}}
\frac{B_{v,j}}{A_{v,j}},\qquad
u_t=\max_{\substack{v\in\{t-1,t\},\,j\\ A_{v,j}>0}}
\frac{B_{v,j}}{A_{v,j}},\qquad W_t=u_t-\ell_t .
```

Every nonempty new column is a convex combination of old column ratios, with weights proportional to their $`A`$ counts. Thus the intervals $`[\ell_t,u_t]`$ are nested. They contain every $`p_k`$ for $`k\ge t-1`$, and hence $`p`$. It follows immediately that $`|e_n|,|\Delta_n|\le W_t`$ for $`n\ge t`$. In the expression

```math
R_n=p_n-2r_np_{n-1}+(2r_n-1)p
```

the coefficients sum to zero and the sum of their positive parts is $`\max(1,2r_n)`$. Hence $`|R_n|\le\max(1,2r_n)W_t`$ for every $`n\ge t`$.

In fact $`r_n\le1/2`$ for every $`n\ge4`$. Summing the rank recurrence at length $`k+2`$, with $`k\ge2`$, gives

```math
A_{k+2}-A_{k+1}=\sum_{i=1}^{k}(k+1-i)A_{k,i}.
```

A length-$`k`$ permutation with final rank $`i>1`$ can only be extended by a new minimum, since the minimum must lie in the last two positions. Its number of extensions is at most $`k+1-i`$. If $`i=1`$ and the penultimate rank is $`x\ge2`$, an appended rank above one must exceed $`x`$ to avoid $`312`$. Together with the new minimum this gives at most $`1+(k+1-x)\le k`$ possibilities. The displayed sum therefore dominates $`A_{k+1}`$. In particular $`|R_n|\le W_t`$ for all $`n\ge\max(t,4)`$.

A simple contraction already makes the intervals shrink. Track the contribution of the whole source cell $`(t,1)`$, of size $`A_{t-1}`$, through the two-row recurrence. In row $`t+1`$ it appears only in column one. In every nonempty cell of row $`t+2`$ its count is $`A_{t-1}`$ and the total is at most $`A_{t+1}`$. The same count occurs in the nonempty high-rank cells of row $`t+3`$, whose totals are at most $`A_{t+1}`$. Column one in row $`t+3`$ averages all cells of row $`t+2`$, preserving at least the same fraction. Removing the common fraction $`\delta_t=A_{t-1}/A_{t+1}`$ of the ratio at $`(t,1)`$ therefore gives

```math
W_{t+3}\le (1-\delta_t)W_t .
```

A length-$`t-1`$ prefix has at most $`t`$ one-entry extensions. Also $`A_{t+1}\le A_t+(t-1)A_{t-1}`$ by the rank recurrence. Hence $`\delta_t\ge1/(2t-1)`$. With $`J=\lfloor(n-3)/3\rfloor`$, iteration at $`t=3,6,\ldots,3J`$ and $`W_3=1`$ give the explicit estimate

```math
W_n\le\prod_{i=1}^{J}(1-\delta_{3i})
\le \exp\!\left(-\sum_{i=1}^J\frac1{6i}\right)
\le (1+J)^{-1/6}.
```

### How many steps force strict contraction?

Write $`I_t=[\ell_t,u_t]`$ for $`t\ge3`$. Each rank row of length $`v\ge2`$ contains two different ratios among its nonempty cells. If all its nonempty cells had ratio $`c`$ for some $`v\ge4`$, columns $`j=3,\ldots,v`$ would give $`\sum_{i=1}^{j-2}(B_{v-2,i}-cA_{v-2,i})=0`$. Successive differences would force the same ratio throughout row $`v-2`$. This contradicts the initial pairs $`(1,0)`$ and $`(1/2,1)`$ at lengths two and three. Thus both row averages $`p_{t-1},p_t`$ lie strictly inside $`I_t`$. [Rank recurrence in §1](#1-two-rank-rows-control-all-later-lengths)

Every nonempty cell of rows $`t+2,t+3`$ receives weight at least $`\delta_t=A_{t-1}/A_{t+1}`$ from cell $`(t,1)`$, whose ratio is $`p_{t-1}`$. Removing this common weight gives

```math
\begin{aligned}
\ell_{t+3}&\ge\ell_t+\delta_t(p_{t-1}-\ell_t)>\ell_t,
\\ u_{t+3}&\le u_t-\delta_t(u_t-p_{t-1})\lt u_t .
\end{aligned}
```

Since $`p\in I_{t+3}`$, it lies strictly inside every $`I_t`$. An endpoint of $`I_t`$ survives in $`I_{t+2}`$ exactly when it equals $`p_{t-2}`$. Indeed, row $`t+2`$ is strictly inside $`I_t`$. The first cell in row $`t+1`$ has ratio $`p_t`$. Every other nonempty cell averages a prefix of row $`t-1`$ containing the first-cell ratio $`p_{t-2}`$, and column three copies this ratio exactly. Thus at most one endpoint survives, giving $`W_{t+2}\lt W_t`$.

Both step counts are sharp. Row four has ratios $`2/3,1,1/2`$ and contains both ends of $`I_4=[1/2,1]`$, so $`I_5=I_4`$. Column three of row five still has ratio $`p_2=1/2`$, giving $`\ell_6=\ell_4`$. With $`p_3=2/3`$ and $`\delta_4=3/13`$, the lower-end inequality gives $`p>\ell_7\ge1/2+(3/13)(1/6)=7/13`$. Each prefix has at most $`n`$ one-entry extensions at length $`n`$, so $`r_n\ge1/n`$. The theorem's decay bound gives $`R_n=o(r_n)`$, whence $`Q_n-p\sim-(2p-1)r_n\lt0`$ for all sufficiently large $`n`$.

## 2. A certificate at length 1000

For a fixed length $`n`$, set $`h_n=p_n-2r_np_{n-1}`$. For **any** $`T\ge3`$, including $`T>n`$, $`R_n`$ is bracketed by $`h_n+(2r_n-1)\ell_T`$ and $`h_n+(2r_n-1)u_T`$ after sorting the two endpoints. Here the interval of order $`T`$ is used only to bound $`p`$. The following rational bounds have been rounded outward. The $`W_t`$ column also bounds all $`|R_n|`$ for $`n\ge t`$ in every row shown.

| $`t`$ | Upper bound for $`W_t`$ | Upper bound for $`\lvert\Delta_t\rvert`$ |
| ---: | ---: | ---: |
| 100 | $`8.030853\times10^{-14}`$ | $`4.317907\times10^{-14}`$ |
| 240 | $`8.666805\times10^{-27}`$ | $`5.062242\times10^{-27}`$ |
| 500 | $`4.972751\times10^{-47}`$ | $`3.254672\times10^{-47}`$ |
| 1000 | $`1.172325\times10^{-80}`$ | $`4.312111\times10^{-81}`$ |

The lower and upper endpoints from rows $`999,1000`$ have the same floor after multiplication by $`10^{79}`$. Thus $`\lfloor10^{79}p\rfloor`$ is the integer

```text
6412034904721642123379057555378167340558098962575713232454065109185979621254632
```

Using these two rows in the affine interval for $`R_n`$ gives, in particular,

```math
-2.581516\times10^{-14}\le R_{100}\le-2.581515\times10^{-14},
\qquad
2.635609\times10^{-27}\le R_{240}\le2.635610\times10^{-27}.
```

At $`n=1000`$ this particular affine interval, rounded outward, is $`[-3.733882,6.721327]\times10^{-81}`$ and contains zero. Also $`R_4=0`$ exactly because $`r_4=1/2`$ and $`p_3=p_4=2/3`$.

The rank counts can be recomputed by deleting the last singleton and the $`i`$ increasing pairs after it. The smallest $`i+1`$ values occupy the suffix run starts in decreasing order. If $`i\ge1`$ and the prescribed final rank is $`j`$, the largest of the $`i`$ right ends is $`j`$, leaving

```math
c_i(j)=\binom{j-i-2}{i-1}\quad(j\ge2i+1),\qquad c_i(j)=0\quad(j\lt 2i+1).
```

Each choice allows an arbitrary standardized prefix of length $`v-1-2i`$. Summing $`c_i(j)A_{v-1-2i}`$ or $`c_i(j)B_{v-1-2i}`$ over $`1\le i\le(v-1)/2`$ gives the pair-suffix terms in the two rank columns. The last-singleton terms at $`j=1`$ are $`A_{v-1},B_{v-1}`$. For $`A`$ there is one extra all-pair word at even $`v`$ with $`j=v`$. As usual $`A_0=B_0=1`$ in the ordinary empty-prefix branch. This reproduces every column through $`v=241`$ and independently certifies the numerical claims at $`v=999,1000`$. It also shows that, given the remaining length and the initial final rank, a nonempty remaining prefix is uniform. [Suffix enumeration and endpoint identities](window-321-local.md)

## 3. From one pair of rows to the next block

We now prove the exponential estimate for $`W_n`$. A ratio at a high-rank cell can be written as an expectation of ratios at a specified pair of lower rows. Sample a uniform permutation conditional on the starting cell. If its last rank is one, remove its last singleton. Otherwise remove the final pair and sample the preceding rank with probabilities proportional to the applicable $`A_{v-2,i}`$. The remaining permutation is uniform conditional on its rank. Each step removes one or two entries. Stop on first reaching one of the rows $`m-1,m`$. The first-run indicator is preserved, and each stopped cell has its own ratio $`B_{v,j}/A_{v,j}`$.

Fix $`0\lt \varepsilon\lt 1`$, a constant $`h>0`$, and put $`L=\log n`$, $`H=\lceil hL^2\rceil`$. The following estimates are uniform over integer blocks with $`\varepsilon n\le m`$ and $`m+H\le n`$. The two top rows of a block are $`m+H-1,m+H`$, and its two bottom rows are $`m-1,m`$. We find common probability mass in the distributions on bottom cells from **all** nonempty top cells.

From a top cell of length $`v`$, group the first several rank deletions through the removal of the last singleton and its following pairs. The decrement in an ordinary grouped step is $`d=1+2i`$. Under the unconditioned uniform law on length $`v`$ it has probability

```math
P_v(i)=\binom{v-i-1}{i}\frac{A_{v-d}}{A_v}
=\binom{v-i-1}{i}\prod_{s=v-d+1}^{v}r_s .
```

Here $`W(x)`$ denotes the nonnegative real Lambert function satisfying $`W(x)e^{W(x)}=x`$. The estimate $`r_s\sim\sqrt{W(2s)/(2s)}`$ from the local theorem gives $`r_s\le C\sqrt{\log(2s)/s}`$ for all $`s`$. Since $`v(v-1)\cdots(v-d+1)\ge(v/e)^d`$ and $`\binom{v-i-1}{i}\le v^i/i!`$, it follows that

```math
P_v(i)\le C_1\sqrt{\frac{\log(2v)}v}\,
            \frac{(C_2\log(2v))^i}{i!}.
```

For sufficiently large fixed $`K`$, the factorial tail over $`d>KL`$ is $`O(n^{-4})`$. The all-pair terminal branch has probability $`1/A_v=O(n^{-4})`$ as well, by the doubling bound. Every nonempty rank cell at length $`v\ge4`$ has at least $`A_{v-3}`$ permutations. Column one has $`A_{v-1}`$, and every column of rank at least three contains the first column of row $`v-2`$. The bound $`A_s\le sA_{s-1}`$ gives cell probability at least $`1/[v(v-1)(v-2)]`$. Conditioning on any top rank therefore leaves an ordinary first grouped deletion with $`d\le KL`$ with probability $`1-o(1)`$, uniformly. Given its remaining length $`y`$ and the starting rank, the prefix is uniform by the fixed-final-rank suffix formula in Section 2. Such a $`y`$ satisfies $`m+H-1-KL\le y\le m+H`$.

For this uniform prefix define

```math
q=\tfrac12 W(2m),\qquad a=1+2q,\qquad
w=\lfloor a-3q^{2/3}\rfloor,\qquad b=m+w .
```

Uniformly in the blocks, $`q\sim L/2`$, $`a/L\to1`$, and $`w/L\to1`$. Consider successive ordinary grouped deletions from $`y`$ until the first entrance into $`(-\infty,b]`$. We will lower-bound the probability of landing at each $`z=m+1,\ldots,b`$. These states still lie strictly above the bottom rows.

## 4. The periodic Gaussian and the exponent

Fix $`y,z`$ as above, put $`T=y-z`$, take $`\ell`$ nearest to $`T/a`$ among integers of the same parity as $`T`$, and put $`\xi=T/a-\ell\in[-1,1]`$. First take independent decrements $`1+2I`$ with $`I`$ Poisson of mean $`q`$. For each fixed integer $`k`$, consider $`j=\ell+2k`$ steps. For all large $`n`$, $`j\sim hL`$. Restrict the final decrement $`d=1+2I_j`$ to $`|I_j-q|\le q^{2/3}`$. This event has probability $`1-o(1)`$ by Chebyshev's inequality, and $`d>w`$. Hence if the total decrement is $`T`$, its penultimate state $`z+d`$ is above $`b`$. All earlier steps are positive, so the endpoint really is the first crossing.

For fixed such $`d`$, the first $`j-1`$ steps give the required total exactly when a Poisson variable of mean $`\lambda=(j-1)q\sim hL^2/2`$ takes the value

```math
s=\frac{T-d-j+1}{2},\qquad
2(s-\lambda)=a(\xi-2k)-(d-a).
```

The parity choice makes $`s`$ an integer. Since $`d-a=O(q^{2/3})=o(L)`$, $`(s-\lambda)/\sqrt\lambda=(\xi-2k)/\sqrt{2h}+o(1)`$. Stirling's formula at bounded standardized displacement, averaged over the permitted final decrements, gives a probability of

```math
\frac1L\left(\frac{\exp(-(\xi-2k)^2/(4h))}{\sqrt{\pi h}}+o(1)\right).
```

The error is uniform in the block, $`y,z`$, and $`|k|\le J`$ for fixed $`J`$. Requiring every decrement to be at most $`K'L`$ costs $`o(1/L)`$ by a union bound for $`O_h(L)`$ Poisson variables, for sufficiently large fixed $`K'`$.

To transfer this estimate to uniform permutations, write $`G_v=A_v/f_v`$ for the zero-tilt sequence in the fluctuation proof. It tends to a positive constant and $`\log(f_v/f_{v-1})=q(v)+O(\log v/v)`$, where $`q(v)=W(2v)/2`$. The true probability of an ordinary short step from $`v`$ with $`d=1+2i\le K'L`$ equals its frozen Poisson probability times

```math
\frac{G_{v-d}}{G_v}\exp\!\big(O_{h,\varepsilon,K'}(L^2/n)\big).
```

Indeed, replacing the binomial numerator factors by $`v`$ and the last $`d`$ values of $`q`$ by $`q(v)`$ costs $`O((d^2+dL)/(\varepsilon n))`$ in the logarithm. The main term uses $`ve^{-2q(v)}=q(v)`$. Freezing at $`q(m)`$ costs $`O((1+i/q(m))H/(\varepsilon n))`$ since $`q'(v)\le1/(2v)`$. The telescoped factor along the whole path is $`(G_z/G_y)\exp(O_{h,\varepsilon,K'}(L^3/n))=1+o(1)`$ uniformly. The preceding Poisson calculation therefore gives the same asymptotic lower bound for the real first-crossing probability with that step count. [Short-path comparison](local-limit.md) · [Positive limit of the comparison ratio](singleton-fluctuations.md)

For the same $`z`$, first crossings with different step counts are disjoint. Sum over $`|k|\le J`$ first. The omitted Gaussian tail can be made arbitrarily small uniformly for $`|\xi|\le1`$ by increasing $`J`$ before taking $`n`$ large. The period-two sum has Fourier coefficients $`e^{-\pi^2h s^2}`$, by integrating the Gaussian over the real line. Thus

```math
\sum_{k\in\mathbb Z}\frac{e^{-(\xi-2k)^2/(4h)}}{\sqrt{\pi h}}
=1+2\sum_{s\ge1}e^{-\pi^2hs^2}\cos(\pi s\xi)
\ge 1-\alpha_h,\qquad
\alpha_h=2\sum_{s\ge1}e^{-\pi^2hs^2}.
```

Choose fixed $`h`$ large enough that $`\alpha_h\lt 1`$. For any $`\eta>0`$ small enough and all sufficiently large $`n`$, from every top cell the probability of reaching a uniform prefix at each specified $`z`$ in this first crossing is at least $`(1-\alpha_h-\eta)/L`$. This includes the probability $`1-o(1)`$ of the initial short grouped deletion.

Let $`\nu_z`$ be the distribution on bottom cells reached by the one- or two-entry rank deletions from a uniform length-$`z`$ prefix. It depends only on $`z`$. Every path just counted stays above row $`m`$ through its release at $`z>m`$. Distinct $`z`$ give disjoint first-crossing events. Each distribution from a top cell to the bottom rows therefore contains the common positive measure

```math
\frac{1-\alpha_h-\eta}{L}\sum_{z=m+1}^{m+w}\nu_z .
```

Other paths, including grouped steps that would overshoot the bottom, still contribute nonnegative mass to the bottom rows under the one- or two-entry deletions. After removing the common measure, only the remaining fraction can contribute to the width of the top ratios. Since $`w/L\to1`$, for every $`\alpha_h\lt \rho\lt 1`$, choosing $`\eta`$ small and then $`n`$ large gives, uniformly for every block,

```math
W_{m+H}\le\rho W_m .
```

All approximation errors entered this multiplicative one-block inequality. From $`n`$ downward there are $`\lfloor(1-\varepsilon)n/H\rfloor`$ complete blocks. Iterating and using $`W_m\le1`$ gives

```math
\limsup_{n\to\infty}\frac{(\log n)^2}{n}\log W_n
\le\frac{1-\varepsilon}{h}\log\rho .
```

Here one may take $`\log0=-\infty`$. First let $`\rho\downarrow\alpha_h`$, then $`\varepsilon\downarrow0`$, and finally $`h\to\infty`$. Since $`h^{-1}\log\alpha_h\to-\pi^2`$, the upper limit is at most $`-\pi^2`$. This proves the asserted bound for every strictly smaller positive $`\kappa`$ for $`W_n`$ and, by Section 1, for the three remainders. A big-$`O`$ bound at $`\kappa=\pi^2`$ or a matching lower decay bound would require an additional estimate.

## 5. Changes of sign

Set $`D_m(\beta)=B_m-\beta A_m`$, with $`A_0=B_0=1`$ for the ordinary empty-prefix branch. The grouped suffix recurrence gives

```math
D_n(\beta)=-\beta\,\mathbf1_{\{2\mid n\}}
+\sum_{\substack{0\le m\lt n\\n-m\ {\rm odd}}} K(n,m)D_m(\beta),
\qquad K(n,m)=\binom{(n+m-1)/2}{m}.
```

For fixed $`m`$ and the opposite parity of $`n`$, $`K(n,m)`$ is a polynomial of degree $`m`$ in $`n`$ with positive leading coefficient. Also

```math
\frac{K(n+2,m)}{K(n,m)}=\frac{n+m+1}{n-m+1}\ge1,
```

an increasing function of $`m`$. We use these two facts separately.

**Both signs over all lengths.** Write $`D_m=D_m(p)`$. This sequence cannot be finitely supported. Its initial value is $`D_0=1-p>0`$. If the largest nonzero index were $`M\ge1`$, then along the opposite parity the nonzero degree-$`M`$ term would eventually dominate all lower degrees and the constant source. If $`M=0`$, every large odd row would still equal $`D_0`$.

Suppose $`D_m`$ were eventually nonnegative. There would be arbitrarily late positive terms on one parity. Choose a positive index $`s\ge1`$ of that parity above all negative indices. For target rows of the opposite parity, $`K(n,s)D_s`$ has higher degree than the finitely many negative terms and the constant source. Those target rows are eventually strictly positive. Reversing the roles of the parities makes both tails strictly positive.

Choose one fixed positive index $`s`$ of each parity in the strictly positive tail. For each target parity choose a sufficiently large base row $`v`$, taking the two bases consecutive. In row $`v`$ the contribution from the compatible $`s`$ strictly exceeds the sum of the absolute values of all negative contributions with $`m\lt s`$ and of the negative part of the constant source. Every compatible $`s\lt m\lt v`$ is strictly positive. This involves only finitely many strict inequalities, so they persist on replacing $`\beta=p`$ by $`p+\delta`$ for some $`\delta>0`$. Negative parts of the finitely many lower terms are continuous in $`\beta`$ as well.

For later target lengths of the same parity, $`K(n,m)/K(v,m)`$ increases with $`m`$ and is at least one. The fixed $`s`$ therefore continues to cover all the earlier negative contributions and the constant. Terms above $`s`$ and below the base are nonnegative, and all new terms are nonnegative by strong induction using the two bases. Hence $`p_n\ge p+\delta`$ eventually, contradicting convergence to $`p`$. Applying the same argument to $`\beta A_m-B_m`$ and perturbing $`\beta`$ down from $`p`$ excludes eventual nonpositivity.

**Within a fixed length parity.** Suppose one parity class of $`D_m`$ were eventually nonnegative. If it has arbitrarily late positive terms, choose a positive index above every negative index of that class. Target rows of the opposite parity use only this class, so the degree comparison makes those rows eventually positive. The entire sequence would then be eventually nonnegative. If the given class is instead eventually zero, the other class is eventually a finite sum of fixed-index polynomials and a constant. This polynomial has an eventual weak sign, again forcing an eventual weak sign on the whole sequence. Applying the argument to $`-D_m`$ as well shows that in **each** parity class, $`e_n=D_n/A_n`$ takes both signs infinitely often.

Every transition $`e_{n-1}\le0\lt e_n`$ satisfies $`\Delta_n\ge e_n>0`$ and $`R_n=e_n-2r_ne_{n-1}\ge e_n>0`$. At every transition $`e_{n-1}\ge0>e_n`$, both inequalities reverse. Each type occurs infinitely often, including when runs of zero values intervene. Thus $`\Delta_n`$ and $`R_n`$ both have infinitely many terms of each sign. Moreover, at infinitely many common indices with $`e_n\ne0`$,

```math
|\Delta_n|\ge |e_n|,\qquad |R_n|\ge |e_n|.
```

## Reproducible calculations

Run both scripts from the directory containing this article with Python 3.8 or newer. They use the standard library. The rank calculation checks nesting at every threshold through 1000 and the three-row contraction wherever it applies. The suffix calculation verifies the digits, width and the two signed enclosures with exact rational comparisons. [Rank recurrence](checks/verify_parity_remainder.py) · [Suffix calculation](checks/check_parity_rank_suffix.py)

```text
python -B checks/verify_parity_remainder.py
python -B checks/check_parity_rank_suffix.py
```
