"""Enumerate the degree-four and degree-five necessary root conditions exactly."""

from itertools import product
from math import comb
import json
from pathlib import Path


def at_rational(coefficients, numerator, denominator):
    value = coefficients[0]
    power = 1
    for coefficient in coefficients[1:]:
        power *= denominator
        value = numerator * value + coefficient * power
    return value


def cayley_matrix(n):
    # Coefficient j in decreasing order in
    # (3(1-Y))^n f(4(1+Y)/(3(1-Y))).
    return [
        [
            4 ** (n - i) * 3**i * sum(
                comb(n-i, n-j-b) * comb(i, b) * (-1)**b
                for b in range(i+1) if 0 <= n-j-b <= n-i
            )
            for i in range(n+1)
        ] for j in range(n+1)
    ]


def hurwitz_data(coefficients, matrix):
    h = [sum(a*b for a,b in zip(row, coefficients)) for row in matrix]
    if len(h) == 5:
        a,b,c,d,e = h
        delta2 = b*c-a*d
        pivots = [a, e, b, delta2, d*delta2-b*b*e]
    else:
        a,b,c,d,e,f = h
        delta2 = b*c-a*d
        delta3 = d*delta2-b*(b*e-a*f)
        minor = c*delta2-a*(b*e-a*f)
        pivots = [a, f, b, delta2, delta3, e*delta3-f*minor]
    return h, pivots


def enumerate_degree(degree, bounds, left):
    matrix = cayley_matrix(degree)
    rows = []
    counts = {}
    for constant in (-1,1):
        counts[constant] = [0]*(degree+2)
        for middle in product(*(range(-b,b+1) for b in bounds)):
            coefficients = [1,*middle,constant]
            lo = at_rational(coefficients,*left)
            hi = at_rational(coefficients,1,2)
            if lo*hi >= 0:
                continue
            counts[constant][0] += 1
            transformed, pivots = hurwitz_data(coefficients,matrix)
            for index, pivot in enumerate(pivots,1):
                if pivot <= 0:
                    break
                counts[constant][index] += 1
            else:
                rows.append({"coefficients_descending":coefficients,
                             "left_scaled_value":lo,
                             "half_scaled_value":hi,
                             "cayley_coefficients_descending":transformed,
                             "hurwitz_pivots":pivots})
    return counts, sorted(rows, key=lambda item:item["coefficients_descending"])


def main():
    quartic_counts, quartics = enumerate_degree(4,(5,10,9),(27,64))
    assert not quartics
    counts, quintics = enumerate_degree(5,(6,17,23,15),(81,256))
    certificate = {
        "coefficient_order":"descending, including leading and constant terms",
        "house_numerator":4, "house_denominator":3,
        "physical_interval":["81/256","1/2"],
        "tests":["sign change","positive leading","positive constant",
                 "positive Delta1","positive Delta2","positive Delta3","positive Delta4"],
        "quartic_counts":quartic_counts,"quintic_counts":counts,
        "candidate_count":len(quintics),"candidates":quintics,
    }
    target = Path(__file__).with_name("unit-weight-quintic-candidates.json")
    target.write_text(json.dumps(certificate,ensure_ascii=False,indent=2)+"\n",
                      encoding="utf-8",newline="\n")
    print(f"{len(quintics)} quintic candidates; quartic {quartic_counts}; quintic {counts}")


if __name__=="__main__":
    main()
