"""Small-height scan of the simultaneous signed diagonal radical equations.
Deterministic bitset sieve, no assumptions from numerical absence."""
from math import gcd
from fractions import Fraction


def iscube(n):
    n=abs(n)
    if n<2:return True
    k=1<<((n.bit_length()+2)//3)
    while True:
        t=(2*k+n//(k*k))//3
        if t>=k:return k**3==n
        k=t


def run(h=50):
    srows={}
    for m in range(1,h+1):
        for n in range(1,m+1):
            if gcd(m,n)>1:continue
            for p in (m,-m):
                v=(p**3+n**3)**2
                if v==0:continue
                srows[Fraction(4*(p*n)**3,v)]=(p,n)
    urows={}
    for a in range(1,h+1):
        for b in range(1,h+1):
            if gcd(a,b)>1 or a in (b,3*b):continue
            w=Fraction((a*(a*a-9*b*b))**2,(a*a+3*b*b)**3)
            urows[w]=a,b
    ss=list(srows)
    allidx=(1<<len(ss))-1
    print(len(ss),'s-invariants;',len(urows),'u-invariants')
    primes=(7,13,19,31,37,43,61,67,73,79,97,103,109,127)
    sieve=[]
    for p in primes:
        parts=[0]*(p+1)
        for j,s in enumerate(ss):
            r=s.denominator%p
            i=s.numerator*pow(r,-1,p)%p if r else p
            parts[i]|=1<<j
        legal={1-a**3%p for a in range(p)}
        legal={a%p for a in legal}
        masks=[0]*p
        for k in range(p):
            masks[k]=parts[p]
            for i in range(p):
                if i*k%p in legal:masks[k]|=parts[i]
        sieve.append((p,masks))
    ntest=0
    sols=[]
    for u,pair in urows.items():
        bits=allidx
        for p,masks in sieve:
            if not bits:break
            if u.denominator%p:
                bits &=masks[u.numerator*pow(u.denominator,-1,p)%p]
        while bits:
            j=(bits&-bits).bit_length()-1
            bits&=bits-1
            s=ss[j]
            d=1-u*s
            ntest+=1
            if d and iscube(d.numerator) and iscube(d.denominator):
                sols.append((srows[s],pair,d))
    print('after sieve',ntest,'exact fits',len(sols))
    for s in sols[:15]:print(s)


if __name__=='__main__':
    run(90)
