"""Small-field checks of the rescaled formulas and the identities in rank.md."""
from itertools import product
from math import comb
from collections import Counter

counts=Counter()
for p in (7,13,19,31,37,43,61,67,73,79,97):
    w=next(x for x in range(2,p) if pow(x,3,p)==1)
    lmb=(w-w*w)%p
    log={pow(w,i,p):i for i in range(3)}
    def inv(x): return pow(x,-1,p)
    def cls(x): return log[pow(x%p,(p-1)//3,p)]
    def phi(x): return cls(1-w*x)-cls(1-w*w*x)
    for u,v in product(range(1,p),repeat=2):
        if u==v:continue
        D=u*v*(u-v)
        xx=-3*u*v; yy=lmb**3*u*v*(u+v)*inv(2)
        assert (yy**2-xx**3+27*D**2*inv(4))%p==0
        assert (cls(yy+lmb**3*D*inv(2))-cls(v)+cls(u))%3==0
        counts['point identity']+=1
    for X,Y in product(range(2,p),repeat=2):
        A=X*(Y-1);B=Y*(X-1)
        if any(t%p==0 for t in (X-Y,A+1,B+1,X+w,Y+w,X+w*w,Y+w*w)):continue
        R=(X+w)*inv(X+w*w)%p
        S=(Y+w)*inv(Y+w*w)%p
        x=R**3*inv(R**3-1)%p
        y=S**3*inv(S**3-1)%p
        I=phi(R)-phi(S)-phi(S*inv(R))+cls(w)
        II=phi(R)+phi(S)-2*cls(w)
        value=(R*R+R+1)*(S*S+S+1)*inv(R*R+R*S+S*S)%p
        scalar=(cls(x)+cls(y))%3==0
        old=scalar and II%3==0 and (cls(value)+cls(lmb))%3==0
        new=all(cls(t)==0 for t in (X*Y,(X-1)*(Y-1),(A+1)*(B+1)))
        assert old==new
        if new:
            assert (I-2*(cls(A)-cls(B+1)))%3==0
            assert (cls(x)+cls(X*(X-1)))%3==0
            assert (cls(x-y)-cls(X-Y))%3==0
            assert ((A+1)*(B+1)-X*Y-(X-1)*(Y-1)-X*Y*(X-1)*(Y-1))%p==0
            counts['rescaled passes']+=1
        counts['rescaled pairs']+=1

for p in (7,13):
    print("Y^2=X^3+1 over F_%d:"%p,1+sum((y*y-x**3-1)%p==0 for x,y in product(range(p),repeat=2)))
assert not any((w*w+u**4-6*u*u*v*v-3*v**4)%9==0 for u,v,w in product(range(9),repeat=3) if u%3 or v%3)
print(counts)
