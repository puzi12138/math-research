# Large pendant-leaf clusters on a fixed graph

**English** · [简体中文](large-leaf-clusters.zh-CN.md) · [Exact checks](checks/check_large_leaf_clusters.py)

In ordinary zero forcing, a blue vertex with exactly one white neighbor may color that neighbor blue. For a finite graph $`H`$ let $`z_j(H)`$ count all initial sets of $`j`$ blue vertices that can eventually color the whole graph blue. Both $`H`$ and the initial set may be disconnected. Let $`Q_H(y)=\sum_j c_j(H)y^j`$ count the same colorings by their number of white vertices, so $`c_j(H)=z_{|V(H)|-j}(H)`$. A nonnegative sequence on $`\{0,\ldots,r\}`$ with interval support is ultra-log-concave of order $`r`$ if the sequence obtained by dividing the $`j`$th term by $`\binom rj`$ is log-concave. For zero forcing the support of the white counts is an interval starting at zero, since changing initial white vertices to blue preserves success.

**Theorem.** Let $`G`$ be a finite simple graph of order $`b`$ and choose a nonempty set $`J\subseteq V(G)`$ of $`h`$ vertices. Attach $`a_i\ge2`$ new pendant leaves at every $`i\in J`$, obtaining $`G^\ast`$ of order $`n=b+\sum_{i\in J}a_i`$. Assume that, for every connected component $`C`$ of $`G-J`$, its ordinary zero-forcing counts are ultra-log-concave of order $`|V(C)|`$. Let $`e`$ be the number of edges of $`G`$ with exactly one end in $`J`$. The following sufficient condition guarantees ultra-log-concavity on the enlarged graph, with binomial denominator $`\binom nj`$.

```math
A=\min_{i\in J}a_i\ \ge\ (2e+1)(b+h+1).
```

At each index whose two neighbors are also in the positive support, the normalized log-concavity inequality is strict. The multiplicities $`a_i`$ can increase independently. For every base graph, $`A\ge8hb^2`$ suffices. If $`G`$ is a forest, $`A\ge4(b+1)^2`$ suffices.

## A coefficient comparison from one change of leaf color

Two white leaves with the same neighbor cannot both be forced, so a successful coloring has at most one white new leaf in each cluster. For $`I\subseteq J`$, fix the identity of one white new leaf at each $`i\in I`$ and color all remaining new leaves blue. Write $`G_I(y)`$ for the polynomial that counts successful choices of the white vertices of the original graph $`G`$ under this prescription. Its exponent counts only white base vertices. There is always a blue new leaf at every hub in $`J`$. We may first color all these hubs blue, retaining their original colors in the enumeration. Additional blue leaves at a hub have no further effect. Thus

```math
Q_{G^\ast}(y)=\sum_{I\subseteq J}y^{|I|}\left(\prod_{i\in I}a_i\right)G_I(y).
```

When $`I=J`$, every hub must reserve its sole possible force for its own white leaf. Indeed, after a vertex has forced its only white neighbor, all its neighbors stay blue. No hub can now help a component of $`G-J`$, and the hubs, once blue, add no white neighbors to any force performed within a component. Conversely, if each component can be forced internally, their completion allows all the reserved leaves to be colored. With the original hub colors free, this gives

```math
D(y)=G_J(y)=(1+y)^h\prod_{C\ {\rm component\ of}\ G-J}Q_C(y).
```

An empty product is one. Products of nonnegative ultra-log-concave sequences with interval support, interpreted as products of their generating polynomials, are ultra-log-concave with the orders added. Applying this convolution theorem gives $`D`$ order $`b=h+\sum_C|V(C)|`$. [Convolution theorem and reference](broom-ulc.md)

Write $`F\preceq H`$ for coefficientwise inequality. For $`v\in J\setminus I`$ let $`\delta_v=|N_G(v)\setminus J|`$ and write $`I'=I\cup\{v\}`$. We claim

```math
G_{I'}\preceq G_I\preceq(1+\delta_v y)G_{I'}.
```

Changing the specified leaf at $`v`$ from white to blue proves the lower bound. For the upper bound, fix a successful base-white set for $`I`$ and choose one legal completion after the hub precoloring, using a fixed rule. If $`v`$ never forces, start its specified leaf white, replay the completion, then let $`v`$ color that leaf. The base-white count is unchanged. If $`v`$ forces, its target $`w`$ is an initially white base vertex adjacent to $`v`$ and outside $`J`$. Start $`w`$ blue and the specified leaf at $`v`$ white. Replay the original steps, skipping forces whose targets are already blue, in particular $`v\to w`$. The additional white leaf affects only $`v`$’s white-neighbor count. For any other source whose target remains white, that target is still its only white neighbor. Finish with $`v`$ forcing its leaf. In this branch the base-white count drops by one. Record either the empty symbol or $`w`$. The output and record recover the input white base set, giving one same-rank term and at most $`\delta_v`$ terms from the next lower rank.

Iterate over $`J\setminus I`$ and sum over $`I`$ with the marked-leaf weights above. For $`P(y)=D(y)\prod_{i\in J}(1+a_i y)`$ we obtain

```math
P\preceq Q_{G^\ast}\preceq D(y)\prod_{i\in J}(1+(a_i+\delta_i)y)
   \preceq \exp(e/A)\,P,\qquad \sum_{i\in J}\delta_i=e.
```

The last bound follows by bounding each factor by $`(1+\delta_i/a_i)(1+a_i y)`$ coefficientwise. In particular $`P`$ and $`Q_{G^\ast}`$ have exactly the same support.

## Normalization at the actual graph order

Let $`L=b+h`$, $`p_j=[y^j]P`$, $`c_j=[y^j]Q_{G^\ast}`$. Since each $`1+a_i y`$ has order one, the convolution theorem gives ultra-log-concavity of $`P`$ of order $`L`$. On every positive interior triple we have $`1\le j<L`$ and

```math
\frac{j p_j^2}{(j+1)p_{j-1}p_{j+1}}
 \ge \frac{L-j+1}{L-j}=1+\frac{1}{L-j}.
```

The comparison shows that replacing $`p`$ by $`c`$ costs at most a factor $`\exp(2e/A)`$ on the right-hand cross product. The actual order $`n`$ requires a factor $`1+1/(n-j)`$ as well. Since $`j\le L-1`$, we have $`n-j\ge h(A-1)+1\ge A`$. Hence the logarithm of the total factor is bounded by

```math
\log\!\left(1+\frac{1}{n-j}\right)+\frac{2e}{A}
 \le \frac{2e+1}{A}\le \frac{1}{L+1}
 <\log\!\left(1+\frac1L\right)
 \le\log\!\left(1+\frac{1}{L-j}\right).
```

The strict inequality follows by integrating $`1/x`$ from $`L`$ to $`L+1`$. It follows that $`j(n-j)c_j^2>(j+1)(n-j+1)c_{j-1}c_{j+1}`$ on every positive interior triple. The other inequalities follow from interval support. Complementing the colors preserves the denominator since $`\binom nj=\binom n{n-j}`$, which completes the theorem. For the simpler general threshold, use $`e\le h(b-1)`$ and $`L+1\le3b`$. For a forest, $`e\le b-1`$ and $`L+1\le2b+1`$, so $`(2e+1)(L+1)\le(2b-1)(2b+1)<4(b+1)^2`$.

## A finite reduction for a fixed caterpillar spine

Fix a path of $`m`$ spine vertices. At each position prescribe zero leaves, one leaf, or a variable cluster of at least two leaves. Suppose every caterpillar admitting a spine shorter than $`m`$ has ultra-log-concave ordinary counts at its actual order. This hypothesis holds when $`m`$ is the first spine length at which such an inequality can fail. Let $`h`$ denote the initial number of variable clusters and $`b_0`$ the number of spine vertices plus the prescribed single leaves. Every counterexample on this pattern then has order bounded by

```math
n+h+1\le (b_0+h+1)\prod_{j=1}^{h}(4j+2).
```

At an intermediate stage fix the sizes of some clusters and include their leaves in the base graph, now of order $`b`$. Suppose $`j>0`$ clusters still vary. Deleting those $`j`$ hubs leaves components admitting shorter spines. Each remaining distinguished hub has at most two neighbors in the base graph, so $`e\le2j`$. If every remaining multiplicity were at least $`(4j+1)(b+j+1)`$, the theorem would give ultra-log-concavity. In a counterexample at least one cluster has smaller size. Fix that size and add those leaves to the base. With new order $`b'`$ we have $`b'+h+1\le(4j+2)(b+h+1)`$, using $`j\le h`$. Iterating and taking the empty product to be one proves the bound. Thus only finitely many leaf counts need testing at a first failing spine length. The reduction assumes ultra-log-concavity for the shorter spines.

## Finite checks

The accompanying program enumerates every labeled simple base graph on one to four vertices and every nonempty set of hubs. It obtains conditional counts by replaying the ordinary forcing rule, checks both inequalities for a single new mark using the external degree $`\delta_v`$, and compares the all-marked layer with the component formula. It also specializes equal and very unequal cluster sizes and checks the inequalities using the enlarged order $`n`$. Run `python checks/check_large_leaf_clusters.py` from the topic directory. The run covers 1,023 graph and hub-set pairs, 83,652 conditional initial sets and 4,885 weighted specializations. [Reproduction script](checks/check_large_leaf_clusters.py)
