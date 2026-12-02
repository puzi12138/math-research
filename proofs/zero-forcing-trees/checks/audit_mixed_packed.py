"""Check all short no-HH spines using standard-library arbitrary-size integers.

Run: python audit_mixed_packed.py 11

Each white-count layer is evaluated at u_i=base**(4**i). Products and the
actual-order factor have exponents at most three in each variable. The base
is chosen so large that each ordinary coefficient fits below half a digit.
A guard bit in each digit allows one comparison to check every coefficient.
"""

from argparse import ArgumentParser
from functools import lru_cache


class Certificate:
    def __init__(self, limit):
        self.limit = limit
        self.counts = [0] * (limit + 1)
        # At u_i=1 each H has eight local choices, every other site at most
        # four. Only ceil(limit/2) sites can be heavy. The total over all
        # monomials and white layers cannot exceed upper.
        upper = 8 ** ((limit + 1) // 2) * 4 ** (limit // 2)
        # Both sides of every defect are nonnegative polynomials. Each
        # coefficient is <= the value at all variables 1, bounded as below,
        # since the order there is <=3*limit+1. This also bounds the digits
        # of every partial transfer. Choose half a base strictly larger.
        bound = upper**2 * (3 * limit + 3)**2
        self.bits = bound.bit_length() + 1
        self.base = 1 << self.bits

    @lru_cache(maxsize=None)
    def guard(self, variables):
        digits = 4 ** variables
        all_ones = ((1 << (self.bits * digits)) - 1) // (self.base - 1)
        return all_ones << (self.bits - 1)

    def append(self, state, site, variables):
        # The two trailing zeroes implement y and y^2 shifts at the ends.
        u, v, w = (row + [0, 0] for row in state)
        p = [x + y for x, y in zip(u, v)]
        length = len(p) - (site == "0")
        next_u = []
        next_v = []
        next_w = []
        if site == "H":
            special_shift = self.bits * 4**variables
        for k in range(length):
            previous_p = p[k-1] if k >= 1 else 0
            previous_w = w[k-1] if k >= 1 else 0
            if site == "0":
                next_u.append(w[k])
                next_v.append(p[k] + (v[k-1] if k >= 1 else 0))
                next_w.append((u[k-1] if k >= 1 else 0) + previous_w)
            elif site == "1":
                next_u.append(previous_p + (v[k-2] if k >= 2 else 0)
                              + w[k] + previous_w)
                next_v.append(p[k] + previous_p)
                next_w.append(u[k-2] if k >= 2 else 0)
            else:
                leaf = previous_p + (p[k-2] if k >= 2 else 0)
                next_u.append((leaf << special_shift) + 2*leaf + w[k] + previous_w)
                next_v.append(p[k] + previous_p)
                next_w.append(0)
        return next_u, next_v, next_w

    def check(self, word, state, variables):
        self.counts[len(word)] += 1
        c = [x + y for x, y in zip(state[0], state[1])]
        n0 = len(c) - 1 + variables
        guard = self.guard(variables)
        shifts = [self.bits * 4**i for i in range(variables)]
        for k in range(1, len(c)-1):
            cross = (k+1) * (c[k-1] * c[k+1])
            slope = k * (c[k] * c[k]) - cross
            defect = (n0-k)*slope - cross
            for shift in shifts:
                defect += slope << shift
            # After adding the guards, individual digits lie in [1,base-1],
            # without interdigit carries/borrows. A retained top bit is
            # equivalent to a nonnegative true coefficient for that monomial.
            masked = (defect + guard) & guard
            if masked != guard:
                missing = guard ^ masked
                lowest = (missing & -missing).bit_length() - 1
                raise ValueError((word, k, lowest // self.bits))

    def visit(self, word, state, variables):
        if word and word <= word[::-1]:
            self.check(word, state, variables)
        if len(word) == self.limit:
            return
        for site in "01H":
            if site == "H" and word.endswith("H"):
                continue
            self.visit(word + site, self.append(state, site, variables),
                       variables + (site == "H"))

    def run(self):
        self.visit("", ([1], [0], [0]), 0)
        ordered = [1, 3]
        for m in range(2, self.limit + 1):
            ordered.append(2 * (ordered[-1] + ordered[-2]))
        for m in range(1, self.limit + 1):
            palindromes = ordered[(m+1)//2] if m % 2 else 2 * ordered[m//2-1]
            expected = (ordered[m]+palindromes)//2
            if self.counts[m] != expected:
                raise ValueError(("reversal count", m, self.counts[m], expected))
            print(m, expected)
        print("Total certified", sum(self.counts), "digit width", self.bits)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int, nargs="?", default=10)
    options = parser.parse_args()
    if options.length < 1:
        parser.error("length must be positive")
    Certificate(options.length).run()
