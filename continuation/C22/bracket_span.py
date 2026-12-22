"""Explore intrinsic Kummer identities of signed graph in Gale chart."""
from random import Random
from math import prod
from itertools import product, combinations
from functools import lru_cache
from collections import Counter

rng=Random(2263)
J=range(3)
L=list(product(J,repeat=3))
def coord(v):
    i,a,b=v
    return ((a+b,-a,-b)[i],-i,a-b)
def bi(v,w):
    x,y=coord(v),coord(w)
    return [x[i]*y[j]+(x[j]*y[i] if i!=j else 0) for i in J for j in range(i,3)]
def frame(v,a,b,r):
    k,x,y=v
    if k==0:
        return [[int(i==j) for j in range(6)] for i in [(x+y)%3,3+(x-y)%3]]
    c=y if k==1 else x
    p=lambda i:(i+x)%3 if k==1 else (-i-y)%3
    return [[(a[i]-r[c])*int(i==j)+(b[p(i)]-r[c])*int(p(i)+3==j) for j in range(6)] for i in (0,1)]
def det(mat,p):
    out=1
    for i in range(6):
        j=next((j for j in range(i,6) if mat[j][i]%p),None)
        if j==None:return 0
        if j!=i:mat[i],mat[j]=mat[j],mat[i];out=-out
        z=mat[i][i]%p
        out=out*z%p
        r=pow(z,-1,p)
        for j in range(i+1,6):
            if mat[j][i]%p:
                t=mat[j][i]*r%p
                mat[j]=[(a-b*t)%p for a,b in zip(mat[j],mat[i])]
    return out
def sample(p,niter=100,check=1):
    zeta=next(z for z in range(2,p) if (z*z+z+1)%p==0)
    # cubic residue character
    def val(x):
        return {1:0,zeta:1,zeta**2%p:2}[pow(x,(p-1)//3,p)]
    for _ in range(niter):
        xs=rng.sample(range(p),6)
        a,b=xs[:3],xs[3:]
        q=rng.randrange(1,p-1)
        r=[t for t in range(p) if (prod(x-t for x in b)+q*prod(x-t for x in a))%p==0]
        if len(r)!=3:continue
        rng.shuffle(r)
        R=[[1]*6,a+b]
        ff=[frame(v,a,b,r) for v in L]
        readings={}
        for i,j in combinations(range(27),2):
            k=det(R+ff[i]+ff[j],p)
            if k:readings[i,j]=val(k)
        assert len(readings)==216
        H=prod(a[0]-y for y in b)
        G=prod(x-b[0] for x in a)
        D=prod(a[i]-a[(i+1)%3] for i in J)
        psi=(a[0]-r[0])*(a[1]-r[1])*pow((a[0]-r[1])*(a[1]-r[0]),-1,p)
        nums=[H*pow(q*G,-1,p),G*D,q,1+q,H,G,D,psi]
        nums.extend(prod(x-y for x in a) for y in b)
        nums.extend(prod(x-y for y in b) for x in a)
        nums.extend(prod(x-y for y in r) for x in a)
        nums.extend(prod(x-y for x in a) for y in r)
        nums.extend(prod(a[i]-r[(d-i)%3] for i in J) for d in J)
        nums.extend((x-y) for x in a for y in b)
        nums.extend((x-y) for x in a for y in r)
        nums.extend((x-y) for x in b for y in r)
        yield readings,[val(x) for x in nums]
def span(rows):
    d={}
    for i,x in enumerate(rows):
        x=[y%3 for y in x]+[int(j==i) for j in range(len(rows))]
        for j,y in enumerate(x[:len(rows[0])]):
            y=x[j]
            if not y:continue
            if j not in d:
                d[j]=[y*z%3 for z in x]
                break
            x=[(a-y*b)%3 for a,b in zip(x,d[j])]
    def solve(x):
        v=[y%3 for y in x]+[0]*len(rows)
        for i,z in sorted(d.items()):
            if v[i]:v=[(a-v[i]*b)%3 for a,b in zip(v,z)]
        if any(v[:len(rows[0])]):return None
        return {i:-a%3 for i,a in enumerate(v[len(rows[0]):]) if a}
    return d,solve
def named(v,names=None):
    if v==None:return '--'
    return ''.join(('+' if y==1 else '-')+str(i if not names else names[i]) for i,y in v.items())
def data():
    samples=[s for p in (13,19,31,37,43,61,67) for s in sample(p,45)]
    skew=list(samples[0][0])
    assert all(list(s)==skew for s,t in samples)
    n=len(samples)
    print('samples',n)
    gauge=[[int(i in st) for st in skew] for i in range(27)]
    digits=list(map(list,zip(*(bi(L[i],L[j]) for i,j in skew))))
    obs=[[t[st] for st in skew] for t,_ in samples]
    extras=list(map(list,zip(*(w for t,w in samples))))
    vals=span(gauge+digits+obs)
    print('gauge',len(span(gauge)[0]),'with digits',len(span(gauge+digits)[0]),'with samples',len(vals[0]))
    pivots=sorted(vals[0])
    rows=[[v[k] for k in pivots] for v in gauge+digits+obs]
    relations=[]
    for k in range(len(rows)):
        if k<33:continue
        rel=span(rows[:k])[1](rows[k])
        if rel is not None:
            rel[k]=2
            relations.append(rel)
    def ext(v):
        return [sum(y*v[j-33] for j,y in rel.items() if j>=33)%3 for rel in relations]
    digs=[[-rel.get(i,0)%3 for rel in relations] for i in range(27,33)]
    print('formal signed sample dimension',len(relations))
    sub=span(digs)
    labels=['T0','GΔ','q','1+q','H','G','Δ','ψ']+[f'{x}{j}' for x in ('G','H','M','Mp','R') for j in J]+[f'{c}{i}{j}' for c in ('A','B','C') for i,j in product(J,repeat=2)]
    dlabels=['ρ','c','b','F','T','ψ']
    print('rank digits',len(sub[0]),'rank signed factors',len(span([ext(v) for v in extras])[0]))
    for l,v in zip(labels,extras):print(l,named(sub[1](ext(v)),dlabels))
    return labels,dlabels,[ext(v) for v in extras],digs
if __name__=='__main__':data()
