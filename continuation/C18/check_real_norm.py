"""Split reductions of the resolution in real-norm.md."""
from itertools import product
from math import prod


def projective(n, p):
    for i in reversed(range(n)):
        for tail in product(range(p), repeat=n-1-i):
            yield (0,)*i + (1,) + tail


def normalize(x, p):
    s = next((v for v in x if v % p), 0)
    if s:
        return tuple((v*pow(s, -1, p)) % p for v in x)
    return None


def check(p):
    r = next(x for x in range(2, p) if pow(x, 3, p) == 1)
    cols = [(1, pow(r, -j, p), pow(r, j, p)) for j in range(3)]
    coords = [tuple(int(i == j) for i in range(3)) for j in range(3)]
    base = set(cols+coords)
    def entry(v, i, j):
        return (v[(i+1) % 3]-pow(r, j, p)*v[(i+2) % 3]) % p
    def evaluate(v, direction=None):
        result = []
        for sign in (1, -1):
            values = []
            for c in range(3):
                def factor(y, i):
                    return entry(y, i, (sign*i+c) % 3)
                if direction is None:
                    val = prod(factor(v, i) for i in range(3))
                    rhs = (-pow(r, c, p)*sum(
                        pow(r, sign*i, p)*v[i]*v[(i+2) % 3]**2 for i in range(3))
                        + pow(r, -c, p)*sum(
                        pow(r, -sign*i, p)*v[i]*v[(i+1) % 3]**2 for i in range(3)))
                    assert (val-rhs) % p == 0
                else:
                    val = sum(prod(factor(direction if j == i else v, i)
                                   for i in range(3)) for j in range(3))
                values.append(val % p)
            assert sum(values) % p == 0
            result.extend(values[:2])
        return normalize(result, p)

    points = {(x, y, z, w) for x, y, z, w in projective(4, p)
              if (x*y*(x+y)-z*w*(z+w)) % p == 0}
    assert len(points) == p**2 + 7*p + 1
    for v in projective(3, p):
        y = evaluate(v)
        if v not in base:
            points.remove(y)
            continue
        assert y is None
        i = v.index(1)
        for d in projective(2, p):
            points.remove(evaluate(v, d[:i]+(0,)+d[i:]))
    assert not points
    print(p, p**2+7*p+1, 'points, six exceptional lines, exact bijection')


if __name__ == '__main__':
    for prime in (7, 13, 19, 31, 37):
        check(prime)
