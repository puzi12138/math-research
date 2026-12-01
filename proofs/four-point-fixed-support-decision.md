# Deciding fairness for a given four-point support

**English** · [简体中文](four-point-fixed-support-decision.zh-CN.md)

**Theorem.** Given integers $`0<u<v<w`$, a terminating algorithm decides whether a nonuniform $`X`$ on $`\{0,u,v,w\}`$ and an independent, finitely supported integer-valued $`Y`$ can have a sum uniform on its support. An affirmative answer yields both probability laws exactly. Fairness across all four-point supports remains open.

Translate the minima to zero and divide each probability generating polynomial by its constant term. The smallest sum has a unique representation, so the product is binary. All factor coefficients are at most one, and the leading coefficients multiply to one. The normalized four-point factor is $`P=1+s x^u+t x^v+x^w`$. Its roots are algebraic integers since it divides a monic integer polynomial; hence so are its weights. When $`s=t=1`$, ascending coefficient comparison makes the other factor binary as well.

1. The [finite candidate theorem](four-point-finite-candidates.md) constructs a finite superset of algebraic weight pairs. A small root at an auxiliary complex point witnesses nonvanishing on a curve. The point may be outside the physical parameter range. Once it is fixed the estimates hold uniformly over the prefixes and gap positions.
2. The [equal-weight decision theorem](four-point-equal-inner-decision.md) removes a common cyclotomic divisor and controls the remaining unit roots by a walk on finitely many complex lines, including nontorsion roots and nonreal embeddings.
3. The [unequal-weight decision theorem](four-point-unequal-decision.md) bounds coefficients in all embeddings. A long run of ones yields exponential decay at an off-circle conjugate, and an integer norm forces a nontorsion projection to vanish. Dense gaps near a large state yield an additive cube; finite differences and an effective logarithmic lower bound then bound the state.

**Acceptance and witness span.** Retain algebraic-integer pairs in $`(0,1]^2`$ other than $`(1,1)`$. Write $`g=\gcd(u,v,w)`$ and $`m=w/g`$. Restricting the cofactor and product to exponents divisible by $`g`$ and dividing the exponents by $`g`$ gives the reduced problem; substituting $`x^g`$ lifts its witnesses. If the reduced coefficient alphabet has size $`N`$, the graph has at most $`N^m`$ vertices. For a finite factorization continue the input with zeros past the product degree to reach $`m`$ consecutive zeros. Conversely zero input after that state keeps every coefficient zero. A shortest accepting path repeats no vertex, giving a lifted witness with $`\deg B\le gN^m`$. Divide the factors by $`P(1)`$ and $`B(1)`$ to recover probabilities. Maximizing over the candidates and then the finitely many supports with $`w\le W`$ yields a computable witness-span bound depending only on $`W`$. No numerical bound or enumeration of general candidate graphs is reported.

**Reproducible phase bound.** For a fixed nontorsion algebraic phase $`|\beta|=1`$ in the proof let $`d=[\mathbb Q(\beta):\mathbb Q]`$. For $`z=\beta,-1`$ take integers $`H_z>1+\pi+d h(z)`$, with $`h`$ the absolute logarithmic Weil height. Take an integer

```math
A>18\cdot 3!\cdot 2^3(32d)^4\log(4d)H_\beta H_{-1}.
```

Choose $`j`$ so that $`\Lambda=q\log\beta-2j\pi i`$ has imaginary part in $`[-\pi,\pi]`$. This form is nonzero and its coefficients have modulus at most $`2q`$. In the Baker–Wüstholz estimate the modified heights are bounded by $`H_\beta,H_{-1}`$ and the modified height of the form by $`\log(3q)`$. Thus $`|\beta^q-1|\ge(2/\pi)(3q)^{-A}`$; for $`j=0`$ one can also use $`|\Lambda|=q|\log\beta|`$ and decrease the constant. Heights and the integer majorants are computable from minimal polynomials and root isolation. Repeated cube steps still give at most $`2^k`$ terms counted with multiplicity. From $`R^{1/4}\le C(\log(2R))^J`$, taking $`\eta=1/(8J)`$ gives $`R\le(2^{1/8}C\eta^{-J})^8`$. [Baker–Wüstholz, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=6)
