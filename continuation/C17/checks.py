"""Small exact checks of C17 §§3–4. Python 3.9+, no dependencies."""
from itertools import combinations, permutations, product
from collections import Counter
from math import prod

# Eigenvalue multiplicities modulo three.
for a in product(range(3), repeat=4):
    pattern = tuple(sorted(Counter(a).values(), reverse=True))
    required = {(3, 1): 1, (2, 2): 0, (2, 1, 1): 2, (4,): 4}[pattern]
    assert a.count(sum(a) % 3) == required

# Eisenstein vectors of norms 2,3. Coefficients beyond this box have norm >3.
def norm(u):
    x, y = u
    return x*x-x*y+y*y
def multiply(u, v):
    x, y = u
    a, b = v
    return x*a-y*b, x*b+a*y-y*b

basis = list(product(range(-3, 4), repeat=2))
units = [u for u in basis if norm(u) == 1]
low = {2: set(), 3: set()}
for a, b in product(basis, repeat=2):
    c = tuple(x+y for x,y in zip(a,b))
    h = norm(a) + norm(b) + norm(c)
    if h in low: low[h].add((a,b))

zero, one, rho, rhobar = (0, 0), (1, 0), (0, 1), (-1, -1)
for n, rays in [(2, [(one,zero),(zero,one),(one,(-1,0))]),
                (3, [(one,rho),(one,rhobar)])]:
    assert low[n] == {(multiply(a,u), multiply(b,u)) for a,b in rays for u in units}

def parity(perm):
    return sum(a > b for a,b in combinations(perm, 2)) % 2
sigmas = list(permutations(range(3)))

def check_split(q, p, r, Hroots, Jroots):
    root_c = []
    for w in Jroots:
        c = [3*(a-w)*pow(prod(a-b for b in Hroots if b != a), -1, q) % q
             for a in Hroots]
        assert sum(c) % q == 0
        assert sum(x*a for x,a in zip(c, Hroots)) % q == 3
        assert prod(c) % q == -p % q
        root_c.append(c)

    # Projective coordinates on the 18 graphs, with (z,t) independent.
    graphs = {}
    for i, c in enumerate(root_c):
        for perm in sigmas:
            graphs[i,perm] = tuple((c[j],-c[j]*Hroots[j] % q) for j in perm)
    assert len(set(graphs.values())) == 18
    def meets(g,h):
        rows = [(a-c,b-d) for (a,b),(c,d) in zip(g,h)]
        return all((a*d-b*c) % q == 0 for (a,b),(c,d) in combinations(rows,2))
    for (i,s),(j,t) in combinations(graphs, 2):
        same = parity(s) == parity(t)
        expected = (i == j and not same) or (i != j and same and s != t)
        assert meets(graphs[i,s], graphs[j,t]) == expected
    for i,j in permutations(range(3),2):
        six = [(i if parity(s)==0 else j, s) for s in sigmas]
        assert all(not meets(graphs[a], graphs[b]) for a,b in combinations(six,2))
    return True

tested = split = 0
for q in [5,7,11,13,17,19,23,29,31,37,41,43,47,53,59]:
    for p in range(1,q):
        def disc(r): return (-4*p-27*p*p*r*r) % q
        roots = {r: [] for r in range(q)}
        for x in range(q):
            roots[(-p*x**3-x)%q].append(x)
        inv = pow(27*p*p,-1,q)
        for r in range(q):
            s = (r+disc(r)*inv)%q
            assert disc(s) == (-disc(r)*disc(r-1)*inv)%q
            tested += 1
            if len(roots[r]) == len(roots[s]) == 3:
                split += check_split(q,p,r,roots[r],roots[s])
print("All 81 spectral labelings and all norm-2 and norm-3 vectors checked.")
print(tested, "finite-field discriminant tests,", split, "split line configurations.")
print(153*split, "graph intersections and", 6*split, "skew sixes verified.")
