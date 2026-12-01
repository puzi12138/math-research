# Fluctuations of Singleton Increasing Runs

[简体中文](singleton-fluctuations.zh-CN.md) · [Lambert W estimate](lambert-estimate.md) · [Reproducible checks](checks/check_singleton_fluctuations.py)

This note studies the number of singleton maximal increasing runs in the class of permutations that consecutively avoid $`123`$, $`132`$, and $`312`$. It gives a central limit theorem at the natural fluctuation scale and transfers the result to the total number of consecutive $`321`$ windows.

Let $`\mathcal A_n`$ be the set of permutations of $`[n]`$ that consecutively avoid $`123`$, $`132`$, and $`312`$. Draw $`\pi`$ uniformly from $`\mathcal A_n`$. Let $`S=S(\pi)`$ be the number of maximal consecutive increasing runs of length one. Let $`W`$ be the nonnegative real branch of the Lambert function, so $`W(x)e^{W(x)}=x`$, and write

```math
m_n=\frac{n}{W(2n)}, \qquad \sigma_n=\frac{\sqrt{2n}}{\log n}, \qquad n\ge 3,
```

where every logarithm is natural.

**Theorem.** As $`n\to\infty`$ through all integer values,

```math
\frac{S-m_n}{\sigma_n}\ \Longrightarrow\ \mathcal N(0,1),
```

**(1)**

```math
\mathbb E S=m_n+o(\sigma_n), \qquad
\mathrm{Var}(S)\sim \frac{2n}{(\log n)^2}.
```

**(2)**

Let $`N_{321}`$ be the total number of consecutive windows of length three in $`\pi`$ whose relative order is $`321`$. The same three conclusions hold with $`N_{321}`$ in place of $`S`$.

The [previously published proof](https://github.com/puzi12138/math-research/blob/670922b1e796c05f3587386e528dd5ca2a3ff583/proofs/consecutive-pattern-frequencies/proof.md) gives $`p_n(321)=\Theta(1/\log n)`$ for a uniformly selected permutation and a uniformly selected window. The present theorem determines the fluctuation scale of the whole-permutation count. The earlier leading-constant result is available in the [Lambert estimate](lambert-estimate.md), and the original avoidance problem is the tenth class in [Hassler--Kirgizov](https://arxiv.org/html/2511.02442v3#S1).

## 1. A weighted recurrence and its first correction

For real $`|t|\le 1`$, put

```math
Z_n(t)=\sum_{\pi\in\mathcal A_n}e^{tS(\pi)}, \qquad Z_0(t)=1.
```

Deleting the last singleton run together with the $`i`$ increasing pairs that follow it gives the exact recurrence

```math
Z_n(t)=\mathbf 1_{\{2\mid n\}}+
e^t\sum_{0\le i\le (n-1)/2}
\binom{n-i-1}{i}Z_{n-2i-1}(t), \qquad n\ge 1.
```

**(3)**

The upper limit means the integer part. The $`i+1`$ run starts in the suffix are the values $`i+1,i,\ldots,1`$ in that order. The remaining $`i`$ values can be chosen freely and placed, in increasing order, at the right ends of the pairs. The standardized prefix is arbitrary. The terminal term accounts for the unique all-pair permutation at each even length. Since increasing edges are pairwise nonadjacent, $`S=n-2K`$ when $`K`$ is the number of increasing edges, so this recurrence records the statistic under the uniform permutation measure.

For $`x\ge 1`$ define

```math
q(x)=\frac12W(2xe^{-2t}), \qquad H(x)=t+q(x),
```

```math
\alpha(x)=\frac{q(x)}{1+2q(x)}, \qquad
B(q)=-\frac{q(2q^2+5q+4)}{2(1+2q)^2}, \qquad
h(x)=\frac{B(q(x))}{x}.
```

All constants below are uniform for $`|t|\le1`$. Set

```math
f_n=\exp\!\left(\sum_{j=1}^n[H(j)+h(j)]\right), \qquad f_0=1.
```

The identity $`xe^{-2H(x)}=q(x)`$ gives $`x\partial_xH(x)=\alpha(x)`$ and $`|\partial_x^2H(x)|=O(x^{-2})`$. Since $`|B(q)|=O(1+q)`$ and $`|B'(q)|=O(1)`$,

```math
|h(x)|=O\!\left(\frac{\log(2x)}x\right), \qquad
|\partial_xh(x)|=O\!\left(\frac{\log(2x)}{x^2}\right).
```

Also $`\partial_tq=-2q/(1+2q)`$, hence

```math
\sup_{|t|\le1}\left|\partial_t\sum_{j=1}^nh(j)\right|=O(\log(2n)).
```

**(4)**

### Normalized one-step weights

Define

```math
c_n=\frac{\mathbf 1_{\{2\mid n\}}}{f_n}+\sum_iw_{n,i},
\qquad
w_{n,i}=e^t\binom{n-i-1}{i}\frac{f_{n-2i-1}}{f_n}.
```

**Lemma 1.** Uniformly for $`|t|\le1`$,

```math
c_n=1+O\!\left(\frac{\log^4n}{n^2}\right).
```

**(5)**

**Proof.** Write $`q=q(n)`$, $`\alpha=\alpha(n)`$, $`d=2i+1`$, and

```math
\rho_q(i)=e^{-q}\frac{q^i}{i!}.
```

For $`i\le A\log n`$, with $`A`$ a sufficiently large fixed constant, expand the binomial product, $`H(n-a)`$, and $`h(n-a)`$. The result is

```math
\log\frac{w_{n,i}}{\rho_q(i)}
=\frac{D_i(q)}n+O_A\!\left(\frac{\log^3n}{n^2}\right),
```

**(6)**

where

```math
D_i(q)=\alpha i(2i+1)-\frac12i(3i+1)-(2i+1)B(q).
```

The sum of the integer offsets in the binomial numerator is $`i(3i+1)/2`$, while the linear correction from the last $`d`$ values of $`H`$ is $`\alpha d(d-1)/(2n)=\alpha i(2i+1)/n`$. The uncorrected main weight is obtained from $`e^{t-H(n)}=e^{-q}`$ and $`ne^{-2H(n)}=q`$.

If $`I`$ has the Poisson distribution $`\rho_q`$, then

```math
\mathbb E\!\left[\alpha I(2I+1)-\frac12I(3I+1)\right]
=-\frac{q(2q^2+5q+4)}{2(1+2q)}
=(1+2q)B(q).
```

Thus $`\mathbb E D_I(q)=0`$. The second-order exponential remainder contributes $`O(\log^4n/n^2)`$ after summation against the Poisson law.

For the long jumps, first omit $`h`$. Since $`0\le H'(x)\le1/(2x)`$ and

```math
(n)_d=n(n-1)\cdots(n-d+1)\ge (n/e)^d,
```

the uncorrected weight is at most

```math
e^{1/2-q}\frac{(eq)^i}{i!}.
```

For $`A\log n<i\le n/4`$, restoring $`h`$ changes this by at most $`\exp(O(d\log n/n))`$. Taking $`A`$ large makes this tail $`O(n^{-4})`$. For $`i>n/4`$, the full correction factor is at most $`\exp(O(\log^2n))`$, while the factorial tail is $`\exp(-\Omega(n\log n))`$. The even terminal weight $`1/f_n`$ is also $`\exp(-\Omega(n\log n))`$, because $`q(j)=O(\log(2j))`$ and

```math
e^{H(j)}=\sqrt{\frac{j}{q(j)}}.
```

The same factorial estimate bounds the omitted Poisson tail weighted by $`1+|D_i(q)|`$: this weight grows at most quadratically in $`i+q+1`$, which is absorbed by enlarging $`A`$. Thus truncation preserves the first-order cancellation up to $`O(n^{-4})`$. Adding the short and long ranges proves the lemma. ∎

## 2. A continuous limit for the normalized remainder

Let

```math
G_n(t)=\frac{Z_n(t)}{f_n(t)}.
```

Divide the recurrence by $`f_n`$. With the weights in (5), and with the terminal branch sent directly to state $`0`$, the normalized recurrence is

```math
G_v=c_v\,\mathbb E_vG_{X_1},
```

**(7)**

where an ordinary transition decreases the state by $`2I+1`$ and the even terminal transition decreases it to $`0`$. The transition probabilities are the weights divided by $`c_v`$.

Finite values $`G_0,\ldots,G_{n_0}`$ have uniform positive upper and lower bounds on $`|t|\le1`$. Lemma 1 and positivity then give uniform positive upper and lower bounds for all $`G_v`$ by multiplying the factors $`1+O(\log^4v/v^2)`$.

**Lemma 2.** There is a continuous function $`G:[-1,1]\to(0,\infty)`$ such that $`G_n(t)\to G(t)`$ uniformly on $`[-1,1]`$.

**Proof.** Fix a sufficiently large integer $`M`$ and put

```math
H_0=\lceil\log^3M\rceil, \qquad R=\lceil\log^2M\rceil.
```

The symbol $`H_0`$ here denotes an interval length and is distinct from the function $`H(x)`$. All estimates in this proof are uniform for $`|t|\le1`$.

### Local transitions

For $`M\le v\le4M`$, the probability that one step decreases the state by more than $`R`$ is at most $`e^{-a\log^2M}`$ for some $`a>0`$. Indeed, the factorial tail for $`i>(R-1)/2`$ is $`\exp(-\Omega(\log^2M\log\log M))`$, and the global correction factor is only $`\exp(O(\log^2M))`$. The terminal branch is covered by the terminal tail in Lemma 1.

If $`M\le m\le v\le m+H_0\le4M`$ and $`2i+1\le R`$, then

```math
\frac{P_v(2i+1)}{\rho_{q(m)}(i)}
=\exp\!\left(O\!\left(\frac{\log^5M}{M}\right)\right).
```

**(8)**

Relative to $`\rho_{q(v)}(i)`$, the logarithmic error from the binomial product and $`H,h`$ is

```math
O\!\left(\frac{(i+1)^2}{M}+\frac{(i+1)\log M}{M}\right).
```

Moreover, $`|q(v)-q(m)|=O(H_0/M)`$ and $`q(m)\asymp\log M`$, so replacing $`q(v)`$ by $`q(m)`$ costs only

```math
O\!\left(\left(1+\frac{i}{q(m)}\right)\frac{H_0}{M}\right).
```

This proves (8).

### A common landing point

Take $`y\in[m+H_0-R,m+H_0]`$ and let the chain first enter $`(-\infty,m]`$. Put $`D=y-m`$. Choose the positive integer $`\ell`$ with the same parity as $`D`$ and nearest to $`D/(1+2q(m))`$. For large $`M`$,

```math
\ell\asymp\frac{H_0}{\log M}.
```

For $`\ell`$ independent Poisson steps $`1+2I`$, their sum is $`D`$ exactly when

```math
\sum_{r=1}^{\ell}I_r=\frac{D-\ell}{2}.
```

The sum on the left is Poisson with mean $`\lambda=\ell q(m)\asymp H_0`$. The target differs from $`\lambda`$ by $`O(\log M)=o(\sqrt\lambda)`$, so Stirling's formula gives probability at least $`a_1/\sqrt{H_0}`$ for an absolute $`a_1>0`$. Removing paths containing a step larger than $`R`$ costs $`o(H_0^{-1/2})`$, by the $`\ell`$-fold Poisson tail bound.

Every remaining path has all internal states in $`(m,m+H_0]`$, because all decrements are positive. Thus its final step is the first entrance into $`(-\infty,m]`$. By (8), its true weight is at least its fixed-Poisson weight times

```math
\exp\!\left(-O\!\left(\frac{\ell\log^5M}{M}\right)\right)=1-o(1).
```

Therefore the true chain lands at $`m`$ with probability at least $`a_1/\sqrt{H_0}`$, for either starting parity.

### Coupling two starting points

Take $`u,v\in[2M,4M]`$. In $`[M,2M]`$, set

```math
m_j=2M-2H_0-3jH_0
```

and retain the indices with $`m_j\ge M+2H_0`$. There are $`J\asymp M/H_0`$ such indices. Each chain first enters $`(-\infty,m_j+H_0]`$. If all previous steps are at most $`R`$, the entry points lie in the interval used in the previous subsection. Couple their landing distributions by assigning common mass at least $`a_1/\sqrt{H_0}`$ to the event of landing exactly at $`m_j`$, then complete the coupling with the remaining marginal mass. Once both chains land at $`m_j`$, use the same future transitions.

If an attempt fails and no long jump occurs, both landing points lie in $`[m_j-R,m_j]`$, which is above the next entry threshold $`m_j-2H_0`$. Thus the procedure can continue. Before either chain first enters $`(-\infty,M]`$, each makes at most $`8M`$ steps, since every decrement is at least one. A union bound gives a long-jump probability at most $`8Me^{-a\log^2M}`$. Conditional on no long jump, the failure probability over all attempts is at most $`(1-a_1/\sqrt{H_0})^J`$. Therefore

```math
8Me^{-a\log^2M}+
\left(1-\frac{a_1}{\sqrt{H_0}}\right)^J
```

**(9)**

is an upper bound for failure to couple before entering $`(-\infty,M]`$. The two chains may take different numbers of steps before reaching their common state.

### From coupling to uniform convergence

Let $`\tau`$ be the first entrance time of one chain into $`(-\infty,M]`$. Iterating (7) gives

```math
G_u=\mathbb E_u\!\left[\left(\prod_{a<\tau}c_{X_a}\right)G_{X_\tau}\right].
```

Every state is visited at most once. Hence, uniformly over paths,

```math
\left|\prod_{a<\tau}c_{X_a}-1\right|
=O\!\left(\sum_{j\ge M}\frac{\log^4j}{j^2}\right)
=O\!\left(\frac{\log^4M}{M}\right).
```

Combining this with the boundedness of $`G_v`$ and the coupling estimate yields

```math
\sup_{|t|\le1}\sup_{2M\le u,v\le4M}|G_u(t)-G_v(t)|
=O\!\left(\frac{\log^4M}{M}\right).
```

**(10)**

Take $`M`$ through consecutive powers of two. The intervals overlap at their endpoints, and

```math
\sum_{k\ge1}k^4 2^{-k}<\infty.
```

Thus $`G_n`$ is uniformly Cauchy. Its positive lower bound and the continuity of each $`G_n`$ give a positive continuous limit $`G`$. ∎

## 3. The moment-generating function, centering, and the consecutive $`321`$ count

Write

```math
T_n(t)=\sum_{j\le n}H(j), \qquad U_n(t)=\sum_{j\le n}h(j).
```

Both sums start at $`j=1`$. By definition,

```math
\log Z_n(t)=T_n(t)+U_n(t)+\log G_n(t).
```

**(11)**

When $`t\to0`$ together with $`n\to\infty`$, Lemma 2 gives

```math
\log G_n(t)-\log G_n(0)=o(1).
```

Uniform convergence is needed here. Bounds on $`G_n`$ alone would not imply this increment estimate.

Put $`v_j=W(2je^{-2t})`$. Then

```math
\partial_tH(j)=\frac1{1+v_j}, \qquad
\partial_t^2H(j)=\frac{2v_j}{(1+v_j)^3}.
```

At $`t=0`$, comparison of decreasing sums with integrals gives

```math
T_n'(0)=\frac n{W(2n)}+O(1),
```

**(12)**

and

```math
T_n''(0)=\frac{2n}{W(2n)(1+W(2n))}+O(1)\sim\sigma_n^2.
```

**(13)**

The antiderivatives are $`x/W(2x)`$ and $`2x/[W(2x)(1+W(2x))]`$, respectively. Both have finite limits at zero, and the second summand is decreasing on $`x\ge1`$. Since $`\partial_tv_j=-2v_j/(1+v_j)`$,

```math
\sup_{|t|\le1}|T_n'''(t)|=O(n).
```

For fixed real $`z`$, take $`t=z/\sigma_n`$. By (4),

```math
U_n(t)-U_n(0)=O(|t|\log n)=o(1).
```

Taylor expansion of $`T_n`$ at zero has remainder $`O(n|t|^3)=o(1)`$. Combining this with (11) through (13) and Lemma 2 gives

```math
\log\mathbb E\exp\!\left(z\frac{S-m_n}{\sigma_n}\right)
=\log Z_n(t)-\log Z_n(0)-tm_n
\longrightarrow \frac{z^2}{2}.
```

**(14)**

The moment-generating-function convergence theorem yields

```math
\frac{S-m_n}{\sigma_n}\Longrightarrow\mathcal N(0,1).
```

Taking $`z=2`$ and $`z=-2`$ in (14) gives a uniform bound on

```math
\mathbb E e^{2| (S-m_n)/\sigma_n |}
\le
\mathbb E e^{2(S-m_n)/\sigma_n}
+\mathbb E e^{-2(S-m_n)/\sigma_n}.
```

This exponential bound implies uniform integrability of the first and second powers of $`(S-m_n)/\sigma_n`$. Therefore the limiting normal law also gives

```math
\mathbb E S=m_n+o(\sigma_n), \qquad
\mathrm{Var}(S)\sim\sigma_n^2.
```

Since $`\sigma_n^2=2n/(\log n)^2`$, this proves (2).

Every consecutive $`321`$ window has its middle position in an interior singleton run. Conversely, every singleton run except possibly the first and the last contributes one such window. Thus, for every permutation,

```math
S-2\le N_{321}\le S,
```

and in fact the difference is the sum of the indicators that the first or last run is a singleton. The difference is bounded by two. Dividing by $`\sigma_n\to\infty`$ transfers the central limit theorem from $`S`$ to $`N_{321}`$. The same bounded difference transfers the mean estimate and variance asymptotic.

If a single window is sampled uniformly after the permutation, its $`321`$ indicator is a different random object. The theorem here concerns the total count $`N_{321}`$ in one random permutation.

## 4. Exact checks

The companion script [`check_singleton_fluctuations.py`](checks/check_singleton_fluctuations.py) accumulates the exact integer triple

```math
\left(|\mathcal A_n|,\ \sum_{\pi\in\mathcal A_n}S(\pi),\ \sum_{\pi\in\mathcal A_n}S(\pi)^2\right)
```

by the last-entry-rank recurrence. It agrees term by term with the full singleton-distribution recurrences for $`3\le n\le30`$. The resulting values are shown below.

| $`n`$ | $`\mathbb E S`$ | $`\mathrm{Var}S`$ | $`\mathrm{Var}S/\sigma_n^2`$ | $`(\mathbb E S-m_n)/\sigma_n`$ |
| ---: | ---: | ---: | ---: | ---: |
| 10 | 4.17256 | 2.18804 | 0.58004 | −0.18668 |
| 50 | 14.67686 | 6.04567 | 0.92522 | −0.03577 |
| 100 | 25.48153 | 9.62191 | 1.02029 | 0.01126 |
| 500 | 95.59138 | 29.75371 | 1.14913 | 0.06801 |
| 1000 | 171.81524 | 49.38480 | 1.17825 | 0.07514 |
| 2000 | 311.54310 | 82.91864 | 1.19763 | 0.07569 |

The finite-size ratio approaches its limiting value slowly. The theorem follows from the uniform local tilt estimate and the convergent normalized remainder, rather than from the moderate-size numerical ratios.
