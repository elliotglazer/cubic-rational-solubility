"""Finite identities of affine-slope.md, without any local existence claim."""
from itertools import product
from random import Random


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def cochains(s, u, k):
    def data(x):
        a, b, y, t, r, w = x[:6]
        return a, b, y, t, r, w, t+r, s*b+u*a, -s*k*b, y+u*(t+r)

    def H(x):
        *_, sig, d, e, v = data(x)
        return x[2], d, e

    def t_e(x):
        return x[3]+x[4], -x[0], 0

    def N(x, h):
        a, b, y, t, r, w = x[:6]
        return (t+r)*h[0]-a*h[1], -a*h[0]+t*h[1], t*h[2]

    def prolong(x, h):
        a, b, y, t, r, w, sig, d, e, v = data(x)
        A, B, Y, T, R, W = h[:6]
        diffs = (y*R-d*A, -y*W-d*B, -y*A, -t*Y, -t*B)
        return add(x[:6], h[:6]) + tuple(
            x[j+6]+h[j+6]-v0 for j, v0 in enumerate(diffs)
        ) + add(add(x[11:], h[11:]), N(x, t_e(h)))

    def gauge(x):
        a, b, y, t, r, w = x[:6]
        L, LY = x[6:8]
        z = L+y*r+u*a*a
        zp = LY+s*b*b-y*w-u*a*b+s*u*z
        return z, zp

    def R(x, h):
        a, b, y, t, r, w, sig, d, e, v = data(x)
        A, B, Y, T, RR, W, SIG, D, E, V = data(h)
        L, LY, LZ, Z, M = x[6:11]
        SH = -dot(N(x, H(x)), H(h))+dot(H(h), N(x, H(h)))
        Sb = -(t*b)*B+t*B*B
        return (s*(L-t*y+Z)*V + LZ*B - s*SH + 2*s*Sb
                - s*u*dot(H(x), h[11:]) + u*a*h[10])

    def verify(x, h, j):
        xh, hj = prolong(x, h), prolong(h, j)
        a, b, y, t, r, w = x[:6]
        A, B, Y, T, RR, W = h[:6]
        z, zp = gauge(x)
        zh, zph = gauge(h)
        zxh, zpxh = gauge(xh)
        assert (z+zh-zxh + s*b*A+r*Y) % 3 == 0
        assert (zp+zph-zpxh - (w-s*u*r)*Y) % 3 == 0
        assert (R(h, j)-R(xh, j)+R(x, hj)-R(x, h)) % 3 == 0
    return verify


def triple(s, u, k):
    # Positive kernel of the ordered y. State alpha, beta, L, LY, P_*.
    zero = (0,)*5
    def mul(x, h):
        a, b, l, m, p = x
        A, B, L, M, P = h
        d, e = s*b+u*a, -s*k*b
        return tuple(z % 3 for z in (a+A, b+B, l+L+d*A, m+M+d*B,
                                     p+P-d*A*B-e*A-l*B-m*A))
    def inv(x):
        z = zero
        for _ in range(9):
            if mul(x, z) == zero:
                return z
            z = mul(x, z)
        raise ValueError(x)
    def comm(x, h):
        return mul(mul(x, h), inv(mul(h, x)))
    x, w = (1, 0, 0, 0, 0), (0, 1, 0, 0, 0)
    h = comm(x, w)
    assert h[:4] == (0, 0, -s % 3, u)
    assert comm(w, h) == (0, 0, 0, 0, -s % 3)
    for v in product(range(3), repeat=5):
        for g, h in product((x, w), repeat=2):
            assert mul(mul(v, g), h) == mul(v, mul(g, h))


def main():
    rng = Random(122215)
    base = [tuple(int(i == j) for j in range(14)) for i in range(6)]
    def random_element():
        return tuple(rng.randrange(3) for _ in range(14))
    n = m = 0
    for s, u, k in product((1, -1), range(3), (1, -1)):
        verify = cochains(s, u, k)
        for x, h, j in product(base, repeat=3):
            verify(x, h, j)
            n += 1
        for _ in range(500):
            verify(random_element(), random_element(), random_element())
            m += 1
        triple(s, u, k)
    print("cochain triples", n, "basis and", m, "arbitrary signed-frame values")
    print("terminal triple and restricted associativity passed on 12 parameter sets")


if __name__ == "__main__":
    main()
