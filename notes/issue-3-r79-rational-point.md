# An exact rational point at r = 79 (issue #3)

For the family in [issue #3](https://github.com/elliotglazer/cubic-rational-solubility/issues/3), the equation is

$$441b^3-42b(x^2+xy+y^2)+5x^3+12x^2y-3xy^2-5y^3+3r^2z^3=0.$$

For $r=79$, a primitive integral point is $(b,x,y,z)=(-94,98,239,15)$. Direct substitution gives

$$-366287544+355900356+4705960+27544272-16793574-68259595+63190125=0.$$

The following Python 3 check uses exact integer arithmetic and needs no external packages:

```python
from math import gcd

r, b, x, y, z = 79, -94, 98, 239, 15
terms = (
    441*b**3, -42*b*(x*x+x*y+y*y), 5*x**3,
    12*x*x*y, -3*x*y*y, -5*y**3, 3*r*r*z**3,
)
assert r % 7 == 2
assert gcd(gcd(b,x),gcd(y,z)) == 1
assert sum(terms) == 0
```

This answers the individual instance unconditionally. It does not establish a uniform construction, certify the local argument or give a decision procedure for the progression. No claim of minimum height is made.

Credit: OpenAI agent-assisted search and independent exact integer substitution, 24 December 2026.
