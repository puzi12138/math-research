#!/usr/bin/env python3
"""Certify signed errors and improvement factors using rational intervals."""

from __future__ import annotations

from fractions import Fraction
from math import ceil, floor


def midpoint_log_error(n: int) -> tuple[Fraction, Fraction]:
    """Bound log((1 + 1/n)**(n + 1/2)) - 1."""
    u = Fraction(1, 2 * n + 1)
    u_squared = u * u
    terms = 3
    partial_sum = sum(u_squared**j / (2 * j + 1) for j in range(1, terms + 1))
    tail = u_squared ** (terms + 1) / ((2 * terms + 3) * (1 - u_squared))
    return partial_sum, partial_sum + tail


def expm1_bounds(value: Fraction, degree: int) -> tuple[Fraction, Fraction]:
    """Bound exp(value) - 1 by the Taylor sum and a geometric tail."""
    if not 0 <= value < degree + 2:
        raise ValueError("exponential input is outside the tail bound's domain")

    partial_sum = Fraction(0)
    term = Fraction(1)
    for k in range(1, degree + 1):
        term *= value / k
        partial_sum += term
    first_omitted = term * value / (degree + 1)
    tail = first_omitted / (1 - value / (degree + 2))
    return partial_sum, partial_sum + tail


def errors(n: int, e_bounds: tuple[Fraction, Fraction]):
    """Return intervals for A(n) - e and B(n) - e, respectively."""
    e_lo, e_hi = e_bounds
    u = Fraction(1, 2 * n + 1)
    h_lo, h_hi = midpoint_log_error(n)
    alpha_lo = u - (1 - u) * h_hi
    alpha_hi = u - (1 - u) * h_lo

    a_lo, _ = expm1_bounds(alpha_lo, 5)
    _, a_hi = expm1_bounds(alpha_hi, 5)
    b_lo, _ = expm1_bounds(h_lo, 5)
    _, b_hi = expm1_bounds(h_hi, 5)

    # If r = exp(alpha) - 1, then 1 - exp(-alpha) = r / (1 + r).
    return (
        (-e_hi * a_hi / (1 + a_hi), -e_lo * a_lo / (1 + a_lo)),
        (e_lo * b_lo, e_hi * b_hi),
    )


def ratio(old: tuple[Fraction, Fraction], new: tuple[Fraction, Fraction]):
    if old[0] <= 0 or new[0] <= 0:
        raise ArithmeticError("error magnitudes must be positive")
    return old[0] / new[1], old[1] / new[0]


def fixed_point(value: int, places: int) -> str:
    sign = "-" if value < 0 else ""
    digits = str(abs(value)).rjust(places + 1, "0")
    return f"{sign}{digits[:-places]}.{digits[-places:]}"


def show(
    label: str, interval: tuple[Fraction, Fraction], exponent: int, places: int
):
    scale = 10 ** (places - exponent)
    lo = fixed_point(floor(interval[0] * scale), places)
    hi = fixed_point(ceil(interval[1] * scale), places)
    unit = f" * 10^{exponent}" if exponent else ""
    print(f"{label}: [{lo}, {hi}]{unit}")


def main():
    one = Fraction(1)
    e_lo, e_hi = expm1_bounds(one, 40)
    e_bounds = 1 + e_lo, 1 + e_hi
    old_a, old_b = errors(9**9, e_bounds)
    new_a, new_b = errors(10**9, e_bounds)

    ratio_a = ratio((-old_a[1], -old_a[0]), (-new_a[1], -new_a[0]))
    ratio_b = ratio(old_b, new_b)
    if ratio_a[0] <= 1 or ratio_b[0] <= 1:
        raise ArithmeticError("a strict improvement was not certified")

    show("5 digits, listed error", old_a, -9, 15)
    show("5 digits, new error", new_a, -9, 15)
    show("6 digits, listed error", old_b, -18, 15)
    show("6 digits, new error", new_b, -19, 15)
    show("5 digits, improvement factor", ratio_a, 0, 12)
    show("6 digits, improvement factor", ratio_b, 0, 12)


if __name__ == "__main__":
    main()
