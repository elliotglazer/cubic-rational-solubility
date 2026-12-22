"""Complex-conjugation types on the lines and tritangent planes.

The Sylow construction and its order certificate are in twenty.py and
twenty.md, §4.  These checks use only the graph of geometric lines.
"""

from collections import Counter
from itertools import combinations

from twenty import I, compose, inter, plane_action, sylow2, triples


def classify():
    H = sylow2()
    assert len(set(H)) == 128
    assert all(compose(a,b) in H for a in H for b in H)
    counts = Counter()
    for c in H:
        if c == I or compose(c,c) != I:
            continue
        fixed = tuple(i for i in I if c[i] == i)
        cp = plane_action(c)
        active = [i for i in fixed if any(
            i in P and cp[j] != j for j,P in enumerate(triples))]
        skew = sum(inter[i][j] == 0
                   for i,j in combinations(active,2))
        fixed_planes = sum(i == j for i,j in enumerate(cp))
        if not skew:
            assert fixed in triples and len(fixed) == 3
            assert len(active) in (0,3)
        if not active:
            assert fixed_planes == 13
            for i in I:
                if i not in fixed:
                    assert inter[i][c[i]] == 1
                    through = [j for j,P in enumerate(triples) if i in P]
                    assert sum(cp[j] != j for j in through) == 4
            for i in fixed:
                for j,P in enumerate(triples):
                    if i in P and P != fixed:
                        a,b = sorted(set(P)-{i})
                        assert c[a] == b and c[b] == a
        counts[len(fixed),fixed_planes,len(active),skew] += 1
    assert counts == {(15,15,15,60):4, (7,5,6,12):22,
                      (3,7,3,0):12, (3,13,0,0):5}
    return counts


if __name__ == '__main__':
    print(classify())
