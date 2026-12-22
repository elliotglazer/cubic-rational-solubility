"""Small finite consistency checks of the minus- and plus-sign identities.
All arithmetic is integer arithmetic modulo the displayed primes.
The tests do not certify geometric realizability.
"""
from collections import Counter
from itertools import product
S=Counter()
for p in (7,13,19,31,37,43,61,67,73,79,97):
    w=next(x for x in range(2,p) if pow(x,3,p)==1)
    mu=[1,w,w*w%p];log={u:i for i,u in enumerate(mu)}
    def inv(x):return pow(x,-1,p)
    def cls(x):return log[pow(x%p,(p-1)//3,p)]
    def J(x):return cls(x-w)-cls(x-w*w)
    def L(x):return cls(x*x+x+1)
    def V(r,s):
        return ((-J(r)-J(r*s)+J(s*inv(r))+cls(w))%3,
                (-J(s)-J(r*s)-J(s*inv(r)))%3,
                (L(r)+L(s)+L(r*s)+cls(s*s+r*s+r*r)-cls(3))%3)
    for r,s in product(range(1,p),repeat=2):
        if any(a%p==0 for a in (r**3-1,s**3-1,r**3*s**3-1,s**3-r**3)):continue
        y=(s**3-1)*inv(r**3-1)%p;x=(y+s**3)%p
        e,f,t=V(r,s)
        assert V(s,r)==(f,e,t)
        assert (V(w*r,s)[1]-f-cls(y-1)+cls(x))%3==0
        assert (V(r,w*s)[0]-e-cls(y-1)+cls(x))%3==0
        A=(cls(x)+cls(y-1)-2*cls(y))%3
        D=(r-1)**2*inv(r*r+r+1)*(s**3-1)%p
        assert D==(r-1)**3*y%p
        G=[]
        for z in mu:
            q=3*(s-z)*(r*s-z)*(s-z*r)*inv(r*r+r+1)%p
            assert q==((s-z)**3-D)%p
            G.append(cls(q))
        assert (G[1:]==[0,0])==(f==t==0)
        assert (G==[0,0,0])==(A==f==t==0)
        S['minus']+=1
        if A==f==t==0:S['minus satisfying three tests']+=1
    for X,Y in product(range(2,p),repeat=2):
        a=X*(Y-1);b=Y*(X-1)
        if any(t%p==0 for t in [X-Y,a+1,b+1,X+w*w,Y+w*w,X+w,Y+w]):continue
        R=(X+w)*inv(X+w*w)%p
        T=(Y+w)*inv(Y+w*w)%p
        A=(R**3-1)*(1-T**3)*inv(R**3-T**3)%p
        Z=cls(w)
        def phi(z):return cls(1-w*z)-cls(1-w*w*z)
        test=(cls(A)==0 and (phi(R)-phi(T)-phi(T*inv(R))+Z)%3==0
              and cls((w-w*w)*(R-T)*inv((R-1)*(T-1)))==0)
        alt=(cls(X-Y)==cls(a*inv(b+1))==cls(b*inv(a+1))==0)
        assert test==alt
        assert (phi(R)+phi(T)-2*Z)%3==cls(X*Y*inv((X-1)*(Y-1)))
        S['plus']+=1
        if test:S['plus satisfying three tests']+=1
print(S)
