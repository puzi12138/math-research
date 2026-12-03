# Unimodality under simultaneous edge subdivisions

[Research summary](README.md) · **English** · [简体中文](multiple-subdivisions.zh-CN.md)

In a finite graph, a blue vertex with exactly one white neighbor may force that neighbor blue. A zero forcing set is an initial blue set from which all vertices can be made blue. Let $z_k(G)$ count the zero forcing sets of size $k$, including disconnected initial sets. The ordinary zero forcing polynomial is $Z_G(x)=\sum_k z_k(G)x^k$.

Newton and Brimkov asked whether the coefficients of $Z_T(x)$ are weakly unimodal for every tree $T$. The results below give a partial answer for trees with relatively few leaves and apply to subdivisions of arbitrary finite simple graphs. [Newton–Brimkov, Section 3](https://arxiv.org/html/2611.11352v1#S3)

**Theorem 1.** Let $G$ be a finite simple graph with $s\ge2$ vertices. Choose $d\ge1$ distinct edges and replace edge $e$ by a path with $q_e$ new internal vertices. The new vertices on different paths are distinct. Write $q=\sum_e q_e$ and $h=\min_e\lfloor q_e/2\rfloor$. If

**(1)**

$$
q\ge100(s+2)^2,\qquad
h\ge24\log_2(2q),
$$

then the sequence $(z_k)$ of the resulting graph is weakly unimodal. The graph $G$ need not be connected.

In the [single-edge theorem](subdivision.md), one sufficiently long subdivided edge was considered. The proof below controls errors within each cardinality layer and allows several edges to be subdivided simultaneously.

## 1. A layer-by-layer error bound

Call the $s$ original vertices external and the $q$ new vertices internal. A set $S$ of external vertices is **eligible** if $S$ together with all internal vertices is a zero forcing set. Define

$$
A(x)=\sum_{S\text{ eligible}}x^{|S|}
=\sum_{i=0}^s a_i x^i,\qquad
P(x)=A(x)(1+x)^q.
$$

The set of all external vertices is eligible, so $a_s=1$. Zero forcing is monotone under adding initially blue vertices. Consequently, if an initial set forces the graph, its external part is eligible. If $Z(x)$ denotes the zero forcing polynomial, write

**(2)**

$$
Z(x)=P(x)-E(x).
$$

Every coefficient of $E$ is nonnegative. If every internal path contains an adjacent pair of initially blue vertices, each pair forces along its own path until all internal vertices of that path are blue. All forcing vertices used here have degree two, and their previously reached neighbors are blue. Thus an eligible $S$ together with such an internal set always succeeds.

Fix $t\ge q/3$ and choose uniformly a $t$-element subset of the internal vertices. To bound the probability that a specified path contains no blue pair, first choose every internal vertex independently with probability $p=t/q$, then condition on choosing exactly $t$ vertices. The conditioned distribution is uniform. The integer $t$ is a mode of $`\mathop{\mathrm{Bin}}\nolimits(q,t/q)`$, so the conditioning event has probability at least $1/(q+1)$. The case $t=q$ is included.

Each subdivided path contains at least $h$ disjoint adjacent pairs. Under independent selection the probability that none of these pairs is entirely blue is at most

$$
(1-p^2)^h\le(8/9)^h.
$$

A union bound over the $d$ paths and the conditioning estimate show that the proportion of unsuccessful internal sets at level $t$ is at most

**(3)**

$$
\varepsilon=d(q+1)(8/9)^h
\le\frac{q+1}{16q^3}
\le\frac1{8q^2}.
$$

Here $(8/9)^6<1/2$, condition (1) gives $(8/9)^h\le(2q)^{-4}$, and $d\le q$.

Let $n=s+q$, $P_k=[x^k]P(x)$ and $E_k=[x^k]E(x)$. If $k\ge\lfloor n/2\rfloor$, each contributing external size $0\le i\le s$ has $t=k-i\ge q/3$ whenever $0\le t\le q$. Indeed,

$$
t\ge\left\lfloor\frac{s+q}{2}\right\rfloor-s
\ge\frac{q-s-1}{2}\ge\frac q3
$$

by (1). Summing the conditional estimate over eligible external sets gives the **relative** bound

**(4)**

$$
0\le E_k\le\varepsilon P_k
\qquad(k\ge\lfloor n/2\rfloor).
$$

## 2. The two tails and the middle

Write $c_k=[x^k]Z(x)$ and $K=s+\lceil q/2\rceil+1$. Successful initial sets form an upward-closed family. Counting incidences between successful $k$-sets and their $(k+1)$-element supersets gives

**(5)**

$$
(n-k)c_k\le(k+1)c_{k+1}.
$$

In particular $c_k\le c_{k+1}$ whenever $k<n/2$.

For the right tail, write $b_t=\binom qt$, with $b_t=0$ outside $0\le t\le q$. If $k\ge K$ and $0\le i\le s$, then $t=k-i\ge\lceil q/2\rceil+1$. Whenever $t\le q$,

$$
\frac{b_{t+1}}{b_t}
=\frac{q-t}{t+1}\le1-\frac1{q+1},
$$

and the same inequality is immediate when $t>q$. Hence $P_{k+1}\le(1-\frac1{q+1})P_k$. Equations (3) and (4) yield, for $K\le k<n$,

**(6)**

$$
c_{k+1}-c_k
\le P_{k+1}-P_k+E_k
\le\left(-\frac1{q+1}+\varepsilon\right)P_k\le0.
$$

It remains to control the first differences between the tails. For a sequence $u_k$, put $\Delta^2u_k=u_{k-1}-2u_k+u_{k+1}$. For

$$
\left\lfloor\frac n2\right\rfloor+1\le k\le K,
\qquad 0\le i\le s,\qquad t=k-i,
$$

we have $|t-q/2|\le s+2$, and (1) ensures $1\le t\le q-1$. Direct calculation gives

**(7)**

$$
\frac{\Delta^2 b_t}{b_t}
=\frac{(q-2t)^2-q-2}{(t+1)(q-t+1)}
\le-\frac1{2q}.
$$

To obtain the inequality, use $(q-2t)^2\le4(s+2)^2\le q/25$ and $(t+1)(q-t+1)\le q^2$. Since $P_k=\sum_i a_i b_{k-i}$, equation (7) implies

$$
\Delta^2P_k\le-\frac{P_k}{2q}.
$$

In this range $P_k>0$, since $a_s=1$ and $0\le k-s\le q$. By (4),

**(8)**

$$
\Delta^2c_k
=\Delta^2P_k-E_{k-1}+2E_k-E_{k+1}
\le\left(-\frac1{2q}+2\varepsilon\right)P_k<0.
$$

For the last inequality use $\varepsilon\le1/(8q^2)$ and $q>1$. Thus $c_{k+1}-c_k$ strictly decreases as $k$ passes through the range in (8).

These differences join the two tails without another change from negative to positive. For odd $n=2m+1$, (5) gives $c_{m+1}-c_m\ge0$ and (8) applies from $k=m+1$. For even $n=2m$, (5) gives $c_m-c_{m-1}\ge0$; the next difference $c_{m+1}-c_m$ can have either sign, after which (8) makes the differences strictly decrease. Equation (6) makes all differences from $K$ onward nonpositive. Hence the full coefficient sequence is weakly unimodal. $\square$

## 3. Arbitrary distributions of subdivision lengths

**Corollary 2.** For every fixed finite simple graph $H$, there is $n_0(H)$ such that every subdivision of $H$ with at least $n_0(H)$ vertices has weakly unimodal ordinary zero forcing coefficients. The numbers of new vertices on different edges may be chosen independently, including zero.

**Proof.** If $H$ has no edges, there are no subdivisions of unbounded order and the assertion is vacuous for large $n$. Otherwise let $v=|V(H)|$, $b=|E(H)|$, and consider a subdivision with $n$ vertices. First absorb every short subdivided edge, meaning one with $\lfloor q_e/2\rfloor<24\log_2(2n)$, into a new base graph $H'$. It remains a finite simple graph, and its number $s$ of vertices satisfies

**(9)**

$$
s\le v+b\bigl(48\log_2(2n)+2\bigr).
$$

The remaining long paths have $q=n-s$ internal vertices in total. As $H$ is fixed, $s=O(\log n)$, so for all sufficiently large $n$ we have $q\ge100(s+2)^2$. In particular at least one long path remains. Each remaining path has

$$
\left\lfloor\frac{q_e}{2}\right\rfloor
\ge24\log_2(2n)\ge24\log_2(2q).
$$

Theorem 1 applies to $H'$ and all its remaining long paths. The bound depends only on $H$, uniformly over the distribution of subdivision lengths. $\square$

**Corollary 3.** Let $(T_n)$ be a sequence of trees with $n\to\infty$ and let $\ell_n$ be the number of leaves of $T_n$. If

```math
\ell_n=o\!\left(\frac{\sqrt n}{\log n}\right),
```

then the ordinary zero forcing coefficients of $T_n$ are weakly unimodal for all sufficiently large $n$. Consequently, for each fixed integer $L$, only finitely many isomorphism types of trees with at most $L$ leaves can fail to have weakly unimodal coefficients.

**Proof.** Suppress all degree-two vertices of $T_n$. For a tree with at least two vertices, the resulting simple tree has $\ell_n$ leaves and at most $\ell_n-2$ vertices of degree at least three, because

$$
\sum_{\deg(v)\ge3}(\deg(v)-2)=\ell_n-2.
$$

Thus its numbers of vertices and edges are at most $2\ell_n-2$ and $2\ell_n-3$. A path becomes a single edge. Regard $T_n$ as a subdivision of this suppressed tree and absorb short paths exactly as in Corollary 2. The new base graph has

$$
s=O(\ell_n\log n)=o(\sqrt n),\qquad q=n-s\sim n.
$$

Hence $q\ge100(s+2)^2$ for all sufficiently large $n$, and the remaining paths meet the logarithmic condition in (1). Theorem 1 gives the first assertion.

When $\ell_n\le L$, the same estimates hold uniformly over all such trees, so a single order threshold suffices for each $L$. There are finitely many tree isomorphism types below that threshold. $\square$

The original question remains open for arbitrary trees and arbitrary caterpillars. The results here establish unimodality for the stated families.
