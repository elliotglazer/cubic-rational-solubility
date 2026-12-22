"""Local comparison checks for the ramified quadratic distinct from chi at three."""
from localnu import *
P=ka((1,0,3,0)); R=ka(kn(Q,4))
def sig(v):return sum((add(v[j:j+6],act(v[j:j+6])) for j in (0,6,12)),())
cs=[C for C in D if act(C)==C and fr(C)!=C and P in Dspan[C]]
def full(c,L,marked,other):
    A=rk(list(map(sig,L)))
    DA=rk([v for v in Dspan[c] if act(v)==v])
    X=rk([v[6:] for v in A])
    assert len(L)==9
    pure=contained(A,Z+mulp(P,marked))
    if not pure:return ('excluded',)
    return ('compatible',len(A),len(DA),len(X),axis_effect(A,DA),contained(A,Z+mulp(P,other)),sum(contained(A,Z+mulp(a,marked)) for a in span(DA)))
def far_samples(u,candidates=cs,depths=(1,2,3)):
    # T scaled by u, y=1/u, x=1+y
    x=kp(Q,u);y=Q
    # c'=c/u^4, C=c-2[u] since 1-u^2 is a cube
    labels=(x,y,W,u)
    rows={c:set() for c in candidates}
    def push(a):
        if None in a: return
        c=add(neg(ka(u)),neg(S4(*a)))
        if c in rows:rows[c].add(four(*a))
    def evaluate(T):push([ka(km(T,t)) for t in labels])
    for w in cl:
        if unit(km(w,Q)): evaluate(w)
        for j in (0,1,2,3):
            v=repeat_by(w,j)
            if j:
                push([add(neg(ka(v)),ka(km(Q,kt(v,t)))) for t in labels])
            if j==1:
                evaluate(v);evaluate(kp(Q,v))
            for center in W,Q:
                if unit(km(v,Q)): evaluate(kp(center,kt(v,u)))
                if j: evaluate(kp(center,kt(km(Q,v),u)))
    return {c:rk(R) for c,R in rows.items()}
def outer():
    # Include the extra E-coordinate h_5-C, omitted in localnu.py.
    labels=(I,kn(I,-1),Q,kn(Q,-1),W)
    rows=set()
    def push(l):
        if None in l:return
        c=neg(add(S4(*l[:4]),l[4]))
        if c==neg(R):rows.add(four(*l[:4])+add(l[4],c,-1))
    for u in cl:
        if all(unit(km(u,t)) for t in labels):push([ka(km(u,t)) for t in labels])
        for j in [1,2,3]:
            v=repeat_by(u,j)
            for center in labels:
                T=kp(center,v)
                push([ka(km(T,t)) for t in labels])
            push([add(neg(ka(v)),ka(km(Q,kt(v,t)))) for t in labels])
    A=rk(rows)
    assert len(A)==12 and P not in Dspan[neg(R)]
    for c in D:
        if c==fr(c)==neg(act(c)): assert contained(A,c+Z*3)
    for v in A:
        e,u,t=(add(x,act(x)) for x in [v[:6],v[6:12],v[12:18]])
        assert add(e,fr(e))==add(u,fr(u),-1)==add(t,fr(t),-1)==Z
    print('outer',len(A),'Q_B=0, scalar=0')
def active():
    assert set(cs)=={(a,0,0,b,d,0) for a,b in ((0,0),(0,2),(1,0),(1,1),(1,2)) for d in (1,2)}
    same=(1,1); opposite=(1,-1)
    for m,h in [(3,1),(3,-1),(6,1)]:
        y=repeat_by(kn(kt(I,(1,0,3,0)),h),m)
        x=km(Q,conj_i(y))
        assert coeff(x,y)==Z and movement(x,y)==(P,P)
        X=close_samples(x,y,cs)
        out=samples(x,y,[P,neg(P)],())
        for c in cs:
            b=full(c,X[c],opposite,same)
            if c not in out:
                assert b==('excluded',)
                continue
            assert b==('compatible',5,2,4,(0,0,0,0),True,9)
            assert contained(out[c],Z+R+neg(R))
            assert all(v[j:j+3]==Z[:3] for v in out[c] for j in (0,6,12))
        print('close',m,h,'8 excluded / 2 compatible, outside rows verified')
    y=kn(I,2);x=kp(Q,y)
    assert movement(x,y)[0]==neg(movement(x,y)[1])
    for c,L in samples(x,y,cs).items():
        b=full(c,L,same,opposite)
        if c[0]:assert b==('compatible',7,3,6,(0,0,0,0),False,27)
        else:assert b==('compatible',6,2,4,(0,0,0,0),True,9)
    print('four residues',len(cs),'passed')
    for j in range(3):
        u=kn(by(by(I)),4**j)
        for c,L in far_samples(u).items():
            b=full(c,L,same,opposite)
            if c[0]:assert b[1] in [7,8] and b[2:]==(3,6,(0,0,0,0),True,27)
            else:assert b==('compatible',7,2,4,(0,0,0,0),True,9)
        print('distant',j,len(cs),'passed')
if __name__=='__main__':
    outer()
    active()
