#!/usr/bin/env python3
"""Verify an exact coefficient certificate for the double-broom argument.

Run ``python verify_double_broom_ulc.py`` with SymPy installed.  The first
check uses only integer polynomials.  The numerical examples are exact
rational checks of the coefficient ratios and the inequality represented by
the polynomial certificate.  No floating-point arithmetic is used.
"""

from fractions import Fraction
from itertools import product
from math import comb

from sympy import Poly, symbols


K, T, A, B = symbols("K T A B")
VARIABLES = (K, T, A, B)


def poly(expression):
    return Poly(expression, *VARIABLES, domain="ZZ")


def certificate():
    """Expand the certificate in K,T,A,B using exact sparse polynomials."""
    one = poly(1)
    k = poly(K + 1)
    q = 2 * k + 3 * one + poly(T)
    a = poly(A + 2)
    b = poly(B + 2)

    def w(j):
        return (a * b * (q - j + 2 * one) * (q - j + one)
                + (a + b) * j * (q - j + 2 * one)
                + j * (j - one))

    def numerator(j):
        return (q - 2 * j - one) * (q - 2 * j - 2 * one) * w(j)

    def denominator(j):
        return (q - j - one) * (q - j + 2 * one) * w(j + one)

    n0, n1, n2 = (numerator(j) for j in (k - one, k, k + one))
    d0, d1, d2 = (denominator(j) for j in (k - one, k, k + one))
    result = n0 * (d1 - n1) ** 2 * d2 - (d0 - n0) * n1 * (d2 - n2) * d1
    return result, (n0, n1, n2), (d0, d1, d2)


def binomial(n, r):
    if n < 0 or r < 0 or r > n:
        return 0
    return comb(n, r)


def independently_computed_ratio(q, a, b, j):
    """Ratio r_(j+1)/r_j from the reversed base and correction counts."""
    def r(index):
        correction = a * b * binomial(q - index - 1, index)
        base = (a * b * binomial(q, index)
                + (a + b) * binomial(q, index - 1)
                + binomial(q, index - 2))
        return Fraction(correction, base)

    return r(j + 1) / r(j)


def formula_pair(q, a, b, j):
    def w(index):
        return (a * b * (q - index + 2) * (q - index + 1)
                + (a + b) * index * (q - index + 2)
                + index * (index - 1))

    numerator = (q - 2 * j - 1) * (q - 2 * j - 2) * w(j)
    denominator = (q - j - 1) * (q - j + 2) * w(j + 1)
    return numerator, denominator


def numerical_check(polynomial, values):
    big_k, t, aa, bb = values
    k = big_k + 1
    q = 2 * k + 3 + t
    a, b = aa + 2, bb + 2
    pairs = [formula_pair(q, a, b, j) for j in (k - 1, k, k + 1)]
    ratios = [independently_computed_ratio(q, a, b, j)
              for j in (k - 1, k, k + 1)]
    for (numerator, denominator), ratio in zip(pairs, ratios):
        assert denominator > 0
        assert Fraction(numerator, denominator) == ratio
        assert 0 <= ratio <= 1
    s0, s1, s2 = ratios
    difference = s0 * (1 - s1) ** 2 - (1 - s0) * s1 * (1 - s2)
    scale = pairs[0][1] * pairs[1][1] ** 2 * pairs[2][1]
    evaluated = int(polynomial.eval(dict(zip(VARIABLES, values))))
    assert evaluated == difference * scale
    assert difference >= 0
    return q, a, b, ratios, difference, evaluated


def main():
    result, numerators, denominators = certificate()
    coefficients = result.coeffs()
    assert len(coefficients) == 3325, len(coefficients)
    assert all(coefficient > 0 for coefficient in coefficients)
    print(f"Expanded certificate: {len(coefficients)} nonzero coefficients, all positive")
    print(f"Smallest coefficient: {min(coefficients)}")
    print(f"Largest coefficient: {max(coefficients)}")
    gaps = [denominator - numerator
            for numerator, denominator in zip(numerators, denominators)]
    for denominator, gap in zip(denominators, gaps):
        assert all(coefficient > 0 for coefficient in denominator.coeffs())
        assert all(coefficient > 0 for coefficient in gap.coeffs())
    print(f"D_j and D_j-N_j have all positive coefficients for j=k-1,k,k+1; "
          f"gap term counts={[len(gap.terms()) for gap in gaps]}")

    cases = list(product(range(4), repeat=4))
    for values in cases:
        numerical_check(result, values)
    print(f"Exact binomial-ratio and inequality checks: {len(cases)} parameter choices")
    for values in ((0, 0, 0, 0), (1, 2, 1, 3), (3, 1, 3, 2)):
        q, a, b, ratios, difference, evaluated = numerical_check(result, values)
        print(f"K,T,A,B={values}; q,a,b={(q, a, b)}; ratios={ratios}")
        print(f"  exact difference={difference}; certificate={evaluated}")
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
