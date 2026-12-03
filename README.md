# Mathematics research

**English** · [简体中文](README.zh-CN.md)

## Topics

[Open questions](#open-questions) · [Theorems and counterexamples](#theorems-and-counterexamples) · [Specific cases and constructions](#specific-cases-and-constructions)

Expand a topic to read its question or results. Each topic has an ID made up of M and three digits, shared across languages and follow-up results.

### Open questions

<a name="m002"></a>

<details>
<summary><strong>M002 Toeplitz bandwidth and sums of squares</strong> · Proved (convergence) · Exact threshold open · <a href="https://github.com/puzi12138/toeplitz-sos-bandwidth">Repository</a></summary>

For real Toeplitz matrices, the largest half-bandwidth admitting a sum-of-squares representation of the Böttcher–Wenzel form, divided by the matrix order, converges to the first bandwidth ratio where the continuous multiplier equals one. Every ratio where the multiplier equals one lies strictly between 0.99218841 and 1. The exact limit and whether the multiplier can equal one on an interval of positive length remain open.

[Certified numerical bounds](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/corner-transfer/README.md) · [Fixed-rank error bounds and endpoint conditions](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/critical/README.md) · [Proof](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/toeplitz-sos-threshold-selection.md) · [Earlier bandwidth bounds](proofs/banded-toeplitz-bw.md) · [Continuum formulation](proofs/toeplitz-sos-bandwidth-limit.md) · [Threshold bounds](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/threshold-location/toeplitz-threshold-location.md) · [Certified interval search](https://github.com/puzi12138/toeplitz-sos-bandwidth/blob/1387be9817163633545bbe18db17ca66aa8d590d/proofs/threshold-location/threshold-bracketing.md)

</details>

<a name="m003"></a>

<details>
<summary><strong>M003 Uniform convolution with four-point support</strong> · Partially proved</summary>

If two independent finitely supported integer variables sum to a uniform law on its support and one variable takes four values, must each variable be uniform on its own support? The four-point support determines a computable length of consecutive sums that forces both variables to be uniform. If the entire sum support consists of equally spaced copies of a block, with spacing greater than its span, at most four points per block suffice for uniformity of both variables regardless of their support sizes.

For normalized weights $`s,t`$ at inner exponents $`pd,qd`$ with $`p,q`$ coprime, $`d\ge1`$, $`0\lt s\le1`$ and $`0\lt t\lt1`$, every uniform sum satisfies $`w\lt K(p,q)d`$, where $`w`$ is the fourth exponent and $`K(p,q)`$ is computable. For $`(p,q)=(2,3)`$, the cutoff $`128`$ suffices under the additional condition $`s+t\le1`$. [Proof of the fixed-ratio bound](proofs/four-point-inner-ratio.md)

When $`t=1`$, every fixed ratio has a computable distant-endpoint fairness bound through degree five, and through degree seven if $`q\gt 3\lfloor p/2\rfloor`$. For $`0\lt s\lt 1`$, varying ratios with $`w=iv+ju`$, $`i,j\ge1`$ and $`ju\lt v`$ require $`(1-s)j\lt 8i`$ and $`tj\lt 192i`$. An open region of inner weights has positive coefficient error for all four-point supports. [Theorems, error bounds and exact certificates](proofs/four-point-weight-and-span.md)

For $`w=2v+ju`$ and $`ju\lt v`$, uniformity of the sum rules out $`s\lt 1`$ for every $`j\ge1`$. All weights give fairness for $`1\le j\le8`$, and the fourth-row proof extends it to $`j=9`$. For $`j\ge10`$ only the boundary $`s=1`$, $`0\lt t\lt 1`$ remains open. [Second-layer fairness theorem](proofs/four-point-second-layer-fairness.md)

Repeating a block at a spacing greater than its span preserves exactly its nonuniform four-point factors. A block with at most thirteen occupied sites therefore excludes all such factors. Any counterexample needs at least fourteen output sites, and if the four-point exponents have greatest common divisor one, the output must meet every residue class modulo each of 2 through 6. For a sumset $`A+D`$ satisfying $`(A+A-A)\cap(D-D-D)=\{0\}`$ with $`0\in A\cap D`$, every ordered normalized nonnegative factorization splits into factorizations on the two coordinates.

[Single-block reduction](proofs/four-point-exact-repetition.md) · [Coordinate factorizations](proofs/four-point-coordinate-factorizations.md) · [Output size and residue classes](proofs/four-point-output-residues.md)

For a uniform sum with a four-point summand of span $`w`$, both summands are uniform exactly when the other support contains no two points a distance $`w`$ apart. In an unfair realization, the output must contain two translates of the four-point support that meet at an endpoint. Finite-group labels can force this same seven-point pattern into every output layer.

[Span criterion and seven required sites](proofs/four-point-required-span-difference.md) · [Four-overlap labeling theorem](proofs/four-point-four-overlaps.md) · [Connected label differences](proofs/four-point-label-collisions.md) · [Limits of bounded overlaps](proofs/four-point-label-limits.md) · [Minimum group order](proofs/four-point-label-order.md)

[Midpoint theorem](proofs/four-point-midpoint-all.md) · [Finite weight candidates](proofs/four-point-finite-candidates.md) · [Further support families](proofs/four-point-initial-progression.md) · [Gap bound](proofs/four-point-gap-bound.md) · [Integer-mean examples](proofs/four-point-integer-mean-examples.md) · [Semigroup test](proofs/four-point-semigroup-boundary.md) · [Fixed-support decision](proofs/four-point-fixed-support-decision.md) · [Overlap propagation](proofs/four-point-overlap-propagation.md) · [Totally real weights](proofs/four-point-totally-real-reflection.md) · [Bounded runs of ones](proofs/four-point-bounded-one-runs.md) · [Repeated blocks and finite decision](proofs/four-point-repeated-cells.md)

</details>

<a name="m005"></a>

<details>
<summary><strong>M005 Weighted tree colorings</strong> · Partially proved</summary>

A rooted tree of height at most three may use a different positive odd subdivision length at each depth. Every resulting tree satisfies the path comparison. If edges draw lengths independently from a finitely supported odd-length law for each depth, the comparison holds in expectation with a path of the sampled order. Both inequalities are strict for a nonpath base at unequal weights. Further criteria cover three consecutive intervals of constant layer width and compare rooted trees of any height at each root color. [Three-layer subdivisions and layer widths](proofs/weighted-tree-colorings-three-layers.md) · [Rooted tree comparison](proofs/weighted-tree-colorings-rooted-comparison.md)

For any positive real weights on three or more colors, every tree of diameter at most six has total coloring weight at least that of the path on the same number of vertices. At unequal weights every nonpath gives strict inequality. The order, vertex degrees and multiplicities of equal weights are unrestricted. [Diameter six and equality](proofs/weighted-tree-colorings-diameter-six.md) · [The odd-order diameter-five proof](proofs/weighted-tree-colorings-diameter-five-all.md)

For a tree with bipartition sizes $`a\ge b`$, the same conclusion holds at any diameter if $`4a\ge5b+2`$. [Bipartition criterion](proofs/weighted-tree-colorings-bipartition.md)

For a base tree of diameter at most six, a single subdivision length common to all edges may be any positive integer. [Uniform subdivisions](proofs/weighted-tree-colorings-diameter-six.md)

For even-order trees, the path comparison is strict at unequal weights if exactly one segment between successive branching vertices has odd length and it contains a central edge of a longest path. [Reflection at an odd connector and the depth criterion](proofs/weighted-tree-colorings-odd-connector-reflection.md)

Two finite tests cover every $`q\ge3`$ and all positive color weights. They ask whether the path minimizes the total weight of proper colorings and whether every nonpath has strictly greater weight at unequal weights. If either assertion fails, some tree on at most $`10^{270}`$ vertices witnesses the failure at the original weights with all multiplicities. Allowing a different palette gives a witness within this order bound using $`3\le q<10^{292}`$ colors, counting colors of equal weight separately. Neither test has been run.

[Overview](proofs/weighted-tree-colorings.md) · [Decision for all color counts](proofs/weighted-tree-colorings-unrestricted-decision.md) · [Order at the original weights](proofs/weighted-tree-colorings-same-palette-order.md) · [Distinct weight values](proofs/weighted-tree-colorings-weight-classes.md) · [Odd-path replication and small trees](proofs/weighted-tree-colorings-odd-path-replication.md)

[Finite test and leaf bound](proofs/weighted-tree-colorings-finite-decision.md) · [Near two colors](proofs/weighted-tree-colorings-two-color-boundary.md) · [Absolute dominant-color threshold](proofs/weighted-tree-colorings-dominant-color.md) · [Perron weight condition](proofs/weighted-tree-colorings-perron.md) · [Five weight values](proofs/weighted-tree-colorings-five-values.md)

</details>

<a name="m017"></a>

<details>
<summary><strong>M017 Counting longest snakes on square grids</strong> · Partially proved</summary>

<!-- m017-six-begin -->

On the $`n`$-by-$`n`$ square let $`T_n`$ be the greatest number of cells inducing a path, and put $`Q_n=3T_n-2n^2+4n`$. We have $`Q_n=35`$ for $`n\equiv1\pmod6`$ from $`n=181`$, and $`Q_n=38`$ for $`n\equiv4\pmod6`$ from $`n=112`$. The least eventual period of $`Q_n`$ is exactly six. In each of the other four classes the upper and lower bounds differ by one cell. For $`n\ge13{,}047`$, $`T_{n+6}=T_n+8n+16`$. At fixed nonnegative deficit $`d`$, each specified symmetry has the same existence status six side lengths later for $`n\ge13{,}047+3{,}306d`$. Placements, congruence classes and symmetric shapes of length $`T_n-d`$ satisfy an explicit common linear recurrence on each of the six progressions. The four remaining length corrections, the initial count data and the shortest counting recurrences remain undetermined. The recurrence applies for $`n\ge1{,}200{,}000(d+1)`$ and uses a specified squarefree degree-35 polynomial raised to $`20{,}000(d+1)`$.

[The exact fourth residue](proofs/grid-snakes-residue-four.md) · [Independent six-phase corner certificate](proofs/grid-snakes-phase-anchor-audit.md) · [Sharper sufficient onset](proofs/grid-snakes-six-step-sharper.md) · [The improved six-step onset](proofs/grid-snakes-six-step-onset.md) · [Six-step recurrence for the square maximum](proofs/grid-snakes-six-step.md) · [An explicit recurrence for the three counts](proofs/grid-snakes-square-recurrence.md) · [Order of the shortest recurrences](proofs/grid-snakes-recurrence-order.md) · [Exact growth on residue four](proofs/grid-snakes-growth-four-exact.md) · [Different exponential rates for longest shapes](proofs/grid-snakes-growth-split.md) · [Sector transfer spectrum](proofs/grid-snakes-sector-spectrum.md) · [Phase-dependent corner bounds](proofs/grid-snakes-square-explicit-phase.md) · [Even symmetric paths](proofs/grid-snakes-even-symmetry-exact.md) · [Diagonal reflection and the square optimum](proofs/grid-snakes-diagonal-optimum.md) · [The exact symmetric maximum](proofs/grid-snakes-symmetric-maximum.md)

For every $`n\ge301`$ all longest shapes are asymmetric, so each has eight placements. For $`n\ge589`$ the symmetric maximum is $`B_n+2\mathbf{1}_{3\nmid n}`$, where $`B_n`$ is Beregovsky’s diagonal lower bound. For longest shapes, the limits of the $`n`$th root of the count on residues one and four modulo six are approximately 3.918555 and 3.460907, respectively. [Sharp symmetry thresholds](proofs/grid-snakes-symmetric-peak.md) · [Diagonal reflection](proofs/grid-snakes-diagonal-optimum.md) · [Even symmetric paths](proofs/grid-snakes-even-symmetry-exact.md) · [Growth on residue classes](proofs/grid-snakes-growth-split.md)

<!-- m017-six-end -->

[Three counting functions on squares](proofs/grid-snakes-square-counts.md) · [Independent length-periodicity proof](proofs/grid-snakes-square-periodicity.md) · [Rectangle perimeter term and interior structure](proofs/grid-snakes-second-term.md) · [Rectangle construction](proofs/grid-snakes-rectangle-construction.md) · [Improved square corners](proofs/grid-snakes-improved-corners.md)

The number of longest shapes is $`\exp(\Theta(n))`$. Earlier bounds quantify the growth of the longest and prescribed-length families. [Longest shapes and symmetry](proofs/grid-snakes-extremal-entropy.md) · [Growth rates at prescribed lengths](proofs/grid-snakes-bulk-switches.md)

The exact triples (maximum order, shapes, symmetric shapes) are (77, 297, 6) at side 11 and (92, 144, 0) at side 12. Fixed-height strips have a separate counting theorem. The three-row results use de Wouters d’Oplinter’s 2015 classification. [Finite square checks](proofs/grid-snakes.md) · [Strip theorems and square symmetries](proofs/grid-snakes-strip-counts.md)

</details>

<a name="m019"></a>

<details>
<summary><strong>M019 Zero forcing on trees</strong> · Partially proved</summary>

A nontrivial tree with $`n`$ vertices and $`L`$ leaves has weakly unimodal ordinary counts when $`n\ge4L^2-6L-1`$. All three-arm trees and all caterpillars with a sufficiently long spine also have weakly unimodal counts. The general tree question remains open.

[Unimodality criterion](proofs/zero-forcing-trees/witness-width.md) · [Long spines](proofs/zero-forcing-trees/long-spines.md) · [Four-cluster finite witnesses](proofs/zero-forcing-trees/four-cluster-witnesses.md) · [Results and proofs](proofs/zero-forcing-trees/README.md)

</details>

<a name="m020-lattice-caps"></a>

<details>
<summary><strong>M020 Caps in four-dimensional integer boxes</strong> · Proved (limit formula and lower bound) · Sharp growth open</summary>

Eight diagonal directions give a lower-bound coefficient of $`15\cdot2^{5/3}/16`$. The limit of the capacity divided by $`L^{8/3}`$ equals the supremum of the finite-box ratios.

[Theorems, proofs and companion papers](proofs/general-position-subset-sums/affine-caps.md)

</details>

<a name="m021"></a>

<details>
<summary><strong>M021 Circumscribed quadrilateral area for convex hexagons</strong> · Partially proved</summary>

The enclosing chord-quadrilateral area ratio has a strict local maximum of $`4/3`$ at the affine-regular hexagon. The same sharp bound holds for two pairs of parallel sides. If the open general conjecture fails, some maximizer lies on one of finitely many algebraic sets of dimension at most four.

[Parallel diagonals and the equal-area family](proofs/hexagon-chord-quadrilaterals/parallel-diagonals.md) · [Four-dimensional reduction](proofs/hexagon-chord-quadrilaterals/counterexample-reduction.md) · [Local maximum and threefold symmetry](proofs/hexagon-chord-quadrilaterals/local-maximum.md) · [Linear stability](proofs/hexagon-chord-quadrilaterals/linear-stability.md) · [Parallel sides and alternating supports](proofs/hexagon-chord-quadrilaterals/parallel-sides.md) · [Original conjecture](https://arxiv.org/html/2610.08168v1#S2)

</details>

<a name="m027"></a>

<details>
<summary><strong>M027 Cross-products of linear-extension counts for width-three posets</strong> · Partially proved</summary>

Let $`P`$ be a finite poset of width at most three and fix three distinct elements $`x,y,z`$. Write $`L(v)`$ for the position of $`v`$ in a linear extension $`L`$. For positive integers $`a,b`$, let $`F(a,b)`$ count the extensions with $`L(y)-L(x)=a`$ and $`L(z)-L(y)=b`$. Must the following inequality always hold?

$`F(a+1,b)\,F(a,b+1) \ge F(a,b)\,F(a+1,b+1)`$

Adjoining a chain of any length to a poset of width at most two preserves the inequality on every positive gap rectangle when all three marks lie in the original poset. The same conclusion holds when at least two marks lie on the chain, for a base poset of any width. For two posets joined solely at the middle mark, the rectangle inequality also holds at every width if each outer mark has a fixed rank in its own piece. The general width-three question remains open. [Middle-mark gluing theorem](proofs/middle-mark-gluing.md) · [Three marks in the width-two base](proofs/width-two-base-chain-insertion.md) · [Marks on the chain and fixed-rank cases](proofs/independent-chain-cross-products.md) · [Width-two theorem of Chan, Pak and Panova](https://arxiv.org/abs/2104.09009) · [简体中文](README.zh-CN.md#m027)

</details>

<a name="m028"></a>

<details>
<summary><strong>M028 Three planks with independent normals</strong> · Partially proved</summary>

Suppose three closed planks cover a compact convex set $`K\subset\mathbb R^3`$ with nonempty interior. A plank is the region between two parallel planes, including its boundary. Let the planks have linearly independent unit normals $`u_1,u_2,u_3`$ and widths $`t_1,t_2,t_3`$. Write $`w_K(u)`$ for the length of the orthogonal projection of $`K`$ onto a line in direction $`u`$. Must their relative widths satisfy the inequality below?

$`\frac{t_1}{w_K(u_1)}+\frac{t_2}{w_K(u_2)}+\frac{t_3}{w_K(u_3)}\ge 1`$

Every finite plank cover of a three-dimensional convex body has total relative width at least 0.7394854882. The proof gives an exact algebraic constant. The proposed lower bound of one for three independent normals remains open.

[Universal lower bound and proof](proofs/m028-spatial-planks.md) · [Bakaev and Yehudayoff’s bound](https://arxiv.org/abs/2602.20290) · [简体中文](README.zh-CN.md#m028)

</details>

### Theorems and counterexamples

<a name="m024"></a>

<details>
<summary><strong>M024 Infinite divisibility of hitting times for reversible random walks</strong> · Proved · <a href="https://github.com/puzi12138/reversible-walk-hitting-times">Repository</a></summary>

On a finite connected simple graph, the first hitting time for every ordered pair of distinct vertices is infinitely divisible for every choice of positive conductances and vertex masses if and only if every simple cycle has at most four edges. When the condition fails, unit masses and positive rational conductances suffice to give a counterexample.

[Classification and proof](https://github.com/puzi12138/reversible-walk-hitting-times/blob/main/README.md) · [Fill on birth-and-death chains](https://arxiv.org/abs/0707.4042) · [Miclo on absorption times](https://numdam.org/articles/10.1051/ps:2008037/)

</details>

<a name="m025"></a>

<details>
<summary><strong><a href="https://github.com/puzi12138/enclosing-triangle-stability">M025 Stability of reconstruction from enclosing triangles</a></strong> · Proved</summary>

The smallest enclosing scale in every rotation of a fixed isosceles triangle determines a planar convex body up to translation when the normal angle is irrational in units of π. For bodies in the unit disk and an angle of bounded type, the sharp worst-case Hausdorff error has order $`\varepsilon^{2/3}`$ under uniform data error $`\varepsilon`$. For every irrational angle, adjacent continued-fraction denominators determine the error bound at each scale.

[Theorem and proof](https://github.com/puzi12138/enclosing-triangle-stability/blob/6df0341cb26892dbf2d28ffea9be1b5073193ae1/README.md)

</details>

<a name="m026"></a>

<details>
<summary><strong>M026 Target pebbling on unicyclic graphs</strong> · Proved · <a href="https://github.com/puzi12138/unicyclic-target-pebbling">Repository</a></summary>

For every finite connected simple unicyclic graph and every prescribed nonnegative integer demand, a structural formula gives the least total number of pebbles that guarantees the demand from every initial placement. The proof characterizes all maximum failing placements by reducing the attached trees to integer balances on the cycle. For zero demand the threshold is zero and every placement succeeds.

[Formula and extremal placements](https://github.com/puzi12138/unicyclic-target-pebbling/blob/main/README.md)

</details>

<a name="m001"></a>

<details>
<summary><strong>M001 Greedy multilabel assignment</strong> · Proved · <a href="https://github.com/puzi12138/k-bp-greedy-ratios">Repository</a></summary>

For every fixed label count with equal integer capacities, an ordered list of candidates gives the exact worst-case greedy ratio when $`0\le\beta\lt\alpha\lt1`$. The finite ratios approximate the equal-capacity limit with an explicit $`O(n^{-1})`$ error bound. Three labels with three slots each give 8694/27065 at curvatures (0.9, 0.2). At actual submodular curvature one, a rational recurrence gives the exact ratio for every prescribed positive integer capacity vector on two or more labels.

[Main results](https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/README.md) · [Finite equal capacities](https://github.com/puzi12138/k-bp-greedy-ratios/blob/070709b141c2bcd1483c07c51fb90217135291d0/proofs/k-bp-finite-branches/finite-branch-index.md) · [Capacity proportions](https://github.com/puzi12138/k-bp-greedy-ratios/blob/main/proofs/k-bp-fixed-n-directions/capacity-directions.md) · [Arbitrary capacities at curvature one](https://github.com/puzi12138/k-bp-greedy-ratios/blob/070709b141c2bcd1483c07c51fb90217135291d0/proofs/k-bp-alpha-one-capacities/general.md) · [Switches, evaluation, and scaling](https://github.com/puzi12138/k-bp-greedy-ratios/blob/070709b141c2bcd1483c07c51fb90217135291d0/proofs/k-bp-alpha-one-followup/REPRODUCE.md)

</details>

<a name="m004"></a>

<details>
<summary><strong>M004 Simultaneously optimal transport on trees</strong> · Proved · <a href="https://github.com/puzi12138/tree-simultaneous-optimal-transport">Repository</a></summary>

There is a sharp test size for simultaneous pairwise $W_1$ optimality on trees of degree bound at most four, and no finite bound from degree five onward.

[Classification and proofs](https://github.com/puzi12138/tree-simultaneous-optimal-transport)

</details>

<a name="m006"></a>

<details>
<summary><strong>M006 Half-distance walk on spheres</strong> · Proved (dimension classification) · <a href="https://github.com/puzi12138/half-distance-walk-on-spheres">Repository</a></summary>

The normalized first-passage step count has a Gaussian limit on every bounded $C^1$ domain in dimensions 2–5. In every dimension 6 and higher, some bounded $C^1$ domains violate this limit.

[Dimension classification and proofs](https://github.com/puzi12138/half-distance-walk-on-spheres)

</details>

<a name="m007"></a>

<details>
<summary><strong>M007 Repeated Blackwell dominance</strong> · Proved · <a href="https://github.com/puzi12138/sparse-blackwell-dominance">Repository</a></summary>

A criterion determines eventual Blackwell dominance for finite two-state experiments on a common geometric likelihood-ratio grid with the same extreme ratios.

[Criterion and proofs](https://github.com/puzi12138/sparse-blackwell-dominance)

</details>

<a name="m008"></a>

<details>
<summary><strong>M008 Random widths of polygons</strong> · Proved · <a href="https://github.com/puzi12138/polygon-width-convex-order">Repository</a></summary>

At fixed perimeter and side count, a convex polygon minimizing every expected convex loss of width in a uniformly random direction exists exactly when the side count has an odd divisor greater than one. The common minimizers are the Reinhardt polygons.

[Complete classification and proofs](https://github.com/puzi12138/polygon-width-convex-order) · [Convex-order bounds](proofs/polygon-width-convex-order.md)

</details>

<a name="m009"></a>

<details>
<summary><strong>M009 Fast and slow clocks on even cycles</strong> · Proved · <a href="https://github.com/puzi12138/alternating-cycle-clocks">Repository</a></summary>

In random greedy selection on an even cycle with equal numbers of fast and slow exponential clocks, alternating the rates maximizes the expected number of selected vertices.

[Proof and certificates](https://github.com/puzi12138/alternating-cycle-clocks)

</details>

<a name="m010"></a>

<details>
<summary><strong>M010 Binary single-wildcard cycles</strong> · Proved · <a href="https://github.com/puzi12138/binary-single-wildcard-upcycles">Repository</a></summary>

Binary universal partial cycles with one wildcard per window exist, for orders at least two, exactly at orders $4,8,16,\ldots$.

[Classification and construction](https://github.com/puzi12138/binary-single-wildcard-upcycles)

</details>

<a name="m011"></a>

<details>
<summary><strong>M011 Penney&#x27;s game for permutations</strong> · Proved (sharp asymptotic) · <a href="https://github.com/puzi12138/permutation-penney-rotation">Repository</a></summary>

The smallest winning advantage of moving the last entry of the first player's pattern to the front has a sharp asymptotic formula.

[Asymptotic formula and proof](https://github.com/puzi12138/permutation-penney-rotation)

</details>

<a name="m012"></a>

<details>
<summary><strong>M012 First divisor-sum peaks</strong> · Proved · <a href="https://github.com/puzi12138/divisor-sum-peaks">Repository</a></summary>

An asymptotic formula gives the first integer whose divisor sum exceeds those at every prescribed nonzero shift by a given factor.

[Asymptotic theorem](https://github.com/puzi12138/divisor-sum-peaks)

</details>

<a name="m013"></a>

<details>
<summary><strong>M013 Digit-product cycles</strong> · Proved (exact algorithm) · <a href="https://github.com/puzi12138/digit-product-cycles">Repository</a></summary>

For every positive integer multiplier cap, a finite graph algorithm gives the exact largest positive integer that can return to itself. The algorithm has been run for caps through 50.

[Reduction and checks](proofs/digit-product-cycles.md)

</details>

<a name="m018"></a>

<details>
<summary><strong>M018 Local frequencies in consecutive pattern avoidance</strong> · Proved · <a href="https://github.com/puzi12138/consecutive-pattern-frequencies">Repository</a></summary>

With consecutive 123, 132 and 312 forbidden, the limiting window probabilities of 213, 231 and 321 are 1/2, 1/2 and 0. The 321 count has different even- and odd-site weights under a common Gaussian profile with asymptotic variance $`2n/(\log n)^2`$.

[Limiting frequencies](proofs/consecutive-pattern-frequencies/proof.md) · [Leading constant](proofs/consecutive-pattern-frequencies/leading-constant.md) · [Lambert W estimate](proofs/consecutive-pattern-frequencies/lambert-estimate.md) · [Gaussian fluctuations](proofs/consecutive-pattern-frequencies/singleton-fluctuations.md) · [Local singleton probabilities](proofs/consecutive-pattern-frequencies/local-limit.md) · [Local 321 probabilities](proofs/consecutive-pattern-frequencies/window-321-local.md) · [Parity-mass remainder](proofs/consecutive-pattern-frequencies/parity-remainder.md)

</details>

<a name="m020"></a>

<details>
<summary><strong>M020 Subset sums in three-dimensional general position</strong> · Proved · <a href="https://github.com/puzi12138/general-position-subset-sums">Repository</a></summary>

With every triple linearly independent, the minimum number of distinct subset sums is $`\Theta(n^5)`$. For sums of exactly $`h`$ vectors with $`n^{1/6}\le h\le\sqrt n`$, the minimum is $`\Theta(h^3n^{3/2})`$.

[All subset sums](proofs/general-position-subset-sums/proof.md) · [Square-root and larger layers](proofs/general-position-subset-sums/sparse-layer.md) · [Sixth-root to square-root layers](proofs/general-position-subset-sums/sixth-root-layer.md) · [Tenth-root layers and lattice caps](proofs/general-position-subset-sums/tenth-root-layer.md) · [Thinner layers](proofs/general-position-subset-sums/very-thin.md) · [Four-dimensional lattice caps](proofs/general-position-subset-sums/grid-capacity.md)

</details>

<a name="m022"></a>

<details>
<summary><strong>M022 The root degree of the nearest-predecessor tree on the integer line</strong> · Proved for K = 1 · <a href="https://github.com/puzi12138/nearest-predecessor-root-degree">Repository</a></summary>

With independent uniform arrivals, each integer joins the nearest earlier site, choosing left in a tie. The degree $`D`$ at the origin satisfies $`\Pr(D=1+m)\sim B(\sqrt{2}-1)^m`$ for some $`B>0`$.

Proved for $`K=1`$.

[Huang, Conjecture 4.11](https://arxiv.org/html/2611.29929v1#S4.Thmtheorem11)

</details>

<a name="m023"></a>

<details>
<summary><strong>M023 Hook-length bias in partitions into odd parts</strong> · Disproved (original conjecture) · <a href="https://github.com/puzi12138/hook-length-bias-odd-partitions">Repository</a></summary>

The partitions of 13 into odd parts contain five cells of hook length 10 and six of hook length 11, reversing the proposed inequality for $`k=10`$.

[Exact signs for even lengths 8–20 and bounds for the last negative size](https://github.com/puzi12138/hook-length-bias-odd-partitions/blob/main/supplement.md) · [Growth order of the last negative size](https://github.com/puzi12138/hook-length-bias-odd-partitions/blob/main/growth.md) · [Qu–Zang, Conjecture 1.7 (v1)](https://arxiv.org/html/2501.13753v1#S1.Thmthm7)

[Uniform growth of normalized odd differences](https://github.com/puzi12138/hook-length-bias-odd-partitions/blob/main/increments.md) · [Complete signs for even lengths 10–384](https://github.com/puzi12138/hook-length-bias-odd-partitions/blob/main/increments-finite.md)

</details>

### Specific cases and constructions

<a name="m014"></a>

<details>
<summary><strong>M014 Square triple sums</strong> · Proved for five integers</summary>

Five distinct integers whose every triple sums to a square have minimum total 306,618, attained by a unique set.

[Minimum and proof](proofs/square-triples.md)

</details>

<a name="m015"></a>

<details>
<summary><strong>M015 Six-slot digit equation</strong> · Proved construction · <a href="https://github.com/puzi12138/unique-six-slot-digit-equation">Repository</a></summary>

A six-slot equation has a unique filling under the constraint of exactly three distinct digits, and its solution uses $1,8,9$.

[Uniqueness proof](proofs/unique-digit-equation.md)

</details>

<a name="m016"></a>

<details>
<summary><strong>M016 Approximating $e$ with few digits</strong> · Proved (error bounds) · Optimality open</summary>

Two expressions improve the five- and six-digit entries in a table of approximations to $e$.

[Expressions and error bounds](proofs/compound-interest.md)

</details>
