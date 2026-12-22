# Local rigidity of the first scalar at a noncube unit

Use the markings of V2 and the arithmetic extension in A6--7. We work in the non-elementary range, with
$$
 n=v_3(a)\ge6,\qquad 3\mid n,\qquad D=2a(a^2+27)\notin\mathbf Q_3^{\times3}.
$$
Normalize $w(3)=1$ and write $D_0=1+3d_0$ with $d_0=1$ or $-1$ for the rational unit representing the class of $D$. Write $L$ for a finite extension of $\mathbf Q_3$ containing $\zeta$ with $3\nmid[L:\mathbf Q_3]$. Let $e_L$ be its absolute ramification index. Use $d,\tau$ for the first characters of $D,T$, and $t,e$ for the two surface axes. All signs of the quadratic field coincide over $L$.

**Theorem.** If the actual line mark on $J_T$ is Kummer over $L$, the scalar has a representative
$$
                     T=1+3t_0,\qquad w(t_0)=0,\qquad
                \overline t_0\in\{1,-1,i,-i\},\quad i^2=-1
$$
with the bar denoting reduction. Its class is outside $\langle D\rangle$. In particular no rational scalar can work. No scalar from the entire second rational family of the tangent note can work, even before passing to its degree-three cover.

If $L_0/\mathbf Q_3$ is unramified of degree prime to three, take $L=L_0(\zeta)$ and $T\in L_0^\times$. The local mark is Kummer over $L$ exactly for the two classes
$$
                            T\sim1\pm3i .
$$
These are available precisely when the residue degree is even. Here $\sim$ means equality modulo cubes. Thus no odd unramified extension of degree prime to three supplies a scalar. Over ramified fields the theorem only gives necessary conditions on the leading digit. It does not discard nonrational perturbations of the two rational digits.

We use C16's [original tangent obstruction](../C16/tangent-local.md) and [the unramified tester](../C16/tangent-mark.md), in addition to the references above. No rank or finiteness conjecture is needed. The result concerns the auxiliary marking problem, not local solubility of the original cubic.

## All scalars on the tangent line

Use the second family of [the tangent note](tangent.md). The cover $\phi$ a cube is automatic over $L$ for every $v$ on the parameter line. Indeed
$$
  \phi=\frac{v^3-c}{v^3-\bar c},\qquad
       c=D C^3,\qquad C=\frac{D(3+a\ell)}{(a^2-9)^2},
       \qquad \ell^2=-3
$$
where the bar on $C,c$ sends $\ell$ to $-\ell$. Thus $c\sim D$ and $c/\bar c$ differs from one to depth at least $n-1/2$. For any $v$, the difference $v^3-\bar c$ has order at most $w(c)+1$. Otherwise $D_0$ differs from a cube by a term of order greater than one, impossible since $3\nmid e_L$. In detail, the positive depth of a cube differing from one to depth at most one has integral order divisible by three. Its cube root is $1+y$ and the leading term is $y^3$. It follows that $\phi$ differs from one to depth greater than $3/2$, so it is a cube by the principal-unit logarithm. This includes $v=0$, with infinity given by the limit one.

At a good parameter the two C16 calculations therefore apply over $L$ itself. They give a nonzero residual pairing against a genuine local Kummer with unramified $b^*$ coefficient. The argument is local throughout. If an auxiliary coordinate is exceptional, vary $v$ slightly to keep the same scalar modulo cubes and avoid the finite exceptional set. The test requires only the finite-level identity of the tangent note, obtained first over the rational function field and then restricted at a smooth parameter. Accordingly every scalar in this local family is excluded.

In particular this excludes $T\sim D^2$ by $v=0$. It excludes $T\sim D$ as well. Indeed use
$$
       t_*=-p^2v^3/(Dq),\qquad
       p=(a^2-9)^3/D^2,\qquad q=18(a^2+3)/D .
$$
The values of $t_*\ne0$ comprise the class $D^2/2$, since $p\sim D$ and $Dq\sim2$. When $D\sim4$, take $t_*=1$, giving $M=0$ and $T=D(-A^3)$. When $D\sim2$, take $t_*=-2$. Then
$$
        T\sim D^2\left(1-\frac{27pt_*}{q^2(1-t_*)^3}\right)
                =D^2(1+2p/q^2)\sim D^2/2\sim D.
$$
Here $p/q^2$ differs from $-1/4$ by a term of order at least $2n-2$, by direct substitution.

## Two reciprocal projections

For $U\in L^\times$ write $K(U)$ for the first Kummer image on $E(U)$ over $L$. The two projections of V2 and the near-pair formula of A7.1 give
$$
                [D]\in K(T)\cap K(1/T)
$$
whenever the mark is genuine. A scalar of nonzero valuation modulo three is impossible, since the intersection is then its torsion line by V5 and $[D]$ is a nontrivial unit class. A cube scalar is impossible since the first group for parameter one over $\mathbf Q_3$ is zero by V5 and restriction followed by trace multiplies by a degree prime to three. In combination with the preceding argument, $T$ can now be taken a unit and $d,\tau$ are independent over $L$.

We need the following stronger consequence. On $E(T)$ with the standard deck and $E(1/T)$ with the reversed deck one can choose actual two-layer Kummers of upper $d$ whose lowers agree up to $\langle d,\tau\rangle$. We give the details, since first images alone would give weaker constraints.

Take a genuine lift of the mark with literal first representative as in V2. Its two-layer projections to the first elliptic via $B^\dagger$ and to the surface via $f$ are
$$
            (d,b_d),\qquad (d\,t,b_d\, t+b_e\,e)
$$
in the V2 coordinates. Indeed in the common rational lattice the first representative has zero $h$ coefficient. The first two $t$ entries of $f$ are the negatives of the first two $\beta_1$ entries, since $f(b)=\lambda^2\beta_1$ and $f(b^*)=t-\beta_1$. Thus the stated $t$ lower is literal. We compare it to the lower on $E(1/T)$ using the far chart of C16, Sections 2--3.

For completeness put $r_1=(1+a/3)^3,\ r_2=(1-a/3)^3$ and
$$
 A=-\frac{(\sqrt{r_1}+\sqrt{r_2})^2}{T},\qquad
 B=-\frac{(\sqrt{r_1}-\sqrt{r_2})^2}{T},\qquad
 s^3=4/A,\quad h^3=-AT/4.
$$
The square roots and $h$ are taken near one. In particular $h^3-1$ has order at least $n$ and $w(B)=2n$. For the genus-two curve put
$$
 u=1/(sX),\qquad y=\frac{2Z-TX^3-r_1-r_2}{TX^3}.
$$
Then $y^2=(1-A/X^3)(1-B/X^3)$. The limiting elliptic has
$y_f^2=1-A/X^3$ and coordinates $X_E=h/(TX)$, $Y_E=(y_f-1)/(2T)$ on $E(1/T)$.

Choose an elliptic point of first class $[D]$, avoiding exceptional points within its local first class. Its ordinate $Y_E$, the other ordinate $-Y_E-1/T$, and its $X_E,y_f$ satisfy
$$
        -1\le w(Y_E),w(Y_E+1/T)\le3/2,\quad
        -2/3\le w(X_E)\le1/2,\quad -1\le w(y_f)\le3/4.
$$
Indeed if $w(Y_E)<-1$, the product equation would give $[Y_E]=[1+1/(TY_E)]$ of depth greater than one, impossible for $[D]$. If one ordinate has order greater than $3/2$, the other represents the torsion parameter, contradicting independence. Their product gives the bound for $X_E$. Finally if $w(y_f)>3/4$, the identity $Y_E(Y_E+1/T)=(y_f^2-1)/(4T^2)$ gives $T\in\langle2\rangle=\langle D\rangle$ in cube classes.

Lift by setting $y=y_f\sqrt{1-B/X^3}$ and $Z=(TX^3(1+y)+r_1+r_2)/2$. With the near-one root, $w(y-y_f)\ge2n-3$. We get
$$
         Z\sim \frac{y_f+1}{y_f-1}
                   =\frac{Y_E+1/T}{Y_E}\sim Y_E,\qquad
               (Z-r_1)/(Z-r_2)\sim1.
$$
Indeed $TX^3/2=2h^3/(y_f^2-1)$. Replacing $h^3$ and the $r_j$ by one and $y$ by $y_f$ alters $Z$ by a term of order at least $n-3/2$, while the displayed quotient and its difference from one have orders at most $3/2$. Thus the corrected divisor $P+P_0-2P_\infty$ of C16 has first class $d\,t$ after choosing orientation.

Use now the testing function $y-R(u)$ of C16, Section 2. Its limiting function is $y_f-\ell(2u-1)$. Their difference has order at least $n-2$ by the bounds on the coefficients and $w(u)=w(X_E)\ge-2/3$. Choose between $y_f$ and $-y_f$ to make the limiting function have order at most $w(y_f)\le3/4$ and negate the resulting divisor if needed. Thus their values agree modulo cubes over the field killing $\tau$. At the other two points $u=0$, the same conclusion follows from the constant coefficient bound. By the Weil evaluation in C16 the lower on this corrected divisor agrees with the elliptic lower modulo $\langle d,\tau\rangle$. The two orientations agree since the two differentials are $-\tau\cup d$, and $d$ is nonzero on the kernel of $\tau$ as in the last paragraph of the far comparison there.

Any other surface lift with the same upper differs in its lower $t$ entry by an element of $K(1/T)$ by A7.1. Absorb it by changing the elliptic lift on that factor. This proves the stronger consequence.

## Dividing the product of the two trace-zero elements

Put $M=L(\delta)$ with $\delta^3=D_0$ and let $\gamma\delta=\zeta\delta$. In the ordered elliptic description in V10 and C16, Section 1, we now have
$$
         q,q'\in M^\times,\quad
         \operatorname{Tr}q=\operatorname{Tr}q'=0,\qquad
                Nq=T,\quad Nq'=1/T .
$$
The agreement of the lowers means precisely that
$$
                   \gamma(qq')/\gamma^2(qq')
                        \text{ has class in }\langle T\rangle
                        \text{ over } M .
$$
Indeed the ordered ratios $q_1/q_2$ read the first Kummer of a chosen division point, and reversing the deck makes the usual difference of the two lowers the sum of the two standard readings. The ambiguity from $d$ disappears over $M$. Replacing $q$ by $\gamma q$ changes this class by a generator of $\langle T\rangle$ since $q\,\gamma q\,\gamma^2q=T$. Hence the ratio may be taken a cube.

We claim $qq'\in L^\times M^{\times3}$. Write $qq'=z/\gamma z$ by the norm-one identity. Then
$$
        \gamma(qq')/\gamma^2(qq')=Nz/(\gamma^2z)^3.
$$
Thus $Nz$ is a cube over $M$ and its class over $L$ is in $\langle D_0\rangle$. Divide $z$ by an appropriate power of $\delta$ to make its norm a cube over $L$, altering $z/\gamma z$ only by a scalar in $L$. Divide further by a base scalar so its norm is one. Writing the result as $z_1/\gamma z_1$ gives $z/\gamma z$ equal modulo a base scalar to $Nz_1/(\gamma z_1)^3$. This proves the claim.

Normalize $q,q'$ individually by base factors to take the form
$$
          Q=\delta(1+yW),\qquad Q'=\delta(1+y'W),
                 \qquad W=\delta-1,\quad w(W)=1/3 .
$$
In fact the original $q=x\delta+y_1\delta^2$ is a unit. The orders of $x+y_1$ and $y_1W$ are distinct modulo the base value group. Hence $x+y_1$ is a unit and $w(y_1)>-1/3$. This proves the normalization with $w(y),w(y')>-1/3$.

Here is the coefficient consequence of the claim. Write $QQ'$ as a base scalar times the cube of $W^j$ times a unit, $j=0,1,2$, where the unit too is cubed. This is possible since the order of $W$ generates the quotient of the two value groups. A unit of $M$ may be written, up to a base unit, as $1+bW+cW^2$ with $w(b)>-1/3,\ w(c)>-2/3$. Its cube has integral coefficients in $1,W,W^2$, reducing coefficientwise to $1$. To see this use
$$
                  W^3=3(d_0-W-W^2).
$$
In the expansion of the cube, the coefficient of $W^k$ for $k=1,2,4,5$ has order strictly greater than $1-k/3$, while at $k=3,6$ it has order strictly greater than $-k/3$. Reduction of $W^k$ to the basis introduces at least $\lfloor k/3\rfloor$ powers of three. Thus every nonconstant summand of the expansion has coefficients of strictly positive order.

Since $QQ'$ reduces to one as a unit, its coefficients are integral and satisfy the following identity in the truncated residue ring with $W^3=0$:
$$
           QQ'\equiv (1-W/d_0-W^2/d_0)^j .
$$
But its exact coefficients in $1,\delta,\delta^2$ are
$$
       D_0(y+y'-2yy'),\qquad D_0yy',\qquad (1-y)(1-y').
$$
These are therefore integral, so both the sum and product of $y,y'$ are integral, hence so are $y,y'$ themselves. Comparing the linear terms of $QQ'=(1+W)^2(1+yW)(1+y'W)$ now gives
$$
                 \overline y+\overline y'=1-j/d_0\in\mathbf F_3 .
$$

## The possible first digits

Use $T=NQ$ as the scalar representative. Both norm values are $1$ modulo the ideal of elements of order at least one, and
$$
    NQ=D_0\big((1-y)^3+D_0 y^3\big)
          =D_0\big(1+3(-y+y^2+d_0 y^3)\big).
$$
Their product is a cube over $L$, thus of depth strictly greater than one if it is not exactly one. The two digits therefore add to zero. With $Y=\overline y,\ Y'=\overline y'$, write
$$
        f(Y)=d_0-Y+Y^2+d_0 Y^3,\qquad
              \overline t_0=f(Y)=-f(Y'),\qquad m=Y+Y'\in\mathbf F_3 .
$$
If $m=1$ then $Y=0$ or $1$. If $m=0$ then $Y^2=-d_0$. If $m=-1$ then $(Y-1)^2=d_0$. These are the three cases of $f(Y)+f(m-Y)=0$. Thus $Y,Y'$ lie in $\mathbf F_9$, and $f(Y)\in\{1,-1,i,-i\}$. In fact $f$ has no zero on $\mathbf F_3$. The two nonsplit quadratics give $Y=\pm i$ when $d_0=1$ or $Y=1\pm i$ when $d_0=-1$, and $f(Y)=\pm i$ in both cases. This proves the digit bound.

Finally if $T$ was initially defined over an unramified $L_0$ it may be normalized there to $1+3t_0$ by removing a Teichmüller cube. Its digit agrees with that just computed since a quotient of two such representatives cannot be a cube of depth exactly one. Any residual terms of depth at least two are cubes. Thus the rational digits give only $D,D^2$, already excluded. The other two classes exist exactly when $i$ belongs to the unramified field, and A7's unramified quadratic tangent directions supply the genuine mark on both. Indeed the two signs of the tangent direction there give the conjugate digits, and restriction supplies the class over every larger unramified field. This proves the theorem.

## All isogenous tangent lines of degree one modulo three

The exclusion on the second rational family extends to all parameters in [the transfer note](neighbors.md). In fact let $a'$ be any resulting parameter over a number field $P\supset\mathbf Q(\zeta)$ of degree prime to three over $\mathbf Q$, including any further rotations and sign changes of $a'$. The same argument works over every further extension of degree prime to three. No scalar on the whole second tangent line of $a'$ can yield the actual line mark, even if that scalar is used on the original model.

Choose a completion $L$ of degree prime to three. By the local isogeny estimate of C16, [the neighbor obstruction](../C16/neighbor-obstruction.md), Section 1, one has $w(a')\ge3/2$. Indeed the two original $j$-invariants on the flex curve and its flex quotient have order $n+3$, since $w(1-\omega)=n-1$ and $w(1-\omega^3)=n$ for $\omega=(3-a)/(3+a)$. This meets the lower bound $9/2$ required there. Inversion and multiplication of $\omega'$ by powers of $\zeta$ preserve the resulting lower bound $w(1-\omega')\ge1/2$.

For any parameter $A$ with $w(A)\ge3/2$ and $D_A=2A(A^2+27)\sim D$, form $p_A,q_A$ as above. We have
$$
           D_A q_A\sim2,\qquad
  \frac{p_A}{q_A^2}
    =-\frac14\,\frac{(1-A^2/9)^3}{(1+A^2/3)^2}
                         \equiv-\frac14\pmod{w\ge2}.
$$
Thus both tangent lines have exactly the same set of values of $t_*=-p_A^2 v_A^3/(D_Aq_A)$ over $L$. These comprise zero and the class $D^2/2$ with infinity handled by the limit. At a fixed value other than $0,1,\infty$ their scalars have the form
$$
       D^2(1-G_A),\qquad
            G_A=\frac{27p_A t_*}{q_A^2(1-t_*)^3}
$$
up to cubes. We claim $w(1-G_A)=\min(0,w(G_A))$. Only $G_A$ a unit needs checking. Then $t_*$ is a unit and $w(1-t_*)=1$. Since a cube cannot have leading depth one, we have $D\sim2$, $t_*\sim2$ and $t_*\equiv-2$ modulo terms of order strictly greater than one. Consequently $(1-t_*)/3$ reduces to one, $G_A$ reduces to $-1$, and the claim follows.

It follows that $(1-G_{a'})/(1-G_a)$ differs from one to depth at least two, hence is a cube. At $0,1,\infty$ the scalar is directly one of $D,D^2$ in cube classes. Thus every scalar of the neighboring line is locally a scalar of the original tangent line. The first section of this note excludes the latter. The scalar-by-scalar transfer of the marked class completes the proof.
