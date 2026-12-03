# A six-slot unique digit equation

**English** · [简体中文](unique-digit-equation.zh-CN.md)

Erich Friedman's June 2012 Math Magic puzzle asks for short equations with a unique filling using exactly a specified number of distinct decimal digits. The table leaves the set $`\{1,8,9\}`$ open. The following six-slot equation fills that entry. [Original puzzle and table](https://erich-friedman.github.io/mathmagic/0612.html)

$$
\Box^{\left(\Box\Box-\Box\right)}=\Box\Box.
$$

Each box can receive any digit from 0 to 9 independently. A two-digit number cannot begin with zero, and the completed equation must use exactly three distinct digits across all six slots. The unique filling is

$$
9^{11-9}=81.
$$

## Proof of uniqueness

Write the equation as $a^{10b+c-d}=10e+f$, with $b,e\ge1$, and let $k=10b+c-d$. We have $k\ge1$. Since the result has two digits, $a\ge2$ and $k\ge2$. Since $2^7>99$, we also have $k\le6$. If $b\ge2$, then $k\ge20-9=11$, so $b=1$ and $d-c=10-k$.

For each two-digit power $a^k$, first count the distinct digits in $`\{1,a,e,f\}`$. Checking $2\le a\le9$ and $2\le k\le6$ gives the following eight cases with at most three distinct digits. Each has exactly three, so $c$ and $d$ must both come from the set in the middle column.

| $a^k=10e+f$ | Available digits for $c,d$ | Required $d-c$ |
| --- | --- | ---: |
| $2^4=16$ | $1,2,6$ | 6 |
| $2^5=32$ | $1,2,3$ | 5 |
| $3^4=81$ | $1,3,8$ | 6 |
| $4^2=16$ | $1,4,6$ | 8 |
| $4^3=64$ | $1,4,6$ | 7 |
| $5^2=25$ | $1,2,5$ | 8 |
| $6^2=36$ | $1,3,6$ | 8 |
| $9^2=81$ | $1,8,9$ | 8 |

Only the last row has two digits separated by the required difference, with $d=9$ and $c=1$. This gives $a=9$, $b=1$, $c=1$, $d=9$, $e=8$, and $f=1$.

The witness gives an upper bound of six slots. The verification script checks the $10\times9\times10\times10=9{,}000$ choices for $a,b,c,d$ with exact integer arithmetic. The two output digits are determined by the value of the power. Run `python code/verify_digit_equation.py` from the repository root. [Verification script](../code/verify_digit_equation.py)
