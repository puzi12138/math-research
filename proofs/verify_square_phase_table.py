"""Join the 24 independently enumerated corner signatures. Standard library only."""

from itertools import product


# Each row lists the cost of using 0, 1, or 2 units of endpoint deficit.
# Within a (slope, corner offset) entry, the four triples are indexed by
# incoming/outgoing half-period bits 00, 01, 10, 11.
CORNER = {
    (-1, 0): [(33, 23, 19), (36, 26, 16), (30, 26, 16), (33, 23, 19)],
    (-1, 1): [(32, 26, 18), (33, 25, 19), (33, 25, 19), (34, 26, 18)],
    (-1, 2): [(34, 28, 20), (35, 27, 21), (35, 27, 21), (36, 28, 20)],
    (+1, 0): [(35, 27, 21), (34, 28, 20), (36, 28, 20), (35, 27, 21)],
    (+1, 1): [(31, 25, 17), (32, 24, 18), (32, 24, 18), (33, 25, 17)],
    (+1, 2): [(31, 25, 17), (32, 24, 18), (32, 24, 18), (33, 25, 17)],
}


def side_phases(n, center_offset):
    slope, offset = 1, center_offset
    sides = []
    for _ in range(4):
        sides.append((slope, offset))
        slope, offset = -slope, (n - 1 + slope * offset) % 3
    assert (slope, offset) == (1, center_offset)
    return sides


def least_charge(n, offset, table=CORNER):
    sides = side_phases(n, offset)
    best = None
    for bits in product(range(2), repeat=4):
        local = []
        for k, (slope, c) in enumerate(sides):
            previous, prev_offset = sides[k - 1]
            incoming = (n - 8 + previous * prev_offset + 3 * bits[k - 1]) % 6
            outgoing = (8 + slope * c + 3 * bits[k]) % 6
            assert incoming % 3 == (c - 7) % 3 and outgoing % 3 == (8 + slope * c) % 3
            local.append(table[slope, c][2 * (incoming // 3) + outgoing // 3])
        for deficits in product(range(3), repeat=4):
            if sum(deficits) <= 2:
                charge = sum(cost[used] for cost, used in zip(local, deficits))
                best = charge if best is None else min(best, charge)
    return best


def main():
    charges = [[least_charge(n, c) for c in range(3)] for n in range(6)]
    assert charges == [[122,112,112], [116,116,116], [120,112,112],
                       [124,110,110], [114,114,114], [118,112,112]]
    for n, row in enumerate(charges):
        raw = (192 - min(row)) // 2 - 1
        feasible = raw - (raw + 2*n*n - 4*n) % 3
        print(n, 'mod 6, minimum charges', row, 'rounded upper bound', feasible)
    pure = {(-1,0):30, (-1,1):32, (-1,2):38, (+1,0):34, (+1,1):32, (+1,2):32}
    pure_sums = [[sum(pure[p] for p in side_phases(n,c)) for c in range(3)] for n in range(3)]
    assert pure_sums == [[144,126,126], [128,134,134], [132,132,132]]
    print('Pure-core corner sums by n modulo 3 and initial offset:', pure_sums)


if __name__ == '__main__':
    main()
