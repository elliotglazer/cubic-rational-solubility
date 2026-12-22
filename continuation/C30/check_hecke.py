"""Finite coordinates in hecke.md section 3.  No arithmetic assumptions tested."""
from itertools import product, permutations

V=list(product(range(3),repeat=3))
A=[x for x in V if not sum(x)%3]
R=(1,1,0)
zero=(0,0,0)
def dot(x,y):
    return sum(i*j for i,j in zip(x,y))%3
def norm(x):
    return dot(x,x)
def neg(x):
    return tuple(-a%3 for a in x)
def orbit(t):
    d,h,j=t
    return ((d,h),(h-d,j),(h+d,j))
def char(t,x):
    return tuple(dot(a,x) for a in t)
def ker(t,i):
    return frozenset(x for x in V if not any(c%3 for c in orbit(char(t,x))[i]))
def line(a):
    return frozenset((a,neg(a),zero))
def images(a):
    return {x for x in A if not dot(a,x)}
assert {x for x in V if x[0]==x[1] and norm(x)==2 and sum(x)%3} == {R,neg(R)}
for i in range(3):
    assert len({(x[i],x[(i+1)%3]) for x in A})==9
coordinates={line(t) for t in ((1,0,0),(0,1,0),(0,0,1))}
faithful=grid=stabilizers=rotations=0
for t in product(V,repeat=3):
    if not all(t) or any(a==zero for a in t):
        continue
    if len({char(t,x) for x in V})!=27:
        continue
    faithful+=1
    if not all(len({tuple(a%3 for a in orbit(char(t,x))[i]) for x in A})==9 for i in range(3)):
        continue
    grid+=1
    d,h,j=t
    assert images(j) in (images(d),images(h))
    if {ker(t,i) for i in range(3)}!=coordinates:
        continue
    stabilizers+=1
    if not dot(d,R) or dot(h,R) or dot(j,R):
        continue
    rotations+=1
    assert images(j)==images(d)
    assert line(j)==line((0,0,1))
    assert line(d)==line(R)
    assert line(h)==line((1,2,0))
print("faithful",faithful,"all orbits 9",grid,"same stabilizers",stabilizers,"specified R",rotations)
assert rotations
