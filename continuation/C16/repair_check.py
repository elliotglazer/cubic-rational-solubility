"""Exact elementary tests for C16's revised movement and terminal comparison.

The pivot calculation quotients by retained s,theta and works inside V.
Only the intersection M with V matters there. Transitivity of GL(V)
allows the coordinate subspace of each dimension. No arithmetic inputs
or local Galois identifications are tested by these finite checks.
"""
from itertools import product, combinations

F = range(3)


def rref_subspaces(n, k):
    """Enumerate all k-planes over F_3 as frozensets of vectors."""
    for pivots in combinations(range(n), k):
        free = [(i, j) for i, p in enumerate(pivots)
                for j in range(p + 1, n) if j not in pivots]
        for values in product(F, repeat=len(free)):
            basis = [[int(j == p) for j in range(n)] for p in pivots]
            for (i, j), value in zip(free, values):
                basis[i][j] = value
            yield frozenset(tuple(sum(row[j] * a for row, a in zip(basis, vec)) % 3
                                  for j in range(n)) for vec in product(F, repeat=k))


def pivot_test(n, k, m):
    """Reverse graph of every permissible hyperplane replacement."""
    subspaces = list(rref_subspaces(n, k))
    M = frozenset(x for x in product(F, repeat=n) if not any(x[m:]))
    targets = [H for H in subspaces if len(H & M) == 3 ** (k + m - n)]
    predecessors = {H: set() for H in subspaces}
    for H in subspaces:
        pivot_space = H & M
        for H2 in subspaces:
            if len(H & H2) == 3 ** (k - 1) and not pivot_space <= H2:
                predecessors[H2].add(H)
    num = 0
    for target in targets:
        reached = {target}
        for depth in range(2 * k):
            for H in list(reached):
                reached |= predecessors[H]
            if len(reached) == len(subspaces):
                break
        assert len(reached) == len(subspaces)
        num += len(reached)
    return num


def dual_action(d, theta, z, p, q, r):
    """Dual of the tensor from wild:tensor in order r,u,y,z'."""
    return ((z - d * p - theta * q + d * theta * r) % 3,
            (p - theta * r) % 3, (q - d * r) % 3, r)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y)) % 3


def verify():
    moves = 0
    for n in (2, 3, 4):
        for k in range(1, n):
            for m in range(n - k + 1, n + 1):
                moves += pivot_test(n, k, m)
    print("Permitted initial/target pairs reached in at most 2k pivots:", moves)
    for p, q, d, theta in product(F, repeat=4):
        result = dual_action(d, theta, 0, p, q, 0)
        assert result == ((-d * p - theta * q) % 3, p, q, 0)
    print("Dual inertia commutator calculations:", 3 ** 4)

    for v, q, u, a, p in product(F, repeat=5):
        row = (v + a, a - q, u - p, p, q + a)
        assert (row[0] - row[1]) % 3 == (v + q) % 3
        assert (row[1] + row[4] - 2 * a) % 3 == 0
        for s, theta, k in product(F, repeat=3):
            first = (s, s - theta, -k, -k, s + theta)
            assert dot(first, row) == (s * v - theta * q - k * u) % 3
    print("Projected-test local contraction calculations:", 3 ** 8)
    for a, p, r in product(F, repeat=3):
        # Coefficients of one odd character in the tau',d plane.
        # At r=0 the a component is constrained to both distinct lines.
        if r == 0 and a == -p % 3 and a == p:
            assert a == 0


if __name__ == "__main__":
    verify()
