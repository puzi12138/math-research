# Leaf bounds and eight branch vertices for zero forcing on trees

**English** · [简体中文](leaf-bounds-and-eight-branches.zh-CN.md) · [Topic index](README.md)

A blue vertex with exactly one white neighbor may turn that neighbor blue. Let $`b_k`$ count all $`k`$-vertex initial sets that can turn the whole tree blue, including disconnected sets. Say the counts have a *strict peak shape* if their positive part increases strictly to one maximum or two consecutive equal maxima, then decreases strictly. Either strict run may be empty.

**Theorem.** Let $`T`$ be a tree of order $`n`$ with $`L`$ leaves.

1. If $`n\ge2`$ and $`n\ge(L-2)^2+1`$, the counts have a strict peak shape. For $`L\ge7`$, let $`\nu`$ be the maximum size of a matching of original edges whose ends both have degree at least three. Put $`H=2L-4-\nu`$. The weaker order requirement $`n\ge\lfloor H^2/4\rfloor+1`$ suffices.
2. At every order, the counts have a strict peak shape if $`T`$ has maximum degree at most three and at most eight vertices of degree three. There is no restriction on their arrangement or on the lengths of the intervening paths.

The tree question of Newton and Brimkov remains open, including for caterpillars in general. The proof compares how often a blue vertex can be deleted on two consecutive levels. When many vertices are indispensable, the tree forces some of them to occur in adjacent pairs. Those pairs admit extra replacements at the ends of their path. [Newton and Brimkov, Question 1](https://arxiv.org/html/2611.11352v1#S3)

## 1. Exchanges between successful sets

Call an initial blue set *successful* if it forces the tree. For a successful set $`S`$, let $`D(S)`$ consist of the vertices whose deletion destroys success. Put $`P(S)=|D(S)|`$. For $`x\in D(S)`$, let $`E_S(x)`$ be the set of white vertices $`y`$ for which replacing $`x`$ by $`y`$ gives a successful set.

**Exchange lemma.** In a tree of order at least two, $`|E_S(x)|\ge\deg(x)`$.

The directed forcing edges of a successful schedule partition the vertices into paths, each starting at one vertex of $`S`$; singleton paths are allowed. Conversely, any vertex-disjoint path cover of a tree, with one end chosen as the start of each path, can be carried out. Contract the paths to form a tree and take a leaf path. Follow it from its start to its unique attachment vertex. That vertex is now blue, so the remaining paths can be finished by induction. Finish the leaf path from its attachment vertex.

If the path starting at $`x`$ has positive length, reversing it gives its initially white last vertex as one replacement. Every other neighbor $`v`$ of $`x`$ lies on a different path. That neighbor has a successor $`v'`$; otherwise appending the edge from $`v`$ to $`x`$ would give a path cover starting at $`S\setminus\{x\}`$. Replace the edge from $`v`$ to $`v'`$ by the edge from $`v`$ to $`x`$. The new start $`v'`$ is white. Different neighbors give different paths and hence different replacements. This also covers a singleton path at $`x`$.

## 2. A necessary inequality at a valley

Success is upward closed. In the positive support a weak valley is a rank $`k`$ with $`b_{k-1}\ge b_k\le b_{k+1}`$. Its absence is equivalent to a strict peak shape. Write $`K=k+1`$, $`m=n-k`$ and $`d=2k-n`$. Let $`r_j`$ be the mean of $`P(S)`$ over successful sets of size $`j`$. Counting successful inclusions at the two levels gives

```math
K-r_K=m\,b_k/b_K,\qquad k-r_k=(m+1)b_{k-1}/b_k.
```

Thus $`r_K\ge d+1`$, $`r_k\le d-1`$ and $`d\ge1`$. On a uniform successful inclusion $`S\subset T`$ of sizes $`k,K`$, the lower set is uniform and the upper set has weight proportional to $`K-P(T)`$.

Write $`J(S)=\sum_{x\in D(S)}(|E_S(x)|-1)`$. Suppose $`G(T)\ge0`$ is a lower bound for $`J(S)`$ at every successful lower neighbor of $`T`$. Adding a white vertex creates no indispensable vertex and eliminates $`x`$ whenever the new vertex belongs to $`E_S(x)`$. Summing over all $`m`$ additions and then averaging over the inclusion gives

```math
(m-1)r_k\ \ge\ {\mathbb E}_{\rm edge}\bigl[mP(T)+G(T)\bigr].
```

Put $`P=P(T)`$. The right side is at least $`r_K/(K-r_K)`$ times the minimum of $`(K-P)(m+G(T)/P)`$ over successful upper sets with $`P>0`$. This follows by writing out the weights $`K-P`$ and discarding the nonnegative contributions at $`P=0`$. Consequently some such upper set satisfies

```math
m(m-1)(d-1)P\ \ge\ (d+1)(K-P)\bigl(mP+G(T)\bigr).                 \qquad (1)
```

In particular, if $`h`$ bounds the indispensable count throughout the upper level, taking $`G=0`$ yields

```math
n+d\ \le\ (d+1)(h-d).                                               \qquad (2)
```

If even one successful lower set has an indispensable nonleaf, the exchange lemma makes the averaged estimate with $`G=0`$ strict, so (2) is strict as well.

## 3. The two messages across an edge

Cut an edge and consider either component rooted at the cut. Its state is 0 if it can clear itself without its root forcing, 1 if it can clear itself but must use that force, 2 if it can clear itself only after its root is given blue, and 3 if even that fails. In a successful configuration the two states across an edge sum to at most two. Indeed, either both sides are self-sufficient, or one side clears without using its root and supplies the other. When both sides need their own root's force, each can first advance until its root is blue; a white outside neighbor can block only a force *by* that root. Conversely, any force across the edge uses the supplying root's only force. [Rooted forcing and exact edge cuts](rooted-decompositions.md)

Here is the update $`U(q,b)`$, where $`q`$ lists the child states and $`b`$ is the initial blue indicator of the root. Output 3 if a child has state 3 or two children have state 2. Otherwise output 2 if $`b=0`$ and no child has state 0. In all other cases output the number of state-2 children. A state-0 child can first clear and supply a white root. All self-sufficient children can then finish, and the root can help at most one remaining child. A root still white with no state-0 child cannot receive its first blue color.

At a vertex of degree $`r`$, let $`q_i`$ be its incoming messages and $`u_i=U(q_{-i},b)`$ its outgoing message on edge $`i`$. In a successful coloring there is at most one incoming 2, and each white vertex receives a 0. The indispensable indicator $`p`$ is 1 precisely when the vertex is blue and receives no 0. For an edge with incoming and outgoing states $`a,b'`$, its local index is $`(a,2-b')`$. Define two functions on the six possible indices.

| Index | 00 | 01 | 02 | 11 | 12 | 22 |
|---|---:|---:|---:|---:|---:|---:|
| $`f`$ | 3 | 2 | 0 | 1 | 0 | −1 |
| $`g`$ | 2 | 2 | 0 | 1 | 0 | 0 |

A *double-supply edge* carries state 0 in both directions. Write $`c`$ for the number of components containing edges in the forest of double-supply edges, and $`e_L`$ for the number of indispensable leaves. Let $`t`$ count vertices of degree at least three, and let $`B,W`$ be the blue and white counts. We claim

```math
P+e_L \le 2L-2-\nu-2c,
```

```math
2P \le W+2L-2-t-2c,
```

```math
P+B-W \le 2L-2-\nu\qquad(c=0).                                                       \qquad (3)
```

For a vertex put $`I_\phi=\sum_i\phi(q_i,2-u_i)`$, $`\alpha=2\max(r-2,0)`$ and $`\beta=\max(2r-5,0)`$. Define

```math
A_g=\alpha+2-p-I_g,
```

```math
A_*=\beta+2-2p+(1-b)-I_f,
```

```math
A_f=\alpha+2-p-(2b-1)-I_f .
```

The two ends of an edge contribute two to each sum of potentials, except at double supply, where they contribute zero. Subtract two from each of $`A_g,A_*`$ at every vertex incident with a double-supply edge, obtaining $`R_g,R_*`$. If there is such an edge, that vertex sends 0 to every neighbor, receives only 0 and 1, and is dispensable. Thus $`R_g=\alpha`$ and $`R_*=\beta+1-b`$ there.

For completeness the remaining local checks are as follows. If $`r\ge3`$ and one incoming message is 2, let $`s,z`$ count the incoming 1s and 0s. Then $`s+z=r-1`$, $`p=1`$ only for a blue vertex with $`z=0`$, and

```math
A_g=s-p,\qquad A_f=s+2-2b-p-\mathbf1_{\{b=0,\,z=1\}},
\qquad A_*=A_f-1+b-p.
```

All three expressions are nonnegative: when $`b=1,z=0`$, one has $`s=r-1\ge2`$; when $`b=0`$ there is a supplier. If there is no incoming 2 and no incident double supply, the vertex either is blue and receives only 1s, or is white and receives exactly one 0 and otherwise 1s. In these two cases $`A_g`$ is respectively $`2r-3`$ or $`2r-4`$, $`A_f=2r-4`$ in both, and again $`A_*=A_f-1+b-p\ge0`$. For degrees one and two the same checks can be reproduced by taking each sorted list of length one or two from $`\{0,1,2\}`$, each $`b\in\{0,1\}`$ with $`U(q,b)\le1`$, and forming the sums above. The minima of $`R_g,R_*`$ are zero at each degree, as is the minimum of $`A_f`$ without double supply.

Since $`\sum\alpha=2L-4`$ and $`\sum\beta=2L-4-t`$, summing gives

```math
\sum R_g =2L-2-P-2c,
```

```math
\sum R_* =W+2L-2-t-2P-2c.
```

Without double supply, $`\sum A_f=2L-2-P-(B-W)`$. A branch vertex with $`R_g=0`$ must receive one 2 and otherwise 0s. It sends 0 towards that 2 and 1 elsewhere. The same condition is necessary for $`A_f=0`$ without double supply. Adjacent branch vertices cannot both obey this rule, so each of the $`\nu`$ disjoint edges costs at least one unit. An indispensable leaf contributes one more unit of $`R_g`$ at its own vertex. This proves (3).

## 4. The leaf bound

At a valley the upper set has $`B-W=d+2`$. If there is double supply, (3) gives $`P\le H=2L-4-\nu`$. Without double supply it gives $`P\le H-d`$. By (2),

```math
n\le H+(H-2)d-d^2\le \lfloor H^2/4\rfloor+1 .
```

For the unrefined bound take $`\nu=0`$. If $`n=(L-2)^2+1`$ and $`L\ge5`$, equality requires $`d=L-3`$ and an upper set with $`P=2L-4>L`$. Here $`K-P=(L-3)(L-4)/2>0`$. Delete a dispensable vertex. The lower set retains all these indispensable vertices and hence an indispensable nonleaf, making (2) strict. For $`L=2,3`$ every such tree already exceeds the equality order. For $`L=4,n=5`$ the tree is the four-leaf star; its positive blue counts are $`4,5,1`$.

For the matching refinement, $`t\le L-2`$ and $`\nu\le\lfloor(L-2)/2\rfloor`$. Thus $`H>L`$ and $`H\ge8`$ for $`L\ge7`$. Equality at $`n=\lfloor H^2/4\rfloor+1`$ again requires an upper set with $`P=H`$, and $`K\ge(n+1)/2+1>H`$. The same deletion makes (2) strict. This proves the first assertion.

## 5. Eleven possible triples

For maximum degree three, let $`t`$ now count degree-three vertices, so $`L=t+2`$ in a nontrivial tree. A path is covered by the leaf bound, and the one-vertex tree has just one positive level. Assume $`1\le t\le8`$. On a successful inclusion $`S\subset T`$, each indispensable vertex of $`T`$ remains indispensable in $`S`$. The exchange lemma gives at least one extra swap for every indispensable nonleaf and a second extra swap for every indispensable degree-three vertex. If $`P=P(T)`$, (3) therefore permits

```math
G_0=\max(0,P-L,2P-2L+2+2i),\qquad i=\mathbf1_{\{c>0\}} .
```

The following integer calculation gives all the parameters (1) still permits. It uses the leaf bound to stop at $`n=t^2`$ and uses (3) with $`\nu=0`$. It involves no list of trees.

```python
for t in range(1, 9):
    L = t + 2
    for n in range(2*t + 2, t*t + 1):
        for d in range(1, 2*t + 2):
            if (n + d) % 2:
                continue
            m = (n - d) // 2
            K = n - m + 1
            for i in (0, 1):
                cap = min(K, 2*t + 2 - 2*i, (n + 2*t + 2 - d - 4*i) // 4)
                if i == 0:
                    cap = min(cap, 2*t - d)
                for P in range(1, cap + 1):
                    G = max(0, P-L, 2*P-2*L+2+2*i)
                    if (d+1)*(K-P)*(m*P+G) <= m*(m-1)*(d-1)*P:
                        print(t, n, d, P, i)
```

Every output has $`t=8`$. The final column below gives the least integer $`G`$ that makes (1) fail, obtained by solving (1) for $`G`$; all eleven rows have $`K>P`$.

| Double supply | Order | $`d`$ | $`P`$ | Required $`G`$ |
|---|---:|---:|---:|---:|
| No | 21 | 3 | 9 | 1 |
| No | 30 | 4 | 11 | 5 |
| No | 34 | 4 | 12 | 10 |
| Yes | 51 | 5 | 15 | 17 |
| Yes | 52 | 6 | 15 | 17 |
| Yes | 55 | 5 | 16 | 27 |
| Yes | 56 | 6 | 16 | 29 |
| Yes | 57 | 5 | 16 | 18 |
| Yes | 57 | 7 | 16 | 24 |
| Yes | 58 | 6 | 16 | 21 |
| Yes | 59 | 7 | 16 | 18 |

## 6. Repairing adjacent indispensable vertices

On a path of degree-two vertices, write the two messages on an edge as a word giving **rightward, then leftward** state. In this notation 02 means two actual states, 0 and 2; double supply is 00. A step in a word crosses one vertex.

**Without double supply.** All three rows have $`2P=W+10`$, so every density remainder $`A_*`$ vanishes. Substitution in the update in Section 3 gives the complete list.

| Degree | Local choices at zero density remainder |
|---:|---|
| 1 | White receiving 0, or blue receiving 1 |
| 2 | White steps 10 → 20 and 02 → 01; blue steps 10 → 01, 20 → 11 and 11 → 02 |
| 3 | Blue with incoming 002 or 112 |

A vertex of type 002 is dispensable; all other blue vertices on this list are indispensable. Thus the number of indispensable branch vertices is $`8-(K-P)`$, respectively 4, 1 and 0. The first two rows have $`G\ge4,5`$ after including this extra degree contribution.

In the third row all branch vertices have type 002. Deleting any dispensable blue leaves every message unchanged: even after omitting any one neighbor, that branch still has a supplier. The $`g`$ deficit $`18-P=6`$ consists exactly of the blue leaves and the single blue steps 10 → 01, each contributing one. The other six indispensable vertices occur in three pairs 20 → 11 → 02. Neither a leaf nor a branch interface in this list has word 11.

Each branch side of a segment containing such a pair sends state 1 towards the segment. This follows from the displayed transitions: starting at a branch that sends 0 and receives 2, the word 02 cannot reach 11. At each such branch (incoming states 002), state 1 gives two replacements for either member of the pair. First, color the adjacent segment endpoint blue. Its side can clear itself with a blue outside neighbor, then the endpoint sweeps the segment. Second, color the root of the unique state-2 child of the branch blue. That child can now clear itself, and the branch can clear its side without forcing. If the branch is white, it still has a state-0 child to supply it. It can use its force to start the segment. At a true leaf end, that leaf alone provides a replacement. They are distinct white vertices: an already blue replacement would contradict indispensability. Every segment here has at least one branch end, giving each of six degree-two vertices at least three swaps. This adds six to $`G_0=6`$, enough for the third row.

**With double supply.** Consider any successful lower neighbor $`S`$ of the upper set. Put $`P'=P(S)\ge P(T)`$. Its blue-minus-white count is $`d\ge5`$. Without double supply it would have $`P'\le18-d\le13`$ by (3). It therefore has double supply, $`P'\in\{15,16\}`$, and just one component of double-supply edges. Its sum of $`R_g`$ is $`16-P'`$. A branch incident with double supply costs at least two, so this component lies on one skeleton segment. A skeleton segment is a maximal path between leaves or branch vertices with degree-two interior.

Call a segment bad if it contains double supply or if any vertex on it, including its ends, has positive $`R_g`$. For $`P'=16`$ at most one segment is bad. For $`P'=15`$ at most four are bad, since one unit at a branch can affect three segments.

Each segment contains at most two indispensable *interior* vertices. To see this, take a minimal successful subset of $`S`$; it contains every indispensable vertex. An adjacent blue pair inside a segment can sweep the whole segment. In the absence of such a pair, preserve only the original colors of the first and last internal vertices. Up to the first force touching the interior the outside sees the same colors. That first force must enter from an end or start at an internal endpoint adjacent to a blue outside end. The resulting blue pair can then sweep the segment. This proves the claim, including segments with at most two interior vertices. [Degree-two chain lemma](witness-width.md)

On a good segment the complete zero-$`g`$ steps are

```math
10\to20,\quad20\to20,\quad20\to11,\quad11\to02,
```

```math
02\to02,\quad02\to01,\quad20\to10,\quad01\to02.
```

Only the two steps through 11 are indispensable blue vertices. Word 11 is unavailable at either end of a good segment, and after reaching 02 one cannot return to 11. Thus any good segment containing an indispensable interior vertex has exactly one adjacent indispensable pair. Each branch end sends 1 into the segment; a branch end starting the read at 02 could not reach the pair. Applying the two replacements just proved, now with the messages of $`S`$ itself, gives at least one swap beyond the degree guarantee for every indispensable interior vertex on a good segment.

An indispensable branch or leaf has $`R_g\ge1`$: a zero-cost branch receives at least two suppliers, and a vertex incident with double supply is dispensable. For $`P'=16`$ all indispensable vertices are internal. At least $`16-2=14`$ are on good segments, so $`J(S)\ge16+14=30`$. For $`P'=15`$ at most one indispensable vertex is an end, and at least $`15-1-2\cdot4=6`$ are on good segments. Hence $`J(S)\ge14+6=20`$. These bounds apply on every successful inclusion with the given upper set. They exceed respectively 29 and 17, the largest requirements in the last eight rows. These comparisons exclude every remaining weak valley and prove the second assertion.
