"""Elementary identities and local necessary conditions in C08/result.md."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

def mul(a,b):
    (x,y),(z,t)=a,b
    return x*z-3*y*t, x*t+y*z

def power(a,n):
    ans=(1,0)
    for _ in range(n):
        ans=mul(a,ans)
    return ans

def scale(a,q):
    return tuple(q*x for x in a)

def bar(a):
    return a[0],-a[1]

def N(a):
    return mul(a,bar(a))[0]

def inv(a):
    return scale(bar(a),Q(1,N(a)))

U=63
D=-5683
assert all(5683 % t for t in range(2,isqrt(5683)+1))
a=Q(U*D,13)
u=a**3/D
A1=scale((1,2),1/a)
x1=scale(inv(A1),13)
assert u*N(A1)==U
assert u+2*mul(A1,power(x1,3))[0]-12*N(x1)-a**3/U==0
assert pow(U,4,13)!=1 and (U-D)%13==0

# An ordered basis (w,U) for the local cubic space at 13
w=(1,0)
e=(0,1)
def plus(*args):
    return tuple(sum(x)%3 for x in zip(*args))
def times(i,x):
    return plus(scale(x,i))
def cup(x,y):
    return (x[0]*y[1]-x[1]*y[0])%3
def scalar_possible(label,z):
    return (z[0]==0) if label[0]==0 else cup(label,z)==0

spaces=list(product(range(3),repeat=2))
survivors=set()
for c,gamma,T in product(spaces,repeat=3):
    if not c[0] or cup(c,gamma) or (cup(c,w)+cup(e,gamma))%3:
        continue
    if not scalar_possible(T,c) or not scalar_possible(T,gamma):
        continue
    if all(scalar_possible(plus(T,times(-1,e),times(i,w)),plus(gamma,times(i,c))) for i in (1,-1)):
        survivors.add((c,gamma,T))
expected=set()
for r,t in product((1,-1),repeat=2):
    c=times(r,plus(w,times(-t,e)))
    expected.add((c,times(t,c),plus(times(t,w),times(-1,e))))
assert len(survivors)==4 and survivors==expected

C=mul((4,1),inv((4,-1)))
D=mul((3,2),inv((3,-2)))
assert N(C)==N(D)==1
count=0
for a,b,c,d in product(range(-4,5),repeat=4):
    s=(a,b)
    z=(c,d)
    A=mul(D,power(z,3))
    B=mul(C,power(s,3))
    G,H,R=B[1],A[1],mul(B,bar(A))[1]
    if G*H*R==0:
        continue
    h=scale(B,H/R)
    h1=scale(A,G/R)
    assert h1==(h[0]+1,h[1])
    assert mul(h,h1)==scale(mul(mul(C,D),power(mul(s,z),3)),G*H/R**2)
    # For gamma=w take original variables s,z and C the old A*/u.
    R0=power(mul(s,bar(z)),3)[1]
    H0=mul(C,power(z,3))[1]
    assert mul(B,bar(power(mul(s,bar(z)),3)))[1]==N(s)**3*H0
    count+=1
print('The rational point, the four local profiles, and',count,'open pairs all check.')
