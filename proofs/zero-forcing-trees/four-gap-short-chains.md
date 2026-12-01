# Short chains of four-vertex gaps in caterpillars

**English** · [简体中文](four-gap-short-chains.zh-CN.md) · [Exact certificate](check_q4_chain.py) · [Caterpillar recurrence](caterpillar.md#multi-leaf-spines-with-short-gaps)

For a graph, an initial blue set is a zero forcing set if repeatedly letting a blue vertex with exactly one white neighbor color that neighbor eventually turns the whole graph blue. Initial sets may be disconnected. Let $`z_k(T)`$ count successful initial blue sets of size $`k`$.

Consider a caterpillar whose spine has $`m`$ multi-leaf vertices $`u_1,\ldots,u_m`$, with $`a_i\ge2`$ leaves attached to $`u_i`$. Between consecutive multi-leaf vertices there are exactly four spine vertices with no attached leaves. Thus there are $`m-1`$ consecutive gaps of length four. Write $`n=|V(T)|`$.

**Theorem.** If $`m\in\{3,4,5\}`$, then for every choice of $`a_1,\ldots,a_m\ge2`$ the normalized sequence

```math
\left(\frac{z_k(T)}{\binom{n}{k}}\right)_{k=0}^{n}
```

is log-concave. Consequently $`(z_k(T))_{k=0}^{n}`$ is weakly unimodal. The assertion is uniform in all leaf-cluster sizes.

The result covers two, three, or four consecutive length-four gaps. It is a finite-gap theorem and does not settle arbitrary caterpillars.

## The exact two-state recurrence

It is convenient to count white vertices. Let $`Q_m(y)=\sum_k q_k y^k`$ be the polynomial for successful initial colorings by their number of white vertices. A hub is marked when exactly one of its attached leaves is white. A successful coloring has at most one white leaf at each hub, so the marked hubs are the only possible endpoints of a white fort.

For one four-vertex gap, put

```math
P=(1+y)^4,\qquad H=y^3(2+y),\qquad R=P-H.
```

Here $`P`$ counts all colorings of the gap, $`H`$ counts the open colorings, and $`R`$ counts the closed colorings. An open gap has white endpoints and no adjacent blue vertices in its interior.

Let $`A_i`$ count configurations through hub $`u_i`$ whose last open component has no marked hub, and let $`B_i`$ count those whose last open component has one marked hub. The endpoint hub colors contribute a factor $`(1+y)^m`$. The initial values and the update are

```math
A_1=1,\qquad B_1=a_1y,
```

```math
A_{i+1}=PA_i+RB_i,\qquad
B_{i+1}=a_{i+1}yA_{i+1}+HB_i.
```

The first update either has no marked hub in the old component or closes a component that has one. The second update either marks the new hub or carries the old mark across an open gap. The open-component criterion for caterpillars shows that a coloring is successful exactly when no open component contains two marks. Therefore

```math
Q_m(y)=(1+y)^m(A_m+B_m).
```

This is the specialization of the exact caterpillar recurrence in the companion note.

## Symbolic certificate

Set $`a_i=2+u_i`$ with $`u_i\ge0`$. The total number of vertices is

```math
n=\sum_{i=1}^{m}a_i+5m-4,
```

and the recurrence gives $`\deg Q_m=5m-3`$. For $`1\le k\le5m-3`$, set $`q_k=[y^k]Q_m`$ and define

```math
D_k=k(n-k)q_k^2-(k+1)(n-k+1)q_{k-1}q_{k+1},
```

where coefficients outside the displayed degree are zero. The exact certificate expands each $`D_k`$ as a polynomial in $`u_1,\ldots,u_m`$ with integer coefficients. Every nonzero coefficient is positive. The numbers of nonzero monomials are

| $`m`$ | $`k`$ range | term counts in order of increasing $`k`$ | smallest coefficient |
| --- | --- | --- | --- |
| 3 | 1–12 | $`19,44,54,\ldots,54`$ (ten final entries) | 1 |
| 4 | 1–17 | $`31,106,172,189,\ldots,189`$ (fourteen final entries) | 1 |
| 5 | 1–22 | $`46,221,472,622,648,\ldots,648`$ (eighteen final entries) | 1 |

Since all $`u_i`$ are nonnegative, every $`D_k\ge0`$. This is precisely log-concavity of $`q_k/\binom nk`$. Successful white sets are downward closed and have no internal zero coefficient. Complementing a white set gives a successful blue set, with $`z_j=q_{n-j}`$ and $`\binom n j=\binom n{n-j}`$. The same normalized inequality therefore holds for the blue counts.

The accompanying script uses exact integer polynomial arithmetic. It also compares the recurrence with direct forcing on the $`17`$-vertex instance $`(a_1,a_2,a_3)=(2,2,2)`$. The white coefficients in that check are

```math
(1,17,133,635,2068,4846,8362,10654,9857,6373,2693,659,70).
```

The symbolic expansion is the proof for every nonnegative $`u_i`$; the direct enumeration is an independent finite consistency check.

## Scope

The theorem gives a uniform result for arbitrary leaf multiplicities when the number of hubs is three, four, or five and every consecutive gap has length four. Longer chains and mixed gap lengths require additional inequalities for the two-state recurrence and remain open here.
