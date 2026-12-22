"""Explore nonsplit ν and split positive Picard labels."""
from pathlib import Path
from functools import lru_cache
root=Path(__file__).resolve().parents[2]
src=(root/'checks/scalar-plane.py').read_text()
exec(src.split('make_K_zero=make(')[0])
ka=lru_cache(maxsize=2**14)(ka)
I=(0,0,1,0)
W=(0,0,0,0)
def times(c,v):return tuple(c*x%3 for x in v)
def mulp(r,f):return times(f[0],r)+times(f[1],r)
def conj_i(v):a,b,c,d=v;return (a,b,-c,-d)
def fr(r):return ka(conj_i(rep[r]))
def repeat_by(x,n):
    for i in range(n):x=by(x)
    return x
def coeff(x,y):return add(ka(x),ka(km(y,Q)))
def movement(x,y):return neg(add(ka(x),ka(y),-1)),add(ka(x),ka(km(x,Q)),-1)
def four(A,B,R,S):
    a,b,c,d=A,B,R,S
    return add(add(a,b),add(c,d),-1)+add(a,b,-1)+add(c,d,-1)
axes=[(1,0),(0,1),(1,1),(1,-1)]
D=make(2)
Dspan={c:span(d) for c,d in D.items()}
def candidate_C(x,y):
    r=movement(x,y)
    return [c for c in D if all(v in Dspan[c] for v in r)]
def samples(x,y,cs,depths=range(1,4)):
    labels=(x,y,W,Q)
    A=coeff(x,y)
    rows={c:set() for c in cs}
    def push(a):
        if None in a:return
        c=add(A,neg(S4(*a)))
        if c in rows:rows[c].add(four(*a))
    for u,a in cl.items():
        if all(unit(km(u,t)) for t in labels):push([ka(km(u,t)) for t in labels])
        for j in depths:
            v=repeat_by(u,j)
            for center in labels:
                T=kp(center,v)
                push([ka(km(T,t)) for t in labels])
            mV=neg(ka(v))
            push([add(mV,ka(km(Q,kt(v,t)))) for t in labels])
    return {c:rk(R) for c,R in rows.items()}
def contained(L,v):return len(rk(L+[v]))==len(L)
def axis_effect(L,Dc):
    P=rk([x[6:] for x in L])
    return tuple(len(rk(P+[mulp(d,f) for d in Dc]))-len(P) for f in axes)
def check(x,y,depths=range(1,4)):
    A=coeff(x,y)
    R,S=movement(x,y)
    print("A,r",A,R,S)
    from collections import Counter
    stats=Counter()
    cs=candidate_C(x,y)
    Ps=samples(x,y,cs,depths)
    for c,L in Ps.items():
        P=rk([u[6:] for u in L])
        assert len(L)<=9
        if not (contained(P,R+S) and contained(P,S+neg(R))):continue
        signs=[]
        if c==fr(c):signs.append('K')
        if c==act(c):signs.append('u')
        if c==act(c,-1):signs.append('r')
        sigma=''.join(signs)
        stats[(len(L),sigma,axis_effect(L,D[c]))]+=1
    print('tested',len(cs),'compatible',sum(stats.values()))
    print(*sorted(stats.items()),sep='\n')
    return Ps

def close_samples(x,y,cs):
    labels=(x,y,W,Q)
    A=coeff(x,y)
    rows={c:set() for c in cs}
    def push(a):
        if None in a:return
        c=add(A,neg(S4(*a)))
        if c in rows:rows[c].add(four(*a))
    def evaluate(T):push([ka(km(T,t)) for t in labels])
    for u,a in cl.items():
        if unit(km(u,Q)):evaluate(u)
        for j in range(4):
            v=repeat_by(u,j)
            if j:
                push([add(neg(ka(v)),ka(km(Q,kt(v,t)))) for t in labels])
            if j in (1,2):evaluate(v);evaluate(kp(Q,v))
            for center,scale in ((W,y),(Q,km(x,Q))):
                if unit(km(v,Q)):evaluate(kp(center,kt(v,scale)))
                if j:evaluate(kp(center,kt(km(Q,v),scale)))
    return {c:rk(R) for c,R in rows.items()}
def active_close():
    z0=ka((1,0,0,1));z=add(z0,fr(z0),-1)
    for n,sign in [(3,1),(3,-1),(6,1)]:
        u=kt(I,pw((1,0,0,1),2));u=kn(u,4*sign)
        y=repeat_by(u,n);x=km(Q,conj_i(y))
        assert ka(y)==z and coeff(x,y)==Z and movement(x,y)==(z,z)
        Ps=close_samples(x,y,[z,neg(z)])
        for C,P in Ps.items():
            def sig(v):return sum((add(v[j:j+6],act(v[j:j+6],-1)) for j in (0,6,12)),())
            L=rk(list(map(sig,P)));DA=rk([a for a in Dspan[C] if act(a,-1)==a])
            assert len(DA)==1 and len(P)==9 and len(L)==2
            assert contained(L,Z+z+neg(z))
            assert not contained(L,Z+z+z)
            assert all(contained(rk([v[6:] for v in L]),mulp(z,f)) for f in axes)
            print('close',n,'sign',sign,C,'H rank',len(P),'base rank',len(L),'D rank',len(DA))
def residue_checks():
    from itertools import permutations
    S=[pw((1,0,1,0),9*j) for j in range(8)]
    found=0
    for a,b,c in permutations(S[1:],3):
        t=[a,b,Q,c]
        if ku(kt(a,conj_i(b)))!=c or ku(kt(b,conj_i(a)))!=c:continue
        x=lambda i,j:ka(km(t[i],t[j]))[:5]
        if x(0,1)!=x(2,3) or x(0,1)!=add(x(0,2),x(1,3)) or x(0,1)!=add(x(0,3),x(1,2)):continue
        assert c==ku(kn(Q,-1)) and {a,b}=={I,ku(kn(I,-1))}
        assert add(x(0,2),x(1,2),-1)==Z[:5]
        found+=1
    assert found==2
    print('six-label distinct residues',found)

def six_residue_model():
    labels=(I,kn(I,-1),Q,kn(Q,-1),W)
    rows={c:set() for c in D}
    def push(l):
        if None in l:return
        c=neg(add(S4(*l[:4]),l[4]))
        rows[c].add(four(*l[:4]))
    for u,a in cl.items():
        if all(unit(km(u,t)) for t in labels):push([ka(km(u,t)) for t in labels])
        for j in [1,2,3]:
            v=repeat_by(u,j)
            for center in labels:
                T=kp(center,v)
                push([ka(km(T,t)) for t in labels])
            mV=neg(ka(v))
            push([add(mV,ka(km(Q,kt(v,t)))) for t in labels])
    return {c:rk(R) for c,R in rows.items()}
def outer_checks():
    z0=ka((1,0,0,1))
    P=add(z0,fr(z0),-1)
    assert act(P)==neg(P) and fr(P)==neg(P)
    anti=[c for c in D if act(c,-1)==c and fr(c)!=c and P in Dspan[c]]
    assert set(anti)=={P,neg(P)}
    print('non-rational active coefficients over third quadratic',len(anti))
    for k in (0,1,2):
        a=(0,3*k,1,0)
        labels=(a,kn(a,-1),Q,kn(Q,-1))
        e=lambda i,j:ka(km(labels[i],labels[j]))
        p=add(e(0,2),e(1,2),-1)
        assert (act(p)==fr(p)==neg(p))==(k==0)
    print('surviving common shift',0)
    C=ka((2,0,0,0))
    A=six_residue_model()[C]
    def pi(v):
        e,u,t=v[:6],v[6:12],v[12:]
        e=add(e,fr(e));u=add(u,fr(u),-1);t=add(t,fr(t),-1)
        return add(e,act(e))+add(u,act(u),-1)+add(t,act(t),-1)
    L=rk(list(map(pi,A)))
    assert len(A)==9 and len(L)==2 and contained(L,Z+P+Z) and contained(L,Z+Z+P)
    assert P in Dspan[C]
    print('four-residue actual over H',len(A),'over Q3',len(L),'pure planes')
if __name__=='__main__':
    active_close()
    residue_checks()
    outer_checks()
