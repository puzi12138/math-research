"""Independently count symmetric grid snakes by growing their two ends.

Run with Python 3.10 or later. No dependencies beyond the standard library.
The search uses individual grid cells and shares no code with the group search.
"""

from time import perf_counter


ILLUSTRATED_SNAKE = (
    "XXX.XXX.XXX",
    "X.X.X.XXX.X",
    "X.X.XX....X",
    "X.XX.XXX.XX",
    "X..XX..XX..",
    "XXX.XXX.XXX",
    "..XX..XX..X",
    "XX.XXX.XX.X",
    "X....XX.X.X",
    "X.XXX.X.X.X",
    "XXX.XXX.XXX",
)


def verify_witness(snake, length, neighbors, partner_bits):
    if snake.bit_count() != length:
        raise RuntimeError("Wrong number of cells")
    ends = []
    for cell in range(len(neighbors)):
        if not (1 << cell) & snake:
            continue
        if not partner_bits[cell] & snake:
            raise RuntimeError("Asymmetric witness")
        degree = (neighbors[cell] & snake).bit_count()
        if degree == 1:
            ends.append(cell)
        elif degree != 2:
            raise RuntimeError("A selected cell has degree other than one or two")
    if len(ends) != 2:
        raise RuntimeError("Wrong number of endpoints")

    cell = ends[0]
    unseen = snake ^ (1 << cell)
    while unseen:
        step = neighbors[cell] & unseen
        if step.bit_count() != 1:
            raise RuntimeError("A traversal from one endpoint did not visit every cell")
        unseen ^= step
        cell = step.bit_length() - 1
    if cell != ends[1]:
        raise RuntimeError("Traversal ended at the wrong cell")


def direct_search(side, length, transform):
    size = side * side
    image = []
    neighbors = []
    for cell in range(size):
        y, x = divmod(cell, side)
        tx, ty = transform(x, y)
        image.append(ty * side + tx)
        orthogonal = ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
        neighbors.append(sum(1 << (side * b + a) for a, b in orthogonal
                             if 0 <= a < side and 0 <= b < side))
    partner_bits = [1 << cell for cell in image]
    ordinary = sum(1 << cell for cell, partner in enumerate(image)
                   if cell != partner and not (neighbors[cell] & partner_bits[cell]))
    witnesses = set()

    def enough_reachable(end, available, needed):
        seen = 0
        seen_or_reflected = 0
        frontier = neighbors[end] & available
        while frontier:
            bit = frontier & -frontier
            frontier ^= bit
            cell = bit.bit_length() - 1
            seen |= bit
            seen_or_reflected |= bit | partner_bits[cell]
            if seen_or_reflected.bit_count() >= 2 * needed:
                return True
            frontier |= neighbors[cell] & available & ~seen
        return False

    def grow(tip, available, remaining, occupied):
        if remaining == 0:
            if occupied in witnesses:
                raise RuntimeError("Duplicate witness")
            verify_witness(occupied, length, neighbors, partner_bits)
            witnesses.add(occupied)
            return
        if available.bit_count() < 2 * remaining:
            return

        own_neighbors = neighbors[tip]
        opposite_neighbors = neighbors[image[tip]]
        choices = available & own_neighbors & ~opposite_neighbors
        next_available = available & ~(own_neighbors | opposite_neighbors)
        while choices:
            bit = choices & -choices
            choices ^= bit
            next_cell = bit.bit_length() - 1
            partner_bit = partner_bits[next_cell]
            if remaining >= 6 and remaining % 3 == 0:
                if not enough_reachable(next_cell, next_available, remaining - 1):
                    continue
            grow(next_cell, next_available, remaining - 1, occupied | bit | partner_bit)

    for cell, partner in enumerate(image):
        if length % 2 == 0:
            if cell < partner and neighbors[cell] & partner_bits[cell]:
                center_edge = (1 << cell) | partner_bits[cell]
                grow(cell, ordinary, (length - 2) // 2, center_edge)
        elif cell == partner:
            choices = neighbors[cell] & ordinary
            available = ordinary & ~choices
            while choices:
                bit = choices & -choices
                choices ^= bit
                first = bit.bit_length() - 1
                first_partner = partner_bits[first]
                if first < image[first]:
                    occupied = (1 << cell) | bit | first_partner
                    grow(first, available, (length - 3) // 2, occupied)

    return witnesses


def main():
    figure = sum(1 << (11 * y + x) for y, row in enumerate(ILLUSTRATED_SNAKE)
                 for x, symbol in enumerate(row) if symbol == "X")
    for side, length, expected in [
        (11, 77, (0, 0, 24)),
        (12, 92, (0, 0, 0)),
    ]:
        start = perf_counter()
        edge = side - 1
        axis = direct_search(side, length, lambda x, y: (edge - x, y))
        diagonal = direct_search(side, length, lambda x, y: (y, x))
        half_turn = direct_search(side, length, lambda x, y: (edge - x, edge - y))
        counts = (len(axis), len(diagonal), len(half_turn))
        if counts != expected:
            raise RuntimeError(f"Unexpected fixed counts for n={side}: {counts}")
        if side == 11 and figure not in half_turn:
            raise RuntimeError("The illustrated snake is absent from the verified witnesses")
        print(f"n={side}, length={length}, fixed (one axis, one diagonal, half-turn)"
              f" = {counts} ({perf_counter() - start:.2f} s)", flush=True)
    print("Illustrated 77-cell snake verified.")


if __name__ == "__main__":
    main()
