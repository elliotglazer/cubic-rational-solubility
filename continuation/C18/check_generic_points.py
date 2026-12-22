"""Finite fibre counts for the ordered-division inverse in generic-points.md."""
from itertools import product
from math import prod
from collections import defaultdict


def check(p):
    z = next(i for i in range(2, p) if pow(i, 3, p) == 1)
    lam = (z*z-z) % p
    def div(a, b):
        return a * pow(b, -1, p) % p
    def neg(point):
        return None if point is None else (point[0], -point[1] % p)
    def add(a, b):
        if a is None:
            return b
        if b is None:
            return a
        if a == neg(b):
            return None
        x, y = a
        m = div(3*x*x, 2*y) if a == b else div(b[1]-y, b[0]-x)
        u = (m*m-x-b[0]) % p
        return (u, (m*(x-u)-y) % p)
    def cm(a, j):
        return None if a is None else (pow(z,j,p)*a[0] % p, a[1])

    T = (0,1)
    E = [None] + [(x, y) for x, y in product(range(p), repeat=2)
                  if (y*y-x**3-1) % p == 0]
    triples, preimages = {}, defaultdict(list)
    for Q in E:
        preimages[add(cm(Q,2),neg(cm(Q,1)))].append(Q)
        if Q in (None,T,neg(T)):
            continue
        w = tuple(div(2, X[0]) for X in (Q, add(Q,T), add(Q,neg(T))))
        assert sum(w) % p == 0 and (prod(w)+2) % p == 0
        if len(set(w)) == 3:
            triples[Q] = w
    assert len(set(triples.values())) == len(triples)
    assert all(len(lifts) == 3 for lifts in preimages.values())
    phi = defaultdict(list)
    for x, y in product(range(1,p), repeat=2):
        u = (1, x, y)
        phi[tuple(div(a**3, x*y) for a in u)].append(u)

    pairs = soluble = 0
    for (Q, w), (Q1, w1) in product(triples.items(), repeat=2):
        q = tuple(div(a,b) for a,b in zip(w1,w))
        if len(set(q)) != 3:
            continue
        pairs += 1
        P = add(Q1,neg(Q))
        assert len(preimages[P]) == len(phi[q])
        base = tuple(lam*(q[(i+1)%3]-q[(i+2)%3]) % p for i in range(3))
        c = div(w[0], base[0])
        assert tuple(c*b % p for b in base) == w
        if phi[q]:
            soluble += 1
        for u in phi[q]:
            s = div(prod(u), c)
            poly = tuple(lam*(u[(i+1)%3]**3-u[(i+2)%3]**3) % p for i in range(3))
            assert tuple(s*a % p for a in w) == poly
            assert (prod(poly)+2*s**3) % p == 0
    print(p, len(E), 'elliptic points,', pairs, 'regular pairs,', soluble, 'liftable')
    assert 0 < soluble < pairs


if __name__ == '__main__':
    for prime in (31, 37, 43, 67, 73):
        check(prime)
