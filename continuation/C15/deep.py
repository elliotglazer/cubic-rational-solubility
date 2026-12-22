"""Small exact checks using the arithmetic of checks/scalar-plane.py."""
from pathlib import Path
source = Path(__file__).resolve().parents[2] / "checks/scalar-plane.py"
kernel = source.read_text().split("make_K_zero=make(1)[Z]")[0]
exec(compile(kernel, str(source), "exec"))
U = (0,0,0,0,0,1)
D = {c:span(basis) for c,basis in make(2).items()}
print('unit classes not containing U',sum(1 for c in D if c[0]==0 and U not in D[c]))
for j in range(3):
    h=(0,1,0,1,0,j)
    for s in [1,-1]:
        c=(0,0,s%3,2*s%3,0,0)
        I=D[add(c,h)] & D[add(c,h,-1)]
        print('h[5],s,I basis, fixed conjugation sign',j,s,rk(I),[a for a in (1,-1) if act(c,a)==c])
        assert D[c]==span([h,U,c]) and D[c]==D[neg(c)]
        assert U in I and h not in I
        assert (span([h,U]) & I)==span([U])
for j in range(3):
    h=(0,1,0,1,0,j)
    print("C=0",j,rk(D[h]&D[neg(h)]),rk(D[Z]&D[h]&D[neg(h)]))
for j in range(3):
    h=(0,1,0,1,0,j)
    assert D[h]&D[neg(h)] == span([h,U])

# C=1+3i. Cube coordinates of additive characters are negated by s.
c=(0,0,0,0,1,0)
assert act(c,1)==c and D[c]==D[neg(c)]
assert {a for a in D[c] if act(a,1)==neg(a)}==span([U])
print('K(i), C=1+3i, D basis', rk(D[c]))
D1={c:span(basis) for c,basis in make(1).items()}
a=ka((-5,5,0,0))  # zeta=(lambda-1)/2 modulo 9.
assert D1[a]==D1[neg(a)]==D1[Z]==span([a,U])
print('K, C=zeta, D basis', rk(D1[a]))
