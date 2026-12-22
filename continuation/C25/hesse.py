"""Exact Hesse coordinates, cover test and primitive bounded search."""
from fractions import Fraction as F
from math import gcd
from itertools import product
from trace_search import cubert

# a + b λ, λ² = −3.
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-3*b*d,a*d+b*c

def add(*xs):
    return tuple(sum(z) for z in zip(*xs))

def neg(x):
    return tuple(-z for z in x)

def bar(x):
    return x[0],-x[1]

def norm(x):
    return x[0]**2+3*x[1]**2

def cube(x):
    return mul(mul(x,x),x)

def chart(x,y,c):
    u,v,w=(3*y-x,x-y),(-x+c,-y),(-x-c,-y)
    z=(-1,1) # 2ζ
    z2=(-1,-1)
    def d(s,t):return mul(mul(s,s),t)
    # Homogeneous coordinates doubled.
    X=add(mul((2,0),d(u,v)),mul(z,d(v,w)),mul(z2,d(w,u)))
    H=add(mul((2,0),d(u,v)),mul(z2,d(v,w)),mul(z,d(w,u)))
    Z=neg(add(mul((2,0),d(u,w)),mul(z,d(v,u)),mul(z2,d(w,v))))
    Y=tuple(a//2 for a in mul(z,bar(X)))
    assert mul(z,bar(H))==mul((2,0),H)
    assert mul(z,bar(Z))==mul((2,0),Z)
    assert add(cube(X),cube(Y))==add(cube(H),cube(Z))
    W=add(mul(w,w),neg(mul(u,v)))
    U=norm(u)*norm(v)*norm(w)
    assert U==4*(x*x-3*x*y+3*y*y)*((x-c)**2+3*y*y)*((x+c)**2+3*y*y)
    return X,Y,H,Z,W,U

def verify(B):
    ct=0
    z=(-1,1)
    for x,y,c in product(range(-B,B+1),repeat=3):
        X,Y,H,Z,W,U=chart(x,y,c)
        t=add(cube(X),neg(cube(H)))
        if not norm(t)*norm(Z)*U:continue
        a=mul(add(mul((2,0),X),neg(mul(z,H))),add(mul((2,0),Y),neg(mul(z,Z))))
        b=mul(add(mul((2,0),X),neg(mul(bar(z),H))),add(mul((2,0),Y),neg(mul(bar(z),Z))))
        R=F(norm(a),norm(b))
        K=F(norm(t),norm(Z)**3)
        assert R/K==F(norm(Z),12*norm(W))**3/U
        ct+=1
    print('Hesse coordinate and cover checks',ct)

def find(B):
    mods=[(p,{pow(i,3,p) for i in range(p)}) for p in (7,9,13,19,31,37)]
    samples=[]
    raw=[]
    # Negate c independently and apply an overall projective sign to take y,c≥0.
    for y in range(B+1):
        h=3*y*y
        for x in range(-B,B+1):
            w=4*(x*x-3*x*y+h)
            if not w:continue
            g=gcd(x,y)
            for c in range(B+1):
                if gcd(g,c)>1:continue
                n=w*((x+c)**2+h)*((x-c)**2+h)
                if not n or any(n%p not in r for p,r in mods) or cubert(n)**3!=n:continue
                raw.append((x,y,c))
                X,Y,H,Z,W,U=chart(x,y,c)
                assert U==n
                if not norm(X)*norm(H)*norm(Z):continue
                X3,H3,Z3=cube(X),cube(H),cube(Z)
                A=norm(add(X3,neg(Z3)))
                if not A or not norm(add(H3,Z3)) or mul(X3,bar(Z3))[1]==0:continue
                samples.append((x,y,c,F(mul(H,bar(Z))[0],norm(Z)),cubert(A)**3==A))
    print('Hesse bound',B,'preliminary hits',len(raw),'nondegenerate',len(samples))
    print('raw',raw[:40])
    print('nondegenerate',samples[:40])
    return samples

if __name__=='__main__':
    verify(6)
    find(120)
