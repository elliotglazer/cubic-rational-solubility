"""Exact finite checks for sign.md, over H=Q3(lambda,i)."""
from pathlib import Path
from functools import lru_cache
from itertools import product
base = Path(__file__).resolve().parents[2]
src = (base/'checks/scalar-plane.py').read_text()
exec(src.split('def makeP(')[0])
ka=lru_cache(None)(ka)
D={c:span(rows) for c,rows in make(2).items()}
it=(0,0,1,0)
zero=(0,0,0,0)
I=ka((2,0,0,0))
n=ka((1,3,0,0))
def t(r):
    a,b,c,d=rep[r]
    return ka((a,b,-c,-d))
def proj(r,ss=1,tt=1):
    k=add(r,act(r),ss)
    return add(k,t(k),tt)
def check_unit():
    tested=0
    for c,rows in D.items():
        if c[0] or not any(c[1:3]):continue
        assert n in rows
        assert len(rk(v[1:3] for v in rows))==2
        tested+=1
    assert tested==216
    print('unit rank at grade one:',tested)
def check_ratio():
    for rho in [I,neg(I)]:
        A=[u for u in cl if ka(u)==neg(rho) and unit(km(Q,u)) and ka(km(Q,u))==Z]
        pairs=[(a,b) for a,b in product(A,A) if unit(km(km(Q,a),b)) and ka(km(km(Q,a),b))==Z]
        for a,b in pairs:assert (a[0]*b[2]-a[2]*b[0])%3
        print('normalized distinct residues, rho',rho,'pairs',len(pairs))
def check_exterior():
    choices=[z for z in cl if ka(z)==Z]
    fixed={u for u in choices if u[2:]==(0,0)}
    survivors=[]
    for x,y,v in product(fixed,choices,choices):
        if not unit(km(x,Q)) or not unit(km(y,v)):continue
        if not unit(km(x,y)) or not unit(km(x,v)) or not unit(km(Q,y)) or not unit(km(Q,v)):continue
        rho=ka(km(x,Q))
        if rho not in [I,neg(I)] or ka(km(y,v))!=rho:continue
        if any(ka(km(a,b))!=neg(rho) for a in [x,Q] for b in [y,v]):continue
        if ku(kt(y,pw(v,23))) not in fixed:continue
        survivors.append((x,y,v))
    assert len(survivors)==2
    print('outer residue lifts',survivors)
def square_rows():
    labs=[kn(Q,-1),kn(it,-1),zero,Q,it]
    raw={c:set() for c in D if proj(c)==c}
    def insert(h):
        if None in h:return
        x,y,o,u,v=h
        c=neg(add(S4(x,y,u,v),o))
        if c not in raw:return
        d=add(x,y,-1);l=add(u,v,-1)
        E=add(d,l);F=add(d,l,-1)
        U=neg(add(add(u,v),c));V=neg(add(add(x,y),c))
        raw[c].add(E+F+U+V)
    for s in cl:
        if all(unit(km(s,a)) for a in labs):
            insert([ka(km(s,a)) for a in labs])
        for _ in range(3):
            s=by(s)
            for a in labs:
                insert([ka(km(kp(s,a),d)) for d in labs])
            insert([add(ka(km(Q,kt(s,a))),ka(s),-1) for a in labs])
    return {c:rk(v) for c,v in raw.items()}
def check_square():
    square=square_rows()
    for ss in [-1,1]:
        tests=[I] if ss==-1 else [Z]+[(1,0,0,j,0,0) for j in range(3)]
        for c in tests:
            B=square[c]
            # For valuation one the remaining two directions have
            # independent first-grade e readings from the norm in sign.md §4.
            if c[0]==1:
                assert len(B)==10 and not rk(y[1:3] for y in B)
            else: assert len(B)==12
            scalar=span(rk(proj(r,ss,-1) for r in D[c]))
            signed=rk(proj(y[:6])+proj(y[6:12],ss,-1)+proj(y[12:18],ss,-1)+proj(y[18:24],ss,-1) for y in B)
            print('square signs',ss,-1,'coefficient',c,'scalar',len(rk(scalar)),'packet',len(signed))
            assert len(rk(scalar))==1
            assert len(signed)==(3 if ss==-1 else 4)
            sigma=add(I,c,-1)
            for row in signed:
                assert row[:6] in span([sigma])
                for j in [6,12,18]: assert row[j:j+6] in scalar
if __name__=='__main__':
    check_unit()
    check_ratio()
    check_exterior()
    check_square()
