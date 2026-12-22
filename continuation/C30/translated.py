"""Modular certificate for the generic linear-projection obstruction in translated.md."""
from itertools import combinations,product
from collections import Counter
def run(p,h,s):
 div=lambda a,b:a*pow(b,-1,p)%p
 assert (8*h**3*s-(2*s-1)*(2-s))%p==0
 H=h**3%p;D=(9-8*H)%p;R=H*D%p
 A=(8*H*H-7*H+1)*D%p;B=(9-7*H)%p
 t=div(D*(3-8*H)**2,81);P=(1-t)%p
 F=s*s+2*s+4;G=4*s*s+2*s+1
 alpha=div(-(2-s)*(s+1)*G,2*s*F);beta=div(-(2*s-1)*(s+1)*F,2*s*G)
 d=(alpha-beta)%p; K=div(t*(A-B)**2,P*P)
 ell=div(K-d*d,R);gam=div((1+t)*P,t*(B-A))
 a=div(alpha,d); b=div(-beta,d)
 def coeff(i,j=1):
    U=(ell*beta*i-d*j)*i*div(1,K)%p
    V=(alpha*j+d*i)*j*div(1,K)%p
    aa=(a*j**3-ell*i**3)%p;bb=(b*i**3-div(j**3,ell**2))%p
    J=(-i*i*U-div(j*j*V,ell)+div(i*j*(j*j-ell*i*i),ell*d))%p
    dd=(-a*U**3-b*V**3+div(3*i*i*j*j*(a*U+b*V)-gam*i**3*j**3,K))%p
    return aa,bb,dd,J
 def check(i,j,x,y):
    a,b,c,jj=coeff(i,j)
    return not (a*x**3+b*y**3+c+3*jj*x*y)%p
 def pairs(i,j):
    return [(x,y) for x in range(p) for y in range(p) if check(i,j,x,y)]
 S=[]
 for (x,y),(u,v) in product(pairs(0,1),pairs(1,0)):
    if all(check(i,1,x+i*u,y+i*v) for i in range(1,6)):
        S.append((x,u,y,v))
 print('section count',p,len(S))
 assert len(S)==18
 def rank(T,get=False,base=None):
    R={} if base is None else base.copy()
    for V in T:
        V=list(V)
        while True:
            j=next((i for i,x in enumerate(V) if x),None)
            if j==None: break
            if j in R: V=[(x-V[j]*y)%p for x,y in zip(V,R[j])]
            else:
                R[j]=[div(x,V[j]) for x in V]; break
    return R if get else len(R)
 # Pluecker equations from evaluation restriction to linear section
 triples=list(combinations(range(7),3)); quads=list(combinations(range(7),4))
 def det(X):
    A,B,C=X
    return sum((A[i-2]*B[i-1]-B[i-2]*A[i-1])*C[i] for i in range(3))%p
 def rows(s):
    x,u,y,v=s
    W=[(x,u,0),(0,x,u),(y,v,0),(0,y,v),(1,0,0),(0,1,0),(0,0,1)]
    D={I:det([W[i] for i in I]) for I in triples}
    return [[(-1)**J.index(i)*D[tuple(j for j in J if i!=j)]%p if i in J else 0 for J in quads] for i in range(7)]
 # Degree-six Macaulay check for upper bound 18
 for deg in (6,):
    mon=[m for m in product(range(deg+1),repeat=4) if sum(m)<=deg]
    mon.sort(key=lambda m:(-sum(m),m)); mid={m:i for i,m in enumerate(mon)}
    relations=[]
    for i in range(7):
        a0,b0,d0,j0=coeff(i)
        rel={(0,0,0,0):d0,(1,0,1,0):3*j0,(1,0,0,1):3*j0*i,(0,1,1,0):3*j0*i,(0,1,0,1):3*j0*i*i}
        for k,w in enumerate((1,3,3,1)):
            rel[(3-k,k,0,0)]=a0*w*i**k
            rel[(0,0,3-k,k)]=b0*w*i**k
        for m in mon:
            if sum(m)>deg-3: continue
            V=[0]*len(mon)
            for I,x in rel.items(): V[mid[tuple(a+b for a,b in zip(m,I))]]=x%p
            relations.append(V)
    piv=rank(relations,True)
    rem=[m for i,m in enumerate(mon) if i not in piv]
    print('Macaulay',deg,len(mon),len(piv),len(rem),max(map(sum,rem)))
    assert len(rem)==18 and max(map(sum,rem))==4
 from math import comb
 rs=[rows(s) for s in S]
 cert=Counter()
 def entire(R,start,want):
    if len(R)>=28 or want==0:
        cert[len(R)]+=comb(len(rs)-start,want)
        return
    for i in range(start,len(rs)-want+1): entire(rank(rs[i],True,R),i+1,want-1)
 entire({},0,9)
 print('Plucker rank lower bounds',cert)
 assert cert=={28:48620}
 return cert
if __name__=='__main__':
 run(127,104,45)
