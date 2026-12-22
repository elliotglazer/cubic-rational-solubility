"""Local necessary scalar projection tests on negative packet, alpha nonzero."""
from pathlib import Path
from functools import lru_cache
base=Path(__file__).resolve().parents[2]
src=(base/'checks/scalar-plane.py').read_text()
exec(src.split('def makeP(')[0])
ka=lru_cache(None)(ka)
D={x:span(b) for x,b in make(2).items()}
def scale(c,n):return tuple((v*n)%3 for v in c)
def vals(a,b,d,s):
    v=[ka(w) for w in [s,km(s,a),km(s,Q),km(km(s,Q),b)]]
    if None in v:return None
    u=add(neg(d),add(v[1],v[3]))
    c=neg(add(add(v[0],v[2]),add(d,add(v[1],v[3]))))
    return (u,c)
def passes(a,b,d):
    samples=[(1,0,1,0),(2,0,0,0),(0,0,1,0),L,kn(L,-1),(0,0,0,1),(0,0,0,-1)]
    for s in samples:
        ans=vals(a,b,d,s)
        if ans and ans[0] not in D[ans[1]]:return False
    return True
p=ka((1,0,3,0))
print('P',p)
for i in [1,2]:
    alpha=scale(p,i)
    poss=[r for r in cl if ka(km(Q,r))==alpha and ka(r)==Z] if False else [(0,0,3*i,3*j) for j in range(3) if ka((1,0,-3*i,-3*j))==alpha]
    print(poss)
    A=[x for x in product([0,9,18],[0,9,18],[3,6],[0,3,6]) if ka(km(Q,x))==alpha]
    good=[]
    for a,nb in product(A,A):
        b=kn(nb,-1)
        for j in range(3):
            rho=(1,0,0,j,0,0)
            d=neg(add(rho,alpha))
            if add(ka(a),d)!=rho or add(ka(b),d)!=rho:continue
            if passes(a,b,d):good.append((a,b,rho))
    print('initial passes',len(good),good[:2])
