"""Reproduce the three finite-difference certificates for the spider (1,p,q)."""

from functools import cache
from math import comb


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


@cache
def arm_products(p, q, k):
    """Coefficients of B_p B_q - H_p H_q, F_p F_q, and C_p C_q."""
    if k < 0:
        return 0, 0, 0
    failure = self_forcing = unable_to_start = 0
    for i in range(k + 1):
        j = k - i
        hp = choose(p - i - 1, i)
        hq = choose(q - j - 1, j)
        failure += hp * hq
        self_forcing += (choose(p, i) - hp) * (choose(q, j) - hq)
        unable_to_start += choose(p - i - 1, i - 1) * choose(q - j - 1, j - 1)
    return choose(p + q, k) - failure, self_forcing, unable_to_start


def blue(p, q, k):
    _, f, c = arm_products(p, q, k)
    previous_a, previous_f, _ = arm_products(p, q, k - 1)
    return arm_products(p, q, k - 2)[0] + previous_a + previous_f + f - c


@cache
def curvature(p, q, k):
    return blue(p, q, k) ** 2 - blue(p, q, k - 1) * blue(p, q, k + 1)


def difference(p, q, k, i, j):
    return sum(
        (-1) ** (i + j - u - v) * comb(i, u) * comb(j, v)
        * curvature(p + u, q + v, k)
        for u in range(i + 1) for v in range(j + 1)
    )


def certificate(k):
    start, degree = k + 2, 2 * k - 4
    bulk = [difference(start, start, k, i, j)
            for i in range(degree + 1) for j in range(degree - i + 1)]
    strips = [difference(start, q, k, i, 0)
              for q in range(1, start) for i in range(degree + 1)]
    corner = [curvature(p, q, k)
              for p in range(1, start) for q in range(1, start)
              if k < p + q + 2]
    return [(len(values), min(values)) for values in (bulk, strips, corner)]


if __name__ == "__main__":
    expected = {
        3: [(6, 102), (12, 53), (16, 13)],
        4: [(15, 374), (25, 178), (24, 16)],
        5: [(28, 1415), (42, 665), (33, 21)],
    }
    for k, row in expected.items():
        result = certificate(k)
        if result != row:
            raise ArithmeticError((k, row, result))
        print(k, *result)
