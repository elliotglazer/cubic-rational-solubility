"""Exact finite checks for sign.md §8, independent ramified quadratic sign."""
from pathlib import Path
exec((Path(__file__).with_name('sign-check.py')).read_text().split('def check_unit')[0])
P=ka((1,0,3,0))
# If z does not reduce to one, the indicated partial edge tests already fail.
for alpha,beta in [(P,Z),(Z,P)]:
    survivors=[]
    for rho in [Z,I,neg(I)]:
        for q,r,z in product([Q,kn(Q,-1)],[Q,kn(Q,-1)],[x for x in cl if ka(x)==beta]):
            if ku(kt(z,(z[0],z[1],-z[2],-z[3])))!=ku(kt(q,r)):continue
            if not unit(km(z,Q)):continue
            req=[(km(q,Q),rho),(km(r,Q),rho),(km(q,z),add(neg(rho),beta)),
                 (km(kt(r,z),Q),neg(rho)),(km(q,kt(r,z)),add(add(neg(rho),alpha),beta,-1)),
                 (km(z,Q),add(add(neg(rho),alpha,-1),beta,-1))]
            if any(unit(x) and ka(x)!=v for x,v in req):continue
            survivors.append((rho,q,r,z))
    assert not survivors
    print('outer z distinct, movements',alpha,beta,'survivors',len(survivors))
for rho in [Z,I,neg(I)]:
    candidates=[a for a in cl if ka(a)==add(P,rho,-1) and unit(km(Q,a)) and ka(km(Q,a))==P]
    assert candidates==([(2,0,5,0)] if rho==I else [])
    print('rho',rho,'inner candidates',candidates)
a=(2,0,5,0)
labs=[a,km(Q,a),zero,Q]
raw={c:set() for c in D if P in D[c]}
def insert(h):
    if None in h:return
    x,y,u,v=h
    c=add(neg(S4(x,y,u,v)),add(P,I))
    if c not in raw:return
    d=add(x,y,-1);l=add(u,v,-1)
    E=add(d,l);F=add(d,l,-1)
    raw[c].add(E+F)
for s in cl:
    if all(unit(km(s,d)) for d in labs):
        insert([ka(km(s,d)) for d in labs])
    for _ in range(3):
        s=by(s)
        for l in labs:insert([ka(km(kp(s,l),d)) for d in labs])

assert len(raw)==99
from collections import Counter
counts=Counter()
for c,R in raw.items():
    # Columns v(e), imaginary first grade of e, f modulo the whole
    # scalar first condition, and invariant unit of e.
    fs=[[y[0],y[2],*y[6:],proj(y[:6])[3]] for y in rk(R)]
    fs += [[0,0,*z,0] for z in rk(D[c])]
    assert len(rk(fs))==len(rk(y[:-1] for y in fs))+1
    counts[c[0]]+=1
    if c==Z:
        sig=rk(proj(z[:6])+proj(z[6:],1,-1) for z in R)
        assert len(sig)==2
        assert all(x[:6] in span([I]) and x[6:] in span([P]) for x in sig)
        print('zero coefficient signed projection',sig)
print('strict rank increases by valuation',dict(counts))
