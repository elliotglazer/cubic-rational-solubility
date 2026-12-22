# Local row exclusion for 3-adic units

Use C21 `moving.tex` §§2–4, 7 and 9. Put $H=h^3,\ M=1-8H,\ D=M+8$ and normalize $v(3)=1$.

**Proposition.** The quadratic-field argument of §9, with unchanged hypotheses on elliptic curves and prime values, also works if $v(h)=0$ and either
$$
             v(M)=2,\qquad\text{or}\qquad
             v(M)=3,\quad M/27\equiv1\pmod3 .
$$
For all other units and for $v(h)<0$, the row is a local cube at three.

## The open set

In the two indicated cases $H\equiv-1\bmod9,\ D\equiv-1\bmod9$.
Choose a quadratic extension E of $\mathbf Q_3$ containing $\sqrt{MD}$, arbitrary if the sign already splits, and put
$$
 s=(M+4+\sqrt{MD})/4,\quad \sigma=s-1,\quad
 b=v(\sigma)=v(M)/2,\quad U=2s-1=1+2\sigma .
$$
Work in the Y coordinate over E. Choose $d=9(1-H)(3-8H)\sqrt{MD}/P_0$ and $a_1=\alpha/d,\ b_1=1-a_1,\ c=a_1/b_1$, with $\alpha=-(2-s)(s+1)G/(2sF)$. Then
$$
 F=s^2+2s+4,\quad G=4s^2+2s+1,\quad R=g\sigma^2=FG/(2s)=-1+O_{\ge1}.
$$
Here the O subscripts bound v from below. We have
$$
 v(d)=2+b,\qquad v(a_1)=v(b_1)=-2-b,\qquad c=-1+O_{\ge2+b}.
$$
Use $Y=1/\sigma$, $L=a_1Y^3+b_1g^2,\ N=a_1Y^3-b_1g,\ S=YL+gN$. We obtain
$$
 v(S)=-2-6b,\qquad
 w=\left[\frac{a_1^2L}{b_1^2g^2 N}\right]
   =\left[c Y^{-3}\frac{1+c\sigma/R^2}{1-R\sigma/c}\right]=0.
$$
Indeed the leading term of S is $b_1Yg^2(1+c/R)$ with parenthesis a unit. Moreover $c/R^2+R/c=O_{\ge1}$. The last quotient therefore differs from 1 by an element of order at least $1+b>3/2$ and is a cube by the logarithm.

For the parameter a, the triangle quartic of `moving-conic.md` §1 gives
$$
       a=a_1^3(1+g)\prod_{i=1}^4(Y^3-W_i)/S^3,\qquad
       \sigma^3(W_1,W_2,W_3,W_4)=F^3
       \left(\frac{(s+1)(2s-1)}{2s(2-s)},\frac{2s-1}{4(s+1)(2-s)},
              \frac1{s^2(2-s)},\frac{2s-1}{8s^3}\right).
$$
All four entries are integral. The first and third differ from 1 by terms of valuation at least b, using $7^3\equiv1\bmod9$. Thus
$$
 v(a)\ \ge\ 3(-2-b)-2b-12b+2b+3(2+6b)=3b .
$$
All inequalities needed hold throughout a sufficiently small open ball, so we can take a smooth section there.

## Failure of the row

The row equation $x^3+U^2y^3+(1-a)U z^3=3Uxyz$ is
$$
               N_{E(\sqrt[3]U)/E}(x+\sqrt[3]U\,z+\sqrt[3]{U^2}\,y)
                     = aU z^3 .
$$
We verify that U is a noncube and that a primitive triple gives norm of valuation strictly below $3b$, excluding local points.

When $b=1$, first take $E_0=\mathbf Q_3(s)$, which is unramified or trivial since $v(M)=2$. Then $\pi=\sqrt[3]U-1$ is Eisenstein over $E_0$ of valuation $1/3$. This valuation is outside the value group of E as well. In the expansion
$$
             (x+z+y)+(z+2y)\pi+y\pi^2
$$
the coefficients are primitive and the three terms have distinct valuations modulo the value group of E. The norm therefore has valuation at most two.

When $b=3/2$, the field E is ramified quadratic. For a uniformizer $\varpi$, the polynomial of $\pi/\varpi$ reduces to the separable polynomial
$$
              X^3+(3/\varpi^2)X-2\sigma/\varpi^3 .
$$
Its constant term is a unit. It has no root over $\mathbf F_3$ precisely when $3/\varpi^2\equiv-1$ in the residue field, equivalently $E=\mathbf Q_3(\zeta)$, i.e. $M/27\equiv1\bmod3$ since $D\equiv-1\bmod3$. In that case the residue basis of $1,\pi/\varpi,(\pi/\varpi)^2$ shows the norm of a primitive triple has valuation at most three. In the opposite case Hensel lifting gives a cube root of U.

## Remaining conditions

In the exchanged case the auxiliary failure of C21 §7 at a contact endpoint can be taken away from three. Otherwise at all primes $p\ge5$ each positive valuation of D is a multiple of three by the first paragraph of that proof. Negative valuations there are already multiples of three. Since $D\equiv-1\bmod9$, this gives $D=2^i d_1^3,\ 0\le i\le2$, with $i=0$ by reduction modulo nine. The cube case has already been removed. The even and odd argument then applies at one of the remaining places. Choose the working quadratic field with completion E at three, by secants as in §9. The conic has E-points by construction, even if it does not split over $\mathbf Q_3$. All further cuts and degree lists are unchanged.

For the local cube assertion, if $v(h)=0$ and $h\equiv-1\bmod3$, one has $v(M)\ge2$. For $v(M)>3$ the logarithm applies to U directly, and the residual case at order three was settled above. When $h\equiv1\bmod3$, one has $H\equiv1\bmod9$ and
$$
 U\equiv(-5\pm\sqrt{-7})/2=((1\mp\sqrt{-7})/2)^3\pmod9 .
$$
Finally for $v(h)<0$, the two roots s of $2s^2-(5-8H)s+2=0$ have opposite orders $\pm v(H)$. In the small branch U is $-1+O_{\ge3}$, and in the large branch $U=(-8H)(1+O_{\ge3})$. Both are cubes.
