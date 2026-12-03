# The least total of five integers with square triple sums

**English** · [简体中文](square-triples.zh-CN.md)

Among sets of five distinct integers for which the sum of every three elements is a square, the **least total is $306{,}618$**. The unique set attaining it is

```math
\{-126{,}789,\ 36{,}507,\ 91{,}182,\ 108{,}507,\ 197{,}211\}.
```

The five integers may have either sign, and $0$ is allowed as a square. This is the minimum for the five-element entry in the square-triple variant of Erich Friedman's October 2010 Math Magic problem. [Math Magic problem and answers](https://erich-friedman.github.io/mathmagic/1010.html)

## Construction

Jean Lagrange's 1971 paper reports Jean-Louis Nicolas's computations for sets with square pair sums. Its first five-element set is $`\{-4878,4978,6903,12978,31122\}`$, also credited to Nicolas in Friedman's table. Write these five numbers as $y_i$ and put $U=\sum_i y_i=51{,}103$. Set $x_i=3U-9y_i$. If $j,\ell$ are the two indices missing from a triple of indices $i_1,i_2,i_3$, then

$$
x_{i_1}+x_{i_2}+x_{i_3}=9(y_j+y_\ell).
$$

Every pair sum $y_j+y_\ell$ is a square, so every triple of the $x_i$ sums to a square. This is MacLeod's complement transformation with a factor of 9 to clear the denominator while preserving square sums. It gives the displayed set and a total of $6U=306{,}618$. MacLeod describes the connection with signed examples and gives a table for the all-positive case. [Lagrange, p. 20-07](https://www.numdam.org/item/SDPP_1970-1971__12__A14_0/) · [MacLeod, §2](https://arxiv.org/html/0909.1666#S2)

Write the displayed integers in increasing order. In the order obtained by choosing their index triples lexicographically, the square roots of the ten sums are $30,135,327,270,402,423,486,570,585,630$.

## Minimum and uniqueness

Write any candidate in the order $x_1<x_2<x_3<u<v$, and let $S=x_1+x_2+x_3+u+v$. The ten triple sums add to $6S$ because each integer occurs in six triples. They are all nonnegative and at least one is positive. For example, $x_1+x_2+u>x_1+x_2+x_3\ge0$. Thus $S>0$, and each triple sum is at most $6S$. The construction permits us to restrict the search to $S\le B=306{,}618$.

Write $t^2=x_1+x_2+x_3$ with $t\ge0$, and let $d=v-u>0$. Define three squares

$$
a=x_1+x_2+u,\qquad b=x_1+x_3+u,\qquad c=x_2+x_3+u.
$$

They satisfy $t^2<a<b<c$. Replacing $u$ with $v$ shows that $a+d,b+d,c+d$ are squares. Adding the definitions of $a,b,c$ gives $3u=a+b+c-2t^2$. Substitution into $S=t^2+2u+d$ yields

$$
3S=3d+2(a+b+c)-t^2.
$$

Because $0\le t^2<a<b<c$, this implies $d<S$ and $2c<3S$. All three lower squares therefore lie in $[1,\lfloor 3B/2\rfloor]$, and their partners are larger by at most $B$.

The finite search lists every pair of squares in those bounds and groups them by their difference $d$. For each group, it chooses three distinct lower squares $a<b<c$ and every integer $t\ge0$ with $t^2<a$. If $u=(a+b+c-2t^2)/3$ is integral and $t^2+2u+d\le B$, the reconstruction is

```math
(x_1,x_2,x_3,u,v)
=
(t^2+u-c,\ t^2+u-b,\ t^2+u-a,\ u,\ u+d).
```

These entries are in strictly increasing order because $t^2<a<b<c$ and $d>0$. The definitions already ensure that seven triple sums are squares. The three sums containing both $u$ and $v$ are

$$
a+b+d-t^2,\qquad a+c+d-t^2,\qquad b+c+d-t^2.
$$

Testing these against the squares up to $6B$ completes the search. Every candidate with $S\le B$ supplies a choice in the enumeration, and every accepted choice satisfies all ten square tests. The program returns exactly the set displayed above. This proves the minimum and uniqueness among unordered sets. [Gap enumeration](../code/verify_square_triples.py)

## Independent enumeration

A second program uses the two-square representations that appear in the pair-sum method of Lagrange and MacLeod. For a solution with total $S$, arrange the five integers $S-2x_i$ in increasing order $z_1<\cdots<z_5$. Their pair averages are the complementary triple sums, and $\sum_i z_i=3S$.

Let $q=(z_1+z_2+z_3+z_4)/2$. Because $z_5\ge3S/5$, we have $q\le 6S/5$. Write $a,b,c$ for the averages of $z_1$ with $z_2,z_3,z_4$ in that order. Pairing the four indices in three ways expresses $q$ as a sum of two squares with respective summands $a,b,c$. These representations are distinct. Indeed, $a<b<c$ and both $q-a$ and $q-b$ exceed $c$.

The program enumerates every $q\le\lfloor 6B/5\rfloor$ with three such representations and every way to take one summand from each. Once $a<b<c$ are chosen, the first four $z_i$ are determined by $z_1=a+b+c-q$ and by their averages with $z_1$. For the fifth, write $r^2=(z_1+z_5)/2>c$. Then $(z_2+z_5)/2=r^2+(a-z_1)$ must also be a square. The positive gap $a-z_1$ factors as $(s-r)(s+r)$, so the program checks every factor pair of equal parity. It reconstructs $z_5=2r^2-z_1$, checks the bound on the integral total $(2q+z_5)/3$, and tests the last two pair averages. All five $z_i$ have the same parity, so their integral total $S=(\sum_i z_i)/3$ has that parity as well. The original integers $(S-z_i)/2$ are therefore integral. The second program again returns exactly one set. [Two-square enumeration](../code/check_square_triples.py)

Both programs use only integer arithmetic and the Python standard library. From the repository root, run the following commands.

```bash
python code/verify_square_triples.py
python code/check_square_triples.py
```
