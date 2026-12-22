"""Checks in split reductions for the six spaces of linear-charts.md."""
from itertools import product
from math import prod


def rank(rows, p):
    basis = {}
    for vector in rows:
        vector = [a % p for a in vector]
        for j in range(len(vector)):
            a = vector[j]
            if a:
                if j not in basis:
                    basis[j] = [(t * pow(a, -1, p)) % p for t in vector]
                    break
                vector = [(t - a*s) % p for t, s in zip(vector, basis[j])]
    return len(basis)


def transpose(matrix):
    return list(zip(*matrix))


def sums(x, p):
    return tuple(sum(prod(x[i][(j+e*i) % 3] for i in range(3))
                     for j in range(3)) % p for e in (1, -1))


def check(p):
    r = next(n for n in range(2, p) if pow(n, 3, p) == 1)
    triples = [(1, a, c) for a, c in product(range(1, p), repeat=2)
               if (1+a+c) % p == 0 and (a+c+a*c) % p == 0]
    solutions = [(a, c) for a, c in product(triples, repeat=2)
                 if rank([(1, 1, 1), a, c], p) == 3]
    assert len(solutions) == 2
    for a, c in solutions:
        for x, y, z in product(range(p), repeat=3):
            matrix = [[a[j]*z-c[j]*y for j in range(3)],
                      [c[j]*x-z for j in range(3)],
                      [y-a[j]*x for j in range(3)]]
            assert sums(matrix, p) == (0, 0)

    def form(e, m, v):
        return [[pow(r, m*i*j+e*j, p) *
                 (v[(i+1) % 3]-pow(r, e*j, p)*v[(i+2) % 3]) % p
                 for j in range(3)] for i in range(3)]
    for e in (1, -1):
        types = set()
        for m in range(3):
            matrices = [form(e, m, v) for v in ((1,0,0), (0,1,0), (0,0,1))]
            right = 3-rank([row for mat in matrices for row in mat], p)
            left = 3-rank([row for mat in matrices for row in transpose(mat)], p)
            types.add((right, left))
            assert rank([[u for row in mat for u in row] for mat in matrices], p) == 3
            for v in product(range(p), repeat=3):
                assert sums(form(e, m, v), p) == (0, 0)
        assert types == {(1,0), (0,1), (0,0)}
    for m in (0,1,2):
        for j in range(3):
            for e in (1,-1):
                phase = sum(m*i*(e*i+j) for i in range(3))
                assert (phase+m*e) % 3 == 0
    print(p, 'two orientations, three matrix types each, all cubic equations passed')


if __name__ == '__main__':
    for prime in (7, 13, 19, 31):
        check(prime)
