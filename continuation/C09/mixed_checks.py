"""Exact consistency tests for the geometry and local normalizations in mixed-obstruction.md."""
from fractions import Fraction as F
from math import gcd

def c(n):
    n=abs(n)
    low,high=0,1
    while high**3<n:
        high*=2
    while low+1<high:
        middle=(low+high)//2
        if middle**3<n:
            low=middle
        else:
            high=middle
    return n==0 or high**3==n

def cube(r):
    return c(r.numerator) and c(r.denominator)

def hesse(a,P):
    a=F(a)
    H=a*a+27
    D=2*a*H
    h=(a*a-9)/H
    x,y,z,w=P
    assert D*x**3+D**2*y**3+z**3-h*w**3+D/4*((a*a-9)*w-(a*a+3)*z)*x*y==0

def data(a,x):
    H=a*a+27
    D=2*a*H
    p=(a*a-9)**3/D**2
    h=(a-3)**3/D
    j=(a+3)**3/D
    q=j-h
    A0=a*x+3
    A1=(a+3)*x-3*(a-1)
    A2=(3-a)*x-3*(a+1)
    if not A1*A2:return 0
    s=A0*A1*A2/(x*x-1)
    v3=s/p**2
    U=2*(x*x-1)
    W=A2*(x+1)/(A1*(x-1))
    Hx=a*x*(x*x-9)+27*(x*x-1)
    M=s+D*q
    L=(a-3)*(M-3*D*j)
    N=(a+3)*(M+3*D*h)
    A3=(-3*D*p)**3*v3
    S=D*M**3-A3
    assert S==L**3+N**3
    assert S and Hx
    assert cube(D*S/(D**2*a**2*Hx))
    def mul(z,w):
        return (z[0]*w[0]-3*z[1]*w[1],z[1]*w[0]+z[0]*w[1])
    def conj(z):return (z[0],-z[1])
    Lam=(-(L+N)/2,(N-L)/2)
    chi=mul((a,3),mul((x,-1),mul((x,-1),(x,-1))))
    assert mul(conj(Lam),conj(chi))==mul(Lam,chi)
    Y=(S*Lam[0]/(L+N),S*Lam[1]/(L+N))
    assert mul(Y,(Y[0]+S,Y[1]))==((-S/(L+N))**3,0)
    w1=(x-1)/(x+1)
    w2=A2/A1
    assert w2/w1==W and w1*(1-w1)==U/(x+1)**3
    assert w2*(1-w2)==U*p**2*v3/A1**3
    z=(x-3)/(x+1)
    Wp=((3-a)*z-3*(a+1))*(z+1)/(((a+3)*z-3*(a-1))*(z-1))
    assert Wp/W==p**2*v3*((x-1)/A2)**3
    t=-s/(D*q)
    if M:
        assert A3/(D*M**3)==27*p*t/(q**2*(1-t)**3)
    return 1

def div(a,b):
    H=a*a+27
    D=2*a*H
    T=D**2
    r1=(1+a/3)**3
    r2=(1-a/3)**3
    x=-3/a
    z=2*(a*a-9)/9
    X=-1/(18*b*b)
    U=2*(x*x-1)
    W=(3-a)/(3+a)
    assert T*X**3==(z-r1)*(z-r2)/z
    assert (z-r1)/(z-r2)==1/W and z/U==(-b*b)**3
    return z,X,T*X**3,1/W

hesse(24,(0,-F(1,2412),1,1))
hesse(F(9,10),(206,20,-927,-927))
hesse(F(1,3),(0,F(81,244),11,-16))
print("Verified the three rational Hesse points")
print("a=24, exact (z,X,equation value,ratio)",div(F(24),F(2)))
args={F(b,n) for b in range(-23,24) for n in range(1,11) if b and abs(b)!=n}
for b in args:div(3*b**3,b)
print("Verified mixed divisors for",len(args),"distinct a=3b^3")
total=0
for a in args-{F(3),F(-3)}:
    for x in [F(i,3) for i in range(-21,22) if abs(i)!=3]+[-3/a]:
        total+=data(a,x)
print("Verified parameter, rotation, ordinate and scalar identities on",total,"inputs")
for b in range(1,3**8):
    if b%3==0:continue
    assert 2*(1+3*b*b)%9==8
    assert (1-3*b)*pow(1+3*b,-1,9)%9 in (4,7)
print("Verified the wild unit congruences for all",2*3**7,"classes modulo 3^8")


# Exact arithmetic in Q[x]/(549*x^2-69*x-20).
s,p=F(69,549),F(-20,549)
def mul(z,w):
    return z[0]*w[0]-p*z[1]*w[1],z[0]*w[1]+z[1]*w[0]+s*z[1]*w[1]
def norm(z):
    return z[0]**2+s*z[0]*z[1]+p*z[1]**2
x=F(0),F(1)
z=F(11200,81),F(8480,27)
r=z[0]-125,z[1]
t=z[0]-64,z[1]
assert mul(r,t)==tuple(61**2*u for u in mul(mul(mul(x,x),x),z))
assert norm(z)==F(20*40**3,61)
assert norm(r)/norm(t)==F(5,4)*F(-25,32)**3
assert cube(norm(z)/F(61**2*160))
assert F(23,366)*2==s and F(23**2-601*9,366**2)==p
print("a=1/3, quadratic divisor and exact norms",norm(z),norm(r)/norm(t))
