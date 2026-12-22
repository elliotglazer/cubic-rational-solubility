# C11 · Degree twelve, reduction to five residual families

Provisional continuation of `all_constant.md` and `degree9.md`, 22 December 2026. As there, assume a genus-at-most-one normalization with a rational point, a nonconstant parameter $s$ of degree 12 and a geometrically constant nontrivial cubic character. Work on the signed model $S$, its cyclic cover $q:T\to S$ with deck element $\sigma$, and their smooth models at a prime $p$ ramifying in the constant cubic field. In particular $p\equiv1\pmod3$, 3 is a cube modulo $p$, and $p\ge61$. A smaller image degree dividing 12 is excluded by the earlier work **provided the character on the image is constant**. More generally the only smaller image degree above four is six. Its map from our degree-twelve source has degree two, so the cubic character there must be geometrically constant by the norm, and the degree-six exclusion applies. Write $\Gamma$ also for the image curve. The surface meets the hypotheses of the preceding memos. As there,
$$
   \Gamma_*=3\Delta+V_*,\qquad
   [\Gamma-12O]=3l,\qquad[\Delta-4O]=l+3zH
$$
with $V_*$ vertical effective, $l$ integral in the ordered signed rational basis $(U,V,B_0,B_1)$, and $z=0,1,-1$. The three eigenspaces on the characteristic-zero generic fibre have classes $4O+l+3zH$ for the same three choices of $z$.

**Result.** Up to hyperelliptic conjugation, the only possibilities left by this memo are
$$
       \Delta\in |4O|,\qquad\text{or}\qquad
       \Delta=D+B,
$$
where $B$ is an irreducible rational hyperelliptic pair and
$$
 D=S_{01}+S_{02}\quad\text{or}\quad
 D=S_{+,j}+S_{-,-j}\quad(j=0,1,2).
$$
The corresponding classes are $0$, $V$ or one of $B_0,B_1,2U+2V-B_0-B_1$. For the pairs one has $1\le B.O\le4$, with upper bound three if $B$ meets $H_O$. The case $2S_{00}+B$ will be explicitly tested and discarded. All finite tests use integer or exact Eisenstein arithmetic. No inference about arbitrary degree follows from these degree-twelve tests alone.

## 1. The intersection test and expressions

Use the numerical consequence of `all_constant.md`. The program `python3 -B nine.py 4` gives `twelve.txt`. Before the final intersection tests this gives 3,093 vectors up to negation, 7,479 profiles. Afterwards there are 14,451 combinations, 259 distinct vectors $l$. For each of the $259\cdot 3$ degree-four classes use the expression in `nine_w.rep`, recording signed multiplicities of the nine sections in row order and finally of $\widehat P$. A negative sign means the hyperelliptic conjugate. Row sums in the Jacobian are $\pi^*(R+iP)$ with $i=0,1,-1$ and $\pi^*P=3H$. The sum of the absolute values is called the length $m$ here. There are no opposite pairs in an expression. A length $m\le4$ therefore gives the indicated sections and $4-m$ copies of $O$, with arbitrary variation of the pairs $2O$ in their hyperelliptic pencil. Length three or four gives a unique effective divisor.

Use `python3 -B twelve_w.py` to test whether a length $m\ge6$ class is already effective in degree three. This is exactly the determinant criterion of `degree9.md`, §3. For $m=5$ a polynomial of degree at most four in $Z$ cannot vanish at the five signed points with their required multiplicities, since there are no opposite pairs. The only long expressions not excluded in degree three have $l=(2,2,0,0)$, all $z$. Treat them directly in §3. Thus for all other long expressions the degree-four divisor is unique and misses $O$ on the generic fibre. Indeed any degree-four divisor with two independent sections, including one with a hyperelliptic pair, could be made to pass through $O$.

For economy `python3 -B twelve.py` replaces each expression by a shortest representative among the row shifts tested in that script, using $9H=0$ and the same row relations. It then takes symmetries of the expression. These preserve the horizontal degree in $s$, degree of $Z$ and component genera. They are $Z\mapsto\zeta Z$, the hyperelliptic involution, the reflection $(s,Z,W)\mapsto(-s,-Z,-W)$ interchanging the signed rows and negating $H$, and conjugating $\zeta$. The last operation merely allows the opposite embedding at $p$, since all tests use norms or cover both embeddings. The search for short expressions need not be globally optimal. The script `twelve_short.py` verifies that the lengths used there agree with these minima. There are 330 representative tuples, with 291 of length at least five written as `twelve.in` in the indicated order. Tuple indices in what follows are zero-based.

## 2. Testing 289 projected quartics

For a long expression let $D_m$ be its effective signed sum. In $L((m+4)O)$ the basis of monomials $Z^a,WZ^b$ has size $m+1$, where $2a\le m+4$, $9+2b\le m+4$. Interpolate a nonzero function $A(Z)+B(Z)W$ vanishing on $D_m$, with coefficients polynomials in $s$. The remaining four zeros give the **hyperelliptic conjugate** of the degree-four representative. Since $Z$ is unchanged by conjugation the projected quartic is therefore proportional over the parameter field to
$$
       Q(Z)=\frac{A(Z)^2-F(Z)B(Z)^2}{\prod_{D_m}(Z-Z_i)},
\qquad F=( (1-s^2)^3-3(s^2+2)s Z^3)^2+4s^3 Z^9.
$$
Here and below this notation allows an overall rational-function factor to clear denominators or contents. Tuples 43 and 57 are handled separately.

Reproduce the data and verify them as follows.

```
c++ -std=c++17 -O3 twelve.cpp -o twelve
python3 -B twelve_reconstruct.py 81 89
python3 -B twelve_exact.py
python3 -B twelve_minors.py h
python3 -B twelve_minors.py d
```

The first two commands produce `twelve_rec.dat` by interpolation and coefficient reconstruction. The last three prove the identities and rank assertions independently of the reconstruction method. Logs are `twelve_exact.txt`, `twelve_height.txt` and `twelve_disc.txt`. The following bounds justify the exact evaluations. With coefficient degrees at most $D$ in the function, the signed point values of the $r$-th derivative in the vector field of `degree9.md`, after multiplying by $s^{8+5r}$ on the first row, have degree at most $D+10+8+11r$. The denominator weights are 1 and 3 for $Z,W$, rising by at most five per derivative, and the growth degrees at infinity are 1 and 5, rising by at most six by the formula for $F'$. The initial growth weight of every monomial in use is at most ten. The projected identity is cross-multiplied by the two leading coefficients in $Z$ and by $s^{m_0}$ where $m_0$ is the absolute length of row zero. Its degree in $s$ is at most $2D+h+m_0+\max(12,m+3)$ with $h$ the coefficient degree of $Q$. The script samples strictly more than these bounds. For all 289 interpolants, the coefficient tuple of the function and the coefficient $[Z^4]Q$ are nonzero after reduction, by gcd of coefficient norms. The only extra prime after stripping primes below 61 is 79, where $3^{26}\equiv23$. In particular the verification survives either embedding at every prime under consideration.

**Height test.** Let $D_Z=2O+F_\infty+E_0+H_O$ be the polar divisor of $Z$, from the model in `paper/signeddegrees.tex`. By the support of $V_*$ in `degree9.md`, §4, one has $V_*.D_Z\ge0$. In particular $H_O.D_Z=2+1-3=0$. Hence the total degree of the function $Z$ on the degree-four cycle is at most
$$
           \Gamma.D_Z/3=2i+4+e/3+h_O/3\le14 .
$$
For the last inequality use the profiles $e+h+2v=4$, $\beta=3(i-j+h+v)+2e\le12$, $i+2j\le10$, $h_O=3h$. Cancelling common factors of the five homogeneous coefficient forms of $Q$ gives a primitive tuple whose degree equals this degree of $Z$. This follows by taking closures of the individual equations in $\mathbf P^1_s\times\mathbf P^1_Z$ and counting preimages of a generic $Z$, with multiplicity and including degrees of the maps to these images.

For $h>14$ multiply each coefficient form by the $k+1$ monomials of degree $k$. Their span has dimension at most $k+15$ after reduction because of the required common factor. The code takes exact minors of size $k+16$. It uses modular pivots and fixed permutations only to choose the minors. Taking gcds of the resulting norms and removing inadmissible small primes excludes every remaining prime for each of these 226 quartics, using $k=3$ for 224 and $k=4$ for two.

**Discriminant test.** Every horizontal component of $\Delta$ must have rational normalization. The argument for $B$ in `nine_zero.md`, §1, works for any horizontal component. A genus-one component has either a ramified lift of higher genus, three positive-genus components, or a connected free unramified lift incompatible with the fixed point on the unique positive-genus component of the source. For a projected quartic with nonzero discriminant, all projected components therefore also have rational normalization. The separable degree-four algebra over $k(s)$ is tame at $p\ge61$. By Hurwitz the sum of all ramification contributions is at most six. In particular at most six places can have odd discriminant valuation, since the algebra is split locally over geometric residue constants at every unramified place and basis changes contribute squares.

Use the binary quartic discriminant multiplied by 27, computed as $4I^3-J^2$. Remove only even powers at $s=0,1,-1$, before reduction, and call the resulting polynomial $f$ of degree $N$. After reduction it must have at most $\lfloor(N+6)/2\rfloor$ distinct finite roots, unless identically zero. This bound also allows degree drops. The coefficient matrix of
$$
       \frac{f(X) f'(Y)-f(Y)f'(X)}{X-Y}
$$
has rank at most this number, including the zero polynomial. Indeed the common factor $\gcd(f,f')$ factors out in both variables and the degree of the remaining $f/\gcd(f,f')$ is at most its number of distinct roots. The same minor and gcd procedure excludes 59 of the 63 quartics here. Only indices 1, 13, 95 and 107 escape this test.

## 3. The doubled elliptic section

The last four indices and 43, 57 of §2 have horizontal class represented by the sum of $\pi^*(-2R-iP)$ and one of $O,S_{02},\iota S_{00}$, with $i=0,1$. This follows by subtracting the two full rows of negative sign in `twelve_double.txt`. For the abscissa on the elliptic quotient the tangent formulas give
$$
 \frac{X(2R)}s=\frac{(1-s^2)^3(1-3s^2+9s^4)}{4s^3(1+3s^2)^2},\qquad
 \frac{X(2R+P)}s=\frac{2(s-1)^3(1+3s+6s^2+9s^3+9s^4)}{(1-3s+3s^2)^2}.
$$
Double $R$ or $R-P$ using $m=(3X^2+3(s^2+2)Y)/W$ and $X'=m^2-3(s^2+2)m-2X$. The script `python3 -B twelve_double.py` verifies both rational identities by integer sampling after clearing denominators, of degrees less than 32, and the separability and disjointness of the factors by the Bezout matrix. Each cubic pullback has exactly six nontrivial branch places, the four simple numerator roots and two double denominator roots. Thus it has genus four. The resulting degree-four divisor, also in the two cases containing $O$, contains no hyperelliptic pair, since the three pullback points have distinct $Z$ values and the pullback is irreducible. Its linear system is therefore a singleton. This excludes all six tuples.

## 4. Residual section sums of length three or four

Use `python3 -B twelve_short.py` with transcript `twelve_short.txt`. For an expression of length three include one extra $O$. In the order $O,+,-$ for the zero arms, and outer, plus, minus at the signs with the comparison convention of `degree9.md`, §4, the contributions of a positive section are as follows.

| Section | Arm | At $1$ | At $-1$ after interchange |
|---|---|---|---|
| $O$ | $O$ | outer | outer |
| $\widehat P$ | $+$ | $+$ | $-$ |
| $S_{0j}$ | $O$ | $-$ | $-$ |
| $S_{+j}$ | $+$ | outer | $+$ |
| $S_{-j}$ | $-$ | $+$ | outer |

Hyperelliptic conjugation interchanges plus and minus in all columns. Only the nine signed sections meet inserted components at infinity, with their indicated column index. No signed section meets $O,\widehat{\pm P}$, by the charts, and the latter three are pairwise disjoint of square $-1$ using the divisor of $Z$.

Apply the rule (4) of `degree9.md`, §4. There are no characteristic-zero chain intersections. The difference with the endpoint profile of $3\Delta$ is zero at one sign and must require a positive inner coefficient divisible by three at the other, to meet the fixed locus. At zero the arm corrections are the arm counts of $\Delta$ less $(h,v,v)$, by the three squares $-3$. At infinity their counterparts are half the difference of the counts for $3\Delta$ and $\Gamma$. Keep only integral nonnegative corrections and the prescribed intersections with $O,\widehat{\pm P}$, taking account of the additional inner coefficient at the appropriate sign.

Eight rows survive. All have $e=3,h=1,v=0,i=0,j=1,\beta=6$ and $l$ among
$$
             (0,1,0,-1),\quad(2,1,-1,-1),\quad(0,1,-1,0).
$$
For each, the two degree-four horizontal representatives at $z=\pm1$ have a common section $S_{00}$ or its conjugate. Thus a nonzero eigensection for $z=0$ must also occur in characteristic zero, or that section on the cover would be a fixed horizontal part of the integral lift. The degree-four representative $D_0$ at $z=0$ is a section sum missing $O$ and meeting $H_O$ twice, directly by `nine_w.rep(l,0)`.

The eigensection is a section of the global line bundle of a lift on $T$, as one takes the character projections under the global linearization of `degree9.md`, §1. Its effective divisor pushes forward to one linearly equivalent to $\Gamma$, with horizontal part $3D_0$. The vertical part cannot contain $H_O$ since its intersection with $O$ must be zero and $D_0.O=0$. Consequently the intersection with $H_O$ is at least six, contrary to $\Gamma.H_O=3$. This discards all eight rows.

## 5. Hyperelliptic pairs

The expressions of length at most two are the seven vectors at the start of `twelve_short.txt`, all with $z=0$. The vector $U$ is excluded immediately. At $z=\pm1$ its divisors are $S_{00}+3\widehat{\pm P}$ and at zero every representative contains $S_{00}$ as well. Thus the lift would have a fixed section. The zero vector gives the separate problem of $|4O|$. All remaining expressions give a degree-two signed sum $D$ as stated above or $2S_{00}$, together with a hyperelliptic pair $B$.

The two fixed signed sections have identical sign profiles after interchange. Apply `nine_zero.md`, §1 to $B$, subtracting those fixed horizontal contributions at each sign. In particular there is no inner vertical component. The pair must meet the inner region at both signs, and meet a chain at at least one sign. Its normalization is rational and the pair is irreducible. At zero it meets either $H_O$ twice ($r_0=1$) or the signed arms once each ($r_0=0$). Write $w$ for its inserted-component counts at infinity. Either all are zero or one is two, since its points are paired by hyperelliptic conjugation, including a double point with multiplicities.

For the check `python3 -B twelve_pair.py` with log `twelve_pair.txt`, at each sign add $(0,1,1)$ to the signed-section counts and multiply by three for the endpoint profile of $\Gamma$. At zero add $(2r_0,1-r_0,1-r_0)$ to the signed counts and subtract $(h,v,v)$ for the vertical corrections $c$. Then $b=B.O=i-c_O/3$ is integral and $c\ge0$. As in `nine_zero.md`, §1, $b$ is the degree of the rational function $t(r)$ on the pair, $r=1/s$. Degree zero with a chain contact is impossible there by the four branches of the lift. Check nonnegative integral corrections at infinity as in §4, adding $w$ to the counts for $D$. No rows survive with $D=2S_{00}$. The bounds $1\le b\le4-r_0$ hold in all rows. The $r_0=0$ rows have $b\ge2$. This proves the reduction, leaving the zero vector and the four choices of $D$.
