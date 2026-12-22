"""Small exact arithmetic over the rational function field Q(s)."""
from fractions import Fraction as F
from math import lcm,gcd
from functools import reduce

class Poly(tuple):
    def __new__(cls,l):
        if isinstance(l,(int,F)):l=[l]
        n=len(l)
        while n and not l[n-1]:n-=1
        return super().__new__(cls,tuple(l[:n]))
    def __neg__(self):
        return Poly([-x for x in self])
    def __add__(self,o):
        o=Poly(o)
        return Poly([a+b for a,b in zip(self,o)]+list(self[len(o):])+list(o[len(self):]))
    __radd__=__add__
    def __sub__(self,o):
        return self+(-o)
    def __rsub__(self,o):
        return (-self)+o
    def __mul__(self,o):
        o=Poly(o)
        l=[0]*(len(self)+len(o))
        for i,a in enumerate(self):
            for j,b in enumerate(o):l[i+j]+=a*b
        return Poly(l)
    __rmul__=__mul__
    def __divmod__(self,o):
        o=Poly(o);n,m=len(self),len(o)
        if not m:raise ValueError
        a=list(self)
        q=[0]*(n-m+1)
        for i in range(n-m,-1,-1):
            k=F(a[i+m-1],o[-1])
            q[i]=k
            for j,b in enumerate(o):a[i+j]-=k*b
        return Poly(q),Poly(a)
    def div(self,o):
        q,r=divmod(self,o)
        assert not r
        return q
    def __call__(self,z):
        y=0
        for c in self[::-1]:y=y*z+c
        return y
    def content(self):
        D=lcm(*(F(x).denominator for x in self))
        return F(gcd(*(int(x*D) for x in self)),D) if self else 0
    def primitive(self):
        return self.div(self.content()) if self else self
    def gcd(self,o):
        a,b=self,o
        while b:a,b=b,divmod(a,b)[1].primitive()
        return a.primitive()
    def integral(self,d):
        return Poly([int(x*d) for x in self])

class Rat:
    def __init__(self,n,d=1):
        if isinstance(n,Rat):
            self.n=n.n;self.d=n.d;return
        n,d=Poly(n),Poly(d)
        if not d:raise ValueError
        g=n.gcd(d)
        n,d=n.div(g),d.div(g)
        D=lcm(*(x.denominator for x in n+d[:0]),*(x.denominator for x in d))
        G=gcd(*(int(x*D) for x in list(n)+list(d)))
        if d[-1]<0:D=-D
        self.n=n.integral(F(D,G))
        self.d=d.integral(F(D,G))
    def __repr__(self):
        return str(self.n)+'/'+str(self.d)
    def __bool__(self):
        return bool(self.n)
    def __neg__(self):
        return Rat(-self.n,self.d)
    def __add__(self,o):
        o=Rat(o)
        return Rat(self.n*o.d+self.d*o.n,self.d*o.d)
    __radd__=__add__
    def __sub__(self,o):return self+(-o)
    def __rsub__(self,o):return (-self)+o
    def __mul__(self,o):
        o=Rat(o)
        return Rat(self.n*o.n,self.d*o.d)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=Rat(o)
        return Rat(self.n*o.d,self.d*o.n)
    def __rtruediv__(self,o):return Rat(o)/self
    def __pow__(self,i):
        if i<0:return (1/self)**(-i)
        z=Rat(1)
        for _ in range(i):z=z*self
        return z
    def __eq__(self,o):
        o=Rat(o)
        return self.n==o.n and self.d==o.d
    def __call__(self,z):return F(self.n(z),self.d(z))
    def simplified(self):
        def decomp(x):
            if not x:return [(0,1)]
            vals=[]
            for label,f in factors.items():
                k=0
                while True:
                    u,r=divmod(x,f.n)
                    if r:break
                    k+=1;x=u
                if k:vals.append((label,k))
            if x!=Poly(1):vals.append((tuple(int(y) for y in x),1))
            return vals
        return decomp(self.n),decomp(self.d)
s=Rat([0,1])
factors={'s':s,'s−1':s-1,'s+1':s+1,'2s−1':2*s-1,'s−2':s-2,'F':s**2+2*s+4,'G':4*s**2+2*s+1,'J':2*s**2+3*s+2,'E':s**2-s+1,'I':s**2+1}
