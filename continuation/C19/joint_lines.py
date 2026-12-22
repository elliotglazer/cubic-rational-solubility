"""Check line bases serving both the finite readings and Eckardt row constraints."""
from itertools import combinations
from random import Random
from collections import Counter
from strict_check import (I,P,all_subgroups,r_basis,matrices_for,
                          strict_data,group_type,Counter,rref,transpose,rowmul)
from eckardt_sets import (triples,enumerate_sets,missing,label,defect)


def stabilizes(G, S):
    return all(triples.index(tuple(sorted(g[i] for i in triples[x]))) in S
               for g in G for x in S)


def readings(G, gens, matrices):
    classes, words = strict_data(G,gens,matrices,False)
    data = {}
    for i in I:
        stab = [g for g in G if g != I and g[i] == i]
        assert len(stab) in (0,2)
        if not stab:
            continue
        g = min(stab)
        val = tuple(rowmul(rowmul(c,transpose(words[g])),tuple(r_basis.values()))[i]
                    for c in classes)
        if any(val):
            data[i] = val
    return data


def choices(matrix,n):
    required = len(rref(matrix.values()))
    rng = Random(12200+n)
    # Fixed deterministic list of candidates.
    seen = set()
    for _ in range(25000):
        chosen = tuple(sorted(rng.sample(I,n)))
        if chosen in seen:
            continue
        seen.add(chosen)
        if len(rref(matrix[i] for i in chosen if i in matrix)) != required:
            continue
        if len(rref(label[i] for i in chosen)) != 6:
            continue
        if n == 7 and any(len(rref(label[j] for j in chosen if j != i)) != 6 for i in chosen):
            continue
        yield chosen


def main():
    stats = Counter()
    allsets,_ = enumerate_sets()
    matrices = matrices_for(r_basis)
    for G,gens in all_subgroups(P).items():
        possible = {s for s in allsets if stabilizes(gens,s)}
        matrix = readings(G,gens,matrices)
        for n in (6,7):
            todo = {s:missing(s) for s in possible if (n == 7) == (len(s) in (9,18))}
            initial = len(todo)
            count = 0
            for selected in choices(matrix,n):
                count += 1
                for s in list(todo):
                    if defect(todo[s],selected) == {9:1,18:3}.get(len(s),0):
                        stats[(n,len(s))] += 1
                        del todo[s]
                if not todo:
                    break
            if todo:
                print("unresolved",group_type(G),len(rref(matrix.values())),n,initial,count,
                      [sorted(s) for s in todo][:3],flush=True)
    print("handled",sum(stats.values()),sorted(stats.items()))


if __name__ == "__main__":
    main()
