"""Check finite incidence and interpolation in linear-norm.md.
No local or analytic assertion is made.
"""
from collections import Counter
from itertools import combinations, product

G = list(product(range(3), repeat=2))
pairs = list(combinations(G, 2))


def plus(p, q):
    return tuple((x+y) % 3 for x, y in zip(p, q))


def sums(t):
    return tuple(sum(x) % 3 for x in zip(*t))


def incidence():
    orbits = sorted({frozenset(frozenset(plus(p, q) for p in triple)
                               for q in G)
                     for triple in combinations(G, 3)}, key=len)
    assert Counter(map(len, orbits)) == {3: 4, 9: 8}
    counts = Counter()
    affine = []
    for keep in product((False, True), repeat=len(orbits)):
        design = set().union(*(o for o, k in zip(orbits, keep) if k))
        if len(design) > 12:
            continue
        if any(sum(x in t and y in t for t in design) > 1 for x, y in pairs):
            continue
        mult = {sum(x in t for t in design) for x in G}
        assert mult == {len(design)//3}
        counts[len(design)] += 1
        if len(design) == 12 and all(sums(t) == (0, 0) for t in design):
            affine.append(design)
    assert len(affine) == 1
    print('partial designs by triple count', sorted(counts.items()))
    print('full designs satisfying the two-label condition', len(affine))
    return affine[0]


def rank(mat, p):
    rows = [list(x) for x in mat]
    pos = 0
    for col in range(len(mat[0])):
        i = next((i for i in range(pos, len(rows)) if rows[i][col] % p), None)
        if i is None:
            continue
        rows[i], rows[pos] = rows[pos], rows[i]
        pivot = [a*pow(rows[pos][col], -1, p) % p for a in rows[pos]]
        for i in range(pos+1, len(rows)):
            a = rows[i][col]
            rows[i] = [(x-a*y) % p for x, y in zip(rows[i], pivot)]
        pos += 1
    return pos


def geometric(p, affine):
    z = next(i for i in range(2, p) if pow(i, 3, p) == 1)
    for sign in (1, -1):
        normals = {}
        for i, j in G:
            x = [0, 0, 0]
            x[(i+1) % 3] = 1
            x[(i+2) % 3] = -pow(z, sign*j, p)
            normals[i, j] = x
        triples = set()
        cubic = []
        for v in ([(1, a, b) for a, b in product(range(p), repeat=2)]
                  + [(0, 1, b) for b in range(p)] + [(0, 0, 1)]):
            hit = frozenset(k for k, r in normals.items()
                            if sum(x*y for x, y in zip(v, r)) % p == 0)
            assert len(hit) <= 3
            if len(hit) == 3:
                triples.add(hit)
                cubic.append([v[0]**i*v[1]**j*v[2]**(3-i-j) % p
                              for i in range(4) for j in range(4-i)])
        assert triples == affine and rank(cubic, p) == 10
        # All six translated data b_ij are determined by the two orientations.
        valid = 0
        for values in product(range(3), repeat=6):
            b = {(i, j): values[2*i+j-1] if j else 0 for i, j in G}
            if any(b[i, 1] == b[i, 2] or 0 in (b[i, 1], b[i, 2])
                   for i in range(3)):
                continue
            if all(sum(b[i, j] for i, j in enumerate(t)) % 3 == 0
                   for t in product(range(3), repeat=3) if sum(t) % 3 == 0):
                valid += 1
                assert all(b[i, j] == j*b[0, 1] % 3 for i, j in G)
        assert valid == 2
    print('prime', p, 'both orientations, 12 triples, cubic rank 10')


if __name__ == '__main__':
    design = incidence()
    for prime in (7, 13, 19, 31, 37):
        geometric(prime, design)
