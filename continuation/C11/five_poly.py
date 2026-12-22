from five import *
from itertools import groupby
from subprocess import check_output
from math import comb
from functools import lru_cache

def sample(rows,N=28,p=1000000009,z=0):
    res=sorted((l,pr,n) for pr,l,n in rows)
    inp=[];idx=0
    for l,g in groupby(res,key=lambda z:z[0]):
        inp.append((-1,)+rtuple(l))
        for _,pr,n in g:
            inp.append((idx,)+coeffs(pr,l)+(pr[1]+pr[2],)+signed_data(pr,l));idx+=1
    ss='\n'.join(' '.join(map(str,t)) for t in inp)+'\n'
    out=check_output(['./five_poly',str(N),str(p),str(z)],input=ss.encode()).decode().splitlines()
    assert len(out)==len(res)+1
    p,Z=map(int,out[0].split())
    for (l,pr,n),line in zip(res,out[1:]):
        i,m,h,*v=map(int,line.split())
        assert res[i]==(l,pr,n)
        size=pr[4]+2*pr[5]+3
        basis=[v[j*size:(j+1)*size] for j in range(h)]
        vals=v[h*size:];width=1+3*h*(h+1)
        assert len(vals)%width==0
        xx=vals[::width]
        yy=[vals[j::width] for j in range(1,width)]
        yield pr,l,n,(p,Z),basis,xx,yy
def add(a,b,p):
    if len(a)<len(b):a,b=b,a
    c=[(x+y)%p for x,y in zip(a,b)]+a[len(b):]
    return trim(c)
def trim(c):
    while c and not c[-1]:c.pop()
    return c
def scale(a,k,p):return trim([x*k%p for x in a])
def mul(a,b,p):
    if not a or not b:return []
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):c[i+j]+=x*y
    return trim([x%p for x in c])
def div(a,b,p):
    assert b
    t=pow(b[-1],-1,p);q=[0]*(max(len(a)-len(b)+1,0));a=list(a)
    while len(a)>=len(b):
        i=len(a)-len(b);z=a[-1]*t%p;q[i]=z
        for j,y in enumerate(b):a[i+j]=(a[i+j]-z*y)%p
        trim(a)
    return q,a
def gcd(a,b,p):
    while b:a,b=b,div(a,b,p)[1]
    return scale(a,pow(a[-1],-1,p),p) if a else []
def val(a,t,p):
    c=0
    for x in reversed(a):c=(x+t*c)%p
    return c
@lru_cache(None)
def nodes(x,p):
    g=[1]
    for t in x:g=mul(g,[-t,1],p)
    L=[]
    for t in x:
        q,r=div(g,[-t,1],p)
        assert not r
        L.append(scale(q,pow(val(q,t,p),-1,p),p))
    return list(zip(*L))
def interp(x,y,p):
    return trim([sum(a*b for a,b in zip(v,y))%p for v in nodes(tuple(x),p)])
def polys(frame):
    pr,l,n,(p,z),basis,xx,yy=frame
    deg=2*pr[4]+5+pr[1]+pr[2]
    assert len(xx)>deg
    h=len(basis)
    M=[interp(xx,y,p) for y in yy]
    return [M[i:i+6] for i in range(0,len(M),6)]
def choose(M,params,p):
    result=[[] for i in range(6)];a=0
    for i,u in enumerate(params):
        for j in range(i,len(params)):
            v=u*params[j]*(1 if i==j else 2)
            result=[add(x,scale(y,v,p),p) for x,y in zip(result,M[a])]
            a+=1
    return result
def examples():
    return [(pr,l,n) for pr,l,n in candidates() if pr[0]<=6 and coeffs(pr,l)]
if __name__=='__main__':
    for frame in sample(examples()):
        pr,l,n,(p,z),B,x,y=frame
        if not B:continue
        M=polys(frame)
        deg=2*pr[4]+5+pr[1]+pr[2]
        print(pr,l,'degree',deg,'achieved',max(len(h)-1 for t in M for h in t),'dim',len(B),'zeta',z)
        print('  basis',B)
        if len(B)==1:print('  M',M)
