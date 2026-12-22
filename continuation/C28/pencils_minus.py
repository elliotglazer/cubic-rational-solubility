"""Check the phase changes, constants and two pencils on the minus system."""
from itertools import product
from collections import Counter

count=Counter()
for p in (7,13,19,31,37,43,61,67,73,79,97):
    w=next(x for x in range(2,p) if pow(x,3,p)==1)
    mu=[pow(w,i,p) for i in range(3)]
    log={u:i for i,u in enumerate(mu)}
    def inv(x):return pow(x,-1,p)
    def cls(x):return log[pow(x%p,(p-1)//3,p)]
    def J(x):return cls(x-w)-cls(x-w*w)
    for r,s in product(range(1,p),repeat=2):
        if any(a%p==0 for a in (r**3-1,s**3-1,r**3*s**3-1,s**3-r**3)):continue
        count['examined']+=1
        y=(s**3-1)*inv(r**3-1)%p
        x=(y+s**3)%p
        D=[(r-z)**3*y%p for z in mu]
        G=[(s-z)**3-D[0] for z in mu]
        if any(cls(g) for g in G):continue
        count['satisfy three cubes']+=1
        alpha=cls(x)-cls(y)
        beta=-J(r)-J(r*s)+J(s*inv(r))+cls(w)
        for i,v in product(range(3),(1,2)):
            T=(s-mu[i])**3-D[v]
            assert (cls(D[v]*T)+cls(y)+i*v*alpha-v*beta)%3==0
            count['shifted pairs']+=1
        t=inv(s)
        F=[(r-mu[i])*(t-mu[-i])*(r-mu[-i]*t)%p for i in range(3)]
        assert sum(F[i]*mu[-i] for i in range(3))%p==0
        U=r**3-1;V=t**3-1
        assert (U*V*(U-V)-F[0]*F[1]*F[2])%p==0
        ell=alpha-cls(y)
        assert (cls(U*V*(U-V))-ell)%3==0
        assert (cls(V)-cls(U)-cls(y))%3==0
        assert (cls(mu[-1]*F[1])-cls(F[0])-beta+ell)%3==0
        count['paired pencils']+=1
print(count)
