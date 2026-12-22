# Independent audit of C17/classification.tex

Checked C17/classification.tex together with C17/tritangent.tex, C17/cone.tex and the horizontal basis calculation of C21/pencil.tex Appendix C. I found no blocking issue. The obstruction, both leading counts and the local classification do not require the elliptic or simultaneous prime-values hypotheses. Sufficiency for a rational point in every remaining case still requires the companion theorem's (E) and (P₄). The counts are of parameters in lowest terms, without identifying isomorphic surfaces.

## Counting

For $d=a/b>0$, $a,b\le B$ and $(a,b)=1$, the local failure condition is $3\nmid a,\ 3\parallel b$. The simultaneous residue density at three is $4/27$. At every other prime only primitivity is imposed. The leading term is therefore
$$
 B^2 \frac4{27}\prod_{\ell\ne3}(1-\ell^{-2})
     =\frac{B^2}{6\zeta(2)}.
$$
For the locally soluble Brauer failures let $b=t^3,\ t\le Y=\lfloor B^{1/3}\rfloor$. Now $3\nmid at$, so the analogous term is
$$
 BY \frac49\prod_{\ell\ne3}(1-\ell^{-2})
     =\frac{B^{4/3}}{2\zeta(2)}+O(B).
$$
For both sums let $f(L)=\lfloor L\rfloor-\lfloor L/3\rfloor$. The exact counts are
$\sum_{3\nmid m}\mu(m) f(B/m) f(B/(3m))$ and
$\sum_{3\nmid m}\mu(m) f(B/m) f(Y/m)$, respectively.
Truncation and rounding cost $O(B\log B)$. Neither count includes a reducible $v^3-v+d$. In the first case the local valuation of a rational root would be $-1/3$, and in the second the polynomial is irreducible after reduction modulo three. More generally $d=x-x^3$ in lowest terms has denominator the cube of the denominator of x and height comparable to $H(x)^3$. Thus deleting all reducible d removes $O(B^{2/3})$ parameters from the total, or $O(B^{1/3})$ for integer d. The integer Brauer-failure proportion tends to $2/3$, and the conditional count of soluble rational parameters is exactly as stated in the companion.

## The obstruction and the finite places

Use $X_d:4N_Du=27dS(S^2-T^2)$, $T=\operatorname{Tr}(u)/3$. Write $\Delta^2=4-27d^2,\ M=\mathbf Q(\Delta)$. The conjugate tritangent planes have equations
$$
  F_\Delta=eS+\operatorname{Tr}_{DM/M}(A u),\qquad
  e=\frac{9d}{\Delta+2},\qquad A=\frac{\Delta+4-2ev-6v^2}{3\Delta}.
$$
The orientation is $\Delta=(v_1-v_2)(3v_0^2-1)$. Substituting $v_1+v_2=-v_0,\ v_1v_2=v_0^2-1$ gives $\sum A_i=1,\ (v_0-1)A_1=(v_0+1)A_2,\ e=3v_0 A_0-3(v_0-1)A_1$. These make the first graph line and, by rotation, its other two conjugates lie on the plane. Its ratio to S has divisor the norm of a difference of lines over the cyclic splitting field over M. The resulting cyclic algebra and its corestriction are unramified regardless of irreducibility of G. If G has a rational root then $u=1$ gives a point already. For irreducible G the indicated ratio and, when $D$ is cyclic, the vertical ratio $(S-T)/(S+T)$, give the full basis by C21 Appendix C.

At a prime where the character is unramified, passage to a smooth integral model with primitive numerator and denominator removes every variable invariant. Indeed each linear form cuts a horizontal norm of a divisor and has no vertical component, since its reduction does not vanish identically on the smooth special fibre. Pullback along an integral section away from the horizontal divisors gives norm orders divisible by three. This proves the assertion everywhere by local constancy and density. A content extracted from the ratio still contributes its order times the unramified reading.

* Away from three and at nonnegative order, C17/tritangent.tex applies verbatim. A simple local root of D kills the rotation and supplies a point. At 2 with d a unit, the unramified cubic forces $T$ odd and $\operatorname{ord}_2S=2$ on a primitive representative, by the orders of $S(S^2-T^2)$. Thus $F_\Delta$ is a unit for either orientation since $A\equiv1\bmod2$. The two conjugate orders $-2$ cancel when M is quadratic. If M is rational a separate tame prime is available as below.
* Away from three at order $-3r<0$, the local generator $V=q^rv$ has separable reduction. In the inert case normalizing u to a unit gives $\operatorname{ord}_q S(S^2-T^2)=3r$ and $j=\min(v_q(S),v_q(T))\le r$. For $j<r$ one leading factor absorbs exactly $3(r-j)$ additional orders. Since $A\equiv1/3\bmod q^r$, $e^2\equiv-3\bmod q$, the unit $q^{-j}(T+eS)$ is the reduction of $q^{-j}F_\Delta$. For $j=r$ the trace-zero basis $V,V^2-2q^{2r}/3$ gives the reduced norm $-d_0X^3+d_0^2Y^3,\ d_0=q^{3r}d$. This and the right-hand binary cubic have simple roots, so the integral primitive-form argument applies. At 2 the local factor already splits.
* At positive order at three the polynomial has three simple roots on reduction. At order zero it is irreducible and unramified. The integral model in coordinates $S_0=3S,\ t=\operatorname{Tr}u$ is $4Nu=d(S_0^3-S_0t^2)$. Its reduction is smooth because the $S_0$-derivative forces $t=0$, then zero pairwise products and zero sum force all coordinates to vanish. The residue point $u=1,\ S_0=d^{-1}$ lifts. The numerator of $F_\Delta/S$ after clearing $S_0$ has coefficients $e,1+4/\Delta,-2e/\Delta,-6/\Delta$ in an integral trace basis. For $\Delta\equiv-2\bmod3$, $\operatorname{ord}_3(\Delta+2)=3$ and the content order is $-1$. For $\Delta\equiv2\bmod3$ the order is $+1$. The primitive parts contribute zero. When M is quadratic, the opposite nonzero rotation characters give a total $-2$ times one reading, nonzero in $\mathbf F_3$.
* At order $-1$ let $b=1/d,\ \pi=1/v$, so $\pi^3=b\pi^2-b$. This Eisenstein generator has traces $b,b^2,b^3-3b,b^4-4b^2$ in degrees one to four. In particular $T$ is integral and $\pi^2\mathcal O_{D_3}$ has trace in $9\mathbf Z_3$. A primitive point has $\operatorname{ord}_3 Nu=2$, as an order at least three would make $u$ divisible by 3 and $T$ divisible by 3, forcing the right-hand order back to two. Then $u=\pi^2z$ with z a unit, $3\mid T$ and S a unit. Hence $N z=2(3dS/2)^3(1-(T/S)^2)$. The last factor is a cube, while a unit $a+c\pi+e_0\pi^2$ has norm $a^3+b(a^2c-c^3)\equiv a^3\bmod9$. The factor 2 contradicts this.
* At order $-n\le-2$ the discriminant has order $3-2n$ and the local sign field is $\mathbf Q_3(\lambda),\lambda^2=-3$. In C17's notation $\ell=1/(3\lambda a)$ satisfies $\ell^2=-b/a$, so $e=\lambda(1-\ell)/(1+\ell)$ and $1+\ell=N(1-1/(\lambda\theta))$. Independently substituting $v=\theta+1/(3\theta)$ gives the two trace formulas and the ratio in (localR) of C17/classification.tex. Rational scalars are norms by conjugation, as is $\lambda$ since its square is rational. For $n=2$ the chosen cube has right side $-1\bmod9$, its root modulo nine is independent of z, and the correction $6z$ runs over all three lifts modulo nine. For $n=3$ the simple residue root has $\lambda$-coefficient divisible by three after scaling, hence congruent modulo nine to $0$ or $\pm1/(9a)$. For $n=4$ the small root is $3/A_0\bmod9$ and varying X controls the remaining coefficient. For $n\ge5$ the small root has order $n-3$, so $1+es$ is a cube. These produce points with zero invariant. At any place with a rational factor the point and vanishing follow separately.

If $d$ is integral at three and its denominator is cubical, a cyclic D would be unramified at every finite prime, impossible by the discriminant bound. This verifies that the nonzero reading at three is decisive when claimed. The remaining case of a denominator exponent prime to three away from three has all needed corrections by C17/cone.tex. Here is a shorter argument specific to these surfaces.

## Alternative explicit plane for the tame correction, including 2

Let $q\ne3,\ \operatorname{ord}_q d<0$ not divisible by three. Use the branch $a=-d(1+\sqrt{1-4/(27d^2)})/2$ with $a\sim-d$, and let $\theta^3=a,\ \lambda^2=-3,\ \ell=1/(3\lambda a)$. The small correction to the square root also exists at two since $4/(27d^2)$ has order at least four there. Then $v=\theta+1/(3\theta)$ generates the same local cubic. It is totally ramified. Put $u=t+Z\theta,\ S=s$. This is a plane section of the original surface with $T=t$, giving
$$
 \mathcal L(s,t,Z)=27s(s^2-t^2)-\frac4d(t^3+a Z^3)=0,\qquad
 W=(1+\ell) F_\Delta=
       (1-\lambda/(9a))t+(\lambda-1/(3a))s+(2\lambda/3)Z .
$$
Multiplication by $1+\ell$ is by a local norm. For $q\ge5$ the reduction is the smooth cubic $E:27s(s^2-t^2)+4Z^3=0$. On it the plane numerator reduces to $W=t+\lambda(s+2Z/3)$, the flex tangent at $P=(1:\lambda:-3)$. In fact substituting $t=-\lambda(s+2Z/3)$ gives $4(3s+Z)^3$. The conjugate numerator gives the distinct point $P'=(1:-\lambda:-3)$. The lines $s,s-t,s+t$ give the three collinear flexes $B_0,B_1,B_2$ at $Z=0$, disjoint from $P,P'$.

As in the cone proof these functions control the actual local invariant also at their zeros. On the smooth plane equation over the local sign field, the divisor of each relevant ratio is a norm from the totally ramified cyclic cubic, since the plane intersects the conjugate tritangent lines in a conjugate triple. The forms are primitive and have no vertical divisor. In the regular local ring of the smooth model after ramified extension, choose an equation for the difference of the two horizontal divisors giving that norm. Dividing by its norm leaves a unit downstairs. Its reduction is the ratio on E with a local cube removed, since the residue extension is trivial. Equivalently for the vertical tangents replace a vanishing factor by $-4/(27\prod\text{other factors})$ at the flex. For W at P the replacement is $4/(54st)$, since the derivative in t is $-54st$. Smooth residue points lift away from any prescribed finitely many divisors.

For $q\equiv1\bmod3$ and D globally cyclic the two reduced ratios $(s-t)/(s+t), W/s$ have independent classes modulo geometric cubes. Their divisors divided by three are $B_1-B_2,\ P-B_0$, independent because P is not on the line of the three flexes. For quadratic M only $W/W'$ is needed, with nonzero class $P-P'$. The connected étale cover obtained by adjoining the one or two cube roots with arbitrary constant twists has genus one and hence a residue point. For $q\equiv2\bmod3,\ q>2$, only M quadratic occurs. The ratio $W/W'$ on a rational point has twice the cubic reading of W over the quadratic residue field. Twists by norm-one units realize all classes, and the cover descends by conjugating its cube root to its reciprocal. Again the genus-one bound gives every required value. This is the final finite-field step of C17/cone.tex, with all tangents explicit here.

At $q=2$ set $s=t+2s'$ and divide $\mathcal L$ by four. The smooth reduction is $t s'(s'+t)=Z^3$. Divide W by two, a rational scalar and hence a norm over the quadratic sign field. Since $\lambda=1+2\zeta$, the reduction of $W/2$ is
$$
                   (1+\zeta)t+s'+Z .
$$
Indeed $(3+\lambda)/(18a)$ and $1/(3a)$ reduce to zero. At the three points $(s',t)=(1,0),(0,1),(1,1)$, $Z=0$, the values are $1,1+\zeta,\zeta$, all distinct nonzero elements of the four-element residue field. Its nonzero cubes consist of 1. The rational denominator s always contributes zero. Thus this one plane gives all horizontal readings even at two.

## Reproduction

[classification_checks.py](classification_checks.py) and [classification_checks.txt](classification_checks.txt) record 972 Eisenstein norm tests modulo nine, 54 pairs of horizontal content calculations, 162 unit residues for each of the three small negative orders, 852 ordered tritangent identities and all cone reading sets at 69 primes up to 351 other than three. They also compare the two exact counting sums with brute force at small heights and tabulate counts through height one million. The finite checks complement the formulas and do not assume ordinary Schinzel or any Tate–Shafarevich finiteness.
