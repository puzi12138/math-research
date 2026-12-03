"""Certify the degree-four and degree-five unit-weight strip obstruction.

Run with ordinary Python 3.8+ beside quintic-strip-root-centers.txt.
All decisions use integers or fractions.
"""

from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt
from pathlib import Path


def value_numerator(coef, u, v):
    result, scale = coef[0], 1
    for a in coef[1:]:
        scale *= v
        result = result * u + a * scale
    return result


def passes_schur(coef):
    degree = len(coef) - 1
    row = [a * 4 ** (degree - i) * 3**i for i, a in enumerate(coef)]
    while len(row) > 1:
        first, last = row[0], row[-1]
        if abs(last) >= abs(first):
            return False
        new = [first * a - last * b for a, b in zip(row[:-1], row[:0:-1])]
        divisor = 0
        for entry in new:
            divisor = gcd(divisor, entry)
        row = [entry // divisor for entry in new]
    return True


def candidate_list(degree, bounds):
    survivors = set()
    for middle in product(*(range(-b, b + 1) for b in bounds)):
        for last in (-1, 1):
            coef = (1, *middle, last)
            if value_numerator(coef, 1, 2) * value_numerator(
                coef, 3 ** (degree - 1), 4 ** (degree - 1)
            ) < 0 and passes_schur(coef):
                survivors.add(coef)
    return survivors


def multiply(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def modulus_sq(z):
    return z[0]**2 + z[1]**2


def sqrt_bounds(rational):
    rational = Q(rational)
    grid = 10**7
    i = isqrt(rational.numerator * grid**2 // rational.denominator)
    return Q(i, grid), Q(i + 1, grid)


RADIUS = Q(2, 10**5)


def check_root(coef, center):
    # Coefficients of f(center+z), in ascending powers of z.
    expanded = [(Q(1), Q(0))]
    for a in coef[1:]:
        new = [(Q(0), Q(0))] * (len(expanded) + 1)
        new[0] = (Q(a), Q(0))
        for i, old in enumerate(expanded):
            x, y = multiply(center, old)
            new[i] = (new[i][0] + x, new[i][1] + y)
            new[i + 1] = old
        expanded = new
    rest = sum((abs(x) + abs(y)) * RADIUS**j
               for j, (x, y) in enumerate(expanded) if j != 1)
    assert rest < max(map(abs, expanded[1])) * RADIUS


def third_row(k, x):
    if k == 3:
        return 5 * x*x + 8*x - 1
    assert k == 4
    return 6 * x*x + 16*x


def ratios_for_root(center, k):
    x0 = modulus_sq(center)
    low, high = sqrt_bounds(x0)
    rlo, rhi = low - RADIUS, high + RADIUS
    assert 1 < rlo < rhi < Q(4, 3)
    xl, xh = rlo**2, rhi**2
    llo, lhi = third_row(k, xl), third_row(k, xh)
    a0, ahi = k + 2 * (x0 - 1), k + 2 * (xh - 1)
    energy = Q(7, 8) * (211*xh**3 + 38*xh**2 - 107*xl + 542)
    upper = sqrt_bounds(energy)[1] + max(1, 2 * (xh - 1))
    # Index zero combines all entry depths at least three.
    deep = llo - ahi * max(0, (center[0] + RADIUS) / xl) - rhi**k
    ratios = [rlo**k * deep / upper]
    phase = (Q(1), Q(0))
    for v in range(1, k + 1):
        phase = multiply(phase, (-center[0], -center[1]))
        main = (third_row(k, x0) + (a0 + v)*phase[0], (a0 + v)*phase[1])
        variation = (lhi - llo) + 2*(xh - xl)*rhi**v
        variation += (ahi + v) * v * rhi**(v-1) * RADIUS
        lower = sqrt_bounds(modulus_sq(main))[0] - variation
        ratios.append(rlo**k * lower / upper)
    return ratios


def main():
    assert not candidate_list(4, (5, 10, 9))
    remaining = candidate_list(5, (6, 17, 23, 15))
    assert len(remaining) == 19
    centers_file = Path(__file__).with_name('quintic-strip-root-centers.txt')
    total = 0
    for line in centers_file.read_text(encoding='ascii').splitlines():
        left, right = line.split('|')
        coef = (1, *map(int, left.split()))
        remaining.remove(coef)
        centers = [tuple(Q(int(a), 10**5) for a in point.split(','))
                   for point in right.split()]
        for center in centers:
            check_root(coef, center)
        scores = []
        for k in (3, 4):
            rows = [ratios_for_root(center, k) for center in centers]
            directions = [max(values) for values in zip(*rows)]
            score = min(directions)
            assert score > Q(21, 20)
            scores.append(int(100 * score))
            total += len(directions)
        print(*coef[1:], '|', *scores)
    assert not remaining and total == 171
    print('19 quintics; 171 certified geometric cases; every ratio exceeds 21/20.')


if __name__ == '__main__':
    main()
