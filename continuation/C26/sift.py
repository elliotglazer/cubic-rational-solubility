from math import gcd, isqrt
from functools import lru_cache
def primes(bound):
    f=bytearray([1])*(bound+1)
    for i in range(2,bound+1):
        if f[i]:
            yield i
            if i*i<=bound:
                f[i*i::i]=bytes((bound-i*i)//i+1)
@lru_cache(None)
def represented(p):
    # If p is prime 1 mod 3 then -3 square.
    for j in range(1,isqrt((4*p)//2187)+1):
        d=4*p-2187*j*j
        if isqrt(d)**2==d:return True
    return False
def remove(n,p):
    v=0
    while n%p==0:v+=1;n//=p
    return n,v
def divisors(n):
    for p in prime_list:
        if p*p>n:break
        if n%p==0:
            n,v=remove(n,p)
            yield p,v
    if n>1:yield n,1
def norm(n):
    return all(p%3!=2 or v%2==0 for p,v in divisors(n))
def check(n):
    seen=False
    for p,v in divisors(n):
        if v%3 and p!=3:
            if p%3==2 or not represented(p):return False
            seen=True
    return seen or n%3==0
def surviving(H,omit_dyadic_units=True):
    global prime_list
    prime_list=list(primes(isqrt(5*H**3)))
    for B in range(1,H+1):
        if not norm(B):continue
        if B%3==0:
            if remove(B,3)[1]%2:continue
            step=3 if B%2 else 6
            aset=range(-H+(H-1)%step,H+1,step)
        else:aset=range(-H//3*3,H+1,3)
        for A in aset:
            if not A or abs(A)>H or (omit_dyadic_units and A*B%2) or gcd(A,B)!=1:continue
            M=B**3-4*A**3
            if M<0:continue
            N=B**3-3*A**3
            if check(N) and norm(M):
                yield (A,B),list(divisors(N)),list(divisors(M))
if __name__=='__main__':
    import sys
    pairs=list(surviving(int(sys.argv[1])))
    print(len(pairs),sum(y%3==0 for (x,y),_,_ in pairs))
    for ab,n,m in sorted(pairs,key=lambda w:max(map(abs,w[0])))[:30]:
        print(ab,n,m)
