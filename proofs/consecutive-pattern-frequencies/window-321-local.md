# A parity-weighted local limit for consecutive 321 windows

[简体中文](window-321-local.zh-CN.md) · [Singleton local limit](local-limit.md) · [Gaussian fluctuations](singleton-fluctuations.md)

Choose uniformly a permutation of $`[n]=\{1,\ldots,n\}`$ in which no three consecutive entries have relative order $`123`$, $`132`$, or $`312`$. Let $`N_n`$ count the consecutive windows of relative order $`321`$ in the entire permutation. All integers from $`0`$ to $`n-2`$ occur, but the two parity classes have different limiting masses. This avoidance class is the tenth class in Table 1 of Hassler and Kirgizov. [Hassler and Kirgizov, *Emerging consecutive pattern avoidance*](https://arxiv.org/html/2511.02442v3#S1)

Use natural logarithms and the nonnegative real solution of $`W(x)e^{W(x)}=x`$. Put

```math
m_n=\frac{n}{W(2n)},\qquad
\sigma_n=\frac{\sqrt{2n}}{\log n},\qquad
z_{n,j}=\frac{j-m_n}{\sigma_n},\qquad
\phi(z)=\frac{e^{-z^2/2}}{\sqrt{2\pi}} .
```

**Theorem.** There is a constant

```math
0.6412034904721642123379057\le p\le0.6412034904721642123379058
```

such that, as $`n`$ tends to infinity through all integers,

```math
\sup_{j\in\mathbb Z}
\left|\sigma_n\Pr(N_n=j)-
\big[1+(1-2p)(-1)^{\,n-j}\big]\phi(z_{n,j})\right|
\longrightarrow 0 .
```

The constant $`p`$ is the limiting probability that the first increasing run has length one. The Gaussian coefficients are $`2p`$ on integers of parity opposite to $`n`$ and $`2(1-p)`$ on integers of the same parity. The corresponding total masses tend to $`p`$ and $`1-p`$. The absolute error in point probability is $`o(1/\sigma_n)`$ uniformly on all integers. On every fixed interval $`|z_{n,j}|\le C`$ it is also a uniform relative error of $`o(1)`$. The theorem holds with the true mean and standard deviation of $`N_n`$ in place of $`m_n,\sigma_n`$.

## 1. Exact endpoint counts

Each maximal increasing run is a singleton $`U`$ or an increasing pair $`P`$. Write $`S_n`$ for the number of singleton runs and $`U_\ell,U_r`$ for the indicators that the first and last runs are singletons. If $`K`$ is the number of increasing pairs, then $`S_n=n-2K`$. The middle entry of a $`321`$ window is precisely an interior singleton. Consequently, for $`n\ge2`$,

```math
N_n=S_n-U_\ell-U_r,\qquad S_n\equiv n\pmod 2 .
```

If $`I_1,I_{n-1}`$ indicate that the first and last edges are ascents, then $`U_\ell=1-I_1`$ and $`U_r=1-I_{n-1}`$. Thus the same identity is $`N_n=S_n-2+I_1+I_{n-1}`$. At length one we set both singleton indicators to one for the recurrences. [Window-count identity](proof.md)

Every word in $`U,P`$ can be realized. Put the smallest available values in decreasing order at the run starts. Use the remaining values for the right ends of pairs, in increasing order within every consecutive string of pairs. The only possible triples across runs are then allowed. Given $`0\le j\le n-2`$ of the same parity as $`n`$, take $`s=j+2`$ singletons, put a singleton at each end, and place $`(n-s)/2`$ pairs between them. For the opposite parity take $`s=j+1`$ and the word $`U^sP^{(n-s)/2}`$, with at least one final pair. Both constructions give $`N_n=j`$.

Let $`J_n^{ab}(z)`$ count permutations with $`U_\ell=a`$, $`U_r=b`$, each weighted by $`z^{S_n}`$. Put $`F_n^a=J_n^{a0}+J_n^{a1}`$. Deleting the final singleton and its $`i`$ following pairs removes a suffix $`UP^i`$ of length $`2i+1`$. Its run starts are $`i+1,i,\ldots,1`$. The $`i`$ right ends can be chosen freely from the other $`n-i-1`$ values and inserted in increasing order. Each standardized prefix therefore has the same number of extensions. A nonempty prefix retains its first indicator. In an ordinary branch with empty prefix the new singleton is first, so take $`F_0^1=1,F_0^0=0`$. At even positive length there is also one all-pair permutation. This is the suffix decomposition in the enumeration of the avoidance class. [Kitaev, *Multi-avoidance of generalised patterns*](https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/multi_avoid.pdf) · [Singleton recurrence](singleton-fluctuations.md)

For $`n\ge1`$ write $`\epsilon_i=\mathbf1_{\{i=0\}}`$. The joint recurrence is

```math
J_n^{ab}(z)=\mathbf1_{\{2\mid n,\ a=b=0\}}+
z\sum_{\substack{0\le i\le(n-1)/2\\\epsilon_i=b}}
\binom{n-i-1}{i}\,F_{n-1-2i}^{a}(z).
```

Write $`A_n=F_n^0(1)+F_n^1(1)`$, $`B_n=F_n^1(1)`$, $`p_n=B_n/A_n`$, and $`r_n=A_{n-1}/A_n`$. In these counts $`A_0=B_0=1`$. For all sums over $`m`$ below, $`0\le m<n`$ and $`n-m`$ is odd. The scalar recurrences read

```math
K(n,m)=\binom{(n+m-1)/2}{m},\quad
A_n=\mathbf1_{\{2\mid n\}}+\sum_m K(n,m)A_m,\quad
B_n=\sum_m K(n,m)B_m .
```

A last singleton is equivalent to a final entry equal to the minimum. Removing that entry decreases $`S_n`$ by one and preserves $`U_\ell`$. Thus $`J_n^{a1}(z)=zF_{n-1}^a(z)`$ for $`n\ge2`$. It follows that $`\Pr(U_r=1)=r_n`$ and $`\Pr(U_\ell=1,U_r=1)=r_np_{n-1}`$. The parity changes precisely when one endpoint is a singleton, giving the exact identity

```math
\Pr(N_n\not\equiv n\pmod2)=p_n+r_n(1-2p_{n-1}).
```

## 2. The limiting first-run probability

Under the uniform permutation law an ordinary deletion takes length $`v`$ to $`m`$ with probability $`K(v,m)A_m/A_v`$. Conditional on the step, the standardized remaining permutation is uniform. An ordinary deletion to zero means the original first run was a singleton. The all-pair terminal branch at an even length, of probability $`1/A_v`$, means it was a pair. Keeping the two outcomes distinct makes $`p_v`$ a hitting probability.

**Lemma.** There is a limit $`p`$ such that $`p_n-p=o(r_n)`$.

**Proof.** Use the positive comparison sequence $`f_v`$ at zero tilt in the Gaussian fluctuation theorem, with $`f_0=1`$. It satisfies $`\log(f_v/f_{v-1})=q(v)+O(\log v/v)`$, where $`q(v)=W(2v)/2`$. The ratios $`G_v=A_v/f_v`$ have positive upper and lower bounds, and $`f_v\ge\exp(c v\log v)`$ for all sufficiently large $`v`$. Define $`h_v=B_v/f_v`$, so $`h_0=1`$ and $`0\le h_v\le G_v`$.

The associated auxiliary chain uses ordinary weights $`K(v,m)f_m/f_v`$ and terminal weight $`\mathbf1_{\{2\mid v\}}/f_v`$. Divide each by their row sum $`c_v`$ to get transition probabilities, with the terminal branch going to state zero. The fluctuation theorem gives $`c_v=1+O((\log v)^4/v^2)`$. Its coupling estimate also gives the following consequence. For two starting lengths in $`[2b,4b]`$, couple the chains until each first enters $`[0,b]`$. Their entrance states differ with probability $`O(1/b)`$. This follows from its bounds on long steps and on failure to land at a common state. [Gaussian fluctuations, Lemmas 1 and 2](singleton-fluctuations.md)

In terms of one auxiliary step $`X_1`$, the two scalar recurrences in Section 1 become

```math
G_v=c_v\,\mathbb E_v G_{X_1},\qquad
h_v=c_v\,\mathbb E_v h_{X_1}-\frac{\mathbf1_{\{2\mid v\}}}{f_v}.
```

The subtraction removes the all-pair branch, whose first indicator is zero although $`h_0=1`$. Iterate to the first entrance time $`\tau`$ into $`[0,b]`$. Each positive length is visited at most once, so the product of the $`c_v`$ factors before $`\tau`$ differs from one by $`O(\sum_{j>b}(\log j)^4/j^2)=O((\log b)^4/b)`$, uniformly over paths. The absolute contribution of the subtractions is at most a constant times $`\sum_{j>b}1/f_j=O(1/b)`$. Since $`h`$ and $`G`$ are bounded sequences, the coupling of the entrance states now gives

```math
\sup_{2b\le u,v\le4b}
\big(|h_u-h_v|+|G_u-G_v|\big)=O((\log b)^4/b).
```

Take $`b`$ through consecutive powers of two. The intervals meet at their endpoints and the bounds have tail $`O((\log n)^4/n)`$ from length $`n`$ onward. It follows that both sequences converge with this error bound. The limit of $`G_n`$ is positive, so $`p_n=h_n/G_n=p+O((\log n)^4/n)`$ for some $`p`$.

At zero tilt, $`r_n=(G_{n-1}/G_n)(f_{n-1}/f_n)`$, and $`G_{n-1}/G_n\to1`$. The ratio formula for $`f_n`$ now gives

```math
r_n\sim e^{-q(n)}=\sqrt{\frac{W(2n)}{2n}},\qquad
\sigma_n r_n\longrightarrow0 .
```

In particular $`p_n-p=o(r_n)`$. This proves the lemma. ∎ Substitution into the exact parity identity gives the first correction to the total mass of the opposite parity class,

```math
\Pr(N_n\not\equiv n\pmod2)=p+(1-2p)r_n+o(r_n).
```

## 3. An integer certificate for the parity weight

The scalar recurrence specifies the limit exactly. For example, the rational series

```math
p=p_2+\sum_{k\ge1}\big(p_{2^{k+1}}-p_{2^k}\big)
```

converges absolutely by the lemma. A short integer argument already gives $`p_n\ge3/5`$ for $`n\ge3`$. For $`D_m=5B_m-3A_m`$, the first seven values from $`m=0`$ are $`2,2,-1,1,2,1,8`$. At even $`n=2h\ge4`$, the term $`m=1`$ contributes $`2h`$, covering the constant term $`-3`$. At odd $`n=2h+1\ge7`$, the only negative term in the induction is the one at $`m=2`$. Its magnitude $`\binom{h+1}{2}`$ is at most the contribution $`2\binom{h+2}{4}`$ at $`m=4`$. This proves $`D_n\ge0`$ by induction and determines which parity has the larger limiting mass.

For the enclosure in the theorem, set $`d=10^{25}`$ and $`b=6412034904721642123379057`$. Use the residual $`D_m=dB_m-bA_m`$ for the lower bound and $`D_m=(b+1)A_m-dB_m`$ for the upper bound. Each obeys the same recurrence with an even-length constant $`c=-b`$ or $`c=b+1`$, respectively. For each base $`v=240,241`$ put $`h=v-1`$ and compute the integer

```math
E_v=\max(0,-c\,\mathbf1_{\{2\mid v\}})
+\sum_{\substack{0\le m\le h-1\\m\equiv h\pmod2}}
K(v,m)\max(0,-D_m).
```

The four quotients $`\lfloor D_h/E_v\rfloor`$ are obtained by the integer recurrences. [Suffix counts](checks/check_321_endpoint_law.py) · [Final-rank counts](checks/verify_321_parity_local.py)

| Bound | $`v=240`$ | $`v=241`$ |
| --- | ---: | ---: |
| Lower | 21184 | 1070 |
| Upper | 362 | 226 |

In every case $`D_h\ge E_v>0`$ and $`K(v,h)=1`$. For a fixed old index $`m`$ and the same parity of $`n`$ as $`v`$,

```math
\frac{K(n+2,m)}{K(n,m)}=\frac{n+m+1}{n-m+1}.
```

This factor is at least one and increases with $`m`$. As $`n`$ grows by two, the term with $`m=h`$ thus grows at least as fast as every older negative contribution, and covers the fixed negative constant as well. At $`n\ge240`$, every new term with $`h<m<n`$ is nonnegative by strong induction using the two parity bases. This proves $`b/d\le p_n\le(b+1)/d`$ for every $`n\ge240`$, and hence the stated enclosure for $`p`$.

## 4. The local limit with the first run marked

Put $`\lambda_1=p`$ and $`\lambda_0=1-p`$. We first prove, for each $`a\in\{0,1\}`$,

```math
\sup_{s\in n+2\mathbb Z}
\left|\frac{\sigma_n}{2}\Pr(S_n=s,U_\ell=a)-
\lambda_a\phi(z_{n,s})\right|\longrightarrow0 .
```

**Low frequencies.** Let $`k=\lfloor n^{1/4}\rfloor`$. Stop the uniform deletion chain on its first entrance into $`[0,k]`$. Let $`Y`$ be the remaining length and $`T`$ the number of ordinary steps taken by that time. The probability that $`Y<k/2`$ is $`o(1)`$. Indeed, from $`v>k`$ such an entrance requires a decrement greater than $`v/2`$ or an all-pair terminal branch. Summing the one-step bound $`O(e^{-c(\log v)^2})`$ over $`v>k`$ gives $`o(1)`$. [Long-step bound for the uniform deletion chain](local-limit.md)

On $`k/2\le Y\le k`$, the uniform remaining permutation supplies the original first indicator and at most $`k=o(\sigma_n)`$ further singletons. Conditional on the deletion history, the probability of the mark $`a`$ is $`p_Y`$ for $`a=1`$ and $`1-p_Y`$ for $`a=0`$. It tends uniformly to $`\lambda_a`$ on this range. For a fixed real $`u`$, replacing $`S_n`$ by $`T`$ in the centered phase costs at most $`|u|k/\sigma_n+o(1)`$ in expectation. The phase of $`T`$ is determined by the stopped history. Taking the conditional expectation of the mark, then restoring $`S_n`$ and applying its central limit theorem, gives

```math
\mathbb E\!\left[e^{iu(S_n-m_n)/\sigma_n}
\mathbf1_{\{U_\ell=a\}}\right]\longrightarrow\lambda_a e^{-u^2/2}.
```

**Intermediate and high frequencies.** Write $`\chi_n^a(\theta)=\mathbb E[e^{i\theta S_n}\mathbf1_{\{U_\ell=a\}}]`$ and $`L=\log n`$. The singleton local limit proof groups ordinary deletions into blocks with threshold $`\lceil L^2\rceil`$ below the current length, discarding decrements larger than this threshold width and all-pair terminal branches. For each retained block its complex transition weights, summed in absolute value over the landing states, are at most $`1-c\sin^2\theta`$. The cancellation pairs paths that first cross at the same state, with step counts differing by two. After $`\lfloor n/(5\lceil L^2\rceil)\rfloor`$ such blocks every retained landing state $`y`$ is at least $`3n/5`$. Its nonempty prefix determines $`U_\ell`$. We can therefore attach $`\chi_y^a(\theta)`$, of modulus at most one, at that state. Iterating the row bound and adding the discarded probability gives

```math
|\chi_n^a(\theta)|\le \exp(-cn\sin^2\theta/L^2)+n\exp(-c'L^2),
\qquad |\theta|\le\pi/2 .
```

The estimate for each block acts on an arbitrary bounded continuation, which is what permits the first-run indicator. [Singleton local limit, Sections 2–4](local-limit.md)

For $`s\equiv n\pmod2`$, inversion on $`[-\pi/2,\pi/2]`$ gives the scaled mass $`(\sigma_n/2)\Pr(S_n=s,U_\ell=a)`$. After writing $`u=\sigma_n\theta`$, its integral has the factor $`1/(2\pi)`$ and phase $`e^{-iuz_{n,s}}`$ against the centered transform. The first term of the frequency bound is at most $`e^{-c''u^2}`$, since $`|\sin\theta|\ge2|\theta|/\pi`$ in this interval. The integral of the additive term is $`O(\sigma_n n e^{-c'L^2})=o(1)`$. The low-frequency limit on compact intervals and the Gaussian tail bound give convergence in $`L^1(\mathbb R)`$ to $`\lambda_a e^{-u^2/2}`$ after extension by zero. Subtraction of the Gaussian inversion formula proves the marked local limit uniformly in $`s`$.

Put $`M_n=S_n-U_\ell`$. If $`j\equiv n\pmod2`$, then $`\{M_n=j\}=\{S_n=j,U_\ell=0\}`$. For the other parity, $`\{M_n=j\}=\{S_n=j+1,U_\ell=1\}`$. Translating the Gaussian by one lattice unit changes its density by $`O(1/\sigma_n)`$ uniformly. Hence $`M_n`$ already satisfies the theorem. Since $`N_n=M_n-U_r`$, the two point probabilities differ by at most $`r_n=o(1/\sigma_n)`$. This proves the theorem for $`N_n`$. The moment estimates give $`\mathbb E N_n-m_n=o(\sigma_n)`$ and $`\sqrt{\mathrm{Var}(N_n)}/\sigma_n\to1`$. The resulting change in the Gaussian is uniform, by continuity on compact intervals and decay on both tails. Both parity weights are positive, giving relative convergence on the stated central intervals. [Moment estimates](singleton-fluctuations.md)

The rare last-singleton class also has a conditional local law. Exactly,

```math
\Pr(S_n=s,U_\ell=a,U_r=1)=r_n\Pr(S_{n-1}=s-1,U_\ell=a).
```

After division by $`r_n`$ the right side is covered by the marked local limit, since $`m_n-m_{n-1}=O(1)`$ and $`\sigma_{n-1}/\sigma_n\to1`$.

## 5. The signed effect of the last run

Within the last-singleton class, deletion gives $`N_n=M_{n-1}`$ and $`M_n=M_{n-1}+1`$. Everywhere else $`M_n=N_n`$. Therefore for every integer $`j`$ and $`n\ge2`$,

```math
\Pr(N_n=j)-\Pr(M_n=j)
=r_n\big[\Pr(M_{n-1}=j)-\Pr(M_{n-1}=j-1)\big].
```

Equivalently, with $`H_n(z)=\mathbb E z^{M_n}`$, the counting identity is $`\mathbb E z^{N_n}=H_n(z)+(1-z)r_n H_{n-1}(z)`$. For $`j\equiv n\pmod2`$, the two integers in brackets have parity opposite to and equal to $`n-1`$, respectively. Their Gaussian coefficients are $`2p`$ and $`2(1-p)`$. For the other parity the order reverses. Using the local limit for $`M_{n-1}`$ and the same bounds on the center and scale shifts gives, uniformly in $`j\in\mathbb Z`$,

```math
\frac{\sigma_n}{2r_n}\big[\Pr(N_n=j)-\Pr(M_n=j)\big]
=(2p-1)(-1)^{\,n-j}\phi(z_{n,j})+o(1).
```

This estimates the difference between two exact point probabilities to error $`o(r_n/\sigma_n)`$. For the Gaussian approximation to $`\Pr(N_n=j)`$ itself, the theorem gives uniform absolute error $`o(1/\sigma_n)`$. The two estimates have different error terms.

The oscillation can also be seen at frequency $`\pi`$. Since $`(-1)^{N_n-n}=(-1)^{U_\ell+U_r}`$, the marked low-frequency limits, $`r_n\to0`$, and $`|N_n-S_n|\le2`$ give, for each fixed real $`u`$,

```math
(-1)^n e^{-iu m_n/\sigma_n}
\mathbb E e^{i(\pi+u/\sigma_n)N_n}
\longrightarrow (1-2p)e^{-u^2/2}.
```

## 6. Reproducing the finite counts

The suffix recurrence agrees with direct enumeration of every allowed permutation for $`2\le n\le9`$. A second recurrence indexes permutations by the rank of their last entry. At length $`n\ge4`$, the rank-one column is obtained by appending a new minimum to length $`n-1`$, which adds one singleton. If the final rank is $`j\ge2`$, the last pair is $`(1,j)`$. Removing it preserves the first indicator and the singleton count. The old final entry must have rank at most $`j-2`$ in the standardized prefix, since the new right end must exceed the entry preceding the pair. Thus the rank-$`j`$ column is the sum of columns $`1,\ldots,j-2`$ at length $`n-2`$. Lengths two and three are initialized directly.

The two recurrences agree on every $`(S_n,U_\ell,U_r)`$ count for $`3\le n\le100`$ and on $`A_n,B_n`$ through $`n=241`$. They reproduce all four integer quotients. The rank calculation also checks the signed point-probability identity for every $`j`$ through $`n=200`$. At $`n=100`$ the opposite-parity count and the total count give

```math
\frac{81332322669546925219432557817870532267943419432146329807427056511779}
{135267370817160460583915419832638159870514330397977421746863267718333}
=0.60127081777528598974\ldots .
```

Rounded to twelve decimal places the probability is **0.601270817775**. In the table the last column is the maximum of the scaled absolute errors in the theorem, evaluated with the midpoint of the certified interval for $`p`$. Counts use integers throughout. The Gaussian comparison is numerical.

| $`n`$ | $`\Pr(U_\ell=1)`$ | $`\Pr(U_r=1)`$ | Opposite parity | Maximum scaled error |
| ---: | ---: | ---: | ---: | ---: |
| 50 | 0.64120349 | 0.18697848 | 0.58839946 | 0.14227071 |
| 99 | 0.64120349 | 0.14197964 | 0.60110745 | 0.09666839 |
| 100 | 0.64120349 | 0.14140115 | 0.60127082 | 0.09461149 |
| 199 | 0.64120349 | 0.10666547 | 0.61108042 | 0.06947922 |
| 200 | 0.64120349 | 0.10644483 | 0.61114273 | 0.07079273 |

From the directory containing this article, run the two checks with Python 3.8 or newer. Both use the standard library. [Suffix-deletion and enumeration script](checks/check_321_endpoint_law.py) · [Final-rank and local-probability script](checks/verify_321_parity_local.py)

```text
python -B checks/check_321_endpoint_law.py
python -B checks/verify_321_parity_local.py
```
