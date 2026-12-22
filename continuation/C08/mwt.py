"""Common local H profiles over F0 and F0(zeta). theta²=-π, θ⁶=-3, j=-θ³."""
from itertools import product
from collections import Counter, defaultdict
N=10
def red(a,n=None):
    n=N if n is None else n
    a=list(a[:n])+[0]*(n-len(a))
    for i in range(n-6):
        b=(a[i]+1)%3-1
        a[i+6]-=(a[i]-b)//3
        a[i]=b
    for i in range(max(n-6,0),n):a[i]=(a[i]+1)%3-1
    return tuple(a)
def mul(a,b):
    c=[0]*N
    for i,u in enumerate(a):
        if not u:continue
        for j,y in enumerate(b[:N-i]):c[i+j]+=u*y
    return red(c)
def add(a,b):
    return red([x+y for x,y in zip(red(a),red(b))])
def cube(a):return mul(mul(a,a),a)
def bar(a):return tuple(v*(-1)**i for i,v in enumerate(a))
def nz(a):return next((i for i,v in enumerate(a) if v),len(a))
def elt(x,y=0):return red([x,0,0,-y])
def divpow(a,i):return red(a[i:])
def power(a,i):
    b=elt(1)
    while i:
        if i%2:b=mul(a,b)
        a=mul(a,a);i//=2
    return b
def crt(x):
    j=nz(x)
    return (j%3,divpow(x,j))
cubes={cube(red([1]+list(u))) for u in product([0,-1,1],repeat=4)}
cubes|={tuple(-x for x in c) for c in list(cubes)}
def candidates(b,r):
    j=(-1 if b==1 else 1)
    z=elt(-1,1)
    d=mul(power(z,b),power(elt(-26,6),r))
    # z ~ ζ up to norm; normalize to exact norm one using rational denominators
    d=mul(d,elt(pow((2**b)*(28**r),-1,3**8)))
    return d
def unit_class(a):
    return nz(a)%3==0 and divpow(a,nz(a)) in cubes
def f0(x,n=14):
    return red([a*(-1)**i for i,v in enumerate(x) for a in (v,0)],n)
def e0(x): return tuple(x[2*i]*(-1)**i for i in range(len(x)//2))
if __name__=='__main__':
 print('units cube count',len(cubes))
 for b,r in product([1,2],range(3)):
    d=candidates(b,r)
    # D*t0^3=jD where j=-theta^3 so normalize h=A; alternatively D
    for k in [0,3]:
        z=red([0]*k+[(-1)**(k//3)*x for x in d],14)
        a=tuple(x if i%2==0 else 0 for i,x in enumerate(z))
        h=tuple(x if i%2==1 else 0 for i,x in enumerate(z))
        Bs=[]
        for vals in product(range(-1,2),repeat=7):
            B=f0(vals)
            U=red([a+b for a,b in zip(B,h)],14)
            if nz(U)%3 or nz(U)>4:continue
            if mul(divpow(U,nz(U)),d) not in cubes:continue
            M=red([u+v for u,v in zip(a,B)],14)
            i=nz(M)//2;u=0 if i>5 else e0(M)[i]*e0(M)[i+1]
            Bs.append((i,u))
        print(b,r,k,e0(a),Counter(Bs))
