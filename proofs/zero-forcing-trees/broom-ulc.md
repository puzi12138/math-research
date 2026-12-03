# Ultra log-concavity for double brooms

**English** · [简体中文](broom-ulc.zh-CN.md)

Let $T_{a,b,q}$ consist of two distinct vertices joined by a path with $q\ge0$ internal vertices, with $a\ge2$ new leaves adjacent to the first endpoint and $b\ge2$ new leaves adjacent to the second. A blue vertex with exactly one white neighbor can force that neighbor blue. Let $z_k$ be the number of $k$-vertex initial blue sets that eventually color the whole tree. Initial sets may be disconnected. Put $n=a+b+q+2$.

**Theorem.** For every $1\le k<n$,

```math
\left(\frac{z_k}{\binom nk}\right)^2\ge
\frac{z_{k-1}}{\binom n{k-1}}\,
\frac{z_{k+1}}{\binom n{k+1}}.
```

The same coefficients were previously shown to be log-concave by a direct argument. The proof below strengthens that result to ultra log-concavity and uses an exact integer-polynomial certificate. [Double-broom counting formula and log-concavity](broom.md)

## 1. Compressing the endpoint leaves

At each endpoint, a successful initial set contains all but at most one of its leaves. There is at least one blue leaf at each endpoint, so either endpoint can immediately be forced blue if it is initially white. Its original color is therefore free and contributes a factor $1+x$. In each leaf cluster, factor out $x^{a-1}$ or $x^{b-1}$. The remaining options contribute $a+x$ and $b+x$ respectively, where the constant term records the choice of one white leaf. The $q$ internal vertices contribute $(1+x)^q$ before excluding failures.

For $q\ge1$, a configuration with at most one white leaf at each endpoint fails precisely when each endpoint has one white leaf, both the first and last internal vertices are white, and the internal blue vertices are pairwise nonadjacent. Indeed, a blue vertex at either end of the internal path, or an adjacent pair of internal blue vertices, can force along that path. When neither occurs, no blue vertex on the path or at an endpoint can start a force. The $k$ internal blue vertices of a failed configuration form a $k$-element nonadjacent subset of the $q-2$ internal positions away from the path ends. Its number is $\binom{q-k-1}{k}$, interpreted as zero whenever the selection is impossible.

Define $`E_k=[x^k](a+x)(b+x)(1+x)^q`$ for $0\le k\le q+2$, and define $f_k$ and $G_k$ by

**(1)**

$$
\begin{aligned}
E_k&=ab\binom qk+(a+b)\binom q{k-1}+\binom q{k-2},\\
f_k&=\frac{ab\binom{q-k-1}{k}}{E_k},\qquad
G_k=E_k(1-f_k).
\end{aligned}
$$

Here $E_k>0$ throughout its stated range. The binomial in the numerator is zero for impossible selections. Thus $G_k$ is the successful coefficient of the compressed model, and

**(2)**

$$
Z_T(x)=\sum_{k=0}^{n}z_kx^k
=x^{a+b-2}(1+x)^2\sum_{k=0}^{q+2}G_kx^k.
$$

When $q=0$, all choices with at most one white leaf at either endpoint succeed, and $Z_T=x^{a+b-2}(1+x)^2(a+x)(b+x)$. Its coefficient sequence is ultra log-concave by Newton's inequalities. Assume $q\ge1$ below.

## 2. Log-concavity of the correction

Put $h=\lfloor(q-1)/2\rfloor$. Then $f_0=1$, $f_k>0$ exactly for $0\le k\le h$, and $f_k=0$ for $k>h$. The positive terms strictly decrease. To see this, $\binom{q-k-1}{k}/\binom qk$ is the layer density of a downward-closed family of internal blue sets and is nonincreasing in $k$. Also

$$
\frac{E_k}{\binom qk}
=ab+(a+b)\frac{k}{q-k+1}
+\frac{k(k-1)}{(q-k+1)(q-k+2)}
$$

strictly increases on the positive support of $f$. Set $f_{h+1}=0$ and $g_j=f_j-f_{j+1}$ for $j\ge0$, extending $g_j=0$ beyond $h$. Thus $g_j>0$ exactly for $0\le j\le h$.

We establish $g_k^2\ge g_{k-1}g_{k+1}$ for $1\le k<h$. The boundary $k=h$ is automatic because $g_{h+1}=0$. If $h<2$, there are no interior triples to check. For the remaining indices write $s_j=f_{j+1}/f_j$ for $j=k-1,k,k+1$, with $s_h=0$. The desired inequality is equivalent to

**(3)**

$$
s_{k-1}(1-s_k)^2-(1-s_{k-1})s_k(1-s_{k+1})\ge0.
$$

Define

**(4)**

$$
\begin{aligned}
W_j&=ab(q-j+2)(q-j+1)+(a+b)j(q-j+2)+j(j-1),\\
N_j&=(q-2j-1)(q-2j-2)W_j,\\
D_j&=(q-j-1)(q-j+2)W_{j+1}.
\end{aligned}
$$

Factorial cancellation in (1) gives $s_j=N_j/D_j$. This also applies at $j=h$, where $N_h=0$, and every $D_j$ needed below is positive. Multiplying (3) by the positive quantity $D_{k-1}D_k^2D_{k+1}$ gives

**(5)**

$$
\begin{aligned}
\mathcal C={}&N_{k-1}(D_k-N_k)^2D_{k+1}\\
&-(D_{k-1}-N_{k-1})N_k(D_{k+1}-N_{k+1})D_k\ge0.
\end{aligned}
$$

The interior range is exactly $k\ge1$ and $q\ge2k+3$. Substitute

**(6)**

$$
k=K+1,\qquad q=2k+3+t,\qquad a=A+2,\qquad b=B+2,
\qquad K,t,A,B\in\mathbb Z_{\ge0}.
$$

The exact certificate expands $\mathcal C$ as a polynomial in $K,t,A,B$ over $\mathbb Z$. All its 3,325 nonzero coefficients are positive, with minimum 4. Consequently (5), and hence the log-concavity of $g$, holds for the entire parameter range.

Now let $H_0=0$ and $H_k=\sum_{j=0}^{k-1}g_j=1-f_k$ for $k\ge1$. This cumulative sequence is log-concave. Indeed, decreasing successive ratios of $g$ imply $g_{k+1}g_i\le g_kg_{i+1}$ for $0\le i<k$. Summing and using nonnegativity gives $g_{k+1}H_k\le g_kH_{k+1}$, which is exactly $H_{k+1}^2\ge H_kH_{k+2}$. The inequality at the initial and final zero terms follows directly.

## 3. Restoring the full normalization

The polynomial $(a+x)(b+x)(1+x)^q$ has degree $q+2$ and only real nonpositive zeros. Newton's inequalities imply that $E_k/\binom{q+2}{k}$ is log-concave. Its pointwise product with the nonnegative log-concave sequence $H_k=1-f_k$ is log-concave. Therefore $G_k/\binom{q+2}{k}$ is log-concave, with positive support $1,\ldots,q+2$.

Ultra log-concave sequences of orders $r$ and $s$ with no internal zeros remain ultra log-concave of order $r+s$ under convolution. This follows from the bivariate Lorentzian characterization and closure under products. [Brändén–Huh, Example 2.26 and Corollary 2.32](https://annals.math.princeton.edu/2020/192-3/p04)

In (2), $x^{a+b-2}$ has order $a+b-2$, the compressed factor has order $q+2$, and $(1+x)^2$ has order 2. Their orders sum to $n=a+b+q+2$. Applying convolution closure twice proves the displayed inequality with the full denominator $\binom nk$. $\square$

## Reproducing the certificate

The [certificate script](checks/verify_double_broom_ulc.py) requires Python 3 and SymPy. From this directory run

```text
python checks/verify_double_broom_ulc.py
```

It expands (5) after (6) using exact integer polynomials, asserts that all 3,325 nonzero coefficients are positive, and prints the smallest and largest coefficients, 4 and 427595833735584. It also checks the rational ratio formula and clearing of denominators at 256 parameter choices. These finite evaluations check the implementation; positivity of every coefficient in the symbolic expansion covers all nonnegative integer parameters.
