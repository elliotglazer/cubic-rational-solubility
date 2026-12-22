"""Finite check for the elliptic pencils on the plus system."""
from itertools import product
from collections import Counter

count=Counter()
for p in (7,13,19,31,37,43,61,67,73,79,97):
    w=next(x for x in range(2,p) if pow(x,3,p)==1)
    mu=[pow(w,i,p) for i in range(3)]
    log={u:i for i,u in enumerate(mu)}
    def inv(x):return pow(x,-1,p)
    def cls(x):return log[pow(x%p,(p-1)//3,p)]
    def M(x):return (x-1)*inv(x)%p
    for X,Y in product(range(2,p),repeat=2):
        A=X*(Y-1);B=Y*(X-1)
        if any(t%p==0 for t in (X-Y,A+1,B+1,X+w,Y+w,X+w*w,Y+w*w)):continue
        count['examined']+=1
        if any(cls(a) for a in (X-Y,A*inv(B+1),B*inv(A+1))):continue
        count['satisfy three cubes']+=1
        lmb=w-w*w
        R=(X+w)*inv(X+w*w)%p;S=(Y+w)*inv(Y+w*w)%p
        U=R**3-1;V=S**3-1
        h=-cls(U*V)
        alpha=cls(U)-cls(V)
        beta=cls(X*Y)-cls((X-1)*(Y-1))
        assert (cls(U*V*(U-V))-h)%3==0
        F=[(R-mu[i])*(S-mu[-i])*(R-mu[-i]*S)%p for i in range(3)]
        assert sum(F[i]*mu[-i] for i in range(3))%p==0
        assert (U*V*(U-V)-F[0]*F[1]*F[2])%p==0
        assert (cls(mu[-1]*F[1])-cls(F[0])+cls(B))%3==0
        a,b=X,Y
        for i in range(3):
            assert cls(a-b)==0
            assert (cls(a*b)-h+beta-i*alpha)%3==0
            assert (cls((a-1)*(b-1))-h-beta+i*alpha)%3==0
            assert (cls(a*b*(a-1)*(b-1))+h)%3==0
            a,b=M(a),M(M(b))
            count['phase moves']+=1
print(count)
