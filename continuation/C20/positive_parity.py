"""Exact checks for positive-parity.md.  No external packages."""
from itertools import product
import positive as p

def grades(e,A):
    low=max(-((e-1)//2),-(A//6))
    ans=[min(2*e+j,A+3*j) for j in range(low,e)]
    return [u for u in ans if u%3]

cases=0
for e in range(1,202,2):
    for A in list(range(2,3*e,2))+[6*e]:
        if A<3*e and A%3==0: continue
        g=grades(e,A)
        assert len(g)==e and g==sorted(set(g))
        assert all(1<=u<3*e for u in g)
        assert set(g)|{3*e-u for u in g}=={u for u in range(1,3*e) if u%3}
        cases+=1
        if e in [1,3,5]:
            print('e,A,grades,dim σ+ at f=1:',e,A if A<3*e else '∞',g,4*sum(u%2==0 for u in g))
print('Grade pairs covered for',cases,'inputs up to e=201')

# Compute at two unramified critical residue points.
for T in [(0,2),(1,2)]:
    P=p.red(p.G(T)); b=p.a
    Q=p.red(p.add(p.mul(b,b),p.mul((2,0),b)))
    v=p.red(p.sub(p.sub(p.mul((2,0),p.pw(p.sub(T,b),-1)),p.pw(T,-1)),p.pw(p.sub(T,p.one),-1)))
    w=p.red(p.sub(p.pw(T,-1),p.pw(p.sub(T,p.one),-1)))
    assert p.cl(p.G(T))==(0,0) and p.red(p.pw(p.mul(Q,p.pw(P,-1)),4))==(2,0)
    print('critical r,P,Q,gradient',T,P,Q,v,w)

# Unramified degree four over Q3 modulo 9, theta²=1+i.
def F(a,b=0,c=0,d=0): return ((a,b),(c,d))
one=F(1); zero=F(0); alpha=(1,1)
def add(x,y): return p.add(x[0],y[0]),p.add(x[1],y[1])
def sub(x,y): return p.sub(x[0],y[0]),p.sub(x[1],y[1])
def mul(x,y):
    a,b=x;c,d=y
    return p.add(p.mul(a,c),p.mul(alpha,p.mul(b,d))),p.add(p.mul(a,d),p.mul(b,c))
def power(x,n):
    out=one
    while n:
        if n&1:out=mul(out,x)
        x=mul(x,x);n//=2
    return out
def inv(x):
    a,b=x; norm=p.sub(p.mul(a,a),p.mul(alpha,p.mul(b,b)))
    assert p.red(norm)!=(0,0)
    t=p.pw(norm,-1)
    return p.mul(t,a),p.sub((0,0),p.mul(t,b))
def div(x,y):return mul(x,inv(y))
def red(x):return p.red(x[0]),p.red(x[1])
def by3(x):
    assert red(x)==zero
    return tuple(tuple(v//3 for v in c) for c in x)
def G(x,b):return mul(mul(x,sub(x,one)),power(sub(x,b),2))
def H(x,b):return div(power(sub(x,b),2),mul(x,sub(x,one))),div(x,sub(x,one))
def rank(M):
    M=[list(x) for x in M];k=0
    for j in range(4):
        u=next((i for i in range(k,len(M)) if M[i][j]),None)
        if u is None: continue
        M[u],M[k]=M[k],M[u]
        for i in range(k+1,len(M)):
            a,b=M[k][j],M[i][j]
            M[i]=[(a*x-b*y)%3 for x,y in zip(M[i],M[k])]
        k+=1
    return k
def trace(x):return p.red(p.add(x[0],x[0]))
b=F(5,8);bs=F(5,1)
inputs=[]
for z in product(range(3),repeat=4):
    x=F(*z);t=power(x,3)
    if red(t) in [zero,one,red(b)]:continue
    U=inv(t);V=inv(sub(t,one));W=inv(sub(t,b))
    logG=add(add(U,V),add(W,W))
    if red(logG)==zero: continue
    P=G(t,b);der=mul(P,logG)
    q=by3(sub(P,power(G(x,bs),3)))
    qs=[by3(sub(div(y,power(w,3)),one)) for y,w in zip(H(t,b),H(x,bs))]
    logs=(sub(add(W,W),add(U,V)),sub(U,V))
    inputs.append((P,der,q,qs,logs))
assert len(inputs)==76
for a,c in product(range(3),repeat=2):
    if not(a or c): continue
    rows=[]
    for P,der,q,qs,logs in inputs:
        dT=div(add(mul(F(a),q),mul(F(c),P)),der)
        r=[trace(sub(mul(F(a),v),mul(dT,l))) for v,l in zip(qs,logs)]
        rows.append(r[0]+r[1])
    assert rank(rows)==4
    print('d(0) trace rows over F81, a,c,rank:',a,c,rank(rows))
print('All checks passed')
