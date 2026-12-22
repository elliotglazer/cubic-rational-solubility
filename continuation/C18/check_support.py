"""Check the affine supports, orbits and restricted functionals in case A."""

from itertools import product

F = range(3)
M = set(product(F, repeat=5))
A = list(product(F, repeat=2))


def add(v, w, scalar=1):
    return tuple((x + scalar * y) % 3 for x, y in zip(v, w))


def act(h, v, s=1):
    a, b = h
    x, d, m, u, q = v
    image = (x + a * m + a * a * u - b * q + s * a * b,
             d + b * u + s * a, m - a * u + s * b, u, q - s * a)
    return tuple(x % 3 for x in image)


def span(vectors):
    result = {(0,) * 5}
    for v in vectors:
        result = {add(a, v, t) for a in result for t in F}
    return result


def linear(u, v):
    x, d, m, p, q = v
    return (d - u * m + (1 + u * u) * q) % 3


def quadratic(u, v):
    x, d, m, p, q = v
    return (x + u + q * m + u * q * q) % 3


supports = {}
all_lines = set()
for u in F:
    support = {v for v in M if v[3] == 0 and not linear(u, v)}
    supports[u] = support
    lines = {act(h, ((-u) % 3, 0, 0, u, 0)) for h in A}
    assert len(support) == 27 and len(lines) == 9
    assert lines == {v for v in M if v[3] == u
                     and not linear(u, v) and not quadratic(u, v)}
    all_lines |= lines
    for v in M:
        if v[3] == u:
            assert span(add(act(h, v), v, -1) for h in A) == support
            assert all(quadratic(u, act(h, v)) == quadratic(u, v) for h in A)
        for h in A:
            a, b = h
            for s in F:
                expected = (b + u * a) * (v[3] - s * u)
                assert (linear(u, act(h, v, s)) - linear(u, v) - expected) % 3 == 0
    print("p_f =", u, "support", len(support), "lines", len(lines))
assert len(all_lines) == 27
assert len(set.intersection(*supports.values())) == 3
for h in A[1:]:
    assert all(act(h, v) != v for v in M)
print("All 243 labels and 9 group elements verified.")

# Classify the invariant hyperplanes in the quotient by each 3-space.
X = (1, 0, 0, 0, 0)
D = (0, 1, 0, 0, 0)
for u in F:
    stable = []
    for r, s in ((1, 0), (0, 1), (1, 1), (1, 2)):
        plane = {v for v in M if (r * v[3] + s * linear(u, v)) % 3 == 0}
        if all(act(h, v, 0) in plane for v in plane for h in A):
            stable.append((r, s))
    assert stable == [(1, 0)]
    for v in M:
        if v[3] != u:
            continue
        l, q = linear(u, v), quadratic(u, v)
        w = add(add(v, X, -q), D, -l)
        assert w in all_lines
        for h in A:
            assert linear(u, act(h, v)) == l
            assert quadratic(u, act(h, v)) == q
            assert add(act(h, v), X) == act(h, add(v, X))
            assert add(act(h, v), D) == act(h, add(v, D))
        for a, b, c in product(F, repeat=3):
            def reading(z):
                return (a + b * z[0] + c * z[1]) % 3
            assert reading(v) == ((1 - q - l) * reading(w)
                                  + q * reading(add(w, X))
                                  + l * reading(add(w, D))) % 3
print("All supports, bottom shifts and affine interpolation identities verified.")
