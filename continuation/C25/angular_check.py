"""Finite checks for angular.md. All arithmetic is over F3."""

from itertools import product


def row(vals, plus):
    a, a1, d, d1, p1, p2, p3 = vals
    if not plus:
        d1 = d
    u, u1, v, v1 = -d-a, -d1-a1, d-a, d1-a1
    tau, psi = a+a1-p1-p2-p3, a-a1
    if plus:
        ap, am = u1-u, v1-v
        xplus, xminus = d-p1+p2, d1-p1+p2
        n1, n2, n3 = p1-u, p2-v, p3-v-u1
    else:
        ap, am = v1-u, u1-v
        xplus, xminus = d-p1+p2, -d-p1+p2
        n1, n2, n3 = p1-u, p2-v, p3-v-v1
    b, c = xplus-xminus, -xplus-xminus
    assert (ap-b-psi) % 3 == (am+b-psi) % 3 == 0
    return tau, psi, b, c, ap, am, xplus, xminus, n3-n1, n2-n3


def product_correction(x):
    tau, psi, b = x[:3]
    return b*tau + 2*b*b - b*psi


def check_signs(plus):
    # Bilinear identities are determined on basis pairs.
    unit = [tuple(int(i == j) for i in range(7)) for j in range(7)]
    for g, h in product(unit, repeat=2):
        G, H = row(g, plus), row(h, plus)
        t, p, b, c, a1, a2 = G[:6]
        tau, psi, bh, ch, _, _, xp, xm, n31, n23 = H
        z = a1*n31+a2*n23
        e = -(t+p)*xp+(t-p)*xm
        assert (z-b*(tau+bh-psi)-p*(ch-bh)) % 3 == 0
        assert (e+t*bh-p*ch) % 3 == 0
        GH = row(tuple(x+y for x,y in zip(g,h)),plus)
        assert (z-e+product_correction(G)+product_correction(H)
                - product_correction(GH)) % 3 == 0
    print("chart", "+" if plus else "-", "49 bilinear basis pairs passed")


def check_invariants():
    # Keep z1,z2,z3 independent or set Z=z1-z2+z3 to zero.
    for quotient in (False,True):
        dim = 6-int(quotient)
        count = 0
        for coeff in product(range(3), repeat=dim):
            e, z = coeff[:3], coeff[3:]+((0,) if quotient else ())
            for i,j in product(range(3),repeat=2):
                alpha = (i,j,j-i)
                nz = [2*x*y for x,y in zip(e,alpha)]
                if quotient:
                    nz = [nz[0]-nz[2], nz[1]+nz[2]]
                delta = -sum(x*y*y for x,y in zip(e,alpha))
                delta -= sum(x*y for x,y in zip(z,alpha))
                if any(x % 3 for x in nz) or delta % 3:
                    break
            else:
                count += 1
                assert not any(e)
        assert count == (1 if quotient else 3)
        print("quotient", quotient, "invariants modulo common norm", count)


if __name__ == "__main__":
    check_signs(True)
    check_signs(False)
    check_invariants()
