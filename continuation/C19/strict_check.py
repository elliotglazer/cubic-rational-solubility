"""Strict degree-one kernels for all 3-subgroups in the line group.

The representation R/3R is embedded by the intersection rows on 27 lines.
All linear algebra is over F_3. This uses the Fermat model only to generate
one Sylow subgroup of the Weyl action, independent of the input cubic.
"""
from itertools import product
from collections import Counter, deque


def add(x, y):
    return tuple((a+b) % 3 for a, b in zip(x, y))


def sub(x, y):
    return tuple((a-b) % 3 for a, b in zip(x, y))


def unit(n, i):
    return tuple(int(j == i) for j in range(n))


def identity(n):
    return tuple(unit(n, i) for i in range(n))


def rref(rows):
    basis = {}
    for row in rows:
        v = tuple(row)
        for j in sorted(basis):
            if v[j]:
                v = tuple((a - v[j]*b) % 3 for a, b in zip(v, basis[j]))
        k = next((i for i, a in enumerate(v) if a), None)
        if k is None:
            continue
        v = tuple((a * v[k]) % 3 for a in v)
        for j, old in basis.items():
            if old[k]:
                basis[j] = tuple((a-old[k]*b) % 3 for a, b in zip(old, v))
        basis[k] = v
    return dict(sorted(basis.items()))


def kernel(rows, n):
    basis = rref(rows)
    return tuple(tuple(-basis[i][j] % 3 if i in basis else int(i == j)
                       for i in range(n)) for j in range(n) if j not in basis)


def transpose(m):
    return tuple(zip(*m))


def rowmul(row, m):
    return tuple(sum(x*y for x, y in zip(row, col)) % 3 for col in zip(*m))


def matmul(m, n):
    return tuple(rowmul(row, n) for row in m)


def matadd(m, n):
    return tuple(add(a,b) for a,b in zip(m, n))


def matsub(m, n):
    return tuple(sub(a,b) for a,b in zip(m, n))


def compose(g, h):
    return tuple(g[i] for i in h)


def subgroup(gens):
    s, todo = {I}, [I]
    while todo:
        a = todo.pop()
        for g in gens:
            b = compose(a, g)
            if b not in s:
                s.add(b)
                todo.append(b)
    return frozenset(s)


def all_subgroups(P):
    table = {frozenset([I]): ()}
    queue = deque(table)
    while queue:
        H = queue.popleft()
        for g in sorted(P-H):
            # Only one representative per left coset is needed.
            if any(compose(h, g) < g for h in H):
                continue
            gen = table[H]+(g,)
            G = subgroup(gen)
            if G not in table:
                table[G] = gen
                queue.append(G)
    return table


def line(pairs):
    return tuple(sorted((i,j,a % 3) if i < j else (j,i,(-a) % 3)
                        for i,j,a in pairs))


def lines():
    for j in (1,2,3):
        k,l = [i for i in (1,2,3) if i != j]
        for a,b in product(range(3), repeat=2):
            yield line(((0,j,a),(k,l,b)))


def act(per, shifts):
    return tuple(L.index(line((per[i], per[j], a+shifts[per[i]]-shifts[per[j]])
                              for i,j,a in M)) for M in L)


def intersection(M, N):
    if M == N:
        return -1
    if M[0][1] == N[0][1]:
        return int(len(set(M)&set(N)) > 0)
    # With distinct matchings all four coordinates are nonzero and a
    # connected even cycle fixes their signs. Solve only for phases.
    return int(any(all((x[i]-x[j]-a) % 3 == 0 for i,j,a in M+N)
                   for x in ((0,)+z for z in product(range(3),repeat=3))))


L = list(lines())
I = tuple(range(27))
generators = [act(tuple(range(4)), unit(4,i)) for i in range(3)]
generators += [act((1,2,0,3), (0,0,0,0))]
P = subgroup(generators)
assert len(P) == 81
inter = [tuple(intersection(A,B) for B in L) for A in L]
assert all(sum(row) == 9 for row in inter)
assert all(inter[g[i]][g[j]] == inter[i][j] for g in generators
           for i in range(27) for j in range(27))
r_basis = rref(sub(row, inter[0]) for row in inter)
assert len(r_basis) == 6


def matrices_for(basis):
    m = {}
    for g in P:
        inv = tuple(g.index(i) for i in I)
        images = [tuple(row[inv[j]] for j in I) for row in basis.values()]
        mat = transpose(tuple(tuple(row[j] for j in basis) for row in images))
        assert matmul(transpose(mat), tuple(basis.values())) == tuple(images)
        m[g] = mat
    assert all(matmul(m[g], m[h]) == m[compose(g,h)]
               for g in P for h in generators)
    return m


def strict_data(G, gens, matrices, cyclic=True):
    n = len(matrices[I])
    nv = n*len(gens)
    zeros = ((0,)*nv,)*n
    words = {I: zeros}
    basic = {g: tuple(unit(nv, n*i+j) for j in range(n))
             for i,g in enumerate(gens)}
    cuts = []
    queue = [I]
    while queue:
        g = queue.pop()
        for h in gens:
            gh = compose(g,h)
            mat = matadd(words[g], matmul(matrices[g], basic[h]))
            if gh not in words:
                words[gh] = mat
                queue.append(gh)
            else:
                cuts.extend(matsub(mat, words[gh]))
    assert G == words.keys()
    for g in (G if cyclic else ()):
        delta = matsub(matrices[g], identity(n))
        for y in kernel(transpose(delta), n):
            cuts.append(rowmul(y, words[g]))
    strict = kernel(cuts, nv)
    principal = list(transpose(tuple(x for g in gens
                                     for x in matsub(matrices[g], identity(n)))))
    all_basis = rref(principal)
    reps = []
    for z in strict:
        new_basis = rref(list(all_basis.values())+[z])
        if len(new_basis) > len(all_basis):
            reps.append(z)
            all_basis = new_basis
    assert len(all_basis) == len(strict)
    return reps, words


def group_type(G):
    exponent = 3 if all(compose(compose(g,g),g) == I for g in G) else 9
    abelian = all(compose(g,h) == compose(h,g) for g in G for h in G)
    return len(G), exponent if len(G) > 1 else 1, "ab" if abelian else "nonab"


if __name__ == "__main__":
    matrices = matrices_for(r_basis)
    T = all_subgroups(P)
    results = Counter()
    for G, gens in T.items():
        reps, _ = strict_data(G, gens, matrices)
        results[(group_type(G), len(reps))] += 1
    print(f"{len(T)} subgroups, ((order,exponent,commutativity),strict dimension): count")
    for key, value in sorted(results.items()):
        print(key, value)
