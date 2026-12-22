"""Exact cochain checks for pure-spin.md, using two independent sources."""
from random import Random


ZERO = (0,) * 9
INDICES = tuple((u, v) for u in range(3) for v in range(3))


def shift(source, r, d):
    return tuple(source[3 * ((u - r) % 3) + (v - d) % 3] for u, v in INDICES)


def plus(left, right):
    return tuple((i + j) % 3 for i, j in zip(left, right))


def negate(source):
    return tuple(-i % 3 for i in source)


def compose(g, h):
    r, d, source_s, source_t = g
    a, b, next_s, next_t = h
    return ((r + a) % 3, (d + b) % 3,
            plus(source_s, shift(next_s, r, d)),
            plus(source_t, shift(next_t, r, d)))


def inverse(g):
    r, d, source_s, source_t = g
    return (-r % 3, -d % 3,
            shift(negate(source_s), -r, -d),
            shift(negate(source_t), -r, -d))


def commutator(g, h):
    return compose(compose(g, h), inverse(compose(h, g)))


def data(g):
    r, d, source_s, source_t = g
    s = sum(source_s)
    t = sum(source_t)
    u = s * r - sum(i * a for (i, j), a in zip(INDICES, source_s))
    v = t * r - sum(i * a for (i, j), a in zip(INDICES, source_t))
    w = sum(j * a for (i, j), a in zip(INDICES, source_t))
    q = sum(i * j * a for (i, j), a in zip(INDICES, source_t)) - w * r
    return tuple(a % 3 for a in (r, d, s, t, u, v, w, q))


def primitive(g, h):
    r, d, s, t, u, v, w, q = g
    a, b, c, e, i, j, l, m = h
    return (w * i + d * s * j + w * s * a - s * m) % 3


def cross(g, h):
    r, d, s, t, u, v, w, q = g
    a, b, c, e, i, j, l, m = h
    return (-s * j - t * i - s * t * a) % 3


def check(g, h, k):
    gh, hk = compose(g, h), compose(h, k)
    assert compose(gh, k) == compose(g, hk)
    assert compose(g, inverse(g)) == (0, 0, ZERO, ZERO)
    G, H, K, GH, HK = map(data, (g, h, k, gh, hk))
    r, d, s, t, u, v, w, q = G
    a, b, c, e, i, j, l, m = H
    diff = tuple((x + y - z) % 3 for x, y, z in zip(G, H, GH))
    assert diff == (0, 0, 0, 0, -s*a % 3, -t*a % 3, -d*e % 3,
                    (d*j + w*a) % 3)
    assert (primitive(H, K) - primitive(GH, K) + primitive(G, HK)
            - primitive(G, H) - d * cross(H, K)) % 3 == 0
    assert (cross(H, K) - cross(GH, K) + cross(G, HK) - cross(G, H)) % 3 == 0


def main():
    rng = Random(12222026)

    def draw():
        return (rng.randrange(3), rng.randrange(3),
                tuple(rng.randrange(3) for _ in INDICES),
                tuple(rng.randrange(3) for _ in INDICES))

    for _ in range(10000):
        check(draw(), draw(), draw())
    g = (1, 0, ZERO, ZERO)
    h = (0, 1, ZERO, ZERO)
    for j in range(9):
        x = (0, 0, ZERO, tuple(int(i == j) for i in range(9)))
        first = commutator(h, x)
        assert data(first)[4:7] == (0, 0, 1)
        assert data(commutator(g, first)) == (0,) * 7 + (1,)
    print("Passed 10000 exact differential checks and all 9 inertia labels.")


if __name__ == "__main__":
    main()
