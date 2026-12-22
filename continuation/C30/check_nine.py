"""Exact interpolation proof of the identities in nine.md.

Evaluate in Q[w,y]/(w^2+w+1,y^3-J). All field arithmetic uses six
integer coefficients in basis (1,w,y,wy,y^2,wy^2) and one denominator.
Only inverses in Q[w] are used. No splitting assumptions on y^3-J.
"""
from math import gcd
from functools import reduce
from itertools import combinations
from sys import argv

def pair(a,b,c,d):
    return a*c-b*d,a*d+b*c-b*d
class Ring:
    __slots__=('v','m')
    def __init__(self,v=0,m=1):
        if isinstance(v,Ring):self.v=v.v;self.m=v.m;return
        if isinstance(v,int):v=(v,0,0,0,0,0)
        assert m
        k=reduce(gcd,v,abs(m))
        if m<0:k=-k
        self.m=m//k;self.v=tuple(x//k for x in v) if k!=1 else v
    def __bool__(self):return any(self.v)
    def __add__(self,t):
        if isinstance(t,Poly):return NotImplemented
        if not isinstance(t,Ring):t=Ring(t)
        g=gcd(self.m,t.m);a=t.m//g;b=self.m//g
        return Ring(tuple(a*x+b*y for x,y in zip(self.v,t.v)),a*self.m)
    __radd__=__add__
    def __neg__(self):return Ring(tuple(-x for x in self.v),self.m)
    def __sub__(self,t):return self+(-t)
    def __rsub__(self,t):return (-self)+t
    def __mul__(self,t):
        if isinstance(t,Poly):return NotImplemented
        if isinstance(t,int):return Ring(tuple(x*t for x in self.v),self.m)
        a,b,c,d,e,f=self.v
        h,i,j,k,l,m=t.v
        P=pair(a,b,h,i);Q=pair(c,d,l,m);R=pair(e,f,j,k)
        U=pair(a,b,j,k);V=pair(c,d,h,i);W=pair(e,f,l,m)
        X=pair(a,b,l,m);Y=pair(c,d,j,k);Z=pair(e,f,h,i)
        return Ring((P[0]+J*(Q[0]+R[0]),P[1]+J*(Q[1]+R[1]),
                     U[0]+V[0]+J*W[0],U[1]+V[1]+J*W[1],
                     X[0]+Y[0]+Z[0],X[1]+Y[1]+Z[1]),self.m*t.m)
    __rmul__=__mul__
    def __truediv__(self,t):
        if isinstance(t,int):return Ring(self.v,self.m*t)
        a,b,*rest=t.v
        assert not any(rest)
        return self*Ring(((a-b)*t.m,-b*t.m,0,0,0,0),a*a-a*b+b*b)
    def __rtruediv__(self,t):return Ring(t)/self
    def __pow__(self,n):
        if n<0:return (1/self)**(-n)
        r=Ring(1)
        for _ in range(n):r*=self
        return r
class Poly:
    """Homogeneous polynomial in Z,x,y, indexed by exponents of Z,x."""
    def __init__(self,v):
        self.v={k:Ring(t) for k,t in v.items() if t}
    def __add__(self,t):
        d=self.v.copy()
        for k,v in t.v.items():d[k]=d.get(k,0)+v
        return Poly(d)
    __radd__=__add__
    def __neg__(self):return -1*self
    def __sub__(self,t):return self+(-t)
    def __mul__(self,t):
        if not isinstance(t,Poly):return Poly({k:v*t for k,v in self.v.items()})
        d={}
        for (i,j),x in self.v.items():
            for (a,b),y in t.v.items():
                k=(i+a,j+b);d[k]=d.get(k,0)+x*y
        return Poly(d)
    __rmul__=__mul__
    def __pow__(self,n):
        r=Poly({(0,0):1})
        for _ in range(n):r=r*self
        return r
    def reduce(self):
        d=self.v.copy()
        for k in range(8,2,-1):
            for j in range(9-k):
                z=d.pop((k,j),0)
                if not z:continue
                for i,t,v in [(k-3,j+3,-a),(k-3,j,-b),(k-2,j+1,3)]:
                    d[i,t]=d.get((i,t),0)+z*v/c
        assert all(i+j<=8 and i<=2 for i,j in d)
        return [d.get((i,j),Ring(0)) for i in range(3) for j in range(9-i)]
def coeff(s,w,x):
    P0=2*w-(4+3*w)*s-(4+w)*s*s-2*w*s**3
    P1=(2+6*w)+(5+7*w)*s+(1-w)*s*s-(2+2*w)*s**3
    P2=4+(4-4*w)*s-(1+2*w)*s*s-(1-2*w)*s**3
    return (P0+P1*x+P2*x*x/s)/(2*(s-1)*(s+w)**2)
def det(U,V,i,j):return U[i]*V[j]-U[j]*V[i]
def test(s):
    global J,a,b,c
    J=s*(2*s-1)*(2-s)**2
    w=Ring((0,1,0,0,0,0));Y=Ring((0,0,1,0,0,0),2-s)
    assert not (Y**3*(2-s)-s*(2*s-1))
    a=Ring(s*s+2*s+4,2*s*(s*s-1))
    b=Ring(-s*(4*s*s+2*s+1),2*(s*s-1))
    c=Ring(2*(1+s)**2,s)
    l=(c+w*a+w*w*b)/3;r=(c+w*w*a+w*b)/3
    N=c*a*b-1
    assert not (a+b+c-3)
    assert not (N+(c-1)**2/(c-8))
    assert not (3*c*(c-8)*l*r-(c-1)**2*(c*c-9*c+9))
    def shifts(w,l,r):
        v=[coeff(s,w,Y*w**(2*i)) for i in range(3)]
        assert not (v[0]*v[1]*v[2]-N)
        B=[t+l for t in v]
        A=[(v[i]*B[i-2]+l*l)/r for i in range(3)]
        assert all(not(v[i]*A[i-2]-r*r-l*(A[i]-3)) for i in range(3))
        return v,A[0],B[0]
    d,h,k=shifts(w,l,r)
    e,H,K=shifts(w*w,r,l)
    G=1+(e[2]*d[1]*d[2]+e[2]*e[1]*d[2])/N
    T=Ring((s*s-s+1)**4*(2*s*s+3*s+2)**2,
           (1+s)**2*(2*s-1)*(2-s)*(2*s*s+s+2))
    J0=Ring(16*(s+1)**2,(2*s-1)*(2-s))*(G*T/108)**3
    Z=Poly({(1,0):1});x=Poly({(0,1):1});y=Poly({(0,0):1})
    C=[Z+(w**(2*i))*x+(w**i)*y for i in range(3)]
    L=[l*C[i-2]+r*C[i-1] for i in range(3)]
    X=s*Y
    J1=1+Ring(2-s,s*(2*s-1))
    tz=(1+s**3)*(1-1/c);tx=(a-1)*J1*X**2;ty=(b-1)*J1*X
    T0=tz*Z+tx*x+ty*y
    n=Poly({(0,0):1})
    for i in range(3):
        z=X*w**(2*i)
        n=n*(T0+(1+s**3+J1*(z+z*z)-tz)*C[i])
    Q=C[1]*(L[0]+h*C[0])+k*C[0]*C[2]
    Qbar=C[2]*(L[0]+H*C[0])+K*C[0]*C[1]
    U=(n*L[0]*C[0]**2*C[1]*C[2]).reduce()
    V=(L[1]*C[2]*Q**3).reduce();W=(L[2]*C[1]*Qbar**3).reduce()
    # Test fixed 2x2 minor for invertibility in the function field.
    i,j=0,1
    P=det(U,W,i,j);Q=det(V,U,i,j);R=det(V,W,i,j)
    assert R
    assert all(not (R*u-P*v-Q*w) for u,v,w in zip(U,V,W))
    assert not (P*Q-J0*R*R)
if __name__=='__main__':
    n=int(argv[1]) if len(argv)>1 else 521
    for s in range(3,n+3):
        test(s)
        if (s-2)%50==0:print(s-2,'integer specializations',flush=True)
    print(n,'exact specializations, six independent basis coefficients at each.')
