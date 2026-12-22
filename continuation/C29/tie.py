"""Exact polynomial certificate for the common tie expression on C14's plane cubic."""
from collections import defaultdict


class Ring:
    """Z[X,N,z]/(N^3+zX^3+z^2,z^2+z+1), in normal form N-degree<3 and z-degree<2."""
    def __init__(self, v):
        self.v = defaultdict(int)
        if type(v) is int:
            self.v[0,0,0] = v
        else:
            for (x,n,z),c in v.items():
                self.inc(x,n,z,c)

    def inc(self,x,n,z,c):
        if n>=3:
            self.inc(x+3,n-3,z+1,-c)
            self.inc(x,n-3,z+2,-c)
        elif z%3==2:
            self.v[x,n,0]-=c
            self.v[x,n,1]-=c
        else:
            self.v[x,n,z%3]+=c

    def __add__(self,b):
        b=cast(b)
        out=Ring(self.v)
        for key,v in b.v.items():out.v[key]+=v
        return out
    __radd__=__add__

    def __mul__(self,b):
        b=cast(b)
        out=Ring(0)
        for (x,n,z),c in self.v.items():
            for (y,m,w),d in b.v.items():
                out.inc(x+y,n+m,z+w,c*d)
        return out
    __rmul__=__mul__

    def __neg__(self):return self*(-1)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return (-self)+b
    def __pow__(self,r):
        out=Ring(1)
        for _ in range(r):out=out*self
        return out
    def nonzero(self):return {k:v for k,v in self.v.items() if v}


def cast(v):return v if isinstance(v,Ring) else Ring(v)


X,N,z=Ring({(1,0,0):1}),Ring({(0,1,0):1}),Ring({(0,0,1):1})
assert not (N**3+z*X**3+z**2).nonzero()
assert not (z**2+z+1).nonzero()
A=(X**2-N)*(N**2-z*X)*(1-z*X)*(X-z*N)*(N-z)
B=(X**2-z*N)*(N**2-X)*(1-z**2*X)*(X-z**2*N)*(N-z**2)
D0=z*(X**3-z**2)
D1=N*X*(1-z**2)
g=z*X**2-z**2*X*N+z**2*N**2-z*X-N+1
lhs=3*A*(D0-D1)*(N**2-X)**3
rhs=-(z**2)*B*D0*g**3
assert lhs.nonzero()
assert lhs.nonzero()==rhs.nonzero()
print('Equal nonzero normal forms with',len(lhs.nonzero()),'terms.')
