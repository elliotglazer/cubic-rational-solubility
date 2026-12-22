# F=Q_3(a), a^4=-3. D=F(d), d=(z-1)/a, z^3=C. Integer local arithmetic.
import localram
from itertools import product
MOD=3**19
def v3(r):
    if not r:return 100
    v=0
    while r%3==0:v+=1;r//=3
    return v
class F(tuple):
    def __new__(cls,*u):
        return tuple.__new__(cls,tuple((u[i] if i<len(u) else 0)%MOD for i in range(4)))
    def __repr__(x):return str(tuple(i if 2*i<MOD else i-MOD for i in x))
    def __add__(x,y):
        if isinstance(y,int):y=F(y)
        if type(y)!=F:return NotImplemented
        return F(*(a+b for a,b in zip(x,y)))
    __radd__=__add__
    def __neg__(x):return F(*(-i for i in x))
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return (-x)+y
    def __mul__(u,l):
        if isinstance(l,int):return F(*(l*i for i in u))
        if type(l)!=F:return NotImplemented
        a,b,c,d=u;e,f,g,h=l
        return F(a*e-3*(b*h+c*g+d*f),a*f+b*e-3*(c*h+d*g),a*g+b*f+c*e-3*d*h,a*h+b*g+c*f+d*e)
    __rmul__=__mul__
    def __pow__(x,k):
        if k<0:return x.inv()**(-k)
        if k==0:return F(1)
        if k==1:return x
        y=x**(k//2)
        z=y*y
        return z if k%2==0 else z*x
    def val(x):return min(i+4*v3(a) for i,a in enumerate(x))
    def res(x):return x[0]%3
    def inv(x):
        assert x.res()
        b=F(x.res())
        for _ in range(7):b=b*(2-x*b)
        assert b*x==F(1)
        return b
    def div(x,j=1):
        for _ in range(j):
            assert x.res()==0
            x=F(x[1],x[2],x[3],-(x[0]//3))
        return x
    def cube_root(x):
        # unit cube, find root modulo a^29. Choose any root.
        assert x.val()==0
        for s in (-1,1):
            for i in (-1,0,1):
                y=F(s,i)
                if (x-y**3).val()>=7:
                    for n in range(3,30):
                        b=(x-y**3).div(n+4).res()
                        y=y-b*a**n
                        assert (x-y**3).val()>n+4,(n,b,x,y,(x-y**3).val())
                    return y
        raise ValueError(x)
a=F(0,1);pi=a*a
zeta=(pi-1)*F(2).inv()
beta=(1+3*pi)*(1-3*pi).inv()
e=1+a**5
C=4*e
g=(C-1).div(3)
assert g.val()==1
gu=g.div().inv()
class D(tuple):
    def __new__(cls,*x):
        return tuple.__new__(cls,tuple((F(x[i]) if isinstance(x[i],int) else x[i]) if i<len(x) else F(0) for i in range(3)))
    def __add__(x,y):
        if isinstance(y,(int,F)):y=D(y)
        return D(*(i+j for i,j in zip(x,y)))
    __radd__=__add__
    def __neg__(x):return D(*(-i for i in x))
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return (-x)+y
    def __mul__(x,y):
        if isinstance(y,(int,F)):return D(*(y*i for i in x))
        w=[F(0)]*5
        for i,b in enumerate(x):
            for j,h in enumerate(y):w[i+j]=w[i+j]+b*h
        for i in range(4,2,-1):
            w[i-3]+=g*w[i]
            w[i-2]+=a*a*w[i]
            w[i-1]+=a**3*w[i]
        return D(*w[:3])
    __rmul__=__mul__
    def __pow__(x,k):
        p=D(1)
        while k:
            if k%2:p=p*x
            x=x*x;k//=2
        return p
    def val(x):return min(3*b.val()+i for i,b in enumerate(x))
    def res(x):return x[0].res()
    def div(x,j=1):
        for _ in range(j):
            t=x[0].div()*gu
            x=D(x[1]-t*pi,x[2]-t*a**3,t)
        return x
    def inv(x):
        assert x.res()
        b=D(x.res())
        for _ in range(8):b=b*(2-x*b)
        assert b*x==D(1)
        return b
d=D(0,1);z=1+a*d
assert (z**3-C).val()>90
def cube(A,B,verbose=False):
    x,y=A.val(),B.val()
    if (x-y)%3:return False
    A=A.div(x);B=B.div(y)
    B=B*(1 if A.res()==B.res() else -1)
    for n in range(1,6):
        if (A-B).val()<3*n:break
        t=(A-B).div(3*n).res()*B.res()%3
        B=B*(1+t*d**n)**3
    if verbose:print('cube residual', (A-B).val())
    return (A-B).val()>18
def toR(H,Z):
    assert (Z**3+D(H*(1+H))).val()>70
    num=(zeta**2-zeta)*H+(1-zeta)-3*zeta*Z
    den=(zeta**2-1)*(-1-H)
    return num,den
def points(b,target):
    for r in (0,3,6):
        for u in localram.units:
            h=localram.mul(u,localram.power(localram.pi,r))
            h1=localram.shift(h)
            if h1 not in localram.cls:continue
            x=localram.cls[u];y=localram.cls[h1]
            if localram.add(x,y)!=b or target not in (y,localram.neg(y)): continue
            h=F(*u)*a**r
            H=-1-h
            sign=1 if target==y else -1
            k=1 if b[1]==1 else -1
            V=(-F(*u)*(1+h)*C**(-k)).cube_root()
            Z=z**(k%3)*C**(-1 if k<0 else 0)*a**(r//3)*V
            yield H,Z,sign
def lift(x):
    # representative of Kummer class in F
    b,t,k,r,h,j=x
    return a**b*4**t*zeta**k*beta**r*(1+a)**h*e**j
def productR(lst):
    A,B=D(1),D(1)
    for H,Z,sign in lst:
        X,Y=toR(H,Z)
        if sign>0:A=A*X;B=B*Y
        else:A=A*Y;B=B*X
    return A,B
if __name__=='__main__':
    c=(0,1,0,0,0,1)
    def lifts(target):
        return [next(points(b,target)) for b in (c,localram.neg(c))]
    for i,j in [(1,0),(1,2),(0,1)]:
        target=(0,0,0,i,0,j)
        try:P=lifts(target)
        except StopIteration:
            print('no simple lift',target);continue
        print('target',target,'points',P)
        A,B=productR(P)
        print('res',A.val(),B.val(),(A-B).val())
        print('Kummer image',[(s,t) for s,t in product(range(3),repeat=2) if cube(A,B*beta**s*e**t)])
