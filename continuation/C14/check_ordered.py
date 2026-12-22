"""GF(3) simultaneous graph checks for ordered-graphs.md.
These are finite models only and contain no arithmetic donor assertions.
"""
from check import rank, null, dot, linear
import random


def witness(exceptional, q, seed):
    # q=1,2 for the raw g donor.  q=2,3 for the exceptional graph.
    dB = -2 if exceptional else 0
    slopes = [0, 1, 2, 1, 1]
    sites = ['C'] * len(slopes)
    sites += ['Z'] * 3 if exceptional else ['G']
    sites += ['Y'] + ['F'] * 12
    if exceptional:
        sites += ['N'] * 3  # formal one-dimensional terms with D=L=0
    n = sum(1 if i == 'N' else 2 for i in sites)
    zero = [0] * n

    def coordinate(site, a, b, dual=False):
        row = zero.copy()
        row[2 * site:2 * site + 2] = [b % 3, -a % 3] if dual else [a % 3, b % 3]
        return row

    alpha, beta, gamma, tau, sigma, b, y, xi = [zero.copy() for j in range(8)]
    D, E, L, n_private = [], [], [], []
    Dg = []
    fresh = []
    for i, s in enumerate(sites):
        if s == 'N':
            continue
        def U(a, c):
            return coordinate(i, a, c)
        def O(a, c):
            return coordinate(i, a, c, True)
        if s == 'C':
            r = slopes[i]
            alpha = linear(alpha, U(0, 1))
            beta = linear(beta, U(0, r))
            if i >= 3:
                gamma = linear(gamma, U(0, 1 if i == 3 else -1))
            tau = linear(tau, O(0, 1))
            sigma = linear(sigma, O(0, 1))
            yr = 1 if q == 1 + int(exceptional) else -r
            y = linear(y, O(0, yr))
            b = linear(b, O(0, r - yr))
            D.append(U(0, 1))
            L.extend([O(1, 0) + U(1, 0) + zero,
                      O(0, -1) + U(0, 1) + zero, zero + zero + U(0, 1)])
        elif s == 'G':
            # One raw missing g coordinate.
            D.append(U(0, 1))
            E.append(O(0, 1))
            L.extend([O(0, 1) + zero + zero, zero + U(0, 1) + zero])
            xi = linear(xi, O(1, 0))
        elif s == 'Z':
            beta = linear(beta, U(1, 0))
            if i < len(slopes) + 2:
                gamma = linear(gamma, U(1 if i == len(slopes) else -1, 0))
            y = linear(y, O(-1, 0))
            D.append(U(1, 0))
            L.extend([O(-1, 0) + U(1, 0) + zero,
                      O(-1, 0) + zero + U(1, 0),
                      O(0, 1) + U(0, 1) + U(0, 1)])
        else:
            tau = linear(tau, O(0, 1))
            sigma = linear(sigma, O(1, 1))
            E.append(O(1, 1))
            D.append(U(0, 1))
            L.extend([O(1, 1) + zero + zero, zero + U(0, 1) + zero,
                      zero + zero + U(0, 1)])
            if s == 'Y':
                y = linear(y, O(0, 1))
            else:
                j = len(fresh)
                fresh.append(i)
                if j == 0:
                    b = linear(b, O(1, 0))
                if j in (1, 2):
                    gamma = linear(gamma, U(0, 1 if j == 1 else -1))
                if not exceptional and 3 <= j < 3 + 3 - q:
                    n_private.append(O(1, 1))
                if not exceptional and j == 5:
                    xi = linear(xi, O(0, 1))
        if s != 'G':
            Dg.append(D[-1])
    R = [alpha, beta, gamma]
    def neg(v):
        return [(-a) % 3 for a in v]
    # The mixed coefficient space (modulo torsion) is computed directly.
    mix = [beta + zero + zero, zero + neg(y) + zero,
           zero + zero + neg(y), alpha + zero + zero]
    if not exceptional:
        mix.pop(2)
    kernel = null([[dot(v, r) for v in mix] for r in L], len(mix))
    mixed_rows = []
    for coeff in kernel:
        row = zero * 3
        for a, v in zip(coeff, mix):
            row = linear(row, v, a)
        mixed_rows.append(row)
    u = int(all(not v[0] for v in kernel))
    private_count = q - 4 + u - dB if exceptional else u
    assert private_count >= 0
    private = [linear(coordinate(fresh[6+2*j], 1, 1),
                      coordinate(fresh[7+2*j], 1, 1), -1)
               for j in range(private_count)]
    annihilators = [tau, sigma, y, b] + n_private
    if not exceptional:
        annihilators.append(xi)
        assert all(dot(xi, r) == 0 for r in Dg)
        assert any(dot(xi, r) != 0 for r in D)
    assert rank(annihilators) == len(annihilators)
    rows = R + private
    assert all(dot(v, r) == 0 for v in rows for r in annihilators)
    potential = null(annihilators, n)
    rng = random.Random(seed)
    wanted_B = [sigma + neg(alpha) + zero, zero + zero + alpha]
    if not exceptional:
        wanted_B.extend([zero + zero + beta, zero + zero + gamma])
        wanted_B.extend(r + zero + zero for r in n_private)
    wanted_A = [neg(alpha) + neg(tau) + zero, zero + zero + neg(tau)]
    wanted_A.extend(mixed_rows)
    if not exceptional:
        wanted_A.extend([zero + zero + neg(y), zero + zero + neg(xi)])
    wanted_A.extend(r + zero + zero for r in private)
    assert rank(wanted_B) == len(wanted_B)
    assert rank(wanted_A) == len(wanted_B) - dB
    assert rank(L + wanted_B) == len(L)
    assert all(dot(a, r) == 0 for a in wanted_A for r in L)
    for trial in range(500):
        H = rows.copy()
        while len(H) < n - len(D) + 1:
            row = zero
            for v in potential:
                row = linear(row, v, rng.randrange(3))
            H.append(row)
        if rank(H) != len(H) or rank(H + D) != n - 2:
            continue
        J = null(H, n)
        if rank(J + E) != len(J) + len(E) - len(n_private):
            continue
        Y = null(J + E, n)
        assert rank(Y + R) == len(Y) + 1
        Brel = ([r + zero + zero for r in J] + [zero + r + zero for r in H]
                + [zero + zero + r for r in H])
        BP = len(Brel) + len(L) - rank(Brel + L)
        if BP != len(wanted_B):
            continue
        AP = 3*n - rank(Brel + L)
        assert BP - AP == dB
        assert rank(Brel + wanted_B) == len(Brel)
        assert all(dot(a, r) == 0 for a in wanted_A for r in Brel)
        print("exceptional" if exceptional else "single-donor",
              "q,u=", q, u, "seed=", seed, "trial=", trial+1,
              "dim(Y,A_P,B_P)=", len(Y), AP, BP)
        return
    raise RuntimeError("No simultaneous witness")


if __name__ == "__main__":
    for seed in (7, 23, 101):
        for exceptional in (False, True):
            for q in (1+int(exceptional), 2+int(exceptional)):
                witness(exceptional, q, seed)
