"""Exact finite checks for simple.tex, using the displayed affine equations."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

for r, traces in [(3, (3, -3)), (-3, (-3, -3)), (Fraction(1,3), (-3,3)),
                  (Fraction(-1,3), (3,3))]:
    r = Fraction(r)
    c = 4 / (r**3 - 1)
    a = 3*(r-1)/(r+1)
    y = -27*(9*r**3-1)**3*(r**3-1)/r**3
    assert y == (144*(9+2*c))**3 / (-432*c**3*(c+4))
    for p, expected in zip((5,17), traces):
        cp = c.numerator * pow(c.denominator, -1, p) % p
        assert (-432 * cp**3 * (cp+4)) % p
        count = 1 + sum((v*v-u**3-(cp-3*u)**2) % p == 0
                           for u in range(p) for v in range(p))
        assert p+1-count == expected
        print(f"a={a} r={r} c={c} j={y} p={p} #E={count} trace={expected}")
squares7 = {i*i%7 for i in range(1,7)}
assert -11 % 7 not in squares7 and -59 % 7 in squares7
print("Distinct quadratic algebras over Q_7 verified")
for f in ['simple.tex','exceptions.tex','bounded.tex']:
    print(f, sha256(Path(__file__).with_name(f).read_bytes()).hexdigest()[:12])
