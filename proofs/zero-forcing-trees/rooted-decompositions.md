# Exact cuts of trees and log-concavity for stars attached to a core

**English** · [简体中文](rooted-decompositions.zh-CN.md) · [Zero forcing results](README.md)

A blue vertex can force its unique white neighbor blue. An initial set of blue vertices succeeds if some sequence of forces colors the whole graph. We count ordinary zero forcing sets, allowing disconnected initial sets.

Two consequences of the fact that a vertex can force at most once are proved below. On any tree one can find exactly the edges whose deletion preserves every successful set, and cut all of them at once. On any graph whose inclusion-minimal successful blue sets have size at most two, attaching any number of stars directly to the graph preserves ordinary log-concavity of the size counts. The core can be a path of arbitrary length.

## Which edges split the family?

For a rooted tree write $`F(y)`$ for the polynomial of the successful initial white sets, weighted by $`y^{|W|}`$. The initial blue set is the complement of $`W`$. Define three further polynomials with the same weights.

- $`S`$ counts those successful sets for which a successful order exists with the root never acting as a source.
- $`C=F-S`$ counts the successful sets that require a force from the root in every successful order.
- $`E`$ counts sets that fail in the rooted tree alone but succeed if the root is first colored blue. Their weight still includes the originally white root.

Call a tree edge an *exact cut* if a set succeeds on the tree exactly when its restrictions succeed separately on both components. Root each component at the endpoint of the deleted edge. For the two sides $`A,B`$ the single-bridge identity is

```math
F_T=F_AF_B+S_AE_B+E_AS_B .
```

If both sides are self-sufficient, interleave their internal orders. The added edge can block the next step on a side only when that side's root is blue and the opposite root is white. The two sides cannot be blocked at the same time, and a completed side has a blue root. If a side fails alone, it must receive the bridge force, so its root can be precolored and it is counted by $`E`$. The sending root cannot also act internally. Projecting the sequence onto the sending side gives a successful order counted by $`S`$. Conversely that side can finish without using its root, force across the bridge, and let the other side finish. These are disjoint alternatives for the actual white sets. Since $`S_A(0)=S_B(0)=1`$, the correction vanishes exactly when $`E_A=E_B=0`$. [Single-bridge identity](long-spines.md#global-peaks-and-the-effect-of-cutting-a-spine-edge)

**Theorem.** All exact cuts can be made simultaneously. They give the unique finest partition obtained by cutting tree edges for which success is equivalent to success on every part. The two zero tests $`E=0`$ and $`C=0`$ on each rooted side suffice to find the partition.

To compute the tests, let $`i`$ range over the child subtrees of a root $`v`$. When $`v`$ starts blue, at most one child may need its root precolored, and every other child must succeed alone. These conditions suffice. Finish the self-sufficient children, force the exceptional child root if needed, and complete that subtree. When $`v`$ starts white, at least one of the self-sufficient children must also admit an order counted by $`S_i`$. That child can finish while $`v`$ is white and then force $`v`$. Conversely, the child that first forces $`v`$ has reserved its root's only force for $`v`$. Its internal steps therefore give such an order. It follows that

```math
E=y\left(\prod_i C_i+\sum_i E_i\prod_{j\ne i}C_j\right).
```

Indeed, if precoloring $`v`$ changes failure to success, the originally white $`v`$ had no child able to supply its first blue color. Each self-sufficient child was in $`C_i`$. Furthermore, $`C\ne0`$ exactly when some $`E_i\ne0`$. To see necessity, if all children of a successful set can finish alone, then a blue $`v`$ may refrain from forcing. If $`v`$ starts white, use its supplying child first. For sufficiency, color $`v`$ and every child subtree blue except for a configuration in that $`E_i`$. Success requires $`v`$ to force into this child.

At a leaf, $`C=0`$ and $`E=y`$. Inductively, $`C,E`$ never both vanish. If $`C=0`$, all $`E_i`$ vanish, hence each $`C_i`$ is nonzero and the product in the formula for $`E`$ is nonzero. With these nonnegative coefficients the tests become

```math
E=0\ \Longleftrightarrow\ \#\{i:C_i=0\}\ge2,\qquad
C=0\ \Longleftrightarrow\ \forall i,\ E_i=0 .
```

A subtree removed at an exact cut has $`E=0`$ and $`C\ne0`$ at its attachment. Omitting that child changes neither test at its neighbor. Propagating this statement along the unique path to any other edge preserves both of that edge's tests. Thus the exact cuts remain exact in any order, and the other edges keep their status. For uniqueness, consider any collection of cuts giving a setwise product. For a single edge in that collection, the successful family after cutting it contains the product for the full collection and is contained in the original family, by the bridge identity. Since those outer families agree, the single cut was already exact.

For a caterpillar, read each side of a spine edge from its cut endpoint outward. Use $`0,1,H`$ for a position with zero, one, or at least two attached leaves. A word has $`E=0`$ precisely if it equals $`(10)^j`$ or begins with $`(10)^jH`$ for some $`j\ge0`$. To check this, an absent continuation may be assigned $`E=0,\ C\ne0`$ in the two tests. A leading $`H`$ gives $`E=0`$ by its two leaf children. A leading $`0`$ gives $`E\ne0`$ and has $`C=0`$ exactly when its continuation has $`E=0`$. A leading $`1`$ gives $`C\ne0`$ and has $`E=0`$ exactly when the continuation has $`C=0`$. Hence the prefix $`10`$ can be stripped from the $`E=0`$ test. For example, every seam whose two sides begin $`10H`$ is an exact cut, regardless of the more distant positions.

## Attaching stars directly to a core

**Theorem.** Let $`H`$ be a nonempty finite simple graph in which every inclusion-minimal successful blue set has at most two vertices. Add any number of disjoint stars. Join each new star center by one edge to a vertex of $`H`$, and give it $`a\ge2`$ private leaves. The leaf counts may vary, and several stars may share a host. In the resulting graph $`G`$ the ordinary counts $`z_k`$ satisfy $`z_k^2\ge z_{k-1}z_{k+1}`$ and have interval support. In particular they are weakly unimodal.

At most one private leaf of a star can start white, since two would prevent the first force into either one. A spare blue leaf can thus precolor every star center. If all its leaves start blue, the center can also precolor its host. If one leaf starts white, the center's force is needed for that leaf. Thus the effective blue vertices of the core are the originally blue vertices and the hosts with at least one all-blue leaf set. A successful order projected onto the core succeeds from this effective set, because every host that could receive a force from a star is already included. Conversely, precolor the centers and the eligible hosts, run a successful core order, then finish the white leaves. The original color of each center is free.

Compress each group of private leaves to one position, blue if all its leaves are blue and white if one is white. A core vertex and its compressed positions form one block, effective blue if it contains any blue position. A singleton witness on the core gives a loop on each position in its block. A two-vertex witness gives all edges between the two corresponding blocks. Thus a compressed blue set succeeds precisely when it contains a looped vertex or both ends of an edge. Call such a set *dependent*.

Give a core position weight one and the compressed position of star $`i`$ weight $`1/a_i`$. Let $`D(x)`$ count dependent sets by the number of chosen positions, with each set weighted by the product of its position weights. For $`h`$ attached stars the original blue counting polynomial is

```math
\sum_k z_k x^k
 =x^{\sum_{i=1}^{h}(a_i-1)}(1+x)^h
   \left(\prod_{i=1}^{h}a_i\right)D(x).
```

Each star contributes at least $`a_i-1`$ blue leaves. There are $`a_i`$ choices when its compressed position is white, and one choice, with an extra blue leaf, when it is blue. The factor $`(1+x)^h`$ restores the original colors of the centers.

## Weighted dependent sets

Let the vertices of any graph with possible loops have positive weights $`\lambda_v`$. Write $`d_k`$ for the total product weight of its dependent $`k`$-sets. To prove $`d_k^2\ge d_{k-1}d_{k+1}`$, group the ordered pairs $`(A,B)`$ in both products by their intersection $`I`$ and union $`U`$. Every pair in a group contributes $`\lambda_I\lambda_U`$, where $`\lambda_X=\prod_{v\in X}\lambda_v`$. Put $`|U\setminus I|=2r`$. Compare the number of ordered splits of this remainder of sizes $`r,r`$ with those of sizes $`r-1,r+1`$, in the indicated order. For $`r=0`$ only the balanced product can contribute.

If $`I`$ is already dependent, the comparison is $`\binom{2r}{r}\ge\binom{2r}{r-1}`$. Otherwise, use the induced graph on $`U\setminus I`$ and add a loop at every vertex with a neighbor in $`I`$. Now both sides of a split must be dependent in this graph. For a loopless graph with at least one edge and $`r\ge3`$, Horrocks's Theorem 4.2 places the largest count of subsets with both sides dependent at size $`r`$. The count at size $`r-1`$ is therefore at most the balanced count. When $`r\le2`$ the smaller unbalanced side cannot contain an edge. In an edgeless graph both counts vanish. [D. G. C. Horrocks, *Doubly dependent sets in graphs*, Australasian Journal of Combinatorics 22 (2000), Theorem 4.2](https://ajc.maths.uq.edu.au/pdf/22/ocr-ajc-v22-p105.pdf#page=4)

- If $`r\ge3`$, join each looped vertex to every other vertex and remove all loops. For every subset of size at least two, dependence is preserved. All split sizes under comparison are at least two, so the loopless result applies.
- If $`r=2`$ and at least two vertices have loops, put two designated looped vertices on opposite sides. This gives four ordered balanced splits, and there are at most four splits with a singleton first side. With exactly one loop there is at most one successful singleton first side. If it works, the other three vertices contain an edge. Taking that edge as one side gives a successful balanced split.
- If $`r=1`$, the smaller side of an unbalanced split is empty and cannot be dependent. Graphs on at most one vertex have no interior comparison.

Summing the group inequalities proves log-concavity. When dependent sets exist, their sizes have no gaps by upward closure. Multiplication by $`1+x`$ preserves log-concavity for nonnegative sequences with interval support. Indeed, for the new coefficients $`d_k+d_{k-1}`$ the three-term difference is the sum of $`d_k^2-d_{k-1}d_{k+1}`$, $`d_{k-1}^2-d_{k-2}d_k`$ and $`d_kd_{k-1}-d_{k-2}d_{k+1}`$. The last is nonnegative by the decreasing successive ratios on the positive support, taking coefficients outside it to be zero. The other factors in the formula for $`G`$ shift or scale the counts. This proves the theorem.

On a path a blue endpoint alone or two adjacent blue internal vertices can color the whole path. Every other initial set with no blue endpoint and no adjacent pair has no first force. Thus every path meets the core hypothesis, including the single-vertex path. All attached centers in this theorem are adjacent to the original core. For arbitrary trees and arbitrary caterpillars, weak unimodality remains open.
