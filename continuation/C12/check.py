"""Exact arithmetic tests for the two conjugation signs and the rotation criterion."""
from fractions import Fraction as F
from random import Random
from itertools import product
gen=Random(8983)

class Q:
    # t*t = disc (use 1 for the split algebra, -3 for the field)
    disc=-3
    def __init__(self,r=0,i=0):
        self.r=F(r)
        self.i=F(i)
    @staticmethod
    def elem(x):
        return x if type(x) is Q else Q(x)
    def __eq__(self,y):
        y=Q.elem(y)
        return self.r==y.r and self.i==y.i
    def __neg__(self): return Q(-self.r,-self.i)
    def __add__(self,y):
        y=Q.elem(y)
        return Q(self.r+y.r,self.i+y.i)
    __radd__=__add__
    def __sub__(self,y): return self+(-y)
    def __rsub__(self,y): return -self+y
    def __mul__(self,y):
        y=Q.elem(y)
        return Q(self.r*y.r+self.disc*self.i*y.i,self.i*y.r+self.r*y.i)
    __rmul__=__mul__
    def bar(self):return Q(self.r,-self.i)
    def norm(self):return self.r**2-self.disc*self.i**2
    def __truediv__(self,y):
        y=Q.elem(y)
        return self*y.bar()*(1/y.norm())
    def __rtruediv__(self,y):return Q.elem(y)/self
    def __pow__(self,n):
        if n<0:return (1/self)**(-n)
        if not n:return Q(1)
        return self*(self**(n-1))
def nonzero():
    while True:
        v=Q(gen.randint(-4,4),gen.randint(-4,4))
        if v.norm():return v

def plus(A,B,s,q):
    U=q**3/(B*A)
    V=B*s**3/A
    R=U.i/V.i
    H=(V*U.bar()).i
    T=U.i*H/V.i**2
    x=s*q*R
    y=B*s**3*R**2
    assert T==R*U-R**2*V
    assert y*(y+A*T)==x**3
    assert y/y.bar()==(B/B.bar())*(s/s.bar())**3
    return x,y,T

def minus(A,B,s,q,l):
    U=q**3/(B*A)
    V=B*s**3/A
    D=U+V.bar()
    u=l*D
    t=(u/u.bar())**2
    x=u.norm()*s*q
    y=B*u.bar()**3*s**3*t
    T=l**3*D.norm()*(U.norm()-V.norm())
    assert T==u.norm()*(u.bar()*U-u*V)
    assert y*(y+A*T)==x**3
    assert y.norm()==B**2*(u.norm()*s.norm())**3
    return x,y,T
for disc in (-3,1):
    Q.disc=disc
    counts=[0,0]
    for trial in range(90):
        A=nonzero()
        B=nonzero()
        s=nonzero()
        q=nonzero()
        try:
            P=plus(A,B,s,q)
            if P[-1]==0: continue
            x,y,T=P
            s0=s*gen.randint(2,5)
            q0=x/s0
            t0=y/(B*s0**3)
            assert t0.i==0
            t0=t0.r
            assert plus(A,B,t0*s0,(q0/t0)/(1/t0))==P
            counts[0]+=1
        except ZeroDivisionError: pass
        try:
            B=Q(gen.randint(1,7))
            l=F(gen.randint(1,4))
            P=minus(A,B,s,q,l)
            if P[-1]==0:continue
            x,y,T=P
            h=(Uinput:=q**3/(B*A)+B*s.bar()**3/A.bar()).norm()*l**2*s.norm()
            C=y/B
            assert C.norm()==h**3
            s0=C/h
            q0=x/s0
            t0=C/s0**3
            assert t0.norm()==1
            s1=t0*s0
            q1=q0/t0
            r=1/t0
            u=1+r if r!=-1 else Q(0,1)
            assert u/u.bar()==r
            s2=s1/u.bar()
            q2=q1/u
            Din=q2**3/(B*A)+B*s2.bar()**3/A.bar()
            lin=u/Din
            assert lin.i==0
            assert minus(A,B,s2,q2,lin.r)==P
            counts[1]+=1
        except ZeroDivisionError: pass
    assert min(counts)>40
    print('quadratic algebra discriminant parameter',disc,'nondegenerate forward/inverse checks',counts)
count=0
for a,v1,v2,v3 in product(range(3),repeat=4):
    if (v2-v1+a*(v1+v2))%3:continue
    criterion=(v3==0 if a else (v1+v2)%3==0)
    middle=not any(x%3 for x in ((a-1)*v1,(a+1)*v2,a*v3))
    assert criterion==middle
    count+=1
print('rotation rows',count,'of 81 satisfy (5), (6) agrees on all of them')
