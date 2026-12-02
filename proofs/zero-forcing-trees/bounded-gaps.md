# Unimodality on long caterpillar spines with bounded gaps

**English** · [简体中文](bounded-gaps.zh-CN.md) · [Exact checks](checks/check_bounded_gaps.py)

A blue vertex with a unique white neighbor may force that neighbor blue. Let $`z_j`$ count the initial blue sets of size $`j`$ that can color every vertex blue. The initial set may be disconnected. On a spine, take $`m`$ vertices $`u_1,\ldots,u_m`$ in order and attach $`a_i\ge2`$ leaves to $`u_i`$. Between $`u_i`$ and $`u_{i+1}`$ insert $`q_i`$ vertices of degree two, with no attached leaves. The spine starts at $`u_1`$ and ends at $`u_m`$. Let $`n`$ be the total number of vertices.

**Theorem.** For every fixed integer $`D\ge0`$ there is an integer $`m_0(D)`$ such that, whenever $`m\ge m_0(D)`$ and $`0\le q_i\le D`$ for every $`i`$, the sequence $`(z_j)_{j=0}^n`$ is weakly unimodal. On its positive support it strictly increases up to its maximum and strictly decreases thereafter, with either one maximizer or two adjacent maximizers. The threshold is uniform in the order of the gaps and in all the leaf counts. Gaps of length zero are allowed in any proportion. The proof gives existence of $`m_0(D)`$.

Write $`Q(y)=\sum_k c_k y^k`$ for the successful colorings counted by their number of white vertices, so $`z_j=c_{n-j}`$. Put $`M=\sum_{i<m}q_i`$, let $`p`$ count the positive gaps, and put $`d=2m+M-p`$. We shall show that the positive white support is all of $`\{0,\ldots,d\}`$, and that the following central coefficients are strictly log-concave.

```math
c_k^2>c_{k-1}c_{k+1}
\qquad\left(\frac{13m}{12}\le k\le d-\frac m4,\quad k\in\mathbb Z\right).
```

## Coloring one gap and joining its endpoints

A positive gap is open if both its end vertices are white and it contains no adjacent blue vertices. For $`q=1`$ the two ends coincide. A zero gap is always closed. Write $`P_q,H_q,R_q`$ for the white-count polynomials of all, open and closed colorings of a gap. The blue vertices of an open coloring occupy distinct spaces between successive white vertices. Thus, with out-of-range binomial coefficients equal to zero,

```math
P_q(y)=(1+y)^q,\qquad H_0(y)=0,\qquad
H_q(y)=\sum_{j=1}^q\binom{j-1}{q-j}y^j\quad(q\ge1),\qquad R_q=P_q-H_q.
```

A successful coloring has at most one white leaf at each $`u_i`$. Each of these vertices can then be forced blue at once by a blue leaf, so its initial color is free. Mark $`u_i`$ if its cluster contains a white leaf. A fort is a nonempty vertex set for which no outside vertex has exactly one neighbor inside. A blue set succeeds exactly when its white complement contains no fort. The open-component criterion says that a coloring with at most one white leaf per cluster succeeds exactly when each component of the path of open edges contains at most one mark. Indeed, a white fort meeting a gap must reach both its ends and cannot pass a pair of adjacent blue vertices. Each end of a connected chain of gaps met by the fort needs a white leaf. Conversely, two marks in a single open component give a fort consisting of their marked leaves and all white gap vertices between them. The argument applies to every gap length. [Open-component criterion](caterpillar.md)

Let $`O`$ range over subsets of the positive gaps and let $`C`$ range over the components, including isolated vertices, of the path on $`u_1,\ldots,u_m`$ with edge set $`O`$. Write $`a(C)=\sum_{u_i\in C}a_i`$. Choosing either no white leaf or one white leaf in each component gives

```math
Q=\sum_O Q_O,\qquad
Q_O(y)=(1+y)^m\prod_{i\in O}H_{q_i}(y)\prod_{i\notin O}R_{q_i}(y)
            \prod_C(1+a(C)y).
```

## Tail monotonicity from the layers

Each $`Q_O`$ has log-concave coefficients with interval support. For a closed gap, $`[y^j]R_q/\binom qj`$ is log-concave by the path calculation in the double-broom proof, hence its unnormalized coefficients are log-concave as well. On reversing an open gap to count blue vertices we get the independence polynomial of a path on $`q-2`$ vertices, with constant polynomial $`1`$ for $`q=1,2`$. For a path on $`L\ge1`$ vertices, the recurrence $`J_L=J_{L-1}+xJ_{L-2}`$ with $`J_0=1,J_1=1+x`$ gives the distinct roots $`-1/[4\cos^2(j\pi/(L+2))]`$ for $`1\le j\le\lfloor(L+1)/2\rfloor`$. This follows by solving the recurrence with characteristic roots $`(1\pm\sqrt{1+4x})/2`$. Newton’s inequalities, coefficient reversal and multiplication by a monomial give log-concavity of $`H_q`$. Nonnegative log-concave sequences with interval support are closed under convolution. [Closed-gap calculation](broom.md)

For $`q>0`$, the degrees of $`H_q,R_q`$ are $`q,q-1`$. One blue endpoint closes a gap. The number of open components is $`m-|O|`$, so every stratum has the same degree $`d`$. In the stratum $`O=\varnothing`$, fixing a blue endpoint in each positive gap realizes every white count from $`0`$ to $`q-1`$ there. Together with the linear factors, this stratum is positive at all degrees $`0,\ldots,d`$. In particular $`d\ge2m`$.

At $`y=1`$, normalize $`Q_O`$ to a distribution with white count $`K`$. Its factors are independent. The free spine vertices contribute mean $`m/2`$, each open gap at least one white vertex, and each component a white leaf with probability $`a(C)/(1+a(C))\ge2/3`$. The free vertices alone give an expected deficit $`m/2`$ from the top degree. Each gap variable ranges over at most $`D`$ units. Hence

```math
\frac{7m}{6}\le \frac m2+|O|+\frac23(m-|O|)
 \le {\mathbb E}_O K\le d-\frac m2,\qquad
\operatorname{Var}_O K\le\frac{(D^2+2)m}{4}.
```

Every mode of a unimodal integer distribution lies within $`6\sigma+1`$ of its mean, where $`\sigma`$ is its standard deviation. For $`\sigma>0`$, the integers within $`2\sigma`$ of the mean carry at least $`3/4`$ of the mass. If a mode were farther away, shifting this interval toward the mode by its number of lattice points would produce a disjoint interval carrying at least the same mass. The case $`\sigma=0`$ is immediate. Put $`\ell=\lceil13m/12\rceil`$ and $`u=\lfloor d-m/4\rfloor`$. For large $`m`$ all layer modes are more than two lattice steps inside these endpoints, since their mean margins grow linearly and their standard deviations are $`O_D(\sqrt m)`$. Thus all layers are nondecreasing on the left and nonincreasing on the right, including the joins with the central interval. The positive log-concave layer $`O=\varnothing`$ is strictly increasing before its first mode and strictly decreasing after its last, so the corresponding tails of the sum are strict within the support.

## A common interval of tilts

Tilt by $`t>0`$, so that $`\Pr_t(K=k)=c_kt^k/Q(t)`$, with mean $`\mu(t)`$. At small $`t`$, condition on exactly which hubs have a marked leaf. For every gap vertex, deleting that vertex from an admissible initial white set containing it preserves admissibility and the prescribed marks. Thus the tilted probability that it is white is at most $`t/(1+t)`$. The same holds for each free spine vertex. The marked leaves contribute at most $`m`$. At large $`t`$ use the open-edge strata. For a nonzero $`H_q`$ or $`R_q`$ of degree $`r`$, the leading coefficient is at least one and the sum of the coefficients is at most $`2^D`$, giving $`r-tF'(t)/F(t)\le D2^D/t`$ for $`t\ge1`$. Each free vertex and each component contribute mean deficits at most $`1/t`$ and $`1/(2t)`$, respectively. Averaging the respective conditional bounds gives

```math
\mu(t)\le m+(m+M)\frac{t}{1+t}\quad(t>0),\qquad
\mu(t)\ge d-\frac{(D2^D+3/2)m}{t}\quad(t\ge1).
```

As $`M\le Dm`$, the values $`t_-=1/[24(1+D)]`$ and $`t_+=8(D2^D+2)`$ put $`\mu(t_-)`$ below $`13m/12`$ and $`\mu(t_+)`$ above $`d-m/4`$. By continuity every central integer is attained as a mean with $`t`$ in the compact interval $`I=[t_-,t_+]`$.

## Analytic control of the transfer

Omit the free hub colors. Through $`u_i`$, let $`A_i,B_i`$ count configurations with zero and one marks in the last open component, respectively. Writing $`P,H,R`$ for the three polynomials of gap $`i`$, the component rule gives $`A_1=1`$, $`B_1=a_1y`$ and

```math
A_{i+1}=PA_i+RB_i,\qquad
B_{i+1}=a_{i+1}yA_{i+1}+HB_i,\qquad Q=(1+y)^m(A_m+B_m).
```

Set $`b_i=1/a_i`$, $`x_i=B_i/(a_i A_i)`$. Division gives the ratio recursion and multiplication gives the full polynomial.

```math
\begin{aligned}
x_1&=y,&
x_{i+1}&=y+\frac{b_{i+1}H_{q_i}(y)x_i}{b_iP_{q_i}(y)+R_{q_i}(y)x_i},\\
Q(y)&=\left(\prod_i a_i\right)(1+y)^m(b_m+x_m)
       \prod_{i<m}\bigl(b_iP_{q_i}(y)+R_{q_i}(y)x_i\bigr).
\end{aligned}
```

For real $`y=t\in I`$, all ratios are in $`[\alpha,B]`$, with $`\alpha=t_-`$ and $`B=t_++\tfrac12\max_{t\in I,\,0\le q\le D}H_q(t)/R_q(t)`$. In logarithmic coordinates $`s=\log x`$, write the update as $`F=\log(y+w)`$, where $`w`$ is the fraction in the recursion. On this compact real domain

```math
0\le\partial_s F
 =\frac{w}{y+w}\frac{b_iP_q(y)}{b_iP_q(y)+R_q(y)e^s}
 \le 1-\frac{\alpha}{B}<1.
```

Allowing $`b_i,b_{i+1}\in[0,1/2]`$ keeps the domain compact even for arbitrarily large clusters. The positive real lower bound on $`R_q(t)e^s`$ separates the denominators from zero. The finitely many gap types admit analytic logarithms on one fixed complex neighborhood of the real $`s`$ interval with $`y=te^z`$ near $`t`$. Take that neighborhood convex and small enough that $`|\partial_s F|\le\rho<1`$, $`|\partial_z F|\le C`$. Comparing first in $`s`$ and then in $`z`$ along line segments, starting from $`s_1(z)=\log t+z`$, gives $`|s_i(z)-s_i(0)|\le(1+C/(1-\rho))|z|`$ by induction. Choose the radius in $`z`$ to keep this displacement within the neighborhood. Shrinking it once more keeps every nonconstant factor of the product for $`Q`$ in a compact subset of the open right half-plane. Thus $`\log Q(te^z)-\sum_i\log a_i`$ is a sum of $`O(m)`$ uniformly bounded analytic functions. Cauchy’s estimates bound each derivative of orders one through four by $`O_D(m)`$ on a smaller fixed disk.

The second derivative at $`z=0`$ is the variance $`v_t`$ of the tilted count. The factor $`(1+y)^m`$ contributes an independent binomial variable with success probability $`t/(1+t)`$, because the remaining factor has nonnegative coefficients. Consequently $`c_Dm\le v_t\le C_Dm`$. The same binomial factor gives the bound below for the centered characteristic function $`\phi(\theta)=\mathbb E_t e^{i\theta(K-\mu(t))}`$ on its full period. Indeed $`|1-p_0+p_0e^{i\theta}|^2=1-4p_0(1-p_0)\sin^2(\theta/2)`$ for $`p_0=t/(1+t)`$.

```math
|\phi(\theta)|\le \exp(-c_Dm\theta^2)\qquad (|\theta|\le\pi).
```

## Fourier inversion at each central coefficient

Choose $`t\in I`$ with $`\mu(t)=k\in\mathbb Z`$. Put $`v=v_t`$ and $`\pi_j=\Pr_t(K=k+j)`$. On a fixed neighborhood of zero the analytic estimate and the reality of the cumulants give

```math
\operatorname{Re}\log\phi=-v\theta^2/2+O_D(m\theta^4),\qquad
\operatorname{Im}\log\phi=O_D(m|\theta|^3).
```

Using the real exponential mean-value bound and $`|1-\cos x|\le x^2/2`$ gives the following pointwise errors. Outside that neighborhood, both the characteristic function and the Gaussian have exponentially small integrals.

```math
\begin{aligned}
|\operatorname{Re}\phi(\theta)-e^{-v\theta^2/2}|
 &\le C e^{-cm\theta^2}(m\theta^4+m^2\theta^6),\\
|\operatorname{Im}\phi(\theta)|&\le C e^{-cm\theta^2}m|\theta|^3 .
\end{aligned}
```

Invert with the multipliers $`1`$, $`2-2\cos\theta`$, and $`2\sin\theta`$ (for the last one use the imaginary part). With $`g=(2\pi v)^{-1/2}`$ this gives

```math
\begin{aligned}
\pi_0 &= g+O_D(m^{-3/2}),\\
S=2\pi_0-\pi_{-1}-\pi_1 &=g/v+O_D(m^{-5/2}),\\
T=\pi_1-\pi_{-1}&=O_D(m^{-3/2}).
\end{aligned}
```

For the second line, the leading integral of $`\theta^2 e^{-v\theta^2/2}`$ with normalization $`1/(2\pi)`$ is $`g/v`$. Replacing $`\theta^2`$ by $`2-2\cos\theta`$ costs $`O(m^{-5/2})`$. Multiplying the two real-part errors by $`\theta^2`$ costs $`O(m\cdot m^{-7/2}+m^2\cdot m^{-9/2})`$. The imaginary-part integral with $`|\sin\theta|\le|\theta|`$ costs $`O(m\cdot m^{-5/2})`$. These estimates are uniform on $`I`$. The neighboring tilt factors cancel in the ratio, giving

```math
1-\frac{c_{k-1}c_{k+1}}{c_k^2}
 =1-\frac{\pi_{-1}\pi_1}{\pi_0^2}
 =\frac{S}{\pi_0}+\frac{T^2-S^2}{4\pi_0^2}
 =\frac1v+O_D(m^{-2}).
```

Since $`v\le C_Dm`$, this quantity is positive for all large $`m`$. The adjacent coefficient ratios decrease strictly across the central interval. They start above one at the left join and finish below one at the right join. At most one ratio equals one, and in that case it joins two adjacent maxima. Reversing the positive white coefficients yields the asserted shape of the ordinary blue-set counts.

## Finite checks

The accompanying Python program enumerates all gap colorings and open-edge sets for $`1\le m\le4`$, $`q_i\in\{0,1,2,3,4\}`$ and $`a_i\in\{2,3\}`$. It checks the common degree, log-concavity, mean and variance bounds of every layer and compares their sum with the independent fort recurrence. Run `python checks/check_bounded_gaps.py` from the topic directory. The program checks 2,222 ordered models and 12,350 strata, then applies direct forcing to all 148,496 initial sets of four trees. [Reproduction script](checks/check_bounded_gaps.py) · [Caterpillar recurrence](caterpillar.md)
