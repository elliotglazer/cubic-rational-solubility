from itertools import product
# F/Q3 tame, t^m=-3, m=14.
m=14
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
from extensions import monogenic, over, fix, isc
a=F(0,1)
d=m//2
pi=a**d
zeta=(pi-1)*F(2).inv()
C=1-a**16
depth=3*d
beta=(1+3*pi)*(1-3*pi).inv()
def small(V,C):
    f=-(V*(1+V))
    H=V**3
    for _ in range(8):
        r=H*(1+H)+C*f**3
        z=1+2*H
        j=z.val()
        assert r.val()>2*j
        H=H-r.div(j)*z.div(j).inv()
    assert (H*(1+H)+C*f**3).val()>80
    return H,f
def big(C):
    H=zeta
    for _ in range(8):
        r=H*(1+H)+C
        z=1+2*H;j=z.val()
        assert r.val()>2*j
        H=H-r.div(j)*z.div(j).inv()
    assert (H*(1+H)+C).val()>80
    return H,F(1)
def basis(C):
    yield 'ζ',big(C)
    for j in (2,1):yield 'j'+str(j),small(1+a**j,C)
    for k in (2,3,5,6,7):yield 'O'+str(k),small(-1+a**k,C)
def valcode(x,prime=a,ep=depth):
    x=x.div(3*(x.val()//3))
    if x.val():return (0,x.val()%3)
    y,n=fix(x,ep,prime)
    if n>ep:return ep+1,0
    return n,(x*y.inv()**3-1).div(n).res()
def row(d,h,expr=None,prime=a,ep=depth):
    if expr is None:expr=[1]
    n,b=valcode(h,prime,ep)
    while b and n in d:
        V,X,t=d[n]
        j=(-b*t)%3
        h=h*V**j
        expr=[(u+j*v)%3 for u,v in zip(expr,X)]
        n,b=valcode(h,prime,ep)
    if b:d[n]=h,expr,b
    return n,b,expr
def span(B,prime=a,ep=depth):
    d={}
    for i,h in enumerate(B):row(d,h,[int(i==j) for j in range(len(B))],prime,ep)
    return d
def conj(x):return F(*(v if i%2==0 else -v for i,v in enumerate(x)))
def normal(x,sign):return x*conj(x)**sign
def scalar():
    B=[]
    for i in [1,-1]:
        Y=list(basis(C**i))
        b=[x for l,(x,z) in Y]
        print('basis',i,[(l,valcode(x)) for l,(x,z) in Y])
        B.append(b)
        print('X,Y grades', [sorted(span([normal(h,sign) for h in b])) for sign in (1,-1)])
        assert len(span(b))==8
    b=B[0]+B[1]
    tot=span(b)
    print('total',sorted(tot))
    print('X,Y sum grades',[sorted(span([normal(h,sign) for h in b])) for sign in (1,-1)])
    for label,h in [('ζ',zeta),('β',beta),('7',F(7)),('C',C)]:
        print(label,row(tot.copy(),h,[0]*len(b)))
if __name__=='__main__':scalar()
