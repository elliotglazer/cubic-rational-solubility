"""Independent mod-3 interpolation and stabilizer checks for residues.md.
Run from this directory with python3 check_residues.py.
"""
from check_affine import H, affine, dot, exceptional, lines, mod, pairs, points
from itertools import combinations_with_replacement, product


def rank_mod3(rows):
    pivots = {}
    for row in rows:
        row = [x % 3 for x in row]
        for j, c in enumerate(row):
            if not c:
                continue
            if j in pivots:
                row[:] = [(x-c*y) % 3 for x,y in zip(row,pivots[j])]
            else:
                pivots[j] = [x*c % 3 for x in row]
                break
    return len(pivots)


def quadratics(x):
    return [a*b % 3 for a,b in combinations_with_replacement((1,)+tuple(x),2)]


def coords(v):
    # Remove the common e_1 value, then e_6 follows from degree one.
    return mod((v[0],) + tuple(x-v[1] for x in v[2:6]))


def fixed(v):
    return v[1] == v[2] == v[3]


def fixedcoords(v):
    assert fixed(v)
    x, _, _, b, c = coords(v)
    return x,b,c


def obstruction(x,b,c):
    return (x*x+x+b+c-(b-c)**2) % 3


def rotate(v):
    return (v[0],v[3],v[1],v[2])+v[4:]


def reflect(v):
    root = (1,0,0,-1,-1,-1,0)
    return tuple(x+dot(v,root)*a for x,a in zip(v,root))


assert len({coords(v) for v in affine}) == 243
assert rank_mod3(quadratics(coords(v)) for v in points) == 21
print("Rank of degree ≤2 evaluation on the 27 line labels is 21 of 21.")
assert set(map(rotate,lines)) == set(lines)
assert set(map(reflect,lines)) == set(lines)
a,b = exceptional[:2]
assert reflect(a)==a and reflect(b)==b
common = {l for l in lines if dot(a,l)==dot(b,l)==1}
assert len(common)==5 and sum(reflect(l)!=l for l in common)==2
assert reflect((1,-1,-1,0,0,0,0)) == (2,-1,-1,-1,-1,-1,0)
# Rank mod 2 is also full, hence the seven vectors span over Q.
assert len({tuple(sum(c*t for c,t in zip(bits,column)) % 2 for column in
                  zip(a,b,*common)) for bits in product(range(2),repeat=7)}) == 128
print("Two skew lines and their five common transversals span Pic over Q.")
line_fixed = {fixedcoords(v) for v in points if fixed(v)}
pair_fixed = {fixedcoords(v) for v in pairs if fixed(v)}
assert len(line_fixed)==9 and len(pair_fixed)==18
assert rank_mod3(map(quadratics,line_fixed))==9
assert rank_mod3(map(quadratics,line_fixed|pair_fixed))==10
assert all(obstruction(*x)==0 for x in line_fixed)
assert all(obstruction(*x)!=0 for x in pair_fixed)
print("3-cycle fixes nine lines of rank 9 and eighteen pairs, joint rank 10.")
delta = tuple(x-y for x,y in zip(exceptional[0], exceptional[5]))
norm = mod(x+y+z for x,y,z in zip(delta,rotate(delta),rotate(rotate(delta))))
u = fixedcoords(norm)
assert u == (0,2,2)
linear = (2*(obstruction(*u)-obstruction(*[-v for v in u]))) % 3
assert linear == 1
print("Unique missing quadratic has odd part 1 on the norm direction.")
