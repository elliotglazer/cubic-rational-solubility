"""Exact checks for no-active.md. Pure Python, no symbolic dependencies.

Pairs of tuples represent rational functions of X, in ascending order.
Formal chord computations use w=2Y+1, w^2=4X^3-3. No division polynomials
are used to construct the multiples.
"""

from fractions import Fraction
from math import gcd, isqrt


def trim(p):
    i = len(p)
    while i and not p[i-1]:
        i -= 1
    return tuple(p[:i])


def plus(p,q):
    n = max(len(p),len(q))
    return trim([a+b for a,b in zip(p+(0,)*(n-len(p)),q+(0,)*(n-len(q)))])


def times(p,q):
    out = [0]*(len(p)+len(q))
    for i,a in enumerate(p):
        if a:
            for j,b in enumerate(q):
                out[i+j] += a*b
    return trim(out)


class RF:
    def __init__(self,a,b=(1,)):
        self.a = trim((a,) if isinstance(a,int) else a)
        self.b = trim(b)
        assert self.b

    def __add__(self,t):
        if isinstance(t,int): t = RF(t)
        return RF(plus(times(self.a,t.b),times(self.b,t.a)),times(self.b,t.b))

    __radd__ = __add__

    def __neg__(self):
        return RF(tuple(-a for a in self.a),self.b)

    def __sub__(self,t):
        return self + (-t)

    def __rsub__(self,t):
        return -self + t

    def __mul__(self,t):
        if isinstance(t,int): t = RF(t)
        return RF(times(self.a,t.a),times(self.b,t.b))

    __rmul__ = __mul__

    def __truediv__(self,t):
        if isinstance(t,int): t = RF(t)
        return RF(times(self.a,t.b),times(self.b,t.a))

    def __pow__(self,n):
        answer = RF(1)
        for i in range(n):
            answer = answer*self
        return answer

    def __eq__(self,t):
        if isinstance(t,int): t = RF(t)
        return times(self.a,t.b)==times(self.b,t.a)


def identities():
    x = RF((0,1))
    z = x**3
    W = 4*z-3
    s = 3*x*(z-3)
    h = 2*z**2-30*z-9
    F = W**2*h-27*z*(z-3)**3
    assert F == 5*z**4-285*z**3-135*z**2+675*z-81
    expected = {2:(x*(z+6),W),
                3:(x*s**2-W*h,s**2),
                5:(x*F**2-W*h*s*(F-h**2),F**2)}
    X,U = x,RF(1)
    for j in range(2,6):
        M = 3*x**2/W if j==2 else (U-1)/(2*(X-x))
        X = W*M**2-x-X
        U = 2*M*(x-X)-1
        if j in expected:
            phi,square = expected[j]
            assert len(phi.a)==j*j+1 and phi.a[-1]==1 and phi.b==(1,)
            assert X*square == phi
            print('chord identity and monicity at',j)
            X = phi/square
    assert z*(z+6)**3-3*W**3 == (z-3)*(z**3-171*z**2+27*z-27)
    print('doubling sign factorization verified')


def valuation(x,p):
    assert x
    n = 0
    while x%p==0:
        x //= p
        n += 1
    return n


def eps(b):
    return 1 if b//3**valuation(b,3)%3==1 else -1


def rational_samples():
    x,y = Fraction(1),Fraction(-1)
    points = {}
    for j in range(1,61):
        b = isqrt(x.denominator)
        a = x.numerator
        c = y.numerator
        assert b*b==x.denominator and b**3==y.denominator
        assert a**3==c*c+c*b**3+b**6 and a%3==1
        A,C,d = c+2*b**3,b**3-c,a*b
        assert A**3+C**3==9*d**3 and gcd(A,C)==1
        assert valuation(b,2)==(1+valuation(j,2) if j%3==0 else 0)
        assert valuation(b,5)==(1+valuation(j,5) if j%6==0 else 0)
        assert valuation(b,3)==valuation(j,3)
        points[j] = x,y,b
        slope = Fraction(-3) if j==1 else (y+1)/(x-1)
        X = slope**2-x-1
        Y = slope*(x-X)-y-1
        x,y = X,Y
    assert points[3][2]==6 and points[6][2]==7140
    for j in range(1,13):
        x,y,b = points[j]
        z = x**3
        f = (4*z-3)**2*(2*z*z-30*z-9)-27*z*(z-3)**3
        for n,psi in [(2,2*y+1),(3,3*x*(z-3)),(5,f)]:
            assert points[n*j][2] == b**(n*n)*abs(psi)
        assert eps(points[3*j][2])*eps(b)==(1 if z>3 else -1)
        assert eps(points[5*j][2])*eps(b)==(-1 if f>0 else 1)
    print('60 primitive triples, valuations and 12 sign checks verified')


def sign_table():
    for l in (1,3):
        signs = []
        for j in (1,2,3,5,6):
            two = (1+valuation(j*l,2)) if j*l%3==0 else 0
            five = (1+valuation(j*l,5)) if j*l%6==0 else 0
            signs.append((-1)**(two+five))
        assert signs==([1,1,-1,1,-1] if l==1 else [-1]*5)
        print('3 divides l',l==3,'required signs',signs)


if __name__=='__main__':
    identities()
    rational_samples()
    sign_table()
