"""Exact finite-field checks of evaluation.md (23)-(25), no dependencies."""
from itertools import product
from collections import Counter, defaultdict


def test(p, picard, omega_reverse):
    w = next(i for i in range(2, p) if i**3 % p == 1)
    if omega_reverse:
        w = w**2 % p
    # Work in F_p[R]/(R^3-U), including irreducible cases.
    one = (1, 0, 0)
    def plus(x, y):
        return tuple((a + b) % p for a, b in zip(x, y))
    def scale(q, x):
        return tuple(q * a % p for a in x)
    def mul(x, y):
        a, b, c = x
        d, e, f = y
        return ((a*d + U*(b*f+c*e)) % p,
                (a*e+b*d+U*c*f) % p, (a*f+b*e+c*d) % p)
    def rho(x):
        a, b, c = x
        return a, b*w % p, c*w*w % p
    def nrm(x):
        y = mul(x, mul(rho(x), rho(rho(x))))
        assert y[1:] == (0, 0)
        return y[0]
    def symbol(x):
        return pow(x, (p-1)//3, p)
    roots = defaultdict(list)
    for a in range(1, p):
        roots[a**3 % p].append(a)
    B, C = [v for v in roots if v != 1][:2]
    ct = Counter()
    versions = []
    for b, c in product(roots[B], roots[C] if picard else [0]):
        vals = defaultdict(list)
        for U in range(1, p):
            f = U * (U-B)
            if picard:
                f *= (U-C) * (U-1)**2
            f %= p
            if f not in roots:
                continue
            g = (0, 1, 0)
            for z in ([b, c, 1, 1] if picard else [b]):
                g = mul(g, (-z, 1, 0))
            assert nrm(g) == f
            def evaluate(V):
                A = scale(pow(V, -1, p), g)
                assert nrm(A) == 1
                h = plus(plus(one, mul(rho(A), rho(rho(A)))), rho(rho(A)))
                assert rho(h) == mul(A, h)
                return nrm(h), h
            for V in roots[f]:
                G, h = evaluate(V)
                G1, h1 = evaluate(V*w % p)
                G2, _ = evaluate(V*w*w % p)
                if not G*G1*G2:
                    ct["boundary"] += 1
                    continue
                # The following checks rationality and the precise cube in (24).
                inv_h = scale(pow(G, -1, p), mul(rho(h), rho(rho(h))))
                h2 = mul((0, 1, 0), mul(h1, inv_h))
                assert h2[1:] == (0, 0)
                assert (G1*U - G*h2[0]**3) % p == 0
                assert symbol(G2 * pow(G1, -1, p) * U % p) == 1
                ct["split" if U in roots else "nonsplit"] += 1
                if U in roots:
                    for R in roots[U]:
                        gr = lambda z: (g[0] + z*g[1]+z*z*g[2]) % p
                        assert symbol(G) == symbol(gr(w*R) * pow(gr(R), -1, p))
                # Same first Kummers => difference is lambda-divisible.
                key = tuple(symbol(u % p) for u in
                            ([U,U-1,U-B,U-C] if picard else [U]))
                vals[key].append(((U,V),symbol(G)))
        versions.append(vals)
    ref = versions[0]
    for candidate in versions[1:]:
        for key in ref.keys() & candidate.keys():
            d = dict(ref[key])
            ratios = {s * pow(d[q], -1, p) % p for q, s in candidate[key] if q in d}
            assert len(ratios) <= 1
            ct["independent_ratio_classes"] += bool(ratios)
    return ct


if __name__ == "__main__":
    for picard in [False, True]:
        total = Counter()
        for prime in (13,19,31,37,43,61,73,97,103,127):
            for rev in (False, True):
                total.update(test(prime,picard,rev))
        print("Picard" if picard else "Elliptic", dict(total))
