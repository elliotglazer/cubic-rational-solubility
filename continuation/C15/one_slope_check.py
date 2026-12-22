"""Exact finite checks for one-slope.md and second-pair.md. No external packages."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def vp(x, p):
    x = F(x)
    if not x:
        return 10**9
    a, b = abs(x.numerator), x.denominator
    n = 0
    while a % p == 0:
        a //= p
        n += 1
    while b % p == 0:
        b //= p
        n -= 1
    return n


def residue(x, p):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, p) % p


def poly(*fs):
    acc = [1]
    for f in fs:
        nxt = [0] * (len(f) + len(acc) - 1)
        for i, j in product(range(len(f)), range(len(acc))):
            nxt[i + j] += f[i] * acc[j]
        acc = nxt
    return acc


def translated(f, b):
    g = [F(0)] * len(f)
    for i, c in enumerate(f):
        for j, d in enumerate(poly(*([[b, 1]] * i))):
            g[j] += c * d
    return g


def polygon(f):
    pts = []
    for i, x in enumerate(f):
        if not x:
            continue
        j = vp(x, 3)
        while len(pts) >= 2:
            s, r = pts[-2:]
            if (r[1] - s[1]) * (i - r[0]) < (j - r[1]) * (r[0] - s[0]):
                break
            pts.pop()
        pts.append((i, j))
    return [(j - i, F(a - b, j - i)) for (i, a), (j, b) in zip(pts, pts[1:])]


a = F(-45, 14)
H = a * a + 27
D = 2 * a * H
h = (a * a - 9) / H
p = (a * a - 9)**3 / D**2
omega = (3 - a) / (3 + a)
assert H == F(27 * 271, 196)
assert D == F(-329265, 1372) == (3 + a)**3 * 2 * 9 * 5 * 271
assert h == F(29, 813) and omega == -29
assert vp(H/(a*a+3), 271) == 1
assert residue(D/(729*h) - 1/h, 9) == 8
assert residue(D, 29) == 216 % 29
assert vp(D*D/h, 271) == 3
assert pow(residue(D*D/h / 271**3, 271), 90, 271) == 1
assert pow(3, 90, 271) == pow(-29, 90, 271) == 1
assert vp(h, 2) == vp(h, 5) == 0
print('a=-45/14: Hesse smoothness and local unit checks passed.')

P = poly([3, a], [3-3*a, 3+a], [-3-3*a, 3-a], [-1, 0, 1], [-1, 0, 1])
b = [-3/a, 3*(a-1)/(a+3), 3*(a+1)/(3-a)]
for i, t in enumerate(b):
    Q = translated(P, t)
    assert Q[0] == 0 and vp(Q[1], 3) == [-2, 5, 5][i]
for e in [1, -1]:
    Q = translated(P, e)
    assert Q[:2] == [0, 0] and Q[2] == -32*e*a*(9-a*a)
for m in range(-16, 17):
    for unit in [1, 2, 4, 5, 7, 8]:
        f = P[:]
        f[0] -= p*p*(unit * F(3)**m)**3
        if m <= 1:
            assert polygon(f) == [(7, F(3*m-12, 7))]
        if m in [2, 3]:
            assert (6, F(3*m-11, 6)) in polygon(f)
        if m == 4:
            for e in [1, -1]:
                assert (3, F(1, 3)) in polygon(translated(f, e))
        if m >= 5:
            for e in [1, -1]:
                assert (2, F(3*m-12, 2)) in polygon(translated(f, e))
            for i, t in enumerate(b):
                assert (1, 3*m-[6, 13, 13][i]) in polygon(translated(f, t))
print('Newton polygons checked for 33 orders and six residue units, including exceptions.')

A = F(9, 10)
U0 = 2*(9-A*A)/(A*A)
om = (3-A)/(3+A)
D0 = 2*A*(A*A+27)
assert U0 == F(182, 9)
assert D0*U0*om == F(27*10094, 500)
assert residue(D0*U0*om/27, 9) == 1
print('a=9/10: second-pair endpoint ratio checked.')

count = 0
for q in [73, 97, 103]:
    l = next(i for i in range(q) if (i*i+3)%q == 0)
    z = (l-1)*pow(2, -1, q)%q
    def frac(a, b):
        return a * pow(b, -1, q) % q
    for u, w in product(range(1, q), range(q)):
        if pow(u, 3, q) == 1 or w == 1:
            continue
        x = frac(1+w, 1-w)
        t = frac(3*l*(1+u**3), u**3-1)
        d = 2*t*(t*t+27)
        h = t*x*(x*x-9)+27*(x*x-1)
        al, be, ga = z*z*u+z, z*u+z*z, u+1
        r = (be+al*w)*(al+ga*w)*(ga+be*w)
        assert (d*t*t*h - (u*t*(t-3*l)*frac(-2, 1-w))**3*r)%q == 0
        g1 = z*u*(x-l)+z*z*(x+l)
        g2 = z*z*u*(x-l)+z*(x+l)
        assert (g1*(ga+be*w)-g2*(al+ga*w))%q == 0
        count += 1
print(f'Cardano identity and norm factorization checked on {count} finite tuples.')
assert 1-F(1,12)+F(1,972) == F(223,243)
print('Rational-height lower density = 223/243.')

assert a*a+3 == F(3*13*67,196)
assert residue(D/3**5,9)==1
for unit in [1,2,4,5,7,8]:
    b=a/9
    c=unit*9
    assert residue(3**2*b**6*p**2*c**3,3)==unit%3
assert F(1,36)+F(1,486)==F(29,972)
assert 1-F(29,972)==F(943,972)
density=1-F(29,972)*(1-F(13,14)*F(67,68)*(1-F(1,271*272)))
assert density==F(68035782181,68208956928)>F(99746,100000)
print('Final rational-height lower density:', density, float(density))

# Audit the sign of the toric cancellation for the two possible common signs.
for nu,eps in product([1,-1], repeat=2):
    Is=-nu*eps
    Ir=-eps
    assert (Ir-nu*Is)%3==0
    for S in [1,-1]:
        R=-nu*S
        assert (R-nu*S)%3!=0
print('Opposite sign of the single toric relation checked.')
