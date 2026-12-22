# C11 · Branched degree six has no trigonal quotient

Provisional result, 22 December 2026. This memo uses the height and branch assertions of `paper/signeddegrees.tex`, the model in `paper/signedmodel.tex`, and the local and finite lemmas in this folder. In particular the result does not depend on my proposed degree-five theorem.

**Claim.** Let $\Gamma$ be a smooth geometrically integral projective curve over $\mathbf Q$ of genus at most one satisfying the signed model in the rational form of Theorem (signeddegrees:main), with $d=\deg s=6$. If the character of $Y$ is geometrically ramified, then $(s,Z)$ generates $E(\Gamma)$ over $E=\mathbf Q(\zeta_3)$. No rational point or assumption about elliptic rank is required.

The same paper already implies that the full signed coordinates generate the curve in this case. Indeed any proper image has degree over $s$ at most three, and ramification upstairs implies ramification on the image. Its normalization has genus at most one by Hurwitz. Thus if $(s,Z)$ do not generate, they give the quadratic quotient by negating $W$. We exclude this possibility.

## 1. Height and multiplicity

Use §1 of `six_two.md`. On the quotient $G$, the functions $v=1/(3u)$ and $t=D/(sZ)$ are defined over $\mathbf Q$, generate the function field, and have degrees $3,m$ with $2\le m\le7$. Above each sign $R=1+3v^2=0$, the three distinct values $t^3=9$ occur simply over $v$. Above them $\Gamma$ has twelve geometric branches of the cubic character in total, since the involution inverts its class and fixes no branch. Write $F=t(t^3(t^3+6R-9)^2-4R^3)$ for the geometric square class defining $\Gamma/G$.

Write $h$ for the degree on $G$ of the common part of the pole divisors of $v,t$. Then
$$
                            3m-2h\le15.                           \tag{1}
$$
Here is a direct verification covering all pole multiplicities. In the notation of `paper/signeddegrees.tex`, §4, one has $b'=12$, since all the sign points are on the inner components or chains and each lies simply over the sign. Therefore $I=m$. At a point of $\Gamma$ over $s=0$ use $A,B,C$ for the local intersections with $E_0,H_O,H_++H_-$, and $i,j$ for those with $O,\widehat P+\widehat{-P}$. By the fibre and divisor formulas,
$$
 e=\operatorname{ord}(s)=3A+B+C,\qquad
 f=-\operatorname{ord}(t)=2A+C+j-2i.
$$
If $i>0$ only $B$ occurs among the vertical terms, while $j>0$ allows only $C$. These are the section charts in (signeddegrees:s1). Thus in all cases $A+B=e-\min(e,\max(0,f))$. Sum and use pullback of the two pole divisors under the quadratic map to obtain $e_0+h_O=6-2h$. Now $I_*=3I+6+e_0+h_O-b'=3m-2h$, and (signeddegrees:eq5) gives (1).

The multiplicity of the image in $\mathbf P^1_v\times\mathbf P^1_t$ at $(\infty,\infty)$ is $h$. Indeed intersect locally with a generic line in the coordinates $1/v,1/t$. Each branch contributes the minimum of the two pole orders by pullback to the normalization. This multiplicity can only increase in reduction, since coefficients of lower total degree vanish.

## 2. All reductions to be tested

Use the integrality and genus lemmas of `six_integral.md` at 11. As in `six_four.md`, §1, every horizontal normalization has genus zero or one and degree $d_v\in\{1,2,3\}$ over $v$, with $d_v$ of the three marked labels at each sign. Write $k=\deg t$ there. The sums of $d_v$ and $k$ are three and at most $m$, respectively. Vertical components have constant $v$ and their total multiplicity is $m-\sum k$. On a rational horizontal component $\bar F$ has at most four odd places. On an elliptic one the geometric square class is nontrivial and has no odd places. This forces even $k$ on that component, with $d_v\ge2$ and $k>0$. For odd $m$, $G$ is rational by `six_three.md`, §1, so every horizontal component is rational.

In what follows a fixed component means one fixed by Frobenius. A two-cycle is a pair of conjugate components, both necessarily rational of $d_v=1$. Three-cycles are excluded in `six_three.md`, §3. Use $h_0,h_1,h_2$ for the labels of `six_four.md`.

* A fixed rational component cannot have $1\le k\le3$, and a two-cycle cannot have $k=1$, by `six_three.md`, §3.
* A fixed elliptic component cannot have $k=2$ or 4. For $d_v=3$ this is precisely the elliptic test of `six_four.md`. For $d_v=2$ and labels $h_1,h_2$ at $\rho$ the same test applies. For $d_v=2$ and either remaining pair of labels run `six_ell.cpp extra` with the two ordered alternatives $h_0,h_1$ and $h_0,h_2$. All 7,980,384 systems fail. This also covers coexistence of an elliptic component of $k=2$ with a rational one of $k=4$.
* Thus a two-cycle with $k\ge2$ leaves a fixed component of $d_v=1$, $k\le3$, hence the constant $h_0$. The two-cycle at $k=2$ is excluded by `six_four.md`, §2. A fixed component of $k\ge4$ has only constant horizontal companions. It receives $h_0$ when $d_v=1$, $h_1,h_2$ when $d_v=2$, or all three labels when $d_v=3$. The exclusions of fixed rational components at $k=4,5$ in `six_four.md` and `six_five.md` apply.
* If all the horizontal components have $k=0$, apply `six_four.md`, §4. This last argument and the previous bullets already suffice for $m\le5$. In particular the separate proof at 23 in `six_two.md` is unnecessary.

Only $m=6,7$ remain. Then $h\ge m-4$ by (1) and integrality. A single fixed component with $k\ge6$ must contribute at least $k-4$ to the multiplicity at $(\infty,\infty)$, since constant horizontal companions contribute zero and vertical components contribute at most $m-k$. In particular $d_v\ge k-4$. For a two-cycle with $k=3$ the combined contribution must be at least two, so both components have a common pole of $v,t$.

## 3. The last conjugate pair

The component through $(\rho,h_1)$ also contains $(-\rho,h_1)$ as in `six_four.md`, §2. Use $v=x$ and $t=X/Y$, with $X$ monic cubic and $\deg Y\le2$ due to the required common pole. Over $\mathbf F_{121}$ take all monic $X$ prime to $R$ and
$$
              Y=(X\bmod R)/h_1+cR,\qquad c\in\mathbf F_{121}.
$$
Use the factor $P$ of `six_five.md`, §1. For squarefree $X$ it has odd-part degree at most one. Thus at all finite parameters in $\mathbf F_{121}$ with $P\ne0$ its quadratic character must be that of one linear binary form times a common sign, allowing either scalar class over $\mathbf F_{121}$. These masks eliminate 209,116,919 choices. For the remaining 1,713,481 choices omit the masks and require coprimality and the gcd degree test of `six_four.md`, §2, applied to $XP$. None survives. See `six_pair6.cpp`.

## 4. Fixed rational components of degree six or seven in $t$

Use §1 of `six_five.md` with $k$ replacing five, $d_v$ replacing the component degree, and $\deg P=9k+6d_v$. In particular $X,P$ are coprime binary forms. Enumerate
$$
               X=U B^2,\quad \deg U=s\le4,\qquad
               \deg B=(k-s)/2,
$$
with $U$ squarefree and both forms projective. The projective counts before the sign test are $1,464,16,093,174,240$ for $(k,s)=(6,0),(6,2),(6,4)$ and $17,568,175,560$ for $(7,1),(7,3)$.

Take the marked parameters and $v=V/W$ as in `six_three.md`, §3. For $(d_v,k)=(2,6)$ or $(3,7)$ the denominator $W$ divides $Y$, counting homogeneous degrees. For $(3,6)$ a common pole divisor of degree at least two implies either that a rational quadratic divisor $D_0$ of $W$ divides $Y$ or that $W$ is an irreducible cubic and divides $Y$ in full. In the first two degree pairs set $D_0=W$, and in the irreducible cubic case do likewise. Otherwise enumerate the quadratic divisors by removing each possible rational linear factor of $W$, including one at infinity. Solve
$$
                 Y=D_0 y,\qquad
                 y(x_i)=X(x_i)/(h_i D_0(x_i))
$$
for a quartic $y$, or a cubic in the irreducible cubic case. These are $2d_v$ scalar interpolation equations, with up to two compatibility conditions and at most one free coefficient. Discard $X(x_i)=0$.

Test $P$ by the character masks of `six_five.md`, §2, allowing every projective form of degree $4-s$ over $\mathbf F_{11}$. The choice $s=4$ just requires square values wherever $P\ne0$. The counts in `six_res67.cpp` are

| $d_v$ | $k$ | divisor used | trials by increasing $s$ | mask survivors |
|---:|---:|---|---|---:|
| 2 | 6 | all $W$ | 1,710,720 / 18,519,732 / 203,589,936 | 0 |
| 3 | 6 | quadratic | 1,507,586 / 15,972,536 / 176,852,950 | 0 |
| 3 | 6 | irreducible cubic | 46,098 / 491,188 / 5,460,562 | 0 |
| 3 | 7 | all $W$ | 17,854,755 / 173,739,306 | 4 |

For the four survivors, `six_survive.py` computes the odd parts of $XP$ by gcd recursion, including the parity at infinity. Each has 52 odd places.

## 5. Fixed elliptic components of degree six in $t$

Here $m=6$. Retain the 22 elliptic models, Frobenius-marked tuples $P_i$, sum $S$, sections $w$, constants $c$, and notation $z_T$ of `six_four.md`, §3. Write
$$
 B_j(A)=L((j-1)O+A),\qquad
             b=(\bar c\bar w-cw)/\rho \in B_{d_v}(S).
$$
This section cuts out precisely the pole divisor of $v$. For $A\ne O$ take bases $1,z_A,x$ and $1,z_A,x,y$ of $B_3(A),B_4(A)$. At $A=O$ take $1,x,y$ and $1,x,y,x^2$. Since the zeros of $t$ are even, we may write
$$
                    t=N^2/g,\qquad
           N\in B_3(T),\qquad g\in L(4O+2T)
$$
for a rational point $T$. Indeed the half zero divisor has degree three and rational class $2O+T$. Take all 133 projective $N$ in each basis.

The denominator $g$ must contain an effective divisor of degree at least two in common with $b$. The following cases exhaust this condition.

* For $d_v=2$ take all $c$ and share the entire divisor of $b$.
* For $d_v=3$ and a shared rational divisor of degree two, let $U$ be the remaining degree-one point in the divisor of $b$. Enumerate $U\in E(\mathbf F_{11})$. The class of $c$ is uniquely determined by $cw(U)\in\mathbf F_{11}^*$, where evaluation uses a rational trivialization. No rational point is a zero of the section $w$. In coordinates the basis of $B_3(S)$ evaluates at $O$ to $(0,0,1)$, at $S\ne O$ to $(0,1,0)$ and at $-S\ne S$ by replacing $z_S$ with $(3x(S)^2+A)/(2y(-S))$ for the model $y^2=x^3+Ax+B$.
* For $d_v=3$ and $c$ missed by this enumeration, $b$ cuts out an irreducible degree-three divisor. Share it in full.

To evaluate the remaining linear conditions on $g$, let $\ell(U,V)$ be the line quotient with divisor $(U)+(V)-(U+V)-(O)$, using a tangent for coincident points, the vertical line for opposite points, and 1 if either point is $O$. Set $U=O$ in the first and third cases above. Put
$$
  J=2T-S,\quad A'=J+U,\qquad
  a=\frac{\ell(T,T)\ell(J,U)}{\ell(S,J)} .
$$
Then necessarily
$$
                        g=b f/a,
\quad f\in B_4(A')
$$
in the first two cases and $f\in B_3(A')$ in the third. Indeed $\operatorname{div}a=2(T)-(S)+(U)-(A')-(O)$. Subtract the prescribed common pole divisor from $4(O)+2(T)$ and use this formula. The remaining degree is four or three as asserted. All line quotients have zeros and poles only at rational points.

For each $N$ nonzero at the marked points solve
$$
                 f(P_i)=\frac{a(P_i)N(P_i)^2}{h_i b(P_i)}.
$$
These give $2d_v$ linear equations on $f$ over $\mathbf F_{11}$. The program solves simultaneously for the six quadratic monomials in the three coordinates of $N$. Any residual row is a homogeneous quadratic condition on the 133 projective choices, tested by its precomputed mask. For every permitted solution check the quadratic character of $\bar F$ at all nonrational points of $E(\mathbf F_{121})$ as in `six_four.md`, §3, now requiring a nonzero rational two-torsion class. Models without one are excluded from the outset. We skip undefined evaluations or zeros. The exhaustive test in `six_ell6.cpp` gives

| $d_v$ | marked tuples on all models | tuples on eligible models | matrices | systems tested | survivors |
|---:|---:|---:|---:|---:|---:|
| 2 | 2,402 | 1,522 | 219,168 | 28,881,948 | 0 |
| 3 | 286,504 | 183,096 | 34,931,808 | 30,433,832 | 0 |

This excludes the last component and proves the claim subject to the stated inputs and finite checks. Run `python3 -Bu verify_six_trigonal.py` for all the tests, including the redundant degree-two calculation at 23. The new cases alone run in `verify_six_finish.py`. The arithmetic evidence is exact, but the genus, specialization and finite enumeration arguments should receive independent review.
