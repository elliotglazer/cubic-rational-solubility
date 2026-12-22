from points import *
from pencil import primitive
from math import comb

def interp(F,n,p):
    v=[F(i)%p for i in range(n+1)]
    c=[0]*(n+1)
    a=[1]
    for k in range(n+1):
        for j,b in enumerate(a):c[j]=(c[j]+v[0]*b)%p
        v=[(y-x)*pow(k+1,-1,p)%p for x,y in zip(v,v[1:])]
        a=mul(a,[-k,1],p)
    return trim(c,p)
def functions(p):
    return {m:interp(lambda u:C.coeff(u).get(''.join(map(str,m)),0),10,p) for m in mons[3]}
def plus(v,p):
    if not v:return []
    d=[0]*max(len(u) for u,c in v)
    for u,c in v:
        for j,x in enumerate(u):d[j]+=x*c
    return trim(d,p)
def disc(a,b,c,d,p):
    def f(*args):
        t=[1]
        for v in args:t=mul(t,v,p)
        return t
    return plus([(f(b,b,c,c),1),(f(a,c,c,c),-4),(f(b,b,b,d),-4),(f(a,a,d,d),-27),(f(a,b,c,d),18)],p)
def degree(f,p):
    if not f:return -1
    g=pgcd(f,trim([i*x%p for i,x in enumerate(f)][1:],p),p)
    return len(f)-len(g)
def constant_line(F,i,v,p):
    x=list(v);x.insert(i,1)
    A=[[] for _ in range(4)]
    for m,u in F.items():
        c=prod(z**j for z,j in zip(x,m))
        if c:A[m[i]].append((u,c))
    f=[plus(d,p) for d in A]
    h=disc(*f,p)
    return degree(h,p),len(h)-1
def scan(n,p):
    F=functions(p)
    best=[]
    for v in product(range(-n,n+1),repeat=3):
        if not primitive(v):continue
        for i in range(4):
            d,dt=constant_line(F,i,v,p)
            if d>0:best.append((d,dt,i,v))
    print(sorted(best)[:35])
if __name__=='__main__':scan(4,1009)
