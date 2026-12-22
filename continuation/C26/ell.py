from fractions import Fraction as Q
import sift
from math import gcd
P=(Q(2),Q(4))
def add(P,Q):
    if not P:return Q
    if not Q:return P
    x,y=P;a,b=Q
    if x==a:
        if y+b==0:return
        l=3*x*x/(2*y)
    else:l=(y-b)/(x-a)
    z=l*l-x-a
    return (z,l*(a-z)-b)
def mult(n,P):
    if n<0:return mult(-n,(P[0],-P[1]))
    T=None
    while n:
        if n%2:T=add(T,P)
        n//=2
        P=add(P,P)
    return T
def small(n):
    val=[]
    for p in sift.prime_list:
        if n%p==0:
            n,v=sift.remove(n,p)
            val.append((p,v))
    return val,str(n) if n<1e12 else ('L'+str(len(str(n))))
if __name__=='__main__':
    sift.prime_list=list(sift.primes(10000))
    for n in [1,2,3,4,5,6,7,8,9,10,12,15,18,21,27,54,81]:
        R=mult(n,P)
        u=R[1]/4;a,b=u.numerator,u.denominator
        assert (-R[0]/2)**3==1-2*u*u
        print(n,small(abs(a)),small(b),small(abs(b**3-3*a**3)),small(abs(b**3-4*a**3)))
