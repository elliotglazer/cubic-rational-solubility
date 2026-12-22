"""Exact rational-height test after the finite run of height-odd.cpp."""
from math import gcd,prod
from collections import Counter
from height_full import factor,prime_table
primes=prime_table(19000)
def pairs():
    for line in open('odd-pairs.txt').read().splitlines()[2:]:
        _,m,n,*S=map(int,line.split())
        yield m,n,S

def oracle(m,n,S):
    z=abs(m**3+n**3);a=1
    for p in S:
        while z%p==0:z//=p;a*=p
    assert a>1
    out=[]
    for b in [abs(m-n),m*m+m*n+n*n]:
        for q,e in factor(b,primes):
            if e%3 and q!=3:out.append((q,e+e%3))
    # At 3 the rational root is 1 modulo nine, with sharper estimates for v(h) nonzero.
    c=3+2*sum(e for q,e in factor(abs(m-n),primes) if q==3)
    if not m%3 or not n%3:c=9
    else:c+=2
    f=2
    if c%3:
        while 2*f+2<=c or (2*f+2+c)%3:f+=1
    out.append((3,f))
    return a,out

H=10**12
def icbrt(n):
    r=int(n**(1/3))
    while r**3>n:r-=1
    while (r+1)**3<=n:r+=1
    return r

def kernel(F):
    # Every prime dividing F is 1 mod 18 for the primitive pairs tested here.
    k=1
    for q in primes:
        if q%9!=1:continue
        e=0
        while F%q==0:F//=q;e+=1
        k*=q**(e%3)
    for v in range(1,icbrt(F)//18+1):
        q=18*v+1
        if F%q:continue
        if F%(q*q*q)==0:
            while F%(q*q*q)==0:F//=q*q*q
    return k*F

def cube_test(F,P,Q):
    k=abs(P*Q)
    g=gcd(k,F)
    return icbrt(k//g)**3==k//g and icbrt(F//g)**3==F//g

def roots3(q,e):
    if q%3!=1:return [1]
    n=q**e
    a=1;r=1
    while r==1:a+=1;r=pow(a,(n-n//q)//3,n)
    assert r**3%n==1
    return [1,r,r*r%n]

def joint(rows):
    vals=[0];L=1
    for q,U in rows:
        if not U:return
        i=pow(L,-1,q)
        vals=[x+L*((r-x)*i%q) for x in vals for r in U]
        L*=q
    yield from vals

def lattice(R,L):
    # A Gauss-reduced basis for P=R Q mod L.
    x,y=L,0
    z,w=R,1
    while True:
        n=x*x+y*y
        if n>z*z+w*w:
            x,y,z,w=z,w,x,y
            continue
        d=x*z+y*w
        if 2*abs(d)<=n:break
        u=(2*d+n)//(2*n)
        z-=u*x;w-=u*y
    assert abs(x*w-y*z)==L
    b=H*(abs(x)+abs(y))
    h=b//L
    for v in range(-h,h+1):
        if v==0:
            if y and max(abs(x),abs(y))<=H and gcd(x,y)==1:
                yield (x,y) if y>0 else (-x,-y)
            continue
        for u in range((-b-v*d)//n,(b-v*d)//n+1):
            P=u*x+v*z;Q=u*y+v*w
            if P and 0<Q<=H and abs(P)<=H and gcd(P,Q)==1:yield P,Q

def square_roots(t,p,e):
    if t%p==0:return []
    if p==2:
        R=[1];n=2
        for _ in range(1,e):
            R=[r for x in R for r in (x,x+n) if (r*r-t)%(2*n)==0]
            n*=2
        return R
    if pow(t,(p-1)//2,p)!=1:return []
    # Elementary square root modulo an odd prime, then simple lifting.
    n=p-1
    while n%2==0:n//=2
    z=2
    while pow(z,(p-1)//2,p)!=p-1:z+=1
    g=pow(z,n,p);r=pow(t,(n+1)//2,p);u=pow(t,n,p)
    while u!=1:
        k=1;v=u
        while v!=1:v=v*v%p;k*=2
        a=(p-1)//n
        while a>2*k:g=g*g%p;a//=2
        r=r*g%p;u=u*g*g%p
        g=pow(z,n,p)
    n=p
    for _ in range(1,e):
        r+=n*((t-r*r)//n*pow(2*r,-1,p)%p)
        n*=p
    assert r*r%n==t%n
    return [r,n-r]

def thin(a,out,F,L,c):
    rows=[(a,[-1])]+[(q**e,roots3(q,e)) for q,e in out]
    for R in joint(rows):
        c['lattices']+=1
        for P,Q in lattice(R,L):
            if not P:continue
            c['points']+=1
            if cube_test(F,P,Q):
                yield P,Q

def thick(a,out,F,L,S,c):
    k=kernel(F)
    assert F%k==0 and icbrt(F//k)**3==F//k
    pows=[]
    for p in S:
        e=0
        while a%p==0:a//=p;e+=1
        pows.append((p,e))
    assert a==1
    for r in range(1,icbrt(H*H//k)+1):
        N=k*r**3
        if gcd(N,L)!=1:continue
        if N%3!=1:N=-N
        c['products']+=1
        if any(pow(N,(q-1)//2,q)!=1 for q,e in out if q>2):continue
        if any(pow(-N,(p-1)//2,p)!=1 for p,e in pows):continue
        rows=[(p**e,square_roots(-N,p,e)) for p,e in pows]
        for q,e in out:
            m=q**e
            U=[x*y%m for x in roots3(q,e) for y in square_roots(N,q,e)]
            rows.append((m,U))
        for Q0 in joint(rows):
            assert Q0>0
            for Q in range(Q0,H+1,L):
                c['Q tests']+=1
                if N%Q==0 and abs(N//Q)<=H and gcd(N//Q,Q)==1:yield N//Q,Q

def main(limit):
    c=Counter();survivors=[]
    for m,n,S in pairs():
        a,out=oracle(m,n,S)
        F=m**6-m**3*n**3+n**6
        L=a*prod(q**e for q,e in out)
        if L>=limit:
            c['thin']+=1;gen=thin(a,out,F,L,c)
        else:
            c['thick']+=1;gen=thick(a,out,F,L,S,c)
        for P,Q in gen:
            assert cube_test(F,P,Q)
            if (P+Q)%a or any((P**3-Q**3)%(q**e) for q,e in out):continue
            survivors.append((m,n,S,P,Q))
    print('threshold',limit,c, 'survivors',len(survivors),flush=True)
    if survivors:raise AssertionError(survivors[:10])
if __name__=='__main__':
    main(10**21)
