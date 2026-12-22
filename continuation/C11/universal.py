from verify_seven import *
from five_branch import branch_coeffs,rtuple
from five_abcheck import limits
from five_b8_pencils import kernelK
from functools import lru_cache
from itertools import combinations
from time import monotonic
from fractions import Fraction
from math import comb
def addK(a,b):
    if len(a)<len(b):a,b=b,a
    return trim([x+y for x,y in zip(a,b)]+a[len(b):])
def scaleK(a,c):return trim([x*c for x in a])
def mulK(a,b):
    if not a or not b:return []
    q=[K()]*(len(a)+len(b)-1)
    for i,t in enumerate(a):
        if t:
            for j,v in enumerate(b):q[i+j]+=t*v
    return trim(q)
def quoK(a,b):
    assert b[-1]==1
    q=[];r=list(a)
    while len(r)>=len(b):
        t=r[-1];q.append(t)
        if t:
            for i,x in enumerate(reversed(b)):r[-1-i]-=x*t
        r.pop()
    assert not any(r)
    return trim(q[::-1])
def coeffK(a,i):return a[i] if i<len(a) else K()
@lru_cache(None)
def sampleK(l,s):
    r=rtuple(l)
    n=sum(map(abs,r));a=(n+5)//2;b=(n-4)//2
    assert a+b==n
    z=K(0,1);D=1-s*s;d=K(D)/s
    vec=[3*s*s+1,3*s*s+3*s+1,3*s*s-3*s+1]
    W=[2*d**3*vec[0],K((s+1)**3*vec[1]),K((s-1)**3*vec[2])]
    X=[d,K(-s-1),K(1-s)]
    t=3*s*(s*s+2)
    F=[K(D**6 if j==0 else -2*D**3*t if j==3 else t*t if j==6 else 4*s**3 if j==9 else 0) for j in range(10)]
    den=[K(1)];M=[]
    for j,u in enumerate(r):
        if not u:continue
        x=X[j//3]*z**(j%3);w=W[j//3]*(-1 if u>0 else 1)
        assert valK(F,x)==w*w and w
        H=[w];L=[x**i for i in range(max(a,9)+1)]
        def mon(i,m):return comb(i,m)*L[i-m] if i>=m else K()
        for m in range(abs(u)):
            if m:H.append((sum(F[i]*mon(i,m) for i in range(m,10))-sum(H[q]*H[m-q] for q in range(1,m)))/(2*w))
            row=[mon(i,m) for i in range(a+1)]+[sum(H[q]*mon(i,m-q) for q in range(m+1)) for i in range(b+1)]
            M.append(row+[K(),K()]);den=mulK(den,[-x,K(1)])
    for sign in (1,-1):
        row=[K()]*(n+4);row[0]=K(1);row[a+1]=K(sign*D**3)
        row[n+(2 if sign==1 else 3)]=-den[0];M.append(row)
    B=kernelK(M,n+4)
    assert len(B)==2 and all(B[i][-2:]==[int(j==i) for j in range(2)] for i in range(2))
    return B[0][:-2],B[1][:-2],a,b,F,den
def frameK(l,s,u,v):
    g,h,a,b,F,den=sampleK(l,s)
    g=scaleK(g,K(s-1)**(-u)*K(s+1)**(-v))
    h=scaleK(h,K(s-1)**(-v)*K(s+1)**(-u))
    g+=[K()]*(a+b+2-len(g));h+=[K()]*(a+b+2-len(h))
    return g,h,a,b,F,den
def normK(frame):
    g,h,a,b,F,den=frame
    Q=[]
    for x,y,t in [(g,g,1),(g,h,2),(h,h,1)]:
        x1,x2=x[:a+1],x[a+1:]
        y1,y2=y[:a+1],y[a+1:]
        tot=addK(mulK(x1,y1),scaleK(mulK(F,mulK(x2,y2)),-1))
        q=scaleK(quoK(tot,den),t)
        assert len(q)<=6
        Q.extend(q+[K()]*(6-len(q)))
    return Q
def groups(data=None):
    if data is None:data=classify(rows())
    G={}
    for pr,l,n,W in data:
        p,L,r=change(pr,l)
        G.setdefault((L,p[8:]),[]).append((p,len(W)))
    return G
def info(key,g):
    l,_=key
    lim=[];D=None;Nmax=0
    for pr,_ in g:
        i,j,m,H,u,v=branch_coeffs(pr,l)
        assert j<=4
        Nmax=max(Nmax,i+4-j+H)
        d=2*(i-j)+5+pr[1]+pr[2]
        assert D is None or D==d
        D=d
        low=[max(L,E)+H+4-j for y,t,L,U,E in limits(pr,l)]
        high=[U+H+4-j for y,t,L,U,E in limits(pr,l)]
        if not lim:lim=list(zip(low,high))
        else:lim=[(min(a,c),max(b,d)) for (a,b),c,d in zip(lim,low,high)]
    exp=pr[1]+pr[2]-m-2*H
    return u,v,D,exp,lim
def matDiff(table,deg):
    if deg<0:return table
    c=[(-1)**i*comb(deg+1,i) for i in range(deg+2)]
    return [[sum(v*w for v,w in zip(c,z)) for z in zip(*table[i:i+deg+2])] for i in range(len(table)-deg-1)]
def constraints(frames,lim):
    rows=[]
    for j,(a,b) in enumerate(lim):
        T=[]
        for s,(g,h,*_) in enumerate(frames,2):
            T.append([v[j]*K(s)**(i-a) for v in (g,h) for i in range(5)])
        rows+=matDiff(T,b-a)
    return kernelK(rows,10)
def table(key,g,N=24):
    l,_=key
    u,v,D,exp,lim=info(key,g)
    frames=[frameK(l,s,u,v) for s in range(2,N+2)]
    W=constraints(frames,lim)
    V=[[x*K(s)**exp for x in normK(frame)] for s,frame in enumerate(frames,2)]
    return D,W,V
def fit(D,V):
    N=len(V);dmax=N-9-D
    assert dmax>=0
    # degree D+dmax denominator multiples.
    cons=[]
    for j in [i+6*a for i in (5,4,0,3,1,2) for a in range(3)]:
        T=[[v[j]*s**d for d in range(dmax+1)] for s,v in enumerate(V,2)]
        cons+=matDiff(T,D+dmax)
    B=kernelK(cons,dmax+1)
    if not B:return [],[]
    h=trim(B[0]);assert h
    h=[x/h[-1] for x in h]
    M=[ip([v*valK(h,s) for s,v in enumerate(row,2)],2) for row in zip(*V)]
    assert max(map(len,M))<=D+len(h) and all(valK(h,s) for s in range(2,N+2))
    return h,[M[i*6:i*6+6] for i in range(3)]
def first(key,g,N=24):
    t=monotonic()
    D,W,V=table(key,g,N)
    print(key,'n',len(g),'D',D,'numdim',len(W),'need',max(d for _,d in g),'time',round(monotonic()-t,3),flush=True)
    h,M=fit(D,V)
    print('degree',len(h)-1,'time',round(monotonic()-t,3),flush=True)
    if h:print(h)
    return D,W,h,M
if __name__=='__main__':
    for key,g in groups().items():
        if key[0] in [(2,1,0,-1),(2,1,-1,0)]:first(key,g)
def prep(key,g):
    for N in [24,32,40,48]:
        D,W,V=table(key,g,N)
        den,M=fit(D,V)
        if den:break
    assert den
    assert len(W)>=max(d for _,d in g)
    m=lcm(*(z.denominator for q in M for v in q for x in v for z in (x.a,x.b)))
    w=lcm(*(z.denominator for v in W for x in v for z in (x.a,x.b)))
    M=[[[(m*x).integer() for x in v] for v in q] for q in M]
    return N,D,W,w,den,m,M
def survey():
    for ii,(key,g) in enumerate(groups().items()):
        t=monotonic()
        try:
            N,D,W,w,den,m,M=prep(key,g)
            print(ii,key,len(g),'->',N,D,len(W),max(d for _,d in g),len(den)-1,m,w,'time',round(monotonic()-t,2),flush=True)
        except Exception:
            print('error',ii,key,flush=True)
            import traceback
            traceback.print_exc()
