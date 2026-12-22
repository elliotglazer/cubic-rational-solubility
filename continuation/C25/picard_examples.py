"""Small exact parameter searches and split-prime witnesses for the two signed patterns."""
from fractions import Fraction
from math import gcd
import picard_check as pc

def primes(B):
    return [p for p in range(7,B,6) if all(p%d for d in range(2,int(p**0.5)+1))]

def cubefree_ok(z):
    a=abs(z)
    lo,hi=0,1<<((a.bit_length()+2)//3)
    while lo<hi:
        m=(lo+hi)//2
        if m**3<a: lo=m+1
        else: hi=m
    return lo**3==a


def witness(fam,S,N):
    found={}
    for p in primes(547):
        pc.field(p)
        if any(x.denominator%p==0 for x in (S,N)):
            continue
        s=pc.div(S.numerator,S.denominator)
        n=pc.div(N.numerator,N.denominator)
        if fam==0:
            tuples=pc.family1(s,n)
        else:
            roots=pc.root2(s*s-4*n)
            if len(roots)!=2:
                continue
            a,b=(pc.div(s+d,2) for d in roots)
            tuples=pc.family2(a,b)
        for T in tuples:
            if len(set(T))<4 or 0 in T:
                continue
            b,g,u,v,z=pc.model(T)
            if (b,g)==(0,0):
                A,D,C=pc.second(T)
                good=(D or (A-C)%3) if fam==0 else (A or (D-C)%3)
                if good:
                    found.setdefault("second",(p,T,(A,D,C)))
            if b and not g:
                found.setdefault('b',(p,T,b))
            if g and not b:
                found.setdefault('g',(p,T,g))
        if len(found)==3:
            return found


def search():
    for H in range(1,12):
        for s in range(-H,H+1):
            if not s: continue
            for h in range(-H,H+1):
                if not h or max(abs(s),abs(h))!=H:continue
                n=Fraction(s**3-1-h**3,3*s)
                if s*s>=4*n: continue
                out=witness(0,Fraction(s),Fraction(h))
                if out:
                    print("first",s,h,n,s*s-4*n,out)
                    return

def search2(B):
    ct=0
    for k in range(1,B+1):
        for s in range(-B,B+1):
            for n in range(1,2*B+1):
                if gcd(gcd(k,s),n)>1 or s*s>=4*n*k:
                    continue
                a,b=s*s-n*k,k**3-s**3+3*s*n*k+n**3
                d=s*s-4*n*k
                if not a or not b or not cubefree_ok(a*b*d*d):
                    continue
                ct+=1
                out=witness(1,Fraction(s,k),Fraction(n,k))
                if out:
                    print("second",Fraction(s,k),Fraction(n,k),Fraction(d,k*k),Fraction(a*b,d*k**3),out)
                    return
    print('second candidates',ct)

if __name__=='__main__':
    search()
    search2(40)
