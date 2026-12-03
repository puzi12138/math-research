# Well-forced trees and matroids of successful white sets

**English** · [简体中文](well-forced-trees.zh-CN.md) · [Zero forcing results](README.md)

Let $`T`$ be a finite nonempty tree. A blue vertex with exactly one white neighbor may turn that neighbor blue. An initial blue set succeeds if such forces can color the whole tree blue. We count all successful initial blue sets, including disconnected ones. A *successful white set* is the complement of a successful blue set. Removing white vertices preserves success, since a forcing sequence may skip targets that are already blue.

**Theorem.** The successful white sets are exactly the independent sets of a matroid on $`V(T)`$ if and only if all inclusion-minimal successful blue sets have the same size. Trees with this property are called *well-forced*. The matroid has both a graphic representation and a transversal representation, each using the original tree vertices as labels.

Write $`n=|V(T)|`$, and let $`z_k`$ count the successful blue sets of size $`k`$. For every well-forced tree, the published strong Mason theorem gives **ultra log-concavity of order $`n`$**. That is, for $`1\le k\lt n`$,

```math
\left(\frac{z_k}{\binom{n}{k}}\right)^2
\ge
\frac{z_{k-1}}{\binom{n}{k-1}}\,
\frac{z_{k+1}}{\binom{n}{k+1}} .
```

Indeed, the independent sets of white size $`j`$ are counted by $`z_{n-j}`$, and the binomial denominator is invariant under this reversal. The white sizes run from zero to the matroid rank without gaps. The ordinary counts are therefore strictly log-concave in the interior of their positive support and weakly unimodal. [Anari, Liu, Oveis Gharan and Vinzant, strong Mason theorem](https://arxiv.org/abs/1811.01600)

## One force at a vertex with several leaf neighbors

Choose a vertex $`v`$ and a set $`L`$ of at least two of its leaf neighbors. Each component $`H_i`$ of $`T-(\{v\}\cup L)`$ attaches to $`v`$ at a unique vertex $`x_i`$. For an initial white set $`W`$, put $`W_i=W\cap V(H_i)`$. Call $`W_i`$ self-sufficient if its complement in $`H_i`$ can force all of $`H_i`$ using just that tree. A leaf neighbor omitted from $`L`$ is a one-vertex component.

**One-force lemma.** The initial color of $`v`$ is free. The white set $`W`$ succeeds exactly when both conditions hold.

1. Each $`W_i\setminus\{x_i\}`$ is self-sufficient.
2. The number of white leaves in $`L`$, plus the number of components in which $`W_i`$ is not self-sufficient, is at most one.

Two white leaves in $`L`$ block one another, since only $`v`$ can force either. Otherwise a spare blue leaf can color $`v`$ at once if needed. A vertex can force at most once, because all its neighbors are blue immediately afterward. In a successful sequence that one force from $`v`$ can reach a white leaf or enter a component at its $`x_i`$. Projecting the sequence to each component gives internal success there, with the target of the entering force colored blue in advance when needed.

Conversely, color $`v`$ blue with a spare leaf and finish every self-sufficient component. Its only outside neighbor is already blue, so its internal sequence is legal. If one white leaf remains, $`v`$ can force it. If one component still needs help, its root $`x_i`$ is white and every other neighbor of $`v`$ is blue. Force $`x_i`$ and finish that component by the first condition. This includes the case with no components.

## Sizes of inclusion-minimal blue sets

Let $`\mathcal Z(T)`$ be the set of sizes of inclusion-minimal successful blue sets, and $`\mathcal W(T)`$ the set of sizes of inclusion-maximal successful white sets. Let $`\delta(T)=\max\mathcal Z(T)-\min\mathcal Z(T)`$. In the setting of the lemma we have

```math
\begin{aligned}
\mathcal W(T)&=2+\sum_i\mathcal W(H_i),
\\ \mathcal Z(T)&=|L|-1+\sum_i\mathcal Z(H_i),
\\ \delta(T)&=\sum_i\delta(H_i).
\end{aligned}
```

Each set sum takes one size from every component. The empty sum is $`\{0\}`$. For the choice of all leaf neighbors, the blue formula also follows from Grood and coauthors' description of the minimal sets. [Grood et al., Observation 2.11 and Theorem 2.12](https://arxiv.org/html/2312.14298v1#S2.SS3)

Every maximal white set contains $`v`$, whose color is free. If it contains a leaf of $`L`$, that leaf needs the unique force and each $`W_i`$ must be maximal in $`H_i`$. Conversely, any choices of these maximal sets, together with $`v`$ and one leaf, give a maximal white set. This realizes every size in the first sum.

If it contains no leaf of $`L`$, exactly one component $`H_j`$ must need help, since otherwise a leaf could be added. In that component $`W_j\setminus\{x_j\}`$ is maximal successful. Adding back $`x_j`$ gives the unsuccessful $`W_j`$. Any other successful one-vertex extension would give an extension of the original white set using the same force at $`x_j`$. All other $`W_i`$ are maximal as well. The two extra whites are now $`v`$ and $`x_j`$. Taking complements proves the second identity, and taking the extremes proves the third.

In particular, when $`\delta(T)=1`$, exactly one component has span one and all others are well-forced. Repeating the reduction with all leaf neighbors along the unique span-one component ends at a tree of span one with no vertex adjacent to two leaves.

## Two representations of the same matroid

For a well-forced tree on more than two vertices, the classification of Grood, Haas, Jacob, King and Nasserasr gives a vertex $`v`$ with at least two leaf neighbors. On taking all of them as $`L`$, every remaining component is well-forced. This supplies the induction for the two constructions below. [Published classification](https://doi.org/10.1007/s00373-024-02827-z) · [Proposition 3.7 and Theorem 3.8](https://arxiv.org/html/2312.14298v1#S3.SS2)

**Matching to slots.** A transversal matroid consists of the subsets that can be matched to distinct slots. The one-vertex tree gets no slots. The two vertices of the two-vertex tree share one slot. At an induction step take the disjoint union of the component slots, retaining all old assignments. Add one shared slot accessible to every leaf in $`L`$ and every $`x_i`$, and one private slot for $`v`$. A matching may assign one white leaf or one component root to the shared slot. All remaining white vertices must match within their own component, apart from $`v`$ with its private slot. This is precisely the one-force lemma.

**Forests of a labeled graph.** Use one edge per vertex of $`T`$. A loop represents the one-vertex tree, and two parallel edges represent the two-vertex tree. Inductively, take disjoint representing multigraphs for the components. In the graph for $`H_i`$, let the edge labeled $`x_i`$ have endpoints $`u_i,w_i`$. Set $`s_i=u_i`$, introduce a new vertex $`t_i`$, and move the $`u_i`$ end of this edge to $`t_i`$. Now $`x_i`$ is pendant. The selected edges in this branch form a forest exactly when $`W_i\setminus\{x_i\}`$ was a forest in the old graph.

Within such a forest, the selected edges join $`s_i`$ to $`t_i`$ exactly when $`x_i`$ is selected and $`u_i,w_i`$ were connected by the other selected edges. This says exactly that $`W_i`$ contained a cycle in the old graph. An old loop is covered by the path of length zero between its coincident ends.

Identify all $`s_i`$ at one vertex $`s`$, and all $`t_i`$ at a distinct vertex $`t`$. Create these two vertices directly if there are no components. Add one $`st`$ edge labeled by each leaf of $`L`$ and a bridge in a separate component labeled by $`v`$. Internally acyclic branches meet only at $`s,t`$. A cycle exists precisely when at least two branches or leaf edges provide selected paths from $`s`$ to $`t`$. Each such path uses one force in the lemma. This proves the graphic representation.

Conversely, all bases of a matroid have the same size. If the successful white sets are its independent sets, their maximal members are its bases. Taking complements proves that $`T`$ is well-forced. This completes the characterization.

## Keeping one exceptional component

Let $`g(T)`$ be the least positive number of graphic matroids on $`V(T)`$ whose common independent sets are the successful white sets. This number is finite. For each inclusion-minimal unsuccessful white set build a graph in which its labels form the only cycle and all remaining labels are bridges. The forests common to these graphs avoid exactly the forbidden sets.

**Proposition.** In the one-force lemma, designate one component $`H_*`$ and suppose every other component is well-forced. Then $`g(T)=g(H_*)`$.

For the upper bound, use each graph for $`H_*`$ in turn in the preceding construction, with fixed graphs for the other components. A failure in a fixed component even after deleting its root gives an internal cycle in every graph. If $`W_*\setminus\{x_*\}`$ fails, some graph sees a cycle wholly within that branch. If deleting $`x_*`$ suffices but $`W_*`$ itself fails, some graph sees a selected $`st`$ path from this branch. All other demands on $`v`$ are detected in every graph, so a conflict of two demands is detected in at least one. Every successful set gives a forest in every graph by the same lemma.

For the lower bound, fix one leaf $`l\in L`$ white and all other vertices outside $`H_*`$ blue. The force from $`v`$ belongs to $`l`$, so a white set $`X`$ in $`H_*`$ succeeds there exactly when $`X\cup\{l\}`$ succeeds in $`T`$. The singleton $`\{l\}`$ is independent in every representing matroid. Contract $`l`$ in each and restrict to $`V(H_*)`$. These operations preserve graphic matroids and give a representation of $`H_*`$ with the same number of graphs.

Thus a span-one tree with a core represented by two graphs retains that representation through every reverse reduction. In particular, $`P_4`$ and $`P_5`$ give examples. On a path a blue endpoint or two adjacent blue vertices suffice, and in their absence no first force is possible. On each of these two paths the maximal unsuccessful blue sets are the two maximal sets of pairwise nonadjacent internal vertices. Their complements give two cycles, one per graph. An endpoint alone and an adjacent internal pair are both minimal successful blue sets, so two graphs are necessary. For a representation by two graphs, ultra log-concavity of order $`n`$ follows from Corollary 1 of Schweitzer's preprint on common independent sets. [Schweitzer, Corollary 1 (preprint)](https://arxiv.org/html/2608.23262v1#S1)

## All trees of radius at most two

**Theorem.** On every tree of radius at most two, the successful white sets are the forests common to two labeled graphs and $`\delta(T)\le1`$. The count $`z_k/\binom{n}{k}`$ is log-concave by Schweitzer's preprint, giving weak unimodality of the ordinary counts. [Schweitzer, Corollary 1 (preprint)](https://arxiv.org/html/2608.23262v1#S1)

Choose $`v`$ within distance two of every vertex. Remove each neighbor that has at least two leaf children, together with those children. The remaining tree consists of $`v`$, a set $`A`$ of direct leaves, and $`r`$ two-edge arms $`v x_i z_i`$.

In the first graph join $`s,t`$ by one edge for each direct leaf and by internally disjoint two-edge paths labeled $`x_i,z_i`$ for the arms. Give $`v`$ a separate bridge. A forest allows at most one direct white leaf or entirely white arm in total. This is exactly the success condition when $`v`$ is given blue. Each such leaf or arm needs a force from $`v`$, and each other arm can finish on its own with $`v`$ blue.

In the second graph make a single cycle with label set

```math
C=\{v\}\cup A\cup\{z_i:1\le i\le r\},
```

and give all other labels bridges. One or two labels form a loop or a pair of parallel edges, respectively. If $`v`$ starts white, a blue direct leaf can force it. A blue far leaf $`z_i`$ can first make $`x_i`$ blue if necessary, and then $`x_i`$ forces $`v`$. If all of $`C`$ is white, the only possible blue vertices are the $`x_i`$, each with two white neighbors. Thus this cycle tests exactly whether the initial coloring can make $`v`$ blue. Together the graphs give the claimed representation of the remaining tree, including the singleton $`\{v\}`$.

If the first graphic matroid has rank $`R`$, every maximal common independent set has size $`R`$ or $`R-1`$. Indeed, a common independent set of size at most $`R-2`$ extends to a basis in the first matroid, providing at least two distinct single-element extensions there. The unique cycle of the second graph can rule out at most one of them. Hence the reduced tree has span at most one.

Restore the removed stars, one at a time. At each restored center use the new leaves as the designated $`L`$. The entire previous tree is the sole component, even if its attachment vertex becomes a leaf. The proposition preserves the number of graphs, and the formula for $`\mathcal W`$ shifts every maximal white size up by two. This proves both assertions for the original tree.

For size bounds on minimal blue sets and for longer arms, see the [criterion for upward-closed families](witness-width.md) and the [spider results](spiders.md). Weak unimodality for all trees and for all caterpillars remains open. [Newton and Brimkov, Question 1](https://arxiv.org/html/2611.11352v1#S3)
