# Exact rational points for all eligible primes below 1,000 (issue #3)

For the family in [issue #3](https://github.com/elliotglazer/cubic-rational-solubility/issues/3),

$$441b^3-42b(x^2+xy+y^2)+5x^3+12x^2y-3xy^2-5y^3+3r^2z^3=0,$$

all 27 primes $r\equiv2\pmod 7$ with $r<1000$ admit a primitive integral point. The first three rows are the original examples in the issue, and the fourth is the [explicit r=79 point](issue-3-r79-rational-point.md). The remaining 23 rows are new examples in this contribution. The largest exhibited absolute coordinate is 385. No minimum-height claim is made.

## Complete table and exact verification

The following standalone Python 3 script checks the prime coverage by trial division, the primitiveness, the polynomial identity, and the stated height of the exhibited points. It uses no external packages or conjectural inputs. Each row is r, b, x, y, z.

```python
from math import gcd, isqrt

data = """
2 1 1 1 -3
23 4 31 13 -3
37 8 -19 35 3
79 -94 98 239 15
107 37 -80 -65 6
149 -4 -73 -58 3
163 -26 -17 -56 3
191 -20 16 13 3
233 -2 124 205 3
317 -113 85 91 12
331 17 -187 -28 6
359 -43 -367 -58 6
373 22 -248 -269 9
401 94 -185 -140 3
443 -163 188 362 9
457 -52 -49 -106 3
499 -56 -65 -110 3
541 -124 -178 -67 9
569 37 -179 -263 6
653 47 155 275 6
709 -14 1 247 3
751 -73 -100 -136 3
821 -104 76 337 3
863 -209 385 283 6
877 28 160 181 3
919 76 184 181 3
947 -64 -145 -10 3
"""
rows = [tuple(map(int, line.split())) for line in data.strip().splitlines()]
primes = [r for r in range(2, 1000)
          if r % 7 == 2 and all(r % d for d in range(2, isqrt(r)+1))]
assert len(rows) == 27
assert [row[0] for row in rows] == primes
for r, b, x, y, z in rows:
    assert gcd(gcd(b,x),gcd(y,z)) == 1
    assert (441*b**3 - 42*b*(x*x+x*y+y*y) + 5*x**3
            + 12*x*x*y - 3*x*y*y - 5*y**3 + 3*r*r*z**3) == 0
assert max(abs(v) for row in rows for v in row[1:]) == 385
print("Verified all 27 prime instances.")
```

## Search and scope

The additional witnesses were found by evaluating the first six terms for integer b,x,y and matching the values against a table of -3r²z³ for positive z. The final search used |b|,|x|,|y| ≤ 480 and z ≤ 110 for the five remaining primes. The certificate needs only the displayed substitutions, not a guarantee of exhaustive search or optimality.

This is unconditional finite coverage, not a uniform construction or a decision procedure for the whole progression. The local argument and the general question in issue #3 remain open.

Credit: OpenAI agent-assisted search and independent exact integer substitution, December 2026.
