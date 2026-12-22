"""Finite sanity checks for the C19 proofs. Only the standard library is used."""

from math import comb
from random import Random


def v3(x):
    n = 0
    while x % 3 == 0:
        n += 1
        x //= 3
    return n


def amplification():
    seen = 0
    for d in range(1, 101):
        D = 2 * d - 1
        e = (d + 1) // 2
        t = 1
        while 3 * t <= D:
            t *= 3
        N = t * 3**e
        for j in range(1, D + 1):
            assert v3(comb(N, j)) >= e
            seen += 1
    print("Ramsey multiplicities checked", seen)


def sieve():
    # Check the pointwise band-product minorant, including negative lower sums.
    from itertools import product
    for counts in product(range(12), repeat=3):
        upper, lower = [], []
        for j, n in enumerate(counts):
            h = 2 * (j + 1)
            u = sum((-1)**a * comb(n, a) for a in range(h + 1))
            upper.append(u)
            lower.append(u - comb(n, h + 1))
        val = upper[0] * upper[1] * upper[2]
        for j in range(3):
            val -= (upper[j] - lower[j]) * upper[(j+1) % 3] * upper[(j+2) % 3]
        assert val <= int(not any(counts))
    print("Sieve minorants checked", 12**3)


class Quadratic:
    """Pairs a + b sqrt(D) over Fp. Split algebras are allowed."""
    p = 5
    D = 1
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = a % self.p, b % self.p

    def __add__(self, y):
        if type(y) is int:
            return Quadratic(self.a + y, self.b)
        return Quadratic(self.a + y.a, self.b + y.b)

    __radd__ = __add__

    def __neg__(self):
        return Quadratic(-self.a, -self.b)

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return (-self) + y

    def __mul__(self, y):
        if type(y) is int:
            return Quadratic(self.a*y, self.b*y)
        return Quadratic(self.a*y.a + self.D*self.b*y.b, self.a*y.b + self.b*y.a)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        output, base = Quadratic(1), self
        while exponent:
            if exponent & 1:
                output = output * base
            exponent //= 2
            base = base * base
        return output

    def conjugate(self):
        return Quadratic(self.a, -self.b)

    def is_zero(self):
        return self.a == self.b == 0


def finite_field_test(p, coefficients, P, samples=700):
    Quadratic.p = p
    rng = Random(38813 + p + P[1])
    roots = {u*u % p: u for u in range(1, p)}
    length = len(P)

    def cubic(x):
        return sum(c * xi**3 for c, xi in zip(coefficients, x))

    def polar(x, y):
        return sum(3*c*xi*xi*yi for c, xi, yi in zip(coefficients, x, y))

    def secant(x, y):
        a, b = polar(x, y), polar(y, x)
        return [a*yi - b*xi for xi, yi in zip(x, y)]

    def alternating():
        mat = [[0]*length for _ in P]
        for i in range(length):
            for j in range(i):
                mat[i][j] = rng.randrange(p)
                mat[j][i] = -mat[i][j]
        return mat

    assert cubic(P) % p == 0
    assert any(x % p for x in P)

    def first():
        V = [rng.randrange(p) for _ in P]
        a, b, c = polar(P, V) % p, polar(V, P) % p, cubic(V) % p
        discr = (b*b - 4*a*c) % p
        if not a*c*discr:
            return None
        Quadratic.D = discr
        j = Quadratic(-b, 1) * pow(2*c, -1, p)
        r = [x + j*v for x, v in zip(P, V)]
        assert cubic(r).is_zero()
        grad = [3*k*x*x for k, x in zip(coefficients, r)]
        U0, U1 = alternating(), alternating()
        d = [sum((U0[i][k]+j*U1[i][k])*grad[k] for k in range(length))
             for i in range(length)]
        assert polar(r, d).is_zero()
        e, f = cubic(d), polar(d, r)
        x = [e*xi - f*yi for xi, yi in zip(r, d)]
        assert cubic(x).is_zero()
        vec = secant(x, [t.conjugate() for t in x])
        assert all(u.a == 0 for u in vec)
        # j - h = sqrt(discr)/c. Clear the denominators by c^40.
        z = [v.b * pow(c, 41, p) % p for v in vec]
        assert cubic(z) % p == 0
        return z if any(z) else None

    split, inert = set(), set()
    successes = 0
    for _ in range(samples):
        x, y = first(), first()
        if x is None or y is None:
            continue
        z = [k % p for k in secant(x, y)]
        assert cubic(z) % p == 0
        grad = [3*c*xi*xi % p for c, xi in zip(coefficients, z)]
        if not grad[0]*z[3]:
            continue
        U, V = [-grad[1], grad[0], 0, 0], [-grad[2], 0, grad[0], 0]
        a, c = polar(U, z) % p, polar(V, z) % p
        b = (polar([i+j for i, j in zip(U, V)], z) - a - c) % p
        D = (b*b - 4*a*c) % p
        if not D*a:
            continue
        Quadratic.D = D
        w = [Quadratic(-b, 1)*i + 2*a*j for i, j in zip(U, V)]
        assert polar(z, w).is_zero() and polar(w, z).is_zero()
        t = cubic(w)
        assert (cubic([i+3*j for i, j in zip(z, w)]) - 27*t).is_zero()
        if (t*t.conjugate()).a == 0:
            continue
        successes += 1
        if D in roots:
            a1, a2 = (t.a + t.b*roots[D]) % p, (t.a - t.b*roots[D]) % p
            exponent = (p-1)//3 if p % 3 == 1 else p-1
            r, s = pow(a1, exponent, p), pow(a2, exponent, p)
            split.update([(r, s), (s, r)])
        else:
            unit_char = t**((p*p-1)//3)
            # Canonicalize the nonsplit field by moving the chosen sqrt to a
            # fixed square-root basis, allowing the local orientation swap.
            d0 = next(d for d in range(1, p) if d not in roots)
            m = roots[D*pow(d0, -1, p) % p]
            inert.update([(unit_char.a, unit_char.b*m % p),
                          (unit_char.a, -unit_char.b*m % p)])
    if p in (103, 127) and coefficients == (1, 1, 1, 1):
        # For the small split Fermat reductions, compare against every
        # projective point on the chosen chart. The asymptotic theorem
        # deliberately excludes all primes this small.
        cube_roots = {}
        for u in range(p):
            cube_roots.setdefault(u**3 % p, []).append(u)
        available = set()
        for x in range(1, p):
            for y in range(p):
                for z0 in cube_roots.get((-x**3-y**3-1) % p, []):
                    point = (x, y, z0, 1)
                    u0 = [-y*y, x*x, 0, 0]
                    v0 = [-z0*z0, 0, x*x, 0]
                    aa, cc = polar(u0, point) % p, polar(v0, point) % p
                    bb = (polar([i+j for i, j in zip(u0, v0)], point)-aa-cc) % p
                    DD = (bb*bb-4*aa*cc) % p
                    if not aa*DD or DD not in roots:
                        continue
                    vals = [cubic([(-bb+e*roots[DD])*i+2*aa*j
                                    for i, j in zip(u0, v0)]) % p for e in (1, -1)]
                    if all(vals):
                        c1, c2 = [pow(v, (p-1)//3, p) for v in vals]
                        available.update([(c1, c2), (c2, c1)])
        print("Exhaustive split classes on chart", p, len(available))
        assert split == available
    else:
        assert len(split) == (9 if p % 3 == 1 else 1)
    assert len(inert) == 3
    print("p", p, "P", P, "usable", successes, "split classes", len(split),
          "inert classes", len(inert))


if __name__ == "__main__":
    amplification()
    sieve()
    for prime in (101, 103, 127, 131, 1009, 1033):
        finite_field_test(prime, (1, 1, 1, 1), (1, -1, 0, 0))
        finite_field_test(prime, (1, 1, 1, 1), (1, 6, 8, -9))
        finite_field_test(prime, (1, 2, 3, -6), (1, 1, 1, 1))
