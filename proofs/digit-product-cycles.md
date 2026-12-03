# Largest digit-product cycle entries

**English** · [简体中文](digit-product-cycles.zh-CN.md)

Take the product of the decimal digits of a positive integer and multiply it by any integer from 1 to a cap $M$. Repeat the operation, choosing a multiplier at each step. What is the largest starting integer that can return to itself after at least one step? The three question marks in Erich Friedman's July 2019 table have the following answers. [Original problem and table](https://erich-friedman.github.io/mathmagic/0719.html)

| Multiplier cap $M$ | Largest returning integer | Multipliers in order |
| ---: | ---: | --- |
| 11 | 139,968 | 6, 9 |
| 12 | 139,968 | 6, 9 |
| 13 | 1,886,976 | 13 |

For example, the first two rows use $139{,}968\to69{,}984\to139{,}968$. In the third row, $13(1\cdot8\cdot8\cdot6\cdot9\cdot7\cdot6)=1{,}886{,}976$. The original page also lists 1,886,976 as a fixed point, in a separate table. The computation below establishes its maximality for cap 13 and certifies exact maxima for all caps through 50. [Fixed-point list](https://erich-friedman.github.io/mathmagic/0719.html)

## Why the search is finite for every cap

Let $P(n)$ be the product of the digits of $n$, and let $L$ be the smallest positive integer satisfying $M9^L<10^L$. A number $n$ with $k$ digits and leading digit $a$ satisfies $P(n)\le a9^{k-1}$ and $n\ge a10^{k-1}$. Hence

$$
\frac{M P(n)}{n}\le M(9/10)^{k-1}.
$$

If $k>L$, every next value is strictly smaller than $n$. If $k\le L$, every next value is at most $M9^L<10^L$. Thus every trajectory starting above the interval $[0,10^L-1]$ eventually enters it, and the interval contains every positive cycle. A positive cycle never contains a number with a zero digit, since a zero digit sends the next value to zero, where it stays.

## Counting the candidate digit products

Padding with digit 1 gives the same product, so the positive products of at most $L$ digits are exactly the products of $L$ digits from 1 to 9. Each has the form $2^a3^b5^c7^d$. The products that can occur are precisely those with nonnegative integer exponents satisfying

$$
2a+3b+6c+6d\le6L.
$$

For necessity, the contribution of each of the digits 1 through 9 to this weighted sum is at most 6. For sufficiency, use $c$ fives and $d$ sevens. Of the remaining $u=L-c-d$ slots, use $s$ nines when $b=2s$ or $2s+1$. If $b=2s$, the inequality gives $a\le3(u-s)$. The remaining slots can supply any such $a$ by using eights and at most one two or four. If $b=2s+1$, there is at least one slot left after the nines and $a\le3(u-s-1)+1$. Use a three if $a\le3(u-s-1)$, and use a six instead for the extra factor of two in the remaining case. The other slots supply the remaining twos. Fill unused slots with ones.

These products are distinct by unique prime factorization. Grouping by $j=\lfloor b/2\rfloor+c+d$, the number of triples that sum to $j$ is $\binom{j+2}{2}$. For $j<L$, even and odd $b$ together give $(3(L-j)+1)+(3(L-j)-1)=6(L-j)$ choices for $a$. At $j=L$, only even $b$ contributes, with one choice of $a$. The count is therefore

```math
\binom{L+2}{2}+6\sum_{j=0}^{L-1}(L-j)\binom{j+2}{2}
=\binom{L+2}{2}+6\binom{L+3}{4}
=\binom{L+2}{2}^{\!2}.
```

The binomial sum reduces to $\binom{L+3}{4}$ by writing $L-j$ as a sum of ones and taking two successive binomial sums. Thus the search starts with $O((\log M)^4)$ product states even though the largest starting integer can have $O(\log M)$ digits.

## Certifying the largest returning integer

Use each candidate product $q$ as a vertex. For each multiplier $m$ with $1\le m\le M$, add the edge $q\to P(mq)$ with label $mq$ whenever the target is positive. Its target is in the candidate set because $mq<10^L$. A cycle of numbers projects to a closed walk in this graph. Conversely, the edge labels along any closed walk give a valid cycle of numbers. Each label has digit product equal to the target of its edge, so the next edge applies its indicated multiplier to the right digit product.

An edge label can therefore occur in a cycle exactly when its target can reach its source. To shrink the graph, repeatedly remove any vertex with no incoming edge. Such a vertex belongs to no closed walk, so this preserves all cycle labels. The verifier then computes reachability using the remaining edges. In the run through cap 50, $L=38$ gives 608,400 candidate products, and the pruning leaves 473 vertices. The same reduced graph suffices for each lower cap, since a cycle using only smaller multipliers also exists in the full graph.

The verifier adds edges in increasing order of multiplier. Upon adding $u\to v$, any new path can use that edge once, with an old path to $u$ and an old path from $v$. For every vertex that could reach $u$, the program therefore adds all destinations previously reachable from $v$. After processing the edges for each cap, it takes the greatest label whose target can reach its source and checks a corresponding witness cycle using exact integer arithmetic.

## Exact maxima through cap 50

| Multiplier caps | Maximum |
| ---: | ---: |
| 1 | 9 |
| 2 | 64 |
| 3–5 | 384 |
| 6 | 1,344 |
| 7 | 1,728 |
| 8 | 6,144 |
| 9–12 | 139,968 |
| 13–21 | 1,886,976 |
| 22 | 1,916,928 |
| 23–25 | 3,391,488 |
| 26 | 3,899,392 |
| 27–28 | 4,816,896 |
| 29–31 | 4,834,242 |
| 32–33 | 9,483,264 |
| 34–50 | 78,962,688 |

At cap 34, the maximum jumps from 9,483,264 to 78,962,688. The new maximum is a fixed point because $`34\,P(78{,}962{,}688)=78{,}962{,}688`$.

From the repository root, run `python code/verify_digit_product_cycles.py` to reproduce the three answers from Friedman's table. Run `python code/verify_digit_product_cycles.py 50` for all caps through 50. Both commands print a witness multiplier sequence for each cap. [Verification script](../code/verify_digit_product_cycles.py)
