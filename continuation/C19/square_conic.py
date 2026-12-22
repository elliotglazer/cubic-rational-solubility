"""Check the projective conic identities over Gaussian rationals."""
from fractions import Fraction as F
from itertools import product

def mul(z, w):
    a, d = z
    b, c = w
    return (a * b - d * c, a * c + b * d)

def scale(a,z):
    return tuple(a * x for x in z)

def power(z,n):
    p=(1,0)
    for _ in range(n):
        p=mul(p,z)
    return p

def bar(z):
    return z[0],-z[1]

def norm(z):
    return mul(z,bar(z))[0]

def t(nu,w):
    a,d=w
    lo,hi=mul(nu,bar(w))[1],mul(nu,w)[1]
    return F(lo*hi*norm(w), 4*a*a*d*d*norm(nu)**2)

def check(b,w):
    i=(0,1)
    o=(1,1)
    a,d=w
    n=norm(w)
    m=norm(b)
    u=mul(b,w)
    A=mul(b,u)
    v=mul(o,u)
    if not all((*u,*A,*v,a,d)):
        return False
    y,x=u
    z,r=A
    p,q=v
    nb=mul(power(b,4),power(w,3))
    cases=[(b,u,-d*r,F(-d*r*n,4*x*x*y*y)),
           (mul(i,b),u,a*z,F(a*z*n,4*x*x*y*y)),
           (scale(F(1,4),mul(o,b)),v,-d*z,F(-8*d*z*n,p*p*q*q)),
           (scale(F(1,4),mul(bar(o),b)),v,-a*r,F(-8*a*r*n,p*p*q*q))]
    for nu,w1,_,raw in cases:
        assert t(nu,w1)==raw
    extended=F(2*z*r*x*y*p*q,a*a*d*d*m**8*n**4)
    assert t(nb,w)==extended
    sn=F(1)
    for nu,w1,_,raw in cases:
        sn*=raw
    assert sn/extended**2 == -F(m**16*n**12*a**6*d**6, x**6*y**6*p**6*q**6)
    # Quadratic interactions of the eight labels. Each 4-tuple
    # meets each distinct cluster pair exactly once in aggregate.
    rows=((0,2,4,5),(1,3,4,5),(0,3,6,7),(1,2,6,7))
    clusters=(0,0,1,1,2,2,2,2)
    for j,k in product(range(8),repeat=2):
        if clusters[j]!=clusters[k]:
            assert sum(j in row and k in row for row in rows)==1
    return True

if __name__=="__main__":
    n=sum(check((b,c),(a,d)) for a,b,c,d in product(range(1,9),repeat=4))
    print("checked",n,"nondegenerate pairs")
