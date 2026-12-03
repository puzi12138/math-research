"""Verify the finite arithmetic in the one-sided unit-end strip proof."""

from dataclasses import dataclass
from fractions import Fraction as Q
from math import comb, floor


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    @staticmethod
    def enclosing(value):
        if isinstance(value, Interval):
            return value
        return Interval(Q(value), Q(value))

    def __add__(self, other):
        other = self.enclosing(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-self.enclosing(other))

    def __rsub__(self, other):
        return self.enclosing(other) + (-self)

    def __mul__(self, other):
        other = self.enclosing(other)
        products = [x * y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        value = self.enclosing(1)
        for _ in range(exponent):
            value *= self
        return value

    def reciprocal(self):
        assert self.lo * self.hi > 0
        return Interval(1 / self.hi, 1 / self.lo)


def energy_integrand(h, x):
    omega = 4 - h
    moment = Q(1, 2) * (h + x) * (h - x) ** 2
    return (
        omega**2 * (Q(65, 4) * moment + 3 * h * x * (h + x))
        + 2 * omega * (omega - h) * moment
        + Q(3, 2) * omega**3 * (3 * h**2 + x**2)
    )


def verify_energy_and_widths():
    nodes = (0, 1, 3, 4)
    multiplicities = (1, 2, 2, 1)
    for power in range(6):
        assert sum(m * h**power for m, h in zip(multiplicities, nodes)) == 6 * comb(2 * power, power)
    # Both sides have degree at most three in x.
    for x in range(4):
        energy = sum(Q(m, 6) * energy_integrand(h, x) for m, h in zip(multiplicities, nodes))
        assert 4 * energy == 211 * x**3 + 38 * x**2 - 107 * x + 542

    # Coefficients of the bottom-row filter at widths three and four.
    for x in range(3):
        t = x - 1
        basic = (1, 2 * t, t**2 + 2 * t, 2 + 2 * t**2)
        coeff = lambda width, n: sum(basic[j] * comb(width + n - j - 1, n - j) for j in range(n + 1))
        assert coeff(3, 1) == 1 + 2 * x
        assert coeff(3, 2) == x**2 + 6 * x - 1
        assert coeff(3, 3) == 5 * x**2 + 8 * x - 1
        assert coeff(4, 2) == x**2 + 8 * x + 1

    r4 = Q(13, 10)
    assert r4**2 > Q(5, 3)
    assert 211 + 38 * Q(3, 5) + 542 * Q(3, 5)**3 < 351
    assert Q(7, 8) * 351 < (8 * r4**3)**2
    r3 = Q(8, 5)
    assert r3**2 > Q(5, 2)
    assert Q(7, 8) * (211 + 38 * Q(2, 5) + 542 * Q(2, 5)**3) < Q(76, 5)**2
    assert r3**4 - r3**3 + 6 * r3**2 - r3 - 1 == Q(9511, 625) > Q(76, 5)
    assert 214**2 < 4 * 38 * 1626
    assert 211 + Q(38, 2) - Q(107, 4) + Q(542, 8) == 271
    assert Q(7, 8) * 271 < Q(77, 5)**2


def third_row_certificates(a, b, h):
    s = Interval(Q(h, 10**5), Q(h + 1, 10**5))
    polynomial = lambda r: r**3 + a * r**2 + b * r - 1
    assert Q(25, 64) < s.lo < s.hi < Q(1, 2)
    assert polynomial(s.lo) < 0 < polynomial(s.hi)
    x = s.reciprocal()
    first = 1 + 2 * x
    third = 5 * x**2 + 8 * x - 1
    m = [Interval.enclosing(1), (a + s) * Q(1, 2)]
    for j in (2, 3):
        m.append(2 * m[1] * m[j - 1] - x * m[j - 2])
    lower = []
    for v in (1, 2, 3):
        value = third**2 + (first + v)**2 * x**v + 2 * third * (first + v) * m[v]
        lower.append(floor(value.lo))
    return tuple(lower)


def main():
    verify_energy_and_widths()
    cases = {
        (-2, 3): (43015, (1627, 1561, 5663)),
        (0, 2): (45339, (1888, 668, 1435)),
        (1, 2): (39264, (3323, 1786, 309)),
        (2, 1): (46557, (2234, 2296, 1929)),
    }
    candidates = set()
    for a in range(-3, 3):
        make_b = lambda s: 1 / s - s**2 - a * s
        low, high = make_b(Q(1, 2)), make_b(Q(25, 64))
        for b in range(floor(low) + 1, floor(high) + 1):
            if b < high:
                candidates.add((a, b))
    assert candidates == set(cases)
    for (a, b), (h, expected) in cases.items():
        observed = third_row_certificates(a, b, h)
        assert observed == expected and min(observed) > 17**2
        print(a, b, *observed)
    print("Verified the energy polynomial, width bounds, four cubics, and twelve phase bounds.")


if __name__ == "__main__":
    main()
