# The path minimizes weighted colorings when the Perron root is at least the maximum weight

**English** · [简体中文](weighted-tree-colorings-perron.zh-CN.md)

Give $`q\ge3`$ colors positive weights $`w_i`$. For a tree $`T`$, let $`Z_T`$ be the sum of the vertex weight products over all colorings in which adjacent vertices have different colors. Let $`A_{ij}=w_j\mathbf1_{i\ne j}`$, let $`\lambda`$ be its Perron eigenvalue, and set $`X=\max_i w_i`$.

**Theorem.** If $`\lambda\ge X`$, then $`Z_T\ge Z_{P_n}`$ for every $`n`$-vertex tree $`T`$, where $`P_n`$ is the path of the same order. At unequal weights this is strict for every nonpath. At equal weights $`w_i=c`$, all trees have value $`q(q-1)^{n-1}c^n`$.

The condition $`\lambda\ge X`$ is equivalent to $`\sum_i w_i/(X+w_i)\ge1`$ by the Perron equation $`1=\sum_i w_i/(\lambda+w_i)`$. In particular it includes every vector with $`2X\le\sum_i w_i`$, since $`X+w_i\le2X`$. At the weights $`(10,5,2)`$, the sum is $`1/2+1/3+1/6=1`$, so $`\lambda=X=10`$. The Perron equation follows from $`Ap=\lambda p`$ for a positive vector $`p`$, since $`(\lambda+w_i)p_i=\sum_jw_jp_j`$ for all $`i`$.

## 1. Reduction to an entropy inequality

For the strict comparison assume the weights are unequal. Dividing the weights by $`\lambda`$ divides both partition functions by $`\lambda^n`$. Write
```math
t_i=w_i/\lambda,\quad a_i=\frac{t_i}{1+t_i},\quad
S=\sum_i t_i,\quad \beta=S-1,\quad D=1-\sum_i a_i^2.
```
The Perron equation gives $`\sum_i a_i=1`$, and $`\beta=\sum_i a_i t_i`$. The transition operator and its reversible stationary law are
```math
P_{ij}=\frac{a_j}{1-a_i}\mathbf1_{i\ne j},
\qquad \pi_i=\frac{a_i(1-a_i)}D .
```
The rows of $`P`$ sum to one, and $`\pi_iP_{ij}=a_i a_j/D`$ for $`i\ne j`$ proves reversibility.

Write $`\mathbb E`$ for expectation under $`\pi`$, $`Y_i=1+t_i`$, and $`\mu=\mathbb E Y=1/D`$. Define
```math
u=Y/\mu-1,\qquad v=Pu,\qquad
h(z)=z-\log(1+z),\qquad H(z)=\mathbb E h(z).
```
Both $`u,v`$ have mean zero. Write $`\langle f,g\rangle_\pi=\sum_i\pi_i f_i g_i`$ and $`\|f\|_\pi^2=\langle f,f\rangle_\pi`$. Their values and differences satisfy
```math
\begin{aligned}
1+u_i&=D(1+t_i),\\
1+v_i&=D(1+t_i)(S-t_i)
      =D\bigl(S+t_i(\beta-t_i)\bigr),\\
v_i-v_j&=(\beta-t_i-t_j)(u_i-u_j),\\
DS&=1+\mathbb E u^2.
\end{aligned}
\tag{1}
```
The last line follows from $`\mathbb E Y^2=S/D`$.

A stationary branching $`P`$-chain on $`T`$ gives vertex colors $`X_v`$, all with marginal $`\pi`$. The probability of a proper coloring $`\sigma`$ is
```math
D^{-1}\prod_{v\in V(T)}
t_{\sigma(v)}(1+t_{\sigma(v)})^{\deg(v)-2}.
```
This follows by multiplying the root probability $`\pi_i`$ and the transitions $`P_{ij}`$. Because $`\sum_{v\in V(T)}(2-\deg(v))=2`$ and $`1+u_i=D(1+t_i)`$, it gives
```math
D Z_T(t)=
\mathbb E_T\prod_{v\in V(T)}(1+u(X_v))^{2-\deg(v)} .
```
If $`n\ge3`$, root at a nonleaf and condition on all nonleaf colors. The leaf factors become $`1+v`$ at their parents, by conditional independence. Jensen's inequality then gives
```math
\log(D Z_T(t))\ge Lc-2H(u),
\qquad c=H(u)-H(v),
```
where $`L`$ is the number of leaves. Indeed the sum of the nonleaf exponents is $`2-L`$, and each leaf contributes $`\mathbb E\log(1+v)`$ to the expected logarithm. At unequal weights $`c\gt 0`$ by strict conditional Jensen for $`-\log`$, since one of the rows of $`P`$ sees two distinct $`u`$-values when $`q\ge3`$. [A related leaf count bound at fixed weights](weighted-tree-colorings-leaf-bound.md)

The operator $`P`$ is similar to $`A/\lambda`$, whose symmetric representation is $`(\sqrt{t_i t_j})_{ij}-\operatorname{diag}(t_i)`$. This matrix is negative definite on the orthogonal complement of $`(\sqrt{t_i})_i`$, so its eigenvalues other than $`1`$ are negative. They have magnitude strictly less than one because $`A^2`$ is entrywise positive. Write $`\eta`$ for their largest magnitude. For the path with $`r=n-1\ge1`$ edges, the same identity gives $`D Z_{P_n}(t)=1+\langle u,P^r u\rangle_\pi`$. If $`r`$ is odd or $`r\ge6`$, then $`\rho^r\le\rho^6`$ for every negative eigenvalue $`\rho`$ of $`P`$. Consequently the logarithm of $`D Z_{P_n}(t)`$ is at most $`\log(1+\|P^3u\|_\pi^2)`$. Set
```math
D_6=2H(u)+\log(1+\|P^3u\|_\pi^2).
```
We have
```math
D_6-5c
\le -3H(u)+5H(v)+\eta^4\operatorname{Var}(v).
\tag{2}
```
Every tree with at least five leaves has $`r\ge5`$, so either $`r`$ is odd or $`r\ge6`$. Proving (2) strictly negative therefore proves the theorem for trees with at least five leaves. The nonpaths with at most four leaves have one branching vertex or two trivalent branching vertices, by $`L=2+\sum_{\deg(v)\ge3}(\deg(v)-2)`$. These cases are treated below. [Small leaf counts](#small-leaf-counts)

## 2. Spectral, entropy, and variance bounds

Order the colors so $`x=t_1\ge y=t_2\ge t_i`$ for $`i\ge3`$, and put $`p=a_1,\ b=a_2`$. The hypothesis is $`x\le1`$, so $`p\le1/2`$. For a unique maximum, the largest negative eigenvalue magnitude is the unique root in $`(y,x)`$ of
```math
F(r)=\sum_i\frac{t_i}{t_i-r}=1.
```
This is the secular equation of the symmetric rank-one update. It increases strictly on that interval from $`-\infty`$ to $`+\infty`$. There are no larger negative magnitudes because the symmetric form is bounded below by $`-xI`$, with strictness at $`-x`$ when the maximum is unique. For $`y\lt r\lt x`$,
```math
F(r)\ \ge\ \frac{x}{x-r}-\frac{1+y}{(1+x)(r-y)}.
```
Indeed $`t_i/(r-t_i)=a_i(1+t_i)/(r-t_i)\le a_i(1+y)/(r-y)`$ for $`i\gt 1`$, and $`\sum_{i\gt 1}a_i=1/(1+x)`$. The right side equals one at $`r=x(1+y)/(1+x)`$, so the increasing function $`F`$ has its root at or below that value. If the maximum is repeated, the lower spectral bound $`-xI`$ suffices for the same conclusion. Hence
```math
\eta\le\frac{x(1+y)}{1+x}=p(1+y)\le x.
\tag{3}
```

For $`z\gt -1`$,
```math
h(z)=z^2\int_0^1\frac{s}{1+sz}\,ds.
```
If $`z\le M`$ with $`M\ge0`$, Jensen using density $`2s`$ gives $`h(z)\ge z^2/[2(1+2M/3)]`$. If $`z\ge-\gamma`$ with $`0\le\gamma\lt 1`$, the secant bound $`1/(1-s\gamma)\le1+s\gamma/(1-\gamma)`$ gives
```math
h(z)\le z^2\left(\frac12+\frac{\gamma}{3(1-\gamma)}\right).
\tag{4}
```
In particular, let $`L_u,U_v`$ be these quadratic lower and upper coefficients for $`u,v`$. With $`\alpha=\operatorname{Var}(v)/\operatorname{Var}(u)`$, the right side of (2), divided by $`\operatorname{Var}(u)`$, is bounded by
```math
-3L_u+(5U_v+\eta^4)\alpha .
\tag{5}
```
At unequal weights $`\operatorname{Var}(u)\gt 0`$.

The variance of $`u`$ can be decomposed into a sum over unordered color pairs using $`\operatorname{Var}(u)=\sum_{i\lt j}\pi_i\pi_j(u_i-u_j)^2`$. By (1), the variance of $`v`$ uses the same terms multiplied by $`(\beta-t_i-t_j)^2`$. A useful bound for a pair of colors $`i,j`$ is $`t_i+t_j-\beta\le a_i+a_j`$, since $`t_k-a_k t_k=a_k`$. When $`i`$ is one of the first two colors and $`j\gt 2`$, the absolute slope is at most $`1-y`$. For the slope with negative sign, for example,
```math
x+t_j-\beta
\le p-by+a_j
\le p-by+1-p-b=1-y.
\tag{6}
```
At the second color the analogous bound is $`1-x`$. For the positive sign, $`\beta-t_i-t_j\le x-y\le1-y`$.

Let $`\mathcal D=\{3,\ldots,q\}`$ and $`R=1-p-b`$. We use $`V_A,V_C,V_B`$ for the pair variance contributions of the first two colors together, pairs crossing from those colors to $`\mathcal D`$, and pairs within $`\mathcal D`$, respectively. All ratios computed with $`u`$ agree with those computed with $`t`$. Let $`\Pi_{\mathcal D}=\sum_{i\in\mathcal D}\pi_i`$. The unnormalized $`\mathcal D`$ mass $`\sum_{\mathcal D}a_i(1-a_i)`$ is between $`R(1-R)`$ and $`R`$. Also, comparing differences in $`\mathcal D`$ to their deviations from $`y`$ gives
```math
\begin{aligned}
V_B &\le \Pi_{\mathcal D}\sum_{\mathcal D}\pi_i(t_i-y)^2,\\
V_C &\ge (1-\Pi_{\mathcal D})\sum_{\mathcal D}\pi_i(t_i-y)^2,
\end{aligned}
\tag{7}
```
when the pair contributions are computed with $`t`$. The first inequality is a variance identity with a nonnegative mean square discarded. The second uses $`x\ge y\ge t_i`$.

### The region $`x\le2/3`$

From (1) and $`\beta\le x`$, the concave quadratic $`t(\beta-t)`$ gives $`v_i\ge-Dx(x-\beta)`$. Also $`v_i\ge-t_i u_i`$ because $`v_i+t_i u_i=(1+t_i)(DS-1)\ge0`$. Since $`D\le1-p^2-b^2`$, it follows that
```math
u_i\le p-\frac{b^2}{1-p}.
```
For fixed $`b`$, this upper bound increases with $`p`$ on $`b\le p\le2/5`$. In each row below, $`M`$ bounds $`u`$ and $`e`$ bounds $`\eta`$. The bounds for $`M`$ use $`p\le2/5`$, and in the last two rows use $`b\ge1/3`$ and $`b\ge3/8`$, respectively. The bounds on $`e`$ follow from (3). Taking $`\gamma=2M/3`$ and $`\alpha\le\eta^2`$ in (5) gives the last column.

| Range of $`y`$ | $`M`$ | $`e`$ | Upper bound in (5) |
|---|---:|---:|---:|
| $`y\le1/2`$ | $`2/5`$ | $`3/5`$ | $`-63264/3265625`$ |
| $`1/2\le y\le3/5`$ | $`2/9`$ | $`13/20`$ | $`-7162255549/136896000000`$ |
| $`y\ge3/5`$ | $`1/6`$ | $`2/3`$ | $`-853/14580`$ |

This proves strict negativity when $`x\le2/3`$. The following sections treat $`2/3\le x\le1`$.

## 3. The region $`y\ge2/3`$

Suppose $`y\ge2/3`$, still with $`x\le1`$. Then $`p,b\ge2/5,\ R\le1/5,\ t_j\le1/4`$ for $`j\gt 2`$. The cross slopes have magnitude at most $`1/3`$, and the two internal kinds have magnitude at most one. Within $`\mathcal D`$, the conditional variance of $`t`$ is at most $`(1/4)^2/4`$, by applying $`(t-\min t)(\max t-t)\ge0`$ and maximizing the resulting variance bound over the mean. Across the two groups all distances are at least $`5/12`$. Thus
```math
\frac{V_B}{V_C}
\le\frac{\Pi_{\mathcal D}}{1-\Pi_{\mathcal D}}\,
    \frac{(1/4)^2}{4(5/12)^2}
\le\frac{5}{12}\cdot\frac{(1/4)^2}{4(5/12)^2}=\frac3{80}.
```
Here $`\Pi_{\mathcal D}/(1-\Pi_{\mathcal D})\le (1/5)/(12/25)=5/12`$. To bound $`V_A/V_C`$, take $`\delta=x-y`$, $`d_x=x-R/(1-R)`$, and $`d_y=y-R/(1-R)`$. For $`\delta=0`$, $`V_A=0`$. Otherwise
```math
\frac{V_A}{V_C}
\le\left[
R(1-R)\left(\frac{(d_x/\delta)^2}{b(1-b)}
         +\frac{(d_y/\delta)^2}{p(1-p)}\right)
\right]^{-1}.
\tag{8}
```
This bound uses the lower unnormalized stationary mass $`R(1-R)`$ on $`\mathcal D`$, and $`x-t_j\ge d_x,\ y-t_j\ge d_y`$ there. At fixed $`b`$, the right side increases with $`p\le1/2`$. To see this, $`R(1-R)`$ decreases and $`p(1-p)`$ increases. Moreover
```math
\frac{\delta}{d_x}=\frac{(p-b)(p+b)}{(1-b)(2p+b-1)},\qquad
\frac{\delta}{d_y}=\frac{(p-b)(p+b)}{(1-p)(p+2b-1)}
```
increase with $`p`$, since the derivatives of $`(p-b)/(2p+b-1)`$ and $`(p-b)/(p+2b-1)`$ have positive numerator $`3b-1`$. At $`p=1/2`$, omitting the $`d_y`$ summand gives $`(1/4-b^2)/(b(1-b))\le3/8`$. Restoring it divides this bound by at least
```math
1+4b(1-b)(d_y/d_x)^2\ \ge\ 1+(24/25)(5/8)^2=\frac{11}{8}.
```
Indeed $`d_y/d_x=(2b-1/2)/(2b(1-b))`$ increases with $`b`$ and is $`5/8`$ at $`b=2/5`$. It follows that $`V_A/V_C\le3/11`$ and hence
```math
\alpha\le \frac{1/9+3/11+3/80}{1+3/11+3/80}.
```
The function $`p-b^2/(1-p)`$ increases with $`p\le1/2`$ for fixed $`b\le p`$. Therefore $`u\le1/2-2b^2\le9/50`$, and $`v\ge-x(p-by)\ge-7/30`$. Using $`\eta\le1`$, (5) is at most
```math
-3\frac{25}{56}+
\left(1+5\frac{83}{138}\right)\frac{1/9+3/11+3/80}{1+3/11+3/80}
=-\frac{2030867}{40096728}\lt 0.
```

## 4. A bound for the contrast between the maximum and the other colors

Fix one color of weight $`x\le1`$, and let $`\mathcal B=\{2,\ldots,q\}`$. The conditional means of $`u`$ on the two parts are $`U,-rU`$ and of $`v`$ are $`-V,rV`$, where $`r=\pi_1/(1-\pi_1)`$. At unequal weights $`U\gt 0`$ and $`V\gt 0`$. The first follows from the maximum value of $`u`$ at color 1. The second follows from $`v_j-v_1=(x+t_j-\beta)(u_1-u_j)\ge0`$, strictly for some $`j`$.

Set $`B=1-p,\ s_i=a_i/B`$ for $`i\in\mathcal B`$, and $`Q=\sum_{\mathcal B}s_i^2`$. Then
```math
U=p-BQ,\qquad r=\frac{p}{1-BQ},\qquad
\frac{V}{U}=\frac{p-\operatorname{Var}(u)/U}{B}.
\tag{9}
```
For the last equality, $`v_i=(1+t_i)\sum_j a_j u_j-t_i u_i`$ and $`\sum_j a_j u_j=\mathbb E[(1+u)u]=\operatorname{Var}(u)`$. We show
```math
\kappa=\frac{V}{U}\le \min\left(\frac{2p}{1+p},r\right).
\tag{10}
```
Put $`T=\sum_{\mathcal B}s_i/(1-Bs_i)`$. Then $`S=p/B+BT,\ D=B(1+p-BQ)`$, giving $`\operatorname{Var}(u)=(1+p-BQ)(p+B^2T)-1`$. Define
```math
G(T)=(1+p-BQ)(p+B^2T)-1
     -(p-BQ)\frac{p(3p-1)}{1+p}.
```
It increases with $`T`$ and $`\kappa=2p/(1+p)-G(T)/(BU)`$. Jensen with weights $`s_i`$ gives $`T\ge T_J=1/(1-BQ)`$. Substitution gives
```math
G(T_J)=\frac{p(1-2Q)B^2U}{(1+p)(1-BQ)}.
```
The corresponding bound for $`\kappa`$ simplifies to $`r`$. It also proves $`G(T)\ge0`$ for $`Q\le1/2`$.

For $`Q\ge1/2`$ a second lower bound is
```math
T\ge T_E=\frac{1-B(1-Q)}{p+B^2(1-Q)/2}.
\tag{11}
```
To prove it, let $`F(z)=\prod_{\mathcal B}(1-s_i z)`$ and $`F_2(z)=1-z+(1-Q)z^2/2`$. The desired inequality is $`-F'(B)/F(B)\ge -F_2'(B)/F_2(B)`$. At $`z=B\lt 1`$ both denominators are positive and $`F_2'(B)\lt 0`$. The cross product satisfies
```math
F'(B)F_2(B)-F(B)F'_2(B)
=\sum_{k\ge3}(-1)^k e_k(s)B^{k-1}\bigl(k F_2(B)-B F'_2(B)\bigr).
```
All bracketed expressions are positive. Also $`(k+1)e_{k+1}(s)\le e_k(s)`$, by summing each size $`k`$ product times the sum of the remaining $`s_i`$, which is at most one. The ratio of consecutive positive magnitudes is thus at most $`B/k\lt 1`$, because the consecutive brackets have ratio at most $`(k+1)/k`$. If a magnitude vanishes then so do all following ones. The alternating sum starts with a nonpositive term, so the cross product is nonpositive. This proves (11). Substitution gives
```math
G(T_E)=\frac{(2Q-1)B^2(B^2Q+3p^2-1)}
               {(1+p)(B^2Q-p^2-1)}\ge0.
```
The denominator is negative, and the last numerator factor is at most $`B^2+3p^2-1=2p(2p-1)\le0`$. This completes the proof of (10).

## 5. Group means in the region $`y\le2/3`$

Let $`V_u^G,V_v^G`$ be the variances of the two conditional means in §4, and $`H_u^G,H_v^G`$ be the corresponding expectations of $`h`$. Then $`V_v^G=\kappa^2 V_u^G`$, $`V_u^G\gt 0`$, and
```math
\frac{H_u^G}{V_u^G}=\int_0^1\frac{s\,ds}{(1+sU)(1-srU)},\qquad
\frac{H_v^G}{V_v^G}=\int_0^1\frac{s\,ds}{(1-sV)(1+srV)}.
```
These identities follow by using the integral in §2 at the two points with respective probabilities $`r/(1+r)`$ and $`1/(1+r)`$, then adding the fractions. Here $`r\le1`$. Let $`f=(1-Q)^2/[2(2-Q)]`$. One has $`U(1-r)\le f`$ and $`rU^2\le f/2`$, by increasing $`p`$ to $`1/2`$. For the first expression, write it as $`B(1-Q)[1-B(1+Q)]/(1-BQ)`$. Its derivative in $`B`$, after dropping the positive factor $`(1-Q)/(1-BQ)^2`$, has numerator $`1-2B(1+Q)+B^2Q(1+Q)`$. At $`B=1/2`$ this is $`Q(Q-3)/4\le0`$ and the numerator decreases for $`B\ge1/2`$. For the second expression, $`r`$ and $`U`$ each increase with $`p`$ at fixed $`Q`$.

The first denominator is at most $`1+s f`$, giving $`H_u^G/V_u^G\ge L_G=1/[2(1+2f/3)]`$ by Jensen as in §2. The second denominator is at least $`1-sW`$, with $`W=V(1-r)+rV^2\le (\kappa+\kappa^2/2)f`$. Hence $`H_v^G/V_v^G\le J_G=1/2+W/[3(1-W)]`$ whenever the chosen bound on $`W`$ is below one.

By (10), $`\kappa\le\min(2/3,1/(2-Q))`$. For the spectral bound, $`b\le B\sqrt Q`$ and $`p/(1-(1-p)\sqrt Q)`$ increases with $`p\le1/2`$. Therefore (3) gives $`\eta\le\min(5/6,1/(2-\sqrt Q))`$ when $`y\le2/3`$. The function $`f`$ decreases on $`0\le Q\le1`$. The following upper bounds for $`f,\kappa,\eta`$ yield a strictly negative coefficient for $`V_u^G`$ in (2).

| Range of $`Q`$ | $`f`$ | $`\kappa`$ | $`\eta`$ | Upper bound on $`-3L_G+\kappa^2(5J_G+\eta^4)`$ |
|---|---:|---:|---:|---:|
| $`[0,1/4]`$ | $`1/4`$ | $`4/7`$ | $`2/3`$ | $`-1121/3969`$ |
| $`[1/4,3/8]`$ | $`9/56`$ | $`8/13`$ | $`8/11`$ | $`-1646409910/7900532497`$ |
| $`[3/8,1/2]`$ | $`25/208`$ | $`2/3`$ | $`7/9`$ | $`-109643626/4158998217`$ |
| $`[1/2,1]`$ | $`1/12`$ | $`2/3`$ | $`5/6`$ | $`-10069/277020`$ |

The second row uses $`\sqrt{3/8}\le5/8`$, and the third uses $`\sqrt{1/2}\le5/7`$.

## 6. Conditional variances in the remaining regions

It remains to treat $`2/3\lt x\le1,\ y\le2/3`$. First dispose of the part with $`x\le4/5,\ y\le1/3`$ directly. Here $`\eta\le16/27,\ u\le4/9`$, and $`v\ge-Dx(x-\beta)\ge-p^2(1+p)\ge-208/729`$ by $`D\le1-p^2`$, $`\beta\ge px`$, and $`x=p/(1-p)`$. Inserting $`\alpha\le\eta^2`$, the bound (5) is at most
```math
-3\frac{27}{70}+
\left(\frac{16}{27}\right)^2
\left[5\left(\frac12+\frac{208}{1563}\right)+\left(\frac{16}{27}\right)^4\right]
=-\frac{31955686369}{14129225233830}\lt 0.
```

For the other parts, combine the strictly negative group-mean contribution from §5 with the conditional variances. Let $`\sigma=\pi_1`$ and $`V_z^B=(1-\sigma)\operatorname{Var}(z\mid\mathcal B)`$ for $`z=u,v`$. Then $`\operatorname{Var}(z)=V_z^G+V_z^B`$. If $`1+u\le K`$ and $`1+v\ge M\gt 0`$ on $`\mathcal B`$, Taylor's theorem with $`h''(z)=(1+z)^{-2}`$ bounds
```math
H(u)-H_u^G\ge\frac{V_u^B}{2K^2},
\qquad
H(v)-H_v^G\le\frac{V_v^B}{2M^2}.
```
There is no remainder from the group consisting of color 1. Thus if $`V_v^B\le A V_u^B`$, the conditional contribution to the right side of (2) is at most
```math
\left[-\frac{3}{2K^2}+\left(\frac5{2M^2}+\eta^4\right)A\right]V_u^B .
\tag{12}
```

For $`x\ge4/5,\ y\le1/3`$, $`\beta\ge px\gt 1/3`$, so $`v_i\ge0`$ on $`\mathcal B`$ by (1). Also $`K=260/243`$ works since $`1+u_i\le(4/3)(1-(4/9)^2)`$ on $`\mathcal B`$. The absolute pair slopes within $`\mathcal B`$ are at most $`\beta\le2/3`$, because $`t_i,t_j\le1/3\le\beta`$ and $`\beta\le px+(1-p)y\le2/3`$. Set $`A=4/9,\ M=1,\ \eta\le2/3`$. The coefficient in (12) is at most $`-10975363/98560800\lt 0`$.

For $`1/3\le y\le2/3`$, split the $`x`$-range at $`4/5`$. The first two $`a`$-coordinates satisfy $`b\in[1/4,2/5]`$. For pair variances within $`\mathcal B`$, the fraction contributed by pairs inside $`\mathcal D=\{3,\ldots,q\}`$ is at most
```math
\theta=\frac{\Pi_{\mathcal D}}{\sum_{i\in\mathcal B}\pi_i}
\le\frac{R}{b(1-b)+R}.
```
This follows by comparing the variance within $`\mathcal D`$ and the pairs from color 2 to $`\mathcal D`$ to the same sum $`\sum_{\mathcal D}\pi_i(t_i-y)^2`$, just as in (7). If the total variance vanishes then the conditional comparison is automatic. Pairs between color 2 and $`\mathcal D`$ have slopes of magnitude at most $`\max(p(x-y),1-x)\le1/3`$. The positive bound uses $`\beta\le px+(1-p)y`$, and the negative bound is $`y+t_j-\beta\le b-px+a_j\le1-x`$. A pair inside $`\mathcal D`$ has absolute slope at most $`\max(\beta,R)`$, since its negative part is at most $`a_i+a_j\le R`$.

To bound $`\beta`$, use
```math
\beta\le g(p)+g(b)+g(R),\qquad g(t)=\frac{t^2}{1-t}.
```
The sum of the $`g(a_i)`$ over $`\mathcal D`$ is at most $`g(R)`$ because $`g(t)/t`$ increases. The right side is convex in $`(p,b)`$, and is bounded by the maximum at four corners of the rectangle defined by the ranges of $`p,b`$. On $`p\in[2/5,4/9], b\in[1/4,2/5]`$, its four values are $`7/13,7/12,43/75,371/570`$, each below $`2/3`$. On $`p\in[4/9,1/2], b\in[1/4,2/5]`$, they are $`43/75,371/570,2/3,7/9`$.

The bounds on $`K,M`$ in the table below follow from
```math
1+u_i\le\frac{1-p^2-b^2}{1-b},\qquad
1+v_i\ge1-D y(y-\beta)_+\ge1-D y(b-px)_+
\qquad (i\in\mathcal B).
```
For the first inequality the bound decreases with $`p`$ and increases with $`b`$ on the two rectangles. The last inequality uses $`\beta\ge px+by`$. In the lower $`x`$ strip $`y(b-px)_+\le4/45`$. In the higher strip $`y(b-px)_+\le4/135`$ and $`D\le3/4`$.

| Range of $`x`$ | $`\theta`$ at most | Slope within $`\mathcal D`$ at most | $`K`$ | $`M`$ | $`\eta`$ at most |
|---|---:|---:|---:|---:|---:|
| $`[2/3,4/5]`$ | $`28/43`$ | $`2/3`$ | $`17/15`$ | $`41/45`$ | $`20/27`$ |
| $`[4/5,1]`$ | $`44/71`$ | $`7/9`$ | $`1301/1215`$ | $`44/45`$ | $`5/6`$ |

The $`\theta`$ bounds use $`R\le7/20`$ and $`R\le11/36`$, respectively, and $`b(1-b)\ge3/16`$. The last column follows from (3). If $`\omega\le\theta`$ is the actual pair variance fraction and $`B_0`$ is the slope bound within $`\mathcal D`$, then the squared-slope average is at most $`(1-\omega)/9+\omega B_0^2\le1/9+\theta(B_0^2-1/9)`$, because $`B_0\gt 1/3`$ in both strips. Thus $`A=127/387`$ and $`2399/5751`$, respectively, are valid. The two coefficients in (12) are at most $`-8064853592675/99915203637603`$ and $`-49678744195175/3052940415620832`$, respectively. The group means give a strictly negative contribution even if the conditional variance vanishes. This proves (2) is strictly negative in the entire remaining rectangle. The estimates are valid at the shared endpoints of the displayed intervals.

This proves strictness throughout the weight region for every nonpath with at least five leaves. For equal weights, the root has $`q`$ color choices and each nonroot vertex has $`q-1`$ choices. Every coloring then has weight $`c^n`$.

## Small leaf counts

Use the original weights and write $`M_\ell=A^\ell\mathbf1`$ for the message along an arm of $`\ell`$ edges. The message excludes the weight at the starting vertex. Detailed balance is $`w_i(A^\ell)_{ij}=w_j(A^\ell)_{ji}`$. Fix a color pair with $`x=w_i\gt y=w_j`$ in this section, and put $`K_\ell=(A^{\ell+1})_{ij}/y`$ for $`\ell\ge0`$. By multiplying $`A^\ell`$ by $`A`$ on either side, for $`\ell\ge1`$ we obtain
```math
M_\ell(i)=K_\ell+yK_{\ell-1},\qquad
M_\ell(j)=K_\ell+xK_{\ell-1}.
```
Each $`K_\ell`$ is positive. The off-diagonal entries of $`A`$ are positive, every entry of $`A^2`$ is positive, and right multiplication by $`A`$ preserves entrywise positivity. Thus each nonempty arm message strictly decreases across unequal weights.

For two arms of lengths $`a,b`$, write $`F=M_aM_b`$ for the entrywise product and $`F'=M_{a+b}`$ for the single arm obtained by reattaching the first vertex of one arm to the leaf of the other. This preserves the number of vertices. Set $`\langle f,g\rangle_w=\sum_iw_if_i g_i`$. For the remaining factor $`J`$ at the branching vertex, expand $`M_aM_b-A^aM_b`$ and average by detailed balance to obtain
```math
\langle F-F',J\rangle_w
=\frac12\sum_{i,j} w_i(A^a)_{ij}
 (M_b(i)-M_b(j))(J_i-J_j).
```
When the tree has just one branching vertex, $`J`$ is a product of other arm messages. Every merge therefore strictly decreases $`Z_T`$ at unequal weights until a path is reached. For two branching vertices at positive even distance $`d`$, the opposite product of arm messages, denoted $`G`$, enters the remaining factor through $`A^dG`$. For any positive $`f`$ the identity
```math
(A^2 f)_i-(A^2f)_j=xy(f_i-f_j)-(x-y)\sum_{k\ne i,j}w_k f_k
```
preserves the decreasing order of the messages and is strict when $`x\gt y`$. Thus merging the two arms at one trivalent vertex strictly decreases $`Z_T`$ and leaves a tree with just one branching vertex.

For two trivalent vertices at positive odd distance $`d`$, write $`G,G'`$ for the opposite pair of arms and its merge. The fixed-size comparison is
```math
\langle F,A^dG\rangle_w-\langle F',A^dG'\rangle_w
=\frac12\left\{\langle F-F',A^d(G+G')\rangle_w+\langle G-G',A^d(F+F')\rangle_w\right\}.
```
For the arm lengths $`a,b`$ on the first side, the formulas for $`M_\ell`$ give
```math
\frac{x(F+F')(i)-y(F+F')(j)}{x-y}
=K_aK_b-xyK_{a-1}K_{b-1}+K_{a+b}.
```
The term through $`j,i`$ in $`A^aAA^b`$ gives $`K_{a+b}\ge xyK_{a-1}K_{b-1}`$. The displayed difference quotient is therefore positive. It follows that $`A(F+F')`$ decreases strictly across unequal weights, since its difference at $`i,j`$ is $`y(F+F')(j)-x(F+F')(i)`$. Further applications of $`A^2`$ preserve that order. The same argument applies to $`A^d(G+G')`$. The arm identity applied to each term of the fixed-size comparison then gives strict positivity. [Odd-connector proof](weighted-tree-colorings-odd-bridge.md)

For positive integer weights, $`Z_T(w)`$ counts homomorphisms to the complete multipartite graph with part sizes $`w_i`$. A strict failure of the inequality for real weights would persist for nearby positive rational weights, which can be scaled to integers. This relates the unrestricted comparison to the multipartite target question. [Galvin et al., Problem 6.4](https://arxiv.org/html/2512.23828v1#S6)
