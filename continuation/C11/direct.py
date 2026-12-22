from universal import *
from math import gcd as igcd
def primitive(W):
    return [primitiveRow(w) for w in W]
def primitiveRow(w):
    d=lcm(*(z.denominator for x in w for z in (x.a,x.b)))
    return [(d*x).integer() for x in w]
def gcdint(X):
    x=0
    for a in X:x=igcd(x,a)
    return x
def val7(x):
    a=x.norm()
    if not a:return 10000
    v=0
    # generator pi=2-zeta has norm 7.
    while a%7==0 and (x.a+2*x.b)%7==0:
        x=(x*K(3,1))//7;v+=1;a//=7
    return v
def sat7(W):
    pi=K(2,-1)
    W=primitive(W)
    for _ in range(60):
        U=[[modQ(x,7) for x in w] for w in W]
        from five_abcheck import kernel
        dep=kernel(zip(*U),len(W),7)
        if not dep:return W,U
        a=dep[0];j=max(k for k,t in enumerate(a) if t)
        c=pow(a[j],-1,7)
        a=[c*u%7 for u in a]
        W[j]=[sum(b*x for b,x in zip(a,z))//pi for z in zip(*W)]
    raise Exception('saturation')
def sampleNorm(W,V):
    pairs=list(combinations(range(len(W)),2))+[(i,i) for i in range(len(W))]
    pairs.sort()
    # polarizations, twice the diagonal convention
    allv=[[] for _ in pairs]
    for s,u in enumerate(V,2):
        X=[(valK(v[:5],s),valK(v[5:],s)) for v in W]
        for z,(i,j) in enumerate(pairs):
            a,b=X[i];c,d=X[j]
            r0,r1,r2=a*c*2,a*d+b*c,b*d*2
            allv[z].append([x*r0+y*r1+z*r2 for x,y,z in zip(u[:6],u[6:12],u[12:])])
    return [[ip(y,2) for y in zip(*L)] for L in allv]
def integral(M):
    h=lcm(*(v.denominator for Q in M for row in Q for x in row for v in (x.a,x.b)))
    X=[[[(x*h).integer() for x in row] for row in Q] for Q in M]
    e=min(val7(x) for Q in X for row in Q for x in row)
    assert e<10000
    pi=K(2,-1)**e
    U=[[[x//pi for x in row] for row in Q] for Q in X]
    return h,e,U
def spec(key,g):
    D,W,V=table(key,g,24)
    deg=D+8
    W,B=sat7(W)
    M=sampleNorm(W,V[:deg+1])
    h,e,U=integral(M)
    R=[[trim([modQ(x,7) for x in row]) for row in Q] for Q in U]
    return deg,W,B,h,e,U,R
def simpletest():
    G=groups()
    for i in [5,6,8,28,35,36,0,1,17,30,45]:
        t=monotonic();key,g=list(G.items())[i];deg,W,B,h,e,U,R=spec(key,g)
        print('case',i,'degree',deg,'dim',len(W),'den',h,e,'time',round(monotonic()-t,2),flush=True)
if __name__=='__main__':simpletest()
def run(d,B,R):
    inp=[len(B),d]+sum(B,[])
    for Q in R:
        for row in Q:inp+=row+[0]*(d+1-len(row))
    proc=subprocess.run(['./direct'],input=' '.join(map(str,inp)),text=True,capture_output=True)
    if proc.returncode:print(proc.stderr);proc.check_returncode()
    z=proc.stderr.split()
    assert int(z[7])==(7**len(B)-1)//6
    data=[]
    for row in proc.stdout.splitlines():
        a,b,w,ds=row.split()
        q=trim(list(map(int,ds)))
        t=list(map(int,w))
        c=[sum(x*y for x,y in zip(t,r))%7 for r in zip(*B)]
        assert trim(c[:5])==decode(int(a)) and trim(c[5:])==decode(int(b))
        assert len(odd(q,7))<=11
        data.append((t,c,q))
    return data,proc.stderr.strip()
def normratio(c):
    a,b=trim(c[:5]),trim(c[5:])
    if not a:return (), (1,)
    t=gcd(a,b,7);g,h=div(a,t,7)[0],div(b,t,7)[0]
    k=pow(g[-1],-1,7)
    return tuple(scale(g,k,7)),tuple(scale(h,k,7))
def survey7(indices):
    G=list(groups().items())
    for i in indices:
        key,g=G[i]
        t=monotonic()
        d,W,B,h,e,U,R=spec(key,g)
        print(i,key,len(g),'d',d,'n',len(B),'m',h,e,'time',round(monotonic()-t,3),flush=True)
        data,info=run(d,B,R)
        counts=Counter((normratio(c),len(odd(q,7))-1) for w,c,q in data)
        print(info,'counts',counts.most_common(10),'distinct',len(counts),flush=True)
