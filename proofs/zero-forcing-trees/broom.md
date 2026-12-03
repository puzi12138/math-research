# Zero forcing on double brooms

**English** · [简体中文](broom.zh-CN.md)

In a graph, start with some vertices blue and the others white. A blue vertex with exactly one white neighbor may force that neighbor to become blue. A set is a zero forcing set if repeated forces turn every vertex blue. Initial sets need not induce a connected graph.

Write $z_k(T)$ for the number of $k$-vertex zero forcing sets of a finite tree $T$ and let $Z_T(x)=\sum_k z_k(T)x^k$. Newton and Brimkov asked whether this coefficient sequence is unimodal for every tree, after exhibiting graphs for which it is not. The theorem below establishes the tree question for double brooms of arbitrary length. [Newton and Brimkov, Section 3](https://arxiv.org/html/2611.11352v1#S3)

**Theorem.** Let $T=T_{a,b,q}$ consist of two distinct vertices joined by a path with $q\ge0$ internal vertices, with $a\ge2$ additional leaves attached to the first endpoint and $b\ge2$ additional leaves attached to the second. Write $n=a+b+q+2$ and

$$
Q_T(y)=y^n Z_T(1/y),\qquad
H_0(y)=0,\qquad
H_q(y)=\sum_{j=1}^{q}\binom{j-1}{q-j}y^j\quad(q\ge1),
$$

where binomial coefficients outside their usual range are zero. Then

**(1)**

$$
Q_T(y)=(1+y)^2\left[(1+ay)(1+by)(1+y)^q-ab y^2H_q(y)\right].
$$

The sequences of coefficients of $Q_T$ and $Z_T$ are log-concave and weakly unimodal. The first proof below establishes unimodality directly, and the final section proves log-concavity.

## Counting the successful initial sets

The coefficient of $y^j$ in $Q_T$ counts successful choices of $j$ initially white vertices. At either endpoint, two white attached leaves cannot both be forced, since their only neighbor cannot force either while both remain white. Thus each endpoint has at most one white attached leaf. Under this condition each endpoint is or can immediately become blue, using one of its blue attached leaves. For the purpose of deciding success, force both endpoints blue whenever necessary.

If one endpoint has no white attached leaf, start there and move along the connecting path. At a blue vertex whose predecessor on the path is blue, a white successor is its only white neighbor. An already blue successor can continue the process. Once both endpoints and the path are blue, any remaining white endpoint leaf can be forced. For $q=0$ the endpoints are adjacent and every choice with at most one white leaf at each endpoint succeeds.

Now suppose $q\ge1$ and each endpoint has one white attached leaf. A blue first or last internal vertex can force inward, with the corresponding endpoint already blue. Similarly, two adjacent blue internal vertices can force outward in both directions. Either condition colors the entire internal path, after which the endpoints force the white leaves.

In every other case the first and last internal vertices are white and no two internal blue vertices are adjacent. The endpoint vertices each have two white neighbors, their leaf and their adjacent internal vertex. Every internal blue vertex has two white neighbors. All blue leaves have blue neighbors. The process is therefore stuck, so these are exactly the unsuccessful choices.

If such a choice has $j$ white internal vertices, it has $q-j$ blue internal vertices. The first and last internal positions are white, and the blue positions lie singly in distinct gaps between consecutive white positions. The number of choices is $\binom{j-1}{q-j}$, giving $H_q(y)$. Each endpoint has either no white leaf or one of $a$ or $b$ choices of white leaf. The two endpoint colors are free, contributing $(1+y)^2$. Starting with all allowed leaf and internal choices and subtracting the failed choices gives (1).

## Unimodality

For $q=0$, (1) is a product of nonnegative linear factors, so its coefficient sequence is unimodal. Suppose $q\ge1$ and set $m=\lfloor q/2\rfloor$ and $R_q(y)=(1+y)^q-H_q(y)$. Let $r_j=[y^j]R_q(y)$, with $r_j=0$ outside $0\le j\le q$.

The first nonzero term of $H_q$ has degree $m+1$. Consequently, through degree $m+2$ inclusive, the coefficients of the bracket in (1) agree with those of $(1+ay)(1+by)(1+y)^q$. This latter polynomial is a product of nonnegative linear factors, so its coefficient sequence is log-concave and unimodal. Its truncation through degree $m+2$ is therefore unimodal.

The white internal sets counted by $R_q$ form a downward-closed family. Indeed, changing white internal vertices to blue preserves a blue endpoint or adjacent blue pair when one exists. Counting incidences between its $j$-element and $(j+1)$-element sets gives

$$
(j+1)r_{j+1}\le(q-j)r_j.
$$

Thus $r_{j+1}\le r_j$ for every $j\ge m$. The coefficient of degree $j$ in the bracket in (1) is

```math
\binom qj+(a+b)\binom q{j-1}+ab\,r_{j-2}.
```

Each of these three terms is nonincreasing as $j$ increases from $m+2$. The bracket's unimodal prefix and nonincreasing tail meet at that degree, so its whole coefficient sequence is unimodal.

Multiplication by $1+y$ preserves nonnegative unimodal sequences. If the original sequence is $c_j$ with a peak at $h$, then for the product coefficients $b_j=c_j+c_{j-1}$ one has $b_{j+1}-b_j=c_{j+1}-c_{j-1}$. This difference is nonnegative for $j<h$ and nonpositive for $j>h$. Applying this twice proves unimodality of $Q_T$. Reversing a finite sequence preserves unimodality, so $Z_T$ is unimodal as well. $\square$

For example, $(a,b,q)=(2,3,2)$ gives

$$
Q_T(y)=1+9y+32y^2+58y^3+51y^4+17y^5.
$$

## A stronger log-concavity result

The coefficient sequences above are in fact log-concave.

We first show that $r_j/\binom qj$ is log-concave for $q\ge1$. Reveal the $q$ internal vertices in a uniformly random order and turn them blue one by one. A set is successful for the internal path exactly when it contains an endpoint or a pair of adjacent vertices. Let $f_k$ be the probability that the first $k$ revealed vertices do not form a successful set. They must be $k$ nonadjacent vertices among the $q-2$ nonendpoint positions, and hence

$$
f_0=1,\qquad
f_k=\frac{\binom{q-k-1}{k}}{\binom qk}\quad(k\ge1),
$$

with infeasible choices counted as zero. Put $g_k=f_{k-1}-f_k$ for $k\ge1$. For $q\ge3$ its positive support is $1\le k\le\lfloor(q+1)/2\rfloor$, and simplification gives

$$
g_k=\frac{k(2q-3k+1)(q-k-1)!(q-k)!}{q!(q-2k+1)!}.
$$

On adjacent positive terms,

$$
\frac{g_{k+1}}{g_k}=
\frac{k+1}{k}\cdot\frac{2q-3k-2}{2q-3k+1}
\cdot\frac{q-2k+1}{q-k}\cdot\frac{q-2k}{q-k-1}.
$$

Each factor is nonnegative and nonincreasing on this range. Thus $g$ is log-concave. Its partial sums $p_k=\sum_{h\le k}g_h=1-f_k$ are also log-concave. Indeed, $g_{k+1}g_h\le g_kg_{h+1}$ for $1\le h<k$, and summation gives $g_{k+1}p_{k-1}\le g_kp_k$, which is equivalent to $p_{k+1}p_{k-1}\le p_k^2$. Beyond the positive support, $p_k=1$. The cases $q=1,2$ follow directly. Since $p_k=r_{q-k}/\binom qk$, reversal proves the assertion. In particular $R_q$ itself has nonnegative log-concave coefficients with no internal zeros.

Write $b_j=\binom qj$, extended by zero, and put $P=(1+y)^q$, $B=yP$ and $C=y^2R_q$. The bracket in (1) is $F=P+(a+b)B+abC$. We use two inequalities. For all applicable indices,

**(2)**

$$
b_j r_{j+1}\le b_{j+1}r_j,\qquad
b_{j+2}r_{j-1}\le b_{j+1}r_j.
$$

The first follows by double-counting inclusions in the downward-closed family of successful white sets. For the second, put $t=q-j$. Every successful $(t+1)$-element blue set contains a successful subset of size at most two, so at least $t-1$ of its $t$-element subsets are successful. Each successful $t$-set has at most $q-t$ supersets of size $t+1$. Hence $(t-1)r_{j-1}\le(q-t)r_j$. For $t\ge2$ this implies the displayed inequality because $b_{j+2}/b_{j+1}=(t-1)/(q-t+2)$. The cases $t=0,1$ and out-of-range indices hold directly.

For coefficient sequences $u,v$ define

$$
L_k(u)=u_k^2-u_{k-1}u_{k+1},\qquad
L_k(u,v)=2u_kv_k-u_{k-1}v_{k+1}-u_{k+1}v_{k-1}.
$$

Log-concavity gives $L_k(P),L_k(B),L_k(C)\ge0$. The decreasing ratios of binomial coefficients give $L_k(P,B)\ge0$. The inequalities in (2) at $j=k-2$ give $L_k(B,C)\ge0$.

It remains to check $L_k(P,C)+2L_k(B)\ge0$. For $2\le k\le q$, (2) yields

$$
L_k(P,C)\ge r_{k-2}D,\qquad
D=2b_k-\frac{b_{k-1}^2}{b_{k-2}}-\frac{b_{k+1}b_{k-1}}{b_k}.
$$

If $D\ge0$ there is nothing to prove. If $D<0$, use $r_{k-2}\le b_{k-2}$ to bound the sum below by

$$
b_{k-1}^2-\frac{b_{k+1}b_{k-1}b_{k-2}}{b_k}\ge0,
$$

again by the decreasing binomial ratios. At $k=1$ the sum is $2-r_0\ge1$. At $k=q+1$, $r_q=0$, and the remaining boundary indices are immediate.

Expand $L_k(F)$ and combine the $abL_k(P,C)$ term with $2abL_k(B)$ from $(a+b)^2L_k(B)$. All remaining terms are nonnegative:

$$
L_k(P)+(a+b)L_k(P,B)+(a^2+b^2)L_k(B)
+ab(a+b)L_k(B,C)+(ab)^2L_k(C).
$$

Thus $F$ is log-concave. Its coefficients have no internal zeros since $F$ counts a downward-closed family of feasible white sets. Multiplication by $(1+y)^2$ preserves nonnegative log-concave sequences with no internal zeros, and reversal does likewise. This proves log-concavity for double brooms. The case $q=0$ follows directly from the product of linear factors in (1).
