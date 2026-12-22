"""Check explicit Kummer generators over Q3(w), w^(2e)=-3.

No external dependencies. Sparse integer polynomials are exact representatives.
The tests verify the equation at the precision required by Hensel's inequality,
then verify a prescribed cube pre-factor and the digit of the resulting class.
"""

from collections import defaultdict


def add(*terms):
    result = defaultdict(int)
    for p in terms:
        for i, a in p.items():
            result[i] += a
    return {i: a for i, a in result.items() if a}


def mul(*terms):
    p = {0: 1}
    for q in terms:
        result = defaultdict(int)
        for i, a in p.items():
            for j, b in q.items():
                result[i+j] += a*b
        p = {i: a for i, a in result.items() if a}
    return p


def neg(x):
    return {i: -a for i, a in x.items()}


def cube(x):
    return mul(x, x, x)


def check(e):
    E = 2*e
    N = 3*e
    m = (N-3)//2
    one = {0: 1}
    A = {}
    s = e
    while s > 1:
        assert s % 3 == 0
        s //= 3
        A[e-s] = 1

    def vanishes(p, precision):
        # Once exponents have been grouped by their residues mod E, each
        # group has a different valuation modulo E. No cancellation across
        # groups is possible.
        raw = defaultdict(int)
        for i, a in p.items():
            if i < precision:
                n, r = divmod(i, E)
                raw[r] += a*(-3)**n
        return all(a % (3**((precision-1-r)//E+1)) == 0
                   for r, a in raw.items())

    def Vtest(B, z, V, h, bound, prefactor):
        # w(V)=h. Test B*V^2=B+4z^3 and a cube-adjusted t=(1+V)/2.
        assert vanishes(V, h) and not vanishes(V, h+1)
        assert bound > h
        assert vanishes(add(mul(B, V, V), neg(B), mul({0: -4}, cube(z))),
                        h+bound)
        assert vanishes(add(one, V, mul({0: -2}, prefactor)), bound)

    nclasses = 0
    # A representative on each genuine grade suffices over residue degree one.
    for a, b in ((1, 0), (-1, 0), (1, 1), (1, -1), (0, 0)):
        B = add(one, {N-2: b, N-1: a})
        leading = set()
        for j in range(1, e+1):
            # Write z=u(u-1) with u=1+w^j, so T(z) is u exactly.
            z = {j: 1, 2*j: 1}
            p = mul(cube({0: 1, j: 1}), {0: 1, E+j: 1})
            assert vanishes(add(mul(B, p, add(p, neg(one))), neg(cube(z))),
                            E+j+1)
            if (E+j) % 3 or E+j == N:
                leading.add(E+j)
        for j in range(1, (e-3)//2+1):
            z = add(neg(one), neg(A), {2*j: 1})
            V = {3*j: 1, E-j: 1}  # -1/2=1 mod 3
            p = neg(mul(cube({0: 1, j: 1}), {0: 1, E-j: 1}))
            Vtest(B, z, V, 3*j, E-j+1, p)
            if (E-j) % 3:
                leading.add(E-j)
        assert leading == {i for i in range(m+4, N+1) if i % 3 or i == N}
        assert len(leading) == e

        # Critical generators. The parameter x=1 gives one dimension except
        # when a=b=0, for which v=0 supplies the square-root line.
        if a or b:
            z = add(neg(one), neg(A), {e-1: 1})
            digits = {m+1: -b, m+2: b*b-a}
            V = add({m: 1}, digits)
            p = neg(mul(cube({0: 1, m//3: 1}), add(one, digits)))
            Vtest(B, z, V, m, m+3, p)
            leading.add(m+1 if b else m+2)
        else:
            z = add(neg(one), neg(A))
            V = {m+1: 1}
            Vtest(B, z, V, m+1, m+3, neg(add(one, V)))
            leading.add(m+1)
        assert len(leading) == e+1
        nclasses += len(leading)

    # Independently verify the parity and relative depth inequalities in
    # the character-removal procedure for every possible unit grade.
    signs = 0
    for j in range(1, m+4):
        if j % 3 == 0:
            continue
        assert 3*E-2*j >= 6
        if j % 3 == 1:
            assert (j-(j-1)//3) % 2 == 1
        else:
            assert ((j+1)//3-j) % 2 == 1
        signs += 1
    assert 3*(m+4) > (3*N-3)//2+4
    print("e", e, "grades", (m+1, m+2),
          "local generators verified", nclasses, "signed low grades", signs)


if __name__ == "__main__":
    for n in range(1, 8):
        check(3**n)
