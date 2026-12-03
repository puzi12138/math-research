# Comparing weighted colorings by a linear condition on two rooted trees

**English** · [简体中文](weighted-tree-colorings-rooted-comparison.zh-CN.md) · [Overview](weighted-tree-colorings.md)

Let $`T,U`$ be rooted trees on $`n`$ vertices, let $`P_n`$ be the path on $`n`$ vertices, and write $`\operatorname{ch}(v)`$ for the children of $`v`$. Give each of $`q\ge3`$ color labels a positive real weight $`w_i`$, allowing repeated values. The partition function $`Z_T`$ sums the products of the vertex weights over all proper colorings of $`T`$. The transfer matrix $`A_{ij}=w_j{\bf1}_{i\ne j}`$ sends a conditional weight vector from child to parent. A fixed-root-color weight omits the root's own weight.

**Theorem.** Suppose there are numbers $`m_{v,u}\ge0`$ for $`v\in T,u\in U`$, zero at different depths. Each row and column sums to one. For every edge from $`v`$ to its child $`c`$ in $`T`$, and every $`u`$ at the depth of $`v`$, assume

**(1)**

```math
\sum_{d\in\operatorname{ch}(u)}m_{c,d}=m_{v,u}.
```

For every fixed root color, the conditional weight in $`T`$ is at least the conditional weight in $`U`$. In particular $`Z_T\ge Z_U`$ for every positive palette. Thus any path-minimization theorem for $`U`$ applies to $`T`$ at the same weights. If $`q\ge3`$, the weights differ, and the comparison for $`U`$ is strict whenever $`U`$ is a nonpath, then the comparison for $`T`$ is strict whenever $`T`$ is a nonpath.

Conditions (1) form a linear feasibility problem with at most $`|T||U|`$ variables. The two trees must have equal numbers of vertices at each depth, as follows by summing rows and columns there. The condition is sufficient. Kopparty and Rossman studied the broader problem of comparing graph homomorphism counts. [The Homomorphism Domination Exponent](https://arxiv.org/abs/1004.2485)

## Conditional comparison and equality

Take any nonnegative square matrix $`A`$ with positive row sums. Let $`F_v`$ be the conditional weight of the descendants of $`v`$ in $`T`$, given its color and omitting its own weight. It is the constant vector one at a leaf and otherwise satisfies $`F_v=\prod_{c\in\operatorname{ch}(v)}AF_c`$, with coordinatewise products. For each vertex $`u\in U`$, put $`G_u=\prod_v F_v^{m_{v,u}}`$, omitting factors of exponent zero. Redistribute every child factor using (1). This gives

**(2)**

```math
\begin{aligned}
G_u&=\prod_{d\in\operatorname{ch}(u)}
     \prod_{c\in T_{j+1}}(AF_c)^{m_{c,d}}\\[2pt]
   &\ge\prod_{d\in\operatorname{ch}(u)} A G_d .
\end{aligned}
```

Here $`u`$ is at depth $`j`$, and $`T_{j+1}`$ is the next layer of $`T`$. For each fixed $`d`$, the exponents over $`c`$ sum to one, so Hölder in each row gives the inequality. If $`u`$ is a leaf, (1) forces every $`v`$ with $`m_{v,u}\gt 0`$ to be a leaf as well. Induction from the leaves bounds $`G_u`$ below by the conditional message of $`u`$ in $`U`$. Each tree has just its root at depth zero. This proves the conditional comparison. Summing with the same root weights proves the partition-function inequality. For a matrix with zero rows, take a limit after adding a positive constant to its entries.

For the proper-coloring matrix with $`q\ge3`$, a given feasible $`m`$ also gives an equality test at the specified weights. The two partition functions agree exactly when, in every nonroot column $`d`$, the messages $`F_c`$ with $`m_{c,d}\gt 0`$ are pairwise proportional. Proportional messages give equality in every row. Conversely, for two nonproportional positive messages choose two coordinates on which their ratio differs. A row at a third color sees both coordinates and has strict Hölder inequality. All subsequent products are positive and each column of $`A`$ has a positive entry, so the strict coordinate survives in the sum over the root color.

For the strict path comparison, only the case where $`U`$ is a path and $`T`$ is a nonpath needs further proof. The level sizes of a path rooted at an interior point start with layers of width two and can then drop to one. A path rooted at an end has only singleton layers and forces $`T`$ itself to be a path. Choose a deepest nonroot branching vertex $`v`$ in $`T`$. Its layer and the next both have width two, and its two children start paths. The other vertex in its layer is a leaf. Each of the two corresponding vertices $`u\in U`$ has a unique child $`d`$. Both children $`c`$ of $`v`$ satisfy $`m_{c,d}=m_{v,u}`$. Summing over both entries in column $`d`$ gives $`m_{v,u}=1/2`$, and the other half comes from the leaf in the column of $`u`$. Thus the two messages combined by Hölder in forming $`A G_u`$ are $`M_aM_b`$ and $`{\bf1}`$, where $`M_j=A^j{\bf1}`$ and $`a,b\ge1`$ are the two arm lengths. Positive-length path messages strictly decrease across unequal weights. A third-color row sees two such colors, so Hölder is strict in that row. All products are positive, and a strict coordinate survives successive transfers and final summation. This proves $`Z_T\gt Z_{P_n}`$. At equal weights $`c`$, every $`n`$-vertex tree has partition function $`q(q-1)^{n-1}c^n`$. [Ordering of path messages](weighted-tree-colorings-branch-parity.md)

## A check using descendant counts

For any depth $`j`$ and integer $`k\ge0`$, the number of descendants of $`u`$ exactly $`k`$ levels below is the average, with weights $`m_{v,u}`$, of the corresponding counts for $`v`$ in $`T`$. At $`k=0`$ this is the column sum. For the next level, sum the previous identities over the children of $`u`$, group source children by their parents, and apply (1). The same matrix on a layer must therefore average all of its descendant-count vectors.

For trees of height two this test is exact. Let $`a_v`$ and $`b_u`$ count children of the respective first-layer vertices. At equal layer widths a certificate exists exactly when $`a`$ majorizes $`b`$. Use the doubly stochastic characterization of majorization, $`b=m^{\mathsf T}a`$. For each source leaf at depth two with parent $`v`$, assign mass $`m_{v,u}/b_u`$ to each child of $`u`$ whenever $`b_u\gt 0`$. If $`b_u=0`$ then $`m_{v,u}=0`$ for every $`v`$ with $`a_v\gt 0`$. The resulting leaf columns sum to one, and (1) holds. For example $`(3,0)`$ compares to $`(2,1)`$ with diagonal entries $`2/3`$ in the first-layer matrix and off-diagonal entries $`1/3`$. Each source leaf assigns mass $`1/3`$ to each target leaf.

## All rooted trees with the level sizes of a marked path

For a path $`U`$ with its root at the midpoint and two arms of equal length, every tree $`T`$ with the same rooted level sizes admits (1), using the uniform matrix on each layer. If the two path arms have unequal lengths and $`T`$ is a nonpath, (1) is infeasible. The two children of the deepest fork each send half their mass to each target ray. Beyond this fork and up to the end of the shorter target ray, the source levels have width two and there is no more branching. Each vertex in a preceding level has one successor, so the two half-masses persist. Where the short target ray ends, (1) would require zero mass in its column for any source vertex with a child. One source vertex does continue there, with half its mass in that column.

For proper colorings the fixed-root-color comparison holds for every such pair. Choose a deepest nonroot fork $`v`$ and the leaf $`z`$ at its depth. Their last common ancestor $`y`$ is joined to them by two unbranched paths of the same positive length $`l`$. Together these paths exhaust every intermediate layer. The two child arms of $`v`$ are paths of lengths $`b,c\ge1`$. Detach the first vertex of the $`c`$-arm from $`v`$ and reattach it to $`z`$. Given color $`i`$ at $`y`$, the two branches contribute $`M_l(i)[A^l(M_bM_c)]_i`$ before the move and $`(A^lM_b)_i(A^lM_c)_i`$ after it. Their difference is

**(3)**

```math
\begin{aligned}
\Delta_i&=M_l(i)^2\,\operatorname{Cov}_{\nu_i}(M_b,M_c)\ \ge0,\\[2pt]
\nu_i(j)&=(A^l)_{ij}/M_l(i).
\end{aligned}
```

Both messages strictly decrease across unequal weights, and every off-diagonal entry of $`A^l`$ is positive. A row indexed by a third color therefore gives positive covariance whenever two weights differ. The move retains every level size, keeps a tree of the same order and removes one nonroot fork. Iteration gives exactly the marked path $`U`$. The coordinatewise inequality propagates along the path from $`y`$ to the root. Each transfer preserves at least one strict coordinate. Summation against any positive external root factor therefore gives strictness for a nonpath at unequal weights.

Consequently a marked path attached to the rest of a tree only at its mark can be replaced by any rooted tree with that marked path's level sizes. The replacement can only increase $`Z`$, and the increase is strict for a nonpath replacement at unequal weights. In particular, in a proved marked-path substitution one may independently choose a different rooted tree at every replaced vertex, provided it has the prescribed level sizes. The outside edges still join the roots, and summing one block at a time proves the claim. [Marked path substitution](weighted-tree-colorings-marked-paths.md)

## Constructing a comparison tree

Partition the vertices of $`T`$ at each depth into classes. Give the root its own class. All parents of vertices in a given class $`D`$ must belong to the same class $`C`$. If every ratio $`|D|/|C|`$ for such a pair is an integer, build $`U`$ by giving each vertex of type $`C`$ exactly $`|D|/|C|`$ children of type $`D`$, for every child type separately. Induction gives the prescribed class sizes. The resulting rooted tree is unique up to a type-preserving isomorphism. Put $`m_{v,u}=1/|C|`$ for equal types $`C`$, and zero otherwise. These numbers satisfy (1).

In particular take each depth as one class. If the successive ratios are integers, the comparison tree has the same number of children at every vertex of each depth. If its branching vertices all have depths of the same parity, its path comparison is already proved for every palette. A root of degree at least three counts as a branching vertex of depth zero. This gives strict comparison for the original nonpath with unrestricted allocations of children inside its layers. [Even-distance theorem](weighted-tree-colorings-branch-parity.md)

For example, prescribe widths $`n_{2j-1}=n_{2j}=2^j`$ for $`1\le j\le k`$. Every such rooted tree qualifies. In $`U`$ the root has degree two, vertices at odd depths each have one child, and the nonroot branching vertices all have even depth. The tree has order $`2^{k+2}-3`$ and bipartition sizes $`2^{k+1}-1`$ and $`2^{k+1}-2`$. For $`k\ge2`$ the original tree can have adjacent branching vertices and diameter $`4k`$. Give each root neighbor one child, then give each of the two depth-two vertices two children. Among the two vertices at depth three on one root side, assign two children to one and none to the other. On the other side assign one child to each, and use the uniform counts afterwards. Two root directions then reach depth $`2k`$. Thus the comparison applies to odd-order trees of arbitrarily large diameter and bipartition difference one.
