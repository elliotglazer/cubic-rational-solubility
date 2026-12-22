# A rational one-parameter family of genus-four curves with unramified cubic descent over genus two

Research note, 22 December 2026. This is a standalone reduction. Its fibre Jacobians have a genus-two and an elliptic part. The local and geometric assertions below do not use a conjecture on abelian varieties. The global degree-one problem is isolated at the end.

## 1. A separated critical point

Let X be a smooth cubic surface over a number field, everywhere locally soluble. Allow extensions of degree prime to three throughout. A zero-cycle of degree prime to three suffices for a rational point on the original X by Alexeev–Schreieder. As in fano-binary-pencil.md §1 choose a rank-at-most-two polar direction and write
\[
       X:\ G(x)+aZ^3+bZ t^2=0,\qquad x=(x_1,x_2,t),\quad a\ne0 .
\]
If \(b=0\), t may be chosen arbitrarily. We may suppose \(G|_{t=0}\) separable and without rational zero, or we already have a point. The affine polynomial \(G(x_1,x_2,1)\) has a critical point over an extension of degree prime to three. The two partial derivatives have no common zero at infinity since the leading cubic is separable. Thus their affine intersection has length four by Bézout, including multiplicity.

Translate the two affine coordinates by one such critical point, obtaining
\[
 X:\ F(u)+Q(u)t+\psi(t,Z)=0,\qquad
 \psi(t,Z)=aZ^3+bZt^2-c_*t^3,\qquad P(r)=a r^3+b r-c_* .
\]
Here u denotes two coordinates, F the same binary cubic at infinity, Q binary quadratic. If P has a rational root, including zero, we have a point at \(u=0\). Assume P irreducible, so \(c_*\ne0\), and assume F remains irreducible, so if Q is nonzero it has no common root with F. We may split Q by a further quadratic extension.

The case \(Q=0\) can be put back into this reduction with \(Q\ne0\). Indeed X is then the sum of two separable binary cubics. Each binary cubic diagonalizes over at most a quadratic extension by using its two Hessian roots as a basis. This follows over the algebraic closure by equivalence to \(x^3+y^3\), and hence in the basis of Hessian directions over their splitting field. Now use one coordinate as Z, \(b=0\), and \(G\) diagonal with all three coefficients nonzero. Choose a rational point P in its coordinate plane with three nonzero coordinates and \(G(P)\ne0\), and take the t-coordinate proportional to the differential at P, with \(t(P)=1\). Then P is a critical point on that affine chart. The restricted polar on its complementary plane has rank two by the nonsingular diagonal Hessian and \(G(P)\ne0\). If the new F is reducible we are done. This proves the assertion in all cases.

## 2. The family

Take r variable on the rational line, \(s=-b/(3ar)\) (identically zero if \(b=0\)), and \(L=b(r+s)-3c_*\). We use the smooth projective models of
\[
 \begin{split}
 H_r:\quad &F(u)+P(r)y^3+P(s)z^3=0,\\
           &Q(u)+L yz=0.
 \end{split}
\]
When \(r\ne s\), substitution \(t=y+z,\ Z=r y+s z\) embeds it in X. In fact the cross coefficients of \(\psi(y+z,r y+s z)\) are both L by \(3ars=-b\), proving the claim. Set \(A=P(r), B=P(s)\). Work initially where \(ABL\ne0\). The map to the u-line is defined everywhere since \(u=0\) would force \(yz=0\), then \(y=z=0\). It has degree six by eliminating z and solving a quadratic in \(y^3\).

For the discriminant put
\[
         \lambda=AB/L^3,\qquad
         D_r:\ V^2=F(u)^2+4\lambda Q(u)^3.
\]
On H take \(V=Ay^3-B z^3\). Then
\[
              y^3=(V-F)/(2A),\qquad
              z^3=(-V-F)/(2B),\qquad yz=-Q/L.
\]
The rational function \(\lambda(r)\) is nonconstant. For a root r of P one has \(L=0\) only if \(r=s\), since \(P(r)-L/3=a(r^2+b/(3a))^2/r\). But \(r=s\) and \(P(r)=0\) would give a multiple root. Also s is finite and \(P(s)\ne0\) at such a root since \(P(r)-P(s)=a(r-s)^3\). For general r the sextic is separable by generic smoothness of \(F^2/Q^3\) and coprimality. Hence \(D_r\) is smooth of genus two.

At each point of \(D_r\), one of \(V-F\) and \(-V-F\) is nonzero whenever Q vanishes. The displayed equations exhibit an étale cyclic degree-three cover over \(k(\zeta_3)\), already a \(\mu_3\)-torsor over k with action \((y,z)\mapsto(\zeta y,\zeta^{-1}z)\). Geometric connectedness follows without a branch computation. A trivial cover would give a cube root of \((V-F)/(2A)\) as a section of the pullback of \(\mathcal O(1)\) on \(D_r\) (the rational section has no poles in local frames). All such sections descend to the u-line by the double cover formula \(\pi_*\mathcal O_D=\mathcal O\oplus\mathcal O(-3)\), whereas its cube does not descend. Thus \(H_r\) is smooth and geometrically integral of genus four by Riemann–Hurwitz.

## 3. Simultaneous local solubility after extensions of degree prime to three

Remove a finite set of parameters containing infinity, zero, zeros of \(ABL(r-s)\), poles of the coefficients, and all nonseparable sextics. Increase a finite set of places S, containing infinite places and places above 2 and 3, so this family is smooth and proper with geometrically integral fibres outside those parameters over S-integers. Include all residue fields of size at most 64 in S. At remaining places every specialization reducing into the good open has a point by Hasse–Weil and Hensel.

For the places of S choose a *single global parameter* \(r_0\) after a tower of quadratic extensions whose section has points over all places above S. To see this put \(e=r+s,\ \delta=-b/(3a)\). In the original coordinates the second equation is
\[
          (e^2-4\delta)Q(u)-(be-3c_*)(Z^2-et Z+\delta t^2)=0.
\]
Work on \(t=1\). The map \(X\to\mathbf A^2,\ (u,Z)\mapsto (Q(u),Z)\) is dominant and generically étale. Indeed \(u\mapsto(F(u),Q(u))\) is generically finite and dominant as these coprime homogeneous forms of degrees three and two are algebraically independent. The condition \(F(u)=-Q(u)-P(Z)\) then gives the assertion by base change and characteristic zero. At each place in S choose a local point in this étale locus and away from exceptional divisors by smooth local density. By weak approximation take global \(q,Z\) close enough to all images that they still lift everywhere in S to local X-points. Now solve
\[
             (e^2-4\delta)q-(be-3c_*)(Z^2-e Z+\delta)=0
\]
and \(r^2-e r+\delta=0\) over at most a tower of two quadratic extensions. For \(b=0\) take \(r=e\) and \(s=0\). The chosen data can avoid all removed e- and r-values since substitution of any fixed e into this equation is not identically zero as a condition on q,Z. Indeed simultaneous \(e^2=4\delta,\ be=3c_*\) would mean P has a multiple root. The points originally chosen over the completions lift to \(H_{r_0}\) after every extension of the places in S, since their \((Q(u),Z)\) coordinates suffice. Replace k by this field.

We next choose an auxiliary place p outside S at which every smooth parameter over every local extension admits a point. Fix a rational root \(u_0\) of Q (after the quadratic extension in §1). For every finite removed nonzero parameter choose a cube root of one of \(-F(u_0)/P(r)\) or \(-F(u_0)/P(s)\) having nonzero finite value there. The identity \(P(r)-P(s)=a(r-s)^3\) ensures such a choice. At zero use \(P(0)=-c_*\ne0\), and likewise at infinity using \(P(s)\). Choose p totally split in a finite extension containing all these parameters and cube roots. Exclude finitely many places for nonunit values, collisions in reduction or bad reductions. If a local parameter reduces to an exceptional one, Hensel lifts the specified cube root for that parameter in the given local field, producing a point on H with \(u=u_0\) and \(z=0\) or \(y=0\). At all other reductions use the smooth family. This proves the assertion.

The preceding auxiliary prime observation would permit additive approximation off p. A naïve resultant argument still requires care, because new primes can divide the discriminant evaluated at \(r_0\). Here are two rigorous ways to handle this, the first with the usual Brauer–Manin premise and the second requiring only local points in an important subcase.

## 4. General specialization under the Brauer–Manin premise

Suppose \(X(\mathbf A_k)^{\mathrm{Br}}\ne\varnothing\). This premise persists upon finite extension of k by evaluation against corestricted classes on X. We may therefore take an additional quadratic extension eliminating real places if necessary. No hypothesis on the nonzero Q or singular members beyond §§1–2 is needed in this paragraph.

Take a smooth projective model \(\mathcal H\to\mathbf P^1_r\) of our family, using resolution of surfaces. Every fibre has an irreducible component of multiplicity one. Indeed at any parameter over the algebraic closure, one of A and B as functions of r is regular nonzero. This was checked at the end of §3. Taking \(u=u_0\) a fixed root of Q and taking the corresponding cube root in the complete local ring gives a point over the fraction field, since \(F(u_0)\ne0\). By properness this gives a section over the complete local ring. Its intersection with the full fibre has degree one, proving the assertion.

The rational incidence map \(\mathcal H\dashrightarrow X\) has degree \(m=4\) for \(b\ne0\), and degree \(m=2\) otherwise. The quadratic in e in §3 generically has two distinct solutions. Its discriminant is a nonzero polynomial in \(q,Z\) (for \(\delta\ne0\) the leading term is \(16\delta q^2\), and for \(\delta=0\) use \(c_*\ne0\)). The generic solutions avoid the exceptional e-values. For each, the equation defining r gives exactly two distinct coordinates r if \(b\ne0\), and exactly one by our choice if \(b=0\). Every solution is a point of the incidence for the corresponding r, by inverting the matrix \((y,z)\mapsto(t,Z)\). The generic fibre over the r-line is geometrically integral by §2. This proves the degree and gives a dense open finite étale over X.

Apply [Harpaz–Wittenberg, Theorems 5.1 and 6.2](https://www.math.univ-paris13.fr/~harpaz/fibration_method.pdf#page=14), with zero horizontal subgroup, to \(\mathcal H\) over \(\mathbf P^1_r\). To check the hypotheses, pull back local points of a Brauer–Manin family on X over the incidence open. Evaluations of vertical classes on these local cycles agree with evaluations of their corestrictions on the local points. Corestriction of an unramified class is unramified by compatibility with residues, hence extends to X by purity. The vertical group on \(\mathcal H\) modulo constants is finite: its elements come from the parameter line, with residues supported on the bad parameters and killed by the finite extensions of constants of chosen multiplicity-one components. Thus one needs to preserve only finitely many nonconstant evaluations. For a fixed sufficiently large positive integer N prime to three choose N local points near the original one at the finitely many places where this matters, and in the étale open with all projected r-supports disjoint and reduced. At all other places the same generic choices can be made, integrally in the good open at almost all places by Lang–Weil. The resulting local effective cycles project into the common linear class \(mN\), and are orthogonal to the vertical group. There are no real places. The cited theorems give a closed parameter in any prescribed Hilbert subset of degree \(mN\), and an effective family above it projecting to that parameter at every place. Each point of the resulting local base divisor has coefficient one, so this is exactly everywhere local solubility of the specialized \(H_r\) over the residue field. Its degree is prime to three.

## 5. When the local construction of §3 alone suffices

Suppose Q has rank two and all cubics
\[
                 C_d:\ F(u)+tQ(u)+d t^3=0,\qquad d\ne0,
\]
are geometrically irreducible. Then §3 already supplies \(r_0\) with everywhere local solubility after enlarging S in advance. To see this, compactify the family over the r-line and check that every specialization has a geometrically integral component of multiplicity one defined over its residue field.

When \(ABL\ne0\), put \(d=L^3/(27AB)\). Over the algebraic closure the scheme on H above the generic u corresponds to the ordered three roots of \(d t^3+Qt+F\). In fact, taking cube roots \(\alpha^3=A/d,\ \beta^3=B/d\) with the product chosen as below, the roots have the form
\[
              t_j=\zeta^j\alpha y+\zeta^{-j}\beta z,\qquad j=0,1,2.
\]
The required product is \(\alpha\beta=L/(3d)\), whose cube is \(AB/d^2\). The formula follows directly from \(yz=-Q/L\). Conversely the discrete Fourier transform of an ordered triple recovers y and z. Since \(C_d\) is geometrically irreducible, the cubic has transitive geometric group. A cyclic group would force some total ramification for its degree-three map to the u-line, by Riemann–Hurwitz on its normalization. Total ramification requires a triple root of the polynomial, impossible by coprimality of F and Q. Hence the group is \(S_3\). The ordered-root scheme is geometrically integral at the generic u, giving the required multiplicity-one component even at singular parameters.

At \(L=0\) the two factors of Q give components defined after the quadratic extension splitting Q, each a smooth plane cubic since F is nonzero on its roots and \(AB\ne0\). Both are generically reduced. When one of A and B vanishes, say A, solve \(Q+L yz=0\) for y on \(z\ne0\), obtaining an open in the smooth plane cubic \(F+Bz^3=0\). At a pole \(r=\infty\) replace y by \(Y=ry\), so the new coefficients tend to \(a,-c_*,b\), respectively. If \(b=0\) the preceding case \(L=0\) applies. If \(b\ne0\) and \(r=0\), interchange r,s and y,z. For \(b=0\) at zero both cubic coefficients and L have nonzero limits. These charts suffice and the smooth locus of the morphism at each of the indicated components persists on suitable models.

Spread out these finitely many bad fibres and their smooth open components. At every remaining finite place, a parameter reducing into a bad fibre therefore has a rational point in its relative smooth locus by Lang–Weil and Hensel, after increasing S by a fixed finite set. For a precise residue-field interpretation, make the finite bad-parameter divisor étale over the localized integers. Any reduction of the given local parameter onto this divisor supplies a rational point of the divisor over that residue field, so the specified component over the parameter field specializes over the same field. This argument works over every finite extension of the completion. Hence the original \(r_0\) already works upon making these choices of S in §3.

## 6. When can a member of the auxiliary cubic pencil be reducible?

All singularities of \(C_d\), allowing \(d=0\), lie over critical points of \(F(u)+Q(u)\) on the affine chart \(t=1\). Their local Jacobian lengths are the multiplicities of those critical points, totalling four. The origin already consumes at least one for \(d=0\). Any reducible member with \(d\ne0\) consumes at least two: it has a line and a conic meeting in two nodes or a tangency, or three lines. Repeated lines are impossible by separability at infinity. Consequently its parameter d is rational. An isolated rational line is impossible by irreducibility of F. We must have three conjugate lines in a triangle (three concurrent lines would consume four). Normalize the component equations to \(t+\ell_i(u)\), possible because \(d\ne0\). Then \(\sum\ell_i=0\) and the two-dimensional span of the \(\ell_i\) is the trace-zero plane. Fourier transform on this plane diagonalizes \(\prod\ell_i\) to two cubes, and makes the quadratic coefficient proportional to the product of those two coordinates. Their directions are therefore defined as soon as Q splits. This recovers exactly the Hesse shape
\[
              X:\ a_1 x^3+a_2 y^3+a_3 xyt+\psi(t,Z)=0.
\]

One can also avoid rank-one Q unless the original surface has the cyclic description. Indeed after diagonalizing F over a quadratic extension write \(F=A_1x^3+A_2y^3,\ Q=h(mx+ny)^2\). If \(mn\ne0\) then the two ratios
\[
                (y/x)^2=A_1n/(A_2m)
\]
give two distinct nonzero simple critical points by the two derivative equations. Neither has \(mx+ny=0\), by coprimality. For example \(x=-2hm(m+n(y/x))/(3A_1)\), and the equation in the ratio has simple roots. Translating to either makes the new Q nonsingular. If \(mn=0\) the surface is the sum of a pure cube and a ternary form in disjoint variables, so take \(b=0\) initially. In the latter case G is a smooth ternary cubic. Choose the affine section by \(t=dG_P/(3G(P))\) at a general rational P. The Hessian of a smooth ternary cubic is not identically zero (equivalently the projective gradient map, defined everywhere and finite by the ample pullback of \(\mathcal O(1)\), is generically étale). Therefore Q has rank two. One can also avoid all flexes on \(t=0\) by the same finiteness and surjectivity of the gradient map. No deformation \(G+c t^3\) can then contain a line: on such a line G would be a cube, giving a flex on \(t=0\). Thus the unrestricted local argument of §5 applies for all cyclic surfaces as well. Every step uses only extensions of degree prime to three. The remaining Hesse case is already included in §4 under the Brauer–Manin premise.

## 7. Two integral tests for a degree-one class

Write \(J=\operatorname{Jac} H_r,\ S=\operatorname{Jac} D_r,\ E=\operatorname{Jac} C_d,\ \pi:H_r\to D_r\), with d as in §5. Work at a general parameter, so all curves are smooth. The two projections in the following discussion keep track of isogeny kernels integrally.

The connected étale cover has kernel \(\ker(\pi^*:S\to J)=\langle\kappa\rangle\) with \(\kappa\) the rational order-three line bundle defining the \(\mu_3\)-cover, by the eigensheaf decomposition. Put \(I=\pi^*S,\ K=\ker(\pi_*)^0\), orthogonal complementary abelian surfaces. The restriction of the principal polarization to I pulls back to three times the principal polarization of S. Since \(\deg(S\to I)=3\), the restricted polarization has degree \(3^4/3^2=9\). Thus the intersection \(I\cap K\) has order nine. We have
\[
       J/K=I^\vee\ \xrightarrow{\ \varphi\ }\ S,\qquad
       \ker\varphi=\mu_3 ,
\]
by dualizing \(S\to I\). The morphism \(H_r\to\operatorname{Pic}^1(H_r)/K\) realizes H as pullback to D of the degree-three cover of \(\operatorname{Pic}^1D\) induced by this isogeny. Indeed its pullback is geometrically connected since the Abel map of D induces the identity on its Jacobian, so no nontrivial étale isogeny can lift that map. The displayed map provides a factorization through a degree-three cover, hence an isomorphism. In particular if \(u_0\) is a rational root of Q and \(P_{-,0}=(u_0,-F(u_0))\), a necessary and sufficient condition for a rational point of \(\operatorname{Pic}^1(H_r)/K\) is
\[
                -F(u_0)/A\in\delta_\varphi(S(k))
                        \subset k^\times/k^{\times3}.
\]
This follows by evaluating the cover at \(P_{-,0}\); an inversion convention has no effect on membership.

For the other projection let R be the étale algebra of roots \(\alpha^3=A/d\), so its Kummer class is \(A/d\equiv B/A\) modulo cubes. For each embedding i there is a morphism \(j_i:H_r\to C_d\) of degree two, given by the corresponding root \(t_i=\alpha_i y+L z/(3d\alpha_i)\). Set \(D_E=\ker(\sum:E^R\to E)\). Summing the three images of a point gives a line section of \(C_d\), so \(j_*:J\to D_E\) is defined. The sum of the pullbacks \(j_i^*\) is zero as a homomorphism of abelian varieties, by the correspondence through the u-line (pull back the cubic norm of a divisor on \(C_d\)). Their sum with independently specified inputs thus induces \(i:E^R/E\to J\). By double-cover trace and the identity on line sections,
\[
                    (j_*i(x))_j=3x_j-\sum x_i.
\]
For example the two points over a general P in the j-th quotient give exactly the two other intersection points under either of the other projections, with sum linearly equivalent to a line minus P. The composite has degree nine and kernel \(E[3]\otimes\chi\), where \(\chi\) is the cyclotomic sign, since the sign of a pure cubic algebra is \(\chi\).

The moving part for \(y\mapsto\zeta y,\ z\mapsto\zeta^{-1}z\) is K, whereas I is fixed. Thus i maps onto K and \(j_*\) kills I. Since \(I\cap K\) already has order nine, the degree calculation implies i is injective, and \(J/I\simeq D_E\) via \(j_*\). Accordingly the second test, equivalent to a rational point of \(\operatorname{Pic}^1(H_r)/I\), is
\[
     (P_i)\in(C_d)^R(k),\qquad \sum P_i\sim\mathcal O_{C_d}(1).
\]
This notation means a Galois-equivariant triple. The test is a norm relation on the auxiliary plane cubic, not the demand for a rational point on that cubic. The two quotient tests are necessary. To lift a pair of chosen rational points in the quotients it is additionally necessary and sufficient that their joint fibre have trivial class in
\[
                       H^1(k,E[3]\otimes\chi),
\]
because \(J\to J/K\times J/I\) has kernel \(I\cap K\) just calculated. The choices of the quotient points matter.

For everywhere locally soluble H, the existence of a rational \(\operatorname{Pic}^1 H\)-point is equivalent to a rational divisor of degree one. The potential Brauer obstruction to a rational line bundle vanishes at every place, hence globally. Such a divisor pushes to a degree-one zero-cycle on X. This gives explicit sufficient arithmetic targets. Neither simultaneous solubility of these two tests nor compatibility of their lifts follows merely from local solubility and finiteness of Tate–Shafarevich groups.

## 8. Explicit small subgroup in the first test

When Q splits with distinct roots \(u_0,u_1\), put \(f_i=F(u_i)\) and \(P_{\pm,i}=(u_i,\pm f_i)\). The values on the minus branches are \(-f_i/A\) modulo cubes. On the plus branches use the reciprocal of \(z^3=(-V-F)/(2B)\) and \(yz=-Q/L\) to obtain \(-B/f_i\). Thus
\[
       \delta_\varphi(P_{-,0}-P_{-,1})= f_0/f_1,\qquad
       \delta_\varphi(\kappa)=AB/(f_0 f_1)
\]
up to simultaneous inversion. Here \(\kappa=P_{+,1}-P_{-,0}\) up to sign by the divisor of \(V-F\). Consequently the first test can be passed using these points alone if \(A/B\) lies in the subgroup generated by \(f_0/f_1\) modulo cubes. Indeed subtracting the second displayed generator from the target gives class \((A/B)(f_1/f_0)\) multiplicatively, with the sign \(-1\) a cube. Other combinations give the familiar special cases where A or B already represents an \(f_i\), directly producing a point on H.

If \(A/B\) is itself a cube, R has a rational embedding and H maps to \(C_d\) over k with degree two. A rational point on \(C_d\) is therefore sufficient for solubility of X. In that case the genus-two test alone gives no control over this elliptic obstruction.

## 9. Consequences and a finite compatibility principle

Even **without** local solubility a rational \(\operatorname{Pic}^1 H\)-point suffices for X. Indeed use its corresponding geometric line bundle tensored by \(\omega_H\), of degree seven and dimension of sections four by Riemann–Roch. The complete linear system descends to a Severi–Brauer variety of dimension three, split by an extension whose degree divides four. The descended effective divisor over that extension has degree seven. Pushing to X gives degree prime to three. This also explains why the curve-level criterion does not depend on a possible Brauer obstruction of order two.

Conversely, if X has a point, choose a point in the open over which the incidence has the degree m and smooth fibres as in §4. This is possible by unirationality of a smooth cubic surface with a point over an infinite field. Its inverse image supplies a parameter over a tower of at most two quadratic extensions for which H even has a rational point. Thus, after the single preliminary prime-to-three reduction in §1, the existence of a *variable* such parameter with rational \(\operatorname{Pic}^1 H\) over a further tower of at most two quadratic extensions is equivalent to solubility of X. This bounds the degree of a witness, not its height. The arbitrary Hilbert-general extension in §4 has a different use, producing an everywhere locally soluble H cleanly under the Brauer–Manin premise.

Here is a test for the compatibility in §7. Write \(W=I\cap K\) and assume its two-dimensional \(\mathbf F_3\)-representation is absolutely irreducible. Suppose both quotient torsors have rational points. Then the following are equivalent.

* \(\operatorname{Pic}^1 H\) has a rational point.
* At all but finitely many places w one can choose **global** rational points of the two quotient torsors, allowed to depend on w, whose joint fibre has a point locally at w.

Indeed choose one pair and let \(\alpha\in H^1(k,W)\) be its obstruction. All attainable obstructions form \(\alpha+U\) where U is the finite-dimensional image of the connecting map on the product of the two quotient groups of rational points. If \(\alpha\notin U\), let \(L=k(W)\) and write \(G=\operatorname{Gal}(L/k)\). The order of G is even: otherwise it divides three by the order of \(\mathrm{GL}_2(\mathbf F_3)\), impossible for an absolutely irreducible two-dimensional representation. In fact \(H^1(G,W)=0\). To see this, the normalizer of any single Sylow three subgroup lies in a Borel; a nontrivial Sylow cannot be normal by irreducibility. Thus either \(3\nmid |G|\), when averaging suffices, or G has two distinct subgroups of transvections. In the basis of their respective fixed lines their two elementary matrix groups generate \(\mathrm{SL}_2(\mathbf F_3)\), so \(-1\) is central in G and kills cohomology. Restriction to \(G_L\) is therefore injective on \(H^1(k,W)\).

Take a basis \(u_1,\ldots,u_j\) of U. The image on \(G_L\) of their joint evaluations together with \(\alpha\) is a G-submodule of \(W^{j+1}\). It is the full module: any proper submodule would yield a nonzero G-linear map from this semisimple module to W vanishing on the image and hence a forbidden linear dependence by absolute irreducibility. Choose a group element evaluating all \(u_i\) to zero and \(\alpha\) to some nonzero vector. Chebotarev in the finite extension recording these cochains and W gives infinitely many good primes with such a Frobenius up to conjugacy. There W splits, every \(u_i\) vanishes locally, and \(\alpha\) does not. This contradicts the second property.

More generally, for arbitrary W of this form, any *fixed* pair compatible locally at almost all places is compatible globally. Indeed a class trivial on every cyclic subgroup vanishes by restriction to a Sylow three subgroup, which is cyclic, and transfer. One applies this to the finite quotient recording the W-action and the cocycle, using Chebotarev. Neither version permits replacing global quotient points by arbitrary local ones.

## 10. Effectivity for a fixed parameter and the remaining moving problem

The density assertion in §9 is the cubic-surface case of [Kollár, Unirationality of cubic hypersurfaces](https://arxiv.org/abs/math/0005146). For a prescribed smooth \(H_r\) one needs only finiteness of the 3-primary Tate–Shafarevich groups for S over k and E over the factors of R to obtain a terminating degree-one test by descent. Indeed \(I\sim S\) and \(K\sim E^R/E\). The latter is a factor up to isogeny of \(\operatorname{Res}_{R/k}E\), since the diagonal and trace-zero pieces split after inverting three. The relation transfers finiteness to J using Shapiro and the usual isogeny comparison (the kernel of the map on Tate–Shafarevich groups for a finite isogeny lies in the image of its finite Selmer group). Once Q has rank two and splits, the degree-one torsor has period dividing three by the trigonal pencils. Take one ruling of the smooth split quadric in §2. This ruling gives a k-divisor of degree three on H. We can arrange this rank-two case by §6. Alternatively without this assumption the period divides six and its 3-primary part is the only one relevant to a prime-to-three degree. In the latter version use \(\operatorname{Pic}^2 H\) instead if necessary.

For a locally soluble H, enumerate both rational points on the degree-one torsor and tests of 3-divisibility through finite Selmer descents. A nonzero period-three class in finite \(\Sha(J)[3^\infty]\) cannot be divisible to every 3-power there. To spell out the test, choose the above rational degree-three divisor, so the affine cover of the degree-one torsor by cube roots of its associated class is a finite étale \(J[3]\)-torsor with known class \(\eta\in H^1(k,J[3])\) mapping to the degree-one class. The fibres of \(\operatorname{Sel}_{3^n}(J)\to\operatorname{Sel}_3(J)\) above \(\eta\) can be tested by finite descent. If the latter class maps to zero in \(\Sha\), it is Kummer for a rational J-point, whose Kummer classes at every higher level supply compatible lifts. If instead a lift exists at level n then the degree-one class is \(3^{n-1}\) times a class of \(\Sha\). Thus one of the two searches must terminate. This does not give uniform control as r varies.

The missing implication in full generality is existence of a specialization with a global degree-one class from suitable adelic data. In particular the specialization theorem of §4 supplies points in every completion, not an adelic family on the specialized curve annihilating its full Brauer group. Its use here only imposes finitely many horizontal conditions. A proof of the missing implication would require additional arithmetic, for example control of both moving isogeny tests and their finite joint obstruction in §7.

A quick obstruction to dropping the compatibility step over general fields is worth noting. Take a characteristic-zero field containing the cube roots of unity and two independent variables T,H. Consider the genus-four intersection
\[
       x^3+T y^3+H z^3+TH w^3=0,\qquad xy+\nu zw=0
\]
for a generic nonzero \(\nu\). It fits the shape of §2 with \(A=H,B=TH,f_0=1,f_1=T\). Both tests of §7 individually have rational solutions: the first by §8, the second because the root algebra of the auxiliary projection is that of \(\alpha^3=B/A=T\). Its embeddings label the three collinear points at affine-coordinate zero on the auxiliary cubic \(x^3+Ty^3+xy\,t+d t^3=0\). Yet the diagonal surface containing the intersection is anisotropic over \(\mathbf C(\nu)((T))((H))\), even over any finite extension of degree prime to three. In the H-adic residue extension \(-T\) cannot be a cube by T-adic valuations, and the two nonzero binary contributions have valuations in distinct classes modulo three. Thus no degree-one rational Picard class can exist by the first paragraph of §9. This illustrates a genuine finite lifting issue, albeit not over a number field with locally soluble H.

## 11. A single 27-point test once the elliptic marking is chosen

There is a convenient integral replacement of the last two tests after choosing \(b=(P_i)\) as in §7. Fix a rational root \(u_0\) of Q, set \(P_\pm=P_{\pm,0}\) as in §8, and put
\[
          \mathcal L_b=\sum_i j_i^*[P_i]-\pi^*[P_+]\in
                                      \operatorname{Pic}^3 H(k).
\]
The rational divisor \(\pi^*[P_+]\) consists of the three points on a ruling line of the quadric (use \(u=u_0,\ y=0\)). Under every \(j_i\) they map to a line section on C, since the linear projection defining \(j_i\) has centre off the quadric. Thus \(j_*\mathcal L_b=3b\) coordinatewise and \(\pi_*\mathcal L_b=3P_-\): each pullback \(j_i^*[P_i]\) projects under \(\pi\) to a hyperelliptic pair. These assertions also follow from the trace identity
\[
      [3]\eta=\sum_i j_i^*j_{i*}\eta+\pi^*\pi_*\eta-\omega_H
                \qquad(\eta\in\operatorname{Pic}^1 H).
\]
Indeed for a point the sum on the right before subtraction is three copies of that point plus the full six-term orbit through the u-projection, a hyperplane section of the canonical complete intersection. Then use linearity on divisors.

The scheme of simultaneous lifts
\[
 \mathcal V_b=\{\eta\in\operatorname{Pic}^1 H:\ j_*\eta=b,\
                         \pi_*\eta=P_-\}
\]
has order 27 and is a torsor for the kernel of \(I\to S\), namely \(S[3]/\langle\kappa\rangle\), since this map factors multiplication by three under \(S\to I\). Each lift satisfies \(3\eta=\mathcal L_b\). Its cohomology class \(\xi_b\) projects to the scalar obstruction \(-F(u_0)/A\) in the quotient by \(W=I\cap K\), up to inversion. The full degree-one test with that b is
\[
          \xi_b\in
          \delta_{I\to S}(S(k))\subset H^1(k,S[3]/\langle\kappa\rangle).
\]
Indeed the fibre over b of \(j_*\) is an I-torsor, and \(\mathcal V_b\) is the indicated finite reduction of that torsor. The moving rank-three coefficient module therefore has a rank-two submodule \(E[3]\otimes\chi\) and rank-one quotient \(\mu_3\), in the same order as the preceding lifting calculation.

## 12. Exact identification with the CM obstruction in the binary Fano pencil

This provides two independent Kummer realizations of **the same finite class**, one on a genus-two Jacobian quotient and the other on a geometrically CM threefold. The comparison is integral, including the order-three quotient and the specified elliptic marking.

Continue with the separated X of §1. Define \(G=F+Qt-c_*t^3\), \(c=c_*+d\), so \(G+c t^3=F+Qt+d t^3\) is \(C_d\). Write
\[
       \psi_c(t,Z)=aZ^3+bZt^2-ct^3,\qquad
       Y_c:\ C_d(x)+\psi_c(t',Z')=0
\]
as in fano-binary-pencil.md. Keep r general, excluding \(c\) with nonseparable binary cubic. With the roots \(\alpha_i^3=A/d,\ \beta_i=L/(3d\alpha_i)\), put \(U_i=\alpha_i y+\beta_i z\). There is a canonical matching of the three indices of §7 with the roots of \(\psi_c\):
\[
    \psi_c(y+z,r y+s z)
    =A y^3+B z^3+L yz(y+z)-d(y+z)^3
    =d\prod_i\big(U_i-(y+z)\big).
\]
Indeed \(\prod_i(T-U_i)=T^3-(L/d)yz\,T-(A y^3+Bz^3)/d\). The three factors are distinct and nonzero by separability. This proves the matching over k, in particular the common permutation sign \(\chi\). The resultant identity also proves the unexpected relation that the indicated specialization of the binary cubic always has cyclotomic discriminant sign.

Write \(K_{\mathrm{CM}}\) for the three-dimensional moving piece of \(\operatorname{Alb}F_1(Y_c)\) under binary scalar multiplication, and \(T_b\) for the fibre of its Albanese torsor over a chosen collinear triple b on \(C_d\). Its fixed scheme \(\Theta_b\) under the binary scalar is a torsor for \(K_{\mathrm{CM}}[\lambda_{\mathrm{CM}}]\), notation as in fano-binary-pencil.md §4. On H fix a ruling divisor \(\mathcal R=\pi^*P_+\) as in §11 and put
\[
      P_* = 3P_+ - (P_+ +P_-)
            \quad\in\operatorname{Pic}^1 D,\qquad
      \mathcal V_b^*=\{\eta\in\operatorname{Pic}^1 H:
                      j_*\eta=b,\ \pi_*\eta=P_*\}.
\]
This differs from §11 only by changing the rational norm target on D, so that its class differs by a known Kummer element for \(I\to S\).

The isomorphism on the full fixed loci is the following rule. Denote the cone line points on the Fano Albanese torsor by \(o_i(P)\). Put \(i_F:E^R/E\to J_F\) for the embedding of fano-binary-pencil.md §3 and \(j^*:E^R/E\to J\) for that of §7. Then send
\[
             o_i(P)+i_F(v)\ \longmapsto\
             \mathcal R-j_i^*[P]-j^*(v).
\]
For fixed i this is independent of the choice of P, because the variation on either side is exactly the indicated coordinate inclusion with opposite sign. Its norm on D is \(P_*\) and its j-image is the required marking: \(j_*\mathcal R\) consists of three hyperplane classes, and \(j_*j_i^*[P]\) has i-coordinate \(2P\), other coordinates \(\mathcal O_C(1)-P\). The variation on \(E^R/E\) has the correct sign by the formulas \(p_* i_F=\sum-3,\ j_*j^*=3-\sum\).

There are three distinct components on the left by fano-binary-pencil.md §4. On the right they are distinct as well. Let \(\rho\) generate the cyclic deck action on H; it cyclically permutes the three \(j_i\), and fixes \(\mathcal R\). If the images for two different labels differed by K then \((\rho-1)\xi\in K\) for a degree-one class \(\xi\). Since \(\rho-1\) is an isogeny on K, we could translate \(\xi\) by a member of K to get a \(\rho\)-invariant geometric degree-one class. Over the algebraic closure an invariant line bundle for a cyclic group can be linearized by rescaling the generator's lift to make its third power the identity. Descent through the étale degree-three quotient would then force its degree to be divisible by three. This is impossible. The three components therefore match bijectively, since \(\ker(\pi_*)/K\) has order three.

Finally the rule is affine, not just a bijection of components. One may see this without any group-extension choices. On the left the sum of the three points \(o_i(P)\), for a fixed P, is constant in P by the plane-section relation. On the right the sum of the three \(j_i^*[P]\) is a hyperplane section independent of P, by projection to the u-line. The two differences \(o_2(P)-o_1(P)\) and \(o_3(P)-o_2(P)\) need not be equal when P is not a flex. To prove affinity it suffices to check their difference and three times either one against the known map \(-j^*\) on the identity component. This check is made in §13.

## 13. Affinity and the two maps out of the common class

Work geometrically and choose a flex P of \(C_d\). For this choice the three \(o_i(P)\) differ by 3-torsion since they lie over the same marking and are fixed by binary scalar multiplication. Their oriented consecutive differences coincide. In fact the tangent hyperplane to the cubic threefold at \((P,0)\) cuts out a cone over the smooth plane cubic \(\gamma v^3+\psi_c(t',Z')\) with \(\gamma\ne0\), because P is a flex. The three joining lines correspond on this plane cubic to the three collinear flexes with \(v=0\). Their consecutive differences coincide in its Jacobian and hence in the Fano Albanese.

On H one has \(3j_i^*[P]=\omega_H\) for every i, since \(3P\) is a line section of \(C_d\) and the projection defining \(j_i\) is linear and basepoint free. Also \(\sum_i j_i^*[P]=\omega_H\) as above. Thus the consecutive differences of the right-side representatives coincide and have order three as well. Translation by a component generator and by the connected component now agrees with the rule in §12; this proves affinity everywhere. The proof used a flex only to verify the identity after base change. The rule itself descends, so its induced linear map on kernels is Galois equivariant.

Restricting to any specified b therefore gives a Galois isomorphism
\[
     K_{\mathrm{CM}}[\lambda_{\mathrm{CM}}]
         \ \simeq\ S[3]/\langle\kappa\rangle
\]
and an identification of its finite torsors \(\Theta_b\simeq\mathcal V_b^*\). In particular the common class can be killed in **either** of the Kummer targets
\[
 \begin{split}
     &K_{\mathrm{CM}}^\chi(k)\ \xrightarrow{\delta_{\lambda_{\mathrm{CM}}}}\
                    H^1(k,K_{\mathrm{CM}}[\lambda_{\mathrm{CM}}]),\\
     &S(k)\ \xrightarrow{\delta_{I\to S}}\
                    H^1(k,S[3]/\langle\kappa\rangle).
 \end{split}
\]
Membership in the first yields a rational Fano Albanese origin on \(Y_c\), hence a prime-to-three zero-cycle on X. Membership in the second gives a rational degree-one Picard class on H, hence the same conclusion by §9. The scalar class of the second is evaluated at \(P_*=2P_+-P_-\), giving \(-AB^2/f_0^3\equiv A/B\), the inverse convention to \(\alpha_i^3\equiv B/A\).

The comparison does not imply that the two Kummer images cover the Selmer intersection. In particular a decomposition as a sum of two elements from the respective images does not yet supply either single membership. The utility is that one fixed finite obstruction now admits two different arithmetic approaches, with the CM factor geometrically a power of a j-zero elliptic curve while S is a genus-two Jacobian.

## 14. A geometric incarnation of the comparison

Over the algebraic closure take coordinates U,V diagonalizing the binary cubic of §12 so that the i-th root has \(U/V=\zeta^i\) and \(\psi_c=m(U^3-V^3)\). Put \(a_1=\alpha y,\ b_1=\beta z\). The collinear triple on \(C_d\) has third coordinates \(a_1\zeta^i+b_1\zeta^{-i}\). The interpolating projective map from the binary line to their joining line has lift
\[
       x'=u(b_1 U-a_1 V),\qquad t'=b_1^2 V-a_1^2 U .
\]
At \(U/V=\zeta^i\) the identity follows by direct multiplication. Substitution in the cubic yields
\[
 C_d(x',t')=-d(a_1^3-b_1^3)^2(U^3-V^3)
                =-V_D^2(U^3-V^3)/d ,
\]
where \(V_D=Ay^3-Bz^3\) is the genus-two ordinate. Indeed the binary polynomial vanishes at all three roots, so its value at \((1,0)\) suffices, and \(Q=-3d a_1 b_1,\ F=-d(a_1^3+b_1^3)\). Thus the pullback of the Fano degree-three map along H, after normalization, is obtained by adjoining a scaling \(\omega^3=md/V_D^2\), equivalently \(W^3=md\,V_D\). In particular over the algebraic closure it is a fibre product of H with a cyclic cubic extension of D. The latter curve has plane sextic model \(W^6=(md)^2(F^2+4\lambda Q^3)\). This explicit geometry does not yet remove the arithmetic obstruction of §13.
