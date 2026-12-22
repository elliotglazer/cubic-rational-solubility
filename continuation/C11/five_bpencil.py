from five_pen_exact import *
from functools import lru_cache
def m6(s,t):
    a=s-1;b=t*(s+1)
    return [a*a*value(w,s)+2*a*b*value(x,s)+b*b*value(y,s) for w,x,y in zip(*PEN)]
def res6(t):
    d=interpZ([bdiscZ(m6(s,t)) for s in range(65)])
    h=[(-1)**(i//2)*comb(12,i//2) if i%2==0 else 0 for i in range(25)]
    a,r=remZ(d,h);assert not r and len(a)<=21
    return a+[0]*(21-len(a))
@lru_cache(None)
def r6():
    return [interpZ(v,-8) for v in zip(*(res6(t) for t in range(-8,9)))]
def transZ1(a,c):
    return [sum(a[j]*c**(j-i)*comb(j,i) for j in range(i,len(a))) for i in range(len(a))][::-1]
def trial(p=P):
    B=r6();C=[]
    for c in [None,2,3]:
        def make(t):
            a=[val(g,t,p) for g in B]
            if c:a=[z%p for z in transZ1(a,c)]
            return det(matrix(a,4),p)
        x=range(497)
        m=interp(x,list(map(make,x)),p)
        C=gcd(C,m,p)
        print(c,'deg',len(m)-1,'orders',extract(m,p)[0],'gcd',len(C)-1,extract(C,p)[0])
        if len(extract(C,p)[1])<30:print('rem',extract(C,p)[1])
if __name__=='__main__':trial()
def shifted(A,b):
    return transZ1(A,b)[::-1]
def exact(p=P):
    B=r6()
    # R at tau = 0, and tau = infinity, clusters at +1 and -1.
    for sign,C in [(1,B),(-1,[([0]*(17-len(w))+w[::-1]) for w in B])]:
        for j in range(10):
            a=shifted([g[j] if j<len(g) else 0 for g in C],sign)
            assert all(z==0 for z in a[:10-j])
            if j==0:assert a[10]
    for t in (1,-1):
        a=trim([value(f,t) for f in B])
        o=odd([z%p for z in a],p)
        print('parameter',t,'odd-part lower bound',len(o)-1)
        assert len(o)>11
    G=[]
    for c in (None,2):
        def start(t):
            a=[value(f,t) for f in B]
            return transZ1(a,c) if c else a
        assert start(0)[-1]
        alt=[f[16] if len(f)==17 else 0 for f in B]
        assert (transZ1(alt,c) if c else alt)[-1]
        for v in [1,-1]:
            M=matrix(start(v),4)
            assert not detZ(M)
            if v==-1:
                a=[sum(i*z*v**(i-1) for i,z in enumerate(f) if i) for f in B]
                d=matrix(transZ1(a,c) if c else a,4)
                assert not sum(detZ(M[:k]+[d[k]]+M[k+1:]) for k in range(31))
        X=list(range(497))
        D=interp(X,[det([[z%p for z in w] for w in matrix(start(t),4)],p) for t in X],p)
        assert len(D)==467
        for root,n in ((0,30),(1,1),(-1,2)):
            for _ in range(n):
                D,r=div(D,[-root,1],p);assert not r
        G=gcd(G,D,p)
        print('chart',c,'quotient degree',len(D)-1,'common degree',len(G)-1)
    assert G==[1]
