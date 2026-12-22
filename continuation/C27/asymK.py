from collections import Counter
from itertools import product
F=range(3)
zero=(0,)*4
U=(2,0,0,0)
one=(1,0)
pi=(0,1)
zeta=(4,5)
beta=(1,6)
gens=((4,0),zeta,beta)
def add(*a):return tuple(sum(v)%3 for v in zip(*a))
def neg(a):return tuple((-x)%3 for x in a)
def lin(i,a):return tuple(i*x%3 for x in a)
def sub(a,b):return add(a,neg(b))
def mul(u,v):
    a,b=u;c,d=v
    return ((a*c-3*b*d)%9,(a*d+b*c)%9)
def power(a,k):
    x=one
    for _ in range(k):x=mul(x,a)
    return x
units=[x for x in product(range(9),repeat=2) if x[0]%3]
cubes=set(power(u,3) for u in units)
assert len(cubes)==2
cls={}
for e in product(F,repeat=3):
    g=one
    for k,r in zip(e,gens):g=mul(g,power(r,k))
    for u in cubes:
        assert mul(g,u) not in cls
        cls[mul(g,u)]=(0,)+e
assert len(cls)==len(units)==54
vec=list(product(F,repeat=4))
W={t:{zero,t,neg(t)} for t in vec}
for a in range(4):
    for u in units:
        h=mul(u,power(pi,a));h1=((h[0]+1)%9,h[1])
        if h1 not in cls: continue
        x=(2*a%3,)+cls[u][1:]
        y=cls[h1]
        t=add(x,y)
        W[t].update((x,neg(x),y,neg(y),sub(y,x),sub(x,y)))
assert all(len(q)==9 for q in W.values())
X={x for x in vec if not any(x[2:])}
Y={x for x in vec if not any(x[:2])}
def table(sign=False):
    for j,r in product(F,F):
        w=(0,0,1,r);u=(2,j,0,0)
        data=[]
        for c in X if sign else vec:
            A=W[c];B=W[neg(c)]
            if A==B:continue
            L={add(a,b) for a in A for b in B}
            for i in F:
                g=lin(i,c)
                if sign and g not in Y:continue
                if sub(w,lin(i,U)) not in L:continue
                for t in X if sign else vec:
                    M=add(t,u);M0=add(M,U)
                    if c in W[t] and g in W[M0] and add(g,c) in W[add(M,w)] and sub(g,c) in W[sub(M,w)]:
                        data.append((c,g,t,M0))
        print(j,r,len(data),data[:2])
if __name__=='__main__':
    table(True)
    table(False)
