"""Independent small-field checks for line-prym.md. Standard library only."""

from itertools import combinations, product
from collections import Counter
from math import comb

p = 13
k = list(range(p))
units = k[1:]
log = {pow(2, i, p): i for i in range(p - 1)}
assert len(log) == p - 1
twists = (1, 2, 4)


def qdiv(a, b):
    return a * pow(b % p, -1, p) % p


def log3(a):
    return log[a % p] % 3


def mul(values):
    acc = 1
    for a in values:
        acc = acc * a % p
    return acc


def rank_and_det(matrix):
    m = [list(row) for row in matrix]
    n = len(m)
    r, det = 0, 1
    for j in range(n):
        piv = next((i for i in range(r, n) if m[i][j] % 3), None)
        if piv is None:
            det = 0
            continue
        if piv != r:
            m[r], m[piv] = m[piv], m[r]
            det = -det
        d = m[r][j] % 3
        det *= d
        for i in range(r + 1, n):
            a = m[i][j] * d % 3
            m[i] = [(x - a*y) % 3 for x, y in zip(m[i], m[r])]
        r += 1
    return r, det % 3


def valuation(n):
    assert n > 0
    e = 0
    while n % 3 == 0:
        e += 1
        n //= 3
    return e


def gen_evals(bases, d):
    # For monic f of degree d, output the vector of (-1)^d f(b).
    if d == 0:
        yield (1,) * len(bases)
    else:
        for old in gen_evals(bases, d - 1):
            partial = tuple(-b*x % p for b, x in zip(bases, old))
            for c in k:
                yield tuple((a+c) % p for a in partial)


def euler_coeffs(a, c, b):
    # Count monics weighted by chi_2(u) chi_3(h(u)). Each unit contributes
    # one of ±1, ±zeta, ±zeta^2, tabulated as [1,zeta,zeta^2].
    n = len(a)
    bases = [0] + [x*x % p for x in a]
    coeffs = [[1, 0, 0]]
    for d in range(1, n + 1):
        vals = [0, 0, 0]
        for v in gen_evals(bases, d):
            if 0 in v:
                continue
            e = log[v[0]]
            exponent = (d*log[c] - b*e + sum(log[x] for x in v[1:])) % 3
            vals[exponent] += 1 if e % 2 == 0 else -1
        coeffs.append(vals)
    return coeffs


def characteristic(m):
    # Coefficients of det(X I + m) by principal minors.
    n = len(m)
    coeffs = [0] * (n+1)
    for j in range(n+1):
        for idx in combinations(range(n), j):
            sub = [[m[row][col] for col in idx] for row in idx]
            coeffs[n-j] += rank_and_det(sub)[1]
    return [x % 3 for x in coeffs]


def scaled_euler(coeffs, t):
    # Coefficients of (1+lambda X)^n L(1/(1+lambda X)) / lambda^n
    # reduced modulo lambda = zeta^2-zeta.
    n = len(coeffs) - 1
    out = []
    for j in range(n+1):
        vals = [0, 0, 0]
        for d, row in enumerate(coeffs):
            for k0, z in enumerate(row):
                vals[(k0 - d*log[t]) % 3] += comb(n-d, j) * z
        a, b0 = vals[0] - vals[2], vals[1] - vals[2]
        for _ in range(n-j):
            x0, y0 = a - 2*b0, 2*a - b0
            assert x0 % 3 == y0 % 3 == 0
            a, b0 = x0 // 3, y0 // 3
        out.append((a + b0) % 3)
    return out


def evaluate(coeffs, t):
    vals = [0, 0, 0]
    for d, row in enumerate(coeffs):
        for j, z in enumerate(row):
            vals[(j - d*log[t]) % 3] += z
    # Write L_t(1) = A + B zeta. Its norm is the order of the negative factor.
    a, b = vals[0] - vals[2], vals[1] - vals[2]
    count = a*a - a*b + b*b
    for _ in coeffs[1:]:
        # Divide by zeta^2 - zeta.
        x, y = a - 2*b, 2*a - b
        assert x % 3 == y % 3 == 0
        a, b = x//3, y//3
    return count, (a+b) % 3


def matrix(a, c, b, t):
    def entry(x, y):
        if x == y:
            denominator = 4*c*x**(2-2*b)*mul(x*x-z*z for z in a if z != x)
            return log3(qdiv(t, denominator))
        return log3(qdiv(y-x, y+x))
    m = [[entry(x, y) for y in a] for x in a]
    assert m == [list(x) for x in zip(*m)]
    return m


def elliptic_check():
    # E: y^2=a(t x^3-c), branch V^2=-ac. Test the complete formula on E(F_p).
    tests = 0
    for a, v, t in product(units, units, twists):
        c = -qdiv(v*v, a) % p
        alpha = a*t % p

        def plus(P, Q):
            if P is None:
                return Q
            if Q is None:
                return P
            x, y = P
            u, w = Q
            if x == u and (y+w) % p == 0:
                return None
            slope = qdiv(3*alpha*x*x, 2*y) if x == u else qdiv(y-w, x-u)
            z = (qdiv(slope*slope, alpha)-x-u) % p
            return z, (slope*(x-z)-y) % p

        def reading(P):
            if P is None:
                return 0
            x, y = P
            if x == 0:
                d = log3(qdiv(-t, 4*c))
                return d if y == v else -d % 3
            return log3(qdiv(y-v, y+v))

        pts = [None] + [(x, y) for x, y in product(k, k)
                        if (y*y - alpha*x**3 + a*c) % p == 0]
        root = pow(2, (p-1)//3, p)
        image = {None} | {plus((x*root % p, y), (x, -y % p)) for x, y in pts[1:]}
        assert image == {P for P in pts if reading(P) == 0}
        for P, Q in product(pts, pts):
            assert (reading(plus(P, Q)) - reading(P) - reading(Q)) % 3 == 0
            tests += 1
    return tests


def main():
    ratios, ranks = Counter(), Counter()
    # b=1 if the origin is an uncancelled pole. c controls the leading term
    # so that the corresponding pencil can have split Eckardt pairs as well.
    for n, b, c in [(5, 1, p-1), (4, 1, 1), (4, 0, p-1), (3, 0, 1)]:
        for a in combinations(range(1, (p+1)//2), n):
            coeffs = euler_coeffs(a, c, b)
            for t in twists:
                m = matrix(a, c, b, t)
                rank, det = rank_and_det(m)
                assert characteristic(m) == scaled_euler(coeffs, t)
                order, leading = evaluate(coeffs, t)
                assert valuation(order) >= 2*n - rank
                assert (valuation(order) == n) == (rank == n)
                assert (leading == 0) == (det == 0)
                if det:
                    ratios[(n, det*leading % 3)] += 1
                ranks[(n, rank)] += 1
    print(f"{sum(ranks.values())} main blocks, ranks {dict(sorted(ranks.items()))}")
    print(f"nonzero determinant ratios {dict(sorted(ratios.items()))}")
    print(f"{elliptic_check()} vertical elliptic additions")


if __name__ == "__main__":
    main()
