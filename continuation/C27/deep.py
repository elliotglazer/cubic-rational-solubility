from itertools import product
# F/Q3 tame, t^m=-3, m=10.
m=10
MOD=3**18
def vv(n):
    if n==0:return 100
    e=0
    while n%3==0:n//=3;e+=1
    return e
class F(tuple):
    def __new__(cls,*a):
        return tuple.__new__(cls,tuple((a[i] if i<len(a) else 0)%MOD for i in range(m)))
    def __add__(x,y):
        if isinstance(y,int):return F(x[0]+y,*x[1:])
        if type(y)!=F:return NotImplemented
        return F(*(i+j for i,j in zip(x,y)))
    __radd__=__add__
    def __neg__(x):return F(*(-i for i in x))
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return (-x)+y
    def __mul__(x,y):
        if isinstance(y,int):return F(*(y*i for i in x))
        if type(y)!=F:return NotImplemented
        w=[0]*(2*m)
        for i,b in enumerate(x):
            if not b:continue
            for j,c in enumerate(y):w[i+j]+=b*c
        return F(*(w[i]-3*w[i+m] for i in range(m)))
    __rmul__=__mul__
    def __pow__(x,k):
        if k<0:return x.inv()**(-k)
        if k==0:return F(1)
        if k==1:return x
        y=x**(k//2)
        z=y*y
        return z if k%2==0 else z*x
    def __repr__(x):return str(tuple(i if 2*i<MOD else i-MOD for i in x))
    def val(x):return min(i+m*vv(a) for i,a in enumerate(x))
    def res(x):return x[0]%3
    def inv(x):
        assert x.res()
        b=F(x.res())
        for _ in range(8):b=b*(2-x*b)
        assert b*x==F(1)
        return b
    def div(x,j=1):
        for _ in range(j):
            assert x.res()==0
            x=F(*x[1:],-(x[0]//3))
        return x
from monogenic import monogenic, over, fix, isc
a=F(0,1)
d=m//2
pi=a**d
zeta=(pi-1)*F(2).inv()
C=1+a**14
D,rho,Z=over(F,a,C,m)
assert (Z**3-C).val()>120
def cbrt(x):
    y,n=fix(x,3*d,a)
    assert n>3*d,(x,n)
    # lift to 40
    while (x-y**3).val()<45:
        n=(x-y**3).val()
        y=y-(x-y**3).div(n).res()*a**(n-m)
    return y
def root_point(H0,k):
    z0=1+a**k
    # H(H+1)+Z^3=0
    h=H0
    for i in range(7):
        b=h*(h+1)+z0**3
        assert b.val()>m
        h=h-b.div(d)*(2*h+1).div(d).inv()
    assert (h*(h+1)+z0**3).val()>35
    return h
def near_origin(k,sgn):
    x=a**k
    tau=C**sgn
    h=F(-1)
    for i in range(6):h=h-(h*(h+1)+tau*x**3)*(2*h+1).inv()
    return h,Z**sgn*x
def near_zeta(H0,sgn):
    h=H0*(1-sgn*a**3)**3
    x=cbrt(-h*(1+h)*C**(-sgn))
    return h,Z**sgn*x
def toR(H,z):
    assert (z**3+H*(1+H)).val()>95
    x=(zeta**2-zeta)*H+(1-zeta)-3*zeta*z
    y=(zeta**2-1)*(-1-H)
    return x,D(y)
def valcode(x,prime=rho,ep=45):
    x=x.div(3*(x.val()//3))
    if x.val():return (0,x.val()%3)
    y,n=fix(x,ep,prime)
    if n>ep:return ep+1,0
    return n,(x*y.inv()**3-1).div(n).res()
def divide(a,b,prime=rho):
    typ=type(prime)
    m,n=a.val(),b.val()
    return a.div(m)*b.div(n).inv()*prime**((m-n)%3)
def vectors():
    for i in (0,4):
        H0=zeta if i==0 else root_point(zeta,i)
        P=[near_zeta(H0,sgn) for sgn in (1,-1)]
        yield 'zeta'+str(i),H0,P
    for i in (1,3,4,5):
        P=[near_origin(i,s) for s in (1,-1)]
        yield 'O'+str(i),P[0][0],P
def update(Dict,expr,h):
    n,k=valcode(h)
    while k and n in Dict:
        V,X,t=Dict[n]
        b=(-k*t)%3
        expr=[(u+v*b)%3 for u,v in zip(expr,X)]
        h=h*V**b
        n,k=valcode(h)
    if k:Dict[n]=(h,expr,k)
    return n,k,expr
if __name__=='__main__':
    table={}
    L=list(vectors())
    for i,(name,h,P) in enumerate(L):
        expr=[int(j==i) for j in range(12)]
        print('L',name,valcode(h,a,15),update(table,expr,D(h)))
    for i,(name,h,P) in enumerate(L):
        expr=[int(j==6+i) for j in range(12)]
        bases=[toR(*x) for x in P]
        V=divide(bases[0][0]*bases[1][0],bases[0][1]*bases[1][1])
        print('δ',name,valcode(V),update(table,expr,V))
