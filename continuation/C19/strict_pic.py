"""Compute the image of the strict classes in the Picard obstruction group."""
from fractions import Fraction
from strict_check import (I,P,L,inter,compose,matrices_for,r_basis,
                          strict_data,all_subgroups,group_type,rref,
                          rowmul,transpose,kernel,Counter)


def line_orbits(G):
    left = set(I)
    while left:
        i = min(left)
        orbit = {g[i] for g in G}
        left -= orbit
        yield sorted(orbit)


def independent_rows(rows):
    basis = {}
    out = []
    for line in rows:
        v = [Fraction(a) for a in line]
        for j in sorted(basis):
            if v[j]:
                v = [a-v[j]*b for a,b in zip(v,basis[j])]
        k = next((i for i,a in enumerate(v) if a), None)
        if k is not None:
            basis[k] = [a/v[k] for a in v]
            out.append(line)
    return out


def reduced_pic_invariants(G):
    sums = [tuple(sum(inter[i][j] for i in orbit) for j in I)
            for orbit in line_orbits(G)]
    rows = independent_rows(sums)
    while True:
        red = [tuple(a % 3 for a in row) for row in rows]
        ker = kernel(transpose(red), len(rows))
        if not ker:
            return rref(red)
        vec = ker[0]
        total = [sum(x*y for x,y in zip(col,vec)) for col in zip(*rows)]
        assert not any(t % 3 for t in total)
        i = next(j for j,x in enumerate(vec) if x)
        rows[i] = tuple(t // 3 for t in total)


def pic_obstruction(G, z, words):
    # Represent the strict cocycle inside the permutation module.
    coc = {g: rowmul(rowmul(z, transpose(words[g])), tuple(r_basis.values()))
           for g in G}
    w = [None]*27
    for orbit in line_orbits(G):
        i = orbit[0]
        for g in G:
            # v_g(g i) = w(i) - w(g i), normalize w(i)=0.
            val = -coc[g][g[i]] % 3
            assert w[g[i]] in (None, val)
            w[g[i]] = val
    assert all((w[i] - w[g[i]] - coc[g][g[i]]) % 3 == 0
               for g in G for i in I)
    pic = rowmul(w, inter)
    assert all(pic[g[i]] == pic[i] for g in G for i in I)
    return pic, w


def main():
    mat = matrices_for(r_basis)
    results = Counter()
    for G, gens in all_subgroups(P).items():
        reps, words = strict_data(G, gens, mat)
        if not reps:
            continue
        basis = reduced_pic_invariants(G)
        n = len(basis)
        for z in reps:
            pic, w = pic_obstruction(G, z, words)
            dim = len(rref(list(basis.values())+[pic])) - n
            orbit_type = tuple(sorted(len(orb) for orb in line_orbits(G)))
            results[(group_type(G), orbit_type, n, dim)] += 1
    print("((order,exponent,commutativity),orbit lengths,Pic rank,obstruction rank): count")
    for key, count in sorted(results.items()):
        print(key, count)


if __name__ == "__main__":
    main()
