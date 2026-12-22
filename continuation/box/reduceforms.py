"""Exact integral changes on the seven C26 models. Run from this directory."""
import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'C26'))
from points import roots
from forms import *
sift.prime_list=list(sift.primes(100000))
params=[(-57,64),(-24,73),(-72,163),(-192,73),(-513,325),(-171,919),(8,279)]
def tp(X):return list(map(list,zip(*X)))
def sub(x,y,z):return [a-z*b for a,b in zip(x,y)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mat(A,B):return [[dot(a,b) for b in tp(B)] for a in A]
def lll(X,wt):
    X=tp(X)
    def gs():
        R=[];G=[];V=[]
        for x in X:
            v=[Q(a*b) for a,b in zip(x,wt)]
            q=[dot(v,r)/g for r,g in zip(R,G)]
            for r,u in zip(R,q):v=sub(v,r,u)
            R.append(v);G.append(dot(v,v));V.append(q)
        return G,V
    i=1
    while i<len(X):
        G,V=gs()
        for j in range(i-1,-1,-1):
            k=round(V[i][j])
            if k:
                X[i]=sub(X[i],X[j],k)
                G,V=gs()
        if G[i]>=(Q(99,100)-V[i][i-1]**2)*G[i-1]:i+=1
        else:
            X[i],X[i-1]=X[i-1],X[i]
            i=max(1,i-1)
    return tp(X)
def space(p,n):
    for piv in itertools.combinations(range(4),n):
        free=[(i,j) for i in piv for j in range(4) if j not in piv and j>i]
        for v in itertools.product(range(p),repeat=len(free)):
            A=[row[:] for row in Id]
            for i in piv:A[i][i]=p
            for (i,j),k in zip(free,v):A[i][j]=k
            yield A
def linear(F,p):
    # first column with unit evaluation
    T=[row[:] for row in Id]
    for vec in list(Id)+list(itertools.product(range(4),repeat=4)):
        if val(F,vec)%p:
            k=next(i for i,v in enumerate(vec) if v==1) if 1 in vec else None
            if k is not None:break
    T[0],T[k]=T[k],T[0];T[0]=vec
    V=tp(T)
    G=tr(F,V)
    rb=[]
    for j in [1,2,3]:
        h=[G.get(tuple(int(l==j)*(3-i)+int(l==0)*i for l in range(4)),0) for i in range(4)]
        rb.append(roots(h,p))
    for r in itertools.product(*rb):
        W=[row[:] for row in Id];W[0]=[p,*r]
        yield mat(V,W)
def candidates(F,p):
    if p<=3:
        for n in [1,2,3]:
            for A in space(p,n):yield A,n
        return
    for X in linear(F,p):yield X,1
    V=kernel(F,p)
    if len(V) in (1,2):
        M.p=p
        piv=M.RREF(V)[1]
        for i in range(4):
            if i not in piv:V.append([p*x for x in Id[i]])
        yield tp(V),4-len(piv)
def trymin(F,p):
    for A,n in candidates(F,p):
        D=tr(F,A,False)
        if all(z%(p**n)==0 for z in D.values()):return A,n
def run(a,b,pr=True):
    raw=F=model(a,b);B=Id
    h=max(-a,b);wt=[h,h**3,1,h**3]
    for p in sorted({p for t in [a,b,b**3-4*a**3,b**3-3*a**3,b-a,b*b+a*b+4*a*a] for p,_ in sift.divisors(abs(t))}):
        for _ in range(50):
            out=trymin(F,p)
            if not out:break
            A,n=out
            B=lll(mat(B,A),wt)
            F=tr(raw,B)
            if pr:print(p,n,max(map(abs,F.values())))
        else:raise ArithmeticError()
    return B,F
if __name__=='__main__':
    for a,b in params:
        print(a,b)
        B,F=run(a,b)
        print(B,display(F))
