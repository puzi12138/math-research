# Sparse branching and unrestricted leaf clusters in caterpillars

**English** · [简体中文](sparse-branching.zh-CN.md)

In a finite graph, an initial set of blue vertices is a *zero forcing set* if repeated application of the following rule can turn every vertex blue: a blue vertex with exactly one white neighbor forces that neighbor blue. Initial sets may be disconnected. Let $z_k(G)$ be the number of such sets of size $k$. A sequence is weakly unimodal if it first weakly increases and then weakly decreases.

**Theorem.** Let $(T_m)$ be a sequence of caterpillar trees. Let $M_m$ be the number of degree-two vertices of $T_m$ and $b_m$ the number of vertices of degree at least three. If

```math
M_m\longrightarrow\infty,
\qquad b_m=o\!\left(\frac{\sqrt{M_m}}{\log M_m}\right),
```

then $(z_k(T_m))_k$ is weakly unimodal for all sufficiently large $m$. The numbers of leaves attached to the branching vertices are unrestricted.

In fact, the explicit condition

**(7)**

$$
M\ge 2^{30}(b+1)^2\bigl[\log_2(2b+2)\bigr]^2
$$

suffices for any individual caterpillar. In particular, for each fixed $b_0$ the right-hand side at $b=b_0$ is a uniform threshold for all caterpillars with $b\le b_0$. The threshold does not depend on the sizes of the leaf clusters.

The proof uses a refinement of the [multiple-subdivision criterion](multiple-subdivisions.md). The refinement measures the range of eligible exterior set sizes instead of the total number of exterior vertices. The general caterpillar and tree questions remain open.

## 1. A criterion with an exterior width

Let $H$ be a finite simple graph with $s$ vertices, and choose $d\ge1$ distinct edges. Replace edge $e$ by a path with $q_e$ new internal degree-two vertices, all new vertices being distinct. Denote the resulting graph by $G$ and let

$$
N=\sum_e q_e,\qquad h=\min_e\lfloor q_e/2\rfloor.
$$

Call $S\subseteq V(H)$ **eligible** if it is a zero forcing set of $G$ when all $N$ new vertices are also initially blue. At least $V(H)$ is eligible. Let

```math
r=\min\{|S|:S\text{ is eligible}\},\qquad w=s-r.
```

**Lemma.** If

**(1)**

$$
N\ge100(w+2)^2,\qquad h\ge24\log_2(2N),
$$

then $(z_k(G))_k$ is weakly unimodal.

**Proof.** Let $I$ be a set of initially blue new vertices. If $S\cup I$ forces all of $G$, then $S$ is eligible, because adding initial blue vertices preserves zero forcing. For an eligible $S$, write $F_S(x)$ for the polynomial counting its successful choices of $I$ by $|I|$. Define

```math
Z(x)=\sum_{\substack{S\subseteq V(H)\\S\text{ eligible}}}
x^{|S|-r}F_S(x),\qquad
P(x)=\sum_{\substack{S\subseteq V(H)\\S\text{ eligible}}}
x^{|S|-r}(1+x)^N.
```

The ordinary zero forcing polynomial of $G$ is $x^rZ(x)$. Put $E=P-Z$. Its coefficients are nonnegative.

If each new path contains two adjacent initially blue internal vertices, those vertices can force outwards along the path until all its internal vertices are blue. This can be done independently on each path. Hence, for any eligible $S$, a failed choice of $I$ must leave at least one new path without adjacent blue internal vertices.

Fix an internal cardinality $t\ge N/3$ and select each new vertex independently with probability $p=t/N$. Conditional on choosing exactly $t$ vertices, the choice is uniform. Since $t$ is a mode of $`\mathop{\mathrm{Bin}}\nolimits(N,t/N)`$, the conditioning event has probability at least $1/(N+1)$. On each path, the probability that none of its $h$ disjoint adjacent pairs is entirely blue is at most $(8/9)^h$. The union bound and conditioning therefore give a failure proportion at most

**(2)**

$$
\varepsilon=d(N+1)(8/9)^h
\le\frac1{8N^2}.
$$

Here $d\le N$, $(8/9)^6<1/2$, and (1) gives $(8/9)^h\le(2N)^{-4}$.

Write $Z_k=[x^k]Z$, and similarly for $P_k,E_k$. Since every eligible exterior size is $r+i$ for some $0\le i\le w$, condition (1) ensures that every nonzero summand of $P_k$ has $t=k-i\ge N/3$ when $k\ge\lfloor N/2\rfloor$. Consequently

**(3)**

$$
0\le E_k\le\varepsilon P_k
\qquad(k\ge\lfloor N/2\rfloor).
$$

For the left side, fix $S$ and let $f_j=[x^j]F_S$. Its successful internal sets form an upward-closed family. Counting containments between adjacent levels gives $(N-j)f_j\le(j+1)f_{j+1}$. Thus $f_j\le f_{j+1}$ for $j< N/2$, with negative-index coefficients interpreted as zero. Since each term in $Z$ shifts $F_S$ right by $|S|-r\ge0$, the coefficients $Z_k$ are nondecreasing for $k<\lfloor N/2\rfloor$.

For the middle range put

$$
L=\lfloor N/2\rfloor+1,\qquad
K=w+\lceil N/2\rceil+1.
$$

For $L\le k\le K$ and $0\le i\le w$, set $t=k-i$ and $B_t=\binom Nt$. Condition (1) gives $1\le t\le N-1$ and $|t-N/2|\le w+2$. Direct calculation yields

**(4)**

$$
\frac{B_{t-1}-2B_t+B_{t+1}}{B_t}
=\frac{(N-2t)^2-N-2}{(t+1)(N-t+1)}
\le-\frac1{2N}.
$$

Applying (4) to the nonnegative summands of $P$ gives $\Delta^2P_k\le-P_k/(2N)$, where $\Delta^2P_k=P_{k-1}-2P_k+P_{k+1}$. Here $P_k>0$. Using (3),

**(5)**

$$
\Delta^2Z_k
=\Delta^2P_k-E_{k-1}+2E_k-E_{k+1}
\le\left(-\frac1{2N}+2\varepsilon\right)P_k<0.
$$

For $K\le k<N+w$, every nonzero term has $t=k-i\ge\lceil N/2\rceil+1$. The adjacent binomial ratio satisfies

$$
\frac{\binom N{t+1}}{\binom Nt}
=\frac{N-t}{t+1}\le1-\frac1{N+1}.
$$

Terms beyond $t=N$ vanish. Hence $P_{k+1}\le(1-1/(N+1))P_k$, and (3) gives

$$
Z_{k+1}-Z_k
\le P_{k+1}-P_k+E_k
\le\left(-\frac1{N+1}+\varepsilon\right)P_k\le0.
$$

The left-side first differences are nonnegative, the middle first differences decrease strictly by (5), and the right-side first differences are nonpositive. These ranges meet, so the coefficients of $Z$ are weakly unimodal. Multiplication by $x^r$ merely adds leading zeros. $\square$

## 2. Applying the criterion to a caterpillar

Let $T$ be a caterpillar with $M$ degree-two vertices and $b$ vertices of degree at least three. Choose a path containing all non-leaf vertices, extended to a leaf at each end. Mark its two endpoints and all $b$ branching vertices. The resulting $b+1$ intervals contain all $M$ degree-two vertices. Every vertex outside this path is a leaf attached to a branching vertex.

For $M\ge2$, call an interval short if its number $q_e$ of internal vertices satisfies $\lfloor q_e/2\rfloor<24\log_2(2M)$. Absorb all short intervals into the exterior graph $H$. Their total number of internal vertices is at most

$$
B_M=(b+1)\bigl(48\log_2(2M)+2\bigr).
$$

Leave the remaining intervals as the subdivided edges. Their number $N$ of internal vertices satisfies $N\ge M-B_M$, and each satisfies $\lfloor q_e/2\rfloor\ge24\log_2(2M)\ge24\log_2(2N)$ whenever $N>0$.

To bound $w$ in the lemma, consider any eligible exterior set. At each branching vertex at most one off-path leaf can be initially white. Indeed, two white leaves adjacent to the same vertex can never both be forced. Among the marked vertices there are at most $b+2$ additional white vertices. The absorbed intervals contribute at most $B_M$ more. Therefore every eligible exterior set omits at most $2b+2+B_M$ exterior vertices, and

**(6)**

$$
w\le 2b+2+B_M.
$$

For the sequence in the theorem, the assumption on $b$ gives $B_M=o(\sqrt M)$ and hence $w=o(\sqrt M)$. Also $N\ge M-B_M\sim M$. Thus, for all sufficiently large indices, at least one long interval remains and both conditions in (1) hold. The lemma proves the theorem. For a fixed bound $b\le b_0$, the same estimates are uniform in $b$ and do not use the number of off-path leaves, yielding the stated threshold $M_0(b_0)$. $\square$

## 3. An explicit threshold

The preceding proof gives a directly checkable sufficient condition. Put

$$
d=b+1,\quad B=d\bigl(48\log_2(2M)+2\bigr),\quad
D=2b+4+B.
$$

If

**(8)**

$$
M-B\ge100D^2,
$$

then $N\ge M-B>0$, $w+2\le D$, and each remaining interval satisfies the logarithmic length condition in (1). The lemma therefore applies.

We now show that (7) implies (8). Set $u=\log_2(2d)\ge1$ and $M_0=2^{30}d^2u^2$. Since $\log_2 u\le u$,

$$
\log_2(2M_0)
=29+2u+2\log_2u
\le33u.
$$

Furthermore, $D=d[48\log_2(2M)+4]+2\le d[48\log_2(2M)+6]$. At $M=M_0$ this gives

$$
D\le1590du<2048du=\frac{\sqrt{M_0}}{16}.
$$

The function $[48\log_2(2M)+6]/\sqrt M$ is decreasing for $M\ge2^{30}$. Indeed, the sign of its derivative is the sign of $48/\ln2-24\log_2(2M)-3$, which is negative throughout that range. Since $M_0\ge2^{30}$, for every $M\ge M_0$ we have

```math
B\lt D<\frac{\sqrt M}{16},
\qquad
M-B>\frac M2>100D^2.
```

Thus (8) and hence the claimed explicit bound hold. For integer $M$, the threshold may be rounded up. The bound is sufficient, and no claim of optimality is made. Since $d\log_2(2d)$ increases for $d\ge1$, using $b=b_0$ in (7) gives the stated uniform threshold for all $b\le b_0$.
