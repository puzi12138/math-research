"""Exact small checks for the Laguerre transfer. Requires only Python 3.

The tests exercise the kernel identity, orthonormality and embedding indices.
The large-order sign in the theorem comes from Zhu and Nie, Proposition D.1.
"""

from fractions import Fraction as Q
from math import comb, factorial


def laguerre(j, k):
    """Coefficient of t**k in the ordinary Laguerre polynomial L_j(t)."""
    if k > j:
        return Q(0)
    return Q((-1)**k * comb(j, k), factorial(k))


def check_laguerre(last):
    for i in range(last + 1):
        for j in range(last + 1):
            inner = sum(
                laguerre(i, k) * laguerre(j, l) * factorial(k + l)
                for k in range(i + 1) for l in range(j + 1)
            )
            assert inner == int(i == j), (i, j, inner)
    for r in range(last + 1):
        # Cancel the common exponential and compare coefficients of s**u*t**v
        # in sum_{i+j=r} L_i(s)L_j(t) and sum_{k<=r} L_k(s+t).
        for u in range(r + 1):
            for v in range(r - u + 1):
                tensor = sum(laguerre(i, u) * laguerre(r - i, v)
                             for i in range(r + 1))
                kernel = comb(u + v, u) * sum(laguerre(k, u + v)
                                               for k in range(r + 1))
                assert tensor == kernel, (r, u, v)


def check_corner(n, q):
    p = n // 2
    h = Q(2*q, n)
    # Use distinct rational profiles on the two sides to expose sign errors.
    def profile(sign, t):
        return (t + sign * (t*t + 1)) if Q(1, q) <= t <= q else 0

    diagonal = {
        sign * (n - r): h * profile(sign, r*h)
        for r in range(1, p + 1) for sign in (-1, 1)
    }
    bandwidth = n - ((n + 2*q*q - 1) // (2*q*q))
    assert all(abs(d) <= bandwidth for d, value in diagonal.items() if value)
    for i in range(n):
        for j in range(n):
            if i < p and j >= n-p:
                expected = h * profile(-1, (i + n - j)*h)
            elif i >= n-p and j < p:
                expected = h * profile(1, (n - i + j)*h)
            else:
                expected = 0
            assert diagonal.get(i - j, 0) == expected, (n, q, i, j)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable verification checks.")
    check_laguerre(12)
    for order in range(2, 66):
        for cutoff in (2, 3, 4):
            check_corner(order, cutoff)
    print("Verified exact Laguerre identities through degree 12.")
    print("Verified signs, bandwidth, and both corner blocks for orders 2..65 and q=2,3,4.")
