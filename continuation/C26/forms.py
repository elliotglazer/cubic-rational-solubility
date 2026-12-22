from fractions import Fraction as Q
from math import prod,gcd
from functools import reduce
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,'../C10')
import compact as C
import mixed as M
import sift
from itertools import product
mons={k:M.mono(k) for k in range(1,7)}
Id=[list(M.unit(i)) for i in range(4)]
def gcdall(vals):
    return reduce(gcd,vals,0)
def primitive(F):
    d=gcdall(F.values())
    return {k:v//d for k,v in F.items() if v}
def model(A,B):
    G={tuple(map(int,k)):c for k,c in C.coeff(Q(A,B)).items()}
    F={k:c*B**(1+k[0]+3*k[1]+3*k[3]) for k,c in G.items()}
    assert all(x.denominator==1 for x in F.values())
    return primitive({k:int(v) for k,v in F.items()})
def mult(A,B):
    D={}
    for m,v in A.items():
        for n,w in B.items():
            k=M.add(m,n);D[k]=D.get(k,0)+v*w
    return D
def tr(F,T,prim=True):
    G={}
    for m,v in F.items():
        H={(0,)*4:v}
        for k,e in enumerate(m):
            if e:
                L={M.unit(i):q for i,q in enumerate(T[k]) if q}
                for j in range(e):H=mult(H,L)
        for n,b in H.items():G[n]=G.get(n,0)+b
    if prim:return primitive(G)
    return G
def val(F,X):
    return sum(b*prod(x**e for x,e in zip(X,k)) for k,b in F.items())
def display(F,p=None):
    if p:
        F={m:(c+p//2)%p-p//2 for m,c in F.items() if c%p}
    return ' '.join(str(c)+''.join(k if i==1 else k+'^'+str(i) for i,k in zip(m,'xyzw') if i) for m,c in sorted(F.items(),reverse=True))
def kernel(F,p):
    M.p=p
    return M.null([[M.deriv(F,i).get(m,0) for i in range(4)] for m in mons[2]])
def rank(F,p,degree):
    M.p=p
    rows=[]
    for i in range(4):
        D=M.deriv(F,i)
        for m in mons[degree-2]:
            rows.append([D.get(M.sub(n,m),0) for n in mons[degree]])
    return len(M.RREF(rows)[1])
if __name__=='__main__':
    for (A,B),N,D in list(sift.surviving(50))[:6]:
        F=model(A,B)
        print(A,B,'height',max(map(abs,F.values())))
        for p,e in sorted(set(N+D+list(sift.divisors(abs(A*B)))+[(3,1)])):
            k=kernel(F,p)
            print(p,'kernel',k,'rank5',rank(F,p,5),display(F,p))
