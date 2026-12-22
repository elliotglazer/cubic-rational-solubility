# The mixed genus-two factor in the radical Hesse family

Proof note. Use fano-L-family.md, fano-negative-pilot.md §§1, 10, 11 and fano-L-constant.md, setting aside the finite sets there. Scalar parameters refer to \(y(y+\tau_{\rm mod})=x^3\) in the first elliptic Kummer.

## 1. Model of the mixed surface

Set \(d_0=2m(m^2-1)\). On \(J'=E_1\oplus E_2\oplus C\), take \(b\) to be the actual lifted elliptic axis of norm 3. The principal neighbor of \(C\) along \(b\) is a product of this elliptic axis and a principally polarized surface \(F\). Indeed dividing \(b\) by \(\lambda\) gives a unit-norm elliptic embedding. The old embedding composed with the quotient isogeny kills the first kernel and factors through it. Likewise the norm-three embeddings defining \(E_1,E_2\) become elliptic factors of \(J'\). In the new lattice put
\[
           \beta=b/\lambda,\qquad t=\lambda b^*+\beta,\qquad e=e .
\]
Use sign-compatible lifts as in §11 with \(b\cdot b^*=1,\ b\cdot e=e\cdot b^*=0\), using Hermitian pairings. Modulo \(\lambda\) the Gram matrix on \(e,t\) is \(\operatorname{diag}(1,-1)\). The residual characters are odd on \(e\), additive on \(t\). After removing the sign the first digit is diagonal on \(e,t\), equal to \((\tau+d,\tau)\). This follows by substituting in the displayed basis and using the exact elliptic character on \(b\).

Generically \(F\) is geometrically indecomposable. Otherwise both elliptic factors would be preserved by the order-three automorphism, acting nontrivially on each, so both would be equianharmonic. The bounded-index changes of lattices would leave only finitely many geometric principally polarized fivefolds, excluded by Torelli as in the earlier reductions. Thus \(F\) is generically the Jacobian of a genus-two curve with this order-three action. It descends to \(\Q(m)\), since Torelli isomorphisms lift uniquely to the curve, including the sign represented by the hyperelliptic involution. Its quotient by the order-three action has genus zero and there are four fixed points by Riemann--Hurwitz. The four branch exponents are \(1,1,-1,-1\) up to reversal. Their signed partition is Galois stable because the deck operator is conjugated by the cyclotomic sign. The two differences of the ramification points in the separate pairs give a basis of \(F[\lambda]\). Indeed the only relation on degree-zero branch divisors modulo three comes from the deck eigenfunction defining the cover, since a function with invariant divisor is a deck eigenfunction. Thus one pair consists of two rational points and the other is conjugate over \(\Q(\zeta)(m)\).

Choose a quotient coordinate \(z\) giving the rational pair as \(0,\infty\). Up to reversing the Kummer generator the equation is
\[
             x^3=C_0(z-r)(z-\bar r)/z .
\]
Here \(C_0\) is rational over the parameter field since the eigenfunction with the requisite divisor descends by linear descent. For \(T=P_0-P_\infty,\ E=P_r-P_{\bar r}\) the functions \(z,(z-r)/(z-\bar r)\) have evaluations modulo cubes
\[
 f_T[T]=C_0^2 r\bar r,\quad f_E[E]=
 \frac{r\bar r}{C_0^2(r-\bar r)^4},\qquad f_T[E]=r/\bar r .
\]
Use \(x,1/x\) as the local parameters. By the 3-Kummer interpretation of fano-L-constant §3 the diagonal readings are the first digits weighted by opposite residual norms and a common factor. The off-diagonal reading is zero. Thus \(r/\bar r\) is a cube. By Hilbert 90 a rational rescaling of \(z\) gives \(r=u^3\). The two diagonal characters in order \(t,e\) are proportional with the same factor to
\[
              \kappa(C_0),\qquad \kappa(C_0)-\kappa(r-\bar r).
\]

Write \(f=u/\bar u\) over \(\Q(\zeta)\). All zeros and poles of \(f\) are amongst \(0,1,-1,\infty,\pm1/\sqrt{-3}\). Indeed \(F\) has good reduction geometrically away from these points by the isogeny construction. A zero or pole would give a collision of opposite exponents, yielding toric reduction. Scale the branch positions to \(0,a,1,\infty\) with \(a\to0\). In the model of the marked rational curve with components in \(z,z/a\), the radicand up to a constant is \((1-a/z)(z-1)\). It is a unit at the node in coordinates \(z,a/z\). After a scalar extension the cover is étale over this node. Each component is connected upstairs with two simple branch points and hence rational normalization. The two rational curves meet at three nodes, giving toric rank two.

No zero or pole can be rational since \(f\bar f=1\). The difference of the characters is nonconstant. Thus \(f\) is a constant times a nonzero power of \((1+\lambda m)/(1-\lambda m)\), where \(\lambda^2=-3\). For absolute exponent \(N\), the \(3N\) points where \(f^3=1\) are distinct, and at each the valuation of \(r-\bar r\) is one modulo three. These points lie among \(0,\pm1\) by the known first-digit difference \(d\). Hence \(N=1\), with constant a cube root of unity. Interchange the conjugate points and rescale \(z\) rationally as necessary. The final model is
\[
 r=(1+\lambda m)^3,\qquad h=r-\bar r=6\lambda m(1-m^2)\sim d_0
                 \quad\bmod (K^\times)^3,\qquad C_0\sim 1/\tau_{\rm mod}.
\]
For the last sign use the elliptic ratio for \(E_2/E_1\), namely \(1/d_0\) by fano-L-family §3. Writing the common scalar digit as \(\epsilon\kappa(\tau_{\rm mod})\), we have \(d=\epsilon\kappa(d_0)\), so the proportionality constant on \(F\) above is \(-\epsilon\).


## 2. A tritangent and an outer-disk evaluation at 3

Suppose \(n=v_3(m(m^2-1))\) is a positive multiple of three, \(C_0\) a unit over the unramified quadratic field \(k\) over \(\Q_3\). We identify scalar readings with radicands throughout. Work over \(k(\zeta)\) for the evaluations. Let
\[
     H=C_0 h,\quad a=2C_0(r+\bar r),\quad y=2C_0 z-C_0(r+\bar r)-x^3.
\]
Thus \(y^2=x^6+a x^3+H^2\). Let \(u\) be the cube root of \(r/\bar r\) closest to one, \(A=(1+u)/(1-u)\), and choose \(B\) satisfying
\[
 B^3=\frac{2H(1-A^2)^3}{(1+3A^2)^2}.
\]
For \(\xi=\zeta\), put
\[
 X=-\frac{2\xi AB}{1-A^2},\qquad
 Y=\frac{\xi^2B^2(1+3A^2)}{(1-A^2)^2},\qquad c_*=\frac{1-\xi^2}{2}B .
\]
Write \(Q(x)=x^2-Xx+Y\). Take the degree-zero divisor \(Z\) consisting of the two points with \(Q(x)=0,\ y=c_* x^2\), minus the two infinities. Then
\[
                      (1-\sigma)Z=P_r-P_{\bar r}
\]
in the Jacobian, where \(\sigma(x,y)=(\xi x,y)\). Indeed \(G(x)=Ax^3+Bx^2-H\) satisfies
\[
       x^6+a x^3+H^2-G(x)^2
       =(1-A^2)x^2 Q(x)(x^2-\xi X x+\xi^2Y).
\]
For the coefficient of \(x^3\) use \(a(1+3A^2)+2H A(3+A^2)=0\). At the roots of \(Q\) one has \(G(x)=c_*x^2,\ G(\xi x)=-G(x)\), by reduction modulo \(Q\). Thus \(y-G(x)\) has divisor giving the asserted relation, since twice \(P_{\bar r}\) minus the two infinities has class \(P_{\bar r}-P_r\). In particular \(Z\) is 3-torsion.

More precisely \(3Z=\operatorname{div}(y-P(x))\), with \(P=c_*x^2+(P_1 x+P_0)Q\) determined by
\[
       (2x-X)(P_1 x+P_0)\equiv 3(x^3+a/2)/c_*-2c_* x\bmod Q .
\]
Indeed \(3Z\) is principal. A function with the requisite poles lies in the span of \(1,x,x^2,x^3,y\), and cannot be a polynomial in \(x\) since the selected points are not paired by the hyperelliptic involution. Differentiating gives the displayed condition and thus the coefficients uniquely.

Use the valuation normalized by \(v(3)=1\). We have
\[
 v(H)=n+3/2,\quad v(A)=-n-1/2,\quad
 v(B)=-n/3-1/2,\quad v(c_*)=-n/3,\quad
 v(X)=2n/3,\quad v(Y)=4n/3+1.
\]
These imply the roots used above are distinct. To solve for \(P_1,P_0\), write the right hand side of the congruence as \(R_1 x+R_0\) after reduction. Then
\[
       P_1=\frac{X R_1+2R_0}{X^2-4Y},\qquad
       P_0=\frac{-2Y R_1-X R_0}{X^2-4Y}.
\]
As \(v(R_1)=-n/3,\ v(R_0)\ge n/3+1\), this gives \(v(P_1)=-n,\ v(P_0)\ge1-n/3\). Consequently on points with \(x\) a unit,
\[
                (y-P(x))/(-P_1x^3)\equiv 1
                    \quad\text{to valuation at least }2n/3 .
\]
This ratio is a cube in the field of definition, by the local logarithm since \(2n/3>3/2\). The evaluation of \(3Z\)'s function on differences of such points is therefore trivial modulo cubes over the field where \(B\) is defined.

## 3. Identifying the tritangent with the needed lifted coordinate

Take \(c\in\F_3\) such that \(\theta=c d\) locally, using the geometric inertia ratio at the cusp \(0,1,-1\) near \(m\). This equality holds since any residual unit in the quotient tends to a cube at these cusps and the distance has valuation at least three. At \(1\) for example \(v d_0=2m(m+1)^2\to8\), where \(v=(m+1)/(m-1)\). Use the shifted lifts
\[
       e'=e-c b,\qquad b^{*'}=b^*+c e+c^2 b .
\]
Modulo \(\lambda\), \(D e'=(\tau+d)e'\). Choose the lift \(e'\) perpendicular to the true \(b\)-axis by adding \(3c b^*\), which does not change its residual class or its first digit on \(C\). On \(F\) the projected basis modulo \(\lambda^2\) is
\[
                    e_F'=e-c\lambda t,\qquad t_F'=t+c\lambda e .
\]
The second vector is the projection of \(\lambda b^{*'}\), and the two are perpendicular modulo \(\lambda^2\). The second digit of inertia on the first vector has zero \(t_F'\)-component. Indeed \(\rho e\) has \(b\)-coefficient \(-\lambda\theta\) to first order. Its \(b^*\)-coefficient is minus three times this by exact orthogonality to \(b\), giving second digit \(-\theta\) towards \(t\) on \(F\). The basis change adds \(c d\).

This normalization may be read on geometric inertia before specialization, taking \(u\) to tend to 1 at the chosen cusp and using unit scalar parameter there. The line of \(e_F'\) modulo \(\lambda^2\) is the unique lift of its residual line on which that inertia acts by its scalar character **through the second digit**, in the sense of invariance modulo \(\lambda^3\). Indeed adding \(\lambda k t\) changes the indicated second digit by \(-k d\) and geometric \(d\) is nonzero there. This criterion depends only on the line modulo \(\lambda^2\), as the residual action is trivial on geometric inertia.

To identify this lift, use the compact-type reduction of the genus-two curve in characteristic zero at the cusp. After the base change adjoining a cube root of a local parameter, the six branch points of the hyperelliptic presentation form a triple of valuation \(2/3\) and a triple of valuation zero. In the \(x\)-line model with components in \(x\) and \(x/H^{2/3}\) the latter triple reduces on the outer component and the former on the inner. The double cover is ramified at the node since each triple has odd cardinality. Explicitly the outer normalization has equation \(Y^2=x(x^3+a)\) with \(Y=y/x\) on the limit, and the inner has \(Y'^2=1+a X^3\) with \(X=x/H^{2/3},\ Y'=y/H\). The two smooth elliptic components meet at their ramification point over the node. To see the normalization at the node, the equation looks like \(y^2=x^3\) times a unit in coordinates \(x,H^{2/3}/x\), since \(H^2/x^3=(H^{2/3}/x)^3\). Up to extracting a square root of the unit this gives local coordinates \(x=s^2,\ H^{2/3}/x=t^2,\ st=H^{1/3}\). Additional unramified extensions are harmless over the geometric residue field.

Its Jacobian thus has good reduction, the product of those two elliptics. Geometric inertia acts trivially on the outer component, and by a nontrivial deck power on the inner. The difference \(E\) reduces on the inner and \(T\) on the outer. Both points in the effective part of \(Z\) reduce on the inner as well: in the characteristic-zero cusp valuation the quadratic coefficients have valuations \(2/3,4/3\), with the two scaled roots finite and nonzero. The outer degree-zero contribution consists of twice the node minus the two infinities and is principal by the hyperelliptic map. Thus \(Z\) lies in the inner factor of the specialized prime-to-residue-characteristic torsion, which has scalar inertia on its full Tate lattice. This proves that the lift of the \(e\)-direction supplied by \(Z\) is the normalized lift \(e_F'\) up to an invertible scalar modulo \(\lambda^2\).

These statements compare lines of finite torsion on a common geometric generic fibre. Equality there persists on the smooth open by finite étale continuation. The residue choices at any specialization sufficiently close to that cusp use the same branch of \(u\). Allowing a new twist \(C_0\) does not affect the comparison since it acts by deck scalars. Finally
\[
              B^3\sim C_0/h\quad\bmod (K^\times)^3
\]
over the relevant positive field, since \(1+3A^2=4(u^3-1)/(u-1)^3\). Thus the field for the evaluation in §2 adjoins just the radical with character \(\tau+d\).

It follows that if differences of unit-\(x\) points supply a local Kummer supported on the \(t\)-direction, their actual lift to length two has lower \(e_F'\)-coordinate zero modulo \(\langle\tau+d\rangle\). Indeed this coordinate is tested by the ordinary 3-Kummer pairing against \(Z\), after restriction to the field killing \(\tau+d\). The first coordinate along \(e_F'\) vanishes, and the two directions are perpendicular through the two layers, so scale and a multiple of the first \(e_F'\)-coordinate are immaterial. With additive lower coordinate the conclusion is zero outright, since the restriction kernel along the odd character has opposite sign. These conclusions also hold for projected differences after sign idempotents or trace.



## 4. The two ordinary local Kummers

At the same place, allow any finite extension of \(\Q_3\) and assume merely \(n=v_3(m(m^2-1))\ge2\), so \(v_3(h)>3\). Let \(K(U)\) denote the odd scalar Kummer for \(y(y+U)=X^3\). The two odd projections on \(F\), namely \(t\) in grade \(F^\chi\) and \(e\) in grade \(F\), are
\[
                    K_t=K(C_0),\qquad K_e=K((C_0 h^2)^{-1}).
\]
The corresponding additive projections are their exact annihilators. In either grade the ordinary Kummer splits by coordinates.

Indeed one can first work over the cyclotomic quadratic extension and take sign eigenspaces at the end. Put \(v=(z-r)/(z-\bar r)\). If \(z\) is a noncube then \(v_3(z-r)\le3/2\), since \(r\) is a unit cube. Thus \(v\) is a cube and \(x^3=C_0(z-r)^2/z\) up to cubes. This is exactly the test for the elliptic descent value \(z/r\) with parameter \(C_0\), up to taking inverses. For detail put \(Y=r/(z-r)\). The condition is \(Y(Y+1)\sim C_0\). Upon putting \(y=C_0Y\), this gives \(y(y+C_0)\sim1\) and \(r/z=Y/(Y+1)\sim y^2\). Conversely any such nontrivial class gives the corresponding \(z\), with the same estimate and therefore a point on the original curve.

If \(v\) is a noncube then \(1-v=h/(z-\bar r)\) has valuation at most \(3/2\). Therefore \(z\sim1\), and the equation becomes
\[
                 x^3\sim C_0 h^2 v/(1-v)^2 .
\]
Set \(Y=v/(1-v)\). This is the elliptic test for \(v\) with parameter \((C_0 h^2)^{-1}\). Indeed \(Y(Y+1)\sim(C_0 h^2)^{-1}\), and multiplying \(Y\) by this parameter gives a cube product. Again it is reversible for a nontrivial class. When both evaluations are cubes there is nothing to test. These calculations give the claims on divisor classes: points over arbitrary finite extensions can be treated there and normed down, since elliptic Kummer subgroups are stable under corestriction. Use a rational branch point as base. The values at \(0,\infty,r,\bar r\) agree with the formulas by regularization, or by local constancy away from the branch divisor. The comparisons commute with the sign decomposition because the radicands represent rational classes, with the extra sign in the \(v\)-function exactly the sign of its two interchanged branch points. In particular the odd \(e\) coordinate is tested over the base by the odd elliptic space with parameter \((C_0 h^2)^{-1}\).

## 5. The special unramified quadratic place for nonzero unit d

Let \(k=\Q_3(i),\ i^2=-1\), with \(n\ge3\) a multiple of three. Identify unit cube classes via \(1+3a\leftrightarrow a\in\F_9\) after dividing by a Teichmüller unit. Suppose \(d_0\) is a nonzero unit class \(D=\pm1\), and let \(\tau_{\rm mod}\) have class \(i\) or \(-i\), say \(i\). Here are the four odd dimensions:
\[
\begin{array}{c|cccc}
   D& K_1&K_t&K_2&K_e\\ \hline
   1&2&2&1&2\\
  -1&2&2&2&1.
\end{array}
\]
Indeed the parameters have classes \(i,-i,i-D,i+D\), respectively. All classes in \(K(a)\) for unit parameter are units. For a nonzero residue \(u\ne-1\) and a candidate descent value \(y=[u](1+3s)\), with brackets Teichmüller lifts, the condition that \(y(y+1+3a)\) be a cube is
\[
          (1-u)s=-a+(u(u+1))^3 .
\]
This is reduction modulo nine including the Teichmüller carry, using inverse Frobenius \(v\mapsto v^3\) on \(\F_9\). The missing residues and nonzero valuation choices give only multiples of \(a\). Substitution of the seven \(u\)'s gives the displayed dimensions. Each one-dimensional space is the line through the parameter.

We need two outer evaluations with a controlled next digit. First \(d t\) has a Kummer lift with lower \(e_F'\)-coordinate zero modulo \(\langle\tau+d\rangle\). Indeed \(K_t\) is the unit plane, generated by the \(u\ne0,-1\) values just used, and those with \(u\notin\F_3\) give both dimensions. Use actual points with \(x\) a unit, subtracting other such points to produce differences. For \(a=-i\) the readings for \(u\notin\F_3\) are \(s=\pm1+b i,\ b\in\F_3\), so their differences span. Section 3 applies.

Second, the additive unramified \(t\)-line has a lift with lower \(e_F'\)-coordinate zero. Choose an outer point over \(k\) with \(z\equiv i\bmod3\) after normalizing \(r\) to reduce to 1 by a rational cube. Start with an \(x\) lifting the required nonzero residue and use the unit derivative in \(z\). Now multiply \(x\) by \(1+\lambda i\) and solve for the nearby \(z'\) over \(k(\zeta)\). Then
\[
     z'/z\equiv1+\lambda^3(i^3-i)(i-1)/(i+1)\bmod\lambda^4 .
\]
The coefficient of \(\lambda^3\) has nonzero trace to \(\F_3\). This gives precisely a nonzero unramified Kummer radical by substituting \(1+\lambda U\) into its cubic equation and reducing to Artin--Schreier. The other descent coordinate vanishes. Project the divisor difference to the appropriate sign. The lower additive coordinate along \(e_F'\) is zero by §3.

It follows that \(e' K_e\) belongs to the Kummer on \(C\). To see this, take a length-two lift on \(F\) of \(v e_F'\), \(v\in K_e\). Its lower \(t_F'\)-coordinate is odd and is a unit. Indeed pair by the symplectic 3-Weil pairing with the preceding unramified \(t\)-lift. The first digits are diagonal and the two directions perpendicular through two layers. Thus orthogonality of the ordinary local 3-Kummers gives annihilation by the unramified additive line. Here the two length-two lifts are in the same grade, with upper coordinates respectively odd on \(e\) and additive on \(t\). The morphism given by \(\lambda\) from the \(F\)-lattice into \(C\), with the appropriate grading, takes that lifted cocycle to \(v e'+u b\) with \(u\) a unit. This follows from \(\lambda^{-1}e_F'\equiv\lambda^{-1}e'\) and \(t_F'\equiv\lambda^{-1}b\) modulo the \(C\)-lattice. The \(u b\) correction is available from \(K_1\).

Conversely suppose the geometric simultaneous lift on \(N\) has \(s_v\)-coordinate in §2 of fano-negative-pilot. Subtract the \(b d\) term there as permitted by \(K_1\). Its \(C\) projection has the form
\[
     d b^*+(\theta+s_v)e
             =d b^{*'}+s_v e'+\text{a multiple of }b .
\]
Projection into the rational \(F\)-summand gives a length-two Kummer of \(d t\) with lower \(e_F'\)-coordinate \(s_v\). In detail lift a cobounding point to the rational Tate space modulo a common smaller lattice and project. The image of the \(C\)-lattice in \(F\) lies in the span of the integral lattice and \(\lambda^{-1}t_F'\). Its contribution can alter only the lower \(t_F'\)-coordinate. Projection of \(\lambda^{-1}b^{*'}\) gives \(\lambda^{-2}t_F'\) through these layers, as claimed. Comparing with the first outer evaluation proves
\[
                                s_v\in K_e.
\]
The comparison uses the exact sequence of local Kummers for two successive isogenies. The difference of two lifts of the same upper class is a lower Kummer, up to the differential of a rational first-kernel point, itself a Kummer.

## 6. A reciprocity calculation for the second digit

Retain the notation of §9 of fano-negative-pilot. In particular \(B^0=(\mathcal B Q)_b+\tau\theta\) is twist-independent and
\(\partial B^0=\theta\cup d\). Here \(\mathcal B\) is the second matrix digit. Write \(\psi=(\chi_{\rm cyc}/\chi-1)/3\bmod3\), with signs lifted to \(\{\pm1\}\). For an odd cocycle \(d\) write \(d^2\) for its pointwise square. Consider
\[
       P=B^0\cup d-\theta\cup d^2/2-\theta\cup\psi/2.
\]
This is a global two-cocycle with cyclotomic coefficients. At a place where \(\theta=c d\), set
\( B^\flat=B^0+c d^2/2 \), a closed additive character. Then \(P\) is cohomologous to \(B^\flat\cup d\). Indeed
\(-d^2\cup d-d\cup d^2\) is the ordinary Bockstein of \(d\) with the sign action, as seen by lifting values to \(0,\pm1\) modulo nine. It is cohomologous to \(d\cup\psi\), since the cyclotomic lift with values in \(\mu_9\) exists. Local representatives may be chosen literally proportional whenever the characters are, by choosing the decomposition subgroup inside the global Galois group. On the negative lift choose the two readings zero by conjugation by positive elements, possible since the two global radicals are independent. The class of the global cocycle is unaffected by this inner automorphism.

At any prime away from three, if \(d\) ramifies then \(\theta=c d\) and \(L\) is proportional to \(d\). At odd primes this follows at \(m=0,\pm1\) by the tame local obstruction at the end of fano-radical-hesse, which forces 3 a cube in the local field. At 2 the two unit comparisons already follow because all rational units there are cubes. Choose a positive Frobenius whose \(d\)-reading is zero. Divide the action on \(C\) by the scalar on \(b\). Its first digit at this Frobenius is zero, so the second is skew and kills \(b\). It preserves the inertia eigenline reducing to \(e-c b\) by the tame semisimplicity calculation in fano-L-constant §1. In fact normalized inertia lies in a pro-three group, hence is tame, and the chosen Frobenius commutes with it since the residue size is one modulo three. The eigenline projector is integral by the first-digit separation. A skew matrix preserving this nonisotropic line kills it. Consequently \(B^\flat\) has zero Frobenius reading. For the claimed cup it suffices that the Frobenius reading vanish when that of \(d\) does. Thus the cup has zero invariant.

When \(d\) is unramified, so is \(\theta\). If \(d=0\) locally the assertion follows from unramifiedness of the cyclotomic term. Otherwise \(L\) is also unramified, since at \(3m^2+1=0\) the value \(d_0\) is a cube on reduction, and the other possible supports have already been considered. Thus normalized inertia is congruent to one modulo \(\lambda^2\), and is unipotent by the same eigenvalue bound. Its second digit is skew with square zero by semistable monodromy. In dimension three a skew matrix with square zero is zero, by rank, so \(B^0\) is unramified as well.

Reciprocity over \(\Q\) now gives, when \(\theta=c d\) at 3,
\[
                       \operatorname{inv}_3 B^\flat\cup d=0.
\]
This persists on base change. The same argument does not assert that the character \(B^\flat\) itself vanishes.


## 7. Forcing the simultaneous coordinate into a rational line

Write \(u=\tau+d,\ w=\tau-d,\ y=e-e_2\). For a scalar class \(v\) with \(vQ\) in the local first Kummer of \(J'\), write \(n_{vQ}\) for the lower cochain of a local length-two Kummer lift. The form
\[
                   q(v,v')=\operatorname{inv}((Q\cdot n_{vQ})\cup v')
\]
on this scalar subspace \(K_Q\) is alternating. Indeed the lower contraction is a cocycle since \(Q\cdot D_{\rm mat}Q=0\) for the first matrix digit \(D_{\rm mat}\). Its ambiguity is a contraction of the opposite local first Kummer, hence harmless by local duality. Orthogonality of the two actual 3-Kummers gives \(q(v,v')+q(v',v)=0\) by expansion. In sign-compatible lifts the Weil pairing contracts upper and lower coordinates by the symmetric dot product with opposite signs, and the action correction in the cup vanishes by the same first-digit identity. Thus when \(\dim K_Q\le1\), each \(v\in K_Q\) gives a simultaneous Kummer \((0,v Q)\) on \(N\), by the criterion of §9.

For the case \(D=1\), §5 proves \(K_Q=\langle w\rangle\): the second elliptic gives the inclusion, and \(e' K_e\) and \(b K_1\) give the reverse inclusion on \(C\). The geometric \(s_v\) satisfies \(s_v-\theta\in\langle w\rangle\). Since \(-c u-\theta=-c w\), we may subtract a simultaneous Kummer to arrange \(s_v=-c u\).

When \(D=-1\), §5 gives \(s_v\in K_e=\langle u\rangle\) and \(K_Q=\langle u\rangle\). Indeed the upper bound follows by projecting a \(v e\) Kummer from \(C\) into \(F\), as explained in §9. Hence one may realize **any** \(s_v=a u\) in this case. In particular, both signs give the requested line and the positive unit sign requires \(a=-c\).

## 8. The geometric line giving this anti-invariant scalar

For the case \(n\ge3\) divisible by three and \(D\ne0\), the local twist required in §5 is supplied by an asymptotic line over the unramified quadratic field. Indeed normalize \(d_0\) by a cube to \(p\equiv1+3D\bmod9\). In the Hesse equation of fano-radical-hesse put \(a=3\lambda m\) and rescale the old \(V\) by \(3^{1+n'/3}\) where \(n'=v_3(m^2-1)\). The equation becomes
\[
  F=p x^3+p^2y^3+U^3-9\ell V^3+3B xyU+27E xyV ,
\qquad B=-p(1-9m^2)/4
\]
for integral \(E\) and a unit \(\ell=3^{1+n'} h_0\). Write \(g_0=(p+p^2+1+3B)/9\). Since \(g_0\equiv D^2+1=2\bmod3\), fix a rational unit \(V_0\) with \(\ell V_0^3\equiv2\bmod3\). We seek \(P=(1,1+3R,1+3S,V_0)\). The integral polynomial \(F(P)/27\) as a function of \(R,S\) reduces to
\[
  \text{constant}+(D+1)R+(1-D)S+(R+S)^2+R^3+S^3 .
\]
It has a simple zero over \(\F_3\) by fixing the sum and solving for the difference. Lift \(P\) over \(\Q_3\). Now take \(w=(0,3r',3s',1)\). In \(F(P+tw)/27\) both the linear and quadratic coefficients are integral. Modulo three the second is
\[
              (r'+s')^2-\ell V_0=(r'+s')^2+1 ,
\]
and in the first the coefficient of the difference is \(D\ne0\). Thus the two equations have simple solutions over \(\F_9\), lifting to \(k\). Finally
\[
         F(w)=-9\ell+27(p^2r'^3+s'^3).
\]
As the scalar elliptic parameter has class \(F(w)/h_0\), its unit digit is \(-(r'+s')^3/\ell=\pm i\) on reduction, as required. Indeed replacing the threefold right hand side by \(F(w)Y^3\) multiplies every majority elliptic parameter by \(F(w)\) modulo cubes, for example by the binary cubic discriminant formula applied to the divided cone cubic. We can choose either conjugate solution.


## 9. Other local simultaneous choices

In the following use the elementary criterion for a prescribed pair on \(N\): its projection \(X\) must be Kummer on \(J'\), and the mismatch in the lower coordinate \(Q\cdot n_X-\eta_z\) must annihilate
\[
          K_Q=\{v:vQ\text{ is a local Kummer on }J'\}.
\]
Indeed the differences of the lower lifts range over the opposite local Kummers, whose contractions by \(Q\) have annihilator \(K_Q\). A lifted 3-Kummer with correct lower projection then projects to the required coboundary on the common lattice by reversing the lattice comparison of §7. In detail the image of \(T_0\) in the \(J'\)-lattice is the inverse image of \(Q^\perp\), so a length-two cocycle whose upper image lies there maps, after multiplication by \(\lambda\), to the pair in \(N\). On actual points this uses the isogeny induced by \(\lambda T'\subset T_0\), with the grading adjusted. The \(b d\) correction always lifts via the actual elliptic map as soon as \(d\in K_1\).

* If \(d=\theta=0\), take \(s=a\tau\) for any \(a\). Use the torsion Kummer of \(aQ\). Its lower contraction is zero by the scalar second digits on \(e_1,e_2,e\). In particular if \(d=\theta=0\) at 3 from \(n\ge3\), we can use \(\tau=0\) giving all four local dimensions zero over \(\Q_3\).

* If \(d=0,\theta\ne0\) away from 3, then \(\theta\) is unramified and the local place is split in the cyclotomic field. Take \(\tau\) nonzero unramified and \(s=a\tau\). Use the torsion Kummer of
\[
      (\theta/\tau)y+a Q+ (\theta/\tau)(\theta/\tau+a)b .
\]
Its upper is \(X\), and the contraction of its lower with \(Q\) is zero. Indeed the three diagonal second digits on \(e_1,e_2,e\) coincide, and \(b\) is a true elliptic axis. The extra \(L\)-reading need not be zero.

* At a place away from three with \(d\ne0\), write \(\theta=c d,\ L=\ell d\). For ramified \(d\) use §6. For unramified \(d\), \(\theta,L\) are unramified as well. Take \(\tau=-d\), so \(s=0\). Then \(X\) is the torsion Kummer of \(-b^*-\ell b-c e_2\). If \(d\) is ramified, \(K_Q=0\). Indeed \(K_1\) is the line through \(d\), and on \(C\) the integral projector on the inertia eigenline reducing to \(e-c b\) from §6 now has unramified image. Its first-kernel Kummer is unramified there, and hence excludes \(d e\). The line and projector are stable under the local group, including the negative lift if present, by the tame conjugation equation with its sign. For unramified \(d\) the mismatch is unramified by the second digit calculation in §6. It annihilates \(K_Q\subset\langle d\rangle\).


* At a tame \(d\)-ramified site with \(c=-a\), we can instead take \(\tau=d\). Then \(s=\theta\), so \(X\) has torsion representative \(b^*+c e_1-\ell b\). The second elliptic has unramified Kummer, so \(K_Q=0\). This choice excludes \(d\) from the second elliptic. Conversely \(\tau=-d\) excludes \(d\) from \(K_e\) by the same inertia argument on \(F\). The nontrivial eigenline projector is integral also on the second neighbor, since it kills \(b\) and preserves the \(b^\perp\) lattice. Equivalently the inertia first digit on \(F\) is already diagonal.

* At 3 with \(n\ge2,\ n=1\bmod3\), put \(\theta=c d\), choose \(\tau=d,\ a=-c\), and work over \(\Q_3\). The preceding \(X\) is Kummer using \(b^*+c e_1\) and the \(b\)-correction \(-L\) from \(K_1\), which is full. The second elliptic Kummer is zero. In the order \(K_1,K_t,K_2,K_e\), dimensions are \(2,1,0,1\). With \(n\ge2,\ n=2\bmod3\), take \(\tau=-d\), any \(a\). Use \(-b^*-c e_2\) and the correction \(L b\) from \(K_1\). Dimensions are \(2,1,1,0\), so \(K_Q=0\). To justify this last implication, any Kummer of \(v e\) on \(C\) projects to a lower Kummer on \(F\) with its \(e\)-component \(v\), using the projection of §5 with upper zero. Equivalently project the cobounding point directly to \(F\) with the possible \(t\)-ambiguity there. All dimensions follow from §4 and the elementary scalar table over \(\Q_3\): parameter of valuation one gives full space, valuation two gives its own line, unit gives its own line or zero if a cube. For valuation one take \(y\) a unit in \(y(y+U)=X^3\) and adjust its residue modulo nine, producing a noncube unit. For valuation two the choices of \(y\) of different valuation give no new class, and equal valuation requires the other factor to have strictly larger valuation. For a unit parameter the table follows by reducing modulo nine.

* At 3 with \(n=1\), work over \(\Q_3\) with \(\tau=-d\), any \(a\). Here \(d,\theta\) are independent by reduction modulo nine. Write \(L=l_1 d+l_2\theta\). Then \(X_C\) is the torsion Kummer of \(-b^*-l_1 b-l_2 e\) and \(X_2=-\theta\) is in the full second elliptic space. Dimensions are \(1,2,2,0\). For \(K_t\), in addition to its torsion use \(z\) of valuation one. The unit correction of \((z-r)(z-\bar r)\) to \(r\bar r\) is noncube, and choosing the unit part of \(z\) modulo nine gives a point. The \(v\)-coordinate of this point is a cube. For \(K_e\) use the argument of §4 with \(v_3(h)=5/2\). For any geometric point with \(v_3(z-r)\le1\), the \(v\)-evaluation has depth at least \(3/2\), hence is unramified after adjoining cube roots of unity. Its odd part after corestriction to \(\Q_3\) is zero. If \(v_3(z-r)>3/2\), the original comparison with \(K(C_0 h^2)=K(1)\) applies. In the intervening range one may use divisors of degree at most two over the positive field, by Riemann--Roch. A valuation strictly between \(1\) and \(3/2\) in that range can only be \(5/4\), and the valuation of \(x^3\) would be \(1+2(5/4)\bmod3\). At \(3/2\) it would be \(1+2(3/2)\bmod3\). Neither is three times an element of \((1/4)\Z\). Thus \(K_e=0\), proving the simultaneous lift. In the assertion about unramified evaluations, use that an unramified Kummer radical belongs to the anti-invariant eigenspace over \(\Q_3(\zeta)\), since the local sign involution acts trivially on the unramified Galois quotient.

* At 3 with \(v_3(m)<0\), \(d\ne0\) is a unit class and \(\theta=c d,\ L=\ell d\). Take \(\tau=d,\ a=-c\). The torsion lift above works and \(K_Q=0\) by the second elliptic. Dimensions over \(\Q_3\) are \(1,1,0,1\). For the surface coordinates rescale \(z\) by dividing by \((\lambda m)^3\). The two branch positions become units distinct on reduction. Since \(C_0\) is a unit class, valuations of each descent function on points over any finite extension of the positive field are multiples of three by the cubic equation. The same holds at the branch points by regularization. Both odd projections are therefore contained in the unit line, and occupied by nonzero torsion there.


## 10. Comparing to the Brauer--Manin cochain choice

For this section **modify §9's choice at \(d=0,\theta\ne0\) away from 3 when \(L\) is unramified** by taking \(\tau=0\). Then \(s=0\), the second elliptic has the unramified Kummer \(-\theta\), and the \(C\)-projection \(\theta e\) is the torsion Kummer of \(-b^*-(L/\theta)e\). The mismatch is unramified, so annihilates \(K_Q\) since the first elliptic has unramified Kummer. The surface projections may at first be less evident at this choice. Both additive and odd local first-kernel lines for the elliptics are unramified.

With the stated local choices the scalar \(c_{\rm test}\) of fano-negative-rank §3(4) belongs to \(K_1\) whenever \(r_{\rm test}\) is a multiple of \(p=\theta+a d\). Indeed \(K_2\subset K_1\) except possibly in two cases. At a tame \(d\)-ramified place with \(\tau=d\), \(p=0\) and \(c_{\rm test}\) is unramified. On \(C\) the first inertia digit is invertible. Its torsion Kummers give the whole local condition, so a class with zero inertia is zero there. At 3 with \(n=1\), \(p\notin K_1\) by linear independence and the projection to \(b^*\) gives \(r_{\rm test}=0\). Now a \(C\)-Kummer in \(\langle b,e\rangle\) projects into \(K_e=0\) in its \(e\)-component, forcing \(c_{\rm test}=0\). The same arguments work after copying these choices to local extensions only when the corresponding local inclusions persist. No special extension at \(n=1\) is taken here.

Suppose the \(r_{\rm test}=\rho p,\ \rho\ne0\) case occurs. We need the old local lifts to give the same sum on
\[
                  t_*=p(b^*+a y-(1+a^2)b)
\]
as the geometric ones in fano-grid §3. Use all geometric old places of that comparison. Both sides in what follows are compared after any common local extension needed for the original quadratic directions. Degrees one and two can be divided out.

First suppose \(d\ne0,\ \theta=c d\). On the local group the full inflated \(t_*\) has the form
\[
                t_*=\alpha\eta+\beta b d+\partial h'
\]
with \(\alpha,\beta\) constant and \(h'\) a multiple of the top vector. This holds on the middle by subtracting \(c+a\) times the actual mark and then using the displacement \(d y-\theta b\). The bottom coordinates agree because the residual difference is an additive character which is quadratic in \(d\). For the same reason the chosen half-square primitive \(P\) agrees with the linear combination of primitives
\[
              -\langle\eta,\eta\rangle/2,\qquad
              -d^2/2,\qquad -\langle\eta\cup h'\rangle ,
\]
respectively. In the first expression the pairing is pointwise, and \(\langle\eta,b\rangle=d\). All statements can be checked on the local rotation group and sign lift.

Let the local scalar change have character \(\gamma\) and let the change of the two local lifts of \(\eta\) be \(\lambda U\) in common coordinates. Then
\[
       \partial U=-\gamma\cup\eta,\qquad
       \text{change of the evaluation}=
                   U\cup t_*-\gamma\cup P ,
\]
using the convention in fano-grid §3 with contractions understood. For the first test this is zero in cohomology. Indeed subtract the two symplectic self-orthogonalities of the actual 3-Kummers. This gives
\[
        \eta\cup U-U\cup\eta+(\gamma\eta)\cup\eta\equiv0 .
\]
Adding the differential of the pointwise contraction of \(\eta,U\) gives
\(2U\cup\eta\equiv-\gamma\cup\langle\eta,\eta\rangle\).
This calculation uses only the scalar variation, so all original nonscalar action terms cancel. The second test follows identically after projection on the actual elliptic axis by the adjoint of \(b\). For the third test the difference is a coboundary by the cup rule. Thus the scalar and lift choice is immaterial. A change of sign-compatible local representatives is harmless, or use compatible local embeddings throughout. These identities also handle the unit-\(d\) case of §8.

When \(d=\theta=0\), the test and its primitive vanish. When \(n=1\) at 3, the case \(\rho\ne0\) was already excluded by \(K_1\). Remains \(d=0,\theta\ne0\) away from three, a split place with unramified \(\theta\). If \(L\) ramifies our choice \(\tau\ne0\) unramified forces \(\rho=0\). Indeed \(c_{\rm test},r_{\rm test}\) are unramified, so the entire proposed \(C\)-test is unramified. The first digit on Frobenius is invertible, and the corresponding torsion Kummers span the local condition since its dimension is three at a split place. As \(L\) ramifies, an unramified member has zero \(b^*\)-coordinate.

Finally suppose \(L\) is unramified in this case. The \(C\) condition at our chosen \(\tau=0\) must be entirely unramified. The two independent torsion Kummers from \(e,b^*\) already span the unramified \(\langle e,b\rangle\) part. The assumed local \(C\)-test with nonzero \(r_{\rm test}\) supplies the missing independent direction, and the dimension is three. This remains true upon the quadratic local extension to realize the geometric directions: the split first Kummer dimension is still three, and the unramified classes stay independent.

At the geometric twist the two elliptic projections \(s_v,s_v-\theta\) of the simultaneous lift belong to the same Kummer line, forcing the geometric scalar digit unramified. For a nonzero unramified digit the invertible Frobenius first digit again makes all \(C\)-Kummers unramified by torsion, since the inertia first digit vanishes. For zero digit use the preceding paragraph. In all cases \(s_v\) is unramified, the \(C\)-part of the simultaneous upper Kummer is a torsion Kummer (when \(\tau=0\) it lies in \(\langle b,e\rangle\)), and its length-two lifts are unramified by the second digit calculation of §6 and unramifiedness of the opposite first Kummers. Here at the split place opposite and ordinary Kummers agree. The elliptic lifts are unramified by good reduction.

To compare on \(J\), take the local lifts through two layers on \(N\), including the geometric lift. On inertia the image in \(J'\) is zero by the preceding paragraph, and the upper component in \(N\) is zero. On the common lattice the lower inertia value thus lies in the kernel of \(N\to M'\), the \(z\)-line. Consequently \(U\) modulo the \(z\)-line is unramified. The character \(\gamma\) and the test are unramified and the test is perpendicular to \(z\). The evaluation difference is therefore unramified and has invariant zero. This completes the comparison required in fano-negative-rank §3 under the indicated local hypotheses.

For the surface dimensions after the modified choice \(\tau=0\) at these last split places, the even and odd local Kummers coincide. Each pure coordinate has dimension one if the condition splits, and zero otherwise. This possible defect needs a separate check before using a parity table.

