from fractions import Fraction as Q
from itertools import product
from math import lcm
import sys
sys.path.insert(0,'../C10')
from compact import coeff

def detbareiss(mat):
    n=len(mat)
    A=[list(r) for r in mat]
    c=1;s=1
    for i in range(n-1):
        if not A[i][i]:
            k=next(j for j in range(i+1,n) if A[j][i])
            A[i],A[k]=A[k],A[i]
            s=-s
        a=A[i][i]
        for j in range(i+1,n):
            b=A[j][i]
            for k in range(i+1,n):A[j][k]=(A[j][k]*a-b*A[i][k])//c
        c=a
    return s*A[-1][-1]
def macaulay(F):
    from forms import tr
    F=tr(F,[[1,2,3,4],[0,1,2,3],[0,0,1,2],[0,0,0,1]],False)
    d=lcm(*(q.denominator for q in F.values()))
    F={m:int(d*q) for m,q in F.items()}
    mons=[k for k in product(range(6),repeat=4) if sum(k)==5]
    R=[]
    J=[]
    for a,m in enumerate(mons):
        piv=[i for i,j in enumerate(m) if j>=2]
        i=piv[0]
        if len(piv)>1:J.append(a)
        R.append([F.get(tuple(t-s+3*int(i==u) for u,(t,s) in enumerate(zip(n,m))),0)*(n[i]-m[i]+3) for n in mons])
    d1=detbareiss(R)
    d2=detbareiss([[R[i][j] for j in J] for i in J])
    return Q(d1,d2*(3*d)**32)
def disc(u):return macaulay({tuple(map(int,m)):v for m,v in coeff(u).items()})
def fac(n):
    out=[]
    for p in range(2,10000):
        if n==1:break
        v=0
        while n%p==0:n//=p;v+=1
        if v:out.append((p,v))
    if n!=1:out.append((n,'?'))
    return out
def target(u):
 return 6**24 * u**14 * (1-3*u**3)**24 * (1-4*u**3)**19 * (1+3*u**2-4*u**3)**14
if __name__=='__main__':
 assert macaulay({tuple(3*int(i==j) for i in range(4)):1 for j in range(4)})==1
 for u in range(-1,-202,-1):
  assert disc(Q(u))==target(u),u
 print('Fermat normalized. 201 compact cubics verified.')
