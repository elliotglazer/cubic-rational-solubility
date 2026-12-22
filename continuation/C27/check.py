"""Independent arithmetic and polynomial identities for C27. Stdlib only."""
from itertools import product
from math import prod


def H(x):
    return sum(x)**3 + 216*prod(x)


def H1(b):
    return sum(b[i]**2*b[i-1] for i in range(3)) + 6*prod(b)


def dH1(b):
    return [2*b[i]*b[i-1] + b[(i+1)%3]**2 + 6*b[i-1]*b[(i+1)%3] for i in range(3)]


def cubic_norm(a,b,c):
    # Multiplication by a+b*s+c*s², s³−3s+1=0.
    M = [[a,-c,-b], [b,a+3*c,3*b-c], [c,b,a+3*c]]
    return sum(M[0][i]*(M[1][(i+1)%3]*M[2][i-1]-
                         M[1][i-1]*M[2][(i+1)%3]) for i in range(3))


assert cubic_norm(0,-2,-1)==1
print('Explicit real cyclotomic point: trace -6 and norm 1')
# Degree in j ≤ 3, so ten values suffice for these identities.
for j in range(-5,5):
    b = 3+27*j
    disc = 36*b*b - 4*b**3 - 108*b + 837
    assert disc == 729*(1-108*j**3)
    for x in range(4):
        f=lambda y:y**3+6*y**2+b*y-1
        assert f(x+1) == x**3+9*x*x+9*(3*j+2)*x+9*(3*j+1)
        assert f(x-2) == x**3+9*(3*j-1)*x+9-54*j
    assert 4*( -3*(3*j-1) )**3 == (9*(6*j-1))**2 + 27*(1-108*j**3)
print('Cubic discriminants, shifts and Cardano norm checked')
# Work mod π⁴=(9), π²=−3. A class encoded as (a,b) means a+bπ.
O = list(product(range(9), repeat=2))
def mul(x,y):
    a,b=x; c,d=y
    return ((a*c-3*b*d)%9,(a*d+b*c)%9)
def cube(x):
    return mul(mul(x,x),x)
U=[x for x in O if x[0]%3]
assert {cube(x) for x in U}=={(1,0),(8,0)}
alphas=[(5,(5*(6*j-1))%9) for j in (0,1,-1)]
for i,a in enumerate(alphas):
    for b in alphas[:i]:
        assert a not in [mul(b,cube(x)) for x in U]
        assert mul(a,b) not in {cube(x) for x in U}
print('Three distinct ramified Kummer lines mod π⁴ verified')
for x in product(range(-4,6),repeat=3):
    a=[t**3 for t in x]
    p=prod(x); F=sum(a)+6*p
    for i in range(3):
        b=a[:]; b[i]-=F
        assert H(b)==-216*F*(x[i-1]*x[(i+1)%3])**3
    b=[x[i]**2*x[(i+1)%3] for i in range(3)]
    assert H1(b)==p*p*F
    for t in [(1,2,-5),(2,0,1),(0,3,0),(-1,4,0)]:
        dot=lambda u,v:sum(i*j for i,j in zip(u,v))
        assert H1([i+j*F for i,j in zip(b,t)]) == F*(p*p+dot(dH1(b),t)+F*dot(dH1(t),b)+F*F*H1(t))
print('Cubic covers and directed monomial quotient on a 10×10×10 interpolation grid verified')
for a,b in product(range(-5,6),repeat=2):
    assert cubic_norm(-2*b,a,b)==-a**3+6*a*a*b-3*a*b*b-b**3
for e,c in product(range(-5,6),repeat=2):
    D=e**3+27*c*c
    for X,Y in product(range(-2,3),repeat=2):
        A=-9*c*Y+e*e*X
        B=3*e*Y+9*c*X
        assert 27*(c*A**3+c*e*A*B**2+c*c*B**3)-e**3*B**3==-27*D*D*(Y**3-c*X**3)
print('Trace-zero cyclic norm and diagonal sections checked on interpolation grids')
