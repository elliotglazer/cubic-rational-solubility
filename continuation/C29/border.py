"""Check the C=0 conclusions for the unramified nonzero first character.
Use the exact arithmetic and residue lists of checks/scalar-plane.py.
"""
from pathlib import Path
src=(Path(__file__).resolve().parents[2]/'repo'/'projects'/
     'cubic-rational-solubility'/'checks'/'scalar-plane.py')
exec(src.read_text().split('make_K_zero=make(1)[Z]')[0])
U=ka((1,3,0,0))
for dim in (1,2):
    D=make(dim)
    assert U in span(D[Z])
    for near in (True, False):
        for j in range(1 if near else 3):
            if near:
                x,y=bp(0,0)
                assert rq(x,y)==(U,neg(U))
                R=makeP(x,y,dim,D)[Z]
            else:
                y=kn(by(by(by(Q))),4**j)
                x=kp(Q,y)
                R=[transf(t) for t in makeP(x,y,dim,D)[ka(y)]]
            assert len(rk(R))==3*(dim+1)
            planes=[t[6:] for t in R]
            pure=[Z+u+Z for u in D[Z]]+[Z+Z+u for u in D[Z]]
            assert len(rk(R+pure+[U+Z+Z]))==len(R)
            assert len(rk(planes))==2*(dim+1)
            mid=rk([t[:6] for t in R])
            assert len(mid)==dim+1
            if near:assert span(mid)==span(D[Z])
            print(dim,'close' if near else 'distant',j,'plane rank',len(rk(planes)),
                  'pure middle rank',len(mid),'contains U')
D=make(1)
bad=[c for c,rows in D.items() if U in span(rows) and span(rows)!=span(D[neg(c)])]
assert set(bad)=={U,neg(U)}
assert span(D[U])&span(D[neg(U)])==span([U])
print('Unequal planes over K containing U occur exactly at ±U')
