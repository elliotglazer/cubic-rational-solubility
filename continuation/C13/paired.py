"""Check quartic.md §10 using the exact residue operations of the project."""
from pathlib import Path
q=Path(__file__).resolve().parents[2] / 'checks/scalar-plane.py'
exec(compile(q.read_text().split('make_K_zero=make(1)[Z]')[0],str(q),'exec'))

for dim in (1,2):
    D=make(dim)
    for depth in (3,6,9):
        for i in range(3):
            y=kn(by(by(by(Q))),4**i)
            z=y
            for _ in range(depth-3): z=by(z)
            assert ka(z)==ka(y)
            x=kp(Q,z)
            correction=add(neg(ka(y)),neg(S4(ka(Q),ka(x),ka(km(y,Q)),ka(km(y,x)))))
            P=makeP(x,y,dim,D)
            counts=[0,0]
            for c,B in P.items():
                if c[0]: continue
                A=D[add(c,correction)]
                T=[transf(t) for t in B]
                counts[0]+=1
                assert all(t[0]==t[6]==t[12]==0 for t in T)
                if len(T)<3*(dim+1): continue
                counts[1]+=1
                assert len(T)==3*(dim+1)
                U=rk([t[6:] for t in T])
                assert len(U)==2*(dim+1)
                assert len(rk(U+[a+Z for a in A]+[Z+a for a in A]))==len(U)
            print('degree',dim,'gap depths',3,depth,'unit class',i,'tested and saturated',counts)
            assert counts[0]==counts[1]
