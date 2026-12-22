"""Six labels suffice, with signed invariance forced even in the two exceptional cases."""
from collections import Counter
from strict_check import (I, P, L, generators, all_subgroups, r_basis,
                          matrices_for, rref, add, sub, act)
from eckardt_sets import (enumerate_sets, missing, defect, triples, label)
from joint_lines import choices, readings, stabilizes


def extra_ok(rows, selected):
    # If y is a nonzero missing row at ANY line, at least two of the six
    # selected labels have nonzero evaluation against y.
    return all(sum(y[i] != 0 for i in selected) >= 2 for y in rows)


def all_missing(E):
    rows = set(y for row in E for y in row)
    rows.update(add(*row) for row in E if len(row) == 2)
    rows.update(sub(*row) for row in E if len(row) == 2)
    return rows


def centres(sets):
    # In the Fermat labelling, rotating one coordinate generates one of the
    # four nine-element subconfigurations in the eighteen-point set.
    T = [s for s in sets if len(s) == 9]
    F = [s for s in sets if len(s) == 18]
    assert all(sum(t <= f for t in T) == 4 for f in F)
    nine_sets = []
    forms = []
    from strict_check import inter
    for i in range(4):
        g = act(tuple(range(4)),tuple(int(j == i) for j in range(4)))
        t = frozenset(triples.index(tuple(sorted((j,g[j],g[g[j]])))) for j in I)
        assert t in T and len({j for a in t for j in triples[a]}) == 27
        nine_sets.append(t)
        forms.append(tuple((inter[g[j]][k]-inter[g[g[j]]][k]) % 3 for j in I for k in I))
    assert len(set(nine_sets)) == 4
    assert frozenset().union(*nine_sets) in F
    assert len(rref(forms)) == 3
    assert all(len(rref(forms[:i]+forms[i+1:])) == 3 for i in range(4))


def main():
    stats = Counter()
    sets,_ = enumerate_sets()
    centres(sets)
    matrices = matrices_for(r_basis)
    for G,gens in all_subgroups(P).items():
        data = readings(G,gens,matrices)
        todo = {s:missing(s) for s in sets if stabilizes(gens,s)}
        extras = {s:all_missing(E) for s,E in todo.items() if len(s) in (9,18)}
        if not todo:
            continue
        for selected in choices(data,6):
            for s in list(todo):
                if s in extras and not extra_ok(extras[s],selected):
                    continue
                if defect(todo[s],selected) != {9:1,18:3}.get(len(s),0):
                    continue
                stats[len(s)] += 1
                del todo[s]
            if not todo:
                break
        assert not todo, (len(G),len(todo))
    assert sum(stats.values()) == 3756
    print("All 3756 pairs have six independent labels. Counts by Eckardt number:")
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
