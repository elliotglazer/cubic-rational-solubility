"""Audit equations (2) and (3) of C14/fifth.md as polynomial functions on F3.

Global checks allow arbitrary W and prescribed dPsi=-y cup DU.
Local checks verify the second coefficient of the Hermitian pairing
and closure of the coefficient of the middle variation.  They do not
assert that the indicated local choices can be made simultaneously.
"""
from collections import namedtuple
from itertools import count
from check_additive import Poly


bits = count()


def letter():
    return Poly({(1 << next(bits), 0): 1})


def symbols(n):
    return [letter() for _ in range(n)]


A, B, h, a = symbols(4)
DU, E, Cf, Qg, dW = symbols(5)
Elt = namedtuple("Elt", "x z b y t r p m Y Z L I J K n")


def delta(u):
    return A*u.x+B*u.z


def C0(u, v):
    return -u.r*v.z + u.b*v.x + u.x*v.y


def r(u, v):
    return -u.b*v.z - u.z*v.y - u.p*v.x


def cochains(u, v):
    a0 = dict.fromkeys(Elt._fields, 0)
    a0.update(m=C0(u, v)-u.t*v.z, Y=-u.t*v.x, Z=-u.t*v.y,
              L=-u.y*v.b + delta(u)*v.x-h*u.y*v.r,
              I=-u.y*v.p + delta(u)*v.z+h*u.y*v.b,
              J=-u.y*v.z-r(u, v)+h*u.y*v.x, K=C0(u, v),
              n=-u.b*v.y+u.x*delta(v)-(u.t+u.r)*h*v.y)
    return Elt(*(getattr(u, j)+getattr(v, j)-a0[j] for j in Elt._fields))


def Bstar(u, v):
    return ((u.y+v.y)*r(u, v)+u.L*v.z+u.I*v.x+u.J*v.y
            +a*u.z*v.x-delta(u)*v.x*v.z+h*u.y*v.K)


def Qpart(u, v):
    w = cochains(u, v)
    return ((u.Z-u.t*u.y)*v.Y + w.Z*r(u, v)
            +u.L*v.m+u.I*v.Y+u.J*v.Z
            +u.t*(u.L*v.z+u.I*v.x+u.J*v.y
                  +a*u.z*v.x-delta(u)*v.x*v.z+h*u.y*v.K))


def d2(cochain, u, v, w):
    return cochain(v, w)-cochain(cochains(u, v), w)+cochain(u, cochains(v, w))-cochain(u, v)


def check_global(u, v, w):
    Rg = r(v, w)-v.t*w.x
    Tg = -v.b*w.m-v.z*w.Z-v.p*w.Y+Qg+v.t*r(v, w)+dW+v.t*w.Y
    Re = v.t*w.K+v.r*w.m-v.x*w.Z-v.b*w.Y+E-v.t*C0(v, w)
    Rf = -(v.x*w.m+v.x**2*w.y+v.z*w.Y-Cf+v.t*w.x*w.z
           +v.t*(v.x*w.z+v.z*w.x))
    phi = u.y*Tg+(u.t*u.y-u.Z+a*u.z)*Rg-delta(u)*Rf-h*u.y*(DU+Re)
    dQ = d2(Qpart, u, v, w)+u.y*dW-h*u.y*DU
    Estar = (u.y*Qg+a*u.z*r(v, w)+delta(u)*(v.x**2*w.y-Cf)
             -h*u.y*E+u.L*C0(v, w))
    assert not d2(r, u, v, w)
    assert not d2(Bstar, u, v, w)
    assert not phi-dQ-Estar-u.t*Bstar(v, w)
    print("Global (2) holds, including d B_* = 0.", len(phi), "terms in Phi")


def middle(u):
    return u.L+u.n-u.b*u.y+u.x*delta(u)-h*u.r*u.y-h*u.Z


def check_local(u, v):
    assert not middle(u)+middle(v)-middle(cochains(u, v))
    d, D, D2, D3, e2, f2, g2, g3, Yb, cg, Z3, s2 = symbols(12)
    # N2 entries (g,e)=-b, (g,f)=-beta and (g,g)=0.
    cupP = (u.y*(g3+u.t*g2-u.b*d-s2*D)
            -h*u.y*(e2+(u.t+u.r)*d)-delta(u)*(f2-u.x*d)
            -(u.Z-a*u.z)*(g2-u.t*D)+u.n*d-(Z3-a*Yb+cg)*D)
    cupE = u.y*(D3+u.t*D2+s2*D)-u.Z*(D2+u.t*D)+Z3*D
    dell = u.y*(g3+D3)+(u.t*u.y-u.Z+a*u.z)*(g2+D2)-delta(u)*f2-h*u.y*e2
    dF = -u.y*D + (u.L+h*(u.t*u.y-u.Z))*d
    rhs = middle(u)*d - (u.y+cg)*D+a*((Yb-u.t*u.z)*D-u.z*D2)
    assert not dF-dell+cupP+cupE-rhs
    print("Local (3) holds modulo Kummer isotropy. Middle coefficient closed.")


if __name__ == "__main__":
    g, j, k = [Elt(*symbols(len(Elt._fields))) for _ in range(3)]
    check_global(g, j, k)
    check_local(g, j)
    print(next(bits), "independent F3 variables")
