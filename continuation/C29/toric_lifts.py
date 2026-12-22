"""Exact tests in a local rank-one Eisenstein model for toric-lifts.md.

This checks the linear identities and their consequences on a Witt lattice.
It does not construct a global curve or test geometric reduction.
"""
from fractions import Fraction as F
from itertools import product


class K:
    def __init__(self, a=0, b=0):
        if isinstance(a, K):
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = F(a), F(b)

    def __add__(self, other):
        v = K(other)
        return K(self.a + v.a, self.b + v.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-K(other))

    def __rsub__(self, other):
        return K(other) - self

    def __mul__(self, other):
        v = K(other)
        return K(self.a * v.a - 3 * self.b * v.b,
                 self.a * v.b + self.b * v.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        v = K(other)
        w = self * v.bar()
        norm = v.a**2 + 3 * v.b**2
        return K(w.a / norm, w.b / norm)

    def __pow__(self, n):
        if n < 0:
            return (K(1) / self) ** (-n)
        out = K(1)
        for _ in range(n):
            out *= self
        return out

    def __eq__(self, other):
        v = K(other)
        return (self.a, self.b) == (v.a, v.b)

    def bar(self):
        return K(self.a, -self.b)

    def integral(self):
        return self.a.denominator % 3 != 0 and self.b.denominator % 3 != 0

    def red(self):
        assert self.integral()
        return self.a.numerator * pow(self.a.denominator, -1, 3) % 3


L = K(0, 1)
zet = (-1-L)/2
q = 7
q0 = (-1-3*L)/2
assert q0 * q0.bar() == q and ((q0-1)/L**2).red() != 0
assert zet**2-zet == L and zet**3 == 1


def vec(a, b, c):
    return (K(a), K(b), K(c))


def add(*rows):
    return tuple(map(sum, zip(*rows)))


def mul(a, v):
    return tuple(K(a)*x for x in v)


def inner(v, u):
    return sum(c*x.bar()*y for c,x,y in zip((1,1,-2),v,u))


def diff(a, b):
    return add(a, mul(-1,b))


zero=vec(0,0,0)
marked=trials=0
for e,f in product((-1,1), repeat=2):
    z=vec(e,f,1)
    w=mul(F(1,2),vec(-e,f,-1))
    r=vec(2*e,0,1)
    assert inner(z,z)==inner(w,w)==inner(r,z)==inner(r,w)==0
    assert inner(z,w)==1 and inner(r,r)==2

    def parts(v):
        return inner(w,v), inner(z,v), inner(r,v)/2

    def frobenius(v, pi):
        a,b,c=parts(v)
        return add(mul(pi*q*a,z),mul(pi*b,w),mul(pi*q0*c,r))

    def kappa(v, n):
        return L**n*inner(z,v)

    def inverse(W, kap, n, pi):
        a,b,c=parts(W)
        assert (pi-1)*kap==L**n*b
        x=add(mul(a/(pi*q-1),z),mul(kap/L**n,w),mul(c/(pi*q0-1),r))
        assert diff(frobenius(x,pi),x)==W
        assert kappa(x,n)==kap
        return x

    g=vec(0,0,1)
    beta=((frobenius(g,K(1))[1]/q0)/L**2).red()
    assert beta!=0

    def perp(W):
        return diff(W,mul(inner(z,W),w))

    for n,pi in product((3,5,7),(K(1),zet,zet**2)):
        t=((pi-1)/L).red()
        for y in range(3):
            fourth=set()
            for Y in range(3):
                W=mul(L,vec(beta,y,-Y))
                if t==0:
                    if (inner(z,W)/L).red():
                        continue
                    W=perp(W)
                    choices=[K(k)*L**3 for k in range(3)]
                else:
                    choices=[L**n*inner(z,W)/(pi-1)]
                for kap in choices:
                    inverse(W,kap,n,pi)
                    assert all(a.integral() for a in W)
                    assert (kap/L**3).integral()
                    fourth.add((K(2)*kap/L**3).red())
                    marked+=1
            assert fourth==({0} if t and n>3 else {0,1,2})
        for nu,delta in product(range(3),repeat=2):
            D=vec(nu,delta,0)
            W=mul(L,D)
            if t==0:
                if inner(z,D).red():
                    continue
                W=perp(W)
                choices=[K(k)*L**2 for k in range(3)]
            else:
                choices=[L**n*inner(z,W)/(pi-1)]
            third=set()
            for kap in choices:
                inverse(W,kap,n,pi)
                third.add((kap/L**2).red())
                mixed=vec(2*beta*e,0,beta)
                assert inner(z,mixed)==0
                assert inner(mixed,mul(kap/L**2,z))==0
                trials+=1
            assert third==({0} if t else {0,1,2})
print('Exact Witt-lattice models:',marked,'marked lifts and',trials,'trial lifts')
