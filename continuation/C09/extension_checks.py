"""Finite coefficient checks for additive.tex. No analytic or geometric certification."""
from itertools import product

def eq(a,b=0):
    assert (a-b)%3 == 0, (a,b)

def dc(a,b,ab):
    return a+b-ab

def ring3(j):
    return (j+1)%3 - 1

def kdiff(d,e,t,u):
    # partial H on the negative scalar, over F3 with 1/2 represented by 2.
    return -u*e-2*t*e*e-2*(d*e*e+d*d*e)

def third_diff(d,e,t,u2):
    # Difference of absolute third letters on (d,u-d^2/2) and (d,u).
    return -(t-d)*(u2-2*e*e)-2*(t-d)**2*e+t*u2+2*t*t*e

for d,e,t,u,v in product(range(3), repeat=5):
    duv=u+v+t*e
    eq(dc(-u*d,-v*e,-duv*(d+e))+kdiff(d,e,t,u), third_diff(d,e,t,v))
print("Verified the absolute third-letter difference on 243 tuples.")

for d,e,t,p,q,r,s in product(range(3), repeat=7):
    # p=psi(g), q=psi(h), r=P(g), s=P(h). The n entries enter only through dn.
    vn=lambda d,p,r:p*d-r
    kn=lambda d,p,r:vn(d,p,r)*d-2*p*d*d
    dn=-d*s-2*d*d*q
    eq(dc(kn(d,p,r),kn(e,q,s),kn(d+e,p+q,r+s+d*q))+dn,
       kdiff(d,e,t+p,vn(d,p,r))-kdiff(d,e,t,0))
    # Pair C with (d^2,d), transporting the dual factor.
    eq(p*(e*e-d*e)+r*e, kdiff(d,e,t+p,vn(d,p,r))-kdiff(d,e,t,0))
print("Verified the moving second moment and the dual sign on 2187 tuples.")

for d,c,b,u in product(range(3), repeat=4):
    n=2*c*d*d+b*d
    l=-c*u+2*c*c*d
    k=-c*(u-2*d*d)+2*c*c*d
    eq(l-k+n,b*d)

print("Verified the local frame cancellation.")
for d,e in product((-1,0,1), repeat=2):
    eq((d+e-ring3(d+e))//3, -d*d*e-d*e*e)
print("Verified the centered carry in the twisted comparison.")

# W=v psi+2v tau-2R. The third difference R has the differential used in fixed-frame transport.
for d,e,t,t2,p,q,r,s,u2 in product(range(3), repeat=9):
    v=p*d-r
    v2=q*e-s
    dv=-p*e
    dr=-(t+p)*v2-p*u2-(p*t+2*p*p)*e
    dw=dc(v*(p+2*t),v2*(q+2*t2),(v+v2-dv)*(p+q+2*(t+t2)))-2*dr
    cb=p*(u2-t2*e)-v*t2
    cj=-p*q*e+p*v2-v*q
    eq(dw,2*cb+cj)
print("Verified the two-dimensional scalar comparison on 19683 tuples.")

# Twisted cup residual through the first two terms.
for d,e,p,q,t,x,x2,m,m2,u2 in product(range(3), repeat=10):
    # p,q are theta(g),theta(h), x is xi_y, m the negative-reference digit.
    dx=-t*q-p*e
    dm=-p*e
    a=d*p-x
    dj=p*u2+d*x2-(m-(t+d)*p)*e+t*d*q+t*e*q
    dw=dj-dc(d*(m-x),e*(m2-x2),(d+e)*(m+m2-dm-x-x2+dx))
    first=a*e+p*u2+t*p*e
    eq(dw,first+d*m2)
print("Verified the twisted first-order primitive on 59049 tuples.")

# Last six terms after the wild torsion comparison are an exact differential.
for p,q,u,w,m,n in product(range(3), repeat=6):
    # Slot g has psi,theta,mu=(p,u,m), slot h=(q,w,n).
    mixed=p*u*n+u*q*n+m*q*w+m*u*q+m*p*w+p*n*w
    eq(mixed,-dc(p*u*m,q*w*n,(p+q)*(u+w)*(m+n)))
print("Verified the wild six-term cancellation on 729 tuples.")

# A signed edge variation adds (epsilon,1) to the two n entries and zero elsewhere.
for eps in (1,-1):
    for coord in [lambda d:1, lambda d:d]:
        eq(sum(coord(d) for d in range(3)))
    eq(sum(2*eps*d*d for d in range(3)),eps)
    eq(sum(2*d*d for d in range(3)),1)
assert len({((i-j)%3,(i+j)%3) for i,j in product(range(3),repeat=2)})==9
print("Verified all nine pairs of second moments with fixed lower symbols.")
