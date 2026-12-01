"""Independent exact verifier of the nine-row multi-drop graph.

The symbolic expressions use repeated triangular division by h=1+y+y^2.
Intervals use endpoint and critical point extrema for quadratics, rather than
Bernstein coefficients. Bounds are rounded outwards only at rational vertices.
"""
from functools import lru_cache

ROWS = 9
WIDTH = 12
POWER = 3 * WIDTH
DEN = 256
ZERO = (0, 0, 0)
ENDPOINTS = (
    256, 258, 260, 264, 268, 272, 276, 280, 288, 296, 304, 312,
    320, 336, 352, 384, 416, 448, 480, 512, 576, 640, 768,
)

def plus(left, right):
    return (left[0] + right[0], left[1] + right[1], left[2] + right[2])

def minus(left, right):
    return (left[0] - right[0], left[1] - right[1], left[2] - right[2])

def symbolic_profiles():
    for depth in range(3, 10):
        for mask in range(1, 1 << ROWS, 2):
            if mask & ((mask << 1) | (mask << 2)):
                continue
            word = tuple(i for i in range(ROWS) if (mask >> i) & 1)
            if depth < ROWS and max(word) > depth - 3:
                continue
            covered = {i + j for i in word for j in (0, 1, 2)}
            holes = tuple(i for i in range(depth) if i not in covered)
            yield depth, word, holes

PROFILES = tuple(symbolic_profiles())
TYPES = tuple((c, w) for c in range(len(PROFILES)) for w in range(1, WIDTH + 1))
WEIGHTS = tuple(w - PROFILES[c][0] for c, w in TYPES)

def make_filter():
    # h^2-X y^2, represented by monomials (y-degree,X-degree).
    square = {(0, 0): 1, (1, 0): 2, (2, 0): 3, (3, 0): 2, (4, 0): 1, (2, 1): -1}
    product = [[0, 0, 0] for _ in range(11)]
    for (i, j), a in square.items():
        for (k, l), b in square.items():
            for shift, factor in enumerate((1, -2, 1)):
                product[i + k + shift][j + l] += factor * a * b
    return tuple(map(tuple, product))

FILTER = make_filter()

def all_transports():
    result = [FILTER[:ROWS]]
    for p in range(POWER):
        previous = result[-1]
        next_values = []
        for i, coefficient in enumerate(previous):
            if i:
                coefficient = minus(coefficient, next_values[i - 1])
            if i > 1:
                coefficient = minus(coefficient, next_values[i - 2])
            next_values.append(coefficient)
        result.append(tuple(next_values))
    return tuple(result)

TRANSPORT = all_transports()

def shifted(exponent, row, positions):
    ans = ZERO
    for index in positions:
        if index <= row:
            ans = plus(ans, TRANSPORT[exponent][row - index])
    return ans

WORD = {
    (profile, exponent, row): (
        shifted(exponent, row, data[1]), shifted(exponent, row, data[2]),
    )
    for profile, data in enumerate(PROFILES)
    for exponent in range(POWER + 1)
    for row in range(ROWS)
}

@lru_cache(250_000)
def filtered_expression(current, previous, width_before_previous, previous_width, step, row):
    depth = PROFILES[current][0]
    previous_depth = PROFILES[previous][0]
    entries = {}

    def add(exponent, value):
        if value != ZERO:
            entries[exponent] = plus(entries.get(exponent, ZERO), value)

    term, hole = WORD[current, step, row]
    add(step, term)
    if step > 0:
        add(step - 1, hole)

    if row >= depth:
        old_exponent = step + previous_width
        term, hole = WORD[previous, old_exponent, row - depth]
        add(old_exponent, term)
        add(old_exponent - 1, hole)

    if row >= depth + previous_depth:
        exponent = step + previous_width + width_before_previous
        add(exponent, TRANSPORT[exponent][row - depth - previous_depth])

    return tuple((exponent, value) for exponent, value in sorted(entries.items()) if value != ZERO)

class Interval:
    def __init__(self, left, right):
        self.left = left
        self.right = right
        self.q = DEN * DEN
        self.lo = left * left
        self.hi = right * right
        self.powers_lo = tuple(left**i * DEN ** (POWER - i) for i in range(POWER + 1))
        self.powers_hi = tuple(right**i * DEN ** (POWER - i) for i in range(POWER + 1))
        self.threshold = 38 * self.powers_hi[3] * self.q * self.q
        self.bounds = {}
        self.terminal = tuple(
            sum(self.bound(0, coef)[1] for coef in FILTER[row + 3:])
            for row in range(ROWS)
        )
        self.discarded = {}

    def bound(self, exponent, coef):
        key = (exponent, coef)
        if key in self.bounds:
            return self.bounds[key]
        constant, linear, quadratic = coef
        q = self.q
        at_lo = constant * q * q + linear * q * self.lo + quadratic * self.lo * self.lo
        at_hi = constant * q * q + linear * q * self.hi + quadratic * self.hi * self.hi
        lower, upper = min(at_lo, at_hi), max(at_lo, at_hi)
        if quadratic:
            vertex_n = -linear * q
            vertex_d = 2 * quadratic
            if vertex_d < 0:
                vertex_d = -vertex_d
                vertex_n = -vertex_n
            if self.lo * vertex_d <= vertex_n <= self.hi * vertex_d:
                value_n = (4 * constant * quadratic - linear * linear) * q * q
                value_d = 4 * quadratic
                if value_d < 0:
                    value_d = -value_d
                    value_n = -value_n
                lower = min(lower, value_n // value_d)
                upper = max(upper, -((-value_n) // value_d))
        lower *= self.powers_hi[exponent] if lower < 0 else self.powers_lo[exponent]
        upper *= self.powers_lo[exponent] if upper < 0 else self.powers_hi[exponent]
        result = (max(0, lower, -upper), max(-lower, upper))
        self.bounds[key] = result
        return result

    def discard(self, prewidth, prior, current):
        previous, previous_width = TYPES[prior]
        profile, width = TYPES[current]
        if PROFILES[profile][0] + PROFILES[previous][0] >= ROWS:
            prewidth = 1
        key = (prewidth, prior, current)
        if key in self.discarded:
            return self.discarded[key]
        for step in range(width, -1, -1):
            for row in range(ROWS - 1, -1, -1):
                expr = filtered_expression(profile, previous, prewidth, previous_width, step, row)
                lower_plus_upper = 0
                total_upper = 0
                for power, coef in expr:
                    lower, upper = self.bound(power, coef)
                    lower_plus_upper = max(lower_plus_upper, lower + upper)
                    total_upper += upper
                if step == width:
                    total_upper += self.terminal[row]
                if lower_plus_upper - total_upper > self.threshold:
                    self.discarded[key] = True
                    return True
        self.discarded[key] = False
        return False

def graph_potential(interval):
    size = len(TYPES)
    potential = bytearray(size * WIDTH)
    rounds = 0
    while True:
        rounds += 1
        modified = False
        for source in range(len(potential)):
            value = potential[source]
            prewidth, prior = divmod(source, size)
            dest_base = (TYPES[prior][1] - 1) * size
            for current, weight in enumerate(WEIGHTS):
                dest = dest_base + current
                candidate = value + weight
                if candidate <= potential[dest] or interval.discard(prewidth + 1, prior, current):
                    continue
                if candidate > 8:
                    raise ArithmeticError((interval.left, interval.right, source, dest))
                potential[dest] = candidate
                modified = True
        if not modified:
            # The unchanged pass verifies the inequality for every edge.
            return max(potential), rounds, len(interval.discarded)

def main():
    if len(PROFILES) != 25 or len(TYPES) != 300:
        raise ArithmeticError("Incorrect profile or strip count")
    if ENDPOINTS[0] != DEN or ENDPOINTS[-1] != 3 * DEN:
        raise ArithmeticError("Incomplete interval coverage")
    for lo, hi in zip(ENDPOINTS, ENDPOINTS[1:]):
        if not lo < hi:
            raise ArithmeticError("Nonascending endpoints")
        maximum, rounds, discarded_count = graph_potential(Interval(lo, hi))
        print(lo, hi, maximum, rounds, discarded_count, flush=True)
    print(f"Independently verified all {len(ENDPOINTS)-1} intervals", flush=True)

if __name__ == "__main__":
    main()
