"""Enumerate sets of Eckardt triples closed under their reflections."""
from strict_check import I,L,inter,sub,r_basis,transpose,rref,kernel
from itertools import combinations
from collections import Counter

triples = [tuple(t) for t in combinations(I,3) if all(inter[i][j] == 1 for i,j in combinations(t,2))]
assert len(triples) == 45
pair = {tuple(sorted((i,j))): k for t in triples for k in t for i,j in [[x for x in t if x!=k]]}
label = transpose(tuple(r_basis.values()))


def reflect(t):
    def image(i):
        if i in t:
            return i
        j, = [j for j in t if inter[i][j]]
        return pair[tuple(sorted((i,j)))]
    pi = [image(i) for i in I]
    assert all(pi[pi[i]] == i for i in I)
    assert all(inter[pi[i]][pi[j]] == inter[i][j] for i in I for j in I)
    return tuple(triples.index(tuple(sorted(pi[i] for i in u))) for u in triples)


actions = list(map(reflect,triples))


def enlarge(S, x):
    found = list(S)
    todo = {x}
    counts = Counter(i for j in S for i in triples[j])
    while todo:
        a = todo.pop()
        if a in found:
            continue
        for i in triples[a]:
            counts[i] += 1
            if counts[i] > 2:
                return None
        for b in found:
            todo.add(actions[a][b])
            todo.add(actions[b][a])
        found.append(a)
    return frozenset(found)


def enumerate_sets():
    seen = {frozenset()}
    queue = list(seen)
    maxsets = set()
    while queue:
        S = queue.pop()
        maximal = True
        for x in set(range(45))-S:
            new = enlarge(S,x)
            if new is None:
                continue
            maximal = False
            if new not in seen:
                seen.add(new)
                queue.append(new)
        if maximal:
            maxsets.add(S)
    return seen, maxsets


def missing(S):
    E = [[] for _ in I]
    for x in S:
        t = triples[x]
        for i in t:
            a,b = [j for j in t if j != i]
            E[i].append(sub(inter[a],inter[b]))
            assert E[i][-1][i] == 0
    return E


def defect(E, indices):
    n = sum(len(E[i]) for i in indices)
    matrix = [tuple(y[j] if a == i else y[i] if a == j else 0
                    for i,j in combinations(indices,2))
              for a in indices for y in E[a]]
    return n-len(rref(matrix))


if __name__ == "__main__":
    sets,maxsets = enumerate_sets()
    print("all",len(sets),Counter(map(len,sets)))
    print("maximal",len(maxsets),Counter(map(len,maxsets)))
    print("maximal dimensions",Counter((len(S),defect(missing(S),I)) for S in maxsets))
