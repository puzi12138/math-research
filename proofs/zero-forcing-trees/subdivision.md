# Unimodality after a long edge subdivision

[Research summary](README.md) · **English** · [简体中文](subdivision.zh-CN.md)

A blue vertex with exactly one white neighbor may force that neighbor blue. A zero forcing set is a set of initially blue vertices from which this rule can color the whole graph. We count all zero forcing sets, without a connectivity condition.

**Theorem.** Let $G$ be a finite simple graph on $s\ge2$ vertices, and let $e$ be an edge of $G$. Replace $e$ by a path with $q$ new internal vertices. If

$$
q\ge100(s+2)^2,
$$

then the numbers of zero forcing sets of each cardinality in the resulting graph form a weakly unimodal sequence. In particular, the same holds when $G$ is a tree. This is a sufficient bound on the number of new vertices.

The general question of unimodality of the ordinary zero forcing polynomial of a tree was posed by Newton and Brimkov. [Newton–Brimkov, Section 3](https://arxiv.org/html/2611.11352v1#S3)

## 1. Separate the external and path vertices

Call the $s$ original vertices external, and the $q$ new vertices internal. A set $S$ of external vertices is **eligible** if the initial set formed by $S$ together with all internal vertices forces the entire subdivided graph blue. Let

$$
A(x)=\sum_{S\text{ eligible}}x^{|S|}=\sum_{i=0}^s a_i x^i.
$$

The set of all external vertices is eligible, so $A(1)>0$. Zero forcing is monotone in the initial blue set. Indeed, if $S\subseteq S'$ and a vertex can force a white neighbor in a coloring obtained from $S$, then in a coloring containing it the forced vertex is either already blue or remains the unique white neighbor. Induction over a forcing sequence gives the claim.

Write the zero forcing polynomial of the subdivided graph as

**(1)**

$$
Z(x)=P(x)-E(x),\qquad P(x)=A(x)(1+x)^q.
$$

Every successful initial set has an eligible external part, so $E(x)$ has nonnegative integer coefficients. If the internal initial set contains two adjacent vertices, those two can propagate outward along the internal path until all its vertices are blue. At a propagation step the forcing internal vertex has degree two and its previously colored path neighbor is blue. The process stops at the first and last internal vertices, without needing either external endpoint to be blue. It follows that an eligible $S$ together with any internal set containing two adjacent vertices is successful.

Consequently $E$ is supported only on internal sets with no adjacent vertices. Partitioning the internal path into adjacent pairs and at most one leftover vertex gives at most $2\cdot3^{q/2}$ such sets. Each has at most $\lceil q/2\rceil$ vertices. Writing $E_k=[x^k]E(x)$,

**(2)**

$$
E(1)\le2A(1)3^{q/2},\qquad
E_k=0\quad\text{for }k>s+\lceil q/2\rceil.
$$

## 2. The two tails

Set $n=s+q$, $c_k=[x^k]Z(x)$, and $P_k=[x^k]P(x)$. The successful initial sets form an upward-closed family. Counting inclusions between successful $k$- and $(k+1)$-sets gives

**(3)**

$$
(n-k)c_k\le(k+1)c_{k+1}.
$$

Hence $c_k\le c_{k+1}$ when $k<n/2$.

Put

$$
K=s+\lceil q/2\rceil+1.
$$

For $k\ge K$, equation (2) gives $c_k=[x^k]P(x)$. Every term of

$$
[x^k]P(x)=\sum_{i=0}^s a_i\binom q{k-i}
$$

is nonincreasing in $k$ on this range, since $k-i\ge\lceil q/2\rceil+1$. Thus $c_k$ is nonincreasing for $k\ge K$.

## 3. Strict concavity in the middle

For a sequence $(u_k)$ write $\Delta^2u_k=u_{k-1}-2u_k+u_{k+1}$, and let $b_t=\binom qt$. For

$$
\lfloor n/2\rfloor+1\le k\le K,\qquad 0\le i\le s,\qquad t=k-i,
$$

we have $|t-q/2|\le s+2$. The bound on $q$ ensures $1\le t\le q-1$, and direct calculation yields

**(4)**

$$
\frac{\Delta^2b_t}{b_t}
=\frac{(q-2t)^2-q-2}{(t+1)(q-t+1)}
\le-\frac{1}{2q}.
$$

Here $(q-2t)^2\le4(s+2)^2\le q/25$, while the denominator is at most $q^2$.

The largest binomial coefficient is at least $2^q/(q+1)$. Every $t$ in the range above is at distance at most $s+3$ from a central index. Along that segment the outward ratio of adjacent binomial coefficients is at least $1/2$. This follows from the imposed bound on $q$, which places all those indices between $(q+1)/3$ and $(2q-1)/3$. Thus (4) gives

**(5)**

$$
-\Delta^2P_k
\ge \frac{A(1)2^q}{2^{s+4}q(q+1)}.
$$

On the other hand, nonnegativity of $E$ and (2) give

**(6)**

$$
\Delta^2c_k
=\Delta^2P_k-E_{k-1}+2E_k-E_{k+1}
\le\Delta^2P_k+4A(1)3^{q/2}.
$$

The negative term in (5) dominates the error term in (6). In fact,

```math
\left(\frac2{\sqrt3}\right)^q
>2^{q/8}>2^{s+6}q(q+1).
```

For the first inequality use $(2/\sqrt3)^8=256/81>2$. For the second, $q\ge100(s+2)^2\ge1600$ implies both $q/16>s+6$ and $q(q+1)\le2^{q/16}$. The latter holds at $q=1600$ and thereafter because $q/16-2\log_2(q+1)$ increases.

Therefore $\Delta^2c_k<0$ for every index in the middle range. The first differences $c_{k+1}-c_k$ strictly decrease there. The sequence is nondecreasing to the left and nonincreasing from $K$ onward, so these differences can change sign at most once. This proves weak unimodality. $\square$
