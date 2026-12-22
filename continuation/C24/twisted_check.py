"""Check the positive-group identities in C24/twisted.md modulo lambda^3.
Finite ring calculations, not tests of Selmer membership or global duality.
"""
from dataclasses import dataclass
from itertools import product
from random import Random

# a+b lambda modulo lambda^3, lambda^2=-3
def add(*xs):
    return tuple(sum(x[i] for x in xs)%m for i,m in enumerate((9,3)))
def neg(z):
    return ((-z[0])%9,(-z[1])%3)
def bar(z):
    return (z[0],(-z[1])%3)
def mul(*xs):
    a,b=1,0
    for c,d in xs:
        a,b=(a*c-3*b*d)%9,(a*d+b*c)%3
    return a,b
def digits(x,y=0,z=0):
    return ((x-3*z)%9,y%3)
def scalar(t,mu):
    return digits(1,t,mu+2*t*t)
@dataclass(frozen=True)
class G:
    d:int; t:int; th:int; mu:int; m:int; u:int; x:int; j:int
    @property
    def a(self): return (self.d*self.th-self.x)%3
    @property
    def q(self): return (self.m-self.d*self.th)%3
    @property
    def w(self): return (self.j-self.d*(self.q-self.x))%3
    @property
    def nu(self):
        z=mul(scalar(self.t-self.d,self.mu),bar(scalar(self.t,self.mu)))
        assert z==digits(1,-self.d,2*self.mu+2*self.d*self.d)
        return z
    def __mul__(g,h):
        d,t,th,mu=g.d,g.t,g.th,g.mu
        dj=th*h.u+d*h.x-(g.m-(t-d)*th)*h.d+t*d*h.th+t*h.d*h.th
        return G((d+h.d)%3,(t+h.t)%3,(th+h.th)%3,(mu+h.mu)%3,
                (g.m+h.m-th*h.d+d*h.th)%3,(g.u+h.u+t*h.d)%3,
                (g.x+h.x+t*h.th+th*h.d)%3,(g.j+h.j-dj)%3)

def check(g,h):
    z=g*h
    assert (g.q+h.q-z.q+g.th*h.d)%3==0
    assert (g.a+h.a-z.a-(g.t-g.d)*h.th)%3==0
    C=mul(digits(-g.th,g.a),bar(mul(scalar(g.t,g.mu),digits(h.d,h.u))))
    q=lambda g:digits(g.q,g.w)
    cob=add(q(g),mul(g.nu,q(h)),neg(q(z)))
    r=add(C,neg(cob))
    assert r[0]%3==r[1]==0
    # Changing j by an additive character modifies the local comparison
    # by d(g) * delta_j(h) in the lambda^2 coefficient.
    for dz in (1,2):
        delta=add(mul(g.nu,digits(0,dz)),neg(digits(0,dz)))
        assert neg(delta)==digits(0,0,g.d*dz)
    return r

def test_digits():
    count=0
    for d,t,th,m,u,x,dd,tt,hh,mm in product(range(3),repeat=10):
        g=G(d,t,th,x,m,u,x,0)
        h=G(dd,tt,hh,m,mm,x,u,1)
        check(g,h)
        count+=1
    print('Reduced digit and j displacement checks:',count)

def test_closed():
    rng=Random(9182)
    rnd=lambda:G(*(rng.randrange(3) for _ in range(8)))
    def lift(g):
        return digits(-g.th,g.a,rng.randrange(3)),digits(g.d,g.u,rng.randrange(3))
    count=0
    for _ in range(5000):
        g,h,k=rnd(),rnd(),rnd()
        gh,hk=g*h,h*k
        assert (gh*k)==(g*hk)
        assert mul(g.nu,h.nu)==gh.nu
        yg,dg=lift(g); yh,dh=lift(h); yk,dk=lift(k)
        ygh=add(yg,mul(scalar(g.t-g.d,g.mu),yh))
        dhk=add(dh,mul(scalar(h.t,h.mu),dk))
        def cup(a,b,y,d):
            return mul(y,bar(mul(scalar(a.t,a.mu),d)))
        def I(a,b,y,d):
            q=lambda x:digits(x.q,x.w)
            corr=add(q(a),mul(a.nu,q(b)),neg(q(a*b)))
            z=add(cup(a,b,y,d),neg(corr))
            assert z[0]%3==z[1]==0
            return (-z[0]//3)%3
        assert (I(h,k,yh,dk)-I(gh,k,ygh,dk)+I(g,hk,yg,dhk)-I(g,h,yg,dh))%3==0
        for c in range(3):
            moved=lambda x:G(x.d,x.t,x.th,x.mu,x.m,(x.u-c*x.d)%3,
                             (x.x-c*x.th)%3,(x.j+c*x.d*x.th)%3)
            a,b=moved(g),moved(h)
            assert a.q==g.q and a.w==g.w and a*b==moved(gh)
            r=scalar(-c,0)
            assert I(a,b,mul(r,yg),mul(r,dh))==I(g,h,yg,dh)
        count+=1
    print('Full cocycle and all three frame choices:',count,'random triples')

if __name__=='__main__':
    test_digits()
    test_closed()
