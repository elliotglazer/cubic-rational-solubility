"""Exact calculations for the exceptional array of cubic-pencils.md."""
from math import prod


class H:
    """The power basis 1,h,h^2, with h^3=1-3h^2."""
    def __init__(self,a=0,b=0,c=0):
        self.coeff=(a,b,c)
    @staticmethod
    def cast(x):
        return x if isinstance(x,H) else H(x)
    def __add__(self,v):
        return H(*(x+y for x,y in zip(self.coeff,self.cast(v).coeff)))
    __radd__=__add__
    def __neg__(self):
        return H(*[-v for v in self.coeff])
    def __sub__(self,v):
        return self+(-self.cast(v))
    def __rsub__(self,v):
        return self.cast(v)-self
    def __mul__(self,v):
        out=[0]*5
        for i,x in enumerate(self.coeff):
            for j,y in enumerate(self.cast(v).coeff):
                out[i+j]+=x*y
        for j in [4,3]:
            out[j-3]+=out[j]
            out[j-1]-=3*out[j]
        return H(*out[:3])
    __rmul__=__mul__
    def __pow__(self,i):
        assert i>=0
        return prod([self]*i,start=H(1))
    def __eq__(self,v):
        return self.coeff==self.cast(v).coeff
    def __repr__(self):
        return str(self.coeff)


def wronskian(A,B):
    return [sum((i-j)*x*y for i,x in enumerate(A) for j,y in enumerate(B)
                if i+j==k+1) for k in range(5)]


def witness():
    x=H(0,1)
    h=[x,-1-3*x-x*x,x*x+2*x-2]
    Y=[v*v+3*v for v in h]
    assert prod(h)==prod(Y)==1 and sum(h)==-3 and sum(Y)==0
    for j,z in enumerate(Y):
        assert z*h[j]==1 and z**3-3*z-1==0
        assert -Y[(j-1)%3]==1+h[j]
    h3=[v**3 for v in h]
    assert sum(h3)==-24 and sum(a*b for a,b in zip(h3,h3[1:]+h3[:1]))==3
    B=[(Y[(j+2)%3]-Y[(j+1)%3])*Y[j]**3 for j in range(3)]
    assert prod(B)==9 and sum(B)==sum(x*y for x,y in zip(B,h3))==0
    P=[[-a*b*b,b*(b-a),b-a,H(1)] for a,b in zip(h,h[1:]+h[:1])]
    for col in zip(*P):
        assert sum(r*v for r,v in zip(col,Y[1:]+Y[:1]))==0
    W=wronskian(*P[:2])
    assert W==[3*Y[0]*n for n in [1,2,0,-4,1]]
    assert sum(a*b*b for a,b in zip(h,h[1:]+h[:1]))==3
    print('P rows for T/theta in the h basis:',P)
    print('Wronskian in increasing order:',W)
    print('Column product',prod(B),'nonlinear pencil product',prod(Y))
    print('All cubic-field identities passed.')


if __name__=='__main__':
    witness()
