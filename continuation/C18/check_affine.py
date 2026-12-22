"""Check the residual affine set of a smooth cubic surface in a marking.
Uses only the 27 lines in the blowup basis, no Weyl-group library.
"""
from collections import Counter
from itertools import combinations, product


def dot(a,b):
    return a[0]*b[0] - sum(x*y for x,y in zip(a[1:],b[1:]))


def mod(a):
    return tuple(x % 3 for x in a)


H = (3, -1,-1,-1,-1,-1,-1)
exceptional = [(0,) + tuple(int(i==j) for j in range(6)) for i in range(6)]
joining = [(1,) + tuple(-int(i in p) for i in range(6)) for p in combinations(range(6),2)]
conic = [(2,) + tuple(-int(i!=j) for j in range(6)) for i in range(6)]
lines = exceptional + joining + conic
assert all(dot(H,a)==1 and dot(a,a)==-1 for a in lines)
assert all(Counter(dot(a,b) for b in lines)=={-1:1,0:16,1:10} for a in lines)
affine = {v for v in product(range(3),repeat=7) if dot(v,H)%3==1 and dot(v,v)%3==2}
points = {mod(a) for a in lines}
assert len(points)==27 and points <= affine
assert all(sum(dot(v,l)%3==0 for l in lines)==16 for v in points)
skew = {p for p in combinations(lines,2) if dot(*p)==0}
pairs = {}
for a,b in skew:
    v = mod(-x-y-z for x,y,z in zip(H,a,b))
    assert v in affine and v not in points and v not in pairs
    Z = [l for l in lines if dot(v,l)%3==0]
    assert len(Z)==7
    assert {l for l in Z if sum(dot(l,u)==1 for u in Z)==5}=={a,b}
    assert all(dot(l,u)==int((l in (a,b))!=(u in (a,b))) for l,u in combinations(Z,2))
    pairs[v]=(a,b)
assert len(skew)==216 and set(pairs)|points==affine
print(f"{len(affine)} affine labels = {len(points)} lines + {len(pairs)} skew pairs")
print("All induced seven-line graphs are K(2,5) and recover the skew pair.")
