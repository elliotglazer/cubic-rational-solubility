"""Check independent line choices for simultaneous prescribed-prime readings."""
from strict_check import (I,P,all_subgroups,r_basis,matrices_for,
                          strict_data,group_type,Counter,rref,transpose,rowmul)


def greedy(G, gens, matrices):
    classes, words = strict_data(G, gens, matrices, cyclic=False)
    # Columns are line labels in the dual of R/3R in the row basis.
    labels = transpose(tuple(r_basis.values()))
    choices = []
    for g in sorted(G):
        if g == I:
            continue
        for i in I:
            if g[i] == i:
                functional = tuple(rowmul(rowmul(c,transpose(words[g])),
                                          tuple(r_basis.values()))[i]
                                   for c in classes)
                if any(functional):
                    choices.append((i,g,functional))
    target = len(rref([f for i,g,f in choices]))

    def select(remaining, out, vectors, functionals):
        if len(out) == target:
            return out
        for j,(i,g,f) in enumerate(remaining):
            if len(rref(functionals+[f])) == len(out):
                continue
            if len(rref(vectors+[labels[i]])) == len(out):
                continue
            found = select(remaining[j+1:],out+[(i,g)],vectors+[labels[i]],functionals+[f])
            if found is not None:
                return found
        return None

    out = select(choices, [], [], [])
    assert out is not None
    vectors = [labels[i] for i,g in out]
    assert len(out) == len(rref(vectors)) == target
    for i in I:
        if len(rref(vectors+[labels[i]])) > len(vectors):
            vectors.append(labels[i])
            out.append((i,I))
    assert len(out) == len(rref(vectors)) == 6
    return len(classes), target, out


def main():
    matrices = matrices_for(r_basis)
    stats = Counter()
    for G,gens in all_subgroups(P).items():
        n,r,_ = greedy(G,gens,matrices)
        stats[(group_type(G),n,r)] += 1
    print("((order,exponent,commutativity),H1 dimension,required nonidentity choices): count")
    for key, count in sorted(stats.items()):
        print(key,count)


if __name__ == "__main__":
    main()
