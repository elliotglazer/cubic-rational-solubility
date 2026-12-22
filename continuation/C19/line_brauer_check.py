"""All line-residue zero classes and their Brauer images on each Sylow subgroup."""
from strict_pic import (I, P, inter, all_subgroups, r_basis, transpose, kernel,
                        rowmul, rref, reduced_pic_invariants, line_orbits,
                        group_type, Counter)
from strict_check import sub


def invariant_quotient(gens, subspace, module):
    # Vectors x in span(module) with g x - x in span(subspace) for every g in gens.
    annihilator = kernel(subspace, 27)
    constraints = []
    for g in gens:
        # The dual action evaluates a row against g v - v.
        for row in annihilator:
            dg = sub(tuple(row[i] for i in g), row)
            constraints.append(rowmul(dg, transpose(module)))
    return [rowmul(c, module) for c in kernel(constraints, len(module))]


def main():
    pic = list(rref(tuple(x % 3 for x in row) for row in inter).values())
    perm = [tuple(int(i == j) for j in I) for i in I]
    affine = list(r_basis.values())
    assert (len(pic),len(affine)) == (7,6)
    results = Counter()
    for G, gens in all_subgroups(P).items():
        inv_pic_int = list(reduced_pic_invariants(G).values())
        inv_pic = invariant_quotient(gens, [], pic)
        line_kernel = invariant_quotient(gens, affine, perm)
        image = [rowmul(v, inter) for v in line_kernel]
        r = len(inv_pic_int)
        dim_br = len(inv_pic)-r
        dim_image = len(rref(image+inv_pic_int))-r
        dim_kernel = (len(line_kernel)-len(affine)-len(list(line_orbits(G)))
                      +len(invariant_quotient(gens,[],affine)))
        assert 0 <= dim_image <= min(dim_br, dim_kernel)
        results[(group_type(G), r, dim_kernel, dim_br, dim_image)] += 1
    print("((order,exponent,commutativity),Pic rank,kernel dim,Br dim,image dim): count")
    for key, count in sorted(results.items()):
        print(key, count)


if __name__ == "__main__":
    main()
