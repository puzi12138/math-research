# Local pattern frequencies in a consecutive avoidance class

**English** · [简体中文](proof.zh-CN.md)

For $`n\ge2`$, let $`\mathcal A_n`$ be the set of permutations of $`\{1,\ldots,n\}`$ that avoid the consecutive patterns $`123`$, $`132`$ and $`312`$. A length-three window has pattern $`213`$, for example, when its second value is smallest and its third value is largest. Write $`N_\tau(\pi)`$ for the number of windows of pattern $`\tau`$ in $`\pi`$ and $`a_n=|\mathcal A_n|`$. For $`n\ge3`$, if a permutation is chosen uniformly from $`\mathcal A_n`$ and then a window is chosen uniformly from its $`n-2`$ windows, the probability of $`\tau`$ is

```math
p_n(\tau)=\frac{1}{(n-2)a_n}\sum_{\pi\in\mathcal A_n}N_\tau(\pi).
```

Kitaev previously gave a recurrence for the numbers $`a_n`$. This is class 10 in Hassler and Kirgizov's table, where its three remaining limiting frequencies are posed as open questions. Their normalization uses $`n a_n`$, so their finite-length ratio is $`(n-2)/n`$ times the probability above and has the same limit. [Kitaev, *Multi-avoidance of generalised patterns*](https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/multi_avoid.pdf) · [Hassler and Kirgizov, *Emerging consecutive pattern avoidance*, Table 1 and equation (1)](https://arxiv.org/html/2511.02442v3#S1)

**Theorem.** As $`n\to\infty`$,

```math
\bigl(p_n(213),p_n(231),p_n(321)\bigr)\longrightarrow
\left(\frac12,\frac12,0\right),\qquad
p_n(321)=\Theta\!\left(\frac1{\log n}\right).
```

Moreover, if $`\pi`$ is uniform on $`\mathcal A_n`$, its random vector of empirical window frequencies

```math
\frac{1}{n-2}\bigl(N_{213}(\pi),N_{231}(\pi),N_{321}(\pi)\bigr)
```

converges in probability to $`(1/2,1/2,0)`$. All logarithms are natural. The proof does not determine a leading constant in the $`\Theta`$ estimate.

## 1. Window identities

For $`\pi\in\mathcal A_n`$ let $`K`$ be its number of ascents, and let $`L`$ and $`R`$ be the indicators that its first and last edges are ascents. Adjacent ascents would form a $`123`$ window, so the ascending edges are disjoint. Pair the two positions of each ascent and denote by $`S=n-2K`$ the number of unpaired positions.

The allowed length-three patterns are exactly $`213`$, $`231`$ and $`321`$. A noninitial ascent closes exactly one window, of pattern $`213`$, and a nonfinal ascent starts exactly one window, of pattern $`231`$. Therefore, for every $`n\ge3`$ and every $`\pi\in\mathcal A_n`$,

**(1)**

```math
N_{213}=K-L,\qquad N_{231}=K-R,\qquad
N_{321}=S-2+L+R.
```

The last identity follows because the three counts sum to $`n-2`$. In particular,

**(2)**

```math
S-2\le N_{321}\le S,\qquad
|N_{213}-N_{231}|\le1.
```

## 2. Counting by the number of unpaired positions

Let $`a_{n,s}`$ count the permutations in $`\mathcal A_n`$ with $`S=s`$. We prove that there exist absolute constants $`b,B,\eta\gt 0`$ such that, for all sufficiently large $`n`$,

**(3)**

```math
\Pr\!\left(b\frac n{\log n}\le S\le B\frac n{\log n}\right)
\ge1-e^{-\eta n}.
```

**Upper bound.** Write each ascending pair as $`(x,h)`$, where $`x\lt h`$. If the pair has a successor $`z`$, the window $`(x,h,z)`$ must be $`231`$, and hence $`z\lt x`$. Delete the right endpoint $`h`$ of every ascending pair. The remaining values occur in strictly decreasing order. Indeed, consecutive retained values were either adjacent and descending, or appeared as $`x,h,z`$ and satisfy $`z\lt x`$.

If two consecutive retained values $`x,y`$ are both left endpoints of ascending pairs, the original word has the form $`x,h,y,h'`$. The window $`(h,y,h')`$ ends with an ascent and therefore has pattern $`213`$, giving $`h\lt h'`$. Consequently, the right endpoints are increasing inside each maximal consecutive block of left endpoints among the retained values. The $`s`$ singletons separate these blocks into at most $`s+1`$ slots.

For fixed $`s`$ and $`k=(n-s)/2`$, assign each of the $`n`$ values one of three identities, namely left endpoint, right endpoint, or singleton. This has at most $`3^n`$ possibilities. For each such assignment the retained values are forced into decreasing order. Assign each of the $`k`$ right endpoints to one of the $`s+1`$ slots, then place the assigned values in increasing order. An assignment determines at most one original permutation, even if it fails to produce a valid one. Thus, whenever $`s`$ is feasible,

**(4)**

```math
a_{n,s}\le 3^n(s+1)^{(n-s)/2}.
```

**Lower bound.** Choose an integer $`s_0`$ of the same parity as $`n`$ with $`|s_0-n/\log n|\le2`$. Put $`k=(n-s_0)/2`$ and $`g=s_0+1`$. For large $`n`$ we have $`k\ge g`$. Choose nonnegative integers $`q_1,\ldots,q_g`$ with sum $`k`$ and differing by at most one. Put the smallest $`n-k`$ values in decreasing order, using $`q_i`$ of them as consecutive left endpoints in slot $`i`$ and inserting one singleton between successive slots. Partition the largest $`k`$ values into labeled groups of sizes $`q_i`$. Sort each group increasingly and insert its entries immediately after the corresponding left endpoints.

Each inserted pair is an ascent. Its next retained value, if present, is smaller than its left endpoint, so a window beginning at the pair is $`231`$. A window ending at a pair, if present, begins either at the preceding singleton or at the preceding right endpoint in the same slot. In either case that first value lies strictly between the left and right endpoints, and the window is $`213`$. Windows containing no ascent are $`321`$. Thus every constructed permutation belongs to $`\mathcal A_n`$, and the group assignment is recoverable from it.

Let $`Q=\lceil k/g\rceil\le2k/g`$. Since $`k!\ge(k/e)^k`$ and $`q_i!\le Q^{q_i}`$,

```math
a_n\ge\frac{k!}{\prod_{i=1}^g q_i!}
\ge\left(\frac{g}{2e}\right)^k.
```

There is therefore an absolute $`C_0\gt 0`$ for which, for all sufficiently large $`n`$,

**(5)**

```math
\log a_n\ge H-C_0 n,\qquad
H=\frac n2\log\!\left(\frac n{\log n}\right).
```

To see the last estimate, use $`s_0=n/\log n+O(1)`$, $`g=n/\log n+O(1)`$ and $`k=n/2+O(n/\log n)`$ in $`k\log(g/(2e))`$.

**Tail comparison.** Put $`L_n=\log n`$. If $`s\le bn/L_n`$, inequality (4) gives

**(6)**

```math
\log a_{n,s}
\le H+n\log3+\frac n2\log\!\left(b+\frac{L_n}{n}\right).
```

Choose a fixed $`b\gt 0`$ small enough that, for all sufficiently large $`n`$, the right-hand side is at most $`H-(C_0+2)n`$.

For the other tail, let $`s\ge Bn/L_n`$ and set $`z=(s+1)L_n/n`$. For any fixed $`B\gt 0`$ and all sufficiently large $`n`$, $`\log(s+1)\ge L_n/2`$. Therefore

**(7)**

```math
\begin{aligned}
\frac{n-s}{2}\log(s+1)
&=H+\frac n2\log z-\frac s2\log(s+1)
\\ &\le H+\frac n2\left(\log z-\frac z2\right)+\frac{L_n}{4}.
\end{aligned}
```

The function $`\log z-z/2`$ decreases to $`-\infty`$ for $`z\ge2`$. Choose a fixed sufficiently large $`B`$ so that (4) and (7) again give $`\log a_{n,s}\le H-(C_0+2)n`$ for all sufficiently large $`n`$. In both tails, a zero count is harmless. Dividing by (5) and summing over at most $`n+1`$ values of $`s`$ proves (3), for example with any fixed $`0\lt \eta\lt 2`$ once $`n`$ is sufficiently large. $`\square`$

## 3. Proof of the theorem

Because $`0\le S\le n`$, equation (3) implies

```math
\mathbb E S=\Theta\!\left(\frac n{\log n}\right).
```

By (2), $`p_n(321)=\mathbb E N_{321}/(n-2)=\Theta(1/\log n)`$. Since every window has one of the three allowed patterns and $`|N_{213}-N_{231}|\le1`$, both $`p_n(213)`$ and $`p_n(231)`$ tend to $`1/2`$.

Equation (3) also gives $`S/n\to0`$ in probability. Equation (1) and $`K=(n-S)/2`$ then give convergence in probability of the three empirical frequencies to $`(1/2,1/2,0)`$. This completes the proof. $`\square`$

## 4. A finite recurrence

The following recurrence computes the entire finite distribution of $`N_{321}`$. Let

```math
F_{n,j}(u)=\sum_{\substack{\pi\in\mathcal A_n\\ \pi_n=j}}u^{N_{321}(\pi)},
\qquad F_n(u)=\sum_{j=1}^n F_{n,j}(u),
```

and let $`w_1=u`$ and $`w_r=1`$ for $`r\ge2`$. For $`n\ge4`$,

**(8)**

```math
\begin{aligned}
F_{n,1}(u)&=\sum_{r=1}^{n-1}w_rF_{n-1,r}(u),
\\ F_{n,j}(u)&=\sum_{r=1}^{j-2}w_rF_{n-2,r}(u)
\quad(2\le j\le n).
\end{aligned}
```

Empty sums are zero. The initial rows in increasing final-value order are $`(1,1)`$ at $`n=2`$ and $`(1+u,0,1)`$ at $`n=3`$.

To prove (8), observe that the minimum value $`1`$ can occur only in the last two positions. Otherwise its first three-position window is $`123`$ or $`132`$. Thus, for a valid permutation of length at least two, its last edge descends exactly when its last value is $`1`$. If the last value is $`1`$, delete it and standardize the rest. The newly created final window is $`321`$ precisely when the shorter permutation ends in $`1`$, giving the first equation.

If the last value is $`j\gt 1`$, the last two values are $`(1,j)`$. Delete them and standardize. In the reverse construction, the preceding final value must be less than $`j`$ for the final window to be $`213`$. Its rank $`r`$ in the shortened permutation must therefore satisfy $`r\le j-2`$. The other new window ends in $`1`$ and is $`321`$ precisely when $`r=1`$. This gives the second equation. Each deletion is reversible and covers exactly its stated cases.

In particular,

```math
p_n(321)=\frac{F_n'(1)}{(n-2)F_n(1)}.
```

The [reproducibility guide](checks/README.md) describes exact finite checks of the recurrence and window counts. These calculations support the identities above. The asymptotic claims follow from the proofs in Sections 2 and 3.
