"""Find simple split donors for the isolated quartic graph."""
from itertools import product
from functools import lru_cache
l=3
q=3**l
K=range(q)
# F27 = F3[u]/(u^3-u-1).
def d(x):return tuple(x//3**i%3 for i in range(l))
def enc(x):return sum(t%3*3**i for i,t in enumerate(x))
@lru_cache(None)
def mul(x,y):
    a=[0]*(2*l-1)
    for i,s in enumerate(d(x)):
        for j,t in enumerate(d(y)):a[i+j]+=s*t
    for i in range(2*l-2,l-1,-1):
        a[i-l]+=a[i];a[i-l+1]+=a[i]
    return enc(a[:l])
@lru_cache(None)
def add(x,y):return enc(tuple(i+j for i,j in zip(d(x),d(y))))
def sub(x,y):return add(x,mul(2,y))
def padd(x,y):return add(x[0],y[0]),add(x[1],y[1])
def psub(x,y):return sub(x[0],y[0]),sub(x[1],y[1])
@lru_cache(None)
def pmul(x,y):
    a,b=x;c,d=y
    return sub(mul(a,c),mul(b,d)),add(mul(a,d),mul(b,c))
@lru_cache(None)
def pw(x,n):
    if n==1:return x
    y=pw(x,n//2)
    y=pmul(y,y)
    return pmul(y,x) if n%2 else y
def pinv(x):return pw(x,q*q-2)
def pinv3(x):return pw(x,q*q//3)
def R(b,c,x):
    t=pinv(b)
    return psub(psub(pmul(pmul(c,t),x),pinv3(pmul(t,x))),pmul(t,pw(x,3)))
def rker(L):
    if not L:return [],[]
    cols={}
    for row in L:
        for i in sorted(cols):
            if row[i]:row=tuple((x-row[i]*y)%3 for x,y in zip(row,cols[i]))
        if any(row):
            i=next(i for i,x in enumerate(row) if x)
            cols[i]=tuple((x*row[i])%3 for x in row)
    basis=[]
    for j in range(len(row)):
        if j in cols:continue
        v=[0]*len(row)
        v[j]=1
        for i in sorted(cols,reverse=True):v[i]=(-sum(x*y for x,y in zip(v,cols[i])))%3
        basis.append(tuple(v))
    return list(cols.values()),basis
def rank(L):return len(rker(L)[0])
def ker(M):return rker(list(zip(*M)))[1]
def times(u,M):
    return tuple(sum(x*y for x,y in zip(u,r))%3 for r in zip(*M))
def rank_test(c,t,verbose=False):
    # b+=-i-c, k+=i-t. Matrix of differences of mixed e,f and scalar
    b=psub((0,2),(c,0))
    k=psub((0,1),(t,0))
    M=[]
    for j in range(2*l):
        x,y=(3**j,0) if j<l else (0,3**(j-l))
        # + critical root 2+i? G+=-iπ7 ⇒ r=−1−i, e derivative? 2r−1=i. f=-1.
        B=(y,x) # -(y+ix)/2
        z=R(b,k,B)
        x5,y5=z[1],z[0]
        if c:
            x5=sub(x5,R((c,0),(add(1,t),0),(x,0))[0]);y5=sub(y5,R((c,0),(add(1,t),0),(y,0))[0])
        M.append(d(x5)+d(y5))
    if not c:return
    e,f=M[:l],M[l:]
    pureE=ker([r[l:] for r in e])
    pureF=ker([r[:l] for r in f])
    assert len(pureE)==len(pureF)
    pe=[times(v,e)[:l] for v in pureE]
    pf=[times(v,f)[l:] for v in pureF]
    h=rank(pf)
    u=rank(pe)
    kerF=ker([r[l:] for r in M])
    G=[times(v,M)[:l] for v in kerF]
    flag=(rank(G+pf)-h)-(l-len(pureE))
    if verbose:
        print('c,t',c,t,'u,h',u,h,'e',len(pureE),'G',rank(G),'surplus',flag,'pure e,f',pe,pf)
        print(M)
    return flag,u,h,len(pureE),rank(G),rank(pe+pf)-h
if __name__=='__main__':
    from collections import Counter
    stats=Counter()
    for c in range(1,q):
        for t in K:
            ans=rank_test(c,t)
            if ans[0]>0 and not stats[ans]:rank_test(c,t,True)
            stats[ans]+=1
    print(stats)
