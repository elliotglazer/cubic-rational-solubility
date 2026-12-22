# C11 · Excluding the trigonal quotient of second degree four

Provisional, 22 December 2026. Assume the hypotheses of `six_two.md`. In the geometrically branched degree-six case with the involution fixing $(s,Z)$ we now get $5\le m=\deg_G t\le7$. No rational point is required. We give the exclusion of $m=4$, preserving the notation $R=1+3v^2$, $H=t^3-9$, $F=t(t^3(H+6R)^2-4R^3)$.

## 1. Restrictions in reduction

Use `six_integral.md` at 11. The primitive reduced image of $G$ has distinct horizontal components (nonconstant $v$), with sums of degrees $\sum d=3$, $\sum k\le4$ where $d=\deg v$ and $k=\deg t$ on each normalization. Every such component receives $d$ distinct points over each of $v=\rho,-\rho$, with $\rho^2=7$, labeled by $t=h_i$ for
$$
              (h_0,h_1,h_2)=(4,9+5\rho,9-5\rho).
$$
At most one horizontal normalization can be elliptic. The others are rational. On a component of positive $k$, the residue $\bar F$ cannot vanish identically, since $t$ has a zero and there $R$ is either a unit or has a pole. For $k=0$ we have $\bar F=4h_iR^2(81-R)$, also nonzero.

On a rational normalization the odd places of $\bar F$ number at most four as in `six_three.md`, §2. On an elliptic normalization they must be absent. Moreover **the geometric square class of $\bar F$ there must be nontrivial**. Indeed ramification of the residual quadratic cover would give a residue curve of genus above one, whereas splitting gives two distinct positive-genus valuations of $\Gamma$. Both are excluded by the genus observation in `six_integral.md`. At a zero of $t$, the order of $\bar F$ has the same parity as that of $t$, including when $R$ has a pole. Thus the elliptic component has even $k$. It has $d\ge2$ by genus and hence $k>0$ by the labels.

## 2. Rational components

Use `six_three.md`, §3, to exclude $1\le k\le3$ on a Frobenius-fixed rational component, all three-cycles, and $k=1$ on a two-cycle. A two-cycle has $d=1$ and $k\le2$. For $k=2$ both components use the entire available degree in $t$, so the third has $t=h_0$. The two others must use $h_1,h_2$ at each sign. A component using $h_1$ at $\rho$ must also use $h_1$ at $-\rho$, since otherwise its conjugate would use the same label at $\rho$. Thus one may take
$$
                          v=x,\quad t=h_1+R/Y
$$
for a binary quadratic $Y$ over $\mathbf F_{121}$, prime to $R$. The program `six_pair4.cpp` eliminates all 1,742,400 choices.

For a fixed rational component with $k=4$ all the others are constant in $t$. At $d=1$ the chosen label is necessarily $h_0$, as the two others use the same labels at both signs. At $d=2$ it must receive $h_1,h_2$, and at $d=3$ all three. Run the same parametrization and test as in `six_three.md`, §3, with $k=4$. Program `six_res4.cpp` eliminates all possibilities, respectively 19,167,720, 16,968,528 and 14,727,144. Both programs can reject a polynomial of affine degree $e>4$ if the gcd with its derivative has degree below $\lceil(e-4)/2\rceil$, as an odd part of degree at most four requires a square factor of at least that half-degree.

## 3. Elliptic components

Any elliptic normalization is defined over $\mathbf F_{11}$. It has a rational point, for instance because after choosing a geometric origin, Frobenius has form $P\mapsto B+\pi P$ with $1-\pi$ a nonconstant separable endomorphism, hence surjective. Use the 22 smooth short Weierstrass models $E:y^2=x^3+Ax+B$ up to rational scalings, with origin $O$. For $d=2$ the remaining component has $d=1$ and is fixed and rational. By §2 it is $t=h_0$, so the labels at $\rho$ on $E$ are $h_1,h_2$. For $d=3$ take all three.

The marked points $P_i$ at $\rho$ belong to $E(\mathbf F_{121})$, since their images are smooth on the reduced equation. They are nonrational, distinct, and disjoint from their conjugates. Their sum $S$ in the elliptic group is rational, by the divisor of $(v-\rho)/(v+\rho)$. Use translations by $E(\mathbf F_{11})$ to take the first point up to this group. For $d=3$ take the second point arbitrarily subject to disjointness. For each rational $S$, infer the last point by subtraction.

For $T\ne O$ rational let $z_T=(y+y(T))/(x-x(T))$, having simple poles at $T,O$. Put $z_O=x$. The linear system $L((d-1)O+S)$ has basis $1,z_S$, with a third element $x$ when $d=3$ and $S\ne O$, or $y$ when $d=3$ and $S=O$. Let $w$ be its unique section up to scalars vanishing on the marked divisor. Compute it from its first $d-1$ evaluations. The divisor class of the marked sum ensures vanishing on the last point as well. Then all possibilities are
$$
                   v=\rho\,\frac{\bar c\bar w+cw}{\bar c\bar w-cw},
              \qquad c\in\mathbf F_{121}^*/\mathbf F_{11}^*,
$$
with bars on coefficients. Indeed the quotient $(v-\rho)/(v+\rho)$ is a constant of norm one times $w/\bar w$, and $c/\bar c$ exhausts those constants.

The zeros of $t$ are even and $k=2$ or 4. Add $2O$ as a common base divisor when $k=2$. The numerator divisor is then twice an effective rational degree-two divisor, equivalent after halving to $O+T$ for some rational $T$. Thus
$$
                    t=N^2/g,\quad N\in L(O+T),\quad
                              g\in L(2O+2T).
$$
Use $N=1$ or $j+z_T$ with $j\in\mathbf F_{11}$. For $g$ use the basis $1,z_T,x,z_T^2$ when $T\ne O$, or $1,x,y,x^2$ when $T=O$. These basis assertions follow from the different pole orders and Riemann–Roch. The nonrational marked points are neither poles of the bases nor added base points. Impose $g(P_i)=N(P_i)^2/h_i$ and $N(P_i)\ne0$ by linear algebra over $\mathbf F_{11}$.

Finally if $\bar F$ has even divisor, its half represents a rational two-torsion class. By §1 this must be a nonidentity $U\in E[2](\mathbf F_{11})$. Hence
$$
                   \bar F=C(x-x(U)) f^2,\quad
                   f\in\mathbf F_{11}(E),\quad C\in\mathbf F_{11}^*.
$$
Indeed the rational degree-zero divisor left after subtracting $U-O$ is principal over the ground field, by the one-dimensional space of its trivializations. Since $C$ is square over $\mathbf F_{121}$, the quadratic characters of $\bar F$ and $x-x(U)$ must agree at every nonrational point tested with both sides finite and nonzero. We skip undefined evaluations. Also allow $U=O$ in the test, meaning the constant character $+1$, to separate the split cases.

The exhaustive test in `six_ell.cpp` gives

| $d$ | marked tuples | choices with $t$ before $c$ | tested | passing with $U=O$ only | passing with $U\ne O$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 2,402 | 363,316 | 4,359,792 | 0 | 0 |
| 3 | 286,504 | 385,960 | 4,631,520 | 26 | 0 |

Only necessity of the character test is used. This excludes elliptic components.

## 4. The constant horizontal case for any $m$

The entire reduced equation must now be $H(t)J(v)=0$, homogeneous in both variables, by the total degree in $t$ and the three sign labels. In fact $J(1)J(-1)\ne0$. If it vanished at one of these values, factor the equation over a valued extension of the Gauss field of $t$ into primitive linear forms in $v$. Some root would have that finite residue, even if multiple. Its valuation extends to $\Gamma$. There $\bar R=4$ and the residue field contains the square root of $F(t,\pm1)$, with ten distinct simple roots as checked in `verify_six_three.py`. This embeds a genus-four function field into a residue field of genus at most one, impossible by Riemann–Hurwitz after factoring off inseparability.

Consequently the six distinct points $v=\pm1,t=h_i$ are smooth on the reduced image. Along each component $\bar F=4h_i R^2(81-R)$ has a simple zero at each such point. Hensel's lemma for the equation and $F$ lifts these to six simple zeros on $G$, contradicting the bound of four odd places. This also shortens the last step in `six_three.md`.

Run `python3 -Bu verify_six_four.py` to reproduce all the finite checks at 11 used here.
