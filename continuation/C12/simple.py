"""Point-count and absolute simplicity certificates for C12/exceptions.md."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def first(s,h):
    s,h=Q(s),Q(h)
    n=(s**3-1-h**3)/(3*s)
    A=(1+h**3)**2/n**3-2
    den=(A-2)*(1+h**3)
    return (h**3*A-2)/den,(1-h**3*A+h**6)/den**2


def second(q):
    q=Q(q)
    N=(4*q**3+1)/(q**3-2)
    S=-N
    D=S**3-3*S*N-1
    x=N**3/D**2
    y=(1-S**3+3*S*N+N**3)/D**2
    assert (S*S-N)*(1-S**3+3*S*N+N**3)/(S*S-4*N)==((N-1)*q)**3
    return x+y,x*y


def count(p,n,r,d):
    """F_p[t]/(t^n-c). For n=1 use the prime field directly."""
    if n==1:
        cubes={pow(i,3,p) for i in range(1,p)}
        F=lambda t:(t*t-r*t+d)*(t*t-(r-1)*t+d)%p
        return 1+sum(1 if F(t)==0 else 3*(F(t) in cubes) for t in range(p))
    c=next(i for i in range(2,p) if pow(i,(p-1)//n,p)!=1)
    if n==2:
        def mul(x,y):
            a,b=x
            u,v=y
            return ((a*u+c*b*v)%p,(b*u+a*v)%p)
    else:
        assert n==3
        def mul(x,y):
            a,b,f=x
            u,v,w=y
            return ((a*u+c*(b*w+f*v))%p,(b*u+a*v+c*f*w)%p,(a*w+b*v+f*u)%p)
    zero=(0,)*n
    cubes={mul(mul(i,i),i) for i in product(range(p),repeat=n)}
    assert len(cubes)==1+(p**n-1)//3
    total=1
    for t in product(range(p),repeat=n):
        t2=mul(t,t)
        a=tuple((x-r*y+d*(i==0))%p for i,(x,y) in enumerate(zip(t2,t)))
        b=tuple((x+y)%p for x,y in zip(a,t))
        z=mul(a,b)
        total+=1 if z==zero else 3*(z in cubes)
    return total


def certify(r,d,p):
    red=lambda w:w.numerator*pow(w.denominator,-1,p)%p
    r,d=map(red,(r,d))
    assert p%3==1 and d*(r*r-4*d)*((r-1)**2-4*d)%p
    counts=[count(p,n,r,d) for n in range(1,4)]
    h,j,k=[p**n+1-a for n,a in enumerate(counts,1)]
    A=-h
    B=(h*h-j)//2
    C=-(k+A*j+B*h)//3
    assert 2*B==h*h-j and 3*C+k+A*j+B*h==0
    # Frobenius polynomial is X^3 times real cubic at X+p/X.
    a,b,c=A,B-3*p,C-2*p*A
    disc=a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
    roots=[t for t in range(-isqrt(4*p),isqrt(4*p)+1) if t**3+a*t*t+b*t+c==0]
    print(p,r,d,counts,(A,B,C),(a,b,c),disc,roots)
    return not roots and disc>0 and isqrt(disc)**2!=disc and C%p!=0


if __name__=='__main__':
    for (r,d),ps in [(first(-2,2),[19]),(second(-2),[43]),(first(-8,9),[31]),
                     (first(Q(-38,43),Q(-35,43)),[31])]:
        print("r,d,p0",r,d,-1/(27*d))
        assert any(certify(r,d,p) for p in ps)

def power_certificate(P,A,B,C,l):
    """Frob_P polynomial irreducible modulo l, no bounded torsion ratio."""
    mod=[P**3,P**2*A,P*B,C,B,A,1]
    mod=[u%l for u in mod]
    def rem(u,v):
        r=u[:]
        for i in reversed(range(len(v)-1,len(r))):
            z=r[i]*pow(v[-1],-1,l)%l
            for j,t in enumerate(v):
                r[i+j-len(v)+1]=(r[i+j-len(v)+1]-z*t)%l
        r=r[:len(v)-1]
        while r and r[-1]==0:
            r.pop()
        return r
    def coprime(u,v):
        while v:
            u,v=v,rem(u,v)
        return len(u)==1
    def mul(u,v):
        w=[0]*11
        for i,a in enumerate(u):
            for j,b in enumerate(v):
                w[i+j]=(w[i+j]+a*b)%l
        return rem(w,mod)
    def power(n):
        x,y=[0,1],[1]
        while n:
            if n%2:
                y=mul(x,y)
            x=mul(x,x)
            n//=2
        return y
    if power(l**6)!=[0,1]:
        return False
    for j in (2,3):
        r=power(l**j-1)
        z=r+[0]*6
        z[0]=(z[0]-1)%l
        while z and not z[-1]:
            z.pop()
        if not coprime(mod,z):
            return False
        t=[1]
        for i in range(1,1801):
            t=mul(t,r)
            if t==[1]:
                return False
    return True


if __name__=='__main__':
    for P,A,B,C in [(19,-1,2,125),(43,-5,-4,343),(31,2,-10,-325),(31,-4,-10,245)]:
        l=next(l for l in range(101,503,6) if all(l%i for i in range(2,isqrt(l)+1)) and power_certificate(P,A,B,C,l))
        print("Irreducible and power check",P,l)
