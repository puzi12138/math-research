# A counting recurrence for caterpillar zero forcing sets

**English** · [简体中文](caterpillar.zh-CN.md)

Let $T$ be obtained from a nonempty path $v_1,\ldots,v_m$ by adjoining $a_i\ge0$ leaves to $v_i$. The representation need not be canonical. Initially color a set of vertices blue and the rest white. A blue vertex with exactly one white neighbor can force that neighbor blue. Let $z_k(T)$ count all initial sets of size $k$ that eventually color the whole tree blue, and write

$$
Z_T(x)=\sum_{k=0}^{|V(T)|}z_k(T)x^k.
$$

The initial set may be disconnected. The question of unimodality for every tree is open in the source cited below. This note gives an exact recurrence for every caterpillar and proves ultra-log-concavity for a particular subfamily. The recurrence by itself does not settle unimodality for all caterpillars. [Newton and Brimkov, Question 1](https://arxiv.org/html/2611.11352v1#S3)

## An exact three-polynomial recurrence

Every leaf cluster may contain at most one initially white leaf in a successful coloring. If two leaves of the same spine vertex are white, neither can be the first of the pair to be forced.

Let $d_i$ be the number of white leaves at $v_i$, and let $e_i=1$ exactly when $v_i$ and all its leaves are initially white. For $d_i\le1$ there are four types,

$$
A=(e_i,d_i)=(0,0),\quad B=(1,0),\quad
C=(0,1),\quad D=(1,1).
$$

The local generating polynomials count colorings by their number of blue vertices. Impossible types have weight zero.

| Number of leaves | $A_i$ | $B_i$ | $C_i$ | $D_i$ |
| --- | --- | --- | --- | --- |
| $a_i=0$ | $x$ | $1$ | $0$ | $0$ |
| $a_i=1$ | $x(1+x)$ | $0$ | $x$ | $1$ |
| $a_i\ge2$ | $x^{a_i}(1+x)$ | $0$ | $a_i x^{a_i-1}(1+x)$ | $0$ |

**Theorem 1.** Start with $(U,V,W)=(1,0,0)$. For $i=1,\ldots,m$ replace these three polynomials simultaneously by

**(1)**

$$
\begin{aligned}
U'&=C_iU+(C_i+D_i)V+A_iW,\\
V'&=A_iU+(A_i+B_i)V,\\
W'&=(B_i+D_i)U+B_iW.
\end{aligned}
$$

After the final step, $Z_T(x)=U+V$.

### Proof

A *fort* is a nonempty vertex set $F$ such that every vertex outside $F$ has either zero or at least two neighbors in $F$. A blue set is zero forcing exactly when its white complement contains no fort. Indeed, no vertex of a white fort can be the first one forced. Conversely, if a maximal sequence of forces stops with white vertices remaining, those vertices form a fort.

For a fixed coloring with $d_i\le1$, a white fort exists exactly when there is a nonzero binary sequence $s_1,\ldots,s_m$ satisfying $s_0=s_{m+1}=0$ and

**(2)**

$$
s_i\le e_i,\qquad
s_i=0,\ d_i=0\ \Longrightarrow\ s_{i-1}=s_{i+1}.
$$

To see necessity, put $s_i=1$ when $v_i$ is in the fort. Every leaf of a selected spine vertex must also belong to the fort, since otherwise that leaf outside the fort would have exactly one neighbor in it. Hence $s_i\le e_i$. At an unselected spine vertex with no white leaf, its two spine neighbors cannot contribute exactly one fort neighbor, giving (2). A fort cannot consist of leaves alone, because each cluster contains at most one white leaf.

Conversely, take the selected spine vertices and all their leaves. For every unselected spine vertex with exactly one selected spine neighbor, (2) implies that it has a white leaf. Add that leaf. Every vertex outside the resulting nonempty white set now has zero or at least two neighbors in it, so the set is a fort.

We count colorings for which (2) has no nonzero solution. While reading letters from left to right, retain the set of all still possible triples

```math
(p,q,z)=\bigl(s_{i-1},s_i,\max_{j\lt i}s_j\bigr).
```

Initially this set is $`\{(0,0,0),(0,1,0)\}`$. For the letter $(e_i,d_i)$, try $`r=s_{i+1}\in\{0,1\}`$. A triple $(p,q,z)$ gives the new triple $(q,r,\max(z,q))$ exactly when

**(3)**

$$
q\le e_i,\qquad q=1\ \text{or}\ d_i=1\ \text{or}\ p=r.
$$

If $(0,0,1)$ occurs, there is already a nonempty admissible fort projection that can be completed by zeros, so discard that coloring. A set of possible triples is processed as one state. Thus a coloring with several possible forts is never counted more than once.

For a compact verification, set

```math
O=(0,0,0),\quad P=(0,1,0),\quad Q=(0,1,1),\quad
J=\{(1,0,1),(1,1,1)\}.
```

Starting from $`\{O,P\}`$, (3) gives precisely the six surviving states in the following table. The symbol $\times$ means that $(0,0,1)$ occurs and the coloring is discarded. The table explicitly records all 24 transitions.

| State | $A$ | $B$ | $C$ | $D$ |
| --- | --- | --- | --- | --- |
| $`U_1=\{O,P\}`$ | $V$ | $W_1$ | $U_1$ | $W_2$ |
| $`U_2=\{O,Q\}`$ | $V$ | $W_1$ | $U_1$ | $W_2$ |
| $`V=\{O\}`$ | $V$ | $V$ | $U_1$ | $U_1$ |
| $`W_1=\{O\}\cup J`$ | $U_2$ | $W_3$ | $\times$ | $\times$ |
| $`W_2=\{O,P\}\cup J`$ | $U_2$ | $W_3$ | $\times$ | $\times$ |
| $`W_3=\{O,Q\}\cup J`$ | $U_2$ | $W_3$ | $\times$ | $\times$ |

The two $U$ states have the same transition classes, as do the three $W$ states. At the right boundary $s_{m+1}=0$, the $U$ and $V$ states contain no nonzero solution of (2), whereas every $W$ state contains $(1,0,1)$ and thus has one. Grouping the table into $U,V,W$ and multiplying each transition by its local polynomial gives (1). The accepted total is $U+V$. $\square$

## Multi-leaf spines with short gaps

Now let $u_1,\ldots,u_s$, $s\ge1$, be the multi-leaf spine vertices, with $a_i\ge2$ leaves at $u_i$. The spine starts at $u_1$ and ends at $u_s$. Between $u_i$ and $u_{i+1}$ are $q_i\ge0$ vertices without attached leaves. There are no single-leaf spine vertices in this subfamily.

Let $Q_T(y)=y^n Z_T(1/y)$ count successful initial colorings by the number of white vertices, where $n=|V(T)|$. Put $H_0(y)=0$ and, for $q\ge1$,

**(4)**

$$
H_q(y)=\sum_{j=1}^{q}\binom{j-1}{q-j}y^j,\qquad
R_q(y)=(1+y)^q-H_q(y).
$$

Binomial coefficients outside their usual range are zero. An interval is called *open* when it has positive length, its two endpoint vertices are white, and no two adjacent internal vertices are blue. Here the word “internal” refers to vertices of the interval, rather than to the two multi-leaf endpoints.

**Theorem 2.** Suppose each $q_i\le3$. Then the normalized coefficients

$$
\left(\frac{z_k(T)}{\binom nk}\right)_{k=0}^n
$$

are log-concave. In particular, $(z_k(T))$ is log-concave and weakly unimodal.

**Proof.** As before, a successful coloring has at most one white leaf at each $u_i$. Since $a_i\ge2$, each $u_i$ has a blue leaf and cannot belong to a white fort. Mark $u_i$ when it has a white leaf. We first show that a coloring is successful exactly when each connected component of the graph of open intervals contains at most one mark.

Suppose a white fort meets an interval. Starting at its first selected vertex and moving toward either end, the fort condition forces both endpoint vertices of the interval to be selected. It also prevents two consecutive blue vertices inside the interval. Hence every interval met by the fort is open. Consider a component of the intervals met by the fort. At each end, its multi-leaf vertex lies outside the fort and has exactly one fort neighbor on the spine. A white leaf must also belong to the fort there, giving a mark at each end.

Conversely, two marks in one open component produce a fort. Select their white leaves and all white interval vertices between the two marks. An intervening blue interval vertex has two selected spine neighbors. Each multi-leaf vertex strictly between the marks has two selected spine neighbors, while the two marked endpoints each have one selected spine neighbor and their selected leaf. Every vertex outside this set therefore has zero or at least two neighbors in it.

The number of open interval colorings with $j$ white vertices is $\binom{j-1}{q-j}$, because the blue vertices must occupy distinct gaps between consecutive white vertices. Thus, if $J$ is a set of open intervals and $`\mathop{\mathrm{comp}}\nolimits([s],J)`$ is the set of components of the corresponding subgraph of the path on $[s]$, then

**(5)**

```math
Q_T(y)=(1+y)^s
\sum_{J\subseteq[s-1]}
\left(\prod_{i\in J}H_{q_i}(y)\right)
\left(\prod_{i\notin J}R_{q_i}(y)\right)
\prod_{C\in\mathop{\mathrm{comp}}\nolimits([s],J)}
\left(1+y\sum_{i\in C}a_i\right).
```

The factor $(1+y)^s$ chooses the initial colors of the multi-leaf vertices. Formula (5) holds for arbitrary nonnegative gap lengths, independently of the short-gap assumption.

For $q\le3$, construct a multigraph whose edges are labeled bijectively by the vertices of $T$. Take a root $r$ and a vertex $w_i$ for each multi-leaf position. Give each leaf at $u_i$ a distinct edge from $w_i$ to $r$, allowing parallel edges. Label one separate bridge by each $u_i$. For an interval of length zero add no connecting edge. For length one add an edge from $w_i$ to $w_{i+1}$ labeled by the interval vertex. For length two use a two-edge path between $w_i,w_{i+1}$, labeled by its two vertices. For length three use the same two-edge path labeled by the first and last interval vertices, and label a separate bridge by the middle interval vertex.

The formulas $H_1=y$, $H_2=y^2$ and $H_3=y^2(1+y)$ show that an interval is open exactly when all edges in its connecting path are selected by the white vertices. A selected white-edge set contains a cycle exactly when either two leaves of one cluster are selected, or two marked multi-leaf vertices are connected through open intervals. Indeed, deleting the root leaves a subdivision of a subgraph of a path. The additional bridge edges do not create cycles.

Consequently the successful white sets are exactly the independent sets of this graphic matroid on $n$ labeled edges. The strong Mason theorem states that the number of $j$-element independent sets, divided by $\binom nj$, is log-concave. Reversing $j$ to $n-k$ gives the displayed inequality. The matroid independent-set sizes have no internal zeros, so multiplication by the log-concave binomial sequence yields log-concavity and weak unimodality of $(z_k)$. [Anari, Liu, Oveis Gharan and Vinzant, *Log-Concave Polynomials III*](https://arxiv.org/abs/1811.01600) $\square$

For arbitrary gap lengths, formula (5) remains valid. Unimodality for all caterpillars and the original question for all trees remain open.
