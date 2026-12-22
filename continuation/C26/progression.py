from points import *
def pp(m):
    assert m%480==361
    s=(m**3-54*m-27)//40
    return s,64*s**3-2187,16*s**3-729
def polys(p):
    f=[-27,-54,0,1]
    f3=mul(f,mul(f,f,p),p)
    h=f3[:];g=f3[:]
    h[0]-=2187*1000
    g[0]-=729*4000
    return [trim(a,p) for a in (f,h,g)]
def irr(f,p):
    n=len(f)-1
    x=[0,1];a=x[:]
    for j in range(1,n+1):
        a=power(a,p,f,p)
        if j==n:return a==x
        if j*3==n:
            b=a+[0,0];b[1]-=1
            if len(pgcd(trim(b,p),f,p))>1:return False
if __name__=='__main__':
    found=set()
    for p in sift.primes(1000):
        if p in [2,3,5]:continue
        for i,f in enumerate(polys(p)):
            if i not in found and irr(f,p):
                print(i,p,f)
                found.add(i)
        if len(found)==3:break
    for p in sift.primes(21):
        print(p,next(j for j in range(p) if all(z%p for z in pp(361+480*j))))
def primality(n):
    # Classical elementary order certificate. All remaining divisors of n−1 are below 10^10.
    t=n-1
    factors=[]
    for p in sift.primes(100000):
        if t%p==0:
            t,k=sift.remove(t,p)
            factors.append((p,k))
    assert t<10**10
    if t>1:factors.append((t,1))
    assert n-1==prod(p**k for p,k in factors)
    a=next(a for a in range(2,500) if pow(a,n-1,n)==1 and all(pow(a,(n-1)//p,n)!=1 for p,e in factors))
    print(n,a,factors)
def two_examples():
    for m,n,factors in [(-391,9,[(2,4,363037),(2,2,31,1580487023507051263),(195980390632444820131,)]),(-427,13,[(2,2,25,74017),(2,2,31,3270188476497041707),(405503363354953128751,)])]:
        A=-9*n**3
        B=-(m**3-54*m*n*n-27*n**3)//10
        assert gcd(A,B)==1
        M=B**3-4*A**3;N=B**3-3*A**3
        assert B==factors[0][0]**factors[0][1]*prod(factors[0][2:])
        assert M==4*31*factors[1][-1] and N==factors[2][0]
        for h in factors:
            p=h[-1]
            assert p%3==1
            primality(p)
        b=B//2**factors[0][1]
        assert 3*A*b%4==1
        print('parameters',A,B,M,N)
        assert B%9==1
if __name__=='__main__':
    for j in (0,1):
        t=64+2*547**2*j
        b,N,h=pp(361+480*t)
        assert b%8==3 and N%547**2==312*547
    two_examples()
