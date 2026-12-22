"""Parity certificate for the restriction of the reflection representation.
Requires the companion file weyl_parity.py in the same directory.
"""
from weyl_parity import (S,W,G,V,sgn,chars,cid,comp,conj,inv,word,power,
                          centralizer,prod,mult,invdim)
# Stabilizer of a six of pairwise skew lines.
H36=centralizer(G,word('676'))
H72={u for u in G if max(u[:6])==5}
# Stabilizer of the three A_2 factors and of their cyclic ordering.
blocks=[word('12'),word('45'),word('67')]
labels={v:i for i,g in enumerate(blocks) for v in [g,inv(g)]}
def perm(v):return tuple(labels.get(conj(v,g),-1) for g in blocks)
H40b={v for v in G if min(perm(v))>=0}
H80={v for v in H40b if perm(v) in {(0,1,2),(1,2,0),(2,0,1)}}
assert H72<H36 and H80<H40b
Hs=[H36,H72,H40b,H80]
for H,d in zip(Hs,[36,72,40,80]):
    assert len(G)==len(H)*d
    assert all(conj(S[1],v) in H for v in H)
    print('Index in W+, order, normalized by s_1:',d,len(H),True)
print('dim, V multiplicity over W+, four invariant dimensions')
for A in sorted(chars,key=lambda B:(B[0],B)):
    m=prod(A,V)+prod(A,mult(sgn,V))
    values=[invdim(A,H) for H in Hs]
    assert sum(values)%2==m
    print(A[0],m,*values)
print('All four subgroup indices and 25 parity identities verified.')
