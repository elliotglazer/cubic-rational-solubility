"""Finite checks for two-points.md. No external packages."""

from collections import Counter
from itertools import product
from math import gcd


def factors(n):
    n = abs(n)
    assert n
    p = 2
    answer = Counter()
    while p * p <= n:
        while n % p == 0:
            answer[p] += 1
            n //= p
        p += 1
    if n > 1:
        answer[n] += 1
    return answer


def poly_mul(x, y):
    answer = [0] * (len(x) + len(y) - 1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            answer[i + j] += a * b
    return answer


def cube(x):
    return poly_mul(x, poly_mul(x, x))


def value(x, t):
    return sum(a * t**i for i, a in enumerate(x))


# The specialization d=2, r=1/2 of the conic in two-points.md.
six = set()
for t in range(-10, 11):
    D = t * t + t + 1
    a, b = 4 * D - 2, 4 - 3 * D
    A, B = 2 * (D - t), D + 4 * t
    F = a**3 + 2 * b**3
    assert F == A**3 + 2 * B**3
    assert 2 * a + b == 2 * A + B == 5 * D
    for p, n in factors(F).items():
        if p in (2, 3, 5) or n % 3 == 0:
            continue
        x, y = -a * pow(b, -1, p) % p, -A * pow(B, -1, p) % p
        assert x != y and pow(x, 3, p) == pow(y, 3, p) == 2
        assert p % 3 == 1
        six.add(p)
print("Conic. Off-diagonal primes tested:", sorted(six))


# Elements of the cubic ring represented on 1,theta,theta^2 with theta^3=2.
def mul(x, y):
    a, b, c, d, e = poly_mul(x, y)
    return a + 2 * d, b + 2 * e, c


def norm(x):
    a, b, c = x
    return a**3 + 2 * b**3 + 4 * c**3 - 6 * a * b * c


def scale(n, x):
    return tuple(n * a for a in x)


# q*=(theta^2+3theta+3)/(theta^2+3)=(13+27theta+6theta^2)/31.
q = (13, 27, 6)
assert mul(q, (3, 0, 1)) == scale(31, (3, 3, 1))
assert norm(q) == 31**3
B, C = [9, 13, 12, 18], [2, 27, 13, 4]
F0 = [x - 2 * y for x, y in zip(cube(B), cube(C))]
assert gcd(*F0) == 31
G = [x // 31 for x in F0]
assert G == [23, 81, -51, -1061, -1254, -636, 190, 444, 336, 184]
nine = set()
for t in range(-15, 16):
    u = (1, t, 0)
    Q = mul(q, mul(u, mul(u, u)))
    assert Q[1:] == (3 * value(B, t), 3 * value(C, t))
    w = 0, -3 * Q[1], 3 * Q[2]
    W = mul(w, Q)
    assert W[0] == 0 and norm(W) == norm(w) * (31 * norm(u)) ** 3
    assert norm(w) == -2 * 9**3 * 31 * value(G, t)
    for p, n in factors(value(G, t)).items():
        if p in (2, 3, 31) or n % 3 == 0:
            continue
        assert pow(p, 10, 31) == 1
        if p % 3 == 1:
            assert pow(2, (p - 1) // 3, p) == 1
        nine.add(p)
print("Degree nine. Distinct tested primes:", len(nine))
print("Primitive polynomial in increasing degree:", G)

# Kernel and image over fully split local residue fields.
for p in (7, 13, 19, 31):
    classes = set()
    image = Counter()
    for a, b in product(range(1, p), repeat=2):
        m = pow(a * b, -1, p)
        image[(m, m * a**3 % p, m * b**3 % p)] += 1
        c = pow(a * b, -1, p)
        if pow(b * pow(c, -1, p), (p - 1) // 3, p) == 1:
            classes.add((a, b, c))
    assert set(image.values()) == {3}
    assert set(image) == classes
print("All four split finite-field kernels have size three and the predicted image.")
