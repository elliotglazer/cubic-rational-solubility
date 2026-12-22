"""Coefficient audit of C09 additive.tex, 272d1b539fc7, sections 12--15.

No specializations are sampled. Arithmetic takes place in the ring of
polynomial functions over F_3 on formal entries of three positive elements.
The algebraic tests do not establish the existence of the local Kummers.
"""
from collections import namedtuple


class Poly(dict):
    """Sparse monomials represented by (linear exponents, squared exponents)."""
    def __init__(self, value):
        if isinstance(value, dict):
            super().__init__(value)
        else:
            super().__init__({(0, 0): value % 3} if value % 3 else {})

    def __add__(self, other):
        result = self.copy()
        for key, v in Poly(other).items():
            w = (result.get(key, 0) + v) % 3
            if w:
                result[key] = w
            else:
                del result[key]
        return Poly(result)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: 3 - v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        other = Poly(other)
        result = {}
        for (a, b), v in self.items():
            for (c, d), w in other.items():
                linear = a ^ c
                square = (a | b | c | d) ^ linear
                key = linear, square
                z = (result.get(key, 0) + v * w) % 3
                if z:
                    result[key] = z
                elif key in result:
                    del result[key]
        return Poly(result)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n == 2
        return self * self


Element = namedtuple("Element", "d th mu m a0 j r r2 psi u1 x1 j1 r1 R1 Z1 Z2")


def formal(i):
    return Element(*(Poly({(1 << (i * len(Element._fields) + j), 0): 1})
                     for j in range(len(Element._fields))))


def carry(x, y):
    # The ordinary signed carry of two centered integer digits.
    return -x * y * (x + y)


def data(g, new):
    d, t = g.d, g.th
    if new:
        return g.psi - d, g.u1, g.x1, g.j1, g.r1, g.R1, d*t - g.x1, 0
    return -d, d**2 - g.mu, g.a0 + g.m, g.j, g.r, g.r2, g.a0, g.a0 - g.m + d*t


def combined(g, h):
    d, t, D, T = g.d, g.th, h.d, h.th
    err = dict.fromkeys(Element._fields, 0)
    err["m"] = -t * D
    err["a0"] = d * T
    err["Z1"] = t * (h.mu-D**2) + d*t*D + d*h.Z2
    err["Z2"] = -t * D
    for new, j, r, R in ((True, "j1", "r1", "R1"), (False, "j", "r", "r2")):
        tau, u, x, _, _, _, _, _ = data(g, new)
        _, U, X, _, _, _, A, rzero = data(h, new)
        err[j] = (t*U + d*X - (g.m-(tau+d)*t)*D + tau*d*T + tau*D*T
                  + d*rzero)
        err[r] = carry(d,D) - tau*U - (g.mu-tau**2)*D
        err[R] = carry(-t,-T) - (tau-d)*A + (g.mu-(tau-d)**2)*T
        if new:
            err["u1"] = -tau * D
            err["x1"] = -tau*T - t*D
    return Element(*(getattr(g,k)+getattr(h,k)-err[k] for k in Element._fields))


def twisted(g, h, new):
    """Evaluate the two-cochain after division by lambda^2, including carries."""
    d, t, D = g.d, g.th, h.d
    tau, _, _, _, _, R, a, _ = data(g, new)
    _, U, X, J, r, _, _, rzero = data(h, new)
    w = J - D*(h.m - X) + D*rzero
    c2 = R*D - a*(U+tau*D) - t*(r+tau*U+(g.mu-tau**2)*D)
    c0_carry = carry(g.m,h.m) + carry(g.m+h.m,t*D)
    return c2 + c0_carry - (2*g.mu-d**2)*h.m + d*w


def affine(g):
    tau, u, x, j, r, _, _, rzero = data(g, False)
    v = g.u1-u
    P = g.psi*g.d-v
    Q1 = x+g.psi*g.th-g.x1
    Q2 = g.j1-j+g.psi*g.d*g.th
    W = v*(g.psi+2*tau)-2*(g.r1-r)
    return g.psi, P, Q1, Q2, W, rzero


def dual(g):
    _, _, x, j, _, _, _, rzero = data(g, False)
    return j+g.Z1+g.d*(x-rzero), g.Z2-rzero, -g.d**2, -g.d


def transported(g, h):
    a, c, u, v = dual(h)
    d, t = g.d, g.th
    return a-d*c-t*u+d*t*v, c-t*v, u-d*v, v


def residual(g, h):
    d, t, D = g.d, g.th, h.d
    psi, P, u, v, _, rzero = affine(g)
    S, P2, _, _, W, R0 = affine(h)
    Bprime1 = h.u1-(S-D)*D+D**2
    Q_Bprime = u*(Bprime1-d*S)+v*S
    J0 = (t*W+t*psi*(h.mu-D**2+d*D)-t*P*D
          -psi*(h.Z1-d*h.Z2)-P*h.Z2)
    J1 = d*rzero*S+rzero*P2
    cup = sum(a*b for a,b in zip((psi, P, u, v), transported(g,h)))
    V = (g.mu-d**2)*R0+d*D*R0
    return Q_Bprime-J0-J1-cup+V


def secondary(g, h):
    # Section 15 differential of H, old or new scalar.
    return (-g.u1*h.d+(g.psi-g.d)*h.d**2
            +g.d*h.d**2+g.d**2*h.d)


def in_span(goal, terms):
    """Sparse elimination modulo the stated exact and isotropic local relations."""
    pivots = {}
    for i,row in enumerate(terms+[goal]):
        while row:
            p = min(row)
            if p in pivots:
                row = row - row[p]*pivots[p]
            else:
                assert i != len(terms), row
                pivots[p] = row[p]*row
                break


def local_tame(sl, t):
    def subst(g):
        # Use Z1 as the independent value of the z-displacement.
        d, mu, vz = g.d, g.mu, g.Z1
        theta = sl*d
        rzero = g.a0-g.m+d*theta
        return g._replace(th=theta, psi=Poly(0), u1=d**2-mu, r1=g.r,
                          x1=g.a0+g.m+rzero-t*d, j1=g.j+vz,
                          R1=g.r2+t*(mu-d**2))
    g,h = (subst(formal(i)) for i in range(2))
    d, D = g.d,h.d
    rz, RZ = data(g,False)[-1], data(h,False)[-1]
    vz, VZ = g.Z1,h.Z1
    # The z-displacement has differential -t*d cup d.
    exact = [
        d*vz+D*VZ-(d+D)*(vz+VZ+t*d*D),
        d**2*rz+D**2*RZ-(d+D)**2*(rz+RZ),
        g.mu*RZ+rz*h.mu,
        g.mu*D+d*h.mu,
    ]
    target = residual(g,h)+twisted(g,h,True)-twisted(g,h,False)-g.mu*RZ
    # Add the unramified pair and the mu_9 lifting relation.
    in_span(target, exact+[g.mu*(RZ+t*D), d*D**2+d**2*D+2*g.mu*D])


def local_wild(k):
    def subst(g):
        return g._replace(th=-k*g.mu, d=Poly(0), u1=-g.mu)
    g,h = (subst(formal(i)) for i in range(2))
    gh = combined(g,h)
    # At d=0 the Z variables cancel and are free for use as L and h_e.
    a, A = -g.x1, -h.x1
    gm, hm, gt, ht, gp, hp = g.mu,h.mu,g.th,h.th,g.psi,h.psi
    L, He = g.Z1,h.Z2
    target = residual(g,h)-gm*(h.a0-h.m)+gt*h.Z1
    terms = [
        gt*h.r1-a*hm-gp*gt*hm,              # scalar new
        gt*h.r-g.a0*hm,                     # scalar old
        g.m*ht+(-g.r+L)*hm,                 # first self-cup
        g.m*ht-g.Z2*hm,                     # second self-cup
        gm*h.r,                             # elliptic self-cup
        g.j1*hp+gt*(He+h.r)-gm*(A+h.m+hp*ht)-gm*gt*hp,
        gm*h.Z1+g.Z1*hm, gm*h.Z2+g.Z2*hm,
        gm*h.m+g.m*hm, gm*h.r+g.r*hm,
    ]
    for fn in (lambda z:z.psi*z.j, lambda z:z.mu*z.x1,
               lambda z:z.psi*z.th*z.mu):
        terms.append(fn(g)+fn(h)-fn(gh))
    in_span(target, terms)


def check():
    g,h,k = map(formal, range(3))
    gh, hk = combined(g,h), combined(h,k)
    assert combined(gh,k) == combined(g,hk)
    print("Associativity of 16 formal coordinates, including both third-layer carries.")
    assert dual(gh) == tuple(a+b for a,b in zip(dual(g), transported(g,h)))
    print("Contragredient tensor cocycle in section 13.")
    for label, fun in (("New twisted Weil cup", lambda x,y: twisted(x,y,True)),
                       ("Reference twisted Weil cup", lambda x,y: twisted(x,y,False)),
                       ("Second global comparison", residual),
                       ("Secondary transfer differential", secondary)):
        value = fun(g,h)
        delta = fun(h,k)-fun(gh,k)+fun(g,hk)-value
        assert not delta, (label, delta)
        print(f"{label}: {len(value)} reduced monomials, differential zero.")
    for slope in (-1,1):
        for t in (-1,0,1):
            local_tame(slope,t)
        local_wild(slope)
    print("Tame local comparison for 6 choices, wild local comparison for both signs.")


if __name__ == "__main__":
    check()
