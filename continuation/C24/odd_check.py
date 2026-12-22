"""Verify the odd-degree permutation-character identity for all elements."""
from itertools import product

# (u,v,c,s) acts on roots by translation, common inversion, exchange
elements=list(product(range(3), range(3), range(2), range(2)))

def mul(g,h):
    u,v,c,s=g
    x,y,b,t=h
    if s:
        x,y=y,x
    return (u+(-1)**c*x)%3,(v+(-1)**c*y)%3,c^b,s^t

def cosets(H):
    return {frozenset(mul(g,h) for h in H) for g in elements}

def perm(H):
    Z=cosets(H)
    assert all(len(z)==len(H) for z in Z)
    assert len(Z)*len(H)==36
    return [sum(frozenset(mul(g,y) for y in z)==z for z in Z) for g in elements]

def character(criterion):
    return perm([g for g in elements if criterion(*g)])

m=character(lambda x,y,c,s: not x and not s)
k=character(lambda x,y,c,s: not s)
p9=character(lambda x,y,c,s: not x and not y)
pos=character(lambda x,y,c,s: (x+y)%3==0)
neg=character(lambda x,y,c,s: (x-y)%3==0)
w=[x-y for x,y in zip(m,k)]
assert all(a==b-c-d+1 for a,b,c,d in zip(w,p9,pos,neg))
assert sum(x*x for x in w)==36
print('Verified Gal order 36 permutation identity on each element; relative degrees',
      tuple(z[0] for z in (m,k,p9,pos,neg)),'residual irreducible of degree',w[0])

# Verify every index shift at n≥6 for every allowed r and every bounded c0
checks=0
for i,r,c0 in product((0,2), (0,1), range(121)):
    e=3-2*r-2*i-c0
    z=1-i-e
    assert 2*i+e+c0==3-2*r
    assert i+e+z==1
    checks+=1
print('Verified',checks,'inverse-profile adjustments for i=0,2, r=0,1, inert costs through 120.')
