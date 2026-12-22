"""Verified polynomial identity over Q[A,A^-1,B,q,u,s], C=B-A.
Reduce mod q³+Aq+C and u³+Au-4A²/27-BC/A. No external package.
"""
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
zero=(0,0,0,0,0)
class Laurent:
    def __init__(self,v):
        if isinstance(v,Laurent):self.d=v.d
        elif isinstance(v,dict):self.d={i:F(a) for i,a in v.items() if a}
        else:self.d={zero:F(v)} if v else {}
    def __add__(self,other):
        d=defaultdict(F,self.d)
        for i,a in Laurent(other).d.items():d[i]+=a
        return Laurent(d)
    __radd__=__add__
    def __neg__(self):return Laurent({i:-a for i,a in self.d.items()})
    def __sub__(self,other):return self+(-Laurent(other))
    def __rsub__(self,other):return (-self)+other
    def __mul__(self,other):
        d=defaultdict(F)
        for i,a in self.d.items():
            for j,b in Laurent(other).d.items():
                d[tuple(c+e for c,e in zip(i,j))]+=a*b
        return Laurent(d)
    __rmul__=__mul__
    def __pow__(self,n):
        z=Laurent(1)
        for i in range(n):z*=self
        return z
    def reduce(self):
        return sum((a*(A_inv**-i if i<0 else A**i)*B**j*s**l*rmon(k,m)
                    for (i,j,k,m,l),a in self.d.items()),Laurent(0))
A,B,q,u,s=[Laurent({tuple(int(k==i) for k in range(5)):1}) for i in range(5)]
A_inv=Laurent({(-1,0,0,0,0):1})
C=B-A
@lru_cache(None)
def rmon(k,m):
    if k>=3:return -A*rmon(k-2,m)-C*rmon(k-3,m)
    if m>=3:return -A*rmon(k,m-2)+(F(4,27)*A**2+A_inv*B*C)*rmon(k,m-3)
    return q**k*u**m
def det3(x,y,z):
    return sum(x[i]*(y[i-2]*z[i-1]-y[i-1]*z[i-2]) for i in range(3))
d_t=-4*A**3-27*B**2
d_r=-4*A**3-27*C**2
D=3*q**2+A
J=3*u**2+A
L=q**2-q*u+u**2+A
P=s**2+s*q+q**2+A
c0=2*A*(u+s)
c1=3*u*s-A
c2=3*(u+s)
N=det3([c0,c1,c2],[-B*c2,c0-A*c2,c1],[-B*c1,-A*c1-B*c2,c0-A*c2])
M=9*A**2*(u+s)**2-27*B*(u+s)*(3*u*s-A)-3*A*(3*u*s-A)**2
U=(-2*u-4*s+2*q)*D+3*q*(s-q)*(2*q-u)
W=(4*(u**2+A)-2*q*u+(q-2*s)*(2*q-u))*D+6*q*(s-q)*L
# Equation multiplied by A J D d_t after dividing by K=(s-q)/D.
terms=[-d_r*N,-U*P*J*D*d_t,W*M*A*J]
R=sum(terms)
assert len(R.d)>0
assert not R.reduce().d
assert (R-2*terms[0]).reduce().d
print('Monomial counts for the three terms',[len(z.d) for z in terms])
print('Total before reduction',len(R.d),'after',len(R.reduce().d))
print('With reversed sign',len((R-2*terms[0]).reduce().d),'surviving monomials')
