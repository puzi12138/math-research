# Approximating $e$ with five and six digits

**English** · [简体中文](compound-interest.zh-CN.md)

One variant of Erich Friedman's Math Magic puzzle allows any choice of digits for a specified count. Each occurrence of a digit counts. The allowed symbols are addition, subtraction, multiplication, division, parentheses, the decimal point, and exponentiation. The table “Approximations of e using any digits” lists five- and six-digit expressions by Richard Sabey. Replacing their common parameter $9^9=387{,}420{,}489$ with $10^9=1{,}000{,}000{,}000$ reduces both absolute errors within the same digit counts. The comparison is with these two entries in Friedman's table. [Math Magic puzzle and answers](https://erich-friedman.github.io/mathmagic/0804.html)

| Digits | Listed expression | Improved expression |
| ---: | --- | --- |
| 5 | `(1+9^(-9))^(9^9)` | `(1+.1^9)^(.1^(-9))` |
| 6 | `(1+9^(-9))^(9^9+.5)` | `(1+.1^9)^(.1^(-9)+.5)` |

The five-digit expression uses one digit in the initial `1` and two each in `.1^9` and `.1^(-9)`. The six-digit expression adds the digit in `.5`. Here `.1^9` is $10^{-9}$ and `.1^(-9)` is $10^9$.

## Proof of strict improvement

For $N>0$, set

$$
A(N)=(1+1/N)^N,\qquad B(N)=(1+1/N)^{N+1/2}.
$$

The two table columns correspond to $N=9^9$ and $N=10^9$. For the five-digit expressions, take natural logarithms to obtain

```math
\log A(N)=\int_0^1 \frac{N}{N+t}\,dt.
```

For each $t\in(0,1]$, the integrand lies below $1$ and increases strictly with $N$. It follows that $\log A(N)<1$ and that $A(N)$ increases strictly with $N$. Hence $A(9^9)<A(10^9)<e$.

For the six-digit expressions, write $u=(2N+1)^{-1}$. Since $1+1/N=(1+u)/(1-u)$ and $N+1/2=1/(2u)$,

$$
\begin{aligned}
\log B(N)
&=\frac{1}{2u}\log\frac{1+u}{1-u}\\
&=\frac1u\int_0^u\frac{ds}{1-s^2}\\
&=1+H(u),\qquad H(u)=\sum_{j=1}^{\infty}\frac{u^{2j}}{2j+1}.
\end{aligned}
$$

The last step integrates the geometric series term by term. For each fixed $0<u<1$, the series converges uniformly on the integration interval. The function $H(u)$ is positive and strictly increasing in $u$. Since $u$ decreases strictly as $N$ grows, $e<B(10^9)<B(9^9)$.

## Signed errors and improvement factors

The signed error is the value of the expression minus $e$. The intervals below are rounded outwards, with the given power of ten multiplying both endpoints.

| Expression | Signed error interval |
| --- | ---: |
| Listed, five digits | $`[-3.508180257894649,\,-3.508180257894648]\times10^{-9}`$ |
| Improved, five digits | $`[-1.359140912983644,\,-1.359140912983643]\times10^{-9}`$ |
| Listed, six digits | $`[1.509204407419301,\,1.509204407419302]\times10^{-18}`$ |
| Improved, six digits | $`[2.265234854783969,\,2.265234854783970]\times10^{-19}`$ |

The improvement factor is the listed expression's absolute error divided by the improved expression's absolute error. It lies in $`[2.581174787972,\,2.581174787973]`$ for five digits and in $`[6.662463294841,\,6.662463294842]`$ for six digits.

### Verification with rational arithmetic

Let $H_m(u)$ be the sum of the first $m$ terms of $H(u)$. Each denominator in the tail is at least $2m+3$, so

```math
0\lt H(u)-H_m(u)\le \frac{u^{2m+2}}{(2m+3)(1-u^2)}.
```

Put $h=H(u)$ and $\alpha=1-\log A(N)$. The identity $\log A(N)=(1-u)\log B(N)$ gives $\alpha=u-(1-u)h$. The bound on the tail therefore gives rational intervals for both $h$ and $\alpha$.

For $0\le t<d+2$, set $S_d(t)=\sum_{k=1}^d t^k/k!$. The first term of the exponential tail is $t^{d+1}/(d+1)!$, and each successive term is at most $t/(d+2)$ times its predecessor. Therefore

$$
S_d(t)\le e^t-1\le S_d(t)+\frac{t^{d+1}}{(d+1)!\left(1-t/(d+2)\right)}.
$$

Write $r=e^\alpha-1$ and $s=e^h-1$. The errors are

$$
A(N)-e=-e\frac{r}{1+r},\qquad B(N)-e=e s.
$$

Use the lower exponential bound at the lower endpoint of each input interval and the upper bound at the upper endpoint. Apply the same exponential bounds at $t=1$ to enclose $e$. The function $r/(1+r)$ is increasing on $r\ge0$, so these bounds enclose the signed errors in the displayed identities. If the old and new error magnitudes lie in $[L_o,U_o]$ and $[L_n,U_n]$ with $L_n>0$, their ratio lies in $[L_o/U_n,U_o/L_n]$.

The verifier uses $m=3$ for $H$, $d=5$ for the small exponentials, and $d=40$ for $e=\exp(1)$. Run `python code/verify_e.py` from the repository root to reproduce the intervals and improvement factors. The verifier computes every endpoint exactly with the Python standard-library `Fraction` type. [Verification script](../code/verify_e.py)
