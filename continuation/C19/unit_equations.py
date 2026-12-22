"""Check a complete intersection for the complement of the 27 lines.

Uses only the abstract incidence configuration, no rank approximations.
"""
from eckardt_sets import triples
from strict_check import I, inter

order = (0, 1, 5, 13, 16, 2, 15, 4, 14, 19, 17, 38, 7, 36, 10, 9,
         3, 27, 23, 12, 32, 33)
grid_a = (0, 13, 23)
grid_b = (1, 5, 9)
pencils = [frozenset(j for j, tr in enumerate(triples) if i in tr) for i in I]
assert len(order) == len(set(order)) == 22
assert len(triples) == 45
assert all(len(c) == 5 for c in pencils)
assert all(x in order for x in grid_a + grid_b)
assert inter[0][4] == 0
assert set(order[:2]) <= pencils[0]
assert set(order[2:4]) <= pencils[4]


def row(i):
    return [int(j in triples[i]) for j in I]


def make_equations():
    eqs = []
    for n, t in enumerate(order[4:], 4):
        line, earlier = next((j, sorted(set(order[:n]) & pencils[j]))
                             for j in triples[t]
                             if len(set(order[:n]) & pencils[j]) >= 2)
        eqs.append((line, earlier[0], earlier[1], t))
    return tuple(eqs)


def minor():
    left = [sum(row(t)[j] for t in grid_a) for j in I]
    right = [sum(row(t)[j] for t in grid_b) for j in I]
    assert left == right and sum(left) == 9 and max(left) == 1
    basis = []
    for t in order:
        v = row(t)
        for i, b in basis:
            v = [a - v[i] * d for a, d in zip(v, b)]
        if t == 23:
            assert not any(v)
            continue
        i = next(j for j in I if abs(v[j]) == 1)
        if v[i] < 0:
            v = [-x for x in v]
        basis.append((i, v))
    assert len(basis) == 21
    return tuple(i for i, _ in basis)


if __name__ == '__main__':
    print('planes', {i: triples[i] for i in order})
    print('pivot columns of a unimodular minor', minor())
    equations = make_equations()
    assert len(equations) == 18
    print('pencil line and three planes', equations)



def transitive_certificate():
    from strict_check import P, all_subgroups
    omitted = {1, 5, 9, 34, 35, 36, 39, 43, 44}
    retained = set(range(45)) - omitted
    assert all(len(omitted & pen) == 1 for pen in pencils)
    actions = {g: tuple(triples.index(tuple(sorted(g[i] for i in tr)))
                        for tr in triples) for g in P}
    counter = []
    for G in all_subgroups(P):
        if len({g[0] for g in G}) < 27:
            continue
        counter.append(len(G))
        assert all({actions[g][i] for i in omitted} == omitted for g in G)
    assert sorted(counter) == [27, 27, 27, 81]
    assert sorted(retained & pencils[0]) == [0, 2, 3, 4]
    seed = {0, 2, 6, 20}
    assert inter[0][10] == 0
    assert {0, 2} <= pencils[0] and {6, 20} <= pencils[10]
    sizes = [4]
    while seed != retained:
        after = seed.copy()
        for pen in pencils:
            if len(seed & pen) >= 2:
                after.update(pen & retained)
        assert len(after) > len(seed)
        seed = after
        sizes.append(len(seed))
    grid = (0, 33, 40, 2, 6, 10)
    assert set(grid) <= retained
    assert all(sum(row(t)[j] for t in grid[:3]) ==
               sum(row(t)[j] for t in grid[3:]) for j in I)
    basis = []
    for t in sorted(retained):
        v = row(t)
        for i, b in basis:
            v = [a - v[i] * d for a, d in zip(v, b)]
        i = next((j for j in I if abs(v[j]) == 1), None)
        if i is None:
            continue
        basis.append((i, [x * v[i] for x in v]))
    assert len(basis) == 21
    return sorted(counter), sizes, len(basis)


if __name__ == '__main__':
    print('transitive group orders, closure sizes, rank', transitive_certificate())
