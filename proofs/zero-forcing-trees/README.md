# Zero forcing on trees and caterpillars

**English** · [简体中文](README.zh-CN.md)

For a finite nonempty tree $`T`$ on $`n`$ vertices, let $`z_k(T)`$ count the $`k`$-element initial sets that turn every vertex blue under the zero forcing rule. A blue vertex with exactly one white neighbor can force that neighbor to become blue. The initial set may be disconnected.

Newton and Brimkov asked whether the ordinary zero forcing counts are weakly unimodal for every tree. The following results cover several infinite families and give an exact recurrence for every caterpillar. [Newton–Brimkov, Section 3](https://arxiv.org/html/2611.11352v1#S3)

- **Caterpillars with sufficiently long spines.** There is an absolute threshold on the number of spine vertices above which the counts are weakly unimodal. Leaf counts can vary independently at all spine vertices. After a spine edge is cut, the two peak indices sum to within an absolute constant of the original peak index. [Theorem and proof](long-spines.md)
- **Leaf-augmented skeleton trees.** Start with any finite nonempty tree $`H`$ and attach $`a_v\ge0`$ new leaves to each vertex $`v`$. If the vertices of $`H`$ with $`a_v=0`$ are pairwise nonadjacent, then $`(z_k(T)/\binom nk)_{k=0}^n`$ is log-concave. In particular $`(z_k(T))`$ is weakly unimodal. [Proof](matroid.md)
- **Double brooms.** Join two vertices bearing at least two leaves each by a path of any length. The counts divided by the corresponding binomial coefficients are log-concave. [Counting formula](broom.md) · [Ultra-log-concavity and exact certificate](broom-ulc.md)
- **Subdivisions and leaf counts.** Every sufficiently large subdivision of a fixed finite simple graph has weakly unimodal counts, however the new vertices are distributed among its edges. For $`n`$-vertex trees with $`o(\sqrt n/\log n)`$ leaves, the counts are eventually weakly unimodal. In particular, for each fixed leaf bound, at most finitely many isomorphism types can violate unimodality. [Multiple-edge theorem and tree corollaries](multiple-subdivisions.md) · [Explicit single-edge bound](subdivision.md)
- **Caterpillars with sparse branching.** With $`M`$ degree-two vertices and $`b`$ vertices of degree at least three, the counts are eventually weakly unimodal if $`M\to\infty`$ and $`b=o(\sqrt M/\log M)`$. The number of leaves directly attached to each branch vertex is unrestricted. [Proof](sparse-branching.md)
- **Short chains of four-vertex gaps.** For three to five hubs, each bearing at least two leaves, with exactly four degree-two vertices between neighboring hubs, the size counts are ultra-log-concave. [Proof and symbolic certificate](four-gap-short-chains.md)
- **All caterpillars.** A three-state polynomial recurrence counts ordinary zero forcing sets for any caterpillar. A further normalized log-concavity result holds when the gaps between consecutive branching positions satisfy the conditions in the proof. [Recurrence and gap theorem](caterpillar.md)

The general tree question remains open. For caterpillars the remaining spine lengths are bounded, but even a fixed short spine admits unbounded leaf counts. A theorem about connected initial sets concerns a different counting problem. [Mukherjee–Ray, *On the connected zero forcing polynomial of finite trees*](https://arxiv.org/abs/2611.10985)

The [reproducibility guide](checks/README.md) describes finite checks. The proofs establish the stated infinite families.

## Further results

- [Long chains with bounded gaps](bounded-gaps.md)
- [Caterpillars with bounded weak segments](weak-segments.md)
- [Large leaf clusters](large-leaf-clusters.md)
- [Computer-assisted proof for short segments](fourteen-vertex-segments.md)
