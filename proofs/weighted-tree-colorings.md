# When does the path minimize weighted proper colorings?

**English** · [简体中文](weighted-tree-colorings.zh-CN.md)

Give each of $`q\ge3`$ colors a positive weight $`w_i`$. A proper coloring assigns different colors to adjacent vertices. Its weight is the product of the weights of the assigned colors, one factor per vertex. Write $`Z_T`$ for the sum of these products over all proper colorings of a tree $`T`$. The question asks whether $`Z_T\ge Z_{P_n}`$ for every tree on $`n`$ vertices. For positive integer weights, this counts homomorphisms to the complete multipartite graph with part sizes $`w_1,\ldots,w_q`$. The inequality for all positive real weights follows from the integer case by homogeneity and continuity. The general question remains open in these results. [Galvin et al., Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)

## Three-layer subdivisions and rooted trees of arbitrary height

Choose a root at distance at most three from every vertex of the base tree. Replace each edge entering a given depth by a path of the same positive odd length. The length may differ across depths. Every resulting tree satisfies the comparison with the path of the same order. Alternatively, let edges draw lengths independently, using a separate finitely supported law on positive odd integers at each depth. If the sampled tree $`T'`$ has $`L`$ edges, then $`\mathbb E Z_{T'}\ge\mathbb E Z_{P_{L+1}}`$. At unequal weights both comparisons are strict for a nonpath base. A path base or equal weights give equality. [Three-layer subdivision theorem](weighted-tree-colorings-three-layers.md)

Suppose the successive distance layers from a root have widths $`r,s,t`$, each for a positive odd number of layers, with $`2\le r\le s\le t`$. Every such tree satisfies the path comparison. Vertices at the same depth may have different numbers of children, and the diameter can be arbitrarily large. [Three intervals of constant width](weighted-tree-colorings-three-layers.md)

For two rooted trees of the same order and arbitrary height, a system of linear constraints can certify a comparison at each fixed root color. One application covers every tree in which layers $`2j-1`$ and $`2j`$ each contain $`2^j`$ vertices for $`1\le j\le k`$. The bipartition sizes differ by one, and every nonpath has strictly greater weight than its same-order path at unequal weights. [Rooted comparison and equality](weighted-tree-colorings-rooted-comparison.md)

## Trees of diameter at most six and a bipartition criterion

For any positive real weights on three or more colors, every tree of diameter at most six has total coloring weight at least that of the path on the same number of vertices. At unequal weights every nonpath gives strict inequality. The order, vertex degrees and multiplicities of equal weights are unrestricted. [Diameter six and equality](weighted-tree-colorings-diameter-six.md) · [The odd-order diameter-five proof](weighted-tree-colorings-diameter-five-all.md)

For a tree with bipartition sizes $`a\ge b`$, the same conclusion holds at any diameter if $`4a\ge5b+2`$. Any remaining candidate must have diameter at least seven and $`4a\lt 5b+2`$. [Bipartition criterion](weighted-tree-colorings-bipartition.md)

The comparison also holds after replacing every edge of a base tree of diameter at most six by a path of the same positive integer length. If the edge lengths are drawn independently from one finitely supported distribution on positive odd integers, let $`L`$ be their sum and $`T'`$ the subdivided tree. Then $`\mathbb E Z_{T'}\ge\mathbb E Z_{P_{L+1}}`$. The expectation inequality is strict for nonpath base trees at unequal weights. [Subdivision proof](weighted-tree-colorings-diameter-six.md)

Two results extend this comparison to trees of unbounded diameter. An even-order tree satisfies it if there is a vertex from which the sizes of the successive nonempty distance layers, starting at distance one, never decrease. In addition, take any tree already known to satisfy the comparison for every positive palette. Replace each vertex by a copy of the same path, choose the same marked vertex in each copy, and join the marks along the original edges. The resulting tree also satisfies the comparison, and the operation may be repeated with a different marked path at each step. [Distance layers](weighted-tree-colorings-layer-widths.md) · [Marked path substitution](weighted-tree-colorings-marked-paths.md)

## Finite tests for any number of colors

Fix every color and its positive weight. If some tree satisfies $`Z_T<Z_{P_n}`$, a tree with $`n\le10^{270}`$ does so at these weights, including every original multiplicity. The same order bound holds for a nonpath with $`Z_T\le Z_{P_n}`$ at unequal weights, if one exists. [Order bound at the original weights](weighted-tree-colorings-same-palette-order.md)

Allowing a change of palette gives simultaneous bounds $`n\le10^{270}`$ and $`3\le q<10^{292}`$ for either kind of failure. Here $`q`$ counts individual colors, so two colors of the same weight count twice. An exact tie at unequal weights, if one exists, also occurs within both bounds when the palette may change. Enumerating the bounded trees and applying real quantifier elimination gives separate decisions for minimality and for strictness. Neither test has been run. [Unrestricted finite decision](weighted-tree-colorings-unrestricted-decision.md)

For each tree of order $`n`$ it suffices to test at most $`\max\{2,\lfloor(n-1)/2\rfloor\}`$ distinct positive weight values. Each value has a positive integer multiplicity, and their sum is the number of colors. [Reduction of the number of distinct weights](weighted-tree-colorings-weight-classes.md)

## Which trees are covered?

**Reflection at an odd connector.** Suppose exactly one segment between successive branching vertices has odd length. Let $`s_i`$ count the vertices in each branch growing out from either endpoint of this segment, excluding the endpoint. If $`S=\sum_i s_i`$ is even and $`2\sum_i s_i^2\le S^2`$, the tree strictly exceeds its same-order path at unequal weights. The branches may have any number of branching vertices. [Reflection and the depth criterion](weighted-tree-colorings-odd-connector-reflection.md)

For an even-order nonpath, the same comparison holds whenever the unique odd connector contains a central edge of a longest path. There is also a sufficient condition with arbitrary connector lengths. Delete a central edge of a longest path and root each side at its endpoint. If all child subtrees at each branching point are isomorphic as rooted trees, the comparison holds. When the longest path has even length, either edge along it incident to its middle vertex can serve as the central edge. [Central-edge theorem](weighted-tree-colorings-odd-connector-reflection.md#3-size-reflection-and-the-center-edge)

**All trees with at least $`10^{82}`$ leaves.** For every $`q\ge3`$ and every unequal positive weight vector, each such tree has strictly greater weight than its equal-order path. If the weights take $`s`$ distinct values and admit a counterexample to minimality or strict minimality, a smallest one has at most $`1+(s-1)(2\cdot10^{82}-3)`$ vertices. For each fixed number of colors $`q`$, a finite list of trees and real quantifier elimination therefore decide both universal statements. The enumeration has not been performed. [Leaf bound and finite decision procedure](weighted-tree-colorings-finite-decision.md)

**All trees through order eight.** At any positive weights the path minimizes among all trees with $`n\le8`$, and among all trees with at most two branching vertices and $`n\le12`$. In both classes every nonpath has strictly greater weight at unequal weights. The eight-vertex proof uses an inequality for a tree $`T`$ obtained by attaching rooted trees along a path of odd edge length. Write $`R(T)=Z_T/Z_{P_{|T|}}`$. Replacing each attachment by $`g\ge2`$ copies at its original vertex gives $`R(T_g)\ge R(T)^g`$, strictly if there is at least one attachment and the weights are unequal. [Replication theorem and the small-order proofs](weighted-tree-colorings-odd-path-replication.md)

**Two more weight regions cover every tree.** Order the weights as $`w_1\ge\cdots\ge w_q>0`$. If $`\sum_{i\ge3}w_i\le10^{-67}w_2`$, or if $`w_1\ge10^{20}\sum_{i\ge2}w_i`$, the path is the unique minimizer at every order. Both sufficient bounds are independent of the number of colors. [Two-color boundary proof](weighted-tree-colorings-two-color-boundary.md) · [Absolute dominant-color threshold and long path segments](weighted-tree-colorings-dominant-color.md) · [Short-tree counting estimates](weighted-tree-colorings-dominant-color-defects.md)

- **A weight condition for every tree.** Let $`X=\max_i w_i`$. If $`\sum_i w_i/(X+w_i)\ge1`$, the path minimizes the partition function at every order. For weights 10, 5 and 2 the three terms are one half, one third and one sixth, giving equality in the hypothesis. Any counterexample must have a unique largest weight exceeding the sum of all the others, and the displayed sum must be strictly below one. [All-tree theorem and proof](weighted-tree-colorings-perron.md)
- **A tree condition for all positive weights.** If every vertex of degree at least three lies in the same bipartition class, the path is a minimizer. Equivalently, every pair of branching vertices is an even distance apart. There may be arbitrarily many branching vertices. [Branching vertices in one bipartition class](weighted-tree-colorings-branch-parity.md)
- **At most two branching vertices.** If the colors have at most five distinct weights, the path is a minimizer. The multiplicities, branching degrees, connector length and arm lengths are arbitrary. [Five-weight theorem](weighted-tree-colorings-five-values.md)

All three statements hold at every order. Unequal weights make the path the unique minimizer up to isomorphism. With equal weights all trees of the same order have the same value.

## Two branching vertices

A branching vertex has degree at least three. When there are exactly two, the path between them is the connector. Each path from a branching vertex to a leaf away from the connector is an external arm. All lengths count edges. The earlier reductions below also give proofs for particular arm patterns and short certificates for four colors.

| Assumptions | Path comparison |
| --- | --- |
| Any number of colors. The connector has odd length, each external arm length occurs at least twice across the two ends combined, and the sum of all external arm lengths is even. | The inequality holds for any allocation of these arms between the two ends. [Endpoint association and proof](weighted-tree-colorings-endpoint-association.md) |
| At most four **distinct values** among the color weights, with any positive number of colors having each value. The branching degrees are $`(3,D)`$ for any $`D\ge3`$, or $`(4,4)`$. | The inequality holds for every connector length and all external arm lengths. [Analytic proof](weighted-tree-colorings-four-values.md) |
| Exactly **four colors**, and at most fourteen leaves. | The inequality holds for every tree with at most two branching vertices, of any order. [Reduction and integer certificate](weighted-tree-colorings-fourteen-leaves.md) |

In each row every covered nonpath has strictly larger $`Z_T`$ than its path when the weights are not all equal. When all colors have the same weight $`c`$, every tree has value $`q(q-1)^{n-1}c^n`$. The distinction between the last two rows matters, for example, if five colors have weights $`1,1,2,3,4`$. The degree theorem applies at these weights, whereas the fourteen-leaf certificate computes with four individual colors.

For exactly four distinct weight values, any smallest nonpath failure among trees with at most two branching vertices would have adjacent centers, one carrying $`m\ge4`$ arms of length two and the other carrying an odd number $`k\ge3`$ of arms of length three, with $`\gcd(m,k)=1`$. Here one first minimizes the number of vertices and then the number of leaves. Removing common arms and dividing out a common multiplicity give the reduction to two connector lengths. A strict graft to a leaf eliminates the three-edge connector. [Arm reductions](weighted-tree-colorings-fourteen-leaves.md) · [Three-edge graft](weighted-tree-colorings-three-edge-graft.md)

## Other proved cases

- At fixed positive unequal weights, a leaf bound and a recurrence reduce the all-tree question to a finite set of trees. For fixed $`q`$, the path strictly minimizes throughout an order-independent punctured neighborhood of equality. [Leaf bound and finite criterion](weighted-tree-colorings-leaf-bound.md)
- With at most two distinct weight values, the path minimizes over all trees. With three colors, it minimizes over all trees having at most two branching vertices. [Two weight values](weighted-tree-colorings-two-levels.md) · [Three colors](weighted-tree-colorings-three-colors.md)
- Earlier two-center arguments cover two trivalent centers, uniform arm lengths under the stated parity condition, and a four-color certificate for degrees $`(4,3)`$. [Trivalent centers](weighted-tree-colorings-odd-bridge.md) · [Equal arms and adjacent centers](weighted-tree-colorings-equal-arms.md) · [Four colors and degrees 4 and 3](weighted-tree-colorings-four-colors.md)
