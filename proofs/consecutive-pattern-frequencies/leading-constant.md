# The leading constant for a consecutive pattern frequency

**English** · [简体中文](leading-constant.zh-CN.md)

For $`n\ge 3`$, let $`\mathcal A_n`$ be the permutations of $`[n]=\{1,\ldots,n\}`$ that avoid the consecutive patterns $`123`$, $`132`$, and $`312`$. Choose $`\pi`$ uniformly from $`\mathcal A_n`$, then choose one of its $`n-2`$ consecutive three-term windows uniformly. Let $`p_n(321)`$ be the probability that the chosen window has pattern $`321`$. All logarithms are natural.

The earlier proof established $`p_n(321)=\Theta(1/\log n)`$ and the limiting frequencies of all three allowed patterns. Kitaev gave a recurrence for the enumeration of the avoidance class. Hassler and Kirgizov list its local pattern frequencies as a problem in their class 10. [Earlier proof](proof.md) · [Kitaev](https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/multi_avoid.pdf) · [Hassler and Kirgizov](https://arxiv.org/html/2511.02442v3#S1)

**Theorem.** As $`n`$ tends to infinity through all integers,

```math
(\log n)p_n(321)\longrightarrow 1.
```

Let $`S`$ be the number of singleton maximal consecutive increasing runs of the uniformly chosen permutation. For every fixed $`\varepsilon>0`$, there is $`\gamma_\varepsilon>0`$ such that, for all sufficiently large $`n`$,

```math
\Pr\!\left(\left|\frac{S\log n}{n}-1\right|\ge\varepsilon\right)
\le e^{-\gamma_\varepsilon n}.
```
**(1)**

Consequently $`S\log n/n\to1`$ in $`L^1`$. The empirical frequency of $`321`$, multiplied by $`\log n`$, also converges to $`1`$ in $`L^1`$. The theorem concerns a uniformly chosen window and does not assert a limit for a prescribed window position.

## 1. Exact counting by runs

Because $`123`$ is forbidden, every maximal consecutive increasing run is either a singleton $`U`$ or an increasing pair $`P`$. Fix $`S=s`$ and put $`k=(n-s)/2`$, the number of pairs. The feasible parameters have $`0\le s\le n`$ and $`s\equiv n\pmod2`$. The run word has the unique form

```math
P^{i_0}UP^{i_1}U\cdots UP^{i_s},
\qquad i_j\ge0,\qquad i_0+\cdots+i_s=k.
```

Set $`H_j=\sum_{a<j}i_a`$ and $`b_j=\max(j-1,0)`$. Let $`a_{n,s}`$ count the permutations in $`\mathcal A_n`$ with $`S=s`$.

**Lemma 1.** For every feasible $`n,s`$,

```math
a_{n,s}
=\sum_{i_0+\cdots+i_s=k}
 \prod_{j=0}^{s}\binom{2H_j+b_j+i_j}{i_j}.
```
**(2)**

*Proof.* If the minimum has two successors, the window beginning at it is $`123`$ or $`132`$. Thus the minimum lies in the final two positions. If the last run is $`U`$, its value is the final minimum. If the last run is $`P`$, its first value is the minimum in the penultimate position. Deleting the last run and standardizing the prefix preserves the remaining runs.

Appending $`U`$ to a valid prefix means appending a new minimum. Suppose a valid prefix has length $`m\ge1`$ and final rank $`r`$. To append $`P`$, place the new minimum $`1`$ first and give the new last value rank $`h`$. The window consisting of the old last value and the pair must be $`213`$, so precisely $`r+2\le h\le m+2`$ is allowed. If a further new window exists, it ends at $`1`$ and is $`231`$ or $`321`$. This construction is inverse to deleting the last run.

The initial word $`P^{i_0}`$ has a unique filling. The first pair is $`12`$, and each later pair has a uniquely determined last rank. The empty initial word also has one filling. For $`j\ge1`$, the length before the $`j`$-th $`U`$ is $`M=2H_j+j-1`$. After appending that $`U`$, the last rank is $`1`$. If $`h_\ell`$ is the last rank after the $`\ell`$-th subsequent pair, the allowed ranks are equivalent to

```math
1\le h_1-2\le h_2-4\le\cdots\le h_{i_j}-2i_j\le M+1.
```

The number of choices is $`\binom{M+i_j}{i_j}`$, including the value $`1`$ when $`i_j=0`$. Multiplication over the groups and summation over all run words give (2). In particular, when $`s=0`$, the feasible even-length class contains one pure-pair word. $`\square`$

## 2. Bounds with subexponential error

Put $`g=s+1`$. The factor $`2`$ in the following bounds is needed to determine the leading constant.

**Lemma 2.** For feasible $`n,s`$ with $`k\ge1`$, let $`D=\lceil k/g\rceil`$. Then

```math
(2g)^k\frac{\exp[-D(1+\log k)]}{\binom{k+s}{s}}
\le a_{n,s}\le
(2g)^k\binom{k+s}{s}.
```
**(3)**

When $`k=0`$, $`a_{n,n}=1`$, and the upper bound remains valid.

*Proof.* In a summand of (2), write $`t=H_j+\ell`$, $`1\le\ell\le i_j`$. Across all groups, $`t`$ takes each value from $`1`$ to $`k`$ once. Factoring the binomial coefficients gives

```math
\prod_{j=0}^{s}\binom{2H_j+b_j+i_j}{i_j}
=\frac{2^kk!}{\prod_{j=0}^{s}i_j!}
 \prod_{j=0}^{s}\prod_{\ell=1}^{i_j}
 \left(1+\frac{b_j-\ell}{2t}\right).
```
**(4)**

Each correction factor is at most $`1+s/t`$, so the correction product is at most $`\binom{k+s}{s}`$. The multinomial theorem gives the upper bound after summing $`k!/\prod i_j!`$ over all allocations.

For the lower bound, retain a balanced allocation whose group sizes differ by at most one. Its largest group has size at most $`D`$, and it maximizes $`k!/\prod i_j!`$. There are $`\binom{k+s}{s}`$ allocations, so this coefficient is at least $`g^k/\binom{k+s}{s}`$. Since $`b_j\ge0`$ and $`\ell/(2t)\le1/2`$, each logarithm of a correction factor is at least

```math
\log\!\left(1-\frac{\ell}{2t}\right)\ge-\frac{\ell}{t}\ge-\frac Dt.
```

Summing over $`t`$ and using $`\sum_{t=1}^k 1/t\le1+\log k`$ proves the lower bound. $`\square`$

## 3. Concentration and the window probability

Let $`L=\log n`$ and define

```math
f_n(x)=\frac{n-x}{2}\log\bigl(2(x+1)\bigr),
\qquad 0\le x\le n.
```

For each fixed $`B>1`$, Lemma 2 gives, uniformly over feasible $`s\le Bn/L`$,

```math
\log a_{n,s}\le f_n(s)+o(n).
```
**(5)**

Indeed, $`k+s\le n`$, and for $`s\ge1`$,
$`\log\binom{k+s}{s}\le s\log(en/s)=O_B(n\log L/L)=o(n)`$. For $`s=0`$ this error is zero. Over the full range, $`\log a_{n,s}\le f_n(s)+n\log2`$.

Choose a feasible $`s_0`$ closest to $`n/L`$. Then $`|s_0-n/L|\le1`$, and the lower bound in Lemma 2 has $`D=O(L)`$. Hence

```math
\log|\mathcal A_n|\ge\log a_{n,s_0}\ge f_n(s_0)-o(n),
```
**(6)**

because $`D(1+\log k)=O(L^2)=o(n)`$, and the logarithm of the binomial coefficient is $`o(n)`$. For each fixed $`c>0`$,

```math
f_n(cn/L)
=\frac n2\bigl(L-\log L+\log2+\log c-c\bigr)+o(n).
```
**(7)**

Changing $`x`$ by $`O(1)`$ near $`n/L`$ changes $`f_n(x)`$ by $`O(L)`$, so $`f_n(s_0)`$ may be replaced by $`f_n(n/L)`$ in (6) at a cost $`o(n)`$. The function $`\log c-c`$ has its unique maximum at $`c=1`$.

To cover all feasible $`s`$, observe that

```math
2f_n'(x)=\frac{n+1}{x+1}-1-\log\bigl(2(x+1)\bigr)
```

is strictly decreasing and $`2f_n'(cn/L)/L\to1/c-1`$ for fixed $`c>0`$. Fix $`0<\varepsilon<1`$ and take $`B=8`$. For all sufficiently large $`n`$, $`f_n`$ increases on $`x\le(1-\varepsilon)n/L`$ and decreases on $`x\ge(1+\varepsilon)n/L`$. By (5) and (7), each feasible $`s\le Bn/L`$ with $`|sL/n-1|\ge\varepsilon`$ has a logarithmic count at least a positive constant times $`n`$ below the lower bound in (6).

For $`s>Bn/L`$, the full-range upper bound and monotonicity give

```math
\log a_{n,s}\le f_n(Bn/L)+n\log2.
```

Since $`(B-1-\log B)/2>\log2`$, (7) again leaves a positive gap proportional to $`n`$. Summing over at most $`n+1`$ choices of $`s`$ and dividing by (6) proves (1), after reducing $`\gamma_\varepsilon`$ if necessary. For $`\varepsilon\ge1`$, apply the bound with a smaller positive value. The parity restriction has been retained throughout, so all sufficiently large integer lengths are covered.

Set $`X_n=S L/n`$. Since $`0\le X_n\le L`$, (1) implies

```math
\mathbb E|X_n-1|
\le\varepsilon+(L+1)e^{-\gamma_\varepsilon n}.
```

Letting $`n\to\infty`$ and then $`\varepsilon\downarrow0`$ shows $`X_n\to1`$ in $`L^1`$.

A $`321`$ window has its midpoint at an internal singleton run, and every internal singleton run is the midpoint of such a window. Writing $`N_{321}`$ for its number,

```math
N_{321}=S-\mathbf1_{\{\text{first run is a singleton}\}}
          -\mathbf1_{\{\text{last run is a singleton}\}}.
```
**(8)**

For $`n\ge3`$, normalization by the actual number $`n-2`$ of windows gives

```math
(\log n)p_n(321)
=\frac n{n-2}\mathbb E X_n
 +O\!\left(\frac{\log n}{n-2}\right)\longrightarrow1.
```

Equation (8) also yields $`N_{321}\log n/(n-2)\to1`$ in $`L^1`$.

The weighted recurrence gives a more precise estimate of the mean. Two Python 3.8+ scripts check the run-word weights by direct enumeration through length 10 and the singleton distributions by independent recurrences through length 30. Run each script from the checks directory with assertions enabled. [Lambert W estimate](lambert-estimate.md) · [Run-word check](checks/verify_leading_weights.py) · [Singleton distribution check](checks/check_singleton_leading.py)
