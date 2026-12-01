"""Certify the reduced odd distances for four colors and degrees four and three."""

from itertools import product


def plus(*polynomials):
    result = {}
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            result[monomial] = result.get(monomial, 0) + coefficient
    return result


def times(left, right):
    result = {}
    for (a, b, c), left_coefficient in left.items():
        for (d, e, f), right_coefficient in right.items():
            key = (a + d, b + e, c + f)
            result[key] = result.get(key, 0) + left_coefficient * right_coefficient
    return result


# The three stored exponents correspond to y,z,t. A polynomial of
# degree n uses the omitted exponent n-y-z-t for x.
one = {(0, 0, 0): 1}
gaps = [{(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1}]
weights = [plus(one, *gaps[:i]) for i in range(4)]


def transfer(messages):
    weighted = [times(weight, message) for weight, message in zip(weights, messages)]
    return [plus(*(weighted[j] for j in range(4) if j != i)) for i in range(4)]


def path_messages(length):
    output = [(one,) * 4]
    while len(output) <= length:
        output.append(transfer(output[-1]))
    return output


def arm_product(lengths, messages):
    values = [one] * 4
    for length in lengths:
        values = [times(values[i], messages[length][i]) for i in range(4)]
    return values


def compare(connector, left, right):
    n = 1 + connector + sum(left) + sum(right)
    messages = path_messages(n - 1)
    left_values = arm_product(left, messages)
    right_values = arm_product(right, messages)
    for _ in range(connector):
        right_values = transfer(right_values)
    tree = plus(*(times(weights[i], times(left_values[i], right_values[i])) for i in range(4)))
    path = plus(*(times(weights[i], messages[n - 1][i]) for i in range(4)))
    coefficients = {m: tree.get(m, 0) - path.get(m, 0) for m in tree.keys() | path.keys()}
    if any(c < 0 for c in coefficients.values()):
        raise ValueError(f"negative coefficient for {connector=}, {left=}, {right=}")
    squares = tuple(coefficients[m] for m in [(2, 0, 0), (0, 2, 0), (0, 0, 2)])
    if min(squares) <= 0:
        raise ValueError(f"nonpositive square coefficient for {connector=}, {left=}, {right=}")
    return n, sum(c > 0 for c in coefficients.values()), squares


for connector, short, long in [(1, 2, 3), (3, 1, 2)]:
    for left_short, right_short in product(range(4), range(3)):
        left = [short] * left_short + [long] * (3 - left_short)
        right = [short] * right_short + [long] * (2 - right_short)
        print(connector, left_short, right_short, *compare(connector, left, right))
