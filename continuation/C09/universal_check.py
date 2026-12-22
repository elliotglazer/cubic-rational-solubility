"""Check the local cochain comparison on explicit skew Hermitian examples."""
from random import Random
from itertools import product

random = Random(9173)
class O:
    """Integers in Z_3[lambda]/lambda^3, represented by even and odd parts."""
    __slots__ = ('e', 'o')
    def __init__(self,e=0,o=0):
        self.e,self.o=e%9,o%3
    def __add__(self,b):
        if not isinstance(b,O): b=O(b)
        return O(self.e+b.e,self.o+b.o)
    __radd__=__add__
    def __neg__(self):
        return O(-self.e,-self.o)
    def __sub__(self,b):
        return self+(-b)
    def __rsub__(self,b):
        return b+(-self)
    def __mul__(self,b):
        if not isinstance(b,O): b=O(b)
        return O(self.e*b.e-3*self.o*b.o,self.e*b.o+self.o*b.e)
    __rmul__=__mul__
    def bar(self):
        return O(self.e,-self.o)
    def coeff2(self):
        assert self.e%3==0
        return (-self.e//3)%3
    def divide(self):
        return O(self.o,self.coeff2())

half=5
lam=O(0,1)
def unit(t): return O(1-3*half*t*t,t)
def add(*vs): return [sum(x) for x in zip(*vs)]
def mul(t,v): return [t*x for x in v]
def sub(v,w): return add(v,mul(-1,w))
def H(x,y):
    # Order h,z,y,b,b*
    return sum(x[i]*y[j].bar()*u for i,j,u in ((0,1,-1),(1,0,-1),(2,2,-1),(3,4,1),(4,3,1)))
def beta(x,y): return H(x,y).e%3
def P(x): return [O(),-x[2],x[0],O(),O()]
def N(x): return [O(),-x[4],O(),-x[0],O()]
c=[O(),O(),O(),O(),O(1)]
def action(d,theta,tau):
    def R(x):
        return mul(unit(tau),add(x,mul(d,P(x)),mul(theta,N(x)),mul(half*d*d,P(P(x)))))
    return R
def commute(R,S):
    return lambda x:R(S(x))
def eta(d,t): return [O(),O(-d*t),O(t),O(d),O(d)]
def vector():
    return [O(random.randrange(9), random.randrange(3)) for _ in range(5)]
def K(x,z,a,b):
    return H(x,P(z))-H(x,sub(b,a))+H(sub(a,c),z)
def y0(x,R):
    yc=[u.divide() for u in sub(P(x),sub(R(c),c))]
    a=-(H(x,c)+half*H(x,P(x))).o-beta(x,yc)
    return a,yc
def linear(x): return -half*beta(x,x)
def correction(x,R,s):
    a,Y=y0(x,R)
    return s*(a+H(x,c).o)+half*s*s*beta(x,c)

def test(d,e,m,n,t,u,s,r):
    R,S=action(d,m,t),action(e,n,u)
    RS=commute(R,S)
    x=add(eta(d,m),mul(lam,vector()))
    y=add(eta(e,n),mul(lam,vector()))
    z=R(y)
    xy=add(x,z,[O(),O(0,random.randrange(3)),O(),O(),O()])
    p,rho=vector(),vector()
    q=R(rho)
    # Change the twists independently, varying both unknown last digits.
    xx=add(mul(unit(s),sub(x,mul(lam,p))),mul(3,vector()))
    yy=add(mul(unit(r),sub(y,mul(lam,rho))),mul(3,vector()))
    RR,SS=action(d,m,t+s),action(e,n,u+r)
    zz=RR(yy)
    a,Y=y0(x,R)
    b,Z=y0(y,S)
    assert (a+b-y0(xy,RS)[0]-beta(x,R(Z)))%3==0
    lhs=(K(xx,zz,RR(c),RR(SS(c)))-K(x,z,R(c),RS(c))).coeff2()
    # g U_h = (r, q+r*x)
    w=add(q,mul(r,x))
    omega=s*beta(c,w)-r*beta(c,p)+beta(P(p),w)
    dual=s*(b-beta(x,R(Z)))+beta(p,R(Z))-r*a-beta(Y,w)
    coboundary=correction(x,R,s)+correction(y,S,r)-correction(xy,RS,s+r)
    assert (lhs-omega-dual-coboundary)%3==0
    # Linear tests on J and the norm-one B target.
    for project, form, residual in [
        (lambda v:v,H,beta),
        (lambda v:v[4],lambda a,b:a*b.bar(),lambda a,b:a.e*b.e%3)]:
        v,h,l,k,iv,iw,j,jh=map(project,(x,y,z,xy,xx,zz,p,w))
        linear_y=lambda v:-half*residual(v,v)
        lhs=(form(iv,iw)-form(v,l)).o
        dual=s*(linear_y(h)-residual(v,l))+residual(j,l)-r*linear_y(v)-residual(v,jh)
        coboundary=s*linear_y(v)+r*linear_y(h)-(s+r)*linear_y(k)
        assert (lhs+dual+coboundary)%3==0

for digits in product(range(3),repeat=8):
    test(*digits)
print("All three comparisons hold for all 6561 scalar tuples with sampled corrections.")
