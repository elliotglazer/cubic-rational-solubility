"""Exact polynomial identities over F_3 for C14/fifth and C15/fifth-terminal.
This checks formal signs on the positive sign subgroup, not local solubility.
"""
from types import SimpleNamespace


class P(dict):
    def __add__(x, y):
        z = P(x)
        for m, a in y.items():
            z[m] = (z.get(m, 0)+a) % 3
            if z[m] == 0:
                z.pop(m)
        return z

    def __neg__(x):
        return P({m: -a % 3 for m, a in x.items()})

    def __sub__(x, y):
        return x + (-y)

    def __mul__(x, y):
        z = {}
        for m, a in x.items():
            for n, b in y.items():
                j = tuple(sorted(m+n))
                z[j] = (z.get(j, 0)+a*b) % 3
        return P({m: a for m, a in z.items() if a})


def var(names, prefix=''):
    return [P({(prefix+v,): 1}) for v in names.split()]


A, B, h, a, c = var('A B h a c')
names = 'al be y t ro b p k m Y Z W L I J R'


def elt(data):
    x = SimpleNamespace(**dict(zip(names.split(), data)))
    x.d = A*x.al+B*x.be
    x.et = x.al*x.be
    return x


def C(x, y):
    return -x.ro*y.be+x.b*y.al+x.al*y.y


def r(x, y):
    return -x.b*y.be-x.be*y.y-x.p*y.al


def dL(x, y):
    return -x.y*y.b+x.d*y.al-h*x.y*y.ro


def dI(x, y):
    return -x.y*y.p+x.d*y.be+h*x.y*y.b


def mul(x, y):
    D = [P() for _ in range(7)] + [
        C(x, y), C(x, y)-x.t*y.be, -x.t*y.al, -x.t*y.y, dW,
        dL(x, y), dI(x, y), -x.y*y.be-r(x, y)+h*x.y*y.al,
        x.be*y.al]
    return elt([getattr(x, s)+getattr(y, s)-w for s, w in zip(names.split(), D)])


def gauges(x):
    w = x.b+h*x.ro
    v = x.p-h*x.b
    u = x.L-x.y*w-A*x.al*x.al-B*x.R
    t = x.I-x.y*v-B*x.be*x.be+A*x.et+A*x.R
    return u, t, w, v


def Bstar(x, y):
    return ((x.y+y.y)*r(x, y)+x.L*y.be+x.I*y.al+x.J*y.y+a*x.be*y.al
            -x.d*y.et+h*x.y*y.k)


def Qstar(x, y):
    return (-x.y*y.W+(x.Z-x.t*x.y)*y.Y+(x.Z+y.Z+x.t*y.y)*r(x, y)
            +x.L*y.m+x.I*y.Y+x.J*y.Z
            +x.t*(x.L*y.be+x.I*y.al+x.J*y.y+a*x.be*y.al-x.d*y.et+h*x.y*y.k))


def Estar(x, y, z):
    return (x.y*Qg+a*x.be*r(y, z)+x.d*(y.al*y.al*z.y-Cf)-h*x.y*Ee+x.L*C(y, z))


def phi(x, y, z):
    re = y.t*z.k+y.ro*z.m-y.al*z.Z-y.b*z.Y+Ee-y.t*C(y, z)
    rf = -(y.al*z.m+y.al*y.al*z.y+y.be*z.Y-Cf+y.t*z.et+
           y.t*(y.al*z.be+y.be*z.al))
    rg = r(y, z)-y.t*z.al
    tg = -y.b*z.m-y.be*z.Z-y.p*z.Y+Qg+y.t*r(y, z)+dW+y.t*z.Y
    return x.y*tg+(x.t*x.y-x.Z+a*x.be)*rg-x.d*rf-h*x.y*re


def verify():
    x, y, z = (elt(var(names, p)) for p in ('x.', 'y.', 'z.'))
    xy, yz = mul(x, y), mul(y, z)
    for i in (0, 1):
        assert not (gauges(x)[i]+gauges(y)[i]-gauges(xy)[i]-gauges(x)[i+2]*y.y)
    def diff(F):
        return F(y, z)-F(xy, z)+F(x, yz)-F(x, y)
    assert not diff(Bstar)
    # -h*y cup D_U and h*dPsi have already cancelled by scalar duality.
    err = phi(x, y, z)-diff(Qstar)-Estar(x, y, z)-x.t*Bstar(y, z)
    assert not err, err
    print("Two lower gauges and B*, Q* identities hold as polynomials over F_3.")
    # Local variation. Write e0,e1,e2 for middle digits and u_g,u1g for
    # changes measured relative to -g times the scalar D continuation.
    d, D, D2, D3, n, uf, ug, u1g = var('d D D2 D3 n uf ug u1g')
    nV, Z3, Ybe, cg, t2, metric = var('nV Z3 Ybe cg t2 metric')
    sig = x.t+x.ro
    g2 = Z3-a*Ybe+cg
    p2 = (x.y*(u1g-D3+x.t*(ug-D2)-t2*D-x.b*d)
          -(x.Z-a*x.be)*(ug-D2-x.t*D)
          -x.d*(uf-x.al*d)-h*x.y*(n+sig*d)+nV*d-g2*D-metric*x.y*D)
    s2 = x.y*(D3+x.t*D2+t2*D)-x.Z*(D2+x.t*D)+Z3*D
    de = x.y*u1g+(x.t*x.y-x.Z+a*x.be)*ug-x.d*uf-h*x.y*n
    dF = -x.y*D+(x.L+h*(x.t*x.y-x.Z))*d
    desired = ((x.L+nV-x.b*x.y+x.al*x.d-h*x.ro*x.y-h*x.Z)*d
               -(x.y+cg)*D+a*((Ybe-x.t*x.be)*D-x.be*D2))
    error = dF-de+p2+s2+metric*x.y*D-desired
    assert not error, error
    print("Local variation (3) holds modulo a scalar first pairing.")


dW, Qg, Cf, Ee = var('dW Qg Cf Ee')
if __name__ == '__main__':
    verify()
