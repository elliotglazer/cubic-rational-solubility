from itertools import product
from math import gcd,isqrt
from collections import defaultdict

def mul(t,u):
    a,b,c=t;x,y,z=u
    return (a*x+3*(b*z+c*y),a*y+b*x+3*c*z,a*z+b*y+c*x)
def data(v):
    a=v[:3];b=v[3:]
    return mul(a,a),mul(b,b)
def diff(v,w):
    a,b=data(v)
    x,y,z=mul(a,w[:3]);l,m,n=mul(mul(b,w[3:]),(3,-2,0))
    return x-l,y-m,z-n
def primitive(v):
    return gcd(*v)==1 and next((j for j in v if j),0)>0
def vecs(r):
    d=defaultdict(list)
    for t in product(range(-r,r+1),repeat=3):
        u=mul(t,mul(t,t));d[u[2]].append(t)
    for t in product(range(-r,r+1),repeat=3):
        u=mul(t,mul(t,t))
        for s in d[3*u[2]-2*u[1]]:
            if primitive(s+t):yield s+t
def discr(v):
    a,b,c,d=v
    return b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d
def good(v,w):
    F=diff(v,v);H=diff(w,w);G=diff(v,w);I=diff(w,v)
    if G[2] or I[2]:return
    A=tuple(-t[1]*k for t,k in zip([F,G,I,H],[1,3,3,1]))
    B=tuple(t[0]*k for t,k in zip([F,G,I,H],[1,3,3,1]))
    d=discr(A)
    if d<=0 or isqrt(d)**2!=d:return
    return A,B
if __name__=='__main__':
    import sys
    V=list(vecs(int(sys.argv[1])))
    print(len(V))
    count=0
    for i,v in enumerate(V):
        for w in V[:i]:
            f=good(v,w)
            if not f:continue
            count+=1
            if count<15:print(v,w,f)
    print(count)
