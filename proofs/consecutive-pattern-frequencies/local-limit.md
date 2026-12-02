# A span-two local limit theorem for singleton increasing runs

[简体中文](local-limit.zh-CN.md) · [Gaussian fluctuations](singleton-fluctuations.md) · [Exact counts](checks/check_singleton_local.py)

Choose uniformly a permutation of $`[n]=\{1,\ldots,n\}`$ in which no three consecutive entries have relative order $`123`$, $`132`$, or $`312`$. Let $`S_n`$ count its maximal consecutive increasing runs of length one. What is the probability of seeing exactly $`s`$ such runs?

Write $`\mu_n=\mathbb E S_n`$, $`v_n^2=\mathrm{Var}(S_n)`$, and $`\phi(z)=e^{-z^2/2}/\sqrt{2\pi}`$. The following explicit center and scale use natural logarithms and the nonnegative real solution of $`W(x)e^{W(x)}=x`$.

```math
m_n=\frac{n}{W(2n)},\qquad \sigma_n=\frac{\sqrt{2n}}{\log n}.
```

**Theorem.** Take $`(a_n,b_n)=(m_n,\sigma_n)`$ or $`(a_n,b_n)=(\mu_n,v_n)`$. As $`n`$ tends to infinity through all integers,

```math
\sup_{s\in n+2\mathbb Z}
\left|\frac{b_n}{2}\Pr(S_n=s)
-\phi\!\left(\frac{s-a_n}{b_n}\right)\right|\longrightarrow0.
```

Thus the error in each point probability is $`o(1/b_n)`$, uniformly over the parity lattice. On $`|s-a_n|\le A b_n`$ for any fixed $`A>0`$, the Gaussian density has a positive lower bound, so the relative error there also tends to zero uniformly.

Every increasing run has length one or two. If there are $`k`$ increasing pairs, then $`S_n=n-2k`$. Every $`0\le k\le\lfloor n/2\rfloor`$ occurs. Start with the unique allowed word of $`k`$ successive increasing pairs (the empty word for $`k=0`$), and append $`n-2k`$ successive new minima. Each appended entry forms a singleton, and any new triple ending in its smallest entry is allowed. The support is therefore $`[0,n]\cap(n+2\mathbb Z)`$, with maximal lattice span two for $`n\ge2`$. This accounts for the factor $`1/2`$ in the theorem. The total number of consecutive $`321`$ windows also depends on the endpoint runs. Its point probabilities would require information about those endpoints.

## 1. The deletion chain

Let $`A_v`$ count the allowed permutations of length $`v`$, with $`A_0=1`$. Delete the last singleton and the $`i`$ increasing pairs that follow it. The length decreases by $`d=2i+1`$. Each standardized prefix has $`\binom{v-i-1}{i}`$ extensions of this type. At even positive length the unique permutation made entirely of pairs gives one further branch. These are the branches of the singleton-count recurrence. [Recurrence and previous central limit theorem](singleton-fluctuations.md)

The deletion chain for a uniform permutation consequently takes an ordinary step of size $`d=2i+1\le v`$ with probability

```math
p_v(i)=\binom{v-i-1}{i}\frac{A_{v-d}}{A_v},\qquad i\ge0.
```

An ordinary step scores one. The extra branch at even $`v>0`$ has probability $`1/A_v`$, goes directly to zero, and scores zero. After an ordinary step the standardized prefix is uniform at its new length. The total score from $`n`$ thus has the distribution of $`S_n`$.

Set $`L=\log n`$, $`H=\lceil L^2\rceil`$, and $`q(v)=W(2v)/2`$. For a block starting at an integer $`3n/5\le x\le n`$, its threshold is $`m=x-H`$. We use two estimates on the original transition probabilities. To see their constants are uniform in the position of the block, put

```math
B(q)=-\frac{q(2q^2+5q+4)}{2(1+2q)^2},\qquad
f_v=\exp\!\left(\sum_{h=1}^v\left[q(h)+\frac{B(q(h))}{h}\right]\right),
\qquad G_v=\frac{A_v}{f_v}.
```

Here $`f_0=1`$. The positive bounds $`0<c_0\le G_v\le C_0`$ hold for all $`v`$ by the normalized recurrence at zero tilt. [Gaussian fluctuations, Sections 1 and 2](singleton-fluctuations.md)

**Short steps.** Write $`\rho_q(i)=e^{-q}q^i/i!`$. Fix $`K>0`$. For $`m<v\le x`$ and $`d=2i+1\le KL`$,

```math
p_v(i)=\frac{G_{v-d}}{G_v}\,\rho_{q(m)}(i)
       \exp\!\bigl(O_K(L^2/n)\bigr).
```

Indeed, after taking out the ratio of the two $`G`$'s, the main term is $`v^i e^{-d q(v)}/i!=\rho_{q(v)}(i)`$ because $`v e^{-2q(v)}=q(v)`$. Replacing the numerator factors of the binomial coefficient by $`v`$ costs $`O((i+1)^2/n)`$ in the logarithm. Replacing the last $`d`$ values of $`q(h)`$ by $`q(v)`$ costs $`O(d^2/n)`$, since $`q'(v)=q(v)/(v(1+2q(v)))\le1/(2v)`$. The $`B`$ terms contribute $`O(dL/n)`$. Finally $`|q(v)-q(m)|=O(H/n)`$ and $`q(m)\sim L/2`$ uniformly. Replacing the Poisson mean by $`q(m)`$ costs $`O((1+i/q(m))H/n)`$ in the logarithm. Along a path of $`O(L)`$ short steps from $`x`$ to $`y`$, the ratios telescope to $`G_y/G_x`$, and the accumulated logarithmic error is $`O_K(L^3/n)`$.

**Long steps.** For $`n/2\le v\le n`$, the combined probability of an ordinary decrement greater than $`H`$ or the even terminal branch is at most $`e^{-b L^2}`$ for some constant $`b>0`$. To check the ordinary tail, omit the $`B`$ correction temporarily. The derivative bound just used and $`v(v-1)\cdots(v-d+1)\ge(v/e)^d`$ give

```math
\binom{v-i-1}{i}\exp\!\left(-\sum_{h=v-d+1}^{v}q(h)\right)
\le e^{1/2-q(v)}\frac{(e q(v))^i}{i!}.
```

Restoring the correction costs at most $`\exp(O(L^2))`$, since $`|B(q)|=O(1+q)`$. The ratio of the $`G`$'s is bounded. For $`i>(H-1)/2`$ and $`q(v)\le L`$, the sum of the factorial tail has logarithm at most $`-c L^2\log L`$ by $`i!\ge(i/e)^i`$. This absorbs the correction. The even terminal branch has probability $`1/A_v=\exp(-\Omega(n\log n))`$, because $`G_v\ge c_0`$ and $`\log f_v=\Omega(v\log v)`$.

## 2. Two step counts at the same first crossing

From $`x`$, stop at the first length at or below $`m=x-H`$. Discard a path if it takes an ordinary step larger than $`H`$ or the even terminal branch before or at that crossing. Let $`P_x(y,j)`$ be the probability of a retained path that ends at $`y`$ after $`j`$ steps. Each retained step scores one.

**Lemma.** There is an absolute $`c>0`$ such that for every integer $`0\le r\le L/8`$ and $`y=m-r`$, one can choose an integer $`\ell`$ with

```math
P_x(y,\ell)\ge c/L,\qquad P_x(y,\ell+2)\ge c/L.
```

**Proof.** Put $`D=x-y=H+r`$, $`q=q(m)`$, and $`a=1+2q`$. Take $`\ell`$ nearest to $`D/a`$ among integers of the same parity as $`D`$. For either $`j=\ell`$ or $`j=\ell+2`$, we have $`j\asymp L`$ and $`|D-ja|\le3a=O(L)`$.

First give the decrements the independent law $`1+2I`$, with $`I`$ Poisson of mean $`q`$. Restrict the last decrement $`d=1+2I_j`$ to $`|I_j-q|\le2\sqrt q`$. This event has probability at least $`3/4`$ by Chebyshev's inequality. All its decrements exceed $`r`$ for large $`n`$. For any such $`d`$, the first $`j-1`$ decrements sum to $`D-d`$ exactly when a Poisson variable of mean $`\lambda=(j-1)q\asymp L^2`$ takes the value

```math
k=\frac{D-d-(j-1)}2,\qquad 2(k-\lambda)=D-ja-(d-a).
```

The parity choice makes $`k`$ an integer, and $`|k-\lambda|=O(L)=O(\sqrt\lambda)`$. Stirling's formula gives point mass at least $`c_1/L`$, uniformly in $`d`$. Averaging over the allowed last decrements retains at least $`c_2/L`$. The penultimate state is $`y+d>m`$. Since every decrement is positive, this path first reaches the threshold or passes below it on its last step.

For a sufficiently large fixed $`K`$, the probability that any of the $`j`$ independent decrements exceeds $`KL`$ is $`o(1/L)`$. This follows by a union bound and $`\mathbb E e^I=\exp((e-1)q)`$. On each remaining path $`KL\le H`$ for large $`n`$, and the short-step estimate compares its probability in the true chain with its independent probability by a factor at least $`(c_0/C_0)\exp(-O_K(L^3/n))`$. Summing separately for the two step counts proves the lemma. ∎

## 3. A bound on the whole fundamental frequency interval

Write $`\chi_n(\theta)=\mathbb E e^{i\theta S_n}`$ and define the complex transition weights of one retained block by

```math
Q_\theta(x,y)=\sum_j P_x(y,j)e^{ij\theta}.
```

At each of the $`\lfloor L/8\rfloor+1`$ landing states in the lemma, take mass $`c/L`$ from each of the two step counts. Their contributions have combined modulus $`(2c/L)|\cos\theta|`$. Apply the triangle inequality to the rest at this state and sum over $`y`$. The total retained mass is at most one, so for some absolute $`c_3,c_4>0`$,

```math
\sum_y|Q_\theta(x,y)|
\le1-c_3(1-|\cos\theta|)
\le1-c_4\sin^2\theta.
```

The two contributions were combined at the same state. They therefore have the same continuation, including when the next block's threshold depends on $`y`$.

Start at $`n`$ and take $`J=\lfloor n/(5H)\rfloor`$ successive blocks, setting the threshold $`H`$ below each new starting point. A retained block decreases the length by between $`H`$ and $`2H`$. Hence every starting point on a retained path is at least $`n-2HJ\ge3n/5`$, and each state before its next step is at least $`n/2`$ for large $`n`$. Apply the last inequality $`J`$ times, followed by the characteristic function of the remaining chain, whose modulus is at most one. The contribution of retained paths has modulus at most $`(1-c_4\sin^2\theta)^J`$. Up to the first discarded step or completion of the blocks, the chain visits at most $`n`$ positive states. Summing the conditional probabilities of a discarded step bounds its total probability by $`n e^{-bL^2}`$. Consequently

```math
|\chi_n(\theta)|
\le \exp\!\left(-c_5\,\frac{n}{L^2}\sin^2\theta\right)+n e^{-bL^2},
\qquad |\theta|\le\pi/2 .
```

This controls frequencies tending to zero as well as frequencies bounded away from zero within the interval. The parity identity $`\chi_n(\theta+\pi)=(-1)^n\chi_n(\theta)`$ accounts for the other peak of the modulus at $`\pi`$.

## 4. Fourier inversion

For either choice of $`(a_n,b_n)`$ in the theorem, the central limit theorem gives pointwise convergence $`\psi_n(u)=e^{-iua_n/b_n}\chi_n(u/b_n)\to e^{-u^2/2}`$. It also gives $`b_n^2\sim2n/L^2`$. For $`s\in n+2\mathbb Z`$ put $`z=(s-a_n)/b_n`$. Inversion on the span-two lattice reads

```math
\frac{b_n}{2}\Pr(S_n=s)=\frac1{2\pi}
\int_{-\pi b_n/2}^{\pi b_n/2}e^{-iuz}\psi_n(u)\,du .
```

In this range $`|\sin(u/b_n)|\ge2|u|/(\pi b_n)`$. The exponential term in the characteristic function bound is thus at most $`e^{-c_6u^2}`$, and the integral of the additive term is $`O(b_n n e^{-bL^2})=o(1)`$. On each fixed compact interval, bounded convergence applies. Outside it the two Gaussian tails and the integrated additive term control the error. Extending $`\psi_n`$ by zero outside the integration interval gives convergence to $`e^{-u^2/2}`$ in $`L^1(\mathbb R)`$. Subtraction of the Gaussian inversion formula bounds the error uniformly in $`z`$, proving the theorem. ∎

## 5. Exact counts at finite lengths

The suffix recurrence and a second recurrence indexed by the last two ranks give identical integer counts for every $`s`$ and $`2\le n\le30`$. The table reports the supremum in the theorem, rounded to eight decimal places. The calculation includes the nearest lattice point beyond each end of the support. Both centers lie inside the support interval at these lengths, so the Gaussian decreases at every more distant lattice point. [Python calculation](checks/check_singleton_local.py)

| $`n`$ | $`m_n,\sigma_n`$ | $`\mu_n,v_n`$ |
| ---: | ---: | ---: |
| 30 | 0.05407038 | 0.02532221 |
| 50 | 0.02853895 | 0.01889585 |
| 99 | 0.01541532 | 0.01761641 |
| 100 | 0.01392201 | 0.01576221 |
| 199 | 0.01732585 | 0.01308499 |
| 200 | 0.01633357 | 0.01334707 |
| 299 | 0.02035880 | 0.01142246 |
| 300 | 0.02131350 | 0.01070626 |
