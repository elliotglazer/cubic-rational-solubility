"""Arithmetic in Q[d,k]/(k^3-k-d)."""
from collections import Counter


class Poly:
    def __init__(self, p):
        self.v = Counter({(0, 0):p}) if isinstance(p,int) else p
    def __add__(self,o):
        if not isinstance(o,Poly): o=Poly(o)
        s=self.v.copy(); s.update(o.v); return Poly(s)
    def __mul__(self,o):
        if not isinstance(o,Poly): o=Poly(o)
        s=Counter()
        for (a,b),c in self.v.items():
            for (i,j),n in o.v.items():
                if a+i<3: s[(a+i,b+j)]+=c*n
                else:
                    s[(a+i-2,b+j)]+=c*n
                    s[(a+i-3,b+j+1)]+=c*n
        return Poly(s)
    __radd__=__add__
    __rmul__=__mul__
    def __pow__(self,n):return self*(self**(n-1)) if n else Poly(1)
    def __neg__(self):return self*(-1)
    def __sub__(self,o):return self+(-o)
    def __rsub__(self,o):return -self+o
    def __repr__(self):
        return str({t:x for t,x in sorted(self.v.items()) if x})


k=Poly(Counter({(1,0):1}))
d=Poly(Counter({(0,1):1}))
den=4*(3*k*k-1)
num=9*k*k-27*d*k-5
print('C coefficient x 2den^2', -24*num*num*k + 36*num*k*den -54*d*num*den +27*d*den*den)
print('const x den^3', -4*num**3+9*num*num*den-den**3)
