"""Finite consistency tests for the signed mixed comparison in spin.md."""
from itertools import product
from random import Random
rng=Random(40722)
r=lambda:rng.randrange(3)
I=range(3)
def rep(i):return (i+1)%3-1
def random_point():return (rng.choice([1,-1]),)+tuple(r() for _ in range(9))
# Coordinates χ,a,t,s,γ,π,ρ,R,U,B. All products are in F3 except χ.
def mul(x,y):
    e,a,t,s,g,p,q,R,U,B=x
    f,b,v,u,h,l,m,S,V,C=y
    vals=(a+e*b,t+e*v,s+e*u,g+h,p+e*l-t*h,q+e*m-s*h,R+S-a*e*v,
          U+V-a*e*l-R*h,B+C-t*s*h+t*e*m+s*e*l)
    return (e*f,)+tuple(j%3 for j in vals)
def cochain(x,y):
    e,a,t,s,g,p,q,R,U,B=x
    f,b,v,u,h,l,m,S,V,C=y
    return (a*C-R*e*m-a*u*l+U*e*u-R*e*u*h)%3
def coords(E):
    e,a,g,Z=E
    t=sum(Z.values())
    P=sum(i*z for (i,j),z in Z.items())
    R=-sum(j*z for (i,j),z in Z.items())
    V=-sum(i*j*z for (i,j),z in Z.items())
    return (e,a,t%3,0,g,(P-g*t)%3,0,R%3,(V-R*g)%3,0)
def random_e():return rng.choice([1,-1]),r(),r(),{key:r() for key in product(I,repeat=2)}
def action(E,F):
    e,a,g,Z=E
    f,b,h,W=F
    return e*f,(a+e*b)%3,(g+h)%3,{(i,j):(z+e*W[(i-g)%3,e*(j-a)%3])%3 for (i,j),z in Z.items()}
for i,j in product((-1,0,1),repeat=2):
    assert (i+j-rep(i+j))//3 % 3 == (-i*i*j-i*j*j)%3
for _ in range(20000):
    x,y,z=random_point(),random_point(),random_point()
    xy=mul(x,y)
    yz=mul(y,z)
    assert mul(xy,z)==mul(x,yz)
    assert (x[0]*cochain(y,z)-cochain(xy,z)+cochain(x,yz)-cochain(x,y))%3==0
    E,F=random_e(),random_e()
    assert coords(action(E,F))==mul(coords(E),coords(F))
one=(1,)+(0,)*9
def inv(x):
    y=one
    for _ in range(18):
        if mul(x,y)==one: return y
        y=mul(x,y)
    raise AssertionError
def com(x,y):return mul(mul(x,y),mul(inv(x),inv(y)))
for _ in range(3000):
    x=(1,r(),0,0,0)+tuple(r() for _ in range(5))
    y=(1,0,r(),0,0)+tuple(r() for _ in range(5))
    z=(1,0,0,0,1)+tuple(r() for _ in range(5))
    assert com(com(x,y),z)==(1,0,0,0,0,0,0,0,x[1]*y[2]%3,0)
print('Signed products and cocycles, 20,000 triples and pairs. Triple commutators, 3,000. All nine carries pass.')
