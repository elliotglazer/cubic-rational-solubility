"""Eigensheaf positivity for the rank-six cubic Kummer cover."""
from itertools import product, combinations
from collections import Counter
from strict_check import I, L, inter, r_basis, rowmul, rref
from eckardt_sets import enumerate_sets, triples
from eckardt_circuit import orbit_classes


def eigencalc(S, coeff):
    # D = sum a_i L_i on blowup. L_ch = D/3. Remove a negative curve from
    # D exactly once to form P = (D - N)/3.
    incidence = [tuple(i for i in triples[j]) for j in S]
    assert all(sum(coeff[i] for i in inc)%3 == 0 for inc in incidence)
    local = [sum(coeff[i] for i in inc) for inc in incidence]
    old = [sum(c*d for c,d in zip(coeff,row)) for row in inter]
    for t,c in zip(incidence,local):
        for i in t:
            old[i] -= c
    assert all(x%3 == 0 for x in old)
    neg = [i for i in I if old[i] < 0]
    assert all(old[i] == -3 and coeff[i] == 2 for i in neg)
    rem = [v-int(i in neg) for i,v in enumerate(coeff)]
    vals = [sum(c*d for c,d in zip(rem,row)) for row in inter]
    for t in incidence:
        c = sum(rem[j] for j in t)
        for i in t:
            vals[i] -= c
    assert min(vals) >= 0
    square = sum(v*c for v,c in zip(vals,rem))
    return square,neg,vals


def main():
    sets,_ = enumerate_sets()
    codes = [rowmul(c,tuple(r_basis.values())) for c in product(range(3),repeat=6) if any(c)]
    for S,orb in orbit_classes(sets):
        if len(S) == 18:
            S = frozenset(i for i,t in enumerate(triples)
                          if any(len(set(L[j][k] for j in t))==1 for k in (0,1)))
        branch_rank = len(rref([tuple(x%3 for x in v) for v in inter]
                               + [tuple(int(i in triples[t]) for i in I) for t in S]))
        stats = Counter()
        for coeff in codes:
            v,neg,vals = eigencalc(S,coeff)
            stats[(v,len(neg))] += 1
            if v == 0:
                assert len(S) == 18
                if len(neg) == 6:
                    sets = [tuple(i for i,z in enumerate(coeff) if z == j) for j in (1,2)]
                    assert all(len(group)==6 for group in sets)
                    assert all(inter[i][j]==0 for group in sets for i,j in combinations(group,2))
                    assert all(sum(inter[i][j] for j in sets[1])==5 for i in sets[0])
                    assert all(sum(coeff[i] for i in triples[j])<=3 for j in S)
                else:
                    assert len(neg) == 9
                    assert sorted(coeff[::9]) == [0,1,2]
                    assert all(coeff[i] == coeff[9*(i//9)] for i in I)
        print("case",len(S),len(orb),"rank",branch_rank,"min 9P²",min(stats)[0],
              "square zero",[(n,t) for (v,n),t in stats.items() if v==0])
        assert min(stats)[0] >= 0
        assert (stats[(0,6)],stats[(0,9)]) == ((72,6) if len(S) == 18 else (0,0))


if __name__ == "__main__":
    main()
