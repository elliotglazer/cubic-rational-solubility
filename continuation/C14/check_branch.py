"""Finite checks of C14/branch-field.md. No arithmetic existence inferred."""
import random
from check import dot, linear, rank, rref, null


def solve(rows, rhs, n):
    pivots = rref([v + [r] for v, r in zip(rows, rhs)])
    assert n not in pivots
    x = [0] * n
    for i, row in pivots.items():
        x[i] = row[n]
    assert all(dot(x, v) == r % 3 for v, r in zip(rows, rhs))
    return x


def combine(coeff, rows):
    return [sum(a * b for a, b in zip(coeff, column)) % 3 for column in zip(*rows)]


def neg(row):
    return [(-x) % 3 for x in row]


def graph(copies, independent, sign, seed):
    slopes = [0, 1, 2]
    sites = (['C'] * len(slopes) + ['Z1', 'Z2']) * copies
    p = len(sites)
    extras = p - 4
    sites += ['H'] * extras + ['F'] * (p + 7)
    n = 2 * len(sites)
    zero = [0] * n

    def coord(i, u, m, dual=False):
        row = zero.copy()
        row[2*i:2*i+2] = [m % 3, -u % 3] if dual else [u % 3, m % 3]
        return row

    alpha, beta, tau, sigma, y, b, cf, cg = [zero.copy() for _ in range(8)]
    D, E, G, L = [], [], [], []
    P, fresh, artin, xf = [], [], [], []
    for i, kind in enumerate(sites):
        def U(u, m):
            return coord(i, u, m)
        def O(u, m):
            return coord(i, u, m, True)
        if kind == 'C':
            r = slopes[i % 5]
            B = -r if independent else 0
            alpha = linear(alpha, U(0, 1))
            beta = linear(beta, U(0, r))
            tau = linear(tau, O(0, 1))
            sigma = linear(sigma, O(0, 1))
            y = linear(y, O(0, r - B))
            b = linear(b, O(0, B))
            cf = linear(cf, O(0, -r))
            G.append(O(0, 1))
            D.append(U(0, 1))
            L += [O(0, -1) + U(0, 1) + zero, zero + zero + U(0, 1)]
            P.append(O(1, 0) + U(1, 0) + zero)
        elif kind in ('Z1', 'Z2'):
            beta = linear(beta, U(1, 0))
            if kind == 'Z1':
                y = linear(y, O(-1, 0))
            cf = linear(cf, O(-1, 0))
            cg = linear(cg, O(-sign, 0))
            D.append(U(1, 0))
            G.append(O(1, 0))
            L += [O(-1, 0) + U(1, 0) + zero, O(-sign, 0) + zero + U(1, 0)]
            P.append(O(0, 1) + U(0, 1) + U(0, sign))
        else:
            tau = linear(tau, O(0, 1))
            e = O(int(kind == 'F'), 1)
            sigma = linear(sigma, e)
            if kind == 'F':
                if independent and len(fresh) % 2:
                    b = linear(b, O(1, 0))
                fresh.append(i)
                xf.append(O(0, 1))
            else:
                artin.append(i)
            E.append(e)
            G.append(e)
            D.append(U(0, 1))
            L += [e + zero + zero, zero + U(0, 1) + zero,
                  zero + zero + U(0, 1)]
    L += P
    annih = [tau, sigma, y] + ([b] if independent else [])
    assert rank(annih) == len(annih)
    assert all(dot(v, g) == 0 for v in [alpha, beta] for g in G + annih)
    assert rank(E + [sigma, y, cf, cg]) == len(E) + 4
    readings = [zero + tau + zero, zero + y + zero,
                zero + zero + tau, zero + zero + y]
    P0 = [combine(coeff, P)[:n] for coeff in
          null([[dot(u, v) for v in P] for u in readings], p)]
    assert len(P0) == p - 3
    k = next(i for i, v in enumerate(P0) if dot(beta, v))
    P0[0], P0[k] = P0[k], P0[0]
    tests = []
    for a in range(p - 2):
        rows = annih + xf[:p-2]
        rhs = [0] * len(annih) + [int(i == a) for i in range(p-2)]
        for j, i in enumerate(artin):
            rows += [coord(i, 1, 0), coord(i, 0, 1)]
            rhs += [0, int(a == 2 + j)]
        if a < 2:
            rows += E + [cf, cg]
            rhs += [0] * len(E) + [int(a == 0), int(a == 1)]
        else:
            rows += G + P0
            rhs += [0] * len(G) + [int(i == a - 1) for i in range(len(P0))]
        tests.append(solve(rows, rhs, n))
    Y = [alpha, beta] + tests
    assert rank(Y + D) == n // 2 + p - 2
    assert rank([[dot(u, v) for v in P0] for u in [beta] + tests[2:]]) == p - 3
    assert rank([[dot(u, v) for v in [cf, cg]] for u in tests[:2]]) == 2
    available = null(annih, n)
    rng = random.Random(seed)
    for attempt in range(500):
        H = Y.copy()
        while len(H) < n // 2:
            H.append(combine([rng.randrange(3) for v in available], available))
        if rank(H) != len(H) or rank(H + D) != n - 2:
            continue
        J = null(H, n)
        if rank(J + E) == len(J) + len(E):
            break
    else:
        raise AssertionError("No section")
    assert rank(null(J + E, n) + Y) == len(Y)
    B = ([u + zero + zero for u in J] + [zero + u + zero for u in H]
         + [zero + zero + u for u in H])
    targetB = [sigma + neg(alpha) + zero, zero + zero + alpha]
    targetA = [neg(alpha) + neg(tau) + zero, zero + zero + neg(tau)]
    assert rank(B + targetB) == rank(B)
    assert rank(L + targetB) == rank(L)
    assert rank(B + L) == 3*n - 2
    assert rank(B) + rank(L) - rank(B + L) == 2
    assert all(dot(v, w) == 0 for v in targetA for w in B + L)
    assert rank(targetA) == rank(targetB) == 2
    return p, extras, attempt + 1


def tangent(q):
    # Geometric roots of 9 linear forms on a split ternary model.
    zeta = next(z for z in range(2, q) if pow(z, 3, q) == 1)
    forms = []
    for i in range(3):
        for j in range(3):
            u = [0, 0, 0]
            u[(i+1) % 3] = 1
            u[(i+2) % 3] = -pow(zeta, j, q)
            forms.append(u)
    def values(x):
        return [sum(a*b for a, b in zip(x, v)) % q for v in forms]
    base = values([1, 2, 3])
    assert all(base)
    for k in range(1, q):
        v = [x*pow(t, -1, q) % q for x, t in zip(values([k, k*k, 1]), base)]
        if len(set(v)) == 9:
            break
    else:
        raise AssertionError("No separating tangent")
    def elementary(abc):
        a, b, c = abc
        return [a+b+c, a*b+b*c+a*c, a*b*c]
    roots = [3, 5, 11]
    deriv = []
    for j in range(3):
        moved = roots.copy()
        moved[j] += 1
        deriv.append([a-b for a, b in zip(elementary(moved), elementary(roots))])
    a,b,c = deriv
    det = sum(a[i] * (b[(i+1)%3]*c[(i+2)%3] - b[(i+2)%3]*c[(i+1)%3])
              for i in range(3))
    assert det % q != 0
    assert len(set((r, x) for x in v for r in roots)) == 27
    # e_j of the first-order translation is in span of base and test vector.
    for column in zip(*deriv):
        image = [(sum(column) * x * t) % q for x, t in zip(v, base)]
        assert image == [sum(column) * x % q for x in values([k, k*k, 1])]


if __name__ == '__main__':
    for q in (103,109,127,139):
        tangent(q)
    print("4 separating-tangent and Vandermonde checks")
    checks = [graph(copies, independent, sign, seed)
              for copies in (1,2,3)
              for independent in (True, False)
              for sign in (1,-1) for seed in (7,23)]
    print(len(checks), "simultaneous graphs, max (p, extras, attempts) =",
          tuple(map(max, zip(*checks))))
