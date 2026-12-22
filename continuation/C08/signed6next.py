"""Reproduce the signed d=6,n=1,k=6 exclusion."""
import signed6one as so
import signed6low as lo
import signed6scan as sc
import signed6exact as se
import signed6disc as sd
import signed6edges as ed
import signed6net as nt
import signed_pure as fp
from collections import Counter
from itertools import product
from fractions import Fraction

def candidate(reduce=True):
    allc={(l,p) for l,p,g in so.candidates() if p[3]+2*p[4]+6-p[0]==6}
    print('k=6 original count',len(allc))
    assert len(allc)==63
    if reduce:
        for l,p in list(allc):
            if l[2:]!=(-1,-1):continue
            new=(2-l[0],2-l[1],0,-1)
            profile=p[:7]+(p[8],p[7],3-p[9])
            assert (new,profile) in allc
            allc.remove((l,p))
    print('retained',len(allc))
    return sorted(allc)

def verify37(cases):
    sc.prime(37)
    counts=Counter()
    out={}
    for l,P in cases:
        e,h,v,i,j,q,w,A,B,theta=P
        basis=lo.solve(l,P)
        assert len(basis)<=3
        counts[len(basis)]+=1
        if not basis:continue
        Co=sd.entries(l,P,basis)
        good=[]
        for t in sd.proj(len(basis)):
            F=sd.vals(Co,t)
            D=sd.discr(F)
            if D:
                odd=sc.ram(D);odd+=odd%2
                if e:odd-=nt.order(D)%2
                if odd>(10-e if e else 12):continue
            good.append(t)
        if good:
            out[l,P]=(len(basis),good)
            print(l,P,len(basis),len(good),good)
    print('dimensions',counts,'surviving profiles',len(out))
    return out
def normalize(t):
    return [v*pow(next(z for z in t if z),-1,37)%37 for v in t]
K=se.K
lam=ed.lam
def red(k):
    k=k if isinstance(k,K) else K(k)
    return int((k.a.numerator*pow(k.a.denominator,-1,37)+10*k.b.numerator*pow(k.b.denominator,-1,37))%37)
def checkspace(l,P,n):
    se.start()
    M=lo.solve(l,P);assert len(M)==n
    sc.prime(37)
    R=lo.solve(l,P)
    for x,y in zip(M,R):
        for a,b in zip(x,y):
            for i in set(a)|set(b):
                for j in set(a.get(i,{}))|set(b.get(i,{})):
                    assert red(a.get(i,{}).get(j,0))==b.get(i,{}).get(j,0)
    return M
def pure(P,M):
    se.start();l=(1,1,0,0)
    if len(M)==1:
        Q=[lo.scale(a,4) for a in lo.norm(l,P,M[0],M[0])]
        assert Q==[{0:-1,2:5,4:-10,6:10,8:-5,10:1},{},{},{1:8,3:-15,5:6,7:1},{},{},{2:-16}]
    else:
        assert len(M)==2
        assert tuple(M[0])==({4:{0:1},1:{-3:-1,-1:3,1:-3,3:1}}, {})
        assert tuple(M[1])==({3:{-2:2,0:7},0:{-3:-1,-1:3,1:-3,3:1}},{0:{-2:1}})
def classify(S):
    groups={};net=None
    for (l,P),(n,good) in S.items():
        M=checkspace(l,P,n)
        if l==(1,1,0,0):
            pure(P,M)
            continue
        if l==(0,1,-1,0):
            if n==3:net=(l,P,M,good)
            else:
                assert net is not None and M==[net[2][0],net[2][2]]
                assert all([a,0,b] in net[3] for a,b in good)
            continue
        name=60 if l==(0,1,0,-1) else None
        if name is None:
            assert l in ((1,1,-1,0),(1,1,0,-1))
            name=({(2,3,1):449,(3,1,2):450,(1,2,1):451}[P[7:]])+(11 if l[3] else 0)
        assert n==2
        pt=[[0,1] if t is None else [1,red(t)] for t in ed.targets[name]]
        assert sorted(pt)==sorted(good)
        if name in groups:assert M==groups[name][2]
        else:groups[name]=l,P,M
    assert set(groups)==set(ed.targets) and net is not None
    return groups,net
def addpoly(a,b):
    return fp.add(a,b)
def square(a):
    return fp.mul(a,a)
def odd(A):
    assert A
    v=sc.ram(A)
    return v+v%2

def divK(a,b):
    z=list(a)
    assert b[-1]
    M=[K(0)]*max(0,len(a)+1-len(b))
    for i in range(len(M)-1,-1,-1):
        u=z[i+len(b)-1]*b[-1]**(-1)
        M[i]=u
        for j,x in enumerate(b):z[i+j]-=x*u
    assert not any(z)
    return M

def powerK(a,m):
    # Verify a=lc(a)*H^m with H monic, then return H.
    n=(len(a)-1)//m
    assert n*m==len(a)-1 and a[-1]
    g=[v*(a[-1]**(-1)) for v in a]
    rem=g[:];H=[K(0)]*n+[K(1)]
    def pw():
        x=[K(1)]
        for _ in range(m):
            t=[K(0)]*(len(x)+n)
            for i,u in enumerate(x):
                for j,v in enumerate(H):t[i+j]+=u*v
            x=t
        return x
    for j in range(1,n+1):
        H[n-j]=(g[-j-1]-pw()[-j-1])*Fraction(1,m)
    assert pw()==g
    return H

def edge(W,x,e):
    # Substitute local s=h^e X. h is the pencil displacement.
    B=[ed.shift_s(r,x) for r in W]
    m,n=e.numerator,e.denominator
    w=min(m*i+n*j for j,row in enumerate(B) for i,y in enumerate(row) if y!=ed.zero)
    v=min(i for row in B for i,y in enumerate(row) if y!=ed.zero)
    T=[]
    for d in range(3):
        F=[]
        for i in range(v,101):
            j=(w+d-i*m)//n
            F.append(K(*B[j][i]) if 0<=j<len(B) and n*j+i*m==w+d else K(0))
        while F and not F[-1]:F.pop()
        T.append(F)
    A=[red(v) for v in T[0]]
    while A and not A[0]:A=A[1:]
    assert A and A[-1]
    return sc.ram(A),T
def edge_secondary(T,kind):
    a,b,c=T
    m=3 if kind=='triple' else 2
    H=powerK(a,m)
    z=fp.trim([red(t) for t in H])
    assert fp.degree(z)==len(H)-1 and z[0]
    assert fp.degree(fp.gcd(z,fp.dep(z)))==0
    A,B,C=[fp.trim([red(t) for t in V]) for V in T]
    if kind=='tangent':
        divK(b,H)
        V=fp.sub(square(fp.dep(B)),fp.scale(fp.mul(fp.dep(fp.dep(A)),C),2))
    else:V=B
    d=fp.degree(z)-fp.degree(fp.gcd(z,V))
    return m*d
def exact_exception(l,P,M,t):
    se.start()
    a,b=([K(0),K(1)] if t is None else [K(1),K(t) if not isinstance(t,K) else t])
    N=[{} for i in range(7)]
    for x,X in zip((a,b),M):
        for y,Y in zip((a,b),M):
            U=lo.norm(l,P,X,Y)
            for i in range(7):N[i]=lo.add(N[i],lo.scale(U[i],x*y))
    if not N[0]:return 'zero'
    if not N[6]:return 'infty'
    assert P[3]==1 and any(not sum(v*r**i for i,v in N[6].items()) for r in (-1,1))
    return 'sign'

def pencils(groups):
    for name,(l,P,M) in sorted(groups.items()):
        W=ed.get(name,l,P)
        for t in ed.targets[name]:
            flag=exact_exception(l,P,M,t)
            X=ed.shift_t(W,t)
            j=next(i for i,r in enumerate(X) if any(a!=ed.zero for a in r))
            b=fp.trim([ed.red(x) for x in X[j]])
            score=odd(b)
            total=score
            checks=[]
            if name==60:choices=[(1,1),(-1,1),(None,1)] if t==0 else [(None,1)]
            if name in (449,460):choices=[(-t,1)] if t in (1,-1) else [(0,3)]
            if name==450:choices=[(0,1)]
            if name in (451,462):
                choices=[] if t==0 else [(1,Fraction(1,2)),(-1,1)] if t in (1,(-1-lam)*Fraction(1,2)) else [(-1,Fraction(1,2)),(1,1)]
            if name==461:choices=[(1 if t==1+lam else -1,1)]
            for x,e in choices:
                scoreadd,T=edge(X,x,Fraction(e))
                if name==60 and x is None:scoreadd=edge_secondary(T,'tangent' if t==0 else 'triple')
                if name==461:scoreadd=edge_secondary(T,'simple')
                shifted=ed.shift_s(X[j],x)
                baseodd=nt.order([ed.red(u) for u in shifted])%2
                total+=scoreadd-baseodd
                checks.append((x,str(e),scoreadd,baseodd))
            print('pencil',name,t,flag,'j',j,'base',score,'checks',checks,'sum',total)
            assert total>12
def trimred(a):return fp.trim([v%37 for v in a])
def initial_value(R,x,l,m):
    # keep only minimum total-degree terms in the three centred variables
    T=nt.shift_s(R,x)
    n=min(i+j+nt.order(v) for (i,j),v in T.items())
    G=trimred([sum(l**i*m**j*v[k] for (i,j),v in T.items() if i+j+k==n) for k in range(n+1)])
    h=nt.order(G);H=G[h:]
    assert H
    return n,h,H,sc.ram(H)
def netcheck(net):
    l,P,M,good=net
    R=nt.universal((l,P))
    sc.prime(37)
    T=lo.solve(l,P)
    co=sd.entries(l,P,T)
    assert all(Mr==[v*(-1)**(i+j+k) for k,v in enumerate(R[j,i])] for (i,j),Mr in R.items())
    # The three marked functions are multiples of A, B+C and B-C, respectively.
    se.start()
    import signed_local as sl
    for i,x in enumerate(M):
        for j,y in enumerate(M):
            F=lo.norm(l,P,x,y)
            assert F[6]==({2:1} if i==j==0 else {})
            z=[0,-1,1][i] if i==j else 0
            assert F[0]=={d:z*v for d,v in ((0,1),(2,-4),(4,6),(6,-4),(8,1)) if z}
    # Cases eliminated by reduced geometric genus. The coefficient indices below refer to powers of Z.
    union=[[1,0,0],[1,1,36],[1,36,36],[0,1,1],[0,1,36]]
    for a in good:
        if a in union:continue
        F=sd.vals(co,a);D=sd.discr(F)
        assert D
        if a==[1,0,18]:
            assert odd(D)==10 and nt.order(D)%2==0
            assert [(i,nt.order(h)) for i,h in enumerate(F) if h]==[(0,0),(1,1),(3,1),(4,2),(6,2)]
        else:
            assert a in [[1,18,18],[1,19,18],[0,0,1]] and odd(D)==12 and (not F[6] or not F[0])
        union.append(a)
    assert sorted(union)==sorted(good)
    print('net, excluded by residual genus',union[5:])
    for case in (0,1):
        U=nt.change(R,case);V=nt.shift_s(U,1)
        assert min(i+nt.order(v) for (i,j),v in V.items())==20
        print('case',case,'first sign',initial_value(U,1,1,0))
        assert initial_value(U,1,1,0)[-1]==(6 if case==0 else 5)
    # Case 0 at infinity. Use C/2 and B/2 for the two parameters.
    U=nt.coord(R,lambda i,j:((i+j-k-h,k+h,nt.comb(i,k)*nt.comb(j,h)*(-1)**(j-h)) for k in range(i+1) for h in range(j+1)))
    V=nt.shift_s(U,None)
    assert min(j+nt.order(v) for (i,j),v in V.items())==34
    print('case 0 infinity',initial_value(U,None,0,1))
    assert initial_value(U,None,0,1)[-1]==2
    g=[1,0,-3,0,9]
    assert min(i for i,j in U if not j)==2
    assert sl.trim(U[2,0][:])==sl.scale(sl.prod([0,0,1],sl.pw([1,0,-1],18),g,g),12)
    assert fp.degree(fp.gcd(trimred(g),fp.dep(trimred(g))))==0
    assert fp.degree(fp.gcd(trimred(g),trimred(U[3,0])))==0
    print('case 0 B=0, four pairs of simple roots')
    # Case 1. First nonzero reduction on the unchanged parameter line.
    U=nt.change(R,1)
    assert min(2*i+j for i,j in U)==2
    pairs=Counter()
    for a,b in [(1,m) for m in range(37)]+[(0,1)]:
        h=trimred([a*x+b*y for x,y in zip(U[1,0],U[0,2])])
        count=odd(h)
        shifted=[]
        for k in range(len(h)):
            shifted.append(sum(v*nt.comb(j,k) for j,v in enumerate(h) if j>=k)%37)
        ext=count-nt.order(shifted)%2
        assert ext>=10
        pairs[ext]+=1
    print('case 1 outside sign',pairs)
    # Case 2. Centre (A,p,q)=(0,0,1).
    U=nt.change(R,2)
    h=trimred(U[0,0])
    assert odd(h)==8 and nt.order([t%37 for t in nt.shift_s(U,1)[0,0]])==26
    rows=[initial_value(U,1,a,b) for a,b in [(1,m) for m in range(37)]+[(0,1)]]
    assert all(x[0]==26 for x in rows)
    counts=Counter(x[-1] for x in rows)
    print('case 2 additional at sign',counts)
    assert min(counts)>=6
if __name__=='__main__':
    survivors=verify37(candidate())
    groups,net=classify(survivors)
    pencils(groups)
    netcheck(net)
    print('All k = 6 cases excluded.')
