"""Small independent checks of the finite calculations at the end of pencil.tex."""
from collections import Counter
from itertools import combinations, permutations, product


def subgroups(elements, identity, compose):
    """Enumerate subgroups by adjoining one element to each smaller subgroup."""
    multiplication = {(s, t): compose(s, t) for s in elements for t in elements}
    trivial = frozenset({identity})
    known = {trivial}
    queue = [(trivial, ())]
    while queue:
        group, generators = queue.pop()
        rest = set(elements).difference(group)
        while rest:
            x = rest.pop()
            gens = generators + (x,)
            active = [identity]
            larger = {identity}
            for g in active:
                for h in gens:
                    y = multiplication[g, h]
                    if y not in larger:
                        active.append(y)
                        larger.add(y)
            larger = frozenset(larger)
            if larger not in known:
                known.add(larger)
                queue.append((larger, gens))
            rest.difference_update(multiplication[g, x] for g in group)
    return known


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    return tuple(g.index(i) for i in range(len(g)))


letters = tuple(range(4))
S4 = tuple(permutations(letters))
s4groups = subgroups(S4, letters, mul)
assert len(s4groups) == 30
partitions = [frozenset({frozenset({0, i}), frozenset(set(letters)-{0, i})})
              for i in (1, 2, 3)]
q = {g: tuple(partitions.index(frozenset(frozenset(g[i] for i in pair)
                                        for pair in part))
              for part in partitions) for g in S4}
assert all(q[mul(g, h)] == mul(q[g], q[h]) for g, h in product(S4, repeat=2))
tests = 0
for group in s4groups:
    pivots = [i for i in letters if len({g[i] for g in group}) % 3]
    assert pivots
    for pivot in pivots:
        s = {q[g]: g for g in S4 if g[pivot] == pivot}
        assert len(s) == 6
        twist = {g: mul(s[q[g]], inv(g)) for g in group}
        for g, h in product(group, repeat=2):
            assert twist[mul(g, h)] == mul(mul(twist[g], g), mul(twist[h], inv(g)))
            assert mul(twist[g], g)[pivot] == pivot
            assert g[pivot] != pivot or twist[g] == letters
            tests += 1
print("Four-letter twists:", len(s4groups), "subgroups,", tests, "cocycle tests")


F = range(3)
plane = set(product(F, repeat=2))
lines = {frozenset((x, y) for x, y in plane if (a*x+b*y+c) % 3 == 0)
         for a, b, c in product(F, repeat=3) if a or b}
assert len(lines) == 12


def affine_mul(g, h):
    a, b, c = g
    u, v, w = h
    return (a+u) % 3, (b+v+a*w) % 3, (c+w) % 3


def act(g, point):
    a, b, c = g
    x, y = point
    return (x+a*y+b) % 3, (y+c) % 3


affine = subgroups(tuple(product(F, repeat=3)), (0, 0, 0), affine_mul)
affine_types = Counter()
for group in affine:
    fixed = {p for p in plane if all(act(g, p) == p for g in group)}
    stable = {L for L in lines if all(act(g, p) in L for g in group for p in L)}
    translations = [g for g in group if g[0] == 0]
    if fixed:
        assert stable
        affine_types["fixed point"] += 1
    elif stable:
        assert len(translations) == 3 and len(stable) == 3
        assert all(L.isdisjoint(M) for L, M in combinations(stable, 2))
        affine_types["parallel family"] += 1
    elif len(translations) == len(group):
        assert len(group) == 9
        affine_types["translation plane"] += 1
    elif len({(a,c) for a,b,c in group}) == 9:
        assert len(group) == 27 and len(translations) == 9
        affine_types["full Sylow"] += 1
    else:
        assert any(a*c for a,b,c in group)
        assert len(group) in (3, 9)
        assert all(not c for a,b,c in translations)
        affine_types["skew order %s" % len(group)] += 1
assert len(affine) == 19 and len(affine_types) == 6
print("Affine Sylow:", len(affine), "subgroups,", dict(sorted(affine_types.items())))


def proj7(x):
    scale = pow(next(t for t in x if t % 7), -1, 7)
    return tuple(t*scale % 7 for t in x)


points = {proj7(x) for x in product(range(7), repeat=4)
          if sum(t**3 for t in x) % 7 == 0 and sum(bool(t) for t in x) == 2}
assert len(points) == 18
trihedral = set()
for a, b in combinations(points, 2):
    L = {proj7(tuple(x+t*y for x,y in zip(a, b))) for t in range(7)} | {b}
    if len(L & points) == 3:
        assert not all(sum(z**3 for z in x) % 7 == 0 for x in L)
        trihedral.add(frozenset(L & points))
coord = {L for L in trihedral if sum(all(p[j] == 0 for p in L) for j in letters) == 2}
assert len(trihedral) == 42 and len(coord) == 6


def normal(v):
    base = v[-1]
    return tuple((t-base) % 3 for t in v)


def coeff_tuple(values):
    return [v+(0,) for v in product(F, repeat=values-1)]


def labels(omitted):
    return [j for j in letters if j != omitted]


def line_coefficients(omitted, v):
    return tuple(0 if i == omitted else pow(2, v[labels(omitted).index(i)], 7)
                 for i in letters)


def dot(x, y):
    return sum(a*b for a,b in zip(x, y)) % 7


noncoord = {(i, v): frozenset(p for p in points
                              if not p[i] and not dot(p, line_coefficients(i, v)))
            for i in letters for v in coeff_tuple(3)}
assert set(noncoord.values()) == trihedral.difference(coord)
print("Fermat incidence over F7:", len(points), "Eckardt points,", len(coord),
      "coordinate and", len(noncoord), "noncoordinate trihedral lines")


def source(j, a):
    return (j-a) % 3 if j != 3 else j


def diagonal_mul(g, h):
    a, r = g
    b, s = h
    return (a+b) % 3, normal(tuple(r[i]+s[source(i, a)] for i in letters))


def action(g, i, v):
    a, r = g
    target = source(i, -a)
    w = tuple(r[j]+v[labels(i).index(source(j, a))] for j in labels(target))
    return target, normal(w)


V = coeff_tuple(4)
D = subgroups(tuple(product(F, V)), (0, (0,)*4), diagonal_mul)
counts = Counter()
for P in D:
    fixed_lines = [L for L in noncoord if all(action(g, *L) == L for g in P)]
    diag = [r for a, r in P if not a]
    if not fixed_lines:
        counts["residual"] += 1
    elif len(diag) == len(P):
        counts["point after extension"] += 1
        for i, _ in fixed_lines:
            assert all(len({r[j] for j in labels(i)}) == 1 for r in diag)
    else:
        assert all(i == 3 for i, _ in fixed_lines)
        assert all(len(set(r[:3])) == 1 for r in diag)
        if len(diag) == 1:
            counts["trace shape"] += 1
            assert any(all(diagonal_mul(g, (0, v))[1] == v for g in P) for v in V)
        else:
            assert len(diag) == 3
            counts["cubic and scalar"] += 1
print("Fermat projective Sylow:", len(D), "subgroups,", dict(sorted(counts.items())))
for x,y,z in product(range(-5, 6), repeat=3):
    T = x+y+z
    assert 3*(T-x)*(T-y)*(T-z) == T**3-x**3-y**3-z**3
print("Trace and norm:", 11**3, "integer identities")
