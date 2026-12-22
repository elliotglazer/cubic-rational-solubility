"""Integral local witnesses for Gaussian-prime covers of Cassels--Guy.

Given m and pi=A+iB, set y+iz=pi*(a+ib)^m with a+ib a local Gaussian
unit, and solve 5+9y^3+10z^3+12t^3=0. Test every prime below the
Jacobi bound in gaussian.md. Large primes are covered there uniformly.
"""

from math import isqrt


def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))


def mul(z,w,q):
    a,b=z
    c,d=w
    return ((a*c-b*d)%q,(a*d+b*c)%q)


def power(z,n,q):
    a=(1,0)
    for _ in range(n):
        a=mul(a,z,q)
    return a


def val(a,p):
    if a==0:
        return 100
    h=0
    while a%p==0:
        h+=1
        a//=p
    return h


def find_local(pi,m,p):
    exponent=1+2*val(3*m,p)
    q=p**exponent
    ts={12*pow(t,3,q)%q:t for t in range(q)}
    for a in range(q):
        for b in range(q):
            if (a*a+b*b)%p==0:
                continue
            y,z=mul(pi,power((a,b),m,q),q)
            v=-(5+9*pow(y,3,q)+10*pow(z,3,q))%q
            if v not in ts:
                continue
            t=ts[v]
            u,w=mul(pi,power((a,b),m-1,q),q)
            partials=(m*(27*y*y*u+30*z*z*w),
                      m*(-27*y*y*w+30*z*z*u),36*t*t)
            h=min(val(d,p) for d in partials)
            if 2*h<exponent:
                assert (5+9*y**3+10*z**3+12*t**3)%q==0
                return a,b,t,h
    return None


def test(pi,m):
    assert m in (4,8)
    A,B=pi
    norm=A*A+B*B
    assert prime(norm) and norm%4==1
    bound=max(181,(6*m+2)**2)
    output={}
    for p in range(2,bound+1):
        if not prime(p):
            continue
        pt=find_local(pi,m,p)
        if pt is None:
            return p
        output[p]=pt
    return output


def search(m):
    for a in range(1,65,2):
        for b in range(2,65,2):
            if prime(a*a+b*b):
                outcome=test((a,b),m)
                if isinstance(outcome,dict):
                    print(m,a,b,a*a+b*b,len(outcome))
                    return
    raise ValueError(m)


if __name__=='__main__':
    for m,pi,n in ((4,(3,8),122),(8,(7,10),367)):
        out=test(pi,m)
        assert isinstance(out,dict) and len(out)==n
        p=pi[0]**2+pi[1]**2
        print('m',m,'coefficient',pi,'norm',p,'certified primes',n)
        print({q:out[q] for q in (2,3,5,7,p)})
