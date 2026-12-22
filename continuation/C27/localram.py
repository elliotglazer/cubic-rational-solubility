from itertools import product
from collections import Counter,defaultdict
from functools import lru_cache
F=range(3)
zero=(0,)*6
U=(2,0,0,0,0,0)
def add(*a):return tuple(sum(v)%3 for v in zip(*a))
def neg(a):return tuple((-x)%3 for x in a)
def lin(i,a):return tuple(i*x%3 for x in a)
def sub(a,b):return add(a,neg(b))
def mul(u,l):
    a,b,c,d=u;e,f,g,h=l
    return ((a*e-3*(b*h+c*g+d*f))%9,(a*f+b*e-3*(c*h+d*g))%9,(a*g+b*f+c*e-3*d*h)%9,(a*h+b*g+c*f+d*e)%3)
def shift(u):
    a,b,c,d=u
    return ((a+1)%9,b,c,d)
one=(1,0,0,0)
pi=(0,1,0,0)
zeta=(4,0,5,0)
beta=(1,0,6,0)
gens=((4,0,0,0),zeta,beta,(1,1,0,0),(1,6,0,0))
def power(a,k):
    x=one
    for _ in range(k):x=mul(x,a)
    return x
units=[x for x in product(range(9),range(9),range(9),range(3)) if x[0]%3]
cubes=set(power(u,3) for u in units)
assert len(cubes)==6
cls={}
for e in product(F,repeat=5):
    g=one
    for k,r in zip(e,gens):g=mul(g,power(r,k))
    for u in cubes:
        assert mul(g,u) not in cls
        cls[mul(g,u)]=(0,)+e
assert len(cls)==len(units)==1458
vec=list(product(F,repeat=6))
def tables():
    W={t:set([zero,t,neg(t)]) for t in vec}
    for a in range(7):
        for u in units:
            h=mul(u,power(pi,a));h1=shift(h)
            if h1 not in cls: continue
            x=(a%3,)+cls[u][1:]
            y=cls[h1]
            t=add(x,y)
            W[t].update((x,neg(x),y,neg(y),sub(y,x),sub(x,y)))
    return W
W=tables()
assert all(len(q)==27 for q in W.values()),Counter(len(q) for q in W.values())
cs=[x for x in vec if any(x) and W[x]==W[neg(x)]]
def search(w,u,large=False):
    for c in cs:
        L=W[c]
        for j in (0,1,2):
            if sub(w,lin(j,U)) not in L:continue
            g=lin(j,c)
            for T in vec:
                if c not in W[T]:continue
                M=add(T,u); M0=add(M,U)
                if g not in W[M0]:continue
                if add(g,c) not in W[add(M,w)] or sub(g,c) not in W[sub(M,w)]:continue
                I=L&W[M0]
                yield c,g,T,M0,len(I),j
def run():
    print('Cs',len(cs),'by v,t,b,r',Counter(c[:4] for c in cs))
    for j,b,r in product(F,(1,2),F):
        w=(0,0,b,r,0,0);u=(2,j,0,0,0,0)
        a=list(search(w,u));print((j,b,r),len(a),Counter(t[-2:] for t in a))
        if a:print(min(a,key=lambda x:x[-2]))
if __name__=='__main__':run()
