"""Check the corner budget and the relative six-step phases at side 4 modulo 6."""
from collections import Counter
from itertools import product

from verify_square_period_six import recurrent_sides, sector_graph
from verify_square_phase_table import CORNER, side_phases
from verify_sector_spectrum import first_dependence, lift, multiplicities, six_step


def minimum_charge(bits):
    sides = side_phases(4, 0)
    rows = []
    for k, (slope, c) in enumerate(sides):
        previous, previous_c = sides[k - 1]
        incoming = (4 - 8 + previous * previous_c + 3 * bits[k - 1]) % 6
        outgoing = (8 + slope * c + 3 * bits[k]) % 6
        rows.append(CORNER[slope, c][2 * (incoming // 3) + outgoing // 3])
    return min(sum(row[j] for row, j in zip(rows, budget))
               for budget in product(range(3), repeat=4) if sum(budget) <= 2)


def clock_labels(sides):
    labels = {}
    def fits(mask, phase):
        return (mask >> 7 == (7 % 3 != phase)
                and (not (mask & 128) or (mask >> 6) & 1 == (6 % 3 != phase)))
    for first in sorted(sides):
        if first in labels:
            continue
        a, b = first
        [(slope, phase)] = [(s, p) for s in (-1, 1) for p in range(3)
                            if fits(a, (p-s) % 3) and fits(b, p)]
        labels[first] = slope * phase % 3
        queue = [first]
        for u in queue:
            for v in sides[u]:
                next_label = (labels[u] + 1) % 6
                if v not in labels:
                    labels[v] = next_label
                    queue.append(v)
                assert labels[v] == next_label
    return labels


def check():
    centre = (1, 0, 1, 0)
    allowed = {bits for bits in product(range(2), repeat=4) if minimum_charge(bits) <= 114}
    assert allowed == {bits for bits in product(range(2), repeat=4)
                       if sum(a != b for a, b in zip(centre, bits)) <= 1}
    sides = recurrent_sides()
    labels = clock_labels(sides)
    graph = sector_graph(sides)
    blocks = six_step(graph)
    counts = Counter()
    for start, moves in graph.items():
        if not moves:
            continue
        phase, a, b = start
        # For N=n-1=3 (mod 6), the oppositely read face uses
        # the reversed pair at clockwise coordinate N-x+1.
        for x in (phase, phase+3):
            direct = (labels[a] - x) % 6
            reverse = (labels[b[::-1]] - (4-x)) % 6
            assert direct in (0, 3) and reverse in (0, 3)
            matched = labels[a] == labels[b]
            assert matched == (direct != reverse)
        # If the two clocks are equal, the quartic growth factor cannot occur.
        if matched:
            source, reachable = lift(start, blocks)
            _, _, quadratic, quartic = multiplicities(first_dependence(reachable, source))
            assert not quartic
            counts[bool(quadratic)] += 1
    assert sum(counts.values()) > 0 and counts[True] > 0
    print("Five allowed side-bit vectors:", sorted(allowed))
    print("All moving starts passed the reversal test. Matched starts:", dict(counts))


if __name__ == "__main__":
    check()
