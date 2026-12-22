"""Coinvariants of the 27-line torus under the signed A marking."""
from itertools import product
from fractions import Fraction as F

A=[(a,b,(-a-b)%3) for a,b in product(range(3),repeat=2)]
L=list(product(range(3),repeat=3))
def line(i,a,b):
    return L.index((i,a%3,b%3))

tri1=[tuple(sorted(line(i,a,d+s*a) for a in range(3)))
      for i in range(3) for s in (1,-1) for d in range(3)]
def tritangent(v):
    return tuple(sorted(line(i,v[i],v[(i+1)%3]) for i in range(3)))
tri2=[tritangent(v) for v in L]
tri=tri1+tri2
ref=tritangent((0,0,0))
def sub(x,y):
    return [int(i in x)-int(i in y) for i in range(27)]
def act(v,X):
    a,b,c=v
    out=[0]*27
    for i,(j,r,s) in enumerate(L):
        out[line(j,r+v[j],s+v[(j+1)%3])]=X[i]
    return out

def red(rows,mod=3):
    D=dict()
    for row in rows:
        x=list(row)
        while any(x):
            i=next(i for i,r in enumerate(x) if r)
            if i not in D:
                if mod:
                    D[i]=[a*pow(x[i],-1,mod)%mod for a in x]
                else:D[i]=[F(a,x[i]) for a in x]
                break
            if mod:x=[(a-x[i]*b)%mod for a,b in zip(x,D[i])]
            else:x=[a-x[i]*b for a,b in zip(x,D[i])]
    return D

def image(x,D,mod=3):
    for i,d in sorted(D.items()):
        x=[(a-b*x[i])%mod for a,b in zip(x,d)]
    return [(L[i],r) for i,r in enumerate(x) if r]

if __name__=='__main__':
    N=[sub(t,ref) for t in tri if t!=ref]
    R=[[r-s for r,s in zip(act(v,x),x)] for v in A for x in N]
    for mod in [0,3]:
        print('N',mod,len(red(N,mod)),'I*N',len(red(R,mod)))
    D=red(R)
    print('tri2', [image(sub(t,ref),D) for t in tri2[:3]])
    for i in range(3):
        print('grid',i,[image(sub(t,tri1[6*i]),D) for t in tri1[6*i:6*i+6]])
