"""Finite local checks of selector fibres in quadric.md §§3–4."""
from itertools import product
from math import prod


def cube_reading(q):
    root = next(pow(i, (q - 1) // 3, q) for i in range(2, q)
                if pow(i, (q - 1) // 3, q) != 1)
    table = {1: 0, root: 1, root ** 2 % q: 2}
    return {i: table[pow(i, (q - 1) // 3, q)] for i in range(1, q)}


def split_count(q, r, nu, unit, reading):
    # The marked component imposes q^nu a b = q^nu unit mod q^r.
    size, modulus = q ** r, q ** (r - nu)
    count = [0, 0, 0]
    for a in range(size):
        if a % q:
            for b in range(unit * pow(a, -1, modulus) % modulus, size, modulus):
                assert q ** nu * (a * b - unit) % size == 0
                count[(reading[a % q] - reading[b % q]) % 3] += 1
    assert count == [q ** nu * (q - 1) * q ** (r - 1) // 3] * 3
    return count


def inert_count(q, r, nu, unit):
    # Choose an unramified quadratic algebra and count all norm solutions.
    size, modulus = q ** r, q ** (r - nu)
    d = next(i for i in range(2, q) if pow(i, (q - 1) // 2, q) == q - 1)
    count = sum(1 for x in range(size) for y in range(size)
                if (x * x - d * y * y - unit) % modulus == 0)
    assert count == q ** nu * (q + 1) * q ** (r - 1)
    return count


def verify(q, r, nu):
    cube = cube_reading(q)
    coordinates = [(nu, 2), (0, 1), (0, q - 1)]
    split = [split_count(q, r, v, unit, cube) for v, unit in coordinates]
    total = [0, 0, 0]
    for a in product(range(3), repeat=3):
        total[sum(a) % 3] += prod(b[i] for i, b in zip(a, split))
    expected = q ** nu * ((q - 1) * q ** (r - 1)) ** 3 // 3
    assert total == [expected] * 3
    inert = prod(inert_count(q, r, v, unit) for v, unit in coordinates)
    assert inert == q ** nu * ((q + 1) * q ** (r - 1)) ** 3
    print(f"q={q:2d} r={r} nu={nu}   split per reading={expected}   inert={inert}")


if __name__ == "__main__":
    for q, r in [(7, 2), (7, 3), (13, 2), (19, 2), (31, 2)]:
        for nu in range(r):
            verify(q, r, nu)
