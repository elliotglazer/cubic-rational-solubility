# The actual line mark on the obstructed wild tangent row

This strengthens [the first-reading obstruction](tangent-local.md) for [the degree-seven tangent construction](../C09/tangent.md). Write $w(3)=1$. Suppose
$$
          n=v_3(a)\ge6,\qquad 3\mid n,\qquad
          D=2a(a^2+27)\notin\mathbf Q_3^{\times3}.
$$
We use the non-elementary markings of [V2, V3](../C09/wild.tex), as extended by A7. The nondegenerate parameters in question obey the tangent identities, in particular the comparison in [the audit](tangent-audit.md).

**Claim.** The actual first line mark is not Kummer on any of these tangent scalars over a field of degree prime to three, even after passing to its positive field. In particular using different lifts on that same scalar cannot repair the failure of the two-reading test. This assertion concerns the specified scalar family, not the Hasse principle.

Take a completion $L/\mathbf Q_3$ containing $\zeta_3$, of degree prime to three as in the previous note. Write $e_L$ for its absolute ramification index. The earlier calculation gives
$$
      e_L w(U)\ne0\bmod3,\qquad U=2(x^2-1),\qquad
      T\sim D^2(1+9/Y),\qquad Y=az/3.
$$
Indeed $x^2-1\sim z^2+27\sim z^2$ since $w(z)\le 2-n$. In fact $T$ can be taken a unit with $w(T-1)=1$. To see this, normalize the signed unit part of $D$ to $1+3c\bmod9$, $c=\pm1$. If $w(Y)<1$ the correction has depth bigger than one. If $w(Y)=1$, the earlier cube calculation gives $Y/3\equiv-c$ in the residue field. Thus $9/Y$ has digit $-c$ and the representative for $T$ has digit $2c-c=c\ne0$ as well. In particular $\tau=\epsilon\kappa(T)$ is nonzero on $G_L$, since $3\nmid e_L$. Likewise $d$ is nonzero.

We will construct an opposite local first Kummer $W$ on $J$ with
$$
                  W_h=0,\qquad W_{b^*}=\alpha ,
$$
where $\alpha$ is a nonzero unramified scalar character. Signs coincide over $L$. The residual pairing with the extra two terms
$(\Delta_t-d)b+\mathcal D z$ of the genuine Kummer in the audit is then the pairing of $\alpha$ with $\epsilon\kappa(U)$, up to sign and unit Kummer classes. It is nonzero by the unramified local invariant formula. By local Kummer orthogonality the original mark therefore cannot be genuine even locally.

## 1. Two reciprocal scalar conditions at depth one

Write $K(V)$ for the first elliptic Kummer image on $E(V):Y(Y+V)=X^3$ over $L$, viewed as a subspace of $H^1(L,\mathbf F_3)$ via the fixed root of unity. Use the usual deck on $E(T)$ and the reverse deck on $E(1/T)$. The first action digit is then $\tau$ on both. Given a common first class $s\in K(T)\cap K(1/T)$ take any two-layer Kummers $(s,b_s)$, $(s,b'_s)$ in these conventions. Their lower difference is a character since both differentials are $-\tau\cup s$.

**Lemma.** For every such $s$, $b_s-b'_s$ is a unit Kummer class.

For $s=0$ both lowers are actual first Kummers of unit parameters and have zero valuation modulo three. Otherwise let $M/L$ be the cyclic cubic field cut out by $s$, with generator $\gamma$ labeled by $s(\gamma)=1$. The ordered elliptic divisions give elements $q,q'\in M^\times$ with
$$
         \operatorname{Tr}q=\operatorname{Tr}q'=0,\qquad
         Nq=T,\qquad Nq'=1/T .
$$
Use the same generator $T_0=(0,V/2)$ in the short model for both standard decks, and the same orientation of the common first coordinate. Explicitly with $\lambda Q=P$ the three divisions of the point have the form $Q+jT_0$ and $q_j=-V/x(Q+jT_0)$. They are roots of $q^3+3x(P)q-V=0$. Move the point within its two-layer Kummer class to avoid exceptional denominators. On restriction to $M$ the standard lower is the first Kummer of $Q$, computed up to a common sign by
$$
           q_1/q_2=-\frac{y(Q)+V/2}{y(Q)-V/2}
                                    \sim y(Q)-V/2 .
$$
These identities also follow directly from the chord formulas in V10. Reversing the deck reverses the second coordinate relative to a fixed first coordinate, so use the sum of the two standard lowers for the lower difference in the lemma. More explicitly one may negate the point on the second curve to give the same first for the standard deck. Its two-layer cocycle then has the same top and negative lower in those coordinates, since the two division maps differ by a sign on the first layer and agree on the second. The ambiguity of a lift of $T_0$ adds at most a multiple of $s$. The two actual first readings $s$ are themselves unit classes.

By Hilbert 90 write $q q'=y/\gamma y$. The product of the two displayed ratios equals $Ny/(\gamma^2 y)^3$, up to inversion if the indexing is reversed on both. Therefore $b_s-b'_s$ equals $\pm\kappa(Ny)$ up to a multiple of $s$, by restriction to $M$. In the unramified case the normalized valuation of $Ny$ is divisible by three. In the ramified case we show $3\mid v_M(y)$, with $v_M$ the integral valuation on $M$.

Let $b$ be the lower break, so $v_M(\gamma\pi/\pi-1)=b\ge1$ for a uniformizer $\pi$. Then
$$
 v_M((\gamma-1)u)\ge v_M(u)+b
$$
with equality when $3\nmid v_M(u)$, by expansion in $\pi$ with fixed residue representatives. Put $e=e_L$, so $v_M(3)=3e$. Both $q$ and $q'$ are units reducing to 1 since their norms reduce to 1. Write $r=v_M(q-1)>0$. With $t=\gamma q/q-1$ and $t'=\gamma^2q/q-1$ the trace gives $t+t'=-3$ and
$$
           Nq=q^3(1-3+tt'),\qquad v_M(tt')\ge2(r+b).
$$
If $r<e$ and $r\le b$, then $q^3-1$ has valuation $3r$ strictly less than both $3e$ and $2(r+b)$, contradicting $v_M(T-1)=3e$. The same applies to $q'$.

Suppose $b\ge e$. We have $r\ge e$ and
$$
           (\gamma-1)^2(q-1)=-3\gamma q ,
$$
hence $r+2b\le3e$. It follows that $r=b=e$ and likewise $v_M(q'-1)=e$. If $v_M(q-q')=e$, applying the inequality twice gives exact valuation $3e$ for $(\gamma-1)^2(q-q')$ since $e,2e$ are prime to three. But this equals $-3\gamma(q-q')$, of valuation $4e$. Therefore $v_M(q-q')>e$. The norm formula above gives $v_M(Nq-Nq')>3e$, impossible for $T,1/T$ at depth one. This proves $b<e$.

It now follows that both $q-1,q'-1$ have valuation strictly greater than $b$. Hence $v_M(y/\gamma y-1)>b$, forcing $3\mid v_M(y)$ by the same uniformizer calculation. This proves the lemma.

**Consequence.** For an unramified common upper $\alpha$, its lower difference belongs to $K(T)+K(1/T)$. Indeed for any other common upper $s$ the two-layer Weil cups of actual Kummers vanish on the two elliptics separately. Subtracting them yields
$$
           \operatorname{inv}\big((b_\alpha-b'_\alpha)\cup s\big)
              =\pm\operatorname{inv}\big((b_s-b'_s)\cup\alpha\big)=0 .
$$
One may divide each Weil form by its nonzero scalar before subtracting. The upper action correction is identical since the first digit is $\tau$ on both curves. The last equality is the lemma. Each first Kummer image is self-annihilating by local duality, proving the consequence. Unramified classes belong to both first spaces since both first spaces consist of units.

## 2. An explicit 3-torsion comparison at the two components

Write $\ell=\sqrt{-3}$, $\Delta=r_1-r_2=D/27$, so $w(\Delta)=n$. Choose the square roots of $r_1,r_2$ near 1 and put
$$
 A=-\frac{(\sqrt{r_1}+\sqrt{r_2})^2}{T},\qquad
 B=-\frac{(\sqrt{r_1}-\sqrt{r_2})^2}{T},\qquad
 \delta=\frac{\Delta}{(\sqrt{r_1}+\sqrt{r_2})^2}.
$$
Thus $w(A)=0$, $B=A\delta^2$, $A\delta=-\Delta/T$. In the genus-two equation $TX^3=(Z-r_1)(Z-r_2)/Z$ take $Y_0=2Z-TX^3-r_1-r_2$. Then
$$
              Y_0^2=T^2(X^3-A)(X^3-B).
$$
There are two charts of the same normalized shape
$$
 \begin{array}{c|ccc}
        & u& y& \text{constant}\\ \hline
  \text{far} &1/(sX)&Y_0/(TX^3)&s^3=4/A\\
  \text{near}&X/s'&Y_0/\Delta&(s')^3=4B
 \end{array},
 \qquad y^2=(1-4u^3)(1-4\delta^2u^3).
$$

In either chart there is a polynomial identity over $L$ in the normalized variable
$$
 \begin{split}
    (1-4u^3)(1-4\delta^2u^3)&=R(u)^2-4Q(u)^3,\\
    R(u)&=\ell(r_0+r_1' u)+\delta r_2' u^2+4\delta r_3' u^3,\\
    Q(u)&=q_0+q_1u+(\delta/\ell)q_2u^2 ,
 \end{split}
$$
where $(r_0,r_1',q_0,q_1)=(-1,2,-1,1)+O(\delta/\ell)$, $r_2',q_2$ are units, and $r_3'=1+O(\delta/\ell^3)$.

Here is the Hensel calculation. For the top three equations in descending order use
$$
  (r_3')^2-\delta q_2^3/(4\ell^3)=1,\quad
  8r_3'r_2'+4q_1 q_2^2=0,\quad
  \frac{\delta}{4\ell}(r_2')^2+2r_3'r_1'+q_1^2 q_2+
                  \frac{\delta}{\ell}q_0 q_2^2=0 .
$$
Their reduction has the solution $(r_3',q_2,r_2')=(1,-4,-8)$ with invertible Jacobian in that order after reordering the equations. For the bottom four coefficients write the other four unknowns as their indicated initial values plus $\delta/\ell$ times integral variables. Subtract the limiting identity $\ell^2(2u-1)^2-4(u-1)^3=1-4u^3$ and divide these equations by $\delta\ell$. They are integral, and their linear part in the new four variables modulo the maximal ideal is
$$
             2(2u-1)\,dr+4(u-1)^2\,dq ,
$$
with $dr,dq$ of degree at most one. This map is invertible by coprimality. The reduced top equations are independent of these variables. Hensel gives the assertion, including the bound on $r_3'-1$ from the top equation.

The function $y-R$ has divisor three times the two points above the roots of $Q$ with $y=R$, minus three times the infinity pair. Indeed the two roots are distinct and nonzero, $R$ cannot vanish on them by smoothness, and $r_3'\ne\pm1$. Thus the divisor divided by three gives a 3-torsion point. Its image by $\lambda$ is nonzero. Otherwise its effective degree-two pair would be deck-invariant, since this pair is not a hyperelliptic fiber and is the unique effective divisor of its class. But a set of two nonzero finite roots cannot be invariant under multiplying $u$ by $\zeta$.

Take the deck $X\mapsto\zeta^{-1}X$ as in V4. In the far chart the divisor is carried by $g$ to the $\kappa(T)(g)$ deck translate, because $4/A\sim T$ and $u=1/(sX)$. In the near chart it is carried to the $\kappa(TD)(g)$ translate since $4B\sim1/(TD)$ and $u=X/s'$. In the first two action layers on $F$, the digits on $t,e$ are $\tau,\tau+d$. Since $d\ne0$, the two constructed 3-torsions therefore have nonzero tops exactly on the $t$ and $e$ axes respectively. This argument uses the characters, so also applies when their kernels coincide or one character is zero.


## 3. A far point and its two lower coordinates

Take $X=\ell^2$ and the branch with $Z=1+\ell^3(1+o(1))$, meaning $(Z-1)/\ell^3$ has residue 1. It exists by substituting $Z=1+\ell^3 t$ and lifting the simple root $t=1$ of the reduced equation $t^2=1$. Here $w(r_i-1)\ge n$ and $T$ has residue 1. Denote this point by $P$, and use the divisor $P-P_\infty$ where $Z$ is infinite at $P_\infty$. Its first readings are $[Z]$ up to the unit class $[T]$ on $t$, and zero on $e$. More precisely the first $t$ reading is $[Z/T]$, because of the regularized value $T$ at infinity. Accordingly one can use the torsion translation supplying $[T]$ to leave upper $\alpha t$ with $\alpha$ a nonzero unramified class. The unramified assertion follows by reducing the equation $(1+\ell b)^3=Z$ to $b^3-b=1$, since the residue degree is prime to three.

Write $T_t=P_0-P_\infty$. It has raw readings $[T],0$. Thus the corrected divisor is
$$
                        P+P_0-2P_\infty .
$$
The hyperelliptic involution interchanges $P_\infty$ and $P_0$ and fixes $X$. In the far chart these two points are $(u,y)=(0,1),(0,-1)$. On the limiting elliptic $y_f^2=1-4u^3$ they are the two fixed points as well. In the near chart they are the two infinities. We will use the corrected divisor throughout, including on the limiting elliptic.

For clarity recall the 3-Kummer evaluation rule on a hyperelliptic or elliptic curve over a field containing $\mu_3$. If $\operatorname{div}f=3D_q$ then evaluating $f$ on a degree-zero divisor gives, up to the common orientation, the Weil cup of its three-division cocycle with $q=[D_q]$. This is the same rule used in V4. It follows by moving divisors and applying reciprocity to a chosen third of the tested divisor. At zeros and poles regularization by a cube of a local parameter leaves the value modulo cubes unchanged. With $\lambda^2=-3$ this reads the two-layer Kummer. If the test $q$ has nonzero top in one coordinate, the restriction of the reading to the field defining $q$ is a nonzero multiple of the corresponding lower plus a linear combination of the uppers. Indeed the first kernel is isotropic for the three-Weil form and the induced top-to-bottom pairing is the nondegenerate residual Hermitian form, diagonal on $t,e$. We need only the nonzero coefficient. All comparisons of functions below are modulo cubes. Principal units of depth strictly greater than $3/2$ are cubes by the logarithm.

**Far comparison.** The limiting elliptic is
$$
        y_f^2=1-A/X^3,\qquad u=1/(sX).
$$
It is isomorphic over $L$ to $E(1/T)$ with reversed deck. In fact $-AT/4$ is a cube near 1 and the coordinates are
$$
      X_E=\sqrt[3]{-AT/4}/(TX),\qquad Y_E=(y_f-1)/(2T).
$$
Use the value $y_f$ at $P$ defined by $y_f=y/\sqrt{1-B/X^3}$ with square root near 1. At $P$ one has $w(u)=-1$, $w(y)=-3/2$ and $w(B/X^3)=2n-3$. The bounds of Section 2 imply
$$
       (y-R(u))/(y_f-\ell(2u-1))\sim1 .
$$
Indeed the perturbation in $R$ has valuation at least $n-3$, and the denominator has valuation $-3/2$. The same comparison holds at $u=0,y=\pm1$, since the functions there are units agreeing to depth at least $n$. Thus the two Weil readings agree over the field killing $\tau$. On the limiting elliptic the testing function $y_f-\ell(2u-1)$ has divisor three times the point $(1,\ell)$ minus three times the elliptic infinity, and has nonzero top since that point is not deck-fixed.

The corrected elliptic divisor has first reading $[Z]$ up to orientation. Indeed
$$
          \frac{y_f-1}{2T}\sim \frac1{T(Z-1)}
$$
at the far point, by replacing $r_i$ with 1 to depth $n-3/2$ and using $(Z-1)^2/Z\sim T$. The right side has class $[Z]$. The correction $P_0-2P_\infty$ on the limiting elliptic is a multiple of three times a fixed torsion relative to the elliptic infinity, since $(0,-1)$ and $(0,1)$ are opposite. Thus the upper agrees after orientation. Denote the actual lower on the corrected surface divisor by $b_t$ and that on the elliptic by $b'_\alpha$, with the same upper $\alpha$.

It follows that
$$
                   b_t-b'_\alpha\in\langle\alpha,\tau\rangle .
$$
To check the possible sign or unit in the evaluation, first both differentials equal $-\tau\cup\alpha$ by the matched deck choice. The restricted equality of Weil readings gives $c_1 b_t-c_2 b'_\alpha$ a multiple of $\alpha$ on the group killing $\tau$ for nonzero constants $c_i$. If $c_1\ne c_2$, then $b'_\alpha$ restricted there would be invariant under conjugation since $b_t-b'_\alpha$ is a global character. But its conjugation by an element with $\tau=1$ changes it by $\alpha$ on that group. The latter restriction is nonzero since $\tau$ has unit depth 1 and $\alpha$ is unramified. This proves equality of the constants, and lifting back adds at most $\tau$.

**Near comparison.** Work over the field killing $\tau+d$ and use $u=X/s'$. Divide $y-R(u)$ by $X^3$, a cube, for regularization at the infinity pair. Its values at $P_\infty$ and $P_0$ are respectively
$$
      (T/\Delta)(1+r_3'),\qquad (T/\Delta)(-1+r_3') .
$$
Both are nonzero. To evaluate the contribution of the second relative to the first, use
$$
                    (r_3')^2-1=\delta q_2^3/(4\ell^3).
$$
Since $(\sqrt{r_1}+\sqrt{r_2})^2\sim4$ and $\Delta\sim D$, we have $\delta/4\sim D/16$, and dividing by $(1+r_3')^2\sim4$ gives
$$
               \frac{r_3'-1}{r_3'+1}\sim D/64\sim D .
$$
Thus the ratio contributes a multiple of $d$, harmless below.

At $P$ the numerator after multiplying by $\Delta$ differs from $Y_0+TX^3$ by terms of relative depth at least $n/3$. Indeed $w(Y_0)=3/2$, $w(u)=1-2n/3$, and the linear term has depth at least $n+1/2+1-2n/3$ before division by $Y_0+TX^3$. The constant, quadratic and cubic error terms have higher valuations. It follows that the ratio of the regularized value at $P$ and that at $P_\infty$ is
$$
             \sim \frac{Y_0+TX^3}{2TX^3}
                    \sim \frac{Z}{Z-1},
$$
of class $[T]-[Z]$. Combining with the other infinity ratio, the evaluated character lies in the span of $d,\tau,\alpha$. By the near top calculation this proves that the lower $b_e$ on the corrected divisor lies in the same span after restriction. Lifting back adds at most a multiple of $\tau+d$. In particular
$$
                       b_e\in\langle d,\tau,\alpha\rangle
                              \subset K(T)+\langle\tau+d\rangle .
$$

## 4. Shortening to the original lattice

By Section 1 and the far comparison the lower $b_t$ can be made equal to $b_\alpha$ on $E(T)$, changing the two lowers by classes in $K(1/T)$ and $K(T)$ respectively. On the surface the needed pure $t$ corrections are available by the near-pair identity of V5 and A8, which applies over every extension since $w(r_1-r_2)=n\ge6$. Also the $e$ lower can be offset by a pure $e$ torsion lower of class $\tau+d$ on $F$ and an arbitrary lower in $K(T)$ on the other first elliptic. Thus on $Y$ there is a genuine two-layer Kummer of upper $\alpha(t-\beta_1)$ whose lower $\xi$ satisfies
$$
                \xi_t+\xi_{\beta_1}=0,\qquad
                \xi_{e_1}+\xi_{e_2}+\xi_e=0 .
$$
These equalities are literal on the positive local group since the lower differences here are scalar characters. The two equalities say $\xi\in H^\perp$ for $H=\langle Q,t-\beta_1\rangle$, $Q=e_1+e_2+e$. Continue the actual Kummer through three layers and apply $g=\lambda$ as in the marking lemma of V5. The numerator $U_3$ lies in $\lambda\Lambda_J$ since its upper is in $H$ and its lower in $H^\perp$. In particular $gU_3=\lambda^2W$ gives the required first Kummer on $J$, with $fW=\alpha(t-\beta_1)$. Hence $W_h=0$ and $W_{b^*}=\alpha$. This proves the claim by the pairing at the start.
