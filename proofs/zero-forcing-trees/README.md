# Zero forcing on trees and caterpillars

**English** · [简体中文](README.zh-CN.md)

For a finite nonempty tree $T$ on $n$ vertices, let $z_k(T)$ count the $k$-element initial sets that turn every vertex blue under the zero forcing rule. A blue vertex with exactly one white neighbor can force that neighbor to become blue. The initial set may be disconnected.

Newton and Brimkov asked whether $(z_k(T))_{k=0}^n$ is weakly unimodal for every tree. The following partial results establish the conclusion for two families and give an exact recurrence for every caterpillar. [Newton–Brimkov, Section 3](https://arxiv.org/html/2611.11352v1#S3)

- **Leaf-augmented skeleton trees.** Start with any finite nonempty tree $H$ and attach $a_v\ge0$ new leaves to each vertex $v$. If the vertices of $H$ with $a_v=0$ are pairwise nonadjacent, then $(z_k(T)/\binom nk)_{k=0}^n$ is log-concave. In particular $(z_k(T))$ is weakly unimodal. [Proof](matroid.md)
- **Double brooms.** Join two vertices bearing $a,b\ge2$ leaves by a path with any number $q\ge0$ of internal degree-two vertices. Their ordinary zero forcing coefficients are log-concave and weakly unimodal. [Proof](broom.md)
- **Long edge subdivisions.** In any finite simple graph with $s\ge2$ vertices, replacing an edge by a path with $q\ge100(s+2)^2$ new internal vertices yields a graph whose ordinary zero forcing coefficients are weakly unimodal. [Proof](subdivision.md)
- **All caterpillars.** A three-state polynomial recurrence counts ordinary zero forcing sets for any caterpillar. A further normalized log-concavity result holds when the gaps between consecutive branching positions satisfy the conditions in the proof. [Recurrence and gap theorem](caterpillar.md)

The general tree question and the unimodality question for arbitrary caterpillars remain open. A theorem about connected initial sets concerns a different counting problem. [Mukherjee–Ray, *On the connected zero forcing polynomial of finite trees*](https://arxiv.org/abs/2611.10985)

The [reproducibility guide](checks/README.md) describes finite checks. The proofs establish the stated infinite families.
