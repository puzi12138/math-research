#!/usr/bin/env python3
"""Certify the bandwidth threshold and a spectral bound using exact fractions.

Run with no arguments for the three comparisons in the manuscript. For another
comparison, pass --alpha and optionally --eigenvalue, for example

    python verify_threshold.py --alpha 801/1000 --eigenvalue 21/20

The optional comparison supports 1/2 < alpha < 1 and 1 <= eigenvalue <= 4.
It reports an inconclusive result if the interval does not settle the sign
or does not certify positivity of the right-hand solution.
"""

from argparse import ArgumentParser
from fractions import Fraction
from math import factorial


def add(first, second):
    return first[0] + second[0], first[1] + second[1]


def multiply(first, second):
    products = [a * b for a in first for b in second]
    return min(products), max(products)


def scale(interval, factor):
    return multiply(interval, (factor, factor))


def log_bounds(alpha):
    """Bound -log(alpha) by summing 2*atanh((1-alpha)/(1+alpha))."""
    ratio = (1 - alpha) / (1 + alpha)
    lower = 2 * sum(
        (ratio ** (2 * k + 1) / (2 * k + 1) for k in range(24)),
        Fraction(0),
    )
    remainder = 2 * ratio**49 / (49 * (1 - ratio**2))
    return lower, lower + remainder


def trig_sum(log_value, omega_squared, parity, terms):
    """Even parity gives cosine; odd parity gives sine divided by omega."""
    return sum(
        (
            (-omega_squared) ** k
            * log_value ** (2 * k + parity)
            / factorial(2 * k + parity)
            for k in range(terms)
        ),
        Fraction(0),
    )


def trig_bounds(alpha, omega_squared):
    log_lower, log_upper = log_bounds(alpha)
    # On this parameter range, cosine decreases and scaled sine increases.
    cosine = (
        trig_sum(log_upper, omega_squared, 0, 12),
        trig_sum(log_lower, omega_squared, 0, 13),
    )
    sine = (
        trig_sum(log_lower, omega_squared, 1, 12),
        trig_sum(log_upper, omega_squared, 1, 13),
    )
    return cosine, sine


def right_solution_bounds(r, mu, degree):
    """Bound H(r), H'(r), and the minimum of H on [0, r]."""
    coefficients = [Fraction(1)]
    for m in range(degree):
        convolution = sum(
            ((2 * k + 1) * coefficients[m - k] for k in range(m + 1)),
            Fraction(0),
        )
        coefficients.append(-2 * mu * convolution / ((2 * m + 2) * (2 * m + 1)))

    value = sum((c * r ** (2 * m) for m, c in enumerate(coefficients)), Fraction(0))
    derivative = sum(
        (2 * m * coefficients[m] * r ** (2 * m - 1) for m in range(1, degree + 1)),
        Fraction(0),
    )
    # The recurrence implies |c_m| <= 1 throughout the supported range.
    gap = 1 - r**2
    value_error = r ** (2 * degree + 2) / gap
    derivative_error = 2 * r ** (2 * degree + 1) * ((degree + 1) / gap + r**2 / gap**2)
    positive_lower = 1 - value_error + sum(
        (c * r ** (2 * m) for m, c in enumerate(coefficients) if c < 0),
        Fraction(0),
    )
    return (
        (value - value_error, value + value_error),
        (derivative - derivative_error, derivative + derivative_error),
        positive_lower,
    )


def matching_bounds(alpha, eigenvalue, degree=32):
    """Enclose the normalized derivative mismatch at t = 1 - alpha."""
    mu = 1 / eigenvalue
    cosine, sine = trig_bounds(alpha, mu - Fraction(1, 4))
    value, derivative, positive_lower = right_solution_bounds(2 * alpha - 1, mu, degree)
    mismatch = add(
        multiply(add(cosine, scale(sine, -Fraction(1, 2))), value),
        scale(multiply(sine, derivative), 2 * alpha),
    )
    return mismatch, positive_lower


def decimal_bounds(interval, digits=16):
    """Format an enclosure with outward rounding, using integer arithmetic."""
    factor = 10**digits
    lower, upper = interval
    scaled_lower = (lower.numerator * factor) // lower.denominator
    scaled_upper = -((-upper.numerator * factor) // upper.denominator)

    def display(scaled):
        whole, remainder = divmod(abs(scaled), factor)
        sign = "-" if scaled < 0 else ""
        return f"{sign}{whole}.{remainder:0{digits}d}"

    return f"[{display(scaled_lower)}, {display(scaled_upper)}]"


def compare(alpha, eigenvalue, degree):
    mismatch, positive_lower = matching_bounds(alpha, eigenvalue, degree)
    print(f"M({alpha}; {eigenvalue}) in {decimal_bounds(mismatch)}")
    if positive_lower > 0 and mismatch[0] > 0:
        print(f"Certified Lambda({alpha}) < {eigenvalue}.")
        return -1
    if positive_lower > 0 and mismatch[1] < 0:
        print(f"Certified Lambda({alpha}) > {eigenvalue}.")
        return 1
    print("Inconclusive comparison.")
    return 0


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--alpha", type=Fraction, help="bandwidth ratio as a rational number")
    parser.add_argument("--eigenvalue", type=Fraction, help="candidate eigenvalue, default 1")
    parser.add_argument("--degree", type=int, default=32, help="degree index for the H series")
    arguments = parser.parse_args()
    if arguments.degree < 1:
        parser.error("--degree must be positive")
    if arguments.eigenvalue is not None and arguments.alpha is None:
        parser.error("--eigenvalue requires --alpha")
    if arguments.alpha is not None:
        if not Fraction(1, 2) < arguments.alpha < 1:
            parser.error("--alpha must be strictly between 1/2 and 1")
        eigenvalue = arguments.eigenvalue if arguments.eigenvalue is not None else Fraction(1)
        if not 1 <= eigenvalue <= 4:
            parser.error("--eigenvalue must be between 1 and 4")
        return 0 if compare(arguments.alpha, eigenvalue, arguments.degree) else 1

    left = compare(Fraction("0.7871166810"), Fraction(1), arguments.degree)
    right = compare(Fraction("0.7871166811"), Fraction(1), arguments.degree)
    additional_bound = compare(Fraction(801, 1000), Fraction(21, 20), arguments.degree)
    if left == -1 and right == 1 and additional_bound == -1:
        print("Certified 0.7871166810 < alpha_* < 0.7871166811.")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
