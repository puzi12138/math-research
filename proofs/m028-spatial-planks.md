# M028 Three planks with independent normals

**English** · [简体中文](m028-spatial-planks.zh-CN.md) · [Mathematics catalog](../README.md#m028)

Let $`K\subset\mathbb R^3`$ be a compact convex set with nonempty interior. In a unit direction $`u`$, write $`w_K(u)`$ for the length of the orthogonal projection of $`K`$ onto the line spanned by $`u`$. A closed plank with unit normal $`u`$ and Euclidean width $`d`$ has **relative width** $`d/w_K(u)`$.

**Theorem.** If finitely many closed planks with widths $`d_i`$ and unit normals $`u_i`$ cover $`K`$, then their total relative width satisfies

```math
P=\sum_i\frac{d_i}{w_K(u_i)}
\ \ge\ C_3
=\frac{8}{2+\sqrt{3}+\sqrt{71-12\sqrt{3}}}
=0.739485488288204\ldots .
```

The theorem allows arbitrary plank directions and zero-width planks. For three planks with linearly independent normals, the original question asks whether $`P\ge1`$. That question remains open. The constant above exceeds the three-dimensional value $`\sqrt{3}-1=0.7320508075\ldots`$ of the bound proved by Bakaev and Yehudayoff. [Bakaev and Yehudayoff, Theorem 8](https://arxiv.org/html/2602.20290v2)

## Widths and extreme chords

Let $`L=(K-K)/2`$ be the half-difference body and $`B`$ the Euclidean unit ball. Apply the same invertible linear map to the body and the planks so that $`B`$ is the maximum-volume ellipsoid in $`L`$. Relative widths are invariant under this change of coordinates. Indeed, a plank width and the corresponding projection width of $`K`$ acquire the same scaling factor when the transformed normal is normalized. Use $`K,L,u_i,d_i`$ for the transformed data, and put $`p_i=d_i/w_K(u_i)`$.

For a convex body $`A`$, write $`h_A(u)=\max_{x\in A}\langle u,x\rangle`$. The symmetric form of John's theorem gives $`B\subset L\subset\sqrt{3}B`$. It also gives finitely many unit contact normals $`n_h`$ with $`h_L(n_h)=1`$ and positive weights $`a_h`$ satisfying

```math
\sum_h a_h n_h n_h^{\mathsf T}=I,
\qquad \sum_h a_h=3.
```

The second identity follows from the first by taking the trace. For each $`i`$, choose $`v_i\in L`$ with $`\langle u_i,v_i\rangle=h_L(u_i)`$, and put $`r_i=\|v_i\|`$. There is a point $`m_i`$ for which both $`m_i+v_i`$ and $`m_i-v_i`$ belong to $`K`$. Their projection onto $`u_i`$ has length $`2h_L(u_i)=w_K(u_i)`$.

Write $`\rho_L(u)=\max\{s\ge0:su\in L\}`$. The longest chord of $`K`$ parallel to $`u`$ has length $`2\rho_L(u)`$, since its endpoint difference belongs to $`K-K=2L`$. The chord form of Bang's plank inequality therefore gives

```math
1\le\sum_i\frac{d_i}{2\rho_L(u_i)}
=\sum_i p_i\,\frac{h_L(u_i)}{\rho_L(u_i)}.
```

This form of the plank inequality follows from Bang's method and was observed by Gardner. [Gardner, *Relative width measures and the plank problem*](https://msp.org/pjm/1988/135-2/pjm-v135-n2-p06-s.pdf) · [Bakaev and Yehudayoff, Lemmas 5 and 6](https://arxiv.org/html/2602.20290v2)

Fix $`i`$ and let $`b`$ be a normal to a supporting plane at $`\rho_L(u_i)u_i`$, scaled so that $`h_L(b)=1`$. Then $`\langle u_i,b\rangle=1/\rho_L(u_i)`$, $`\langle v_i,b\rangle\le1`$, and $`\|b\|\le1`$ because $`B\subset L`$. The reflection $`Q_i=2u_i u_i^{\mathsf T}-I`$ is orthogonal and $`I+Q_i=2u_i u_i^{\mathsf T}`$. Thus

```math
\frac{h_L(u_i)}{\rho_L(u_i)}
=\frac{\langle v_i,b\rangle+\langle Q_i v_i,b\rangle}{2}
\le\frac{1+r_i}{2}.
```

Combining the last two estimates yields $`\sum_i p_i r_i\ge2-P`$.

## A common center for the chords

Let $`\mu_h`$ be the midpoint of the projection interval of $`K`$ on $`n_h`$. This interval has length $`2h_L(n_h)=2`$. Since $`m_i\pm v_i`$ belong to $`K`$,

```math
|\langle n_h,m_i\rangle-\mu_h|
\le 1-|\langle n_h,v_i\rangle|.
```

Set $`c=\sum_h a_h\mu_h n_h`$. Use John's identity to write $`m_i-c=\sum_h a_h(\langle n_h,m_i\rangle-\mu_h)n_h`$. As $`|\langle n_h,v_i\rangle|\le1`$, the triangle inequality gives

```math
\begin{aligned}
E_i:=\|m_i-c\|
&\le\sum_h a_h(1-|\langle n_h,v_i\rangle|)\\
&\le\sum_h a_h(1-\langle n_h,v_i\rangle^2)
=3-r_i^2 .
\end{aligned}
```

The same point $`c`$ is the center of a ball inside $`K`$. For $`x\in K`$ and any unit vector $`u`$, John's identity and Cauchy–Schwarz give

```math
|\langle u,x-c\rangle|
\le
\left(\sum_h a_h\langle u,n_h\rangle^2\right)^{1/2}
\left(\sum_h a_h(\langle n_h,x\rangle-\mu_h)^2\right)^{1/2}
\le\sqrt{3}.
```

The first factor is $`1`$. Every squared displacement in the second is at most $`1`$. Hence $`K-c\subset\sqrt{3}B`$. In every unit direction $`u`$, the width identity $`h_{K-c}(u)+h_{K-c}(-u)=2h_L(u)\ge2`$ gives $`h_{K-c}(u)\ge 2-\sqrt{3}`$. The support-function criterion for inclusion now gives $`c+RB\subset K`$, where $`R=2-\sqrt{3}>0`$.

## The symmetric body and the lower bound

Define $`\alpha_i=R/(R+E_i)`$. For $`E_i>0`$ put $`b_i=c-R(m_i-c)/E_i`$. This point belongs to $`c+RB`$, and convexity gives

```math
c\pm\alpha_i v_i
=\alpha_i(m_i\pm v_i)+(1-\alpha_i)b_i\in K.
```

If $`E_i=0`$, these are the two original endpoints. The centrally symmetric body $`C=K\cap(2c-K)`$ contains the ball $`c+RB`$ and all the segments $`[c-\alpha_i v_i,c+\alpha_i v_i]`$. Thus $`w_C(u_i)\ge\alpha_i w_K(u_i)`$. The planks cover $`C`$, so Ball's theorem and the estimate on $`E_i`$ give the following inequality. [Ball, *The plank problem for symmetric bodies*](https://arxiv.org/abs/math/9201218)

```math
1\le\sum_i\frac{d_i}{w_C(u_i)}
\le\sum_i\frac{p_i}{\alpha_i}
=P+\frac{1}{R}\sum_i p_i E_i
\le P+\frac{3P-\sum_i p_i r_i^2}{R}.
```

It suffices to consider $`P<1`$, and the chord inequality gives $`P>0`$. Since $`\sum_i p_i r_i\ge2-P>0`$, weighted Cauchy–Schwarz gives $`\sum_i p_i r_i^2\ge(2-P)^2/P`$. Substitution and multiplication by $`RP`$ yield

```math
f(P):=(4-\sqrt{3})P^2+(2+\sqrt{3})P-4\ge0.
```

The polynomial $`f`$ is strictly increasing for $`P\ge0`$, and $`C_3`$ is its unique positive root. To compare with $`\gamma=\sqrt{3}-1`$, use $`2-\gamma=\sqrt{3}\,\gamma`$ to obtain $`f(\gamma)=R\gamma(\gamma-1)<0`$, while $`f(1)=2`$. Hence $`\gamma<C_3<1`$, as claimed.
