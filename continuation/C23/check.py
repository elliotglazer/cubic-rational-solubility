"""Finite checks of C23 §§5–7. Run using python3 check.py."""
from itertools import product


def rank(matrix):
    rows = [list(row) for row in matrix]
    h = 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(h, len(rows)) if rows[i][j] % 3), None)
        if pivot is None:
            continue
        rows[pivot], rows[h] = rows[h], rows[pivot]
        for i in range(h + 1, len(rows)):
            scale = rows[i][j] * rows[h][j] % 3
            rows[i] = [(a - scale * b) % 3 for a, b in zip(rows[i], rows[h])]
        h += 1
    return h


def eig(matrix, sign):
    n = len(matrix)
    return n - rank([[a - sign * (i == j) for j, a in enumerate(row)]
                     for i, row in enumerate(matrix)])


def small_matrices(n):
    for u in product(range(3), repeat=n*n):
        yield [list(u[i*n:(i+1)*n]) for i in range(n)]


def orthogonal(n):
    for matrix in small_matrices(n):
        if all(sum(a*b for a, b in zip(row, col)) % 3 == (i == j)
               for i, row in enumerate(matrix) for j, col in enumerate(matrix)):
            yield matrix


def local_parity():
    # D is a symplectic plane with multiplier -1. W is ordinary orthogonal.
    cases = nonsemisimple = 0
    for d in small_matrices(2):
        if (d[0][0]*d[1][1] - d[0][1]*d[1][0]) % 3 != 2:
            continue
        for n in [1, 2]:
            for w in orthogonal(n):
                for extension in product(range(3), repeat=2*n):
                    m = [row + list(extension[i*n:(i+1)*n]) for i, row in enumerate(d)]
                    m += [[0, 0] + row for row in w]
                    total = eig(m, -1) - eig(m, 1)
                    for sign in [1, -1]:
                        cost = eig(m, sign) - eig(w, sign)
                        assert 0 <= cost <= eig(d, sign)
                        total += cost
                        if cost < eig(d, sign):
                            nonsemisimple += 1
                    assert total % 2 == n % 2
                    cases += 1
    print("inert Frobenius extensions:", cases, "strict intersections:", nonsemisimple)


def signed_smith():
    cases = 0
    for choices in product(range(6), repeat=6):
        kj = ky = 0
        a = [0, 0]
        b = [0, 0]
        for choice in choices:
            x, exponent = divmod(choice, 3)
            y = x ^ ((exponent + 1) % 2)
            kj += x
            ky += y
            a[x] += (exponent == 0)
            b[y] += (exponent == 2)
        assert kj == ky - a[0] - b[1] + a[1] + b[0]
        cases += 1
    print("signed Smith choices:", cases)


def determinant(x, y):
    return x[0]*y[1] - x[1]*y[0]


def finite_groups():
    plane = list(product(range(3), repeat=2))
    large = list(product(range(9), repeat=2))
    # Case 1. A+ = A- = F3^2, H = 0. R- dimension one, D=0.
    lp = lambda x: (x[0], 0)
    lm = lambda x: (0, -x[1] % 3)
    for x in plane:
        assert lm(lp(x)) == lp(lm(x)) == (0, 0)
        for y in plane:
            assert (determinant(lp(x), y) + determinant(x, lm(y))) % 3 == 0
    assert len(set(map(lp, plane))) == 3 and lm((0, 1)) != (0, 0)
    # Case 2. A+ = (Z/9)^2, A- = H- = F3^2, H+ = 0.
    # Also use lp for f+, lm for g-. R- zero, D=2.
    lp = lambda x: tuple(a % 3 for a in x)
    lm = lambda x: tuple(-3*a % 9 for a in x)
    for x in large:
        assert lm(lp(x)) == lm(x)
        for y in plane:
            assert (3*determinant(lp(x), y) + determinant(x, lm(y))) % 9 == 0
            assert lp(lm(y)) == (0, 0)
    assert len(set(map(lm, plane))) == 9 and lm(lp((1, 0))) != (0, 0)
    print("two boundary countermodels verified")


if __name__ == "__main__":
    signed_smith()
    local_parity()
    finite_groups()
