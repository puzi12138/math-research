# A phase-dependent bound for real output differences

**English** · [简体中文](four-point-real-digit-phase-bound.zh-CN.md)

Let $`\lambda=R e^{i\theta}`$ with $`1\le R\le2`$. Use the kernel and Fourier weights of Baravelli's trinomial proof. The numerator $`P_R(y)`$ is real and depends only on $`R`$. Write $`K_\lambda=P_R(y)/(1+y+\lambda z)`$ for its continuous extension on the two-torus, with coefficients $`k_\lambda(n,j)`$ in the convention $`y^nz^j`$. Baravelli's Appendix A proves the finiteness of the following energy and the bound $`S\le 11\pi/10`$. [Proposition 4 and Appendix A](https://hexagonmath.org/pdf/2611.00674v2)

```math
\ell_j=|j+1/2|,\qquad
v_{n,j}=\ell_j\bigl(\ell_j^2+16+(2n+j-5)^2\bigr),
```

```math
E_R=\sum_{n,j} v_{n,j}|k_R(n,j)|^2,\qquad
W_j=\sum_n v_{n,j}^{-1},\qquad S=\sum_j W_j.
```

For every real array $`a`$ on $`\mathbb Z^2`$ with $`|a_{n,j}|\le1`$,

```math
\|k_\lambda*a\|_\infty^2
\le \frac{E_R}{2}\left(S+\left|\sum_j W_j e^{2ij\theta}\right|\right).
```

In particular the factor multiplying $`E_R`$ is at most

```math
S-\frac{7}{10}(1-|\cos\theta|).
```

The right side improves strictly on $`S`$ for every nonreal $`\lambda`$. It applies to a difference of two binary output digits. Complex cofactor entries may appear on the other side of the convolution identity.

**Proof.** The continuous real-parameter kernel satisfies $`K_R(\bar y,\bar z)=\overline{K_R(y,z)}`$, including at its removed singularities. Thus $`k_R(n,j)`$ is real. Rotation in $`z`$ gives $`k_\lambda(n,j)=e^{ij\theta}k_R(n,j)`$. The Fourier series is absolutely summable by weighted Cauchy–Schwarz. At any fixed output site choose a direction $`\phi`$ so that the real part after rotation by $`e^{-i\phi}`$ is its modulus. The reality and unit bound of $`a`$ bound this real part by $`\sum_{n,j}|k_R(n,j)|\,|\cos(j\theta-\phi)|`$. Another weighted Cauchy–Schwarz bounds its square by $`E_R\sum_j W_j\cos^2(j\theta-\phi)`$. Maximizing over $`\phi`$ gives the asserted formula. This maximum is the exact one for the angular weight sum in this estimate.

The reduction from $`S`$ is at least $`\min(W_0,W_{-1})(1-|\cos\theta|)`$, since $`\sin^2\phi+\sin^2(\phi+\theta)\ge1-|\cos\theta|`$. For $`j=0,-1`$, the two sums $`W_j`$ use the odd and even integers $`a=2n+j-5`$, respectively, with summand $`8/(65+4a^2)`$. In each parity the finite rational sum over $`|a|\le32`$ exceeds $`7/10`$. This gives the stated numerical bound.

For example, a strip argument producing a lower bound $`L`$ at a site of $`P_R*b^\Delta`$ in the identity $`P_R*b^\Delta=k_\lambda*c^\Delta`$ must have $`L^2\le E_R(S-\tfrac7{10}(1-|\cos\theta|))`$. All the hypotheses concern the actual bounded arrays at that embedding. This estimate alone leaves the existence of an unfair finite four-point product open.
