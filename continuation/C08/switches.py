"""Tests for the F3 row arguments of donor6.md section 5. No arithmetic sampling."""
from itertools import product
def rank3(mat):
    rows=[list(row) for row in mat]
    rank=0
    for j in range(len(rows[0])):
        pivot=next((r for r in range(rank,len(rows)) if rows[r][j]%3),None)
        if pivot is None: continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank]
        rows[rank]=[(x*rows[rank][j])%3 for x in rows[rank]]
        for i in range(rank+1,len(rows)):
            rows[i]=[(x-rows[i][j]*y)%3 for x,y in zip(rows[i],rows[rank])]
        rank+=1
    return rank
def check(blocks,m):
    ntests=0
    for hits in product(range(m+1),repeat=blocks): # zero means a surviving row
        survivors=hits.count(0)
        if survivors>1: continue
        d=blocks*(m+1)
        def basis(i,j):
            return [int(k==i*(m+1)+j) for k in range(d)]
        A=[]
        for i in range(blocks):
            for j in range(1,m+1):
                A.append([y-x for x,y in zip(basis(i,0),basis(i,j))])
            if hits[i]: A.append(basis(i,hits[i]))
        assert rank3(A)==d-survivors
        for signs in product((1,2), repeat=blocks):
            # e and first D-test. Only anchor inertia satisfying one relation is possible.
            R=[sum(signs[i]*basis(i,0)[k] for i in range(blocks)) for k in range(d)]
            assert rank3(A+[R])==d
        # Every hit-cut inertia agrees up to normalization.
        C=[[int(k==0)-int(k==i) for k in range(blocks)] for i in range(1,blocks)]
        # For an empty retained set the distinguished hit cut is transverse.
        pivot=hits.index(0) if survivors else 0
        C.append([int(k==pivot) for k in range(blocks)])
        assert rank3(C)==blocks
        ntests+=1
    return ntests
if __name__=='__main__':
    print("verified selector patterns",sum(check(n,m) for n in range(1,5) for m in range(1,4)))
