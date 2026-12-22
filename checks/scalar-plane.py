"""Finite comparisons used in scalarplane.tex. Standard Python 3, no input.
A field element is a+b*lambda+c*i+d*lambda*i where lambda^2=-3, i^2=-1.
Cube coordinates are [valuation, 1+lambda, 1+i*lambda, 4, 1+3i, 1+3lambda].
For dimension 1 use the quadratic subfield without i. Computations are exact.
"""
from itertools import product
def add(u,v,s=1):return tuple((a+s*b)%3 for a,b in zip(u,v))
def neg(u):return tuple(-a%3 for a in u)
def rk(elts):
    bs={}
    for x in elts:
        for j,i in enumerate(x):
            if x[j]:
                i=x[j]
                if j not in bs:
                    bs[j]=add((0,)*len(x),x,x[j])
                    break
                x=add(x,bs[j],-i)
    return list(bs.values())
def span(B):
 if not B:return {Z}
 a={(0,)*len(B[0])}
 for b in B:a|={add(v,b) for v in a}|{add(v,b,-1) for v in a}
 return a
def ZN(n):return (0,)*n
Z=ZN(6)
Q=(1,0,0,0)
def kp(x,y):return tuple(a+b for a,b in zip(x,y))
def km(x,y):return tuple(a-b for a,b in zip(x,y))
def kn(x,n):return tuple(a*n for a in x)
def kt(x,y):
 a,b,c,d=x; g,h,i,j=y
 return (a*g-3*b*h-c*i+3*d*j,a*h+b*g-c*j-d*i,a*i-3*b*j+c*g-3*d*h,a*j+b*i+c*h+d*g)
def ku(x):return tuple(j%9 for j in x)
def pw(x,n):
 r=Q
 for i in range(n):r=ku(kt(x,r))
 return r
L=(0,1,0,0)
def by(x):return (-3*x[1],x[0],-3*x[3],x[2])
def low(x):
 a,b,c,d=x
 assert a%3==c%3==0
 return (b,-a//3,d,-c//3)

def unit(x):return (x[0]%3 or x[2]%3)
u1= [(1,1,0,0),(1,0,0,1),(4,0,0,0),(1,0,3,0),(1,3,0,0)]
cl={}
rep={}
for a in product(range(3),repeat=5):
 x=Q
 for m,t in zip(a,u1):x=ku(kt(pw(t,m),x))
 rep[(0,)+a]=x
 rep[(1,)+a]=by(x)
 rep[(2,)+a]=by(by(x))
 for j in range(8):
    y=ku(kt(x,pw((1,0,1,0),9*j)))
    for k in range(3):
        t=ku(kt(y,(1,0,0,k*3)))
        assert t not in cl
        cl[t]=(0,)+a
def ka(x):
 if not any(x):return None
 h=0
 while not unit(x):h+=1;x=low(x)
 return (h%3,)+cl[ku(x)][1:]
assert len(cl)==8*9**3
assert all(cl[pw(k,3)]==Z for k in cl)
def make(dim=2):
 curves={x:{x} for x in rep if dim==2 or x[2]==x[4]==0}
 for u in cl:
    if dim==1 and any(u[2:]):continue
    x=u
    for j in range(4):
        y=km(x,Q)
        if unit(y):
            a=ka(x); b=ka(y)
            curves[neg(add(a,b))].add(a)
        x=by(x)
 for a in curves:
    curves[a]=rk(curves[a])
    assert len(curves[a])==dim+1,(a,curves[a])
 return curves
def conj(y,g=1):
 a,b,c,d=y
 return (a,-b,g*c,-g*d)
def act(r,g=1):return ka(conj(rep[r],g))

def S4(a,b,c,d):
 return tuple((q+w+e+r)%3 for q,w,e,r in zip(a,b,c,d))
def makeP(x,y,dim,D):
 data={c:set() for c in D}
 def push(l):
    a,b,c,d=l
    if any(j is None for j in l):return
    cc=neg(S4(*l))
    data[cc].add(add(add(a,b),add(c,d),-1)+add(a,b,-1)+add(c,d,-1))
 def at(T):
    push([ka(km(T,h)) for h in (x,y,(0,0,0,0),Q)])
 for u in cl:
    if dim==1 and any(u[2:]):continue
    T=u
    for k in range(4):
        if k==0 and unit(km(T,Q)):at(T)
        if k>0:
            mT=neg(ka(T))
            push([add(mT,ka(km(Q,kt(T,h)))) for h in (x,y,(0,0,0,0),Q)])
        if k in (1,2) and ka(y)[0]!=1:
            at(T);at(kp(Q,T))
        if k or unit(km(T,Q)):
            for z,h in ((y,(0,0,0,0)),(km(x,Q),Q)):
                at(kp(h,kt(T,z)))
                if k:at(kp(h,kt(km(Q,T),z)))
        T=by(T)
 return {c:rk(B) for c,B in data.items()}
def bp(i,k):
 y=by(by(by(kt(pw((-5,5,0,0),i),(1,3*k,0,0)))))
 x=km(Q,conj(y))
 return x,y
def rq(x,y):
 return neg(add(ka(x),ka(y),-1)),add(ka(x),ka(km(x,Q)),-1)

def transf(t):
 e,u,v=t[:6],t[6:12],t[12:]
 f=add(u,v)
 return add(u,v,-1)+neg(add(e,f))+neg(add(f,e,-1))

def check_depth(D):
    totals=[0,0]
    for h in span(make_K_zero):
        assert act(h)==neg(h)
        for c,d in D.items():
            if h not in span(d):continue
            F=rk(D[add(c,h)]+D[add(c,h,-1)])
            assert len(rk(F+d))==len(F)
            totals[int(not h==Z)]+=1
    return totals
def check_edge(x,y,dim,D,far):
    P=makeP(x,y,dim,D)
    E=ka(y) if far else Z
    R=(neg(ka(x)),ka(x)) if far else rq(x,y)
    stats=[0,0,0]
    for c,A in D.items():
        if any(r not in span(A) for r in R):continue
        U=P[add(c,E)]
        if far:U=[transf(t) for t in U]
        assert len(U)==3*(dim+1)
        U=rk([t[6:] for t in U])
        assert len(rk(U+[R[0]+R[1]]))==len(U)
        if len(rk(U+[R[1]+neg(R[0])]))!=len(U):continue
        assert len(rk(U+[a+a for a in A]))==len(U)

        assert len(rk(U+[a+Z for a in R]+[Z+a for a in R]))==len(U)
        stats[len(rk(U+[a+neg(a) for a in A]))-len(U)]+=1
    return stats

make_K_zero=make(1)[Z]
for dim in (1,2):
    D=make(dim)
    print("Residue degree",dim,"deep: h zero/nonzero",check_depth(D))
    for i in range(3):
        stats=[check_edge(*bp(i,k),dim,D,False) for k in range(3)]
        print("twin",i,stats)
    for i in range(3):
        y=kn(by(by(by(Q))),4**i)
        print("distant",i,check_edge(kp(Q,y),y,dim,D,True))

