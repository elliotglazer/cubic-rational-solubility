"""Project line columns by 1-z for scalar tritangent rotations.

The six rational Picard coordinates and basis certification in twenty.py
are independent of the geometric Eckardt incidences. All lower rank bounds
here are modulo 101 and thus valid over Q. Upper bounds are actual integral
relations on the z-triples, verified as zero vectors.
"""

from itertools import combinations
from collections import Counter

from strict_check import P, I, compose
from twenty import bases, triples, inter


def rank(rows,p=101):
    basis = {}
    for row in rows:
        for pivot,b in basis.items():
            row = [(a-row[pivot]*c)%p for a,c in zip(row,b)]
        pivot = next((i for i,x in enumerate(row) if x%p),None)
        if pivot is not None:
            inv = pow(row[pivot],-1,p)
            basis[pivot] = [(x*inv)%p for x in row]
    return len(basis)


def main():
    _,A,W = next(bases())
    assert len(A)==20
    for j in A:
        for i in I:
            assert sum(n*inter[k][i] for k,n in W[j].items())==0
        assert all(W[j].get(k,0)==int(j==k) for k in A)
    rotations = []
    for z in P:
        if z==I or compose(z,compose(z,z))!=I:
            continue
        T=[set(t) for t in triples if z[t[0]] in t and z[t[1]] in t
                                    and z[t[2]] in t]
        if not all(z[i]!=i for i in I) or len(T)!=9:
            continue
        assert set.union(*T)==set(I)
        V = [[W[j].get(i,0)-W[j].get(z[i],0) for j in A] for i in I]
        assert rank(V)==12
        for t in T:
            assert all(sum(V[i][j] for i in t)==0 for j in range(20))
        counts=Counter()
        for a,b in combinations(triples,2):
            S=set(a)|set(b)
            k=sum(t<=S for t in T)
            d=rank([V[i] for i in S])
            assert d==len(S)-k
            counts[len(S),k]+=1
        rotations.append(z)
        print('rotation',z,'pair counts',sorted(counts.items()))
    print('all scalar-type elements in the fixed 3-Sylow',len(rotations))
    assert len(rotations)>0


if __name__=='__main__':
    main()
