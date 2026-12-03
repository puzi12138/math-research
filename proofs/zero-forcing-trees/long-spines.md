# Unimodality of zero forcing counts on caterpillars with long spines

**English** · [简体中文](long-spines.zh-CN.md) · [Zero forcing results](README.md)

**Theorem.** There is an absolute integer $`N_0`$ such that every caterpillar with a spine of at least $`N_0`$ vertices has weakly unimodal ordinary zero forcing counts. On their positive support the counts increase strictly to one maximum or two equal adjacent maxima, then decrease strictly.

A spine representation consists of a path on $`N`$ vertices with any number of leaves attached at each position. The threshold counts **spine vertices**. Each leaf multiplicity is unrestricted, and any sequence of positions with zero, one or several leaves is allowed. A blue vertex can force its unique white neighbor blue. On a tree of order $`n`$, let $`z_k`$ count all $`k`$-element initial blue sets that can make the whole tree blue, including disconnected sets. Newton and Brimkov asked whether these counts are weakly unimodal for every tree. [Newton and Brimkov, Question 1](https://arxiv.org/html/2611.11352v1#S3)

Write $`c_j=z_{n-j}`$ and $`Q(y)=\sum_j c_jy^j`$. A *successful white set* is the complement of a zero forcing set. Deleting a white vertex preserves success, since a forcing sequence can skip targets already blue. Thus the positive support is $`0,\ldots,d`$, where $`d=\deg Q`$. We prove the shape assertion in this white numbering.

Two local facts account for the uniformity in the leaf counts. At a position with several leaves, at most one leaf can start white, and a spare blue leaf can immediately color the center. At two consecutive positions with at most one leaf each, the all-blue choice erases dependence on the state entering the pair. The first fact also gives a product formula for the white-leaf choices when the other colors are fixed. We use the product to control the tails when these centers are frequent, and a direct counting inequality when they are sparse.

## White leaves at the hubs

Call a spine position with at least two attached leaves a *hub*, and call each remaining position *weak*. There are $`m`$ hubs. A *block* consists of a maximal run of weak positions and its attached leaves. An empty gap between hubs contributes an empty block. The two end blocks can also be empty. Write $`b`$ for the total number of vertices in the weak blocks, so $`N-m\le b\le2(N-m)`$. There can be at most two white vertices at any one position, including its leaves, hence $`d\le 2N`$.

For a hub $`i`$ let $`a_i\ge2`$ be its leaf count. Only the hub can force either of two white leaves there, and it can force neither while both are white. We may therefore precolor all hubs with spare blue leaves and count each hub's original color freely. *Mark* a hub by choosing one of its leaves to start white. Fix the white set $`W`$ in all weak blocks, retaining it if it succeeds with no marks. Every successful coloring restricts to such a $`W`$.

**Layer formula.** For each retained $`W`$ there are disjoint intervals of selectable hubs, determined by $`W`$ alone. A marking succeeds precisely when it chooses at most one leaf from each interval and none elsewhere. If $`g`$ is the number of nonempty intervals, $`w=|W|`$ and $`A_C=\sum_{i\in C}a_i`$ for an interval $`C`$, then

```math
Q_W(y)=y^w(1+y)^m\prod_C(1+A_Cy),\qquad Q(y)=\sum_W Q_W(y),\qquad w\ge m-g .
```

To prove this, call a nonempty vertex set a *fort* if no exterior vertex has exactly one neighbor in it. A fort contained in the whites prevents a first force into it. Conversely, the remaining whites at a stalled, incomplete coloring form a fort. A white fort excludes the hubs because of their blue leaves. In each weak block $`X`$ its projection is a *relative fort*, a subset of $`W\cap X`$ with no vertex of $`X`$ outside that subset having exactly one neighbor in it. Include the empty subset. Record which endpoints adjacent to hubs the subset contains. An interior block has a two-bit signature, an end block has one bit, and an empty block contributes nothing. For a one-position internal block the two bits agree. Unions preserve the relative fort condition. A nonempty projection with zero signature would already obstruct the unmarked coloring.

Form a graph $`F`$ on the hubs by joining consecutive hubs whenever their block admits signature $`11`$. Each component of $`F`$ is a path, possibly a single vertex. Call a hub selectable if a single marked leaf there succeeds. Two marked hubs in one component give a fort formed from their leaves and one $`11`$ projection on each edge of the intervening path.

For the converse, take an actual white fort. The projections with signature $`11`$ give selected edges of $`F`$. Other nonzero projections contribute to just one hub, and each selected hub leaf contributes to its own hub. At every hub the total contribution is zero or at least two. In a nontrivial component of the selected edges, retain its path and one additional contribution at each end. If there are no selected edges, retain two contributions at one hub. The retained projections still form a fort. Their path blocks and one-sided supplying blocks are distinct because each actual projection had a single signature. Two supplies from blocks alone contradict success without marks. One marked leaf and one block supply obstruct that single mark. Two leaf supplies join distinct marked hubs in the same component. This proves the marking rule.

In fact, a block $`X`$ admitting a one-sided supply at $`z`$ rules out as single marks all hubs connected to $`z`$ after deletion of $`X`$'s own $`11`$ edge, if it has one. The retained path for a failed single mark proves that these exclusions exhaust the failures. In each component an exclusion removes a prefix, a suffix or the entire component. The selectable hubs that remain form an interval. Their leaf identities are interchangeable. This proves the product, including the factor for the free hub colors. The same marking rule gives a size-preserving exchange. Given equal-size feasible markings, a leaf occurring only in the first can be swapped with the second marking's leaf in its interval, if present. Otherwise take a leaf of the second marking in an interval unoccupied by the first.

For the inequality, let $`e`$ be the number of edges of $`F`$ and $`u`$ the number of components with no selectable hub. Then $`m-g=e+u`$. Charge one white vertex of its block to each edge. For a component counted by $`u`$, choose a single mark there and prune its obstruction as above. Its other end needs a one-sided block supply in that component. If the supplying block carries no edge, it can supply only one side, since the union of opposite one-sided signatures would give $`11`$. Charge a white vertex there. If it carries an edge, it admits both $`11`$ and a one-sided signature. Its endpoints must be distinct and both white, so it can pay a second white vertex beyond the edge charge. An end block supplies only its one side. These extra charges for different components are distinct. This proves $`w\ge m-g`$ for blocks of every length. [White-leaf intervals and exchange](weak-segments.md)

We also need a bound for the leading coefficient $`c_d`$. Start with a largest successful white set and precolor the hubs. At any still unmarked hub, choose a leaf to turn white. If the hub was used as a source in a successful order, start its target blue in exchange. A forcing vertex is used at most once, as all its neighbors are blue after it forces. Replay the order, skipping blue targets, and force the new white leaf last. A spare blue leaf still precolors the hub. If the hub was unused, the additional white leaf alone would increase the size. Maximal size thus permits marking all hubs in turn without loss. Varying the chosen leaf identities gives $`c_d\ge\prod_i a_i`$. At all marks each hub saves its force for its leaf, so the weak blocks must succeed separately. Conversely their successful colorings combine, with the hubs initially white if desired. In particular,

```math
d=2m+\sum_X\deg Q_X,\qquad d\ge 2m .
```

Here $`Q_X`$ counts the block as a tree by itself, and empty blocks have polynomial one. The [leaf-exchange argument](large-leaf-clusters.md) treats blocks with large leaf clusters.

## Three boundary conditions and the central coefficients

Root a nonempty spine segment at its first vertex. Let $`u`$ count successful white sets, let $`v`$ count sets that succeed after precoloring the root blue, and let $`w`$ count sets admitting a successful order in which the root never acts as a source. All three polynomials count the original root color. Prefixing a new spine position with $`a`$ leaves acts on $`(u,v,w)`$ as follows. The input for the empty suffix is $`(1,1,0)`$ and the ordinary output after reading from right to left is $`u=Q`$.

| Leaves at the new root | New $`u`$ | New $`v`$ | New $`w`$ |
| --- | --- | --- | --- |
| $`0`$ | $`v+yw`$ | $`(1+y)v`$ | $`u+yw`$ |
| $`1`$ | $`(1+y)v+yu+y^2w`$ | $`(1+y)(v+yu)`$ | $`(1+y)u`$ |
| $`a\ge2`$ | $`(1+y)(v+ayu)`$ | $`(1+y)(v+ayu)`$ | $`(1+y)u`$ |

For a bare new root, blue gives aid to the old root, whereas white requires a force from the old root, which must reserve its force. With one leaf, a blue leaf allows either new-root color and gives aid. A white leaf at an initially blue root requires the old suffix to succeed by itself. With both new vertices white, the old root must reserve its force. At a hub, zero white leaves give aid and one white leaf requires success of the old suffix. Precoloring the new root frees its initial color. Forbidding it to act as a source requires all its leaves blue, and the old suffix to succeed by itself once the new root is blue. These cases give the table, with the bare-root case also allowing the old root to force a white new root. Equivalently, this is the transpose of the three-state transfer written in the white variable. [Counting recurrence](caterpillar.md)

Fix a compact interval $`J\subset(0,\infty)`$. For $`t\in J`$ give each successful white set of size $`k`$ weight $`t^k/Q(t)`$. Write $`K`$ for its size, $`\mu(t)`$ for its mean and $`v_t`$ for its variance. At $`y=t`$ the three real suffix weights $`f=(f_U,f_V,f_W)=(u,v,w)`$ satisfy

```math
f_V\ge f_U\ge f_W\ge0,\qquad f_V\le(1+t)f_U .
```

The last bound follows by deleting the originally white root from each extra set admitted by precoloring. The inequalities also follow directly from the table, and apply with either terminal vector $`(1,1,0)`$ or $`(1,1,1)`$. All three coordinates are positive on nonempty suffixes.

**Contraction with the actual suffix weights.** Normalize each row of the table by its real output, weighting each transition to state $`j`$ by the real suffix weight $`f_j`$. This gives the conditional probability of that transition in a successful completion. For two consecutive weak positions, the all-blue choice leads from every input to $`V`$. From $`W`$ its path is $`W,U,V`$, and from $`U,V`$ it goes through $`V`$. The row total for the two positions is at most $`(1+t)^4 f_V`$, so every row places at least $`(1+t)^{-4}`$ at $`V`$. At a hub every row places at least $`2t/(1+3t)`$ at $`U`$. The $`W`$ row goes there with certainty, and the other two use $`at f_U/(at f_U+f_V)`$.

For a complex vector write $`\mathrm{osc} h=\max_{i,j}|h_i-h_j|`$. A stochastic matrix is nonexpanding for this seminorm, since the diameter of a convex hull equals the diameter of the points. If every row carries a common mass $`\epsilon`$ at one coordinate, removing that mass gives contraction by $`1-\epsilon`$. In a pair containing a hub the other stochastic step is nonexpanding in either order. Thus every two-position conditional kernel contracts oscillation by at most $`\rho_J<1`$, independently of all leaf counts.

The same bound gives analytic control near the tilt. Resolve a two-position transition into probabilities $`p_{ijr}`$ according to the input, output and local white count $`0\le r\le4`$. When the suffix weights acquire relative factors $`e^{h_j}`$ at $`y=te^z`$, the new log factors are

```math
F_i(z,h)=\log\sum_{j,r}p_{ijr}\exp(rz+h_j).
```

Adding a constant to $`h`$ adds it to every output. Normalize by subtracting the $`V`$ coordinate at each end. At zero the derivative in $`h`$ is the real conditional kernel on vectors modulo constants. For small $`|z|+\mathrm{osc}h`$ the exponentials in each row differ from one by at most $`\eta=\exp(4|z|+\mathrm{osc}h)-1`$. Its sum stays in the disk of radius $`\eta<1`$ about one. Dividing the weighted row by that sum changes its probabilities by at most $`2\eta/(1-\eta)`$ in total absolute difference. Comparing two rows changes the oscillation norm of the derivative by at most $`4\eta/(1-\eta)`$. A fixed neighborhood therefore keeps its norm at most $`\rho'_J<1`$. The derivative in $`z`$ is uniformly bounded there.

Starting at the right endpoint, the normalized oscillations satisfy $`\mathrm{osc}h_{\rm new}\le\rho'_J\mathrm{osc}h+C_J|z|`$. An odd last position can be processed first, giving oscillation $`O_J(|z|)`$. At the terminal zero coordinate only zero-probability terms occur. A fixed disk $`|z|\le\delta_J`$ now keeps every oscillation $`O_J(|z|)`$ by the geometric series. Each removed scalar logarithm is also $`O_J(|z|)`$. Adding them proves that the logarithm of $`Q(te^z)/Q(t)`$ is analytic on this disk and bounded by $`C_J N|z|`$. Cauchy's estimates on a smaller disk bound its derivatives of each fixed order by $`O_J(N)`$, with a constant also depending on the order. The same proof bounds the log change of each ratio of two positive suffix coordinates by $`O_J(|z|)`$. This uses relative factors even for a coordinate that is very small at the real tilt.

**Decay over the full Fourier period.** Group the spine into disjoint triples and a remainder. If a triple contains a hub, each matrix entry for that triple has a factor $`1+y`$ with a nonnegative-coefficient quotient. At $`y=te^{i\theta}`$ its absolute value loses the factor $`|1+te^{i\theta}|/(1+t)`$ relative to the positive real bound. If all three positions are weak, take the two-position all-blue path to $`V`$. The last $`V`$-to-$`V`$ transition contains $`1+y`$. These two paths have the same output and white counts differing by one. Combining them before the triangle inequality saves at least $`(1+t-|1+te^{i\theta}|)f_V`$ in each row, whose real total is at most $`(1+t)^6 f_V`$. In both cases the relative saving is at least $`c_J\sin^2(\theta/2)`$ for some $`c_J>0`$. Using the real suffix weights after each triple gives, for $`\phi_t(\theta)=\mathbb E_t\exp(i\theta(K-\mu(t)))`$,

```math
|\phi_t(\theta)|\le\exp\left[-c_J\lfloor N/3\rfloor\sin^2(\theta/2)\right].
```

Comparison of second-order terms at zero gives the variance lower bound. Together with the analytic second-derivative bound this gives $`c'_JN\le v_t\le C_JN`$ for large $`N`$.

**Inversion at an integer mean.** Suppose $`k=\mu(t)`$ is an integer. Write $`p_j=\Pr_t(K=k+j)`$ and $`g=(2\pi v_t)^{-1/2}`$. The analytic estimates and the real cumulants give, near zero,

```math
\mathrm{Re}\log\phi_t=-v_t\theta^2/2+O_J(N\theta^4),
\qquad \mathrm{Im}\log\phi_t=O_J(N|\theta|^3).
```

On $`[-\pi,\pi]`$ the preceding decay bounds the modulus by $`e^{-cN\theta^2}`$, with $`c>0`$ depending on $`J`$. Near zero the real part differs from $`e^{-v_t\theta^2/2}`$ by at most $`C e^{-cN\theta^2}(N\theta^4+N^2\theta^6)`$. This follows by bounding the change in the real exponential and then using $`1-\cos x\le x^2/2`$. The imaginary part has absolute value at most $`C e^{-cN\theta^2}N|\theta|^3`$. Outside this neighborhood the integrals are exponentially small.

Fourier inversion with multipliers $`1`$, $`2-2\cos\theta`$ and $`2\sin\theta`$, respectively, now gives

```math
p_0=g+O_J(N^{-3/2}),\qquad
D=2p_0-p_1-p_{-1}=g/v_t+O_J(N^{-5/2}),
```

```math
H=p_1-p_{-1}=O_J(N^{-3/2}).
```

Indeed, the second multiplier is $`\theta^2+O(\theta^4)`$, whose leading Gaussian integral is $`g/v_t`$. The third integrates only the imaginary part, with one further power of $`\theta`$. These errors follow by scaling the Gaussian integrals by $`\sqrt N`$. Thus $`p_{\pm1}/p_0=1+O_J(N^{-1})`$. Substituting $`p_1p_{-1}=(p_0-D/2)^2-H^2/4`$ cancels the tilt factors and yields

```math
1-\frac{c_{k-1}c_{k+1}}{c_k^2}=\frac1{v_t}+O_J(N^{-2}),
\qquad
\log\frac{c_{k+1}}{c_k}=-\log t+O_J(N^{-1}).
```

In particular, the original coefficients are strictly log-concave at each integer mean reached within a fixed compact range of tilts, for $`N`$ sufficiently large. See also the [central estimate for bounded gaps](bounded-gaps.md).

## Joining the central interval to the two tails

Set $`L=m+N/200`$ and $`U=d-N/200`$. Conditional on the identities of the marked leaves, the remaining successful white sets form a downward-closed family on $`b+m`$ vertices. Deleting a specified white vertex injects the sets containing it into those avoiding it, and divides the weight by $`t`$. The conditional white probability there is at most $`t/(1+t)`$. At the other end, the number of all choices is at most $`2^{m+b}\prod_i(1+a_i)`$. The leading-coefficient bound from the layer argument therefore gives

```math
\mu(t)\le m+(m+b)\frac{t}{1+t},\qquad
\frac{Q(1)}{c_d}\le 3^m2^b\le4^N .
```

The bounds include $`m=0`$. For $`t>1`$, the secant slope of the convex function $`s\mapsto\log Q(e^s)`$ from zero to $`\log t`$ is at most $`\mu(t)`$. Since $`Q(t)\ge c_dt^d`$, this gives $`\mu(t)\ge d-\log(Q(1)/c_d)/\log t`$. At $`t_-=1/1000`$ the mean is below $`L`$. At $`t_+=4^{400}`$ it is at least $`d-N/400>U`$. Every integer in $`[L,U]`$ is reached on the single absolute interval $`J=[t_-,t_+]`$.

**At least $`N/10`$ hubs.** Under equal weights within a layer $`Q_W`$, the white count is a sum of independent Bernoulli variables shifted by $`w`$. Its mean is at least $`w+m/2+2g/3\ge7m/6`$ by $`w\ge m-g`$ and $`g\le m`$. It is at most $`d-m/2`$ by the free hub colors. Its variance is at most $`(m+g)/4\le m/2`$. Each layer has log-concave coefficients on its interval of support, by Newton's inequalities for its product of positive linear factors.

Every mode of a unimodal integer distribution is within $`6\sigma+1`$ of its mean, where $`\sigma`$ is its standard deviation. For $`\sigma>0`$ the interval within two standard deviations has at least three quarters of the mass. If a mode were farther away, moving that integer interval toward the mode by its own number of integer points would produce a disjoint interval of at least the same mass. The claim also holds for a point mass.

For $`m\ge N/10`$ the distances $`m/6-N/200`$ and $`m/2-N/200`$ grow linearly in $`N`$. All layer modes therefore lie in $`(L+2,U-2)`$ for large $`N`$, and $`d\ge2m`$ leaves the central interval nonempty. At each $`k\le\lceil L\rceil`$ with $`c_{k+1}>0`$, choose a layer positive at $`k+1`$. It increases strictly from $`k`$ to $`k+1`$, either entering its support or preceding its first mode. All other layers are nondecreasing there. At each $`k\ge\lfloor U\rfloor-1`$ in the positive support, a layer positive at $`k`$ decreases strictly and all other layers are nonincreasing. This gives strict tails for their sum.

**Fewer than $`N/10`$ hubs.** Divide each weak run into disjoint consecutive triples of spine vertices, discarding at most two vertices per run. There are $`G\ge(N-3m-2)/3`$ triples. A successful $`k`$-element white set leaves at least $`G-k`$ triples entirely blue, including their leaves. In each such triple we may turn the first spine vertex white. The middle vertex can immediately force it back. The added vertices are distinct, and the resulting set has at most $`k+1`$ preimages. Hence

```math
(k+1)c_{k+1}\ge(G-k)c_k .
```

Here $`G>(7N/10-2)/3`$ and $`L<21N/200`$. For large $`N`$, $`G>2k+1`$ for all $`k\le\lceil L\rceil`$, giving the strict left tail.

For the right tail, fix the $`h\le m`$ marked leaf identities. Among the other $`b+m`$ vertices let $`u_j`$ count successful sets of $`j`$ whites. Downward closure and counting all single deletions give $`(j+1)u_{j+1}\le(b+m-j)u_j`$. For $`k\ge m+(b+m)/2`$, each nonzero summand with $`j=k-h`$ therefore decreases strictly. It remains to place this region relative to $`U`$.

A nonempty weak block on $`q`$ spine vertices with $`s`$ single leaves has a forcing set of size at most $`\min(s+1,\lceil q/2\rceil)`$. One choice is the leftmost spine vertex and all leaves, after which forcing proceeds to the right. For the other, pair positions from the left, allowing a final singleton. In each pair select the leaf of its left vertex, or the vertex itself if bare. Treat a final singleton in the same way. All these left vertices can first become blue. Each then forces its paired right neighbor in order, and that neighbor can force its own leaf since its other spine neighbors are already blue. A weighted average of the two bounds gives at most $`(q+s+2)/3`$ initial blue vertices. By the all-mark construction and the at most $`m+1`$ nonempty blocks,

```math
d\ge 2m+\frac{2b}{3}-\frac{2(m+1)}{3},\qquad
d-\left(m+\frac{b+m}{2}\right)\ge\frac{b-m}{6}-\frac23 .
```

Now $`b-m\ge N-2m>4N/5`$. For large $`N`$, $`\lfloor U\rfloor-1`$ already lies in the strict right tail, and $`U>L+2`$. This includes a whole spine without hubs.

In both hub ranges, the adjacent ratios $`c_{k+1}/c_k`$ on the positive support strictly decrease through the central interval by Fourier inversion. The strictly increasing left tail and the strictly decreasing right tail each overlap a central ratio. At most one adjacent ratio can equal one at the peak. This proves the theorem with an absolute threshold.

## One weak segment with two possible sources of aid

For a nonempty weak segment $`X`$ and $`S\subseteq\{L,R\}`$, let $`P_S(y)`$ count its original white sets that succeed after precoloring the indicated endpoint vertices. A precolored vertex keeps its original weight. When both ends indicate one vertex it is precolored once. The four polynomials distinguish left and right.

Suppose $`X`$ is between hubs of leaf counts $`a_L,a_R`$. On side $`s`$, remove the bordering hub and its leaves and let $`R_s`$ be the remaining exterior segment, rooted at the neighbor of the removed hub. Put $`F_s=Q_{R_s}`$. Let $`E_s`$ count the additional sets that succeed on $`R_s`$ when its root is precolored. For an empty exterior, put $`F_s=1,\ E_s=0`$. Define $`B_{s,0}=F_s`$ and $`B_{s,1}=a_s y F_s+E_s`$. For $`i,j\in\{0,1\}`$ let $`S(i,j)`$ include $`L`$ if $`i=0`$ and $`R`$ if $`j=0`$. Then

```math
Q_T(y)=(1+y)^2\sum_{i,j=0}^1 B_{L,i}(y)B_{R,j}(y)P_{S(i,j)}(y).
```

Indeed, precolor the two hubs. A side that succeeds by itself and has no marked leaf can give aid to $`X`$ after its exterior is blue. A side with a marked leaf must save its force for that leaf and must succeed by itself. A side counted by $`E_s`$ must spend its force on the exterior root and have no marked leaf. These cases are disjoint and exhaust every possible successful exterior. Complete the self-sufficient exteriors, give the available aid to $`X`$, then finish the sides requiring aid and the marked leaves. Conversely, an actual force into $`X`$ uses a hub with all its other neighbors blue and with no force left for its exterior or a leaf. This proves necessity. An end segment uses just the bordering hub, its single factor $`1+y`$ and the two corresponding choices. Deleting the newly precolored white endpoint from every additionally admitted set gives the coefficientwise bounds $`P_S\le P_{S\cup\{s\}}\le(1+y)P_S`$.

If the bordering hubs carry $`a,b`$ leaves and both exterior segments are empty, the formula reduces to

```math
\frac{Q_T(y)}{(1+y)^2}=P_{LR}+ayP_R+byP_L+aby^2P_{\varnothing}.
```

Here $`P_{LR}`$ abbreviates aid from both ends. The quotient is affine in each of $`a,b`$, so its values for $`(a,b)\in\{2,3\}^2`$ recover all four polynomials by interpolation.

For example, between hubs with three and eight leaves, the weak word $`001`$ is a four-vertex path $`u,v,w,x`$ with the hubs attached at $`u,w`$. Write $`G=(1+y)^4`$. Without aid, a single blue vertex succeeds exactly at a path endpoint, while every pair succeeds. Precoloring $`u`$ always succeeds. Precoloring $`w`$ fails only if $`u,v,x`$ were all white. Thus $`P_\varnothing=G-2y^3-y^4`$, $`P_L=P_{LR}=G`$ and $`P_R=G-y^3(1+y)`$. Reversing the weak word exchanges $`P_L,P_R`$. Both trees have 17 vertices, and their rows follow from the star formula.

| Leaves in spine order | Positive coefficients by increasing white count | White peak | Blue peak |
| --- | --- | --- | --- |
| $`(3,0,0,1,8)`$ | $`1,17,105,329,592,594,298,56`$ | 5 | 12 |
| $`(3,1,0,0,8)`$ | $`1,17,105,329,587,579,283,51`$ | 4 | 13 |

The difference of the two white polynomials is $`5y^4(1+y)^3`$. Thus even the same isolated weak tree can give different peaks when its attachment directions are reversed.

**Shape of the four boundary polynomials.** In the three-state table, aid at the left selects $`v`$ as the output instead of $`u`$. Aid at the right replaces the terminal vector by $`(1,1,1)`$. One way to see the latter is to append a fixed blue bare vertex, which can immediately force the old right endpoint and has weight one. The entire central estimate applies to either output and either terminal vector. The sparse-hub tail proof applies with $`m=0`$, $`N`$ equal to the length of the weak segment and $`d=\deg P_S`$. Adding a white in an all-blue triple still permits the immediate force, and downward closure is preserved. The degree is at least the unaided degree, while $`P_S(1)\le 2^b`$ gives the same high-tilt bound. Hence all four rows are weakly unimodal for sufficiently long segments, with at most two adjacent maxima. Switching left aid changes the mean by the logarithmic derivative of $`v/u`$. The uniform analytic bound for the relative suffix weights bounds this change by $`O_J(1)`$. Reversing the word gives the same bound for switching right aid.

## Global peaks and the effect of cutting a spine edge

First, every global peak of $`c_k t^k`$ lies within $`O_J(1)`$ of $`\mu(t)`$, uniformly on each fixed compact tilt interval $`J`$. At $`t=1`$ this gives an absolute constant $`C_0`$ for ordinary counts at **every** spine length. To prove it, use $`v_t=O_J(N)`$ and Chebyshev's inequality. An interval of $`O_J(\sqrt N)`$ integers carries at least three quarters of the mass, so every global mode $`p`$ has probability at least $`c_J/\sqrt N`$. Its contribution $`(p-\mu(t))^2\Pr_t(K=p)\le v_t`$ then puts it within $`O_J(N^{3/4})`$ of the mean. On the interval from $`t/e`$ to $`et`$, which stays in an enlarged compact interval, we have

```math
\frac{d\mu(t)}{d\log t}=v_t,\qquad c'_J N\le v_t\le C'_J N
```

for sufficiently large $`N`$. Hence there is $`s\in[t/e,et]`$ with $`\mu(s)=p`$. At this integer mean, both adjacent probabilities divided by the central probability are $`1+O_J(1/N)`$. Returning to tilt $`t`$ multiplies these ratios by $`t/s`$ on the right and $`s/t`$ on the left. Since $`p`$ is a mode, both resulting ratios are at most one. Thus $`|\log(s/t)|=O_J(1/N)`$. Integrating the variance upper bound over this log interval gives $`|p-\mu(t)|=O_J(1)`$. The bound $`0\le K\le2N`$ covers all remaining short lengths by increasing the constant. This proof uses only the central estimates.

The argument applies also to the four assisted polynomials. Combined with the bounded change in their means, it puts *all* their global peaks within $`O_J(1)`$ of one another at any fixed tilt in $`J`$. For a segment of length $`\ell`$, if an integer $`k`$ is one row's mean at a tilt in $`J`$, the tilt realizing the same mean in any other row differs by $`O_J(1/\ell)`$ in its logarithm for large $`\ell`$. This follows by integrating the variance lower bound from one row's mean to the other. The integer-mean estimate then shows that the two rows' adjacent coefficient ratios at $`k`$ have quotient $`1+O_J(1/\ell)`$.

**A bridge identity.** Let $`A,B`$ be disjoint rooted connected graphs. Join their roots by a single edge to form $`T`$. Let $`E_A`$ count the white sets on $`A`$ that fail by themselves but succeed after precoloring its root, and $`S_A`$ the ones that succeed in an order with the root never acting as a source. Define $`E_B,S_B`$ likewise. Then

```math
Q_T=Q_AQ_B+S_AE_B+E_AS_B,\qquad
Q_AQ_B\le_{\rm coeff}Q_T\le_{\rm coeff}(1+2y)Q_AQ_B .
```

If both sides succeed by themselves, interleave their two forcing orders. A next step can be blocked by the new edge only when its own root is blue and the opposite root white. Both orders cannot be blocked at once. Once one order finishes, its blue root allows the other to finish. If a side fails by itself, it needs a force across the bridge. Only one direction is possible. The source root must reserve its force for the bridge, and the receiving side succeeds with its root precolored. Conversely the source side can complete an order without using its root, then force across the bridge and finish the receiving side. This proves the identity. The coefficientwise bounds follow by $`S_A\le Q_A`$ and the root-deletion injection $`E_A\le yQ_A`$, with the analogous bounds on $`B`$. Two cuts bounding an internal segment thus give a coefficientwise comparison with the product of the three separated polynomials, between that product and $`(1+2y)^2`$ times it.

For a cut along a caterpillar spine, root each component at its cut endpoint and order its spine from that endpoint toward the far end. The backward recurrence starts at the far end and prefixes the cut endpoint last. Here $`u=Q`$, $`v=Q+E`$ and $`w=S`$ by the definitions of the three states. Put $`h=E/Q`$ and $`j=S/Q`$ for each segment. The exact correction factor is

```math
R=\frac{Q_T}{Q_AQ_B}=1+j_Ah_B+h_Aj_B,\qquad 0\le h(t)\le t,\quad 0\le j(t)\le1 .
```

The fair mean is the expected size when each successful white set has the same weight, namely $`\mu(1)`$. Its change at the cut is the derivative of $`\log R`$ with respect to $`\log t`$ at $`t=1`$. This derivative admits an explicit bound. For a nonempty suffix write $`\nu_i`$ for the fair mean in coordinate $`f_i`$, the logarithmic derivative of $`f_i`$. Extending by two positions gives $`\nu'_i=\sum_{j,r}p_{ijr}(r+\nu_j)`$. The two-position real kernel at $`t=1`$ contracts by at most $`15/16`$ and $`0\le r\le4`$. The range $`\omega=\max_i\nu_i-\min_i\nu_i`$ therefore obeys $`\omega'\le4+(15/16)\omega`$. The effective terminal coordinates have mean zero, and a single initial extension has range at most two. Induction gives $`\omega\le64`$.

Use a dot for differentiation with respect to $`\log t`$ at one. Since $`1+h=v/u`$ and $`j=w/u`$, we have $`|\dot h|\le64(1+h)`$ and $`|\dot j|\le64j`$. Write $`x=j_Ah_B`$ and $`z=h_Aj_B`$. Then

```math
|\dot x|+|\dot z|\le128(x+z)+64(j_A+j_B)\le128(1+x+z).
```

Dividing by $`R=1+x+z`$ proves $`|\mu_T(1)-\mu_A(1)-\mu_B(1)|\le128`$. Two cuts give a bound of $`256`$ for the difference between the original fair mean and the sum of the three fair means.

**Peak gluing.** For a single spine cut let $`p,p_A,p_B`$ be arbitrary global peak indices in white numbering. The mode-to-mean bound gives

```math
|p-p_A-p_B|\le C,\qquad C=128+3C_0.
```

Two cuts give $`2C`$. Blue peak indices obey the same bounds because the total orders add across each cut. These peak comparisons hold even for short spines. For an arbitrarily long mixed weak segment, one may therefore use its isolated peak and the peaks of the exterior components with a bounded error. The four directional polynomials above retain the exact counts when the segment is placed back in the tree. The constants $`128`$ and $`256`$ are numerical bounds for the **fair means**. The peak bound also involves $`C_0`$.

The proof gives existence of the absolute spine threshold $`N_0`$ and peak error $`C`$. Numerical values for them remain undetermined. A caterpillar counterexample would have every spine representation shorter than $`N_0`$. A fixed short spine still permits unbounded leaf clusters, so unimodality for all caterpillars, and the question for general trees, remain open.
