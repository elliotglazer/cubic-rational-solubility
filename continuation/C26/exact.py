"""Exact rational-radical comparison of the compact coefficients and symmetric (1)."""
from fractions import Fraction as Q
from itertools import product
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,'../C10')
import compact as C

def ext(beta,gamma,deg):
 # x^2 = beta + gamma*x, or x^3=beta
 class E:
    def __init__(self,*v):
        self.v=tuple(v)+(0,)*(deg-len(v))
    def __add__(x,y):
        if not isinstance(y,E):y=E(y)
        return E(*(a+b for a,b in zip(x.v,y.v)))
    __radd__=__add__
    def __neg__(x):return E(*(-v for v in x.v))
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return y+(-x)
    def __mul__(x,y):
        if not isinstance(y,E):return E(*(a*y for a in x.v))
        if deg==2:
            a,b=x.v;c,d=y.v
            return E(a*c+b*d*beta,a*d+b*c+b*d*gamma)
        a,b,c=x.v;d,e,f=y.v
        return E(a*d+(b*f+c*e)*beta,a*e+b*d+c*f*beta,a*f+b*e+c*d)
    __rmul__=__mul__
    def __pow__(x,n):
        if n==0:return E(Q(1))
        if n<0:return (x.inv())**(-n)
        if n==1:return x
        t=x**(n//2)
        result=t*t
        if n%2:result=result*x
        return result
    def inv(x):
        if deg==2:
            a,b=x.v
            return E(a+b*gamma,-b)*(Q(1)/(a*(a+b*gamma)-b*b*beta))
        a,b,c=x.v
        return E(a*a-b*c*beta,c*c*beta-a*b,b*b-a*c)*(Q(1)/(a**3+beta*b**3+beta**2*c**3-3*a*b*c*beta))
    def __truediv__(x,y):
        if not isinstance(y,E):return x*(Q(1)/y)
        return x*y.inv()
    def __rtruediv__(x,y):return x.inv()*y
    def __bool__(x):return any(x.v)
    def __repr__(x):return str(x.v)
    def tr(x):return x.v[0]*3
    def adj(x):
        a,b,c=x.v
        return E(a*a-b*c*beta,c*c*beta-a*b,b*b-a*c)
    def norm(x):return (x*x.adj()).v[0]
 return E
def comparison(a,b):
    u=Q(a,b);v=u**3
    quadratic=ext(12*v-3,0,2)
    cyc=ext(-1,-1,2)
    D=cyc(quadratic(0,1));z=(1-D)/2
    o=cyc(0,1)
    t=(3+D)/(3-D);d=6*u/(3-D)
    w=o*(d-o**2*(t-1))/(d-o*(t-1))
    n=D/(3*u);K=2-z
    m=1+w+1/w;Z=1-3*v
    q0=(1-n)/((1+n+n*n)*t*t*z)
    r=z*(d/t)**3
    Et=ext(r,0,3);q=Et(0,1)
    p=(1-q-1/q)/3
    f=(w+1)/(w*w+w+1)
    x2=(p-w*f)/(p-f)*w*w
    assert not (x2.norm()-w**6)
    L=(-p*m+(m+1)/(w+1))*(1+p*m)/w
    scale=(1-n)*z/(q0**3*u*u*Z)
    assert q0 and m and r+1 and scale and L.norm() and x2.norm()
    alpha=u*q0*(1-z)
    beta=u/((1+n)*t)
    gamma=1/(3*(1-n*n))
    delta=9*u*(1+2*v+3*v*n**3)/(2*K**3*(1-n**3))
    eps=27*u*v*(1-v)/K**3
    assert alpha and beta and gamma and eps and D
    J=1+1/x2
    J3=(x2*J.adj()*w**3-4*x2*(x2+1))
    for X,Y,R,W in product(range(4),repeat=4):
        if X+Y+R+W!=3:continue
        val=C.value(u,X,Y,R,W)
        h=alpha*(X+D*Y);x=beta*(X-D*Y);y=gamma*R;f=delta*R+eps*W
        l=(x+(m+3)*y-f)/(m*(r+1));e=(r*(x+(m+3)*y)+f)/(m*(r+1))
        T=q*l+q**2*(e/r)+y
        B=L*T
        U=(x2*B**2).tr()
        H=h**3-3*h*(U+w**3*(J*B.adj()).tr())+3*((x2+1)*B).tr()*U+(J3*B**3).tr()+12*w**3*B.norm()
        assert not (H*scale-val),(a,b,X,Y,R,W,H*scale-val)
    print(a,b,'20 values matched exactly')
if __name__=='__main__':
    for a,b in [(-57,64),(-24,73),(-72,163),(-192,73)]:
        comparison(a,b)
