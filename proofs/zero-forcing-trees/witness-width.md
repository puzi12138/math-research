# Unimodality from a bound on minimal successful sets

**English** · [简体中文](witness-width.zh-CN.md) · [Zero forcing results](README.md)

Let $`\mathcal A`$ be a nonempty upward-closed family of subsets of an $`n`$-element set. Call an inclusion-minimal member a *witness*. Write $`b_k`$ for the number of members of size $`k`$. A sequence is weakly unimodal if it is nondecreasing up to some index and nonincreasing thereafter.

**Theorem.** Suppose that every witness has size at most $`w`$, where $`w\ge1`$ is an integer. Put $`u=w-1`$. The ordinary counts $`b_0,\ldots,b_n`$ are weakly unimodal whenever

```math
n\ge 2u+\left\lceil\frac{u^2}{4}\right\rceil .
```

Under the same hypothesis, $`b_k^2>b_{k-1}b_{k+1}`$ at every interior index $`1\le k\lt n`$ with $`k\ge\lceil n/2\rceil`$. At arbitrary order $`n`$, the strict inequality still holds at each interior index satisfying

```math
k>u,\qquad u^2(n-k)\lt 4(n+1)(k-u).
```

These conclusions concern the counts themselves. The proof uses the proportion of successful sets in each layer to measure how much one or two deletions can change success. For ordinary zero forcing, a bound on the number of leaves gives a witness bound for every tree. In this application the size index counts initially blue vertices, and initial sets may be disconnected. [Newton and Brimkov, Question 1](https://arxiv.org/html/2611.11352v1#S3)

## One deletion and two deletions

Set $`B_k=\binom nk`$ and $`p_k=b_k/B_k`$. Choose a uniformly random $`(k+1)`$-set $`S`$ and a uniformly random element $`i`$ of $`S`$. Write $`f`$ for the indicator of $`\mathcal A`$. If $`S`$ succeeds, let $`D(S)`$ count its elements whose deletion causes failure. For a failed $`S`$, set $`D(S)=0`$. Every such essential element belongs to every witness contained in $`S`$, so $`D(S)\le w`$. A single deletion produces a uniform $`k`$-set. Upward closure therefore gives

```math
p_{k+1}-p_k=\mathbb E\big[f(S)-f(S\setminus\{i\})\big]
           =\frac{\mathbb E D(S)}{k+1}\ge0 .
```

For $`1\le k\lt n`$, choose a second element $`j`$ uniformly from $`S\setminus\{i\}`$. The mixed difference

```math
f(S)-f(S\setminus\{i\})-f(S\setminus\{j\})+f(S\setminus\{i,j\})
```

has positive value precisely when $`S`$ succeeds and both elements are individually essential. Its value is then one. Since the double deletion produces a uniform $`(k-1)`$-set and $`D(S)(D(S)-1)\le uD(S)`$, taking expectations gives

```math
p_{k+1}-2p_k+p_{k-1}
 \le \frac{\mathbb E[D(S)(D(S)-1)]}{k(k+1)}
 \le \frac{u}{k}(p_{k+1}-p_k).
```

For $`k>u`$ there is a successful $`k`$-set, since some witness has size at most $`w\le k`$. Set $`x=(p_{k+1}-p_k)/p_k`$. The last bound gives $`p_{k-1}/p_k\le 1-(1-u/k)x`$. Completing the square yields

```math
\frac{p_{k-1}p_{k+1}}{p_k^2}
 \le (1+x)\big[1-(1-u/k)x\big]
 \le 1+\frac{u^2}{4k(k-u)} .
```

Restoring the binomial coefficients gives

```math
\frac{b_{k-1}b_{k+1}}{b_k^2}
 \le \frac{k(n-k)}{(k+1)(n-k+1)}
       \left(1+\frac{u^2}{4k(k-u)}\right).
```

The right side is strictly less than one exactly when $`u^2(n-k)\lt 4(n+1)(k-u)`$, because $`(k+1)(n-k+1)-k(n-k)=n+1`$. If $`u>0`$ and $`n\ge2u+\lceil u^2/4\rceil`$, each $`k\ge\lceil n/2\rceil`$ satisfies $`k-u\ge u^2/8>0`$ and $`n-k\le n/2`$. The strict inequality follows from $`n+1>n`$.

Both $`B_k`$ and $`p_k`$ are nondecreasing through index $`\lceil n/2\rceil`$. Above that index the layers are positive and their successive ratios strictly decrease, so after a first decrease the counts continue to decrease. This proves weak unimodality. When $`w=1`$, the local inequality holds at every interior index $`k\ge1`$ for every $`n`$. When $`w=0`$, the nonempty family is the entire Boolean lattice and its counts are the binomial coefficients. Orders zero and one have no interior comparison.

## A witness bound for every tree

In ordinary zero forcing a blue vertex may color its unique white neighbor blue. A set succeeds if, starting with exactly its vertices blue, a sequence of such forces colors the entire tree. Extra blue vertices preserve success because a sequence can skip targets already blue. Let $`Z`$ be the minimum size of a successful blue set and $`\overline Z`$ the maximum size of an inclusion-minimal one.

For a tree of order $`n\ge2`$ with $`L`$ leaves, suppress all degree-two vertices to obtain a skeleton with $`e`$ edges. An edge represents a path whose internal vertices all have degree two. It may have no internal vertices. A path tree has a single skeleton edge.

**Lemma.** Every tree of order at least two satisfies

```math
\overline Z\le2e\le4L-6\le8Z-6 .
```

Fix a minimal successful set $`A`$. On one skeleton edge, suppose two adjacent internal vertices are initially blue. Those two alone can color the whole path, including both endpoints. Minimality excludes every other internal vertex and both endpoints from $`A`$.

Suppose instead that the initially blue internal vertices are pairwise nonadjacent. Retain the original colors of the first and last internal vertices, and turn the other internal vertices white. If this deletes an initially blue vertex, there are at least three internal vertices. At least one of them was initially white, so the original sequence must eventually use a force with an internal source or target. Replay all steps preceding the first such force. They are still legal because exterior vertices see only the first and last internal vertices, whose colors were retained. The first force either goes from an endpoint to its internal neighbor, or from a blue first or last internal vertex toward the interior with its endpoint already blue. Any other first force would require two initially blue adjacent internal vertices. In either case an endpoint and its internal neighbor are now blue. From that side the entire path can be colored, after which the original sequence can be resumed. Thus every deletion we made would preserve success. Minimality leaves only the first and last internal vertices as possible members of the initial set. If both are chosen and either endpoint is in $`A`$, the sweep from that endpoint makes the far internal vertex redundant.

Consequently each skeleton edge contributes at most two elements of $`A`$ in its interior, and at most one if it touches a selected skeleton vertex. Let $`S`$ be the set of selected skeleton vertices. It is a proper subset. Otherwise a selected skeleton leaf could color the path to its neighboring skeleton vertex even after that neighbor was removed from $`A`$. If $`S`$ has $`c`$ components, its induced forest contains $`|S|-c`$ edges. Each component also meets a distinct edge leaving $`S`$, so at least $`|S|`$ edges touch $`S`$. The same bound holds for empty $`S`$. Counting the selected internal vertices and then adding $`|S|`$ proves $`|A|\le 2e`$.

The nonleaf vertices of the skeleton have degree at least three. The degree sum gives at most $`L-2`$ such vertices, hence $`e\le2L-3`$. Finally, a successful sequence from a minimum set partitions the tree vertices into $`Z`$ disjoint forcing paths, including singletons. Each vertex is forced at most once, and after it forces a neighbor all its neighbors are blue, so it can force only once. Time orders the edges along each path. A tree leaf can occur only at a path endpoint, so $`L\le2Z`$. This proves the lemma.

**Corollary.** Each of the following is sufficient for weak unimodality of a tree's ordinary zero forcing counts and strict log-concavity at every interior blue index $`k\ge\lceil n/2\rceil`$.

```math
n\ge e^2+3e-1,\qquad
n\ge4L^2-6L-1,\qquad
n\ge16Z^2-12Z-1 .
```

Indeed, for an even witness bound $`w=2h`$ the rounded threshold is $`2(2h-1)+\lceil(2h-1)^2/4\rceil=h^2+3h-1`$. Apply this with $`h=e,\,2L-3,\,4Z-3`$. The one-vertex and two-vertex trees have blue counts $`(0,1)`$ and $`(0,2,1)`$, respectively. For fixed $`Z`$, a nonunimodal tree could therefore have at most $`16Z^2-12Z-2`$ vertices. In a sequence of trees of increasing order with $`L=o(\sqrt n)`$, all sufficiently large members have weakly unimodal counts.

## When minimal sizes differ by at most one

If $`\overline Z-Z\le1`$, using $`w=Z+1`$ gives the sufficient bound $`n\ge 2Z+\lceil Z^2/4\rceil`$ with the same upper-half strict log-concavity. There is also a comparison at arbitrary order.

A *successful white set* is the complement of a successful blue set. The white family is downward closed and each maximal member has size $`R=n-Z`$ or $`R-1`$. Let $`c_k=b_{n-k}`$, and let $`c_k^*`$ count the $`k`$-sets contained in at least one successful $`R`$-set. For $`0\le k\lt R`$, double counting successful one-vertex extensions gives

```math
(R-1-k)c_k+c_k^*\le(k+1)c_{k+1}\le(n-k)c_k,
\qquad c_k^*\ge\binom Rk .
```

Indeed, each successful $`k`$-set extends to a maximal member and has at least $`R-1-k`$ extensions by one vertex. It has at least one more if it lies in a member of size $`R`$. Each successful $`(k+1)`$-set is counted $`k+1`$ times. The right inequality holds on every layer by downward closure.

The white counts strictly increase for steps $`k\to k+1`$ with $`k\lt \lfloor R/2\rfloor`$ and are nonincreasing for $`k\ge\lfloor n/2\rfloor`$. If these two floor values differ by at most one, at most one intervening step remains, and either sign gives weak unimodality. This covers $`Z\le2`$ and odd $`n`$ with $`Z=3`$ under the stated size-span hypothesis. If $`R=0`$, the empty set is the only successful white set.

The unrestricted questions for trees and for caterpillars remain open. Related structural proofs treat trees with equal minimal sizes and several families of spiders. [Well-forced trees](well-forced-trees.md) · [Spiders](spiders.md)
