# Two explicit tangent families for the additive elliptic projections

This independent approach to the additive Hesse family constructs explicit points on the two elliptic factors and on the genus-two Jacobian of [A10](additive.tex). Over infinitely many quintic fields these points have the prescribed first readings. A different construction over fields of degree seven also matches two higher entries. The final comparison reduces to two explicit membership conditions on first Kummer images. The constructions use no rank parity or finiteness hypothesis. Proving those last membership conditions simultaneously remains open.

Take $a\in\mathbf Q^\times$, $a\ne\pm3$, write $\ell^2=-3$, $\zeta=(-1+\ell)/2$, and set
$$
 H=a^2+27,\quad D=2aH,\quad \Theta=\frac{a+3\ell}{a-3\ell},
 \qquad r_1=\frac{(a+3)^3}{27},\qquad r_2=\frac{(3-a)^3}{27}.
$$
We work in the non-elementary cases with $D$ and $\Theta$ independent modulo cubes over $K=\mathbf Q(\zeta)$. The notation is that of [V2](wild.tex), [E1](elliptic-input.tex) and [R](rank-input.tex). Write $E(U):Y(Y+U)=X^3$, and let $F_T$ be the Jacobian of
$$
             T X^3=(z-r_1)(z-r_2)/z .
$$
Here a first reading means the Kummer class for the first isogeny given by the deck difference $\lambda=\sigma-\sigma^2$ in V2. An odd class is read on rational points. An additive one is read on points that change sign under quadratic conjugation. A class is called genuine when it comes from an actual point. The elliptic reading is the ordinate $Y$ modulo cubes, regularized at its zeros and poles. The two odd readings on $F_T$ are $z$ and $(z-r_1)/(z-r_2)$, evaluated on degree-zero divisors. Use the common pair of parameters
$$
           S=D M^3-A^3,\qquad T=D S .
$$
On the first elliptic we have the point
$$
                  P=(D M A,D A^3)\in E(T)
$$
of reading $D$. If $D,T$ are independent modulo cubes this point has infinite order by the torsion argument of R2. Multiplying $A,M$ by the same scalar does not affect any cube class. Both elliptics and the genus-two curves are then identified by ordinary cube scaling.

## First family. The exact two elliptic readings

Use a rational variable $u$ and put
$$
   M=Hu^3-108a,\qquad A=18aHu,\qquad
   Z=(a-3\ell)M+18a\ell(a-3\ell)^2 .
$$
Bars denote quadratic conjugation, fixing the parameter. Then
$$
 S=\Theta^2 Z^3+\overline{\Theta}^2\overline Z^3,\qquad
 Q=(-Z\overline Z,-\Theta^2 Z^3)\in E(S)(K(u)).
$$
In particular $\bar Q=-Q$ and the reading is $[\Theta^2]=-[\Theta]$. Reversing $Q$ permits either convention on the fixed character. To check the formula put $h=(a+3\ell)/(2a)$ and write $Z=(a-3\ell)M(1+\ell s/(a+3\ell))$ with $s=18aH/M$. Then
$$
 h(1+\ell s/(a+3\ell))^3+\bar h(1-\ell s/(a-3\ell))^3
          =1-\frac{9s^2}{H}-\frac{54s^3}{H^2}
          =1-\frac{A^3}{D M^3}.
$$
Since $\Theta^2(a-3\ell)^3=Dh$ this proves the assertion.

The polynomial $S$ of degree nine is squarefree. At a repeated root the derivative of $A/M$ vanishes, so $Hu^3=-54a$. Substitution gives $(A/M)^3=2aH^2/27$, unequal to $D$. By [the support restriction](branch-obstruction.md) all prime divisors over $K$ have degree divisible by nine. Hence $S$ is irreducible over $K$ and the root field is $K(\sqrt[3]D,\sqrt[3]\Theta)$. This attains the bound of nine branch points.

For any number-field specialization with $S$ outside $\langle D,\Theta\rangle$ modulo cubes over the positive field, $Q$ is also nontorsion. The three-division polynomial has the other roots at $X^3=-S^2$, so the rational three-torsion over the positive field has dimension one. Its nonzero first reading generates the entire torsion image. The class of $Q$ is outside that line. Thus $\lambda Q$ is a rational nontorsion point, with $\lambda$ the deck difference. The first and second elliptic requirements $d$ and $-\theta$ on the zero-projection profiles are both met.

## Second family. A genus-two point over a quadratic field

Now take
$$
 h=(a-3)^3/D,\quad j=(a+3)^3/D,\quad p=hj,\quad q=j-h .
$$
Thus $h+j=1$, $p/D=((a^2-9)/D)^3$, $q=(r_1+r_2)/(r_1-r_2)$, and all these constants are nonzero. Use a new rational variable $v$ and set
$$
 \begin{split}
 M&=p^2v^3+Dq,\qquad A=-3Dpv,\\
 Z&=M-3Dj,\qquad W=M+3Dh,\\
 L&=(a-3)Z,\qquad N=(a+3)W .
 \end{split}
$$
The tangent equation $hZ+jW=M$ gives by expansion
$$
             S=L^3+N^3,\qquad (-LN,-L^3)\in E(S)(\mathbf Q(v)).
$$
In particular this other second-elliptic point has zero first reading. It is nonconstant on the cover by a cube root of $S$ with the twists removed, hence nontorsion generically. Indeed $L/N$ is nonconstant and the normalized ordinate is $-L^3/(L^3+N^3)$. Every torsion point of a constant elliptic curve is constant over the algebraic closure of the constant field.

Here is the additional feature of this family. Write
$$
 t=-p^2 v^3/(Dq),\qquad b=-4p/q^2,\qquad
 g=A^3/(D M^3)=27bt/(4(t-1)^3).
$$
Choose the two roots $y,1/y$ of
$$
                t=\frac{(y-1)^2}{y^2+y+1}.
$$
The identity $4g y^3=-b(y^3-1)^2$ follows at once. Set
$$
       \alpha=\frac{pD}{27q},\qquad
       \beta=-\frac{3(a^2-9)}{Dq},\qquad
       z_y=\alpha(y^3-1),\qquad
       x_y=\frac{A y^2}{D M^2 (y^3-1)\beta}.
$$
Then $P_y=(z_y,x_y)$ is a point on the genus-two curve of $F_T$. For the verification put $z'=y^3-1$. One has
$$
 T(\beta x_y)^3=\frac{g(1-g)y^6}{(y^3-1)^3}
     =-\frac b{16}\frac{b(z')^2+4z'+4}{z'} .
$$
The roots of the quadratic in $z'$ become $r_1,r_2$ after multiplying by $\alpha$, and $\beta^3=-b^2/(16\alpha)$. This proves the formula without choosing any cube roots of parameters. The unordered pair descends, giving
$$
             R=[P_y+P_{1/y}-2P_\infty]\in F_T(\mathbf Q(v)).
$$

The norm identities
$$
 z_y z_{1/y}=4\alpha^2 g/b,\qquad
 (z_y-r_i)(z_{1/y}-r_i)=r_i^2(1-g)
$$
follow from $y^3+y^{-3}=2-4g/b$. At infinity the regularized first function is $T$, since $z/X^3$ tends to $T$, and the second is one. As $4\alpha^2/b=-pD^2/27^2$ is a cube, the two readings of $R$ are
$$
                 ([T]-[D],0).
$$
The $t$ torsion first class has coordinates $([T],0)$ up to sign, and the $e$ torsion has $(0,[T]+[D])$, by V2 and V4. Thus after adding a torsion point and possibly reversing the divisor, the first class is exactly $d\,t$. In particular $R$ is nontorsion on every nondegenerate specialization with independent $[D],[T]$ over the positive field. In detail, the two fixed torsion points have independent first readings and constitute the entire kernel of $\lambda$. If an extra rational point were killed by three, its $\lambda$-image would give a nonzero fixed torsion point with first reading zero. Hence the image of all torsion under the first reading is generated by the two indicated classes.

By E1 the point $R$ implies a positive Mordell–Weil rank increase for $E_a$ over $\mathbf Q(\sqrt[3]S)$, or over the corresponding cubic extension of any field where these hypotheses hold. This is a direct rank construction. The Selmer ranks have yet to be controlled. In the next construction the second elliptic reading needed for the mark comes from the first family.

## Making the two families agree over a quintic field

**Proposition.** There exist infinitely many degree-five fields $k/\mathbf Q$ disjoint from the line and sign field, with a common scalar $T$ on each, such that $d$ on $E(T)$, $-\theta$ on $E(T/D)$ and $d\,t$ on $F_T$ are all genuine first classes. The two elliptics have positive rank over $k$ and $E_a$ has positive rank increase over $k(\sqrt[3]{T/D})/k$. There is no parity or finiteness premise.

**Proof.** Normalize both pairs $(A,M)$ by dividing through by $M$. The resulting ratio is
$$
 R_i(x)=\frac{c_i x}{x^3+b_i},\qquad
 (c_1,b_1)=(18a,-108a/H),\qquad
 (c_2,b_2)=(-3D/p,Dq/p^2).
$$
Here $R_i$ denotes a rational function, distinct from the constants $r_i$ used on the genus-two model. We want $R_1(u)=R_2(v)$. The nonzero finite critical values of $R_i$ have cubes $D\gamma_i$ where
$$
 \gamma_i=\frac{4c_i^3}{27D b_i^2},\qquad
                  \gamma_1=H/27,\quad \gamma_2=-4p/q^2=1-1/q^2 .
$$
Indeed $R_i'=0$ off the poles and infinity exactly at $x^3=b_i/2$. Both $\gamma_i$ differ from one and $\gamma_1>1>\gamma_2$.

Put
$$
 z=v/u,\qquad e=c_2/c_1,\quad k_0=e b_1,\quad z_0=b_2/k_0,\qquad
                  B(z)=z(z^2-e).
$$
Equality of the ratios away from exceptional values is precisely
$$
 u^3=\frac{k_0(z-z_0)}{B(z)},\qquad v=zu .
$$
Here $z_0\ne0$ and $z_0^2\ne e$, the latter by $\gamma_1\ne\gamma_2$. Put $f=u^2 B(z)$. The equation becomes
$$
          f^3=k_0^2(z-z_0)^2 B(z)=P_5(z),\qquad
          u=k_0(z-z_0)/f.
$$
The right side has degree five. We specialize $f$ to rational values below.

First choose an algebraic point where $D-R_1(u)^3$ has a simple zero and $f$ is an unramified parameter. In fact fix $\delta^3=D$. The equations $R_1(u)=R_2(v)=\delta$ have nine pairs of roots, all finite, nonzero and simple by the critical-value calculation. They give nine distinct values of $z$. Indeed the displayed equation determines $u^3$ and then $R_1(u)=\delta$ determines $u$. The excluded roots of $B$ and $z-z_0$ cannot occur. At these pairs the first projection to $u$ is unramified since $R_2'(v)\ne0$. At most four of their values of $z$ are zeros of $P_5'$, so at some such pair $f$ is unramified as well. This proves the required simplicity.

Choose a rational prime $q_1$ of good reduction admitting this algebraic point over $\mathbf Q_{q_1}$, with all relevant nonzero derivatives and denominators units. For example take a prime splitting completely in a normal closure of its coordinate field, outside finitely many primes. Choosing $f$ close to the given value at $q_1$ with difference of valuation exactly one gives a $q_1$-adic solution by Hensel's lemma, with
$$
                   v_{q_1}(D-R_1(u)^3)=1.
$$
At a different good prime $q_2$ impose $v_{q_2}(f)=-1$. Both conditions hold for infinitely many rational $f$ by approximation. Every root of $P_5(z)=f^3$ over an algebraic closure of $\mathbf Q_{q_2}$ must have negative valuation, hence valuation $-3/5$ by the leading term. Its local degree is at least five. The polynomial is therefore irreducible over $\mathbf Q$, and $k=\mathbf Q(z)$ is totally ramified of degree five at $q_2$. Vary $q_2$ outside the ramified sets of previous fields to make the fields distinct. The degree-five fields are disjoint from the line and sign splitting field of degree 18. The embedding at $q_1$ gives a degree-one completion with exactly the chosen valuation. A further quadratic extension does not make that valuation divisible by three.

We now have $u,v\in k$ and may take
$$
        T=D\big(D-R_1(u)^3\big)=D\big(D-R_2(v)^3\big).
$$
All the rational formulas above are valid outside finitely many excluded specializations. The $q_1$-adic calculation ensures that $[T]$ stays independent of $[D],[\Theta]$ over the positive field and these two remain independent by the prime-to-three extension. The three readings follow from the two constructions, with the same normalized scalar. The first two points and the divisor are nontorsion by the individual arguments. This proves the proposition.

### Why first readings alone do not suffice

The three first readings give the leading coordinates in V2 for $s=0$. They do not prescribe the two higher letters of A10. In particular the second $t$-coordinate on the surface must match the lower letter of the ordered elliptic point, and the second $e$-coordinate must agree with the prescribed $\theta$. The next comparison still has to recover the full class $\eta$ rather than its projection. The quintic construction does not in itself verify those conditions, nor does it identify the first spaces and Selmer ranks of R3 on these different scalars. The positive rank increase here cannot simply be inserted into that argument. For the higher comparisons we use a different curve below.

## Improved simultaneous match through the lower surface entries

There is a way to satisfy both demanded lower entries on $F_T$ as well as the three first readings. It uses the second family alone, on a different parameter curve. I give the details to isolate the final comparison more tightly.

Continue with the second family over $\mathbf Q(v)$, using $K=\mathbf Q(\zeta)$ for its positive field. Put
$$
       \Lambda=\zeta N+\zeta^2 L,\qquad
       \chi_0=\overline\Lambda/\Lambda,\qquad
       \phi=\chi_0/\Theta .
$$
Here $\chi_0$ denotes a ratio of functions, separate from the cyclotomic sign. All three factors
$$
                     S=(L+N)\Lambda\overline\Lambda
$$
are irreducible cubics over $K$. Indeed they are distinct linear forms in $v^3$ with nonzero leading terms. At any root $M$ is nonzero and $(A/M)^3=D$, so its field has degree divisible by three. There are no multiple roots since $S(0)\ne0$. The ratio $\chi_0$ tends to $\Theta$ at infinity, by the leading terms of $L,N$.

There is an actual anti-invariant point on the second elliptic,
$$
                 Q'=\left(-\frac{S}{L+N},
                               \frac{S\Lambda}{L+N}\right).
$$
The sum of $\Lambda,\overline\Lambda$ equals $-(L+N)$ and their product is $L^2-LN+N^2=S/(L+N)$. These give the equation and anti-invariance directly. The ordinate is $\Lambda^2\overline\Lambda$, of cube class $[\chi_0]$. Thus where $\phi$ becomes a cube we have the required second reading after a sign choice.

Take the two-layer Kummers of $P$ on the first elliptic and of the signed torsion correction of $R$ on the surface as above, oriented to have uppers $d$ and $dt$. Write these on the positive group as
$$
                 (d,u_P),\qquad (dt,u_R t+\rho e).
$$
The two differences $u_R-u_P$ and $\rho-\theta$ are additive characters. Indeed the two first diagonals on the upper lines have the same digit $\tau$ and the off-diagonal on $F_T$ has zero first digit, by V2. Choose signed representatives on the full group, using a negative involution in the decomposition group at infinity fixing the rational frame $M=1$. Such an involution can be chosen by a real Puiseux embedding. A signed basis is available by V3. Any change by a coboundary preserving the upper cochains has no effect on these additive characters. Equivalently the possible positive-group ambiguities from changing the top division by a fixed point give odd rows $\tau,\tau+d$ and project to zero on additive characters.

These characters are unramified at all geometric places of the parameter line outside the three cubic factors of $S$. Away from zeros of $S$ the scalar is a unit or differs from a unit by a cube. The abelian schemes then have good reduction, the points extend by properness and the Kummer covers extend étale since the residue characteristic is zero. At infinity divide $A,M$ by $M$ to make that verification. Under Kummer theory over $K(v)$ an additive character corresponds to a cube class on which conjugation acts by inversion. By unique factorization the two characters therefore lie in the span of constants and $[\phi]$. The rational factor $L+N$ cannot contribute, and conjugation exchanges the other two.

Both characters specialize to zero at infinity. In the frame $M=1$ one has $A/M=0$, $T=D^2$, and $P$ is the torsion $(0,0)$ with first reading $d$. As $t$ goes to infinity the roots $y,1/y$ tend to $\zeta,\zeta^2$, so both $P_y$ specialize to $P_0$, the point over $z=0$. Thus $R$ specializes to $2[P_0-P_\infty]$. Its corrected divisor $[P_0-P_\infty]-R$ is the negative $t$ torsion there. In the normalization of V the torsion on $t$ has first reading $\tau t$ and lower $H_1 t-\theta e$, where the first elliptic torsion of reading $\tau$ has the same lower $H_1$. This follows by applying the action to $t=\lambda b^*+\beta_1$ through two further digits, or by the negative-reference comparison of V6 and A13. Thus at $\tau=-d$ both lower $t$ entries are $-H_1$, while the lower $e$ entry is $\theta$. This proves the specialization assertion. Since $\phi$ tends to one at infinity, both differences are multiples of $[\phi]$ with no additional constants.

Consequently over the cover where $\phi$ is a cube one obtains
$$
        (d,u_P),\qquad (dt,u_Pt+\theta e),\qquad -\theta
$$
on the first elliptic, the surface factor and the second elliptic respectively. These are the exact upper and first two lower surface coordinates required by V2 at $s=0$.

### Prime-to-three specialization of this second cover

Write $\phi=(v^3-c)/(v^3-\bar c)$, with $c\ne\bar c$ in $K$ by the two distinct cubic factors. A rational form of the cover $\phi=((x-\ell)/(x+\ell))^3$ is
$$
 v^3=\frac{P_3(x)}{x^2-1},
 \qquad P_3(x)=\frac{c(x+\ell)^3-\bar c(x-\ell)^3}{6\ell}.
$$
The numerator is a cubic with simple roots disjoint from $\pm1$, by the Möbius substitution. Put $f=v(x^2-1)$, so $f^3=P_3(x)(x^2-1)^2$ has degree seven on the right. As before, imposing $v_{q_2}(f)=-1$ at a good prime gives a degree-seven field by slope $3/7$.

For the extra degree-one place take the root $v^3=c_0$ of $L+N$. The equation $P_3(x)=c_0(x^2-1)$ has three distinct finite roots away from $\pm1$. Indeed the prescribed value of $\phi$ is nonzero, finite and different from one. The derivative of the degree-seven polynomial at these roots is $(x^2-1)^2(P_3'(x)+4c_0 x)$, nonzero at some root because the parenthesis is a genuine quadratic. The resulting point is simple for $S$ as well. The same local approximation and irreducibility argument as for degree five gives infinitely many line-disjoint degree-seven fields with an extra completion where $T$ has valuation one. This proves nontorsion of the three classes and the lower-entry comparison on this new set of fields.

The remaining test concerns the third digits on the surface and the lower entry on the second elliptic. They determine the $b,z$ corrections on the original lattice. The preceding argument alone does not control those corrections.

## Identifying the second entries over the rational function field

Write $\vartheta$ for the character of $\chi_0$ with the same orientation as $\theta$ for $\Theta$, so $\vartheta-\theta$ corresponds to $[\phi]$. In fact already on the second rational family,
$$
                  u_R=u_P,\qquad \rho=\vartheta.
$$
To see this, choose a root of $L+N$ in the parameter line. Its residue field over $K$ is exactly $K(\sqrt[3]D)$, so $d=0$ on the local group and $\theta$ remains a nonzero unramified character there. The ratio $\chi_0$ is $-1$ on this divisor. The scalar $\tau$ has valuation nonzero modulo three. Write the third $t$ entries on the two factors as $r_R,r_P$ respectively. The first matrix digits and the common second $t,t$ entry in V2 imply
$$
        \partial(r_R-r_P)=-\tau\cup(u_R-u_P).
$$
The equal top carries cancel. The $e$ entry $E_R$ on the third layer of $F_T$ has
$$
        \partial E_R=-(\tau+d)\cup\rho+\theta\cup d .
$$
At the chosen place $u_R-u_P$ and $\rho$ are unramified, by the description through $\vartheta,\theta$. The residue of the cup of a nonzero-valuation character with an unramified character is the latter multiplied by that valuation, up to sign. Both characters therefore vanish on this local group. Since $\vartheta$ vanishes there and $\theta$ does not, comparison with the constants at infinity forces the two asserted identities.

## Determining the repeated-elliptic correction

Use $\mathscr L=-\epsilon\kappa((a^2-9)/H)$ for the constant denoted by $L$ in V, distinguished here from the linear expression $L=(a-3)Z$. Write $h_0=(a^2-9)/H$ and $[w]_*=\epsilon\kappa(w)$ in the common orientation of V2. In the remaining non-elementary cases $\mathscr L$ is independent of $d$. Put
$$
                    B(v)=\frac{\Lambda\overline\Lambda}{H p^4}.
$$
Then
$$
      \Delta_t=r_R-r_P\equiv-\mathscr L+[B(v)]_*
                   \pmod{\langle\tau,d\rangle}.
$$
Indeed the differential computed above shows that $\Delta_t$ is an odd character. As before it is unramified on the parameter line off $S=0$. The ambiguity of the third letters on the signed groups changes it at most by a multiple of $\tau$. The top cochains are fixed with odd sign, so the top vector of a signed cobounding division must vanish. A change on the middle layer has last $t$ entry a multiple of $\tau$ by the diagonal first action.

Odd characters correspond to conjugation-invariant cube classes. Unique factorization bounds them by constants, $\tau$ and the class of the monic degree-six polynomial $B(v)$. At infinity the latter cube class vanishes while $\tau=-d$. The negative torsion comparison of V2 gives the value $-\mathscr L$ modulo $d$. Indeed the exact coefficient identity of V2 is $v_{\rm mat}-R_B=\lambda^2 u_{\rm mat}$ with $u_{\rm mat}\equiv\lambda\mathscr L\bmod\lambda^2$. The torsion on $-t$ therefore differs from the negative first elliptic torsion on this digit by $-\mathscr L$, up to the frame multiple of $\tau$.

It remains to determine the coefficient of $B$. Return to the place $L+N=0$, where $d=\rho=0$ locally and $\tau$ has nonzero valuation. On the fourth digits take the difference of the two $t$ equations. The common upper is zero. The common second $t,t$ action digit multiplies the same middle $u_P$ and cancels, the second $t,e$ action digit multiplies $\rho=0$, and the diagonal first action leaves $-\tau\cup\Delta_t$. Carries from the lower entries agree. Thus this last cup is zero locally. Subtracting a multiple of $\tau$ from $\Delta_t$ makes no difference to the cup. The remaining unramified part must vanish by the residue test. At this place
$$
 M=18(a^2-9),\qquad L=-3(a^2-9)H,\qquad
 \Lambda\overline\Lambda=27(a^2-9)^2H^2 .
$$
Hence $B(v)$ has class $[h_0^{-1}]$ over $K(\sqrt[3]D)$, since $p/D$ is a cube. The class is nonzero by independence. This proves the coefficient is exactly one.

### Simplification in the degree-seven model

Put
$$
 \begin{split}
    A_0&=ax+3,\quad A_1=(a+3)x-3(a-1),\quad
                     A_2=(3-a)x-3(a+1),\\
    H_a(x)&=ax(x^2-9)+27(x^2-1).
 \end{split}
$$
The previous formulas simplify to
$$
 \boxed{\quad v^3=\frac{A_0 A_1 A_2}{p^2(x^2-1)},\qquad
      T\sim D^2 a^2 H_a(x),\qquad
      \Delta_t\equiv [2(x^2-1)]_*\pmod{\langle\tau,d\rangle} .\quad}
$$
Here $\sim$ denotes equality modulo cubes. Indeed $c=(3+a\ell)^3/p^2$ and $c_0=-216/p^2$. Subtracting the two cubes in the numerator of $P_3$ gives $A_0A_1A_2/p^2$. Moreover
$$
 \begin{split}
 B(v)&=(v^3-c)(v^3-\bar c)
       =\left(\frac{-a(a^2-9)}{p^2}\right)^2
                    \frac{(x^2+3)^3}{(x^2-1)^2},\\
 L+N&=2ap^2(v^3-c_0)
        =\frac{-2a(a^2-9)}{x^2-1}H_a(x).
 \end{split}
$$
Multiplying gives $T=D(L+N)H p^4 B(v)$ as stated. Finally $h_0(a(a^2-9)/p^2)^2\sim 2D$, proving the last simplification. A correction by $\langle \tau,d\rangle$ comes from the first elliptic torsion and the ordered point through the true repeated axis. Thus the missing coefficient on $b$ reduces to the indicated single cube class, up to these genuine corrections.

The elementary equations, the specializations and the norm identities are checked in [tangent_checks.py](tangent_checks.py) and [its output](tangent_checks.txt).

## The last coordinate via a cyclic primitive

Use $\theta=\nu\kappa(\Theta)$, $\nu=\pm1$, so $\rho=\nu\kappa(\chi_0)$. On $K(v)$ take the lower letter $A_Q$ on the actual second elliptic point oriented with upper $-\rho$. Put
$$
                \mathcal D=E_R+A_Q+d\theta .
$$
The last term is a pointwise product. The equations for $E_R$ and $\partial A_Q=(\tau-d)\cup\rho$ give
$$
                 \partial\mathcal D=d\cup(\rho-\theta).
$$
Set $\delta^3=D$ and
$$
 C=\frac{D(3+a\ell)}{(a^2-9)^2},\qquad
 F_i=\frac{v-\zeta^i\delta C}{v-\zeta^i\delta\bar C}
                     \quad(i\in\mathbf F_3).
$$
Then $D C^3=c$ and $\prod_i F_i=\phi$. Choose $s_i^3=F_i$ and on the positive group define $f_i(g)$ by
$$
       g s_{i-\kappa(D)(g)}=\zeta^{f_i(g)}s_i,\qquad
                            P=\sum_i i f_i .
$$
The cocycle identity on the permuted coordinates gives
$$
   \sum_i f_i=\kappa(\phi),\qquad
                     \partial P=-\kappa(D)\cup\kappa(\phi).
$$
For the negative involution take $\delta$ fixed and $s_i$ sent to $s_{-i}^{-1}$. The paired roots permit this, and for $i=0$ the product of the root with its conjugate is a fixed cube root of unity, hence one. Thus $P$ is odd. It follows that $\mathcal D+\epsilon\nu P$ is an odd character on the original parameter line. It is unramified off $S=0$ by the formulas for $F_i$ and the same good-reduction argument as before. Hence its class is in the span of constants, $\tau$ and $[B(v)]_*$.

On the degree-seven model write $k'=(x+\ell)/(x-\ell)$ and $t'=\delta/v$. Then
$$
 (t')^3=m'=\frac{1-(k')^3}{\bar C^3-(k')^3 C^3}.
$$
Let $\sigma\delta=\zeta\delta$ and use
$$
   a_i'=\bar C-k'\zeta^i C,\qquad b_i'=1-k'\zeta^i,\qquad
   U=1+\frac{a_0'}{b_1'}t'+\frac{a_0'a_1'}{b_1'b_2'}(t')^2.
$$
Direct multiplication gives $U/\sigma U=k' F_0$. On restriction to the group killing $d$ we therefore have
$$
 P=\kappa\left(\prod_i F_i^i\right)=\kappa(N U)
$$
since $\prod_i(\sigma^i U/\sigma^{i+1}U)^i=NU/U^3$ and $(k')^3$ is a cube. Lifting back introduces at most a multiple of $d$.

For clarity, the norm computation has the form
$$
 N U=\frac{c_* (k')^3}{a_1'(a_2')^2(b_1')^2 b_2'},\qquad c_*\in K^\times .
$$
To verify it write $U=1+b't'+c'(t')^2$. Its norm is
$1+m'(b')^3+(m')^2(c')^3-3m'b'c'$. Clearing the displayed denominator gives a polynomial of degree at most six in $k'$. Near $k'=0$ the three branches of $t'$ have leading values $1/\bar C,\zeta/\bar C,\zeta^2/\bar C$. At the first the limit of $U$ is 3, and the equation $U=k'F_0\sigma U$ gives orders two and one at the other two, because the corresponding $F_0$ are units. Near $k'=\infty$ the limiting branches are $1/C,\zeta/C,\zeta^2/C$. At the first the limit is 3, and using $\sigma U=(k'F_0)^{-1}U$ gives orders one and two on the two other branches. This shows that the numerator is a nonzero constant times $(k')^3$.

Up to constant factors the four expressions $a_1',a_2',b_1',b_2'$ are respectively $A_1,A_2,x+1,x-1$ divided by $x-\ell$. Consequently, modulo constants and $d$, the class of $P$ is $\kappa(W_*)$ for
$$
                       W_*=\frac{A_2(x+1)}{A_1(x-1)} .
$$
Thus on this model $\mathcal D+\epsilon\nu\kappa(W_*)$ is a sum of an odd constant, a multiple of $\tau$, and a multiple of $[B(v)]_*$. The constant can be taken odd by projecting under the quadratic involution, since all remaining terms are odd.

The same local test as for the repeated axis evaluates the otherwise unknown constant, modulo the correction already found. At $H_a(x)=0$ one has $L+N=0$, $v^3=-216/p^2$ of class $D$, and $\phi=-1/\Theta$. Above $K$ the residue field is exactly $K(\sqrt[3]D,\sqrt[3]\Theta)$. Indeed the first equation fixes $v$ up to its conjugates and the second determines $(x-\ell)/(x+\ell)$ up to its conjugates. These are independent radicals. The extensions of parameter lines here are unramified, $T$ still has valuation one, and $d=\theta=\rho=0$ locally. The next $e$ equation on the surface and the third equation on the second elliptic give
$$
             [\tau\cup E_R]=[\tau\cup A_Q]=0
$$
there. For the surface equation the only possible extra contribution from the common middle $t$ entry is multiplied by the second action coefficient $-\theta=0$. Thus $\mathcal D$ is a multiple of $\tau$ locally, by the residue test after subtracting its valuation part. At the same place
$$
   a=\frac{-27(x^2-1)}{x(x^2-9)},\qquad
   A_1=\frac{3(x+1)(x-3)^2}{x(x+3)},\qquad
   A_2=\frac{3(x-1)(x+3)^2}{x(x-3)},
$$
and $W_*=((x+3)/(x-3))^3$ is a cube. We already know $B(v)$ has class $h_0^{-1}$ locally. It follows that after writing the multiple of $[B(v)]_*$ as the same multiple of $[h_0 B(v)]_*$ plus a constant, the remaining constant is killed by this residue extension. Its character belongs to $\langle d,\theta\rangle$ and is odd, hence belongs to $\langle d\rangle$. This proves
$$
         \mathcal D\equiv -\epsilon\nu\kappa(W_*)\pmod{
                    \langle\tau,d,[2(x^2-1)]_*\rangle}.
$$

### Removing the last multiple of the first correction

We can sharpen the last congruence by using both horizontal toric slopes over the rational parameter line in $a$. Perform the preceding argument first over $\mathbf Q(a)$, with $a$ indeterminate. The identifications and common orientation on the rational pencil are from V3--4. The cochains use only finite levels. The independence hypotheses there and in this calculation hold over the generic field by valuations and the two opposite signs. The two congruences give a constant $j_*\in\mathbf F_3$ such that
$$
 \mathcal D\equiv-\epsilon\nu\kappa(W_*)+
             j_*\epsilon\kappa(U_*)\pmod{\langle\tau,d\rangle},
                 \qquad U_*=2(x^2-1).
$$

Specialize on the model $\phi$ a cube at $v=0,\ x=-3/a$. This is an unramified specialization over the parameter $v$ since $P_3$ has simple roots. The resulting scalar after the rational frame change $M=1$ is $T=D^2$. The first elliptic and the corrected surface point are the same two signed torsions as at $v=\infty$, and $Q'$ is a genuine point on the now good second elliptic. In the two horizontal valuation rings at $a=3,-3$ the three scalar parameters in the elliptic factors are units. Inertia therefore kills the second elliptic letters, and $d,\tau,\theta$ are unramified. Meanwhile $[\mathscr L]$ has nonzero ramification there, since $h_0$ has order one.

On the surface write the slope of the saturated inertia image as $t+k e$ with $k=\pm1$. The two horizontal slopes are opposite. In fact when $a=3$ the small root is $r_2$, so a test point of valuation one on the $z$-line gives a valuation ratio of $-1$ between the two raw readings, since $(z-r_1)/(z-r_2)$ is a unit times $1/z$. At $a=-3$ the small root is $r_1$ and the ratio is $+1$. In the completed field with algebraically closed residue field the test points lift since the corresponding radicand is a unit. The inertia argument of V5 applies equally here. More explicitly the collision has two rational components meeting in three nodes as in V4, so the monodromy on the rank-two deck lattice is unipotent of rank one. The two test readings identify the reduction of its saturated image line.

At either horizontal inertia generator the surface torsion on $-t$ has third letters with ratio $k$. Indeed the translate of $t$ minus $t$ is zero through degree two in $\lambda$ on inertia and has degree-three diagonal coefficient $\mathscr L$, which is nonzero there. Its other coefficient must thus be $k\mathscr L$ by the saturated image. The two horizontal restrictions of $\mathcal D$ and $\Delta_t$ consequently have ratio $k$. At $x=-3/a$ one has $U_*\sim D h_0$ and $W_*=(3-a)/(a+3)$. Hence $k=j_*-\nu$ at $a=3$ and $k=j_*+\nu$ at $a=-3$. The opposite slopes give $j_*=0$.

These generic comparisons specialize on every smooth rational fiber under consideration. Indeed the two parameter curves and their function fields are obtained by finite separable equations. At the generic point over any such fixed $a$ the divisors used above have distinct generic coordinates, the coefficients have nonzero denominators, and $D,H,p,q$ are nonzero. The marked good-reduction argument in V4 extends the finite-level lattices and all the point divisions used here. Restrict the final generic cochains at this valuation without renormalizing signs. The resulting Kummer identity is all that the application requires.

Thus $\mathcal D\equiv-\epsilon\nu\kappa(W_*)$ modulo $\tau,d$. If the raw readings on $F_T$ are multiplied by signs $\epsilon_t,\epsilon_e$ to give the marked $t,e$ coordinates, their ratio is $\epsilon_e/\epsilon_t=\nu$ by the same two slopes. Up to a common sign, the pair of corrections in raw surface readings is therefore $(U_*,1/W_*)$.

## Resulting sufficient test

On a good specialization of the degree-seven model suppose the two cube classes
$$
           2(x^2-1),\qquad
           \frac{((3-a)x-3(a+1))(x+1)}
                {((a+3)x-3(a-1))(x-1)}
$$
are genuine first readings on $E(T)$, where $T\sim D^2a^2 H_a(x)$. For the second condition it also suffices that the class be a sum of readings from the two elliptics and a pure $e$ reading on the surface. Then the original mark is genuine. More generally it suffices that the pair $(U_*,1/W_*)$ be a sum of the two readings of a single class on $F_T$ and a pair whose first coordinate comes from $E(T)$ and whose second comes from the two elliptics together.

Indeed use the actual three-layer points on the second neighbor of V2. In the order $e_1,e_2,\beta_1,t,e$ their Kummers have components
$$
 0,\quad \lambda(-\theta+\lambda A_Q),\quad
 -(d+\lambda u_P+\lambda^2r_P),\quad
 d+\lambda u_P+\lambda^2r_R,\quad
                     \lambda\theta+\lambda^2 E_R.
$$
The map $g$ of A10 acts by multiplication by $\lambda$. Using $t-\beta_1=\lambda b^*$, $\lambda t\equiv\lambda\beta_1\equiv b$, and $\lambda e\equiv\lambda e_2\equiv z$ on the original lattice reduces the image to
$$
               \lambda^2\big(\eta+(\Delta_t-d)b+\mathcal D z\big).
$$
All components before applying $g$ are genuine. Therefore the first class in parentheses is genuine by the Kummer diagram, since inclusion of the first kernel into the third kernel is multiplication by $\lambda^2$ on these coordinates. The two extra coefficients are removable by the true axes $B,w_1$, with the indicated alternatives on $z$, because $d,\tau$ are also genuine first elliptic readings. For the general pair, the restriction of $g$ to the first kernel of the surface sends $t,e$ to $b,z$, so it supplies both corrections in the same operation. The original mark is then genuine. All these identities specialize at parameter values where the functions and the finite covers used for the Kummer comparisons are regular, by restriction of the associated unramified finite-level characters.

Over a field of degree prime to three this gives the point on the original cubic by V12 and A17. The unresolved problem is obtaining the last two first readings simultaneously. The positive ranks established above do not imply those readings. This is a separate sufficient test and does not replace the parity argument.

## A symmetry and the limitation of a natural shortcut

Let
$$
 z=\frac{x(x^2-9)}{x^2-1},\qquad w=\frac{x-1}{x+1},
 \qquad q_*=\frac{A_2}{A_1},\qquad U_*=2(x^2-1).
$$
The function $z$ is invariant under $x\mapsto(x-3)/(x+1)$. Using $z^2+27=(x^2+3)^3/(x^2-1)^2$ and the formula for $v^3$ gives
$$
 \begin{split}
    U_*&\sim 2(z^2+27),\qquad T/U_*\sim D^2a^2(az+27)/2,\\
    p^2 v^3&=a(9-a^2)z+27(1-a^2),\qquad W_*=q_*/w,\\
    w(1-w)&\sim U_*,\qquad q_*(1-q_*)\sim U_* D^2 .
 \end{split}
$$
In particular $T\sim U_*$ would suffice. The first reading is then torsion, and the ordinates $-wT$ and $-q_* T/D$ are points on the two elliptics. Their quotient gives the second reading up to known classes. However in this case $az+27=4a^2H b^3$ for some $b$, and substitution gives
$$
                 p^2 v^3+4a^2H(a^2-9)b^3+216=0.
$$
Since $p/D$ is a cube, division by $D^2$ produces a point on the diagonal cubic $V_1^3+h_0V_2^3+DV_3^3=0$. This is already a coordinate plane section of the original Hesse equation. This proposed shortcut therefore presupposes a solution of a special case of the initial problem. It provides no proof of the missing simultaneous membership conditions.
