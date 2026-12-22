"""Explore the first exceptional family using the rational trace of the real quadratic class."""
from fractions import Fraction as F
from math import gcd,isqrt

def cubert(n):
    if n<0:return -cubert(-n)
    lo=0
    hi=1<<((n.bit_length()+2)//3)
    while lo<hi:
        m=(lo+hi)//2
        if m**3<n:lo=m+1
        else:hi=m
    return lo

def fractions(B):
    return [F(i,j) for j in range(1,B+1) for i in range(-B,B+1) if gcd(i,j)==1 and abs(i)>0]

def trace(s,h):
    n=(s**3-1-h**3)/(3*s)
    d=s*s-4*n
    if d>=0 or h in [1,-1] or n**3==h**3:
        return
    q=-3*d
    if isqrt(q.numerator*q.denominator)**2==q.numerator*q.denominator:
        return
    a,b=2*n+2*h*h+h*s,2*n+2+s
    N=a*b-h*q
    M=h*b-a
    num,den=2*(N*N+q*M*M),N*N-q*M*M
    if not den:return
    t=num/den
    if abs(t)<=2:return
    k=cubert(t.denominator)
    if k**3!=t.denominator:return
    # if x rational with x^3-3x=t, its reduced denominator cubed is that of t.
    lo=2*k
    hi=3*k+cubert(abs(t.numerator))
    while lo<hi:
        m=(lo+hi)//2
        if m**3-3*m*k*k<abs(t.numerator):lo=m+1
        else:hi=m
    if lo**3-3*lo*k*k==abs(t.numerator):
        return n,d,t,F(lo,k)*(1 if t>0 else -1)

if __name__=='__main__':
    pairs=[]
    for s in fractions(10):
        for h in fractions(10):
            out=trace(s,h)
            if out:
                pairs.append((s,h,out))
    print('hits:',len(pairs))
    for x in pairs[:15]:
        print(x)
