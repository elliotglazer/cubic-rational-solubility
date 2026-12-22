# A finite point search on seven explicit cubic surfaces

These computations concern the [explicit model](../C10/compact.py) at seven rational parameters from [the local investigation](../C26/result.md). They test a height in specified coordinates. No bound on the least rational point is assumed.

| Parameter | Max norm tested on the transformed primitive vector | Nonzero solutions found |
|---|---:|---:|
| $-57/64$ | 254 | 0 |
| $-24/73$ | 254 | 0 |
| $-72/163$ | 254 | 0 |
| $-192/73$ | 254 | 0 |
| $-513/325$ | 254 | 0 |
| $-171/919$ | 254 | 0 |
| $8/279$ | 254 | 0 |

**Coordinates.** For $u=A/B$ apply the integral model of [forms.py](../C26/forms.py) and then the corresponding invertible integer matrix $T$ listed in [maps.txt](maps.txt). Each row lists $A,B,\det T,T$. Thus the input to the original polynomial is $\operatorname{diag}(B,B^3,1,B^3)T(x,y,z,w)^t$. Remove common content. The [coefficients](forms.txt) after $A,B$ are in descending lexicographic order with $x$ first. The [reduction routine](reduceforms.py) tries congruence sublattices on which the polynomial acquires content and shortens the basis in a weighted Euclidean metric. Only the invertibility and the resulting explicit substitution are needed. There is no minimality assertion.

**Exhaustion.** The box $[-254,254]$ is a complete residue system modulo $509$, a prime. The leading coefficient of $w^3$ is nonzero on every model, so the first three entries of a nonzero solution cannot all vanish. Normalize the first nonzero of them to one modulo 509. For each normalized triple the [test](box.cpp) enumerates every fourth residue by finite differences of a cubic, then tries all 254 nonzero scales up to overall sign. It evaluates the resulting signed representative over the integers. In particular one loop covers $254(509^2+509+1)=65{,}936{,}114$ distinct triples up to sign. Each coefficient is below $2^{42}$ in absolute value. The sum of the absolute monomial bounds is below $20\cdot2^{42}\cdot509^3$, within signed 128-bit arithmetic. The [counts](search.txt) include nonprimitive vectors. As a check on enumeration, [two diagonal forms](selftest.py) give exactly 400602 and 1860 nonzero solutions up to sign by independent pair counting.

Run from this directory with Python 3.9 or newer and a C++17 compiler supporting signed 128-bit integers.

```sh
python3 -B forms_out.py --maps | diff - maps.txt
python3 -B forms_out.py | diff - forms.txt
clang++ -O3 -std=c++17 box.cpp -o box
./box < forms.txt | diff - search.txt
python3 -B selftest.py
```

The finite exclusion concerns these seven transformed equations only. Every one of the seven global questions remains open here.
