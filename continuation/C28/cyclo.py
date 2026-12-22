"""Normalized active trees for coincident signs; classes d[lambda]+c[2]."""
from itertools import combinations,product
from collections import Counter
from functools import lru_cache

def plus(*xs):return tuple(sum(z)%3 for z in zip(*xs))
def minus(x):return tuple((-a)%3 for a in x)
K=list(product(range(3),repeat=2))
@lru_cache(None)
def partitions(S):
    if len(S)<=1:return ((S,),)
    s=S[:1]
    outs=[]
    for P in partitions(S[1:]):
        if len(P)<3:outs.append((s,)+P)
        for i,g in enumerate(P):
            outs.append((s+g,)+P[:i]+P[i+1:])
    return tuple(outs)
# Any two distinct branches differ modulo lambda^4 after dividing by
# the node scale. They therefore have difference ±2^c modulo 9.
def trees(A,B,R):
    a,b,r=map(minus,[A,B,R])
    e={'0x':B,'0u':B,'0y':b,'0v':b,'xy':plus(r,A),'uv':plus(r,a),
       'xu':plus(R,B),'yv':plus(R,b),'xv':plus(r,b),'yu':plus(r,B)}
    e.update({x[::-1]:z for x,z in e.items()})
    def rec(S,m=None,top=None):
        if len(S)==1:return [S]
        if len(S)==3 and set(S)!=set('xy0'):return []
        res=[]
        for P in partitions(S):
            if len(P)==1:continue
            if any(len(g)==3 and set(g)!=set('xy0') for g in P):continue
            d=e[P[0][0]+P[1][0]][0]
            h=d if m is None else (d-m)%3+3
            if h==3 and m is not None:h=6
            if top is not None:
                if (d-m)%3!=2:continue
                h=2
            o={x:j for j,G in enumerate(P) for x in G}
            leading=[0,1,2] if top is None else [top[g[0]] for g in P]
            if len(set(leading))<len(P):continue
            if top is not None and any(top[x]!=leading[o[x]] for x in S):continue
            diff={}
            for x,y in combinations(S,2):
                if o[x]==o[y]:continue
                d0,c=e[x+y]
                if d0!=d:break
                h0=pow(2,c,9)
                if (h0-leading[o[x]]+leading[o[y]])%3:h0=-h0
                diff[x+y]=h0%9;diff[y+x]=(-h0)%9
            else:
                x0,y0=P[0][0],P[1][0]
                vals={x:(diff[x+y0]-diff[x0+y0])%9 if o[x]==0 else diff[x+x0] for x in S}
                if any((vals[x]-vals[y])%9!=w for (x,y),w in diff.items()):continue
                children=[]
                for G in P:
                    digs={g:((vals[G[0]]-vals[g])//3)%3 for g in G}
                    children.append(rec(G,d,digs if any(digs.values()) else None))
                for T in product(*children):
                    res.append((h,tuple(sorted(T,key=str))))
        return res
    return rec('xy0uv')
def leaves(T):
    return T if isinstance(T,str) else ''.join(map(leaves,T[1]))
def has_triple(T):
    if isinstance(T,str):return False
    if len(leaves(T))==3:
        assert T[0]>=6 and set(leaves(T))==set('xy0')
        return True
    return any(map(has_triple,T[1]))
def classify(A,B,R,T):
    assert T[0]==0
    if has_triple(T):return 'triple'
    if not any(A+B+R):
        big=[c for c in T[1] if len(leaves(c))==4]
        assert len(big)==1 and all(len(leaves(c))==2 for c in big[0][1])
        assert all(c[0]==6 for c in [big[0],*big[0][1]])
        return 'zero paired'
    pairs=[z for z in T[1] if len(leaves(z))==2]
    if len(pairs)==2:
        assert R==(0,2) and not any(A+B)
        return 'outer loose'
    assert len(T[1])==2 and '0' in T[1]
    big=next(z for z in T[1] if z!='0')
    inn={''.join(sorted(leaves(z))):z[0] for z in big[1] if len(leaves(z))==2}
    if not any(A+B):
        if len(inn)==1:
            assert R==(0,2) and big[0]==6 and set(inn)<=set(['ux','vy'])
            return 'inner loose'
        assert set(inn)==set(['ux','vy']) and min([big[0],*inn.values()])>=4
        return 'opposed pairs'
    if B!= (0,0):
        assert not B[0] and R[0]==1 and big[0]==2 and inn=={'ux':2,'vy':2}
        return 'beta'
    if R[0]:
        assert R[0]==1 and A[0]==0 and big[0]==5 and inn=={'ux':2,'vy':2}
        return 'alpha pairs'
    assert R==(0,0) and big[0]==6 and set(inn)<=set(['xy','uv'])
    if len(inn)==1:
        assert A[0]==0 and min(inn.values())==6
        return 'alpha single'
    assert min(inn.values())>=4
    return 'monochrome pairs'
if __name__=='__main__':
    ranks=Counter()
    counts=Counter()
    for A,B,R in product(K,repeat=3):
        T=trees(A,B,R)
        if not T:continue
        rank=2 if (A[0]*B[1]-B[0]*A[1])%3 else int(any(A+B))
        assert rank<=1
        ranks[rank]+=1
        if any(A) and any(B):continue
        for x in T:counts[classify(A,B,R,x)]+=1
    print('raw class triples by rank',dict(ranks))
    print('normalized patterns by type',dict(counts))
