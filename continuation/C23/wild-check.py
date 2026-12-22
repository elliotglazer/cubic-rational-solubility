"""Small linear tests for C23/wild-audit.md, no external libraries."""
from itertools import product

def standard(n, j):
    return tuple(int(k == j) for k in range(n))

def vector_sum(a, b, scalar=1):
    return tuple((u + scalar*v) % 3 for u, v in zip(a, b))

def dot(a, b):
    return sum(u*v for u, v in zip(a, b)) % 3

def linearly_independent(vectors):
    rows = [list(v) for v in vectors]
    count = 0
    for j in range(len(rows[0])):
        pi = next((i for i in range(count, len(rows)) if rows[i][j] % 3), None)
        if pi is not None:
            rows[count], rows[pi] = rows[pi], rows[count]
            for k in range(count+1, len(rows)):
                rows[k] = list(vector_sum(rows[k], rows[count], -rows[k][j]*rows[count][j]))
            count += 1
    return count == len(rows)

def residue_model():
    n = 8
    e = [standard(8, i) for i in range(8)]
    H = e[:3]
    old_odd = e[3:]
    # A tuple is (old, new residues, new Frobenius readings).
    zero = (0,)*8
    A = [(x, (0, 0), (x[0], -x[0] % 3)) for x in H]
    A += [(e[3], (1, 0), (0, 0)), (e[6], (0, 1), (0, 0))]
    B = [(y, (0, 0), (y[3], y[6])) for y in old_odd]
    B += [(tuple(-a % 3 for a in e[0]), (1, 0), (0, 0)),
          (e[0], (0, 1), (0, 0))]
    def local_test(x, y):
        return (dot(x[0], y[0]) + dot(x[2], y[1]) - dot(x[1], y[2])) % 3
    assert all(not local_test(x, y) for x in A for y in B)
    assert linearly_independent([x+y+z for x,y,z in A])
    assert linearly_independent([x+y+z for x,y,z in B])
    assert len(A)+len(B)==n+4
    psi = (zero, (1, 1), (0, 0))
    assert all(not local_test(x, psi) for x in A)
    c = B[-1]
    assert c[1][0] != c[1][1] and c[2] == (c[1][0],0)
    assert dot(H[0], c[0]) == 1
    assert all(dot(x, c[0]) == 0 for x in e[1:])
    print("dual dimensions", len(A), len(B), "old term 1, fresh residues", c[1])

def commutators():
    # On a dual functional (Z,m,n,0), translating by (d,theta)
    # changes just Z by -m*d-n*theta. Check rank for every residue subspace.
    directions = [(1,0),(0,1),(1,1),(1,2)]
    subspaces = [[],[(1,0),(0,1)]]+[[x] for x in directions]
    for basis in subspaces:
        images = {tuple(-dot(a, b) % 3 for b in basis) for a in product(range(3), repeat=2)}
        assert len(images) == 3**len(basis)
    print("all six residue subspaces covered by two commutators")

def span(vectors, n):
    result = {(0,)*n}
    for v in vectors:
        result = {vector_sum(x, v, c) for x in result for c in range(3)}
    return frozenset(result)

def rref_spaces(n,k):
    from itertools import combinations
    for pivots in combinations(range(n), k):
        free = [(i,j) for i,p in enumerate(pivots) for j in range(p+1,n) if j not in pivots]
        for choices in product(range(3), repeat=len(free)):
            rows = [list(standard(n,p)) for p in pivots]
            for (i,j),v in zip(free,choices):
                rows[i][j] = v
            yield span(rows,n)

def pivot_test():
    for n,k,m in [(3,2,2),(4,2,3),(4,3,2)]:
        T = span([standard(n,j) for j in range(m)],n)
        spaces = list(rref_spaces(n,k))
        targets = [V for V in spaces if len(V&T)==3**(k+m-n)]
        distance = 0
        for target in targets:
            reached = {target}
            layers = 0
            while len(reached) < len(spaces):
                neighbors = {V for V in spaces if V not in reached and any(
                   len(V&W)==3**(k-1) and len(V&T)>len(V&T&W) for W in reached)}
                assert neighbors
                reached |= neighbors
                layers += 1
            distance = max(distance,layers)
        print("pivots", n,k,m, len(spaces),"spaces",len(targets),"targets max distance", distance)

if __name__ == "__main__":
    residue_model()
    commutators()
    pivot_test()
