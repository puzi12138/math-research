# A five-row boundary bound for induced paths in rectangles

**English** · [简体中文](grid-snakes-boundary.zh-CN.md) · [Exact integer certificate](../code/verify_boundary_corners.py)

Let $`T(h,w)`$ be the maximum number of vertices in an induced path of the $`h\times w`$ grid graph. For **every** $`h,w\ge11`$,

$$
3T(h,w)\le 2hw-h-w+19. \qquad (1)
$$

The proof combines an edge count with finite inequalities on five-cell slices and four corners. The accompanying Python verifier uses integer arithmetic and the standard library. Its finite calculation is independent of the board dimensions. The known value $`T(12,12)=92`$ requires a constant of at least 12 in any uniform bound of this form. [Niu, Theorem 1](https://arxiv.org/html/2611.26640v1#S1.SS2)

## The cost of a straight side

For a snake of length $`L`$, let $`E`$ count internal edges between two vacant cells and exterior unit sides of vacant cells. Counting all internal edges and the four sides of every vacant cell gives $`3L=2hw+h+w-1-E`$. Define the degree deficit of an occupied cell $`v`$ as $`2-\deg(v)`$. Its sum over the path is two, including for a singleton. [Edge-count identities](grid-snakes-local-structure.md)

Traverse the sides clockwise. At each step read the five cells perpendicular to that side from the exterior inward. Represent their occupancy by a five-bit mask with the exterior cell in bit zero. A pair of successive masks $`a,b`$ is a state if it contains no occupied $`2\times2`$ square. In a triple $`a,b,c`$, the true degrees of the outer four cells of $`b`$ are known. Retain a transition if these occupied cells all have degree at most two, and denote their total degree deficit by $`\delta(a,b,c)`$.

Write $`v(b)`$ for the indicator that the outermost cell is vacant plus the number of vacant-vacant edges within $`b`$. Write $`s(b,c)`$ for the vacant-vacant edges between the two masks. An integer potential $`p(a,b)`$ satisfies

$$
v(b)+s(b,c)+2\delta(a,b,c)\ge1+p(b,c)-p(a,b) \qquad (2)
$$

on every retained transition. To verify this, start all potentials at zero. In each synchronous round update every destination to the minimum of its old value and all predecessor values plus $`v(b)+s(b,c)+2\delta-1`$. Rounds seven and eight agree, which verifies (2). There are 819 states and 19,120 transitions, including 5,624 with $`\delta=0`$. The multiplicities of potentials $`0,-1,-2,-3`$ are respectively 719, 66, 28 and 6. In this local relaxation the six-mask cycle $`21,13,27,18,27,13`$ has unit mean cost with no deficit.

## Joining four corners

On each side retain the central run after removing five slices at either end. The four runs have total length $`2(h+w)-40`$. Summing (2) on each run bounds its counted energy plus twice its counted degree deficit below by its length plus its final potential minus its initial potential.

For the upper-right corner take $`x`$ increasing leftwards and $`y`$ increasing downwards. Its cells have $`1\le x,y\le5`$. Write $`M_i`$ for the five-cell column $`x=i`$ and $`R_i`$ for the five-cell row $`y=i`$, indexing bits from the exterior. Put $`U=M_6`$ and $`V=R_6`$. The incoming top-side run ends at state $`(U,M_5)`$ and the outgoing right-side run starts at $`(R_5,V)`$. The corner energy $`Q`$ counts vacant-vacant edges within the corner, vacant exterior sides along its two exposed boundaries, and vacant-vacant edges across $`(R_5,V)`$. The incoming run has already charged the seam $`(U,M_5)`$.

Let $`j`$ be the actual total degree deficit of occupied cells in the corner. Enumerate the corner columns and $`U,V`$, requiring compatible adjacent slices, degrees at most two inside the corner and $`j\le2`$. The exact minima in this relaxation are

| $`j`$ | 0 | 1 | 2 |
|---:|---:|---:|---:|
| Minimum of $`Q+p(U,M_5)-p(R_5,V)`$ | 6 | 4 | 3 |

Read $`M_1,\ldots,M_5`$ starting with an exterior zero mask. Each new column determines the first four degrees in its predecessor. After appending $`U`$, the outer four rows, twenty cells in total, have been processed. The last two rows and bit four of $`U`$ suffice to evaluate the five remaining degrees, the outgoing seam and its potential for each of the 32 choices of $`V`$. This enumerates a superset of every corner that can occur in a snake. [Corner enumeration and assertions](../code/verify_boundary_corners.py)

The table gives $`Q+2j\ge6-p(U,M_5)+p(R_5,V)`$. Rotate to obtain the other corners. Summing over runs and corners cancels all eight potential terms. No vacant side or edge has been charged twice, and the counted degree deficits come from disjoint cells. Consequently

$$
E+4\ge 2(h+w)-40+4\cdot6,\qquad E\ge2(h+w)-20.
$$

The edge identity gives (1).

## The linear loss and axial reflection on squares

Put $`T_n=T(n,n)`$ and $`q=\lfloor n/3\rfloor`$. Beregovsky recorded the constructive lower bound $`B_n=2q(2n-3q-2)+5`$ in A331968. The companion diagonal construction attains it for every $`n\ge3`$. In particular $`3B_n=2n^2-4n+15+2\,\mathbf{1}_{n\equiv1\pmod3}`$. For every $`n\ge11`$,

```math
\frac{2n-19}{3}\ \le\ \frac{2n^2}{3}-T_n
\ \le\ \frac{4n-15-2\,\mathbf{1}_{n\equiv1\pmod3}}3.
```

Thus the loss from $`2n^2/3`$ has strictly linear order. Beluhov established the leading term with an $`O(n)`$ error. Inequality (1) supplies the sign and a linear lower bound for the loss. [OEIS A331968](https://oeis.org/A331968) · [Diagonal construction](grid-snakes-diagonal-family.md) · [Beluhov, Proposition 8.1](https://ecajournal.haifa.ac.il/Volume2023/ECA2023_S2A16.pdf#page=21)

On an odd square a noncollinear snake invariant under reflection in a horizontal or vertical board midline has exactly one cell on that line. The reflection reverses the path and cannot interchange two adjacent cells across this axis. Removing its fixed middle cell leaves equal path arms on opposite sides. Thus $`L\le 1+2T(n,(n-1)/2)`$. For odd $`n\ge23`$ the half-board meets the dimension requirements of (1), giving

```math
3L\le 2n^2-5n+42,\qquad
T_n-L\ge\left\lceil\frac{n-27+2\,\mathbf{1}_{n\equiv1\pmod3}}3\right\rceil. \qquad (3)
```

A straight snake has $`L\le n`$ and satisfies this inequality as well. Hence **for every odd $`n\ge29`$** a longest snake has neither horizontal nor vertical reflection symmetry. Every longest snake spans the square, so these board midlines are the only possible horizontal and vertical symmetry axes of its shape. A separate cut-insertion and central-edge contraction argument excludes these axes at every even side length. The argument here permits half-turn and diagonal-reflection symmetry on odd squares. The exact maximum and the two square shape counts at general side length remain open.

A 2019 discussion by caduk already counted contacts of vacant cells with one another and with the exterior, and examined forced contacts in the next row. Inequality (2) uses five rows and the corner minima to obtain the negative perimeter correction in (1). [Serpents bien tassés, post 23](https://www.prise2tete.fr/forum/viewtopic.php?id=13729&p=1)
