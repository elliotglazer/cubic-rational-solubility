from signed_pure import *
from signed6inv import ram
import signed6low as lo
from itertools import product
from collections import Counter
import sys
def determinant(M):
    P={0:o}
    for row in M:
        Q={}
        for mask,a in P.items():
            for j,b in enumerate(row):
                if not b or mask>>j&1:continue
                n=mask+(1<<j)
                Q[n]=(sub if bin(mask>>j).count('1')%2 else add)(Q.get(n,[]),mul(a,b))
        P=Q
    return P.get((1<<len(M))-1,[])
def discr(F):
    # Bezoutian of the two homogeneous partials
    a=[scale(F[i],i) for i in range(1,7)]
    b=[scale(F[i],6-i) for i in range(6)]
    M=[[[] for j in range(5)] for i in range(5)]
    for i in range(6):
        for j in range(i):
            c=sub(mul(a[i],b[j]),mul(a[j],b[i]))
            for k in range(i-j):
                M[i-1-k][j+k]=add(M[i-1-k][j+k],c)
    return determinant(M)
def dense(f):
    return trim([f.get(i,0)%p for i in range(1+max(f,default=0))])
def entries(l,profile,base):
    out=[]
    for i,a in enumerate(base):
        for j in range(i,len(base)):
            co=lo.norm(l,profile,a,base[j])
            out.append((i,j,[dense(h) for h in co]))
    return out
def vals(co,t):
    F=[[] for i in range(7)]
    for i,j,Q in co:
        f=t[i]*t[j]*(2 if i!=j else 1)
        if f:F=[add(z,scale(g,f)) for z,g in zip(F,Q)]
    return F
def proj(n):
    for i in range(n):
        for r in product(range(p),repeat=n-i-1):yield [0]*i+[1]+list(r)
def go(K):
    lo.setprime(13,3)
    ctr=Counter()
    for k,idx,l,prof,bound in lo.data(K):
        base=lo.solve(l,prof);n=len(base)
        if not n:continue
        co=entries(l,prof,base)
        c=Counter();good=[]
        for t in proj(n):
            F=vals(co,t)
            disc=discr(F)
            r2=ram(disc,2) if disc else -1
            if r2<=12:good.append((t,r2))
            ctr[(k,r2<=12)]+=1
            c[r2]+=1
        print(k,idx,prof,n,dict(sorted(c.items())),len(good),good[:10])
    print(ctr)
if __name__=='__main__':go(int(sys.argv[1]))
