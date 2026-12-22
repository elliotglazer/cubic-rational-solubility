"""Finite identity checks for the integrated wild argument, using no external packages.
These test algebraic identities and small finite models, not arithmetic existence.
"""
from itertools import product

F = range(3)

def bas(n, zero=False):
    return [tuple(int(i == j) for j in range(n)) for i in range(n+int(zero))]

def add(x,y,c=1):
    return tuple((a+c*b)%3 for a,b in zip(x,y))

def scalar(x,c):
    return tuple(c*a%3 for a in x)

def beta(x,y):
    h,r,u,m,z=x
    H,R,U,M,Z=y
    return (-h*Z-z*H+r*U+u*R-m*M)%3

def gy(x,y):
    return (sum(a*b for a,b in zip(x,y))-2*x[3]*y[3])%3

def f(x):
    h,r,u,m,z=x
    return (h,h,-u%3,u,h)

def g(x):
    a,b,c,d,e=x
    return (0,(c+d)%3,0,0,(a+b+e)%3)

def P(x):
    h,r,u,m,z=x
    return (0,0,0,h,-m%3)

def rho(a,x):
    d,t,i=a
    h,r,u,m,z=x
    return tuple(e%3 for e in (i*h,i*(r-t*h),i*u,m+i*d*h,i*z-d*m-i*t*u+i*d*d*h))

def eta(a):
    d,t,_=a
    return (0,d,d,t,-d*t%3)

def prod(a,b):
    d,t,i=a
    u,v,j=b
    return ((d+i*u)%3,(t+v)%3,i*j)

def V(a,x):
    return (x[0],)+add(rho(a,x[1:]),eta(a),x[0])

def omega(x,y):
    return (x[0]*y[2]-y[0]*x[2]+beta(P(x[1:]),y[1:]))%3

def marked():
    gamma=list(product(F,F,(1,-1)))
    h,b,bs,y,z=bas(5)
    for a in gamma:
        assert P(eta(a))==add(scalar(rho(a,bs),a[2]),bs,-1)
        for u in gamma:
            assert eta(prod(a,u))==add(eta(a),rho(a,eta(u)))
            for x in bas(5):
                assert rho(prod(a,u),x)==rho(a,rho(u,x))
        for x,w in product(bas(5),repeat=2):
            assert beta(rho(a,x),rho(a,w))==beta(x,w)
            assert (gy(f(x),w)+beta(x,g(w)))%3==0
        for x,w in product(bas(6),repeat=2):
            assert (omega(V(a,x),V(a,w))-a[2]*omega(x,w))%3==0
    print("line action, mark, adjunction, skew alternating test on all 18 elements")

def moment():
    for X in product(F,repeat=3):
        s=sum(X)
        m=X[1]-X[2]
        for d,i in product(F,(1,-1)):
            Z=tuple(i*X[(i*(j-d))%3]%3 for j in F)
            assert (sum(Z)-i*s)%3==0
            assert (Z[1]-Z[2]-m-i*d*s)%3==0
    print("sum and moment on all 162 signed actions on vectors")

def frozen():
    count=0
    for o,p,q,a,b,c in product(F,F,F,(1,2),(1,2),F):
        # order o,p,q. Columns of Frobenius readings X_o, X_q, psi, Y_o.
        Xo=(o,a,-a%3)
        Xq=(b,(q-c-b)%3,c)
        psi=(o,(p-1)%3,q)
        Yo=(o,0,b)
        for r,t in product(F,repeat=2):
            graph=lambda x,y,z:(o*x%3,p*y%3,q*z%3)
            # Additive residues (r,0,t). The p residue is zero by psi.
            if add(scalar(Xo,r),Xq,t)==graph(r,0,t):
                assert r==t==0
            # Odd kernel is r psi + t Y_o, with equal p,q residues by X_o.
            # Y_o(p) is unconstrained, so vary it independently.
            for yp in F:
                if add(scalar(psi,r),(Yo[0],yp,Yo[2]),t)==graph(r+t,r,r):
                    assert r==t==0
        count+=1
    print("frozen scalar graph for",count,"profiles, all auxiliary odd readings")

def metric():
    Q=(1,1,0,0,1)
    R=(0,0,2,1,0)
    for s,t,k,v,q,u,a,p in product(F,repeat=8):
        S=(s,(s-t)%3,-k%3,k,(s+t)%3)
        m=(v,-q%3,u,0,q)
        shifted=add(add(m,Q,a),R,p)
        assert (gy(S,shifted)-s*v+t*q+k*u)%3==0
    print("terminal local metric contraction on all 6561 profiles")

# Abstract two-step law for the signed cochains in the terminal identity.
# Coordinates are d,theta,s,v,q,psi,h, P,A,B,Z and the sign.
sg=(-1,1,1,1,1,-1,-1,1,-1,-1,1)
def compose(x,y):
    d,t,s,v,q,r,h,p,a,b,z,i=x
    Y=tuple(c*(i if j<0 else 1) for c,j in zip(y,sg))
    D,T,S,V,Q,R,H=Y[:7]
    g=add(x[:11],Y)
    return g[:7]+add(g[7:],(d*R,r*S,-r*T,-s*V+t*Q+d*H))+(i*y[-1],)

def C(x,y):
    d,t,s,v,q,r,h,p,a,b,z,i=x
    D,T,S,V,Q,R,H,P,A,B,Z,j=y
    return (a*V+b*Q-r*Z+(p-r*d)*i*H)%3

def terminal():
    # The differential is trilinear after cancellation of the linear terms.
    elements=[x+(i,) for x in bas(11,True) for i in (1,-1)]
    for x,y,z in product(elements,repeat=3):
        xy,yz=compose(x,y),compose(y,z)
        assert compose(xy,z)==compose(x,yz)
        assert (x[-1]*C(y,z)-C(xy,z)+C(x,yz)-C(x,y))%3==0
    print("terminal closed cochain and associativity on",len(elements)**3,"signed basis triples")

if __name__=="__main__":
    marked()
    moment()
    frozen()
    metric()
    terminal()
