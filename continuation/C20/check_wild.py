"""Independent p-adic spot checks of central.md and wild.md for the quartic family.
Standard Python. K=Q3(r,U,lambda), r^2=5, U=Y lambda^3, lambda^2=-3.
Compute F_{x0} by reducing its formula in the cubic algebra R^3=V.
This is a consistency check of formulas, not a substitute for the proof.
"""
from itertools import product
from functools import lru_cache
from sys import argv

PREC=int(argv[1]) if len(argv)>1 else 17
j=int(argv[2]) if len(argv)>2 else 0
M=3**PREC
ZERO=(0,0,0,0)
ONE=(1,0,0,0)
# U²=−27(1−s³)²−(9+r)³s³/16, s=(1+r)(1+jr)/(2(1−jr)).
def quadratic(A,B):
    x,y=A;u,v=B
    return ((x*u+5*y*v)%M,(x*v+y*u)%M)
def cubed(A):
    return quadratic(quadratic(A,A),A)
s0=quadratic(quadratic((1,j),(1,j)),(1,1))
s0=quadratic(s0,(pow(2*(1-5*j*j),-1,M),0))
a=cubed(s0)
d=(1-a[0],-a[1])
a0,a1=[(-27*u-pow(16,-1,M)*v)%M for u,v in zip(quadratic(d,d),quadratic(cubed((9,1)),a))]
if j==0:assert a0==-695*pow(2,-1,M)%M and a1==(-139)%M
def add(a,b):
    return tuple((x+y)%M for x,y in zip(a,b))
def mul(a,b):
    x,y,z,t=a
    c,d,e,f=b
    m=z*e+5*t*f
    n=z*f+t*e
    return ((x*c+5*y*d+a0*m+5*a1*n)%M,(x*d+y*c+a1*m+a0*n)%M,
            (x*e+5*y*f+z*c+5*t*d)%M,(x*f+y*e+z*d+t*c)%M)
def scalar(a,n):
    return tuple((i*n)%M for i in a)
def times(a,b,c,d):
    return add(mul(a,c),scalar(mul(b,d),-3)),add(mul(a,d),mul(b,c))
def mod3(a):
    return tuple(i%3 for i in a)
@lru_cache(None)
def inverse_base(a):
    x=ONE
    for i in range(79):x=mul(x,a)
    return mod3(x)
class K:
    def __init__(self,a,b=ZERO,v=0):
        if type(a)==int:a=(a%M,0,0,0)
        while mod3(a)==ZERO:
            if a==b==ZERO:
                v=10000
                break
            a,b=b,tuple((-i//3)%M for i in a)
            v+=1
        self.a,self.b,self.v=a,b,v
    def __repr__(self):
        return str((self.v,self.res() if self.v>=0 else self.a))
    def res(self):
        assert self.v>=0
        return mod3(self.a) if self.v==0 else ZERO
    def __add__(self,other):
        if type(other)==int:other=K(other)
        if self.v>other.v:return other+self
        d=other.v-self.v
        if d>=2*PREC:return self
        a,b=other.a,other.b
        if d%2:a,b=scalar(b,-3),a
        n=(-3)**(d//2)
        return K(add(self.a,scalar(a,n)),add(self.b,scalar(b,n)),self.v)
    __radd__=__add__
    def __neg__(self):return K(scalar(self.a,-1),scalar(self.b,-1),self.v)
    def __sub__(self,other):return self+-other
    def __rsub__(self,other):return other+(-self)
    def __mul__(self,other):
        if type(other)==int:other=K(other)
        if not isinstance(other,K):return NotImplemented
        return K(*times(self.a,self.b,other.a,other.b),self.v+other.v)
    __rmul__=__mul__
    def inv(self):
        assert self.v<100
        a,b=inverse_base(mod3(self.a)),ZERO
        i=1
        while i<2*PREC:
            x,y=times(self.a,self.b,a,b)
            a,b=times(a,b,add((2,0,0,0),scalar(x,-1)),scalar(y,-1))
            i*=2
        return K(a,b,-self.v)
    def __truediv__(self,other):
        if type(other)==int:other=K(other)
        return self*other.inv()
    def __rtruediv__(self,other):return self.inv()*other
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        z=K(1); x=self
        while n:
            if n%2:z=z*x
            n//=2
            if n:x=x*x
        return z

L=K(ONE,v=1)
zeta=(L-1)/2
r=K((0,1,0,0))
Y=K((0,0,1,0))/L**3
s=(1+r)*(1+j*r)/(2*(1-j*r))
x=(1+s**3+Y)/2
y=(1-s**3+Y)/2
assert (Y*Y-(1-s**3)**2-4*s**3*((r+9)/12)**3).v>12
assert (zeta**3-1).v>15
units=[K(z) for z in product(range(3),repeat=4)]
def cube(a):
    assert a.v%3==0
    b=K(a.a,a.b)
    z=b**27
    d=(b/z**3-1)/L**3
    t=next(c for c in units if (c**3-c-d).v>0)
    for i in range(5):
        t=t-(t**3-t-L*t*t-d)/(3*t*t-1-2*L*t)
    val=K(ONE,v=a.v//3)*z*(1+L*t)
    assert (val**3/a-1).v>15
    return val

@lru_cache(None)
def teich(z):
    return K(z)**(81**6)
def kum(a):
    ans=[a.v%3]
    b=K(a.a,a.b)
    b=b/teich(b.res())
    for i in (1,2):
        g=((b-1)/L**i).res()
        ans+=list(g)
        for j,u in enumerate(g):
            if u:b=b/(1+L**i*K(tuple(int(k==j) for k in range(4))))**u
    t=(b-1)/L**3
    u=(t+t**3+t**9+t**27).res()
    assert u[1:]==(0,0,0)
    ans.append(u[0])
    return ans

alpha=cube(x/y)
beta=cube((x-1)/(y-1))
alpha=max([alpha*zeta**i for i in range(3)],key=lambda c:(c-beta).v)
Z=zeta
kappa=(Z**2*beta-alpha)/(Z**2*alpha-beta)*(Z**2-alpha)/(Z**2-beta)*((Z-alpha)/(Z-beta))**2
assert (alpha-beta).v==4
assert ((kappa-1)/L**3-s**3).v>=1
print("j",j,"precision",PREC,"central Kummer row",kum(kappa))
assert kum(kappa)[:-1]==[0]*9 and kum(kappa)[-1]

class Alg:
    def __init__(self,a,b=0,c=0):self.co=[K(i) if type(i)==int else i for i in (a,b,c)]
    def __add__(self,other):
        if not isinstance(other,Alg):other=Alg(other)
        return Alg(*[a+b for a,b in zip(self.co,other.co)])
    __radd__=__add__
    def __sub__(self,other):return self+(-1)*other
    def __mul__(self,other):
        if not isinstance(other,Alg):return Alg(*[a*other for a in self.co])
        a,b,c=self.co
        d,e,f=other.co
        return Alg(a*d+V*(b*f+c*e),a*e+b*d+V*c*f,a*f+b*e+c*d)
    __rmul__=__mul__
    def __pow__(self,n):
        a=Alg(1)
        for i in range(n):a=a*self
        return a
def cross(xx,yy):
    a=cube((yy-xx)/yy)
    b=cube(1-xx)
    c=cube(xx**2*yy)
    assert a.v==1 and b.v==-1
    def evaluate(t,W):
        global V
        V=(t-xx)/t
        R=Alg(0,1,0)
        def hi(T):
            def inv(k):
                return (T*T+T*k+k*k)*(1/(V-k**3))
            return (T-1)*inv(K(0))*inv(a)*inv(b)
        w=W*(V-1)/c
        assert (w**3/(V*(V-a**3)*(V-b**3)/(V-1))-1).v>=12
        U=hi(R)*w
        f=1+U+U*hi(R*Z)*w
        Q=f**3*(R-a)**2*(R-Z**2*a)*(R-b)**2*(R-Z**2*b)*(R-Z)**2*(R-Z**2)
        assert min(i.v for i in Q.co[1:])>9
        return Q.co[0].v
    return evaluate

F=cross(x,y);G=cross(1-y,1-x)
def rank(A):
    piv={}
    for row in A:
        for i in range(len(row)):
            a=row[i]
            if not a:continue
            if i not in piv:
                piv[i]=[(a*b)%3 for b in row]
                break
            row=[(b-a*c)%3 for b,c in zip(row,piv[i])]
    return len(piv)
def sample(xx,yy,i,t0,delta):
    if i==1:
        C=cube(xx*yy)
        def polynomial(t):return t*(t-1)*(1-t/xx)*(1-t/yy)
        def deriv(t):return (2*t-1)*(1-t/xx)*(1-t/yy)-t*(t-1)*(1/xx+1/yy-2*t/(xx*yy))
    else:
        C=cube(xx**4)
        def polynomial(t):return t*(t-1/xx)*(t-1)*(t-yy/xx)
        def deriv(t):return (2*t-1/xx)*(t-1)*(t-yy/xx)+t*(t-1/xx)*(2*t-1-yy/xx)
    special=(t0+1).v>0
    if special:t=-1+delta*L;w=K((-1)**i)
    else:t=t0;w=teich((polynomial(t0)**27).res())*(1+L*delta)
    for _ in range(5):t=t-(polynomial(t)-w**3)/deriv(t)
    assert (polynomial(t)-w**3).v>=15
    return t if i==1 else t*xx,C*w

rows=[]
counts={}
def test(blk,t0,delta,phase=0):
    if blk==2:
        d=x-y; t,W=sample(x/d,(x-1)/d,1,t0,delta)
        t,W=x-d*t,W*cube(d**4)
    else:t,W=sample(x,y,1 if blk==1 else 2,t0,delta)
    W=W*Z**phase
    assert (W**3/(t*(t-1)*(t-x)*(t-y))-1).v>12
    a=kum((t-x)*(t-y)/(t*(t-1)))
    b=kum((t-x)/(t-y))
    c=kum(t/(t-1))
    assert a[0]==b[0]==c[0]==0
    f,g=F(t,W),G(1-t,W)
    counts[blk,f,g]=counts.get((blk,f,g),0)+1
    rows.append(a+b+c+[(f+g)%3])
    if blk<=2:assert (f+g)%3==0
for blk in [1,2,3]:
    for u in units[1:10]:
        for delta in [K(0),K((0,1,0,0))]:
            test(blk,u,delta)
    for delta in [-1,1]:
        for phase in range(3):
            test(blk,K(-1),delta,phase)
rr=rank([a[:30] for a in rows])
ee=rank([a[:10] for a in rows])
em=rank([a[:10]+a[30:] for a in rows])
print("sample points",len(rows),"full / middle / augmented middle ranks",rr,ee,em)
print("cross valuation counts by region",sorted(counts.items()))
assert (rr,ee,em)==(15,5,5)
