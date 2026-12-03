# Ultra log-concavity for a class of trees with attached leaves

**English** · [简体中文](matroid.zh-CN.md)

Let $H$ be a finite nonempty tree. Construct $T$ by adjoining $a_v\ge0$ new leaves to each vertex $v\in V(H)$. Assume that the vertices $v$ with $a_v=0$ form an independent set in $H$. In particular, every $a_v$ may equal one, and the zero-leaf vertices may be adjacent to one-leaf vertices. Write $n=|V(T)|$.

Initially color a set of vertices blue and the rest white. A blue vertex with exactly one white neighbor may force that neighbor blue. Let $z_k(T)$ be the number of $k$-vertex initial blue sets that can force every vertex blue. The initial set may be disconnected.

**Theorem.** For $1\le k<n$,

$$
\left(\frac{z_k(T)}{\binom nk}\right)^2\ge
\frac{z_{k-1}(T)}{\binom n{k-1}}
\frac{z_{k+1}(T)}{\binom n{k+1}}.
$$

The support of $(z_0,\ldots,z_n)$ is an interval. Consequently the ordinary zero forcing coefficients are log-concave and weakly unimodal. Newton and Brimkov ask whether weak unimodality holds for every tree. The theorem establishes the stronger conclusion for the class described above. [Newton and Brimkov, Question 1](https://arxiv.org/html/2611.11352v1#S3)

The proof represents the complements of successful blue sets as common independent sets of two transversal matroids. The last step uses Schweitzer's Corollary 1 on common independent sets, currently stated in a preprint. [Schweitzer, Corollary 1](https://arxiv.org/html/2608.23262v1#S1)

## A matching criterion

Fix an initial white set $W$. Let $L_v$ be the leaves attached to $v$. If two leaves in one $L_v$ are white, the blue set cannot force both of them, since $v$ is their only neighbor and cannot force either while the other remains white. Assume henceforth that every $L_v$ contains at most one white leaf, and define

```math
\begin{aligned}
D&=\{v\in W:a_v=0\}\cup
\{v\in W:a_v=1,\ L_v\subseteq W\},
\\ E&=\{v\in V(H):L_v\cap W=\varnothing\}.
\end{aligned}
```

Thus $D\cap E$ is exactly the set of initially white zero-leaf vertices. Use separate target and source copies of the vertices. Put a bipartite edge from target $d\in D$ to source $e\in E$ exactly when $d,e$ are adjacent in $H$.

**Lemma.** The initial blue set $V(T)\setminus W$ forces $T$ if and only if each $L_v$ has at most one white leaf and the bipartite graph above has a matching covering $D$.

**Proof.** Suppose forcing succeeds. Each $d\in D$ must first be forced by a neighbor in $H$. If that neighbor had an initially white attached leaf, it could not have forced that leaf earlier, because both $d$ and the leaf would then have been white neighbors. It must therefore belong to $E$. A vertex forces at most once, because immediately after a force all its neighbors are blue. The forces that first color the vertices of $D$ consequently give the required matching.

Conversely, fix a matching covering $D$. First, let each initially blue leaf whose neighbor is white force that neighbor. This is always legal. The remaining white vertices of $H$ are exactly $D$.

Suppose $d>0$ targets remain white. Take their $d$ target copies and the $d$ source copies matched to them. Include all edges representing adjacency in $H$ between these copies. Whenever a selected source is itself a remaining target, add an identity edge between its two copies. Contract all identity edges. They are disjoint, and after contraction each location has at most one copy. Two edges could project onto the same edge of $H$ only if both endpoints had both copies. They would then be two adjacent vertices of $D\cap E$, contrary to the hypothesis. Hence the contracted graph is a subgraph of the tree $H$. It is a forest, so the graph before contraction is also a forest.

Each source copy has its matching edge. A forest on these $2d$ copies has at most $2d-1$ edges, so at least one source has degree one. It has no identity edge and is therefore already blue. It has no white attached leaf because it belongs to $E$, and its unique remaining white neighbor is its matched target. It can force that target. Remove that source and target from the auxiliary graph and repeat. Once all targets are blue, each remaining white leaf is the unique white neighbor of its blue center and can be forced. This also covers $D=\varnothing$. $\square$

## Two transversal matroids

Bipartition the skeleton as $H_0\sqcup H_1$. For each $`p\in\{0,1\}`$ construct a bipartite graph whose left ground set is $V(T)$ and whose right side consists of capacity-one slots. A subset of $V(T)$ is independent in $M_p$ if it can be matched injectively to these slots. Such a system is a transversal matroid.

For every $j\in H_{1-p}$ create a source slot $h_j$. All other slots mentioned below are distinct private slots. The available slots are as follows.

| Ground-set element | Available slots in $M_p$ |
| --- | --- |
| A leaf attached to $j\in H_{1-p}$ | Only $h_j$ |
| A skeleton vertex $j\in H_{1-p}$ | Its own private slot |
| A leaf at $i\in H_p$ with $a_i\ge2$ | One local slot shared by all leaves at $i$ |
| The skeleton vertex $i\in H_p$ with $a_i\ge2$ | Its own private slot |
| The skeleton vertex or leaf at $i\in H_p$ with $a_i=1$ | A common local slot $p_i$ and the slots $h_j$ for neighbors $j$ of $i$ in $H$ |
| The skeleton vertex $i\in H_p$ with $a_i=0$ | The slots $h_j$ for neighbors $j$ of $i$ in $H$ |

For a subset $W\subseteq V(T)$ to be independent in both $M_0$ and $M_1$, it is necessary that each $L_v$ contain at most one element of $W$. Assuming this condition, a source slot $h_j$ on the opposite side is occupied by a leaf precisely when $j\notin E$. At a one-leaf position on the target side, any one selected element can be assigned to its local slot. If both the center and its leaf are selected, the other element must occupy a neighboring source slot. A selected zero-leaf center likewise needs a neighboring source slot. These demands are exactly the vertices of $D\cap H_p$, and the available source slots are exactly $E\cap H_{1-p}$. All other selected elements have the local slots specified in the table. Therefore

$$
W\in\mathcal I(M_0)\cap\mathcal I(M_1)
\quad\Longleftrightarrow\quad
\text{every $L_v$ has at most one element of $W$, and $D$ is matched into $E$}.
$$

The equivalence on the right combines the two independent matching problems from $H_0$ to $H_1$ and from $H_1$ to $H_0$. By the lemma, the common independent sets are precisely the complements of the zero forcing sets of $T$.

Let $I_j$ count common independent sets of size $j$. Schweitzer's Corollary 1 applied to the two matroids on the $n$-element ground set gives

$$
\left(\frac{I_j}{\binom nj}\right)^2\ge
\frac{I_{j-1}}{\binom n{j-1}}
\frac{I_{j+1}}{\binom n{j+1}}.
$$

The complement correspondence says $I_j=z_{n-j}(T)$. Reversing the sequence and using $\binom n{n-j}=\binom nj$ proves the displayed theorem. Common independent sets are downward closed, so their sizes fill the interval from zero to their maximum size. The binomial coefficients are log-concave, hence the unnormalized forcing coefficients are log-concave with interval support and therefore weakly unimodal. $\square$

For the one-vertex skeleton with no attached leaves, the theorem gives $Z_T(x)=x$. If every $a_v\ge2$, the matching condition has $D=\varnothing$, and direct counting gives the check

$$
\sum_{k=0}^n z_k(T)x^k
=(1+x)^{|V(H)|}\prod_{v\in V(H)}x^{a_v-1}(x+a_v).
$$
