"""Exclude rational degree-four residual divisors by height and discriminant."""
from twelve_exact import *
import random,time

def admissible_gcd(g):
    g=strip(g)
    if g:
        for p in (61,67,71,73,79,83,89,97):
            if p%3!=1 or pow(3,(p-1)//3,p)!=1:
                while g%p==0:g//=p
    return g
def ht_matrix(q,k):
    h=maxdeg(q)
    return [[zero]*j+a+[zero]*(h+k+1-j-len(a)) for a in q for j in range(k+1)]
def bezout(f):
    n=len(f)-1
    b=[[zero]*n for _ in range(n)]
    for i,x in enumerate(f):
        for j,y in enumerate(f):
            if not j or i<j:continue
            u=scale(mul(x,y),j)
            for k in range(j-1,i):
                b[k][i+j-2-k]=add(b[k][i+j-2-k],u)
    for i,x in enumerate(f):
        for j,y in enumerate(f):
            if not j or i>=j-1:continue
            u=scale(mul(x,y),j)
            for k in range(i,j-1):
                b[k][i+j-2-k]=sub(b[k][i+j-2-k],u)
    return b
def pivots_mod(M,target,rng=None,p=1000000009,z=115381398):
    R,C=list(range(len(M))),list(range(len(M[0])))
    if rng:
        rng.shuffle(R);rng.shuffle(C)
    W=[[(M[i][j][0]+M[i][j][1]*z)%p for j in C] for i in R]
    k=0
    for c in range(len(C)):
        i=next((a for a in range(k,len(R)) if W[a][c]),None)
        if i==None:continue
        W[i],W[k]=W[k],W[i];R[i],R[k]=R[k],R[i]
        if c!=k:
            C[c],C[k]=C[k],C[c]
            for j in range(k,len(R)):
                W[j][c],W[j][k]=W[j][k],W[j][c]
        inv=pow(W[k][k],-1,p)
        for j in range(k+1,len(R)):
            if not W[j][k]:continue
            a=W[j][k]*inv%p
            for h in range(k+1,len(C)):
                W[j][h]=(W[j][h]-a*W[k][h])%p
        k+=1
        if k==target:return R[:k],C[:k]
        if k==len(R):break
    return None
def minor(M,sel):
    R,C=sel
    return det([[M[i][j] for j in C] for i in R])
def test(M,target,rng,g=0,reps=4):
    for t in range(reps):
        sel=pivots_mod(M,target,rng if t else None)
        if not sel:return g
        g=admissible_gcd(gcd(g,norm(minor(M,sel))))
        if g==1:break
    return g
def test_height(q,rng):
    g=0
    for k in (3,4,6,8,12,16,24,32):
        M=ht_matrix(q,k)
        if len(M)<k+16:continue
        g=test(M,k+16,rng,g)
        if g==1:return g,k
    return g,k
def test_disc(q,rng):
    f,m=strip_f(discrim(q))
    for s,v in zip((0,1,-1),m):
        if v%2:f=prod(f,[(-s,0),one])
    target=(len(f)-1+6)//2+1
    M=bezout(f)
    g=test(M,target,rng,reps=4)
    return g,target
if __name__=='__main__':
    from sys import argv
    rng=random.Random(311)
    start=time.time()
    stat=Counter(); exceptional=[]
    for i,(r,ab,q) in enumerate(load()):
        if not q:continue
        h=maxdeg(q)
        if h>14:
            if 'd' in argv:continue
            g,k=test_height(q,rng)
            stat['height',k]+=1
            assert g==1,(i,h,k,g)
        else:
            if 'h' in argv:continue
            g,t=test_disc(q,rng)
            stat['disc',t]+=1
            if g!=1:
                exceptional.append(i)
                print('disc',i,h,t,'gcd',g,flush=True)
    if 'd' not in argv:assert sum(v for (s,k),v in stat.items() if s=='height')==226
    if 'h' not in argv:assert exceptional==[1,13,95,107] and sum(v for (s,k),v in stat.items() if s=='disc')==63
    print(stat)
    print('elapsed',time.time()-start)
