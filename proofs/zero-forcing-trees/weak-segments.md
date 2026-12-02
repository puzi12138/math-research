# White-leaf choices and unimodality in caterpillars with bounded weak segments

**English** · [简体中文](weak-segments.zh-CN.md)

Represent a caterpillar by a path with leaves attached at its vertices. Call a spine vertex with at least two attached leaves a *hub*, and call the other spine positions *weak*. A weak segment is a consecutive run of weak positions, including any run at either end of the spine. Its length counts spine vertices. In ordinary zero forcing, a blue vertex may color its unique white neighbor blue. We count all initial blue sets that can color the whole tree, including disconnected sets.

**Theorem.** For each fixed integer $`D\ge0`$, there is an $`m_0(D)`$ such that every such tree with at least $`m_0(D)`$ hubs and all weak segments of length at most $`D`$ has weakly unimodal counts. On the positive support there is strict increase up to the peak and strict decrease after it. The peak occupies one position or two adjacent positions. The leaf multiplicities at the hubs can vary independently.

## Pruning a fort to a path

Number the $`m\ge1`$ hubs in spine order and write $`a_i\ge2`$ for their leaf counts. A *block* consists of one weak segment and its attached leaves. Retain empty blocks between adjacent hubs and at the ends. Fix the white set $`W`$ in all the blocks. In a successful coloring at most one leaf of any hub is white, since two such leaves would both have to be forced by their common neighbor. A blue leaf can therefore precolor each hub, making its original color free. Mark a hub when one of its leaves is initially white. Retain precisely those $`W`$ that succeed with no marks. Removing marks from any successful coloring preserves success. The following decomposition allows blocks of arbitrary length.

A *fort* is a nonempty set having no exterior vertex with exactly one neighbor in it. It prevents a first force into the set. Conversely, a nonempty white set left when forcing stalls is a fort. A white fort excludes every hub because of its blue leaf. A relative fort in block $`X`$ is any $`F_X\subseteq W\cap X`$ such that no vertex in $`X\setminus F_X`$ has exactly one neighbor in $`F_X`$. Its *signature* records which block endpoints adjacent to hubs it contains. End blocks have one bit, empty blocks only the zero signature, and an internal block of one spine vertex has two identical bits. Relative forts are closed under union. Signatures are therefore closed under bitwise union. A nonempty zero-signature relative fort already obstructs the unmarked $`W`$.

Build a graph $`F`$ on the hubs, joining consecutive hubs whenever their block admits signature $`11`$. A one-ended signature contributes at the indicated hub. In an actual white fort, the selected $`11`$ edges, one-ended block contributions and selected white leaves give each hub zero or at least two neighbors. Keep one nontrivial component of the selected edges. It is a path. Keep its block projections and one extra contribution at each end. If there are no selected edges, keep two contributions at one hub, a path of length zero. The retained set is still a fort. Every hub on the path has two contributions. Each supplying block is distinct from the path blocks and from any block supplying the other end, since each actual projection has just one signature.

## The selectable interval in each component

Suppose block $`X`$ has a one-ended signature at $`z`$. Temporarily delete its own edge from $`F`$ if it has one. Every hub in the remaining component of $`z`$ fails as a single mark because a path avoiding $`X`$ joins its white leaf to this contribution. Conversely, pruning a fort for one mark must retain that leaf, since the unmarked coloring succeeds. Its other end is supplied by a block avoided by the path. These exclusions, over all one-ended signatures, identify every hub that fails singly. Each removes a whole component, a prefix or a suffix of one component of $`F`$. In each component the remaining selectable hubs form an interval, possibly empty.

**Marking rule.** Choose at most one leaf from each selectable interval and none elsewhere. Two marks in the same component give a fort by joining their leaves along the path. Conversely, a pruned fort with two block contributions obstructs the unmarked coloring. With one leaf it obstructs that single mark, and with two leaves it joins distinct marked hubs in one component. This proves the rule. It gives symmetric exchange for equal-size feasible leaf sets $`S,T`$. For $`\ell\in S\setminus T`$, swap it with the leaf of $`T`$ in its interval if present. Otherwise swap it with a leaf of $`T`$ from an interval unoccupied by $`S`$. Equal sizes guarantee one exists.

Let $`g`$ be the number of nonempty selectable intervals, $`w=|W|`$, and $`A_C=\sum_{i\in C}a_i`$ for such an interval $`C`$. Counting successful initial colorings by their white vertices gives the exact conditional polynomial

```math
Q_W(y)=y^w(1+y)^m\prod_C(1+A_Cy),\qquad Q(y)=\sum_W Q_W(y).
```

Let $`e=|E(F)|`$ and let $`u`$ count components with no selectable hub. Then $`m-g=e+u\le w`$. Indeed, charge one white vertex to each $`11`$ edge. In each of the $`u`$ components a failed single mark supplies a pruned path ending in a one-ended block contribution. A block carrying no edge contributes to at most one side, as two one-ended signatures would have union $`11`$. This gives a new white vertex. A contributing block that carries an edge realizes both $`11`$ and a one-ended signature. Its endpoints are then distinct and both white, providing a second vertex beyond the edge charge. No supplying block serves two of the $`u`$ components.

## Tail bounds and the range of tilts

Now assume all weak segments have at most $`D`$ positions. Put $`c_k=[y^k]Q`$, $`d=\deg Q`$, $`L=13m/12`$ and $`U=d-m/4`$. All $`c_0,\ldots,c_d`$ are positive by downward closure. Taking all weak vertices blue, all hubs white and one white leaf at each hub shows $`d\ge2m`$. At $`y=1`$ each normalized layer is a sum of independent Bernoulli variables shifted by $`w`$. Its mean is at least $`w+m/2+2g/3\ge7m/6`$, since $`A_C\ge2`$. The free hubs alone give a mean deficit of $`m/2`$ from the layer’s top degree, so the mean is at most $`d-m/2`$. Its variance is at most $`(m+g)/4\le m/2`$.

Each layer is log-concave on its interval support. Every mode of a unimodal integer law is within $`6\sigma+1`$ of its mean, where $`\sigma`$ is its standard deviation. For large $`m`$ this places all layer modes more than two steps inside $`[L,U]`$. On the left tail, at each $`k`$ with $`c_{k+1}>0`$, choose a layer positive at $`k+1`$. It strictly increases there, either from zero or before its first mode. All other layers are nondecreasing there. On the right take a layer positive at $`k`$ and apply the reversed argument. The resulting strict tails overlap the central interval at both ends. [Mode bound and tail argument](bounded-gaps.md#tail-monotonicity-from-the-layers)

Tilt the total white count $`K`$ by $`t^k`$, with mean $`\mu(t)=tQ'(t)/Q(t)`$. There are $`b\le2D(m+1)\le4Dm`$ vertices in the weak blocks. Conditional on specified marked leaves, removing one weak white vertex preserves success, so its tilted white probability is at most $`t/(1+t)`$. This gives $`\mu(t)\le m+(m+b)t/(1+t)`$. For the other end, some maximum white set has all hubs marked. To add a mark at an unmarked hub, precolor the hubs and fix a successful forcing order. If that hub forces a weak neighbor, start its target blue in exchange for the new white leaf. Replay the order, skipping blue targets, and force the new leaf last. If it never forces, simply add the white leaf. The white count never decreases. Iterating on a maximum set and varying the marked identities yields $`c_d\ge\prod_i a_i`$. Consequently

```math
\frac{Q(1)}{c_d}\le 2^{m+b}\prod_{i=1}^m(1+1/a_i)\le C_D^m,\qquad C_D=3\cdot16^D.
```

Convexity of $`\log Q(e^v)`$ gives $`\mu(t)\ge d-m\log C_D/\log t`$ for $`t>1`$, by the secant from $`0`$ to $`\log t`$. The two bounds put $`\mu(t_-)`$ below $`L`$ and $`\mu(t_+)`$ above $`U`$ for $`t_-=1/[24(1+4D)]`$, $`t_+=C_D^8`$. Thus each central integer is the mean at some $`t`$ in the fixed interval $`I=[t_-,t_+]`$.

## Applying the central coefficient estimate

Use the caterpillar transfer in the white variable. At a site with $`a`$ leaves, replace each local blue weight $`B(x)`$ by $`y^{a+1}B(1/y)`$. The state $`(U_0,V_0,R_0)`$ starts at $`(1,0,0)`$ and the final count is $`P=U_0+V_0`$. The rows below are simultaneous updates. [Caterpillar counting recurrence](caterpillar.md)

| $`a`$ | $`U_0'`$ | $`V_0'`$ | $`R_0'`$ |
| --- | --- | --- | --- |
| $`0`$ | $`R_0`$ | $`P+yV_0`$ | $`y(U_0+R_0)`$ |
| $`1`$ | $`yP+y^2V_0+(1+y)R_0`$ | $`(1+y)P`$ | $`y^2U_0`$ |
| $`a\ge2`$ | $`(1+y)(ayP+R_0)`$ | $`(1+y)P`$ | $`0`$ |

Each hub resets the last state to zero. Reading a whole weak segment from $`(U_0,V_0,0)`$ therefore produces $`P'=\beta_U U_0+\beta_V V_0`$ and $`R_0'=\gamma_U U_0+\gamma_V V_0`$. These four coefficients are nonnegative polynomials, and $`\beta_U,\beta_V\ge1`$ on the positive real axis because a weak update has $`P'\ge P`$. Write $`b_i=1/a_i`$ and let $`x_i=U_0/(a_iV_0)`$ just after hub $`i`$. If $`P_{\rm L},R_{\rm L}`$ are the outputs of the left end segment, then

```math
x_1=y+b_1R_{\rm L}/P_{\rm L},\qquad
x_{i+1}=y+b_{i+1}\frac{\gamma_U x_i+b_i\gamma_V}{\beta_U x_i+b_i\beta_V}.
```

For real $`y=t\in I`$, the fraction is a weighted average of $`\gamma_U/\beta_U`$ and $`\gamma_V/\beta_V`$. Finitely many weak words, including the empty one, give $`t_-\le x_i\le B_D`$ uniformly. Write $`x'=t+v`$. The derivative of $`\log x'`$ in $`\log x`$ is $`v/(t+v)`$ times the difference of two numbers in $`[0,1]`$, the proportions of the numerator and denominator contributed by their linear terms in $`x`$. It vanishes when $`v=0`$. Thus its modulus is at most $`1-t_-/B_D<1`$. The denominators remain uniformly positive for $`0\le b_i\le1/2`$.

As in the bounded-gap proof, compactness preserves strict contraction on a fixed complex neighborhood for $`y=te^z`$. The perturbation of each $`\log x_i`$ is bounded by a geometric series times $`|z|`$. Multiplying back the normalizing factors gives $`Q=(\prod_i a_i)(1+y)^mP_{\rm L}\prod_{i=1}^m(\beta_U^{(i)}x_i+b_i\beta_V^{(i)})`$, where superscript $`i`$ denotes the segment following hub $`i`$, including the right end. Its nonconstant factors have bounded analytic logarithms on a common smaller disk. Cauchy’s estimates give bounds $`O_D(m)`$ for the first four derivatives of $`\log Q(te^z)`$ at and near zero. The independent binomial factor $`(1+y)^m`$ also gives $`\mathrm{Var}_t K\asymp_D m`$ together with the second-derivative bound, and full-period characteristic-function decay $`\exp(-c_Dm\theta^2)`$ for $`|\theta|\le\pi`$. [Uniform analytic estimate](bounded-gaps.md#analytic-control-of-the-transfer)

These are precisely the hypotheses used in Fourier inversion at an integer mean. For each central integer $`k=\mu(t)`$ the neighboring tilt factors cancel, yielding the following estimate uniformly. [Fourier inversion and error terms](bounded-gaps.md#fourier-inversion-at-each-central-coefficient)

```math
1-\frac{c_{k-1}c_{k+1}}{c_k^2}
 =\frac{1}{\mathrm{Var}_t K}+O_D(m^{-2})>0\qquad(m\ge m_0(D)).
```

Thus adjacent ratios strictly decrease through the center. They enter above one and leave below one by the tail bounds, so at most one ratio equals one. Reversing white counts gives the claimed shape of the blue counts. The threshold is an existence bound. In particular, in any sequence of nonunimodal caterpillars with the number of hubs tending to infinity, the longest weak segment must also tend to infinity.
