# Finite witnesses for four leaf clusters on a caterpillar

**English** · [简体中文](four-cluster-witnesses.zh-CN.md) · [Zero forcing on trees](README.md)

Suppose that four leaf clusters growing at different rates produce a decrease followed by a later increase in the zero forcing counts. For the templates below, the same two strict inequalities already occur with bounded integer leaf counts. The bound is computable from the template. The finite cases have not all been decided.

Fix a path and four distinct positions $`J`$ on it. At each $`i\in J`$ attach $`a_i\ge2`$ leaves, with these four integers independently variable. At each other position prescribe zero or one leaf. A blue vertex with exactly one white neighbor may color it blue. Count **all** initial blue sets that eventually color the tree, including disconnected sets. Write $`c_k`$ for the number of successful sets with exactly $`k`$ initially white vertices. Reversing the sequence gives the ordinary blue counts for that particular tree. The question for trees was posed by Newton and Brimkov. [Original question](https://arxiv.org/html/2611.11352v1#S3)

**Four-cluster theorem.** Delete the four centers and their attached leaves, obtaining a fixed forest $`F`$. Set aside path components and any other components whose ordinary count sequence is strictly log-concave on its positive support. Components with constant white polynomial can also be set aside. Let $`c,N,t`$ be the number of remaining components, their total order and their total number of degree-three vertices, with degrees taken **after deletion**. Each of the following is sufficient:

- No components remain, or $`N+4\ge(t+c)(t+c+1)`$.
- At most four degree-three vertices remain. For this assertion the factors one may set aside include every one-branch component and every component with at most fourteen nonleaf vertices.

Under either condition there is an effectively computable $`K`$ such that, for **each fixed pair** $`i\lt j`$, if some leaf counts give $`c_i\gt c_{i+1}`$ and $`c_j\lt c_{j+1}`$, then leaf counts in $`[2,K]^4`$ on the **same template** give both strict inequalities at those same white indices. The blue indices shift when the order changes. The intervals between designated positions and the two end segments may have any fixed lengths. For example, deleting the four centers can leave five separate components with one branch point apiece. All five can be set aside regardless of their arm lengths.

The proof first excludes a fall followed by a rise when *all four* clusters exceed one explicit threshold. A three-variable integer decision then handles each possible choice of a smaller cluster. This last step computes a finite witness box. It does not assert that every violating tuple itself lies in that box. The unrestricted caterpillar question remains open; the separate long-spine theorem gives a uniform positive answer for sufficiently long spines. [Long-spine theorem](long-spines.md)

## Why one cluster can be fixed

Let $`Q_C(y)`$ count successful white sets of component $`C`$ and let $`Q_{\boldsymbol a}(y)=\sum c_k y^k`$. At most one leaf at any center can be white, since two white leaves prevent each other from being forced first. A spare blue leaf can therefore color each center at the outset. These moves can always be made first in a successful schedule: replay the old schedule, skipping targets already blue. A vertex can force at most once.

For $`I\subseteq J`$, fix one distinguished white leaf at each center in $`I`$, and color all other cluster leaves blue. Let $`G_I`$ count the successful original colors on the centers and on $`F`$ by their number of whites, omitting the distinguished leaves from the exponent. These polynomials are independent of the four multiplicities. If all four clusters are marked, every center must use its force on its own leaf. The components of $`F`$ must then color themselves, and the original colors of the centers are free. Thus

```math
D=G_J=(1+y)^4\prod_{C\text{ component of }F}Q_C(y),\qquad
Q_{\boldsymbol a}=\sum_{I\subseteq J}y^{|I|}G_I\prod_{i\in I}a_i .
```

Write $`\delta_i`$ for the number of neighbors of center $`i`$ in $`F`$ and $`e=\sum_{i\in J}\delta_i`$. The order on polynomials in the next display is coefficientwise. For $`i\notin I`$,

```math
G_{I\cup\{i\}}\preceq G_I\preceq(1+\delta_i y)G_{I\cup\{i\}}.
```

Turning the new marked leaf blue gives the first injection. For the second, fix a successful schedule after the centers have turned blue. Add the mark at $`i`$. If $`i`$ would have forced a vertex in $`F`$, make that target initially blue and record its identity. Otherwise record that no target was changed. Replay the schedule and color the new marked leaf last. The new mark changes only the white-neighbor count at $`i`$; its old force has been supplied already. The output and the record recover all original colors. Iterating proves the bounds below, with $`M`$ the largest coefficient of $`D`$ and coefficients outside its support set to zero:

```math
0\le \frac{c_k}{\prod_i a_i}-[y^{k-4}]D
 \le M\left(\prod_{i\in J}\left(1+\frac{1+\delta_i}{a_i}\right)-1\right),
\qquad \deg Q_{\boldsymbol a}=4+\deg D .
```

Indeed a term missing the marks in $`S`$ costs $`\prod_{i\in S}a_i^{-1}`$ and is bounded by the shifted coefficients of $`D\prod_{i\in S}(1+\delta_i y)`$. Its degree, including its $`4-|S|`$ distinguished whites, is at most $`4+\deg D`$. The fully marked term attains that degree.

The first four white steps increase strictly. In a successful $`k`$-white coloring, $`k\lt 4`$, let $`q,p,b`$ count white centers, marked clusters and other whites. After the centers turn blue, at most $`b`$ unmarked centers force, because their targets in $`F`$ are distinct and were initially white. Each of at least $`4-p-b`$ unused unmarked centers can take any of its leaves as a new white vertex. Each of the $`4-q`$ initially blue centers can itself turn white in the initial coloring because its spare leaf will restore it. This gives at least $`2(4-p-b)+4-q=12-2k+q\gt k+1`$ distinct successful extensions. Each $`(k+1)`$-white set has at most $`k+1`$ predecessors.

Suppose $`D`$ increases strictly to one maximum or two adjacent equal maxima and then decreases strictly on its positive support. Put

```math
A=(4+e)(M+1).
```

If $`\min_i a_i\ge A`$, the error above is at most $`M(\exp(1/(M+1))-1)\lt 1`$, using $`\log(1+1/M)\gt 1/(M+1)`$. All errors have the same sign, hence adjacent errors differ by less than one. Every nonzero integer step of $`D`$ retains its sign after the shift by four. The only possible free comparison lies between two adjacent peaks. Together with the first four steps and the exact degree, this proves weak unimodality for all leaf counts in this region, however different their growth rates. [Related one-leaf identity and two-cluster reduction](leaf-parameters.md)

## A condition that rules out three flat peak layers

Consider any nonempty upward-closed family on $`n`$ positions. Its *witness width* $`w`$ is the maximum size of an inclusion-minimal member. Write $`b_k`$ for its ordinary counts and $`p_k=b_k/\binom nk`$. Revealing elements in random order shows that $`p_k`$ is nondecreasing. Two deletions from a uniform $`(k+1)`$-set give, for $`1\le k\lt n`$ and $`w\ge1`$,

```math
k(p_k-p_{k-1})\ge(k-w+1)(p_{k+1}-p_k).
```

To see this, take the second mixed difference of the success indicator over an ordered pair of deletions. A positive contribution requires that the starting set succeeds and that each deletion separately destroys success. If $`d`$ single elements are indispensable, they lie in every minimal witness in the set, so $`d(d-1)\le(w-1)d`$. Average over ordered pairs. The probability of success lost under one deletion is $`p_{k+1}-p_k`$, giving the displayed inequality. [Two-deletion proof](witness-width.md)

Suppose three positive neighboring layers satisfy $`b_{k-1}\ge b_k\le b_{k+1}`$. The first inequality forces $`2k\ge n+1`$. Put $`d=2k-n`$. For $`k\ge w-1`$, substitute $`p_{k-1}\ge(n-k+1)p_k/k`$ and $`p_{k+1}\ge(k+1)p_k/(n-k)`$ into the last display. It gives

```math
(d-1)(n-k)\ge(k-w+1)(d+1),\qquad
n+1\le(d+1)(w-d)\le\left\lfloor\frac{(w+1)^2}{4}\right\rfloor .
```

Thus $`n\ge\lfloor(w+1)^2/4\rfloor`$ rules out such a triple. Indeed this threshold is at least $`2w-2`$, so every candidate $`k`$ satisfies the required lower bound. The case $`w=0`$ gives the binomial sequence. On the positive support a nonincreasing step must now be followed, if there is another step, by a strict decrease. This proves precisely the peak shape needed above.

## The largest minimal forcing set of a subcubic caterpillar

Let $`C`$ be a caterpillar with maximum degree three and $`t\ge1`$ vertices of degree three. Write $`w(C)`$ for the largest size of an inclusion-minimal zero forcing set. Take a leaf-to-leaf path containing all nonleaf vertices. Each degree-three vertex on it has a pendant leaf off the path. Call the vertex and this leaf a *station*, and the degree-three vertex its *root*. The $`t`$ roots divide the path into $`t+1`$ segments, with the roots themselves excluded. An end segment includes its terminal leaf. Consecutive roots may give a segment of length zero. At a root with two pendant leaves, either may be the off-path leaf.

**Sharp width bound.** We have

```math
w(C)\le 2(t+1),\qquad
w(C)=2(t+1)\quad\Longleftrightarrow\quad
\text{every segment contains at least four vertices}.
```

In particular, equality requires $`|V(C)|\ge 6t+4`$.

**Colors on one segment.** Fix an inclusion-minimal forcing set $`B`$. A station contains at most one initial blue vertex, since a blue pendant leaf can immediately color its root. Call this vertex, when present, the station's mark. An adjacent blue pair can sweep its segment in both directions and color the adjoining roots. A blue terminal leaf can do the same on its end segment by itself. In either case all further blue vertices of that segment would be redundant.

In the absence of either starting configuration, retain only the original blue endpoints of the segment. Up to the first force touching the segment, every exterior step can be replayed because exterior vertices see only its endpoints. On a segment with at least two vertices, this first force must enter from a root or start at a blue endpoint beside an already blue root. An interior blue vertex initially has two white neighbors, and an endpoint cannot force its root with its inner neighbor still white. In either case the blue root and the retained or newly blue endpoint now suffice to sweep the segment and restore all its original blues. A segment of at most one vertex already consists entirely of endpoints.

There is one further restriction on an internal segment with both endpoints initially blue and nonadjacent. Choose the first of its adjoining roots to become blue in a successful sequence, counting initial blue roots at time zero. Until then neither isolated endpoint can force, and neither white root can use the far endpoint's color. The chosen root still becomes blue after the far endpoint is deleted. From that root and the retained near endpoint one can sweep the segment and restore the deleted vertex. Thus a segment with two initial blues has an adjacent pair, and a segment with one has a blue endpoint. A segment of the latter kind can clear without using a force from either adjoining root once both roots are blue. On an end segment the single blue is either the terminal leaf or the endpoint next to its blue root.

**Counting.** Let $`d,z,u`$ count the segments with two initial blues, the segments with none, and the unmarked stations, respectively. A segment of length zero counts toward $`z`$. Counting the marks and the segment blues gives

```math
|B|=(t-u)+(t+1-d-z)+2d=2t+1+d-z-u.
```

Between any two successive segments with two blues there must be an unmarked station or a segment with no blue. Otherwise delete the mark of the first station between them. Its root can be colored from the adjacent pair on the left. Every other root in the interval is already blue or can be colored by its marked leaf. All intervening segments can now clear without a root spending a force. Both path neighbors of the first root are blue, so it can restore its deleted mark if that mark was the leaf. This contradicts minimality. The intervals are disjoint, giving $`d-1\le z+u`$ and the asserted bound.

**When equality is possible.** Equality requires $`d\ge1`$, exactly one of these omissions in each interval, and none beyond the first and last segments with two blues. Both end segments must themselves have two blues. Indeed, if the first such segment were internal, delete the mark of its adjoining station on the left. The pair restores its root. The segment to its left contains one blue endpoint and can clear, using the marked root farther left if there is one. The deleted mark can now be restored. Reflection handles the right end.

Consider an interval between successive segments with two blues. Its two boundary roots can be colored from the adjacent pairs. Suppose the interval contains at least two stations, so these boundary roots are distinct.

- If the sole omission is a segment with no blue, every station has a mark. When that segment has positive length, the first force into it must come from an adjoining root. This root's pendant leaf must be initially blue, since a root can force only once. Keep that mark and delete the mark at a different boundary root. With all roots blue, the segments containing a single blue clear without root forces. The root with the retained blue leaf can now force into the remaining segment. For a segment of length zero, either boundary mark can be deleted and no force across the gap is needed. In each case the deleted root is already blue or its deleted leaf can be restored last.
- If the sole omission is an unmarked station at a boundary, delete the opposite boundary mark. Both boundary roots are still supplied by the adjacent pairs, and every intervening segment can clear. If the unmarked station is interior, call its root $`v`$. Deleting either boundary mark still allows us to color every root in the interval except $`v`$ immediately. When a segment beside $`v`$ has its blue endpoint next to the other root, that segment can now sweep up to and including $`v`$. This includes a segment of length one. Otherwise both segments have length at least two and their sole blue vertices are next to $`v`$. Until one of the two outside roots forces into its segment, these vertices each have two white neighbors and $`v`$ and its leaf stay white. Success therefore requires that at least one outside root have an initially blue pendant leaf. Choose the deleted boundary mark to preserve that leaf. Clear all segments away from $`v`$. The root with the retained blue leaf can now force toward $`v`$. Once $`v`$ is blue, the other segment can clear. Both path neighbors of the root whose mark was deleted are finally blue, so the mark can be restored in every case.

Either possibility contradicts minimality. Hence every interval consists of one unmarked station. All segments contain an adjacent blue pair, and all stations are unmarked. If a pair touched an endpoint next to a root, the pair in the segment on the other side of that root could color the root. Retaining only the first pair's endpoint would then suffice to restore its mate. A pair touching a terminal leaf likewise needs only the leaf. Every pair must therefore lie strictly inside its segment, which requires at least four vertices there.

Conversely, if each segment has at least four vertices, choose an adjacent interior pair in each. These pairs sweep all segments and color every root. The roots then color their pendant leaves. Delete any one selected vertex. Its segment now contains a single interior blue vertex with two white neighbors. Every adjoining root must reserve its only force for its own white pendant leaf, and the terminal leaf of an end segment is white. There can be no first force into or within the damaged segment. Thus the chosen set is inclusion-minimal and has size $`2(t+1)`$. The order bound follows by adding the $`2t`$ station vertices to the vertices of the segments.

## Strictly log-concave factors

A path can be set aside. For a path on $`l`$ vertices the ordinary counts divided by $`\binom lj`$ are log-concave. Since the binomial coefficients are strictly log-concave in their positive interior, the ordinary counts are strictly log-concave there. A component with at most fourteen nonleaf vertices can use its nonleaf path as a spine and invoke the existing fourteen-station certificate, which also proves log-concavity after binomial normalization. An isolated vertex has constant white polynomial. [Path calculation](broom.md) · [Fourteen-station proof, code and certificate](fourteen-vertex-segments.md)

A remaining component with one branch point has three arms of lengths $`1,p,q`$ with $`p,q\ge1`$. We give the strict ordinary inequality for every pair of lengths, since it allows an entire component to be removed even when both long arms exceed the certificate length. Use blue counts and put $`B_l(z)=(1+z)^l`$. In a path arm, failure to clear itself means both endpoints are white and there is no adjacent blue pair. In the self-clearing class, the configurations unable to start a force on the initially white parent have the near endpoint blue, the far endpoint white and no adjacent blue pair. Denote the two exceptional polynomials by $`H_l,C_l`$, respectively, and the self-clearing one by $`F_l=B_l-H_l`$. Counting independent positions on a path gives

```math
[z^j]H_l=\binom{l-j-1}{j},\qquad
[z^j]C_l=\binom{l-j-1}{j-1},
\qquad \binom uv=0\ \text{unless }0\le v\le u .
```

If the distinguished length-one leaf is blue, the center can turn blue immediately and help one arm. If the leaf is white, it needs the center's only force. Both other arms must clear themselves, and when the center is white at least one must be able to start it. The center's original color is counted in both cases. The blue polynomial is therefore

```math
Z(z)=(1+z)\bigl[z(B_p B_q-H_pH_q)+F_pF_q\bigr]-C_pC_q .
```

Its positive support is $`2,\ldots,n=p+q+2`$: two terminal leaves on different arms suffice, while a single start can trace only one path. The sharp width bound gives $`w\le4`$. For every interior $`k\ge6`$ the strict rank inequality follows from $`9(n-k)\lt 4(n+1)(k-3)`$ in the two-deletion curvature bound. [Rank inequality](witness-width.md)

For $`k=3,4,5`$ put $`T=k+2`$, $`d=2k-4`$, $`b_j=[z^j]Z`$ and $`R_k=b_k^2-b_{k-1}b_{k+1}`$. On $`p,q\ge T`$ this is a polynomial of total degree at most $`d`$. Indeed the coefficient of $`z^j`$ in $`F_l`$ has degree at most $`j-1`$ in $`l`$ for $`1\le j\le k+1`$ by cancellation of leading terms, the same degree bound holds for $`C_l`$, and both constant coefficients vanish. In the first product use $`B_pB_q-H_pH_q=F_pB_q+H_pF_q`$. The shift by $`z`$ then bounds the degree of $`b_j`$ by $`j-2`$ for $`j=k-1,k,k+1`$. These bounds also hold in the large variable when the other length is fixed below $`T`$.

In the quadrant expand in $`\binom{p-T}{u}\binom{q-T}{v}`$ with $`u+v\le d`$. In each strip $`p\ge T`$, $`1\le q\lt T`$, use the one-variable expansion; symmetry covers the other strips. The coefficients are the forward differences of the displayed formula at the base point. The last column evaluates $`R_k`$ on $`1\le p,q\lt T`$ with $`k\lt n`$. Each cell gives **number of entries, minimum**. The positive constant coefficient and the nonnegative binomial basis prove positivity everywhere on the integer quadrant and strips. [Exact Python certificate](checks/check_y_spider.py)

| Blue index | Degree bound | Quadrant | Strips | Finite square |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 2 | 6, 102 | 12, 53 | 16, 13 |
| 4 | 4 | 15, 374 | 25, 178 | 24, 16 |
| 5 | 6 | 28, 1415 | 42, 665 | 33, 21 |

To multiply the factors back, suppose $`f`$ increases strictly to one or two adjacent maxima and then decreases strictly on its interval of positive support. Extend by zeros and include the two endpoint differences. Its first differences consist of positive entries, at most one zero, and negative entries. Let $`g`$ be a strictly log-concave positive kernel on an interval of at least two indices. At a comparison in the convolution, the weights on these differences are $`g_{k-j}`$. On passing to the next comparison the multiplier $`g_{k+1-j}/g_{k-j}`$ strictly increases with $`j`$ on the overlap. Early entries leave the window and late entries enter. If a window with both signs has a nonpositive sum, the next sum is strictly negative while differences of both signs remain: dropping a positive entry, adding a negative entry or the strict ratio comparison gives strictness. If the overlap has only one sign the same conclusion follows by dropping the last positive or keeping the negative part. A window with a single sign cannot consist entirely of zeros, since the kernel has at least two entries and the two support-end differences are nonzero. Thus the convolution has the same peak shape. A one-term kernel only scales and shifts. Reversal between blue and white counts preserves this argument.

## Applying the order bound and fixing the small cluster

For the components left after setting aside known factors, minimal blue sets are disjoint unions of minimal blue sets in their components. Include the four free center positions. Their original colors contribute $`(1+z)^4`$ on the blue side and do not change the witness width. The resulting family has $`N+4`$ positions and $`w\le2(t+c)`$. The no-valley criterion applies when $`N+4\ge(t+c)(t+c+1)`$; if $`c=0`$, the polynomial is just $`(1+z)^4`$. Reversing the counts and multiplying back the strictly log-concave factors gives the required shape of $`D`$.

For the four-branch assertion, set aside all the paths, one-branch components and components covered by the fourteen-station certificate. Each remaining component with $`t_j`$ branch vertices has $`t_j+2`$ leaves by the degree sum. It has at least fifteen nonleaf vertices, so $`N\ge17c+t`$. If $`t\le4`$, each remaining component has at least two branch vertices, hence $`c\le2`$.

- For $`c=2`$ necessarily $`t=4`$ and $`N+4\ge42=(t+c)(t+c+1)`$.
- For $`c=1`$ and $`t\le3`$ we have $`N+4\ge21+t\ge(t+1)(t+2)`$.
- For $`c=1`$ and $`t=4`$ we have $`N+4\ge25`$, enough when $`w\le9`$. The only other possibility is $`w=10`$. Equality in the sharp width bound forces $`N\ge28`$, giving $`N+4\ge32\gt \lfloor 11^2/4\rfloor=30`$.

Thus in every case a failure must have $`a_i\lt A`$ at some one of the four specified positions. Fix that position and its value in $`[2,A-1]`$. For a pair of white steps $`i\lt j`$, both $`c_i-c_{i+1}`$ and $`c_{j+1}-c_j`$ are integer polynomials of degree at most one in each of the three remaining variables, by the marked-leaf expansion. The appendix decides their simultaneous strict positivity. For every feasible branch, increasing integer boxes eventually produce a witness in that branch. There are finitely many branches and layer pairs, since $`4+\deg D`$ bounds all white indices independently of the leaf counts. The maximum of the witness coordinates found, the finitely many fixed values, and $`2`$ gives a common computable $`K`$. This completes the reduction.

## Appendix. Deciding the two layer inequalities in three integer variables

Let $`P,Q\in\mathbb{Z}[x,y,z]`$ have degree at most one in each variable. There is an algorithm to decide whether some integers $`x,y,z\ge2`$ satisfy both $`P\gt0`$ and $`Q\gt0`$. When the answer is affirmative, a search through increasing integer boxes finds a witness. The three coordinates may grow at independent rates.

For the tree application, fix the two white-layer indices $`i\lt j`$ and take $`P=c_i-c_{i+1}`$ and $`Q=c_{j+1}-c_j`$. A successful white set contains at most one leaf in each variable cluster. Once the marked clusters and one representative leaf in each are fixed, each variable center can be colored by a spare blue leaf. The remaining count is independent of the three multiplicities. Restoring the leaf choices multiplies it by the product of the marked multiplicities. This gives the required integer multiaffine expressions for the same two indices throughout the decision.

### The quadratic decision used below

Grunewald and Segal give an algorithm for the existence of a positive integer solution to one rational quadratic equation in any number of variables. We need one such equation together with finitely many rational affine constraints on nonnegative integers. An integer-valued strict inequality $`T\gt0`$ is $`T\ge1`$. Rational inequalities can first be cleared of denominators. [F. Grunewald and D. Segal, *On the integer solutions of quadratic equations*, J. Reine Angew. Math. 569 (2004), 13–45](https://ora.ox.ac.uk/objects/uuid%3Ab286f93c-7ace-4de8-9606-e3f65a93dfdd)

To see why the positive-integer version suffices, compute the vertices of the affine feasible region and integral vectors $`r_1,\ldots,r_s`$ generating its recession cone. A nonempty rational polyhedron in the nonnegative orthant is the sum of its bounded vertex hull and that cone. For any feasible integer point, subtract the integer parts of its ray coefficients times the corresponding generators. The resulting feasible integer base point lies in the vertex hull plus the bounded sum of the segments $`[0,r_i]`$. Enumerate the feasible integer points $`v`$ in a box containing the vertex hull plus all these segments. Every feasible integer point then has the form $`v+\sum_i n_ir_i`$ for one of these bases and integers $`n_i\ge0`$, and every such expression is feasible. Substitution in the single equation, with $`n_i+1`$ as positive integer unknowns, gives finitely many instances of the quoted result. Empty polyhedra, constant equations and affine equations are decidable directly.

In particular, fixing any coordinate leaves a two-variable slice that can be decided immediately. In variables $`x,y`$ introduce $`w=xy`$. Both sign constraints become affine in $`x,y,w`$, and $`w=xy`$ is the sole quadratic equation. Thus, whenever the proof increases a cutoff $`A`$, all cases with a coordinate in $`[2,A-1]`$ are covered by finitely many such slices. We may work on $`x,y,z\ge A`$.

### Proof of the decision

**The cubic monomial.** Take $`A`$ greater than one and the sum of the absolute values of the coefficients of each input polynomial. After division by $`xyz`$, all terms below degree three have total absolute value less than one. An input with a nonzero $`xyz`$ coefficient therefore has its sign determined. A negative sign rules out this region. A positive sign leaves at most one multiaffine inequality. After shifting each variable by $`A`$, that inequality has a nonnegative integer solution exactly when its expansion has a positive coefficient. To realize one, set all variables outside its monomial to zero and all variables in its monomial equal to a sufficiently large integer. The chosen monomial is then the unique term of highest degree. A positive constant is realized at the origin.

**Dependent quadratic parts.** We are left with degree at most two. Write $`u,v`$ for the coefficient rows of $`P,Q`$ in the order $`(yz,xz,xy)`$. If both rows vanish, only affine constraints remain. If the rows span a line, exchange the two inputs if necessary so that $`u\ne0`$. Choose a rational $`c`$ such that $`S=Q-cP`$ is affine. With the integer $`k=P`$, the conditions are the single quadratic equation $`k=P`$ and the affine inequalities $`k\ge1`$, $`ck+S\ge1`$, together with the coordinate bounds.

**Independent quadratic parts.** First test by rational linear programming whether there is a vector $`s\gt0`$ componentwise with $`u\cdot s\gt0`$ and $`v\cdot s\gt0`$. If so, take a positive rational solution and clear denominators in $`(1/s_1,1/s_2,1/s_3)`$ to obtain an integer direction. On that ray the quadratic parts have the signs of $`u\cdot s`$ and $`v\cdot s`$, since $`(yz,xz,xy)=xyz(1/x,1/y,1/z)`$. Sufficiently large multiples satisfy both inequalities.

If the test fails, apply Gordan's theorem of the alternative to the five rows consisting of the three coordinate rows and $`u,v`$. This gives nonnegative rational multipliers $`\lambda,\mu`$, at least one positive, with $`\lambda u+\mu v\le0`$ componentwise. Clear their denominators. Independence ensures a strictly negative entry. Every feasible point must satisfy $`R=\lambda P+\mu Q\gt0`$.

If at least two entries are negative, let $`M`$ and $`m`$ be the largest and smallest coordinates. One of the corresponding pair products contains the largest coordinate. Therefore $`R\le-mM+CM`$, with $`C`$ the sum of absolute values of the affine coefficients of $`R`$. Increasing $`A`$ beyond $`C`$ exhausts this case.

Suppose exactly one entry is negative. Permute the coordinates to write

```math
R=-dxy+d_xx+d_yy+d_zz+d_0,\qquad d\gt0 .
```

Increase $`A`$ until $`|d_xx+d_yy+d_0|\le dxy/2`$ throughout the region. A feasible point then requires $`d_z\gt0`$ and $`z\gt dxy/(2d_z)`$. Write $`P=zU(x,y)+f(x,y)`$ and $`Q=zV(x,y)+g(x,y)`$, with integer affine slopes $`U,V`$ and bivariate multiaffine remainders $`f,g`$. Choose $`H`$ so that $`|f|,|g|\le Hxy`$ for $`x,y\ge A`$. Feasibility forces both slopes to be at least $`-\lceil 2Hd_z/d\rceil`$.

If $`\lambda,\mu\gt0`$, the identity $`\lambda U+\mu V=d_z`$ now bounds both integer slopes above as well. Enumerate the finitely many pairs $`U=p,V=q`$. For each pair introduce $`w=xy`$ and replace $`xy`$ in $`f,g`$ by $`w`$. The two slope equalities, the coordinate bounds and the inequalities $`pz+f\ge1`$, $`qz+g\ge1`$ are affine. The only quadratic equation is $`w=xy`$.

If just one multiplier is positive, exchange the inputs if necessary to take $`\mu=0`$. Then $`U=d_z/\lambda`$ is a positive constant. When $`V\ge1`$, it suffices to find integers $`x,y\ge A`$ satisfying this affine inequality, since $`z`$ can then be increased to satisfy both original inequalities. When $`V\le0`$, its lower bound leaves finitely many values, and the same substitution $`w=xy`$ applies. This completes the decision.

For a fixed template with $`b`$ vertices before adding the three variable leaf clusters, every successful white set has at most $`b+3`$ vertices. Hence only finitely many layer pairs need to be considered. Decide each pair and search for one witness for each affirmative answer. Taking the largest coordinate among those witnesses gives a computable common bound for the template (take two if no pair is feasible). In the four-cluster argument this step is applied after fixing one cluster among finitely many choices. It preserves the particular descending and later ascending steps. A decision procedure and a bound on the size of a witness leave the actual answer for each untested template open.
