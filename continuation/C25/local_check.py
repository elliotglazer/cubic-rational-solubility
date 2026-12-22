"""Local tests at tame ramified primes of the first parameter family."""
from fractions import Fraction as F
from math import gcd,isqrt
from trace_search import trace

candidates=[(-8,1,9),(-15,-4,13),(-6,-14,23),(-38,-35,43)]

def model(S,H,R):
    s,h=F(S,R),F(H,R)
    n,delta,t,z=trace(s,h)
    a=n*(n-h*h)-h*(h*s+h*h)
    b=n*(-h*s-h*h)-h*(n-h*h)+h*(-h*s-h*h)
    A,B=(a/b).numerator,(a/b).denominator
    tr=(1+h**3)**2/n**3-2
    r0=(h**3*tr-2)/((tr-2)*(1+h**3))
    d=(1+h**6-h**3*tr)/((tr-2)**2*(1+h**3)**2)
    return -1/(27*d),r0,A,B

def factors(a):
    n=abs(a)
    ans=[]
    for k in range(2,min(isqrt(n),500000)+1):
        if k*k>n:break
        if n%k==0:
            ct=0
            while n%k==0:
                n//=k
                ct+=1
            ans.append((k,ct))
    if n>1:ans.append((n,1))
    return ans

def place(x,p):
    x=F(x)
    if not x:raise ValueError
    v,a,b=0,x.numerator,x.denominator
    while a%p==0:
        v+=1;a//=p
    while b%p==0:
        v-=1;b//=p
    return v, a*pow(b,-1,p)%p

def checks(P,R,A,B):
    norm=A*A-A*B+B*B
    for l,k in factors(norm):
        if l<5 or k%3==0:continue
        assert l%3==1
        root=-A*pow(B,-1,l)%l
        assert (root*root+root+1)%l==0
        # At this embedding M=A+B*zeta has order k, barM is a unit.
        barM=(A-B-A*(-1))%l
        u=pow((norm//(l**k))*pow(barM,-2,l),pow(k,-1,3),l)
        vp,up=place(P,l)
        vr,ur=place(R,l)
        ratio=up*pow(u,-vp,l)%l
        power=pow(ratio,(l-1)//3,l)
        print('  prime',l,'uniformizer',u,'P',vp,up,'R',vr,ur,'P norm?',power==1)

if __name__=='__main__':
    for S,H,R in candidates:
        P,r,a,b=model(S,H,R)
        print(S,H,R,'M',a,b,'N',factors(a*a-a*b+b*b))
        print('P',P,'R',r)
        print('P factors',factors(P.numerator),factors(P.denominator),'R denom',factors(r.denominator))
        checks(P,r,a,b)
