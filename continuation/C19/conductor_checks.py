"""Exact Fermat-surface sanity checks for conductor.md and sextic-rank.md."""

from fractions import Fraction
from itertools import permutations, product
from math import gcd
from random import Random


def det(matrix):
    n = len(matrix)
    out = 0
    for perm in permutations(range(n)):
        sign = (-1)**sum(perm[i] > perm[j] for i in range(n) for j in range(i+1, n))
        term = sign
        for row, col in enumerate(perm):
            term *= matrix[row][col]
        out += term
    return out


def F(x):
    return sum(y**3 for y in x)


def polar(x, y):
    return 3*sum(a*a*b for a, b in zip(x, y))


def lin(a, x, b, y):
    return [a*u + b*v for u, v in zip(x, y)]


def tangent(q, d):
    assert polar(q, d) == 0
    out = lin(F(d), q, -polar(d, q), d)
    assert F(out) == 0
    return out


def frame(q):
    return [-q[1]**2, q[0]**2, 0, 0], [-q[2]**2, 0, q[0]**2, 0]


def fermat_h(q):
    a, b, c, d = q
    return 324*a*b*c*d


def nine(q):
    a, b, c, d = q
    return (a**3+b**3)*(a**3+c**3)*(a**3+d**3)


def check_frame(q, u, v):
    assert polar(q, u) == polar(q, v) == 0
    a, c = polar(u, q), polar(v, q)
    b = polar(lin(1, u, 1, v), q)-a-c
    d = Fraction(det([q, u, v, [1, 0, 0, 0]]), 3*q[0]**2)
    assert d and b*b-4*a*c == d**2*fermat_h(q)
    f, g, h, i = F(u), polar(u, v), polar(v, u), F(v)
    res = det([[a,b,c,0,0],[0,a,b,c,0],[0,0,a,b,c],[f,g,h,i,0],[0,f,g,h,i]])
    assert res
    # Compute F((-b+sqrt(D))u+2av) in Z[sqrt(D)].
    disc = b*b-4*a*c
    alpha = lin(-b, u, 2*a, v)
    ra = F(alpha)+disc*polar(u, alpha)
    rb = polar(alpha, u)+disc*F(u)
    assert ra*ra - disc*rb*rb == (4*a)**3*res
    return Fraction(res, 1)/(d**6*nine(q))


def check_intrinsic():
    rng = Random(311)
    q = [1, 6, 8, -9]
    assert F(q) == 0
    ratios = set()
    used = 0
    for i in range(35):
        e1, e2 = frame(q)
        p = tangent(q, lin(i, e1, 1, e2))
        if not fermat_h(p)*nine(p):
            continue
        U, V = frame(p)
        ratios.add(check_frame(p, U, V))
        for _ in range(3):
            a, b, c, d = (rng.randrange(-5, 6) for _ in range(4))
            if a*d == b*c:
                continue
            u = lin(1, lin(a, U, b, V), rng.randrange(-5, 6), p)
            v = lin(1, lin(c, U, d, V), rng.randrange(-5, 6), p)
            ratios.add(check_frame(p, u, v))
            used += 1
    assert len(ratios) == 1 and used > 50
    print("Exact transformed frames", used, "normalization", ratios.pop())


def values(a, b):
    q = [1, 6, 8, -9]
    e1, e2 = frame(q)
    out = tangent(q, lin(a, e1, b, e2))
    return fermat_h(out), nine(out)


def primes(low, high):
    return [p for p in range(low, high)
            if not any(p % n == 0 for n in range(2, int(p**.5)+1))]


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def interpolate(values_at_ints, p):
    work = [n % p for n in values_at_ints]
    ans = [0]*len(work)
    term = [1]
    for j in range(len(work)):
        for i, a in enumerate(term):
            ans[i] = (ans[i]+work[0]*a) % p
        work = [(v-u) % p for u, v in zip(work, work[1:])]
        d = pow(j+1, -1, p)
        term = [(a-j*b)*d % p for a, b in zip([0]+term, term+[0])]
    return trim(ans)


def has_no_repeated_roots(poly, p):
    a = poly[:]
    b = trim([k*c % p for k, c in enumerate(a)][1:])
    while b:
        while len(a) >= len(b):
            m = a[-1]*pow(b[-1], -1, p) % p
            shift = len(a)-len(b)
            for j, x in enumerate(b):
                a[j+shift] = (a[j+shift]-m*x) % p
            trim(a)
        a, b = b, a
    return len(a) == 1


def reduce_basis(u, v):
    def norm2(x):
        return x[0]**2+x[1]**2
    while True:
        if norm2(u) > norm2(v):
            u, v = v, u
        k = round(Fraction(sum(a*b for a, b in zip(u, v)), norm2(u)))
        if k == 0:
            return u, v
        v = lin(1, v, -k, u)


def check_lattices():
    eligible = []
    samples = [a*b for a, b in (values(x, 1) for x in range(40))]
    for p in primes(1000, 1250):
        if p % 3 != 1:
            continue
        poly = interpolate(samples, p)
        if len(poly) != 40 or not has_no_repeated_roots(poly, p):
            continue
        data = [values(x, 1) for x in range(p)]
        hroots = [i for i, (h, r) in enumerate(data) if h % p == 0]
        rroots = [i for i, (h, r) in enumerate(data) if r % p == 0]
        assert len(rroots) == 27
        if 0 < len(hroots) < 12:
            eligible.append((p, hroots[0], rroots[0]))
    assert len(eligible) >= 3
    count = 0
    for (p, _, rp), (q, hq, _) in permutations(eligible, 2):
        t = rp + p*((hq-rp)*pow(p, -1, q) % q)
        u, v = reduce_basis([p*q, 0], [t, 1])
        assert abs(det([u, v])) == p*q
        for a, b in product(range(1, 5), repeat=2):
            x, y = lin(a, u, b, v)
            assert (x-rp*y) % p == (x-hq*y) % q == 0
            if gcd(y, p*q) != 1:
                continue
            h, r = values(x, y)
            assert r % p == h % q == 0 and h % p and r % q
            if r % (p*p) and h % (q*q):
                assert pow(h, (p-1)//2, p) == 1
                count += 1
    assert count >= 30
    print("Squarefree degree-39 primes with irrational branch roots", len(eligible))
    print("Private-prime lattice values checked", count)


if __name__ == "__main__":
    check_intrinsic()
    check_lattices()
