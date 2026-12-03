# Ordinary zero forcing on spiders

**English** · [简体中文](spiders.zh-CN.md) · [Zero forcing on trees](README.md)

A spider is a tree with one vertex $`v`$ of degree $`d\ge3`$ and $`d`$ path arms. Their lengths $`q_i\ge1`$ count edges from $`v`$ to a leaf, so the order is $`n=1+\sum_i q_i`$. A blue vertex with exactly one white neighbor may turn it blue. Let $`z_k`$ count all initial blue sets of size $`k`$ that can turn the whole tree blue, allowing disconnected sets. Equivalently, $`c_k=z_{n-k}`$ counts successful sets of $`k`$ initially white vertices. Write $`Q(y)=\sum_k c_k y^k`$. Weak unimodality means the sequence is nondecreasing up to some index and nonincreasing thereafter.

**Theorem.** If at most two arms have length at least four, then $`(z_k)`$ is weakly unimodal. This covers every caterpillar with one branching vertex. Every three-arm spider is also weakly unimodal, with arbitrary arm lengths. If all arms have length at most three, then $`(z_k/\binom nk)`$ is log-concave.

## Sizes of inclusion-minimal blue sets

Call the vertex next to $`v`$ the near endpoint of an arm, and its leaf the far endpoint. Once $`v`$ is blue, an arm can finish without a force from $`v`$ exactly when it has a blue endpoint or an adjacent blue pair. Before $`v`$ is blue, an arm can turn it blue exactly when it has a blue far endpoint or an adjacent blue pair. These conditions follow by forcing along the path. If the applicable condition fails, an initial blue vertex has no legal first force on the arm. A vertex can force at most once, since all its neighbors are then blue. Hence success requires at most one arm needing a force from $`v`$, and either $`v`$ initially blue or an arm able to turn it blue. Conversely, turn $`v`$ blue, finish the arms that can act on their own, then use the one available force from $`v`$ on the remaining arm if needed.

Let $`\ell`$ count the arms of length one and $`h`$ those of length at least four. The sizes of the inclusion-minimal successful blue sets form the interval

```math
\{d-1,d,\ldots,d-1+\delta\},\qquad
\delta=\max\big\{\mathbf{1}_{\{\ell\le1\}},\,\min(h,d-1)\big\}.
```

To see the upper bound, take any successful coloring and retain $`d-1`$ arms that can finish without a force from $`v`$. If $`v`$ was white, include an arm that can turn it blue. From each retained arm take a blue endpoint if possible, preferring the far one. If both endpoints are white, take an adjacent internal blue pair. Each such pair costs one extra vertex, occurs on an arm of length at least four and can start the center. If all the retained arms supplied endpoints and none supplied a blue far endpoint, keep the originally blue center or take a blue adjacent pair on a retained arm that can start it. This costs at most one extra vertex, and can occur only if $`\ell\le1`$, since only one arm was discarded. The retained set succeeds.

At least $`d-1`$ arms need an initial blue vertex, and any $`d-1`$ far leaves give a minimal set of that size. To realize the increment $`j`$ for $`1\le j\le\min(h,d-1)`$, take the second and third vertices from the center on $`j`$ long arms, leave a different arm empty and take the far leaf of every other arm. Removing any selected vertex leaves two arms needing the center's force. Finally, if $`\ell\le1`$, take $`v`$ and the near endpoints of $`d-1`$ arms of length at least two. Removing $`v`$ prevents the first force, and removing a near endpoint leaves two empty arms. This realizes size $`d`$ and proves the formula. The case $`\delta=0`$ agrees with the characterization of well-forced generalized stars by Grood and coauthors. [Grood et al., *Well-Forced Graphs*](https://doi.org/10.1007/s00373-024-02827-z) · [Well-forced trees](well-forced-trees.md)

## Coloring the center blue in advance

Let $`P`$ count colorings that succeed after turning $`v`$ blue for free. Count all colors as originally chosen, including that of $`v`$. A coloring counted by $`P-Q`$ has $`v`$ white, every far endpoint white and no adjacent blue pair on any arm. An arm with $`q_i`$ vertices can then have at most $`\lfloor q_i/2\rfloor`$ blue vertices. Every such coloring has at least the following number of white vertices

```math
1+\sum_i\lceil q_i/2\rceil>\lfloor n/2\rfloor.
```

The successful white sets are closed under taking subsets. Counting inclusions between consecutive layers gives

```math
(k+1)c_{k+1}\le(n-k)c_k.
```

Thus the true coefficients are nonincreasing from $`k=\lfloor n/2\rfloor`$ onward, also when $`n`$ is odd. They agree with $`P`$ through that layer. It suffices to prove weak unimodality of $`P`$.

## Two arms of arbitrary length

Choose two arms, including every arm of length at least four. Write their lengths as $`q_1,q_2`$ and put $`S=q_1+q_2`$, $`m=\lfloor S/2\rfloor`$. The distinguished arms may have length one. We first locate the peaks of their two counting polynomials, according as they have zero or one force available from the center.

**A path.** Let $`F_q(y)=\sum f_k y^k`$ count the successful white sets of the isolated path on $`q\ge1`$ vertices. It also counts arms that can finish with the center blue and no force from it. Failure means both path endpoints are white and no two blue vertices are adjacent. Thus the coefficients through $`\lfloor q/2\rfloor`$ are the full binomial coefficients. The first failed white layer is $`\lfloor q/2\rfloor+1`$, with exactly one alternating failure when $`q`$ is odd. This includes $`F_1=1`$. The downward-closed layer bound above gives a nonincreasing upper half.

Set $`f_{-1}=0`$. For $`0\le j\le\lfloor q/2\rfloor`$,

```math
f_{j-1}\le f_{q-j}\le f_j=\binom qj.
```

For the lower bound, in every failed configuration with $`j`$ blue vertices, pair each blue vertex with the white vertex immediately before it. Each prefix therefore has at least as many white vertices as blue ones. The number of words with this prefix condition is $`\binom qj-\binom q{j-1}`$, by reflecting the first prefix with an excess of blues in each violating word. Subtract this upper bound on failures from $`\binom qj`$. The displayed inequalities and the two monotone halves show that every nonempty positive integer superlevel set of $`(f_k)`$ is an interval. If it starts at $`j`$, it ends at $`q-j-1`$ or $`q-j`$. Its center is therefore $`(q-1)/2`$ or $`q/2`$.

**Zero forces for the pair.** Put $`G=F_{q_1}F_{q_2}`$. Write each factor as a sum of its superlevel interval indicators. The convolution of two such indicators is symmetric and unimodal about the sum of their centers. All these centers lie in $`[S/2-1,S/2]`$. For odd $`S`$ every summand has a peak at $`m`$. For even $`S`$ all summands are nondecreasing through $`m-1`$ and nonincreasing from $`m`$, leaving just one comparison. Thus $`G`$ has a peak $`p=m`$ for odd $`S`$ and a peak $`p\in\{m-1,m\}`$ for even $`S`$.

**At most one force for the pair.** With $`H_i=(1+y)^{q_i}-F_{q_i}`$ the polynomial is

```math
A=(1+y)^S-H_1H_2.
```

Its coefficients are binomial through $`m`$, and its downward-closed family gives a nonincreasing tail from $`m`$. At $`m+1`$ there is still no loss unless both lengths are odd, when the unique alternating failure on each arm costs one configuration. In particular $`A`$ has a peak at $`m`$. The polynomial $`(1+2y)A`$ has a peak at $`m+1`$. Indeed, its coefficients increase weakly through $`m`$ and decrease weakly from $`m+1`$. Write $`(1+2y)A=\sum_k b_k y^k`$ and set $`\epsilon=1`$ if both lengths are odd and $`\epsilon=0`$ otherwise. The middle difference is

```math
b_{m+1}-b_m=
\begin{cases}
\displaystyle\frac{1}{m+1}\binom{2m}{m}-\epsilon,&S=2m,\\[5pt]
\displaystyle 2\left(\binom{2m+1}{m}-\binom{2m+1}{m-1}\right),&S=2m+1 .
\end{cases}
```

Both expressions are nonnegative. The even case gives equality when both distinguished arms have length one.

**Attach the other arms.** Among the remaining arms let $`\ell`$ have length one and let $`t`$ have length two or three, of which $`s`$ have length three. The respective polynomials for finishing without a force and needing one are $`1,y`$ for length one and $`1+2y,y^2`$ for length two. For length three both are multiplied by $`1+y`$ because the middle vertex is free. If all these arms can finish on their own, the distinguished pair contributes $`A`$. If one needs the center, the pair contributes $`G`$. For $`t\ge1`$ this gives

```math
\begin{aligned}
K&=(1+2y)A+\ell yG+(2\ell+t)y^2G,
\\ P&=(1+y)^{s+1}(1+2y)^{t-1}K .
\end{aligned}
```

The three terms of $`K`$, when present, have peaks at $`m+1,p+1,p+2`$, all in two consecutive layers. Their sum is weakly unimodal, since just the difference between those layers can have either sign. When $`t=0`$ we have $`P=(1+y)(A+\ell yG)`$ and the two peaks $`m,p+1`$ are again at most one apart. Multiplication by $`1+cy`$ for $`c>0`$ preserves weak unimodality because each new first difference is the old difference plus $`c`$ times its predecessor, leaving at most one undecided sign at the peak. This proves the claim for $`P`$ and hence for the true counts.

Deleting the leaves of a caterpillar with a single branching vertex leaves a path, so at most two of its arms have length greater than one. The spectrum above also shows that every spider whose minimal blue sizes differ by at most one has at most one arm of length at least four.

**Three arms.** The spectrum gives maximum minimal blue size $`w\le 2d-2=4`$ when $`d=3`$. The order criterion for upward-closed families with witnesses of size at most four gives weak unimodality for $`n\ge\lceil 2\cdot3+3^2/4\rceil=9`$. A smaller spider cannot have three arms of length at least four, so the two-arm proof covers every remaining order. [Unimodality from the maximum witness size](witness-width.md)

## Ultra-log-concavity when all arms have length at most three

Count all arms afresh. Let $`\ell`$ count those of length one, $`t`$ those of length two or three, and $`s`$ those of length three. Once the center is colored blue for free, the successful white sets are precisely the forests of a graph with one labeled edge per original vertex. Between two common endpoints put a direct edge for each length-one arm and an internally disjoint two-edge path for each arm of length two or three. Label each path by the near and far vertices of its arm. Give each middle vertex of a length-three arm and the center a separate bridge. A cycle is present exactly when at least two whole connections between the common endpoints are white, meaning two or more arms need a force. The independent-set theorem for a single matroid therefore makes $`p_k/\binom nk`$ log-concave, with $`p_k=[y^k]P`$ and $`n`$ the actual number of tree vertices. [Brändén and Huh, Theorem 4.14, p. 877](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=57)

For a star ($`t=0`$), $`Q=P=(1+y)(1+\ell y)`$. In particular the smallest spider, $`K_{1,3}`$, has white polynomial $`1+4y+3y^2`$. For $`t\ge1`$ put $`D=t+s+2`$. Counting at most one arm needing a force gives

```math
P=(1+y)^{s+1}(1+2y)^{t-1}\big[(1+\ell y)(1+2y)+t y^2\big].
```

The exact correction is

```math
P-Q=
\begin{cases}
y^{D-1}\big[(s+1)+t y\big],&\ell=0,
\\ y^D,&\ell=1,
\\ 0,&\ell\ge2.
\end{cases}
```

For an excess coloring, the center is white and no arm can start it. On each length-two or length-three arm that can finish after the center is blue, only the near endpoint can be blue and it must be blue. If $`\ell=0`$ and all arms have this form, there are $`D-1`$ white vertices. Making a single length-two arm need a force adds one white. On a length-three arm needing a force, both endpoints are white and its middle can be either color, giving either the same white size or one more. This accounts for the additional $`s`$ at degree $`D-1`$. For $`\ell=1`$ the white direct leaf uses the one force, leaving just one excess coloring. Two white direct leaves cannot succeed even with the center blue. For example, three length-three arms give $`P-Q=4y^7+3y^8`$, so the two highest white counts are $`c_7=68-4=64`$ and $`c_8=12-3=9`$.

For $`\ell=1`$ only the leading coefficient decreases. For $`\ell=0`$ we have $`t=d\ge3`$, and only the normalized inequality centered at $`D-1`$ could be lost. The displayed formula for $`P`$ gives

```math
p_D=2^{t-1}t,\qquad
p_{D-1}=2^{t-1}\!\left[2+t\!\left(s+1+\frac{t-1}{2}\right)\right].
```

In particular $`2(s+1)p_D\le t p_{D-1}`$, so

```math
\left(1-\frac{s+1}{p_{D-1}}\right)^2
\ge 1-\frac{2(s+1)}{p_{D-1}}
\ge 1-\frac{t}{p_D}.
```

The middle square thus retains at least the same fraction as the product of its neighbors. All normalized inequalities carry over to $`Q`$. Reversal preserves normalization since $`\binom nk=\binom n{n-k}`$. The short-arm result uses the published single-matroid theorem. For spiders with four or more arms and at least three long arms, the general witness-size criterion gives further sufficient orders. The unrestricted questions for trees and for caterpillars remain open.
