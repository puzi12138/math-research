"""Check the half-turn construction, its joins and its residue formula."""


def neighbours(cell):
    i, j = cell
    return {(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)}


def verify(n):
    last_row, last_col = n - 2, n - 1
    p = (n - 2) // 3

    def turn(cell):
        i, j = cell
        return last_row - i, last_col - j

    cells = {
        (i, j)
        for i in range(n - 1)
        for j in range(n)
        if -3 * p <= j - i <= 3 * p + 1 and (j - i) % 3 != 2
    }
    removed = set()
    joins = {}
    for k in range(p):
        d = 3 * k
        if k % 2 == 0:
            trim = {(0, d), (0, d + 1), (1, d + 1)}
            bridge = (0, d + 2)
            ends = {(1, d + 2), (0, d + 3)}
        else:
            a = last_col - d
            trim = {(a, last_col), (a - 1, last_col), (a - 1, last_col - 1)}
            bridge = (a - 2, last_col)
            ends = {(a - 2, last_col - 1), (a - 3, last_col)}
        reflected_trim = {turn(v) for v in trim}
        assert len(trim | reflected_trim) == 6
        assert not removed & (trim | reflected_trim)
        assert bridge not in joins and turn(bridge) not in joins
        removed.update(trim | reflected_trim)
        joins[bridge] = ends
        joins[turn(bridge)] = {turn(v) for v in ends}

    assert removed <= cells and not joins.keys() & cells
    cells.difference_update(removed)
    cells.update(joins)
    assert {turn(v) for v in cells} == cells
    assert all(neighbours(v) & cells == ends for v, ends in joins.items())

    endpoints = []
    for v in cells:
        degree = len(neighbours(v) & cells)
        assert 1 <= degree <= 2
        if degree == 1:
            endpoints.append(v)
    assert len(endpoints) == 2 and turn(endpoints[0]) == endpoints[1]
    reached = {endpoints[0]}
    todo = [endpoints[0]]
    while todo:
        fresh = (neighbours(todo.pop()) & cells) - reached
        reached.update(fresh)
        todo.extend(fresh)
    assert reached == cells

    length = len(cells)
    assert length == 2 * (n - 1) + 2 * p * (2 * n - 6 - 3 * p)
    assert length % 2 == 0
    assert 3 * length == 2 * n * n - 6 * n + 10 + 2 * (n % 3 == 0)
    return length


if __name__ == "__main__":
    samples = {n: verify(n) for n in range(6, 121)}
    assert [samples[n] for n in range(18, 21)] == [184, 206, 230]
    print("115 sizes checked, 6 through 120; lengths at 18, 19, 20: 184, 206, 230")
