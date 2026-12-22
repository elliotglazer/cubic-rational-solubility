"""Positive two signs agreeing locally at 3."""
from pathlib import Path
exec((Path(__file__).parent/'localnu.py').read_text().split('def check(')[0])
def rat(v):
    return sum((add(t,fr(t)) for t in [v[i:i+6] for i in range(0,len(v),6)]),())
def even(v):
    return sum((add(t,act(t)) for t in [v[i:i+6] for i in range(0,len(v),6)]),())
def inp(v):return tuple([v[0],v[3]])
def shr(v):
    return tuple([inp(v[j:j+6]) for j in range(0,len(v),6)])
def exc():
    for a in (1,-1):
        for d in (1,-1):
            y=kn(Q,-3*a*(1+3*a));x=kp(y,kn(Q,-27*d))
            A=coeff(x,y); C=neg(A)
            p,q=movement(x,y)
            Klist=[c for c in candidate_C(x,y) if c==fr(c)]
            P=samples(x,y,Klist,range(1,10))
            print('a,d,A,q',a,d,A,q)
            for c in Klist:
                R=rk(list(map(rat,P[c])))
                L=rk(list(map(even,R)))
                print(c,'rk',len(P[c]),len(R),len(L),'pure gq',contained(R,Z+Z+q),'fD',axis_effect(R,rk(list(map(rat,D[c]))))[0], 'rows', [shr(t) for t in L])

def opposite_pairs():
    """Scalar lists in cyclo.md §4. For degree two discard descended lists."""
    for degree in (1,2):
        E=make(degree)
        for v,j in [(0,1),(1,0),(1,1),(1,2)]:
            h=(v,0,0,j,0,0)
            cs=set()
            for c,S in E.items():
                if h not in span(S) or h not in span(E[neg(c)]):continue
                if v:
                    assert c in {h,neg(h)}
                    if degree==1:
                        assert len(rk(list(map(even,S))))==3-c[0]
                    cs.add(c)
                    continue
                if degree==2 and fr(c)==c:continue
                cs.add(c)
                assert len(rk(S+E[neg(c)]))==degree+1
                assert sum(h in span(E[add(c,h,k)]) for k in (-1,1))==1
            if v:
                assert cs=={h,neg(h)}
            else:
                assert cs=={(0,0,0,s*(2-degree),s*(degree-1),k)
                            for s in (1,2) for k in range(3)}
            print('pairs, degree',degree,'movement',h,'count',len(cs))
def one_pair(m=6,sign=1):
    """One vanishing pair and outer labels -1,1. Use only samples stable through v=∞."""
    qq=(0,0,0,1,0,0)
    x=kn(repeat_by(Q,m),4*sign);y=kn(Q,-1)
    labels=(x,y,W,Q)
    cand={c for c,S in D.items() if qq in span(S) and (c==fr(c) or c==act(c) or c==act(c,-1))}
    rows={c:set() for c in cand}
    def push(a):
        c=neg(S4(*a))
        if c in rows:rows[c].add(four(*a))
    def at(T):push([ka(km(T,t)) for t in labels])
    for u in cl:
        if unit(km(u,Q)) and unit(km(u,y)):at(u)
        if unit(km(u,Q)):at(kt(x,u))
        for j in (1,2,3):
            v=repeat_by(u,j)
            for t in (W,y,Q):at(kp(t,v))
            at(kt(x,v));at(kt(x,km(Q,v)))
            mv=neg(ka(v)); push([add(mv,ka(km(Q,kt(v,t)))) for t in labels])
    from collections import Counter
    stats=Counter()
    for c,R in rows.items():
        P=rk(R);S=D[c]
        if c==fr(c):P=rk(list(map(rat,P)));S=rk(list(map(rat,S)))
        assert len(P)==3*len(S)
        assert axis_effect(P,S)==(0,0,0,0)
        assert len(rk(P+[Z+s+s for s in S]))==len(P)
        assert contained(P,Z+qq+neg(qq)) == (c[4]!=0 and not any(c[:4]) and c[5]==0)
        stats[len(P),len(S),axis_effect(P,S),contained(P,Z+qq+neg(qq)),len(rk(P+[Z+s+s for s in S]))-len(P)]+=1
    print(m,sign,stats)

if __name__=='__main__':
    opposite_pairs()
    for m,sign in [(6,1),(6,-1),(9,1)]:one_pair(m,sign)
