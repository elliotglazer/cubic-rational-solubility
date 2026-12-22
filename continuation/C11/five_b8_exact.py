from five_b8_pencils import *
from five_b7 import interpZ,bdiscZ,remZ
def d2(M):
    # M = a^2 M0+ab M1+b^2 M2, degree at most 10 in s
    from math import lcm
    m=lcm(*(x.denominator for w in M for g in w for c in g for x in (c.a,c.b)))
    assert m%97
    print("integral multiplier",m)
    tab=[]
    for s in range(1,82):
        vals=[[valK(g,s) for g in w] for w in M]
        S=[]
        for t in range(-8,9):
            q=[(m*(a+b*t+c*t*t)).integer() for a,b,c in zip(*vals)]
            S.append(bdiscZ(q))
        g=interpZ(S,-8)
        tab.append(g+[K()]*(17-len(g)))
    return [interpZ(t,1) for t in zip(*tab)]
def tangent(D,r,alpha,s,n,p):
    L=[transZ1(t+[K()]*(81-len(t)),s)[::-1] for t in D]
    Q=[transZ1(row,alpha)[::-1] for row in zip(*L)]
    assert all(not v for i,row in enumerate(Q[:n]) for j,v in enumerate(row[:n-i]))
    return trim([modQ(Q[i][n-i],p) if i+17>n else 0 for i in range(n+1)])
def check_pair_mod(p=97):
    for k in 'ABC':
        I,M=build(k)
        P=intoF(M,p);F=tform(P,p)
        bad=[]
        for t in [None]+list(range(p)):
            f=trim(list(F[-1])) if t==None else trim([val(a,t,p) for a in zip(*F)])
            z=len(odd(f,p))-1
            if z<=10:bad.append((t,z))
        print('pair',k,p,bad)
        assert bad==([(1,0)] if k=='A' else [])
        if k=='A':
            D=d2(M)
            for s in [1,-1]:
                r=tangent(D,None,1,s,22,p)
                print('sign',s,'tangent',r[12:],'simple off origin',simple(r,p))
                assert r[:12]==[0]*12 and simple(r,p)>=6
if __name__=='__main__':check_pair_mod()
def trim_nonzero(q):
    q=trim(list(q))
    while q and not q[0]:q=q[1:]
    return q
def doublecheck(W,alpha,p):
    H=trim([valK(q,alpha) for q in W])
    for h in (0,-1,1):
        while H and not valK(H,h):H,r=remZ(H,[K(-h),K(1)]);assert not r
    assert len(H)==9
    from five_b7 import gcdK
    G=gcdK(H,[i*z for i,z in enumerate(H)][1:])
    assert len(G)==5
    A=fromK(W,p)
    f=trim([val(t,alpha,p) for t in A]);d=trim([val(der(t,p),alpha,p) for t in A])
    _,h=extract(f,p);g=gcd(h,der(h,p),p)
    assert len(h)==9 and len(g)==5 and len(sqrfree(g,p))==5 and len(gcd(g,d,p))==1
    print('four simple-root pairs, derivative unit, parameter',alpha)
def planes(p=31):
    for k,W in zip('ABC',cases()):
        A=fromK(W,p)
        small=enum(A,k,p)
        if k=='A':
            assert small==[(1,1,1,0),(0,1,0,10),(0,0,1,10)]
            doublecheck(W,1,p)
            for x in (None,0):
                f=trim([a[-1] if x==None and len(a)==17 else 0 if x==None else val(a,0,p) for a in A])
                w,h=extract(f,p)
                assert len(h)==11 and simple(h,p)==10
            for s in (1,-1,0):
                T=tau(A,s,p);v,H=extract(T,p)
                print('s',s,'special orders',v,'simple away',simple(H,p))
                assert simple(H,p)>=(4 if s==0 else 6)
        else:
            assert small==[(1,0,0,0)]
            doublecheck(W,0,p)
            for s in (1,-1):
                Q=[transZ1(v,s)[::-1] for v in zip(*W)]
                assert not any(Q[i][j] for i in range(6) for j in range(6-i))
                T=[modQ(Q[6-j][j],p) for j in range(7)]
                assert T[0] and T[6] and simple(T,p)==6
                print('s',s,'tangent',T,'simple 6')
def classify8(pr,l):
    k,e,h,v,i,j,q,w,A,B,t=pr
    assert (k,e,i,j)==(8,0,1,1)
    a,b,c,d=l
    if (c,d)==(-1,-1):
        a,b,c,d=2-a,2-b,0,-1
        A,B,t=B,A,3-t
    assert b==1 and (c,d) in [(-1,0),(0,-1)]
    if a==0:
        assert (h,v,A,B,t)==(3,1,2,2,1)
        return 'Aplane' if c else 'Apair'
    if a==1:
        if (h,v,A,B,t)==(1,2,1,2,1):return 'Bplane'
        assert (h,v,A,B,t)==(3,1,3,1,2) and not c
        return 'Bpair'
    assert a==2 and not c and (h,v,A,B,t)==(1,2,2,1,2)
    return 'Cpair'
def all8(data):
    types=Counter(classify8(pr,l) for pr,l,n,B in data if pr[0]==8)
    print('degree eight cases',types)
    assert types==Counter(Aplane=2,Apair=2,Bplane=6,Bpair=2,Cpair=2)
    planes();check_pair_mod()
    print('k=8 tests passed')
