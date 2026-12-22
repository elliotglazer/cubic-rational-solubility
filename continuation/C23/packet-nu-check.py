"""Check dimensions and parities in C23/packet-nu.md.
Finite consistency tests only. No claim to prove the arithmetic inputs.
"""
from itertools import product

def dimensions(e, l, v, sign):
    # Restrict scalar generators on the split field to signed coefficients.
    # Grade j has parity j under tame inertia and l coordinates for
    # each applicable eigenspace of the unramified involution.
    generators = [j for j in range(1, 3*e) if (j+v) % 3 == 0]
    assert len(generators) == e
    middle = 1 + l*sum(j % 2 == 0 for j in generators)
    plane = int(sign == "same") + l*sum(
        j % 2 == int(sign == "unram") for j in generators
    )
    return middle, plane

def test_signs():
    count = 0
    for e, l, sign in product(range(3, 84, 6), range(1, 32, 2),
                              ("unram", "other", "same")):
        q = ((e+1)//2)*l
        w = ((e-1)//2)*l
        v = 2 if sign == "unram" else 1
        i, d = dimensions(e, l, v, sign)
        ip, dp = dimensions(e, l, -v, sign)
        common = int(sign == "same")
        assert d - common == q and dp - common == w
        assert i == 1 + (w if v == 2 else q)
        assert ip == 1 + (q if v == 2 else w)
        real = sign == "other"
        for initial_v in (v, -v):
            i, d = dimensions(e, l, initial_v, sign)
            ip, dp = dimensions(e, l, -initial_v, sign)
            for wild in (ip+3*d, i+2*d+dp):
                global_parity = (-1-3*int(real)+wild) % 2
                assert global_parity == 0
                count += 1
    return count

def test_graph():
    count = 0
    for b, dw, z0, j, h, p, c0 in product(
        (19,20), range(-10, 12, 2), range(7), range(4),
        range(7), range(8), range(4)
    ):
        z = z0-j
        if z<0 or h>min(p,z) or (b-j-c0)%2 or j+c0>3:
            continue
        for a in range(h, min(z,p)+1):
            n = 6-dw+b+h-z0
            t = z-a
            if n < t+c0:
                continue
            eb, gm, n1 = 38, 5, 100
            h1 = eb+p-z0+6-dw
            T = eb+gm+p-h
            assert n1-h1 == n1-T-n+gm+b
            B = 6-j+b
            A = B-dw
            assert A == n+t+a-h
            assert (B-4-c0)%2 == 0 and (A-2*t-c0)%2 == 0
            assert A >= 2*t+c0
            count += 1
    return count

def test_degrees():
    count = 0
    for m, d, real, trigger, init in product(
        (1,2,4,5), (3,9,27,81,243), (0,1), (0,1), range(-99,100)
    ):
        if trigger:
            degree = 8*(m+d)
            assert degree == 8*m + 8*d
            base = -1 - 4*(degree//2) + 1
        else:
            degree = 8*m+d
            base = -1 - 4*(degree//2) - 3*real + (1-real)
        assert degree % 3 != 0
        inc, dec = max(0,2-init), max(0,init-2)
        assert init+inc-dec == 2
        assert (base + 4*inc-2*dec)%2 == 0
        count += 1
    return count

if __name__ == "__main__":
    print("Signed grade profiles", test_signs())
    print("Dimension and block identities", test_graph())
    print("Degree and index adjustments", test_degrees())
