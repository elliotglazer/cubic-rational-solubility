"""Exploratory δ-adic arithmetic for C14/linking.md, with δ=ζ−ζ²."""
from itertools import product
from collections import defaultdict, Counter
import sys

N=100
mod=3**N
inf=2*N
class K:
    __slots__=('a','b','v')
    def __init__(self,a=0,b=0,v=0):
        if type(a) is K:
            self.a,self.b,self.v=a.a,a.b,a.v
            return
        a,b=a%mod,b%mod
        if a==b==0 or v>=inf:
            self.a=self.b=0
            self.v=inf
            return
        while a%3==0:
            a,b=b,-a//3
            v+=1
        self.a,self.b,self.v=a%mod,b%mod,v
    def __add__(self,y):
        if type(y) is L:return NotImplemented
        if type(y) is not K:y=K(y)
        if self.v>y.v:return y+self
        diff=y.v-self.v
        if diff>=inf:return self
        a,b=y.a,y.b
        if diff%2:a,b=-3*b,a
        h=(-3)**(diff//2)
        return K(self.a+h*a,self.b+h*b,self.v)
    __radd__=__add__
    def __neg__(self):
        return K(-self.a,-self.b,self.v)
    def __sub__(self,y):
        return self+-y
    def __rsub__(self,y):
        return -self+y
    def __mul__(self,y):
        if type(y) is L:return NotImplemented
        if type(y) is not K:y=K(y)
        return K(self.a*y.a-3*self.b*y.b,self.b*y.a+self.a*y.b,self.v+y.v)
    __rmul__=__mul__
    def inv(self):
        assert self.v<inf, self
        a,b=self.a,self.b
        t=pow(a*a+3*b*b,-1,mod)
        return K(a*t,-b*t,-self.v)
    def __truediv__(self,y):
        if type(y) is L:return NotImplemented
        if type(y) is not K:y=K(y)
        return self*y.inv()
    def __rtruediv__(self,y):
        return y*self.inv()
    def __pow__(self,n):
        if n==0:return K(1)
        if n<0:return self.inv()**(-n)
        if n==1:return self
        x=self**(n//2)
        return (x*x)*self if n%2 else x*x
    def __repr__(self):
        return "δ^%s(%s+%sδ)"%(self.v,self.a%729,self.b%729)
    def cl(self):
        assert self.v<inf
        x=K(self.a,self.b)
        if self.a%3==2:x=-x
        j=(-x.b)%3
        t=x*z**(-j)
        assert t.b%3==0
        c=((t.a-1)//3)%3
        r=(-t.b//3)%3
        assert (x-z**j*4**c*(1+d**3*r)).v>=4
        return self.v%3,j,c,r
    def root(self):
        assert not any(self.cl()), self
        a=K(self.a,self.b)
        x=K(1 if self.a%3==1 else -1)
        for i in range(7):
            x=(2*x+a/x**2)/3
        t=x*d**(self.v//3)
        assert (t**3-self).v>=100, (t,t**3,self)
        return t

class L:
    __slots__=('a','b','c')
    def __init__(self,a=0,b=0,c=0):
        if type(a) is L:
            self.a,self.b,self.c=a.a,a.b,a.c
            return
        self.a,self.b,self.c=K(a),K(b),K(c)
    def __add__(self,y):
        if type(y) is not L:y=L(y)
        return L(self.a+y.a,self.b+y.b,self.c+y.c)
    __radd__=__add__
    def __neg__(self):return L(-self.a,-self.b,-self.c)
    def __sub__(self,y):return self+-y
    def __rsub__(self,y):return y+-self
    def __mul__(self,y):
        if type(y) is not L:return L(self.a*y,self.b*y,self.c*y)
        a,b,c=self.a,self.b,self.c
        x,y,t=y.a,y.b,y.c
        return L(a*x+R*(b*t+c*y),a*y+b*x+R*c*t,a*t+b*y+c*x)
    __rmul__=__mul__
    def fixed(self):
        assert min(self.b.v,self.c.v)>65,(self,self.b.v,self.c.v)
        return self.a
    def s(self):return L(self.a,z*self.b,z**2*self.c)
    def inv(self):
        h=self.s()*self.s().s()
        return h*(self*h).fixed().inv()
    def __truediv__(self,y):
        if type(y) in (L,K):return self*y.inv()
        return self*K(y).inv()
    def __rtruediv__(self,y):return self.inv()*y
    def __pow__(self,n):
        if n==0:return L(1)
        if n<0:return self.inv()**(-n)
        if n==1:return self
        x=self**(n//2)
        return (x*x)*self if n%2 else x*x
    def __repr__(self):return f'({self.a},{self.b},{self.c})'
    def val(self):return min(self.a.v,self.b.v,self.c.v)
    def cl(self):return self.fixed().cl()

d=K(0,1)
z=(d-1)/2
def cls(x):return K(x).cl()
def pair(x,y):
    vx,jx,cx,rx=x
    vy,jy,cy,ry=y
    return (jx*cy-cx*jy-rx*vy+vx*ry)%3
def rat(s):return s.a%9,s.b%9,s.v
def value(s,u,verbose=False):
    global R
    D0,D1,D2=[u-z**j*s for j in range(3)]
    E0,E1,E2=[u*s-z**j for j in range(3)]
    S0,S1,S2=[s+z**j for j in range(3)]
    W=(u**3-s**3)*(u**3*s**3-1)/(u**3*(1+s**3)**2)
    if any(W.cl()):return
    w=W.root()
    psi=3*(s+1)*(u-s)*(u*s-1)/(u*u-u+1)
    rho=(1+u**3)/(1+s**3)
    b=D1*E1*(u+z)/(D2*E2*(u+z**2))
    B=z*D1*E2*S2/(D2*E1*S1)
    R=(u**3-s**3)/(u**3*s**3-1)
    if any(B.cl()):return
    if pair(R.cl(),psi.cl()):return
    q=B.root()
    withp=any(R.cl())
    p=L(0,1) if withp else R.root()
    if verbose:print('R,q,w,psi',R,q,w,psi)
    slots=[(p*(z*u*s-1)/(u-z*s),1),(p*E0/D0,-1),(q*p*E1/D1,1),
        (q*p*z*E1*E0*S1/(u*w*(1+s**3)),-1),
        (q*D2*E1*S1/(u*w*(1+s**3)),1),(q,-1)]
    X=K(1)
    C=R
    P=p
    for i,(x,e) in enumerate(slots):
        X*=((1-z*x)/(1-z**2*x))**e
        if i<4 and withp:
            C*=(1-x**3).fixed()**e
            P*=(1-z**2*x)**e
    if withp:
        D=P/C.root()
        assert (D*D.s()*D.s().s()-1).val()>=70
        assert (X.s()/X-D**3).val()>=70
        vec=[1+t/D+t**2/(D*D.s()) for t in [1,z,z**2]]
        Z=min(vec,key=lambda x:x.val())
        X=(X/(Z**3)).fixed()
    if verbose:print('alpha,b,psi,rho,X,pair', R.cl(),b.cl(),psi.cl(),rho.cl(),X.cl(),pair(X.cl(),psi.cl()))
    return (R.cl(),b.cl(),psi.cl(),rho.cl(),X.cl(),pair(X.cl(),psi.cl()),pair(z.cl(),psi.cl()))

def sample(kmax=15,reps=4):
    ds=defaultdict(Counter)
    for k in range(2,kmax+1,2):
        for l in range(3,kmax+1,2):
            for sg,ug in product([0,1,-1],[1,-1]):
                for i,j in product([n for n in range(1,reps+1) if n%3],repeat=2):
                    s=K(sg)+i*d**k
                    u=ug*(1+j*d**l)/(1-j*d**l)
                    x=value(s,u)
                    if x is None:continue
                    al,b,psi,rho,X,h,a=x
                    ds[(sg,ug,k,l)][(al[1],al[3],psi[0],psi[2],X[1],X[3],h,a)]+=1
    return ds
if __name__=='__main__':
    ds=sample(*[int(x) for x in sys.argv[1:]])
    for k,v in sorted(ds.items()):
        print(k,dict(v))
