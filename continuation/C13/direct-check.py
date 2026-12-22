"""Finite checks of direct.md graph counts and signed higher controls.

All vector operations are over F_3. The matrix tests construct synthetic
spaces satisfying the hypotheses. They do not check geometric existence.
"""
from itertools import product
from pathlib import Path
from random import Random
import runpy

rng=Random(85311)
def rank(rows):
    piv={}
    for row in rows:
        v=list(row)
        for j,x in enumerate(v):
            x%=3
            if not x: continue
            if j not in piv:
                piv[j]=[(x*y)%3 for y in v]
                break
            w=piv[j]
            for i in range(j,len(v)):v[i]=(v[i]-x*w[i])%3
    return len(piv)
def intersection_dim(X,Y):return rank(X)+rank(Y)-rank(X+Y)
def unit(N,i):return [int(j==i) for j in range(N)]
def random_vec(n):return [rng.randrange(3) for _ in range(n)]
def zeros(n):return [0]*n
def dot(x,y):return sum(a*b for a,b in zip(x,y))%3
seen=set()
for z,h,p in product(range(5),range(5),range(7)):
    if h>z or h>p: continue
    for repeat in range(7):
        d=z+3
        q=p+2
        U=d+q
        # f is first axis. FD loses z dimensions on the second axis.
        Drows=[unit(U,i) for i in range(d)]
        R=Drows[:2]
        M=[random_vec(d) for i in range(q)]
        for i in range(h):
            M[i][3:]=unit(z,i)
        H=R+[m+unit(q,j) for j,m in enumerate(M)]
        FH=[x+zeros(U) for x in H]+[zeros(U)+x for x in H]
        FR=[x+zeros(U) for x in R]+[zeros(U)+x for x in R]
        P0=[x+zeros(U) for x in Drows]+[zeros(U)+x for x in Drows[:3]]
        extra=[]
        for i in range(p):
            if i<h: v=unit(2*U,U+d+i)
            else:
                f=rng.randrange(3)
                v=[(x+f*y)%3 for x,y in zip(unit(2*U,U+d+i),unit(2*U,d+i))]
                v[:d]=random_vec(d);v[U:U+d]=random_vec(d)
            extra.append(v)
        Pi=P0+extra
        a=rank(Pi+FH)-2*U+z
        assert h<=a<=z
        t=z-a
        g=1+repeat%3
        b=4+z
        e0=b+6
        m=b+h-z
        # T/E0 costs g on P0, plus p-h on extra rows.
        Tdim=e0+g+p-h
        U1=Tdim+m+3
        def row(x,u):return u+x
        L=[row(zeros(2*U),unit(U1,i)) for i in range(e0)]
        X=[unit(g,i) for i in range(g)]+[random_vec(g) for _ in range(len(P0)-g)]
        for x,u in zip(P0,X):L.append(row(x,zeros(e0)+u+zeros(U1-e0-g)))
        for i,x in enumerate(extra):
            u=zeros(U1) if i<h else unit(U1,e0+g+i-h)
            L.append(row(x,u))
        J1=[unit(U1,i) for i in range(b)]+[unit(U1,e0+i) for i in range(g)]
        for i in range(3):J1.append(random_vec(Tdim)+unit(3,i)+zeros(m))
        assert U1-rank(J1)==e0+p-z
        assert intersection_dim(J1,[unit(U1,i) for i in range(Tdim)])==g+b
        envelope=[row(zeros(2*U),u) for u in J1]+[row(x,zeros(U1)) for x in FH]
        # B is intersection, A is dual ambient quotient by L and envelope.
        B=intersection_dim(L,envelope)
        A=U1+2*U-rank(L+envelope)
        assert (A,B)==(b,4+b)
        assert A-t-m==a-h and intersection_dim(Pi,FH)==4+p-a
        seen.add((z,h,p,a))
print('Compact synthetic graph profiles',len(seen))
assert any(z>a>h for z,h,p,a in seen)
# Primary radical rank with unknown plane-plane and mixed-plane blocks.
checks=0
for t,c0,l in product(range(5),range(4),range(4)):
    r=2*l
    n=2*t+c0+r
    for _ in range(20):
        P=[zeros(n) for i in range(n)]
        for i in range(t):
            P[i][i+t],P[i+t][i]=1,2
            for j in [*range(i),*range(2*t+c0,n)]:
                x=rng.randrange(3)
                P[i][j],P[j][i]=x,-x
        for i in range(2*t+c0,n,2):
            P[i][i+1],P[i+1][i]=1,2
        assert n-rank(P)==c0
        checks+=1
print('Primary radical matrix checks',checks)
# Independently exercise all S, including the alpha-alpha transfer.
control=runpy.run_path(str(Path(__file__).parent.parent/'C23'/'nu-check.py'))
elt,mul,powr,comm,inv=[control[k] for k in ('elt','mul','powr','comm','inv')]
a,b=elt(r=(1,0)),elt(r=(0,1))
checked=0
for i,j,k in product(range(3),repeat=3):
    mul.__globals__['Srows']=((i,j),(j,k))
    for _ in range(10):
        vec=lambda: tuple(random_vec(2))
        h=elt(m=1,L=vec(),d=vec(),VJ=rng.randrange(3),VS=rng.randrange(3))
        U=elt()
        for s in range(3):
            g=powr(a,s)
            U=mul(U,mul(mul(g,h),inv(g)))
        assert U[1:5]==elt()[1:5]
        assert U[6]==0 and U[7]==i
        w=comm(b,powr(a,3))
        assert w[8]%3 in (i,-i%3)
        assert w[:8]==elt()[:8]
        f=elt(n=2,L=vec(),d=vec(),VJ=rng.randrange(3),VS=rng.randrange(3))
        assert (powr(mul(f,U),2)[7]-powr(f,2)[7])%3==2*i%3
        assert (powr(mul(f,w),2)[8]-powr(f,2)[8])%3==2*w[8]%3
        checked+=1
print('Full symmetric transfer and cube commutator checks',checked)
