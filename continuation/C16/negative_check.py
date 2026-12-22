"""Verify the scalar comparison symbolically by finite random substitutions.

The signs are checked for inhomogeneous left cochains. Only the positive
group and its coordinate coproducts enter these tests.
"""
from random import Random
from collections import namedtuple

Fields = namedtuple("Fields", "D X T S U A W V J R L Z1 Z2")
half = 2

def terms(g):
    d,x,tau,s,u,a,w,v,j,r,l,z1,z2=g
    t=tau-d
    q=v+s*x
    p=s*d-w
    b=u-tau*d
    m=u-half*d*d
    h=l-x*p-v*d
    return d,x,tau,s,u,a,w,v,j,r,l,z1,z2,t,q,p,b,m,h

def mul(g,k):
    d,x,tau,s,u,a,w,v,j,r,l,z1,z2,t,q,p,b,m,h=terms(g)
    D,X,Tau,S,U,A,W,V,J,R,L,Z1,Z2,T,Q,P,B,M,H=terms(k)
    y=(a+t*x)*D+x*M
    delta=(0,0,0,0,-tau*D,t*X,-s*D,s*X,
           -(tau+s)*W-s*U-(s*tau+half*s*s)*D,
           -(t+s)*V-s*A+(s*t+half*s*s)*X,
           -d*Q-x*P-d*x*S,
           y-b*X+d*Z2,-tau*X)
    return Fields(*((a+b-c)%3 for a,b,c in zip(g,k,delta)))

def closed(g,k):
    d,x,tau,s,u,a,w,v,j,r,l,z1,z2,t,q,p,b,m,h=terms(g)
    D,X,Tau,S,U,A,W,V,J,R,L,Z1,Z2,T,Q,P,B,M,H=terms(k)
    return ((r-t*v)*D-v*M-s*H-half*s*s*D*X-(j-w*tau)*X
            -s*(Z1-d*Z2)-p*Z2)%3

def main():
    rng=Random(121222)
    def free():
        return Fields(*(rng.randrange(3) for _ in Fields._fields))
    for i in range(100000):
        g,k,l=free(),free(),free()
        assert mul(mul(g,k),l)==mul(g,mul(k,l)),(i,g,k,l)
        assert (closed(k,l)-closed(mul(g,k),l)+closed(g,mul(k,l))-closed(g,k))%3==0,(i,g,k,l)
    print("100000 associative triples and closed comparisons passed")

if __name__=="__main__": main()
