# Steps two and three with the later weight one: an explicit cutoff

**English** · [简体中文](four-point-unit-two-three-cutoff.zh-CN.md)

Let $`d\ge1`$, $`w\gt 3d`$ be integers and $`0\lt s\lt 1`$ be real. If a finite polynomial $`B`$ has nonnegative coefficients, $`B(0)=1`$, and

```math
C=(1+s x^{2d}+x^{3d}+x^w)B
```

has every coefficient zero or one, then $`\lfloor w/d\rfloor\lt 88`$. We first give a cutoff of 128 and sharpen the circle estimate in the final section. The argument also excludes an admissible one-sided output for $`H=1+s z^2+z^3`$ at every algebraic-integer weight in $`(0,1)`$. This is a different weight range from the [small-sum cutoff](four-point-inner-ratio-estimates.md).

**Fourteen forced digits.** Suppose $`k=\lfloor w/d\rfloor\ge128`$. Write $`a_j=[x^{jd}]B`$ and $`c_j=[x^{jd}]C`$. Through $`j=13`$ the equation is $`a_j+s a_{j-2}+a_{j-3}=c_j`$, with negative indices zero. Each $`a_j`$ lies in $`[0,1]`$. The row at three forces $`a_1=a_3=0`$ since $`a_0=1`$. The positive incoming terms force target one and give

```math
a_2=1-s,\quad a_4=1-s+s^2,\quad a_5=s,\quad
a_6=1-s a_4,\quad a_7=s(1-2s).
```

The four-term factor is monic and divides the monic binary product; $`s`$ is an algebraic integer. Thus $`a_7\ge0`$ gives $`s\lt 1/2`$, with equality excluded by integrality. Next $`a_8=1-s a_6-a_5\ge1-2s\gt 0`$, $`a_9=1-a_6-s a_7=s(1-2s+3s^2)\gt 0`$, and $`a_{10}=1-s a_8-a_7\ge1-2s\gt 0`$. All three incoming sums are positive and their targets are one. Since $`a_8,a_9,a_{10}`$ contribute to rows $`11,12,13`$, these digits also equal one. Consequently $`c_0=1`$, $`c_1=0`$ and $`c_2,\ldots,c_{13}=1`$. The same computation holds for an admissible ray.

**A conjugate root.** The nonzero integer norm of $`s`$ furnishes an embedding with $`|\lambda|=|\sigma(s)|\gt 1`$. Set $`r_0=19/23`$. The polynomial $`H_\lambda(z)=1+\lambda z^2+z^3`$ has a root $`\zeta`$ of modulus $`0\lt r\lt r_0`$. Indeed, if all roots of its reciprocal $`X^3+\lambda X+1`$ had modulus at most $`T=1/r_0`$, then for $`T'\gt T`$ the polynomial $`L=X^3+aX+b`$, $`a=\lambda/(T')^2,\ b=1/(T')^3`$, would have all roots in the open unit disk. On the unit circle its conjugate reciprocal $`L^*`$ satisfies $`|L^*|=|L|`$. Rouché's theorem applied to $`L-bL^*`$ puts both roots of $`(L-bL^*)/X=(1-b^2)X^2-b\bar a X+a`$ there. Their product gives $`|a|\le1-b^2`$. Taking $`T'\downarrow T`$ yields $`|\lambda|\le T^2-T^{-4}\lt 1`$, since $`r_0^2+r_0^6\gt 1`$. This is a contradiction.

**The cancellation test.** Let $`F_*(z)=1/(1-z)-z`$. Its first fourteen digits match $`c_j`$. At $`z=\zeta`$, the factorization $`1+z^3=(1+z)(1-z+z^2)`$ gives the exact identity

```math
|F_*(\zeta)|=\frac{|\lambda|r^2}{|1-\zeta^2|}
\gt \frac{r^2}{1+r^2}.
```

For an admissible ray its actual digit series vanishes at $`\zeta`$ by definition, yet differs from $`F_*(\zeta)`$ by at most $`r^{14}/(1-r)`$. This is impossible because $`1/(1+r_0^2)-r_0^{12}/(1-r_0)\gt 1/100`$.

For a finite witness write $`w=kd+h`$, $`0\le h\lt d`$, and let $`B_i(z)=\sum_j\sigma([x^{i+jd}]B)z^j`$, $`C_i(z)=\sum_j[x^{i+jd}]C\,z^j`$ for $`0\le i\lt d`$ and $`j\ge0`$. Division at zero puts the cofactor coefficients in $`\mathbb Z[s]`$. The row equations are

```math
C_i=H_\lambda B_i+z^{k+\mathbf1_{i\lt h}}B_{(i-h)\bmod d}.
```

Among $`107/128,109/128,111/128`$ choose a radius $`v`$ at distance at least $`1/128`$ from every root modulus of $`H_\lambda`$. The root just found is below $`106/128`$; each remaining root rules out at most one candidate. On $`|z|=v`$ each normalized factor $`1-z/\xi`$ has modulus at least $`1/128`$. For $`|\xi|\le1`$ use the modulus separation divided by $`|\xi|`$; otherwise use $`1-v`$. Thus $`|H_\lambda|\ge2^{-21}`$. Since $`v^k\lt 2^{-22}`$, the largest row norm is at most $`2^{22}/(1-v)\lt 2^{25}`$. The maximum principle gives that bound at $`\zeta`$ as well. In the zeroth row the $`H_\lambda`$ term vanishes, so $`|C_0(\zeta)|\le 2^{25}r^k`$.

Comparing the fourteen digits and dividing by $`r^2`$ gives

```math
\frac1{100}\lt
\frac1{1+r_0^2}-\frac{r_0^{12}}{1-r_0}
\lt 2^{25}r_0^{k-2}\lt \frac1{512}.
```

Here the left expression before the comparison with $`2^{25}r_0^{k-2}`$ decreases with the radius. All numerical checks are rational: $`2^{22}111^{128}\lt 128^{128}`$ and $`2^{34}19^{126}\lt 23^{126}`$ give the two exponential bounds. This contradiction proves the finite cutoff. Its optimal value has not been determined.

## The sharper cutoff 88

The same fourteen digits in fact force $`k\lt 88`$. The three roots of the monic $`H_\lambda`$ have product of modulus one. Besides the distinguished root of modulus $`r\lt 19/23`$, there is one of modulus at least $`1/\sqrt r\gt 11/10`$. Choose one of $`43/50,89/100`$ at distance at least $`3/200`$ from the modulus of the remaining root. On that circle the normalized factor from the distinguished root has modulus at least $`(43/50)/(19/23)-1=39/950`$. The factor from the large root has modulus at least $`1-(89/100)/(11/10)=21/110`$. The last normalized factor contributes at least $`3/200`$, by modulus separation when its root has modulus at most one and by $`1-89/100`$ otherwise. Thus $`|H_\lambda|\ge2457/20900000\gt 1/9000`$. For $`k\ge88`$, $`(89/100)^{88}\lt 1/18000`$, so all residue row norms are at most $`1800000/11\lt 164000`$. At the distinguished root the fourteen-digit estimate would give

```math
\frac1{75}\lt \frac1{1+r_0^2}-\frac{r_0^{12}}{1-r_0}
 \lt 164000r_0^{k-2}\le164000r_0^{86}\lt \frac1{80}.
```

All comparisons are rational; for the last one multiply by $`80\cdot23^{86}`$.
