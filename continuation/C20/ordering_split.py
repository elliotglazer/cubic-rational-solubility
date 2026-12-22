"""Exact finite-field certification for the cyclic quartic scalar example."""
from math import gcd, isqrt
from itertools import product


p,r,j,Y=43,10,1,6
c=24*pow(r+9,-1,p)%p
s=-(15+r)*(1+j*r)*pow(2*(1-j*r),-1,p)%p
assert (r*r-229)%p==0 and (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
x=(1+s**3+Y)*pow(2,-1,p)%p
y=(1-s**3+Y)*pow(2,-1,p)%p
d=y*(x-1)%p
print("p,r,Y,s,x,y,d",p,r,Y,s,x,y,d)
assert pow(x*pow(y,-1,p),(p-1)//3,p)!=1
assert len({0,1,x,y})==4
cube=[0 if not i else (2 if pow(i,(p-1)//3,p)==1 else -1) for i in range(p)]

def ev(f,a):
    v=0
    for c in f:
        v=(v*a+c)%p
    return v

def char_sum(n):
    # Irreducibles of degree 1,2,3. The norm of a monic polynomial
    # evaluated at a root is computed by its resultant with that polynomial.
    ans=0
    for e in range(1,n+1):
        if n%e:continue
        count=0
        for tail in product(range(p),repeat=e-1):
            head=(1,)+tail+(0,)
            bad=set() if e==1 else {(-ev(head,a))%p for a in range(p)}
            for c in range(p):
                if c in bad:continue
                count+=1
                f=(1,)+tail+(c,)
                v=pow(d,2*e,p)
                for a in (0,1,x,y):
                    v=v*ev(f,a)%p
                ans+=e*cube[pow(v,n//e,p)]
        assert e*count==(p**e-(p if e>1 else 0))
    return ans

a,b,c=[-char_sum(i) for i in (1,2,3)]
print("traces",a,b,c)
A=-a
B=(a*a-b)//2
C=(-a**3+3*a*b-2*c)//6
assert 2*B==a*a-b and 6*C==-a**3+3*a*b-2*c
F=(1,A,B,C,p*B,p*p*A,p**3)
print("Frobenius polynomial, descending",F)

def trim(v):
    while v and v[-1]==0:
        v.pop()
    return v

def rem(f,g,l):
    a=trim(list(f));inv=pow(g[-1],-1,l)
    while len(a)>=len(g):
        m=a[-1]*inv
        k=len(a)-len(g)
        for j,b in enumerate(g):
            a[k+j]=(a[k+j]-m*b)%l
        trim(a)
    return a

def pgcd(f,g,l):
    while g:
        f,g=g,rem(f,g,l)
    return f

def certify(l):
    f=[i%l for i in F[::-1]]
    def mul(a,b):
        out=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j]=(out[i+j]+x*y)%l
        return rem(out,f,l)
    def sub(a,b):
        return trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%l for i in range(max(len(a),len(b)))])
    def power(a,n):
        z=[1]
        while n:
            if n%2:z=mul(z,a)
            n//=2
            if n:a=mul(a,a)
        return z
    X=[0,1]
    if power(X,l**6)!=X:return
    for i in (2,3):
        if len(pgcd(f,sub(power(X,l**i),X),l))!=1:return
    print("irreducible mod",l)
    # A quotient of distinct conjugates has degree at most 30.
    # Euler phi(n)^2 >= n/2, so it suffices to test n<=1800.
    for m in range(1,6):
        ratio=power(X,l**m-1)
        z=[1]
        for i in range(1,1801):
            z=mul(z,ratio)
            if z==[1]:return
    print("no eigenvalue ratios of torsion, certified mod",l)
    return True

for l in range(5,170):
    if l==p or any(l%i==0 for i in range(2,isqrt(l)+1)):continue
    if certify(l):break
else:print("no single-prime certificate")
