"""Finite tests for the explicit integral family of Section 10."""
from itertools import product
from collections import Counter


def phi(b, m):
    return b**3-b + 16*m**3 - (3*b+2)**2*m


def original_norm(a, b, c, d):
    # Multiplication by a+bv+cv^2 for v^3=v-d, independently expanded.
    return (a * ((a+c)**2-b*(b-d*c))
            + d*c * (b*(a+c)-c*(b-d*c))
            - d*b * (b*b-c*(a+c)))


count = 0
for b, m in product(range(-18, 19), repeat=2):
    d = phi(b, m)
    x = 4*m
    t = 3*b+2
    assert 4*original_norm(b, b+1, 1, d) == d*(x**3-x*t*t)
    count += 1
print("exact norm substitutions", count)

primes = [q for q in range(2, 170) if all(q % j for j in range(2, q))]
moduli = [p**j for p in primes for j in range(1, 10) if p**j < 550]
for M in moduli:
    p = next(q for q in primes if M % q == 0)
    got = set()
    for b, m in product(range(M), repeat=2):
        db = 3*b*b-1-6*(3*b+2)*m
        dm = 48*m*m-(3*b+2)**2
        if db % p or dm % p:
            got.add(phi(b, m) % M)
    assert got == set(range(0, M, 3 if p == 3 else 1))
print("smooth affine surjectivity, prime powers", len(moduli))

# Check the square completion for Q evaluated at an arbitrary point:
# U²-Delta V²-N = -4A Delta Q.
count = 0
for A, B, C, D, E, F in product(range(-2, 3), repeat=6):
    delta = B*B-4*A*C
    if A*delta == 0:
        continue
    N = (B*D-2*A*E)**2-delta*(D*D-4*A*F)
    x, y = B-C+F, D+A-E
    U = delta*y+B*D-2*A*E
    V = 2*A*x+B*y+D
    Q = A*x*x+B*x*y+C*y*y+D*x+E*y+F
    assert U*U-delta*V*V-N == -4*A*delta*Q
    count += 1
print("conic square completions", count)

for L in (25, 50, 100, 200):
    values = Counter(phi(b, m) for b, m in product(range(1, L+1), repeat=2))
    print("L inputs distinct collisions", L, L*L, len(values),
          sum(v*v for v in values.values()))
