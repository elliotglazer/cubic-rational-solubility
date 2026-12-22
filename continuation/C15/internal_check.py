"""Signed unit cases at Q_3(zeta,i) in internal.md, using the source scalar arithmetic."""
from pathlib import Path
source = Path(__file__).resolve().parents[2] / "checks/scalar-plane.py"
kernel = source.read_text().split("make_K_zero=make(1)[Z]")[0]
exec(compile(kernel, str(source), "exec"))
U = (0,0,0,0,0,1)
U2 = span([U, (0,0,0,1,0,0), (0,0,0,0,1,0)])
D = {c:span(basis) for c,basis in make(2).items()}


def mull(a,b):
    return ((a[0]*b[0]-a[1]*b[1]) % 3, (a[0]*b[1]+a[1]*b[0]) % 3)


def frob(a):
    return (a[0], -a[1] % 3)


def resid_map(A):
    return {add(w, mull(add(A,(1,0),-1), frob(w))) for w in product(range(3), repeat=2)}


def over_K(a):
    return ka(conj(conj(rep[a],1),-1))


for sgn in (1,-1):
    counts = [0,0,0]
    for c,d in D.items():
        if c[0] or act(c,sgn)!=c or d==D[neg(c)]:
            continue
        v = {a for a in d if act(a,sgn)==a}
        inter = d&D[neg(c)]
        assert c[1:3]==(0,0) and not c[-1]
        assert inter==span([U,c])
        assert v & inter==span([c])
        if v==span([c]):
            counts[0]+=1
        elif d==U2:
            assert len(resid_map(c[3:5]))==9
            counts[1]+=1
        else:
            assert over_K(c)==c
            assert {a for a in v if over_K(a)==a}==span([c])
            counts[2]+=1
    assert counts==([3,3,0] if sgn==1 else [1,0,1])
    print("involution",sgn,"torsion / trace / conjugation",counts)

count = 0
for c,d in D.items():
    if any(c[:3]) or d==D[neg(c)]:
        continue
    if any(c[3:5]):
        assert d & D[neg(c)]==span([c,U])
    else:
        assert c in (U,neg(U))
        assert {a for a in d & D[neg(c)] if over_K(a)==a}==span([U])
    count += 1
print("depth at least two with distinct spaces",count)

for degree in (1,2):
    spaces = {c:span(basis) for c,basis in make(degree).items()}
    unequal = 0
    for c,d in spaces.items():
        if c[0] or d==spaces[neg(c)]:
            continue
        unequal += 1
        inter = d & spaces[neg(c)]
        if c not in span([U]):
            assert inter==span([c,U])
        else:
            assert {a for a in inter if over_K(a)==a}==span([U])
    assert unequal=={1:2,2:182}[degree]
    print("residue degree", degree, "unequal unit coefficients", unequal)
