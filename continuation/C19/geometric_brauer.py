"""Integral unit-cup minor for the geometric Brauer group of U."""

from itertools import combinations
from strict_check import I, inter
from twenty import bases


def check():
    omitted, J, rows = next(bases())
    edges = [(i,j) for i,j in combinations(I,2) if inter[i][j]]
    assert len(edges) == 135
    assert all(sum(a*inter[j][k] for j,a in rows[i].items()) == 0
               for i in J for k in I)
    rank = len(edges) - len(I) + 1
    triangular = []
    for i,j in combinations(J,2):
        u,v = rows[i],rows[j]
        col = [u.get(a,0)*v.get(b,0)-v.get(a,0)*u.get(b,0)
               for a,b in edges]
        boundary = [0]*len(I)
        for (a,b),n in zip(edges,col):
            boundary[a] += n
            boundary[b] -= n
        assert not any(boundary)
        for r,w in triangular:
            if col[r]:
                col = [x-col[r]*y for x,y in zip(col,w)]
        r = next((r for r,x in enumerate(col) if abs(x)==1),None)
        if r is not None:
            triangular.append((r,[x*col[r] for x in col]))
    assert len(triangular) == rank == 109
    print('omitted', omitted, 'edges', len(edges), 'unit minor', rank)


if __name__ == '__main__':
    check()
