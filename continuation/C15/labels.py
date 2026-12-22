"""Exact arithmetic checks for the rational A,B,C normalization."""
from fractions import Fraction as Q
from math import gcd, isqrt


def cube(n):
    n=abs(n)
    if n<=1: return True
    x=1<<((n.bit_length()+2)//3)
    while True:
        v=(2*x+n//(x*x))//3
        if v>=x:return x**3==n
        x=v


def square(n):
    return n>=0 and isqrt(n)**2==n


def norm(s,j):
    h=s+1/s-1
    z=2*(1-j*j)/(h*(1+j*j/3))
    return (1-2/z,1+(1+j)/z,1+(1-j)/z)


def test():
    size=0
    for a in range(-18,19):
        for b in range(1,12):
            if gcd(a,b)>1 or a in (-1,0,1) and b==1: continue
            s=Q(a,b)
            for c in range(0,11):
                for d in range(1,9):
                    if gcd(c,d)>1 or c==d: continue
                    j=Q(c,d)
                    A,B,C=norm(s,j)
                    R=4*s**3*(1-j*j)**2/((1+j*j/3)**3*(1+s**3)**2)-1
                    T=2*s*(1-j*j)+(s*s-s+1)*(1+j*j/3)
                    U=(s*s-s+1)*(1+j*j/3)*j
                    assert A+B+C==3
                    assert A*B*C==R/(1+R)
                    assert B*(T-U)==C*(T+U)
                    assert 1-A*B*C==1/(1+R)
                    assert 3*(1-A*B*C)*((s-1)/(s+1))**2==4*(A*B+B*C+C*A)-9-3*A*B*C
                    size+=1
    print('rational identities',size)


def bounds(H=16,D=180):
    sols=fits=tests=0
    for b in range(1,H+1):
        for c in range(-H,H+1):
            if c in (0,b):continue
            B,C=b**3,c**3
            for d in range(-D,D+1):
                if not d or gcd(gcd(b,c),d)!=1:continue
                A=d-B-C
                Z=d**3-27*A*B*C
                if not A or not Z or A*B*C*Z>0:continue

                tests+=1
                g=gcd(A,Z)
                if not cube(A//g) or not cube(Z//g):continue
                fits+=1
                val=(4*d*(A*B+A*C+B*C)-d**3-9*A*B*C)*3*Z
                if fits<=6:print('cube pair',b,c,d,'square',square(val))
                if square(val):
                    sols+=1
                    if sols<=6:print('candidate',b,c,d)
    print('primitive triples',tests,'cube fits',fits,'all conditions',sols)

if __name__=='__main__':
    test()
    bounds(25,600)
