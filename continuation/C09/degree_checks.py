"""Finite ring and dimension checks for degrees.tex. No global proof is inferred."""
from itertools import product

# Uniformizer pi with pi^3=3 mod pi^5. Coefficients lie in Z or Z[i].
# Arithmetic of bounded Gaussian integers is exact in the complex operations here.
def reduce_coefficient(z, modulus):
    return complex(int(z.real) % modulus, int(z.imag) % modulus)

def mul(a, b):
    x,y,z = a
    p,q,r = b
    return (reduce_coefficient(x*p+3*(y*r+z*q), 9),
            reduce_coefficient(x*q+y*p+3*z*r, 9),
            reduce_coefficient(x*r+y*q+z*p, 3))

def plus_one(a):
    return (reduce_coefficient(a[0]+1,9),a[1],a[2])

def coeff(modulus, f):
    return [complex(a,b) for a in range(modulus)
            for b in range(modulus if f == 2 else 1)]

def check_field(f):
    q = 3**f
    z9,z3 = coeff(9,f), coeff(3,f)
    units = [a for a in product(z9,z9,z3) if a[0].real%3 or a[0].imag%3]
    cubes = {mul(a,mul(a,a)) for a in units}
    assert len(units) == (q-1)*q**4
    assert len(cubes) == (q-1)*q
    genuine = {a for a in units if mul(a,plus_one(a)) in cubes}
    # The small roots Y(Y+1)=(pi*z)^3 give 1+Y=1+3*z^3 mod pi^5.
    # Inverses belong to these same cosets, including the pole chart.
    genuine.update((reduce_coefficient(1+3*t*t*t,9),0,0) for t in z3)
    covered = set()
    for a in genuine:
        if a not in covered:
            covered.update(mul(a,c) for c in cubes)
    size = len(covered)//len(cubes)
    assert size == 3**(f+1)
    assert (1,0,0) in covered
    # Check that the obtained cosets, not merely their span, are multiplicatively closed.
    for a in genuine:
        assert all(mul(a,b) in covered for b in genuine)
    print(f"Residue degree {f}. Tested {len(units)} units modulo pi^5, "
          f"{len(cubes)} cubes, {size} first classes, dimension {f+1}.")

for f in (1,2):
    check_field(f)

# Local tuples (degree, k1, kF, l) from the wild table.
rows = dict(Q=(1,1,3,0), C2=(2,2,4,0), C=(3,2,4,0),
            Cpi=(3,3,5,0), W=(6,3,7,0), P0=(6,4,8,1), P=(12,7,14,1))
profiles = [
    (('Q','Q','W','P0'),0,0),
    (('C2','W','P0'),1,0),
    (('C2','Cpi','C','P0'),0,2),
]
count = 0
for j in range(201):
    m=7+6*j
    assert m%6 == 1
    for names, r, excess in profiles:
        d,k1,kf,l = [sum(col) for col in zip(*(rows[n] for n in names+('P',)*j))]
        h=1+m+l
        assert d == 2*m
        assert (k1-h, kf-2*h) == (excess,3-2*r)
        assert 8*j+j < d
        assert 2*(5*j+(j+1)//2) < d
        assert 2*3*j < d
        count+=1
print(f"Checked {count} quadratic-tower degree, signature, capacity and index calculations.")
for residue in range(1,6):
    if residue%3 == 0:
        continue
    for b in range(80):
        for offset in range(-8,9):
            p,q=max(0,b-offset),max(0,offset-b)
            assert q-p+b==offset
            pad = (1-residue-27*(p+q))%2
            assert (residue+27*(p+q+pad))%6 in (1,5)
print("Checked bounded inert costs and odd padding for 5,440 combinations.")
