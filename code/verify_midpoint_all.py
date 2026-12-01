"""Verify the finite strip graph for the arbitrary midpoint proof.

The mathematical inputs are the nine forced rows, the bound 38*R**3 for
the filtered difference, a drop depth >= 3, and all strip widths <= 12.
A fixed potential is given explicitly below. Every numerical check uses
integers, including interval endpoints.
"""

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import comb


ROWS = 9
WIDTH = 12
MAX_POWER = 3 * WIDTH
ZERO = (0, 0, 0)

# Consecutive closed intervals for R, all over the denominator 1024.
CERTIFICATE_ENDPOINTS = (
    1024, 1028, 1032, 1036, 1040, 1044, 1048, 1056, 1064, 1072,
    1076, 1080, 1084, 1088, 1092, 1096, 1104, 1120, 1136, 1152,
    1168, 1184, 1200, 1216, 1248, 1280, 1312, 1344, 1376, 1408,
    1472, 1536, 1664, 1792, 1920, 2048, 2304, 2560, 2816, 3072,
)
DENOMINATOR = 1024

# (Capped depth, strip width) -> (allowed preceding widths, potential).
# Unlisted vertices have potential zero.
POTENTIAL_RULES = {
    (3, 4): ((1, 2, 3), 1),
    (3, 5): ((2, 3), 2),
    (4, 5): ((6, 7), 1),
    (5, 4): ((5,), 1),
}


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def spec_comb(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def inverse_digit(exponent, row):
    # From (1+y+y^2)^(-exponent)=(1-y)^exponent*(1-y^3)^(-exponent).
    if exponent == 0:
        return int(row == 0)
    return sum(
        (-1) ** (row - 3 * k)
        * spec_comb(exponent, row - 3 * k)
        * comb(exponent + k - 1, k)
        for k in range(row // 3 + 1)
    )


def filter_coefficients():
    # The filter is the square of (1-y)*((1+y+y^2)^2-X*y^2), X=R^2.
    base = ((1, 0), (1, 0), (1, -1), (-1, 1), (-1, 0), (-1, 0))
    coefficients = [[0, 0, 0] for _ in range(11)]
    for i, a in enumerate(base):
        for j, b in enumerate(base):
            for u, left in enumerate(a):
                for v, right in enumerate(b):
                    coefficients[i + j][u + v] += left * right
    return tuple(tuple(coefficient) for coefficient in coefficients)


H = filter_coefficients()
HP = tuple(
    tuple(
        tuple(
            sum(H[k][power] * inverse_digit(exponent, row - k) for k in range(row + 1))
            for power in range(3)
        )
        for row in range(ROWS)
    )
    for exponent in range(MAX_POWER + 1)
)


@dataclass(frozen=True, slots=True)
class Profile:
    depth: int
    ones: tuple
    missing: tuple


def profiles():
    for depth in range(3, ROWS + 1):
        # At capped depth 9 we relax the final-two-zero constraint.
        last = depth - 3 if depth < ROWS else ROWS - 1
        positions = range(3, last + 1)
        for length in range(4):
            for extra in combinations(positions, length):
                ones = (0,) + extra
                if any(b - a < 3 for a, b in zip(ones, ones[1:])):
                    continue
                covered = {one + k for one in ones for k in (0, 1, 2)}
                missing = tuple(i for i in range(depth) if i not in covered)
                yield Profile(depth, ones, missing)


PROFILES = tuple(profiles())
TYPES = tuple((profile, width) for profile in range(len(PROFILES)) for width in range(1, WIDTH + 1))
TYPE_COUNT = len(TYPES)


def shifted_digits(places, vector):
    return tuple(
        tuple(sum(vector[row - place][k] for place in places if place <= row) for k in range(3))
        for row in range(ROWS)
    )


DIGITS = tuple(
    tuple((shifted_digits(profile.ones, vector), shifted_digits(profile.missing, vector)) for vector in HP)
    for profile in PROFILES
)


@lru_cache(maxsize=None)
def expression(current_index, previous_index, before_width, step, row):
    """Return the coefficient polynomial multiplying each phase p**power."""
    current, _ = TYPES[current_index]
    previous, previous_width = TYPES[previous_index]
    depth = PROFILES[current].depth
    previous_depth = PROFILES[previous].depth
    terms = {step: DIGITS[current][step][0][row]}
    if step:
        terms[step - 1] = DIGITS[current][step][1][row]
    if row >= depth:
        power = step + previous_width
        inherited, correction = DIGITS[previous][power]
        terms[power] = plus(terms.get(power, ZERO), inherited[row - depth])
        terms[power - 1] = plus(terms.get(power - 1, ZERO), correction[row - depth])
        if row >= depth + previous_depth:
            power += before_width
            # The part inherited from this strip uses only its first 3 rows.
            terms[power] = plus(terms.get(power, ZERO), HP[power][row - depth - previous_depth])
    return tuple((power, poly) for power, poly in terms.items() if poly != ZERO)


class Interval:
    def __init__(self, left, right, denominator):
        self.left = left
        self.right = right
        self.denominator = denominator
        self.lo_powers = tuple(left**s * denominator ** (MAX_POWER - s) for s in range(MAX_POWER + 1))
        self.hi_powers = tuple(right**s * denominator ** (MAX_POWER - s) for s in range(MAX_POWER + 1))
        # All bounds and comparisons use the common scale 2*denominator**(MAX_POWER+4).
        self.threshold = 38 * self.hi_powers[3] * 2 * denominator**4
        self.bound_cache = {}
        self.edge_cache = {}
        self.terminal_error = tuple(sum(self.magnitude(0, poly)[1] for poly in H[i + 3:]) for i in range(ROWS))

    def magnitude(self, power, poly):
        """Enclose abs(R**power * poly(R**2)) on the entire interval."""
        key = (power, poly)
        saved = self.bound_cache.get(key)
        if saved is not None:
            return saved
        u, v = self.left**2, self.right**2
        q = self.denominator**2
        c0, c1, c2 = poly
        # The three Bernstein coefficients in X=R**2, scaled by 2*q**2.
        first = 2 * (c0 * q**2 + c1 * q * u + c2 * u**2)
        middle = first + (v - u) * (c1 * q + 2 * c2 * u)
        last = 2 * (c0 * q**2 + c1 * q * v + c2 * v**2)
        lower, upper = min(first, middle, last), max(first, middle, last)
        lower *= self.lo_powers[power] if lower >= 0 else self.hi_powers[power]
        upper *= self.hi_powers[power] if upper >= 0 else self.lo_powers[power]
        result = max(lower, -upper, 0), max(-lower, upper)
        self.bound_cache[key] = result
        return result

    def forbidden(self, current, previous, before_width):
        if PROFILES[TYPES[current][0]].depth + PROFILES[TYPES[previous][0]].depth >= ROWS:
            before_width = 1
        key = (current, previous, before_width)
        if key in self.edge_cache:
            return self.edge_cache[key]
        width = TYPES[current][1]
        for step in range(width, -1, -1):
            for row in range(ROWS - 1, -1, -1):
                largest, total = 0, 0
                for power, poly in expression(current, previous, before_width, step, row):
                    lower, upper = self.magnitude(power, poly)
                    largest = max(largest, lower + upper)
                    total += upper
                error = self.terminal_error[row] if step == width else 0
                if largest - total - error > self.threshold:
                    self.edge_cache[key] = True
                    return True
        self.edge_cache[key] = False
        return False


WEIGHTS = tuple(width - PROFILES[profile].depth for profile, width in TYPES)


def fixed_potential():
    values = []
    for preceding_width in range(1, WIDTH + 1):
        for profile, width in TYPES:
            active_widths, value = POTENTIAL_RULES.get((PROFILES[profile].depth, width), ((), 0))
            values.append(value if preceding_width in active_widths else 0)
    return values


def violating_edge_types(potential):
    """Collect all potential violations, merging tests with identical formulas."""
    raw_count = 0
    edge_types = set()
    for source, value in enumerate(potential):
        before_zero_based, previous = divmod(source, TYPE_COUNT)
        previous_profile, previous_width = TYPES[previous]
        previous_depth = PROFILES[previous_profile].depth
        destination_base = (previous_width - 1) * TYPE_COUNT
        for current, weight in enumerate(WEIGHTS):
            destination = destination_base + current
            if potential[destination] >= value + weight:
                continue
            raw_count += 1
            current_depth = PROFILES[TYPES[current][0]].depth
            # With this much total upward shift, the earlier width is
            # absent from every row of the truncated expression.
            before_width = 1 if current_depth + previous_depth >= ROWS else before_zero_based + 1
            edge_types.add((current, previous, before_width))
    return raw_count, sorted(edge_types)


def verify():
    q = DENOMINATOR
    vertex_count = WIDTH * TYPE_COUNT
    print(
        f"{len(PROFILES)} profiles, {TYPE_COUNT} strip types, {vertex_count} vertices, "
        f"{vertex_count * TYPE_COUNT} potential constraints per interval.",
        flush=True,
    )
    if CERTIFICATE_ENDPOINTS[0] != q or CERTIFICATE_ENDPOINTS[-1] != 3 * q:
        raise ValueError("The intervals must cover [1, 3]")
    potential = fixed_potential()
    potential_counts = tuple(potential.count(value) for value in (0, 1, 2))
    print(f"Vertex counts for potential 0, 1, 2: {potential_counts}", flush=True)
    raw_count, edge_types = violating_edge_types(potential)
    print(
        f"{raw_count} edges violate the potential inequality before filtering, "
        f"with {len(edge_types)} distinct interval tests.",
        flush=True,
    )
    for a, b in zip(CERTIFICATE_ENDPOINTS, CERTIFICATE_ENDPOINTS[1:]):
        if a >= b:
            raise ValueError("Interval endpoints must be strictly increasing")
        interval = Interval(a, b, q)
        for edge in edge_types:
            if not interval.forbidden(*edge):
                raise ValueError(f"Could not rule out edge type {edge} on [{a}/{q}, {b}/{q}]")
        print(f"Certified [{a}/{q}, {b}/{q}]", flush=True)
    print(f"Certified [1, 3] by {len(CERTIFICATE_ENDPOINTS)-1} closed intervals.")


if __name__ == "__main__":
    verify()
