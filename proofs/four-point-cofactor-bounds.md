# How many cofactor coefficients does an unfair four-point factor need?

**English** · [简体中文](four-point-cofactor-bounds.zh-CN.md) · [Output size and residue classes](four-point-output-residues.md)

**Proposition.** Let $`P=1+ax^u+bx^v+x^w`$ with $`0\lt u\lt v\lt w`$ and $`a,b\gt0`$. Let $`B`$ be a finite polynomial with nonnegative real coefficients and constant term one. If $`C=PB`$ is binary and the factorization is unfair, then

```math
\deg B\gt w,\qquad |\mathrm{supp}\,B|\ge8.
```

Here binary means that each coefficient is zero or one, and unfair means that some coefficient of a factor is strictly between zero and one. Translating the two integer supports and dividing each probability generating polynomial by its constant coefficient gives exactly this normalization. We prove a sharper span inequality in the course of counting the coefficients.

## Coefficients at the two ends

Write $`n=\deg B`$, $`q_j=[x^j]B`$, $`c_j=[x^j]C`$, and extend all coefficient sequences by zero. Both factors have coefficients at most one because the other constant term is one. Their leading coefficients are one. In particular $`q_0=q_n=1`$. Since $`P`$ is a monic divisor of the monic integer polynomial $`C`$, its roots and hence $`a,b`$ are algebraic integers. A rational algebraic integer is an integer. We use throughout

```math
c_j=q_j+a q_{j-u}+b q_{j-v}+q_{j-w}.\qquad (1)
```

If $`a=b=1`$, induction in (1) makes $`B`$ binary. Assume at least one inner weight is fractional. Put $`s=w-v`$, $`d=v-u`$, $`T=u+v`$. Reversing both factors means $`q_j^*=q_{n-j}`$ and exchanges $`u,s`$ and $`a,b`$ while preserving $`d`$. Before degree $`u`$ the coefficients $`q_j`$ are integral. After degree $`n-s`$ they are integral by reversal. At degree $`w`$, the contribution $`q_0=1`$ gives $`q_w=q_{w-u}=q_s=0`$.

The equations at $`u,v`$ give $`q_u=1-a`$, $`q_v\le1-b`$. For $`h=a q_v+bq_u`$ we have $`h\le1-ab-(1-a)(1-b)\lt1`$. If $`h=0`$ then $`q_u=q_v=0`$, so $`a=1`$. The recurrence is integral below $`v`$ and $`1=c_v=b+q_d`$ forces $`b=1`$. Thus $`0\lt h\lt1`$. The term $`q_{T-w}`$ is integral since $`T-w=u-s\lt u`$. Degree $`T`$ forces it to vanish. In particular $`u\ne s`$, since otherwise $`q_{T-w}=q_0`$. Degrees $`T`$ and $`w+T`$ now give

```math
q_T=1-h\in(0,1),\qquad h=q_{w+T}+a q_{w+v}+b q_{w+u}.\qquad (2)
```

We need $`n\gt w+u+s`$. If $`n\lt w+u+s`$, the three cofactor entries on the right of (2) are integral, and $`q_{w+T}=0`$. If $`q_{w+u}=1`$, (1) at $`w+u`$ gives $`q_u=0`$ and $`a=1`$. Then $`b\lt1`$, $`q_v=1-b`$ by integrality below $`v`$, and (2) gives $`q_{w+v}=0`$ and $`h=b`$. But $`h=q_v=1-b`$ would give $`b=1/2`$. Hence $`q_{w+u}=0`$ and $`q_{w+v}=1`$. Equation (1) at $`w+v`$ gives $`q_v=0`$, so $`a=h=b(1-a)\lt b`$. Reversal gives $`b\lt a`$.

If $`n=w+u+s`$, then $`q_{w+u}=q_s^*=1-b`$. Degree $`n`$ gives $`q_{n-w}=q_{u+s}=0`$, and (1) gives $`c_{w+u}=2-a-b\gt0`$. Therefore $`a+b=1`$. In (2), $`q_{w+T}=0`$ and $`I=q_{w+v}\in\{0,1\}`$. If $`I=1`$, degree $`w+v`$ forces $`q_v=0`$, and (2) becomes $`b^2=a(1+b)`$. This gives $`b^2=1/2`$. Hence $`I=0`$ and (2) becomes $`a q_v=b(a-b)\ge0`$. This gives $`a\ge b`$, and reversal gives $`b\ge a`$, forcing $`a=b=1/2`$. Both possibilities violate algebraic integrality. This proves the span inequality.

Set $`T^*=2w-T=2s+d`$, $`J=n-T^*`$, and $`K=n-s`$. By (2) in both directions, $`q_T,q_J\in(0,1)`$. The strict span inequality implies

```math
u\lt2u\lt\min(T,J)\le\max(T,J)\lt n-2s\lt K\lt n.\qquad (3)
```

Suppose henceforth that $`B`$ has at most seven positive coefficients, leaving at most five interior positions.

## Exactly one fractional inner weight

After reversal take $`a=1`$, $`b=t\in(0,1)`$. Write $`\ell=1-t`$ and $`p=1-t+t^2`$. Integrality below $`v`$ gives $`q_v=\ell`$ as its first fractional coefficient. We have $`q_T=t`$ and $`q_K=\ell`$. For the reverse factor $`1+t x^s+x^{s+d}+x^w`$, saturation at $`s+d`$ gives $`q^*_{s+d}=0`$. The reverse of (2) gives $`q_J=t`$. Hence $`J\gt v`$, since equality would force $`t=\ell=1/2`$. At reverse degree $`2s`$, the two unit-shifted entries have indices $`s-d,s-d-u\lt s`$. They are integers and must vanish alongside the positive contribution $`t\ell`$. Thus

```math
q^*_{2s}=p\gt\max(t,\ell),\qquad d\ne s,\quad d+u\ne s .\qquad (4)
```

If $`n\ne2w`$, then $`T\ne J`$ and the five interior positions $`v,T,J,K,n-2s`$ exhaust the budget. In the reverse sequence only $`0,s`$ occur below $`2s`$. At reverse degree $`3s`$ the two unit-shifted indices $`2s-d,2s-d-u`$ cannot hit zero alongside $`t p\gt0`$, or $`s`$ by (4). Thus $`q^*_{3s}=1-tp`$. Its value lies strictly between $`\ell`$ and $`p`$ and hence must be $`t`$. This gives $`t^3-t^2+2t-1=0`$. The cubic has no rational root, so $`1,t,t^2`$ are linearly independent over $`\mathbb Q`$. At degree $`4s`$ the term $`t q^*_{3s}=t^2`$ has positive $`t^2`$ coefficient, while the other entries belong to $`\{0,1,t,\ell,p\}`$ and have nonnegative $`t^2`$ coefficient. Their sum cannot be the integer $`c^*_{4s}`$.

If $`n=2w`$, then $`T=J`$, $`K=w+v`$, and $`n-2s=2v`$. At degree $`w+v`$, (1) gives $`q_{w+v}+q_{w+v-u}=t`$. Thus $`q_{w+v-u}=H=2t-1`$, strictly between zero and $`t`$ since $`t=1/2`$ is impossible. Its index is strictly between $`v`$ and $`K`$, and its value differs from the intervening known values $`t,p`$. It uses the last available position. The entire reverse support is therefore

| Index | $`0`$ | $`s`$ | $`2s`$ | $`T^*`$ | $`T^*+u`$ | $`s+u`$ | $`n`$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Coefficient | $`1`$ | $`\ell`$ | $`p`$ | $`t`$ | $`\ell`$ | $`H`$ | $`1`$ |

Again inspect the two unit-shifted indices at reverse degree $`3s`$. Besides $`0,s`$, already excluded, the only possible hit below $`2s`$ is $`s+u`$. By (4) this happens exactly when $`s=2u+d`$. If there is no hit, $`q^*_{3s}=1-tp\in(\ell,p)`$ must equal $`H`$, since $`3s=T^*`$ would give $`d=s`$. If there is a hit, every interior position in the table is below $`3s`$ and $`n-3s=d\gt0`$. Thus $`q^*_{3s}=0`$, again giving $`1-tp=H`$. Now $`t^3-t^2+3t-2=0`$, another cubic with no rational root. At reverse degree $`2s+u`$, the term $`t q^*_{s+u}=2t^2-t`$ has positive $`t^2`$ coefficient, and every other contribution in the table or zero has nonnegative $`t^2`$ coefficient. This excludes the last case with one fractional weight.

## Two fractional inner weights

At $`2u`$, the term $`a(1-a)\gt0`$ forces the integral entry $`q_{2u-w}`$ to vanish. Equation (1) becomes

```math
q_{2u}=1-a+a^2-bI,\qquad I=q_{u-d}\in\{0,1\}.\qquad (5)
```

Any positive $`q_{2u}`$ is fractional. If it is zero, $`I=1`$ and $`b=1-a+a^2\gt a`$. Reversal gives $`a\gt b`$ if $`q^*_{2s}=0`$, so these two entries cannot both vanish.

When $`n\ne2w`$, the four fractional positions $`u,T,J,K`$ are distinct. By (3) there is room for only one of $`2u,n-2s`$. When $`n=2w`$, if both occur, the entire interior support is $`u,2u,T,2v,K`$. Then $`1=c_v=q_v+a q_d+b`$ forces $`d\in\{u,2u\}`$. Indeed, either $`v=2u`$ or $`q_v=0`$ and $`d\lt v`$ must be occupied. Reversal gives $`d\in\{s,2s\}`$. As $`u\ne s`$, we may reverse to take $`d=u=2s`$. This gives $`w=5s`$ and $`w-s=4s=T^*`$, where reverse saturation at $`w`$ requires $`q^*_{T^*}=0`$, contradicting (2).

Thus arrange $`q_{2u}=0`$, $`q^*_{2s}\gt0`$ by reversal. Put $`A=1-a`$. Formula (5) gives $`b=A+a^2`$, $`1-b=aA`$, and $`q_{u-d}=1`$. Hence $`d\le u`$. If $`d\lt u`$, the position $`u-d`$ needs an additional slot beyond $`u,T,J,K,n-2s`$. Such a slot exists only when $`T=J`$, and then $`u-d`$ uses the last one. There is no slot at $`v=u+d\in(u,2u)`$ by (3). Thus $`q_d=(1-b)/a=A`$ at an integral position $`d\lt u`$, a contradiction. It follows that $`d=u`$, $`v=2u`$, $`q_v=0`$, and $`q_{3u}=1-bA`$.

First suppose $`L=n-2w\ne0`$. The five interior positions are

```math
u,\quad 3u,\quad 3u+L,\quad 4u+L,\quad 4u+s+L .
```

At degree $`4u`$, $`q_{2u-s}`$ vanishes. Its index is below $`2u`$ and could hit only $`0`$ or $`u`$. The former would overfill the coefficient, and the latter requires $`s=u`$. Hence $`q_{4u}=1-aq_{3u}=A(1+ab)`$ lies strictly between $`A`$ and one. Its index differs from $`4u+L`$, and the last listed entry has value $`1-b=aA\lt A`$. Thus $`4u=3u+L`$, giving $`L=u`$. The reverse form of (5) now gives $`q_{5u}=q^*_{2s}=1-b+b^2`$ since $`s-u\ne0`$ and the reverse sequence has no occupied position strictly between $`0`$ and $`s`$. At forward degree $`5u`$ the index $`3u-s`$ can hit only $`u`$ or $`0`$. The first requires $`s=2u`$, already excluded at $`4u`$. The second overfills $`c_{5u}`$ alongside $`a q_{4u}\gt0`$. Thus

```math
q_{5u}=1-aq_{4u}-bq_{3u}=bA^2\lt1-b+b^2,
```

where $`b=A+a^2\gt A^2`$. This contradicts the reverse value.

Finally let $`n=2w`$. The known interior positions are $`u,3u,4u,4u+s`$, leaving at most one more. The tail entry $`q_{5u+s}`$ is integral since $`5u+s\gt K=4u+s`$, and vanishes by (2). Also $`q_{w+v}=q_K=1-b=aA`$. Substituting in (2) gives $`bq_{w+u}=bA-a^2 A=A^2\gt0`$. The last position is therefore $`w+u=3u+s`$, distinct from the others because $`s\ne u`$. In (5) reversed, $`q^*_{s-u}=q_{5u+s}=0`$, giving $`q_{4u}=1-b+b^2`$. In the forward equation the extra position is above $`2u-s`$. As in the preceding case $`q_{2u-s}=0`$ and $`q_{4u}=A(1+ab)`$. Equality of the two values gives $`a(1-2bA)=0`$, hence $`bA=1/2`$. The left side is an algebraic integer. This final contradiction proves the eight-point bound.
