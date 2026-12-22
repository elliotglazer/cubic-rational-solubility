from ordinary import *
from direct13 import spec13,run13
from five_abcheck import kernel
from five_disc import odd
from five_b7 import valK
from collections import Counter
from pathlib import Path
from subprocess import check_call
PURE=[13,14,29,31,38,39]
OTHER=[8,19,28,32]
GONE=[15,30,40]
KEYS={
8:((2,0,0,-1),(2,2,1)),32:((2,0,-1,0),(2,2,1)),
19:((1,2,0,-1),(2,2,2)),28:((1,2,-1,0),(2,2,2)),
13:((0,2,0,0),(3,1,2)),14:((0,2,0,0),(1,2,1)),
29:((1,2,0,0),(2,1,2)),31:((1,2,0,0),(1,3,1)),
38:((2,1,0,0),(3,1,2)),39:((2,1,0,0),(1,2,1))}
def verify_search(G):
    assert len(G)==50 and sum(len(g) for key,g in G)==538
    for i,key in KEYS.items():assert G[i][0]==key
    for src in ('direct','direct13'):
        check_call(['clang++','-std=c++17','-O3',src+'.cpp','-o',src])
    st=Counter();tests=Counter();classes=Counter()
    for i,(key,g) in enumerate(G):
        l,sgn=key
        u,v,D,exp,lim=info(key,g)
        assert all(j<=4 for pr,_ in g for j in [pr[5]])
        if i in GONE:
            assert sum(sgn[:2])==5 and (v-u)%3 and l[2:]==(0,0)
            st['outer']+=len(g);continue
        if i in PURE:
            d,W,B,R=spec13(key,g)
            counts,msg=run13(d,B,R)
            assert len(B)==6
            T=Counter()
            for (r,odd0),n in counts.items():T[r]+=n
            r1=((1,1),(12,1));r2=((9,9,8,12,1),(4,9,5,12,12))
            if v-u==1:
                assert T==Counter({r1:2380,r2:1})
            else:
                assert v-u==2
                assert T==Counter({((1,2,1),(1,11,1)):183,((4,8,0,1),(4,5,0,12)):14})
            st['pure']+=len(g);tests[13]+=(13**len(B)-1)//12
        else:
            d,W,B,h,e,U,R=spec(key,g)
            assert e==0 and h%7!=0
            data,msg=run(d,B,R)
            tests[7]+=(7**len(B)-1)//6
            counts=Counter((normratio(c),len(odd(q,7))-1) for w,c,q in data)
            if i in OTHER:
                if i in (8,32):
                    assert counts==Counter({(((1,1),(6,1)),-1):400})
                else:
                    assert counts==Counter({(((6,1),(1,1)),0):57})
                st['mixed']+=len(g)
            else:
                assert not data
                st['direct']+=len(g)
        classes[len(B)]+=1
        print('group',i,key,'profiles',len(g),msg,counts,flush=True)
    print('finite search totals',st,tests,classes)
    assert st==Counter(outer=22,pure=93,mixed=107,direct=316)
    assert tests==Counter({7:1740416,13:2413404})
def order13_at_zero(q):
    return next((i for i,x in enumerate(q) if x),999)
def init(R,s,t,p,rev=False):
    # R is homogeneous of degree 16 in eta, represented as 17 s-polynomials.
    if rev:R=R[::-1]
    if s is None:
        d=max(map(len,R))
        Q=[(h+[K()]*(d-len(h)))[::-1] for h in R]
    else:
        Q=[transZ1(h,s)[::-1] for h in R]
    I=[order13_at_zero(v) for v in Q]
    n=min(a+t*i for i,a in enumerate(I))
    T=trim([modQ(v[o],p) if o+t*i==n else 0 for i,(o,v) in enumerate(zip(I,Q))])
    assert n%2==0 and T
    e=len(odd(T,p))-1
    return n,e+e%2,T
def orbitDiscs(R,p):
    Q=[]
    for s in [1,-1]:
        n,m,T=init(R,s,0,p)
        w=extract(T,p)[0][1]
        Q.append((n,m,w))
    return Q
def normTable(G,i):
    key,g=G[i]
    N,D,W,w,h,m,M=prep(key,g)
    assert m % (13 if i in PURE else 7)
    U,V,D1,exp,_=info(key,g)
    assert U in [-1,0] and V-U in [1,2]
    # Verify the table on 32 distinct fibres. This also treats the adjoining pure profile.
    assert D==D1 and D+len(h)-1+10<32
    assert max(len(t)-1 for q in M for t in q)<=D+len(h)-1
    for s in range(2,34):
        w=valK(h,s)
        assert w
        f=frameK(key[0],s,U,V)
        Z=normK(f)
        assert [valK(t,s) for q in M for t in q]==[a*K(s)**exp*w*m for a in Z]
    if i in PURE:
        for j in PURE:
            if G[j][0][0]!=key[0]:continue
            a,b,d,e,_=info(*G[j])
            assert a<=U and b<=V and e==exp and d==D+2*(U+V-a-b)
            assert d+8+len(h)-1<32
    R=discM(M)
    assert len(R)==17
    return V-U,R
def local_mixed(G):
    for i in OTHER:
        k,R=normTable(G,i)
        if i in (8,32):
            assert k==1
            A=primitiveK(changeR(R,linK(1,1),linK(-1,1)))
        else:
            assert k==2
            A=primitiveK(changeR(R,linK(-1,1),linK(1,1)))
        q=orbitDiscs(A,7)
        print('mixed',i,q)
        assert sum(m-(w%2) for n,m,w in q)>10
        assert [m for n,m,w in q]=={8:[8,6],32:[8,8],19:[8,4],28:[8,8]}[i]
def local_pure(G):
    for i in (14,29,39):
        k,R=normTable(G,i)
        F=primitiveK(changeR(R,linK(1,k),linK(-1,k)))
        H=primitiveK(changeR(R,mulK(linK(-1,3-k),[K(1),K(3),K(3)]),mulK(linK(1,3-k),[K(-1),K(3),K(-3)])))
        q=orbitDiscs(H,13)
        w=orbitDiscs(F,13)
        print('pure',i,'at second ratio',q,'near one',w)
        assert all(m-(e%2)>=6 for n,m,e in q)
        if i==29:
            assert all(m-(e%2)>=6 for n,m,e in w)
            continue
        assert all(m-e%2>=4 for n,m,e in w)
        for s in [1,-1]:
            n,m,T=init(F,s,-1,13,rev=s==-1)
            print('secondary',i,s,n,m,T)
            assert m>=4 and extract(T,13)[0][0]%2==0
        S=transR(F,1)
        for s,t in [(K(),3),(s0,1),(-s0,1),(None,0)]:
            n,m,T=init(S,s,t,13)
            print('other disc',i,s,t,n,m,T)
            assert m-extract(T,13)[0][0]%2>=4
        c,f=ordinary_bound(F)
        assert not f and sum(c.values())==814
def finish(rem):
    G=list(groups(rem).items())
    verify_search(G)
    local_mixed(G)
    local_pure(G)
    print('all 538 residual profiles checked')
if __name__=='__main__':
    finish(classify(rows()))
