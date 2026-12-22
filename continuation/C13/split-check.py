"""Finite stress sample of C13/split.md §§3-4 and compact.md §1.
Not exhaustive. Uses exact calculations in Z[lambda], lambda^2=-3.
The coefficient 2*zeta=lambda-1 is handled without division by 2.
"""
from pathlib import Path
from itertools import combinations
from functools import lru_cache
q=Path(__file__).with_name('cluster_check.py')
exec(compile(q.read_text().split('# denominators')[0],str(q),'exec'))
v=lru_cache(50000)(v)
O=(0,0)
Z=scale(minus(L,R),4) # 4(lambda-1)=8*zeta, same cube class
sq=lambda x:times(x,x)
cu=lambda x:times(x,sq(x))
def inverse_residue(x,m):
    if v(x)<m:return 0
    assert v(x)==m
    for _ in range(m):x=x[1],-x[0]//3
    return x[0]%3 # 1/x == x mod 3 for nonzero residues
def test(X,Y,d):
    # d represents an anti-invariant cube class. X,Y are cubes.
    p=minus(X,R)
    if not cube(times(times(minus(d,X),d),p)):return
    if not cube(times(times(minus(d,Y),d),p)):return
    xy=times(X,Y)
    x=minus(xy,d);y=minus(R,d)
    if O in (x,y):return
    if not same(times(x,y),times(p,d)):return
    alpha=times(x,sq(y))
    if not any(same(alpha,z) for z in (R,Z,sq(Z))):return
    # Crossing to common denominator Y gives five finite labels.
    ts=[xy,d,Y,times(d,Y),O]
    if len(set(ts))!=5:return
    ee=[1,-1,1,-1,0]
    E=[1,1,-1,-1,0]
    ds=[[v(minus(a,b)) for b in ts] for a in ts]
    triples=[]
    for S in combinations(range(5),3):
        A=set(S)
        if min(ds[i][j] for i,j in combinations(S,2))>max(ds[i][j] for i in S for j in set(range(5))-A):
            if any(sum(w[i] for i in S)%3 for w in (ee,E)):return 'excluded triple'
            triples.append(S)
    assert len(triples)<=1
    # Necessary scalar annulus derivative for each isolated pair.
    for i,j in combinations(range(5),2):
        U=set(range(5))-{i,j}
        m=max(ds[i][t] for t in U)
        if ds[i][j]<=m:continue
        mean=(E[i]+E[j])*2%3
        s=sum((E[t]-mean)*inverse_residue(minus(ts[i],ts[t]),m) for t in U)
        if s%3:return 'excluded derivative'
    if triples:
        assert cube(p)
        if cube(d):
            assert cube(alpha)
            return 'triple zero'
        assert any(same(alpha,z) for z in (d,sq(d))) and not cube(alpha)
        return 'triple rank one'
    assert cube(alpha)
    if cube(p) and cube(d):return 'compact all cubes'
    assert not (v(X) or v(Y) or v(d))
    r=v(y); s1=v(p);s2=v(minus(Y,R))
    assert min(s1,s2)>=r+4,(X,Y,d,r,s1,s2)
    if r==0:assert min(s1,s2)>=6
    assert r!=2
    return 'compact r='+str(min(4,r))
xs=set();ds=set()
for n in range(0,16):
    for a in (1,-1,4,-4,7,-7):
        for b in (0,1,-1):
            u=times(power(n),(a,b))
            for x in (u,plus(R,u),minus(u,R)):
                if x==O:continue
                if x!=R and cube(x) and same(minus(x,R),conj(minus(x,R))):xs.add(x)
                if cube(norm(x)):ds.add(x)
ds.add(times(Z,power(6)))
ds.add(plus(R,times(power(3),minus(R,power(3)))))
xs=sorted(xs);ds=sorted(ds)
tally=Counter();n=0
for d in ds:
    candidates=[X for X in xs if d!=X and cube(times(times(minus(d,X),d),minus(X,R)))]
    for X,Y in product(candidates,repeat=2):
        if not same(minus(X,R),minus(Y,R)):continue
        n+=1
        z=test(X,Y,d)
        if z:tally[z]+=1
print(len(xs),len(ds),n)
print(tally)
assert {'triple zero','triple rank one','compact all cubes','compact r=0','compact r=1','compact r=3','compact r=4'}<=set(tally)
