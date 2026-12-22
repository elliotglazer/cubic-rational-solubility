# The moving flex slice and the local Kummer condition

Notes, 21 December 2026. Continue with the notation of fano-binary-pencil.md over a number field k. Assume
\[
 X:G(x)+aZ^3+bZ\ell(x)^2=0,\qquad ab\ne0 ,
\]
is smooth and everywhere locally soluble. Put \(H=\ker\ell,\ \gamma=G|_H,\ Q_v=\Phi(v,-,-)\), with \(\Phi\) the polarization trilinear of G. Assume first that the binary sextic \(\gamma(v)\det Q_v\) is squarefree on \(\mathbf P(H)\). An example is \(G=\sum_{i=3}^5 a_i x_i^3+d(\sum x_i)^3\), \(\ell=\sum x_i\), with the three nonzero coefficients \(a_i\) pairwise distinct and binary restriction separable. Indeed then \(\det Q_v=\prod a_i v_i\).

## 1. A genus-two family with integral fibres

Let \(\Gamma\) consist of pairs \((v,L)\) where \(v\in\mathbf P(H)\), L is a line of the x-plane through v, and \(\det(Q_v|L)=0\). Use L for its vector plane as well. In a basis \((v,w)\) the equation is
\[
           \gamma(v)Q_v(w,w)-Q_v(v,w)^2=0.
\]
It is a binary quadratic in w modulo v, with discriminant \(-\gamma(v)\det Q_v\) up to squares, by taking a Schur complement. Simple discriminant zeros rule out identically zero fibre quadratics. Thus \(\Gamma\) is a smooth genus-two double cover of \(\mathbf P(H)\).

When \(\gamma\ne0,\ L\ne H\), choose \(\ell(w)=1\) and set
\[
        x_0=w-Q_v(v,w)v/\gamma(v),\qquad c=-G(x_0).
\]
Then \(G(x_0+sv)=-c+\gamma(v)s^3\), so \(x_0\) is a flex of \(C_c:G+c\ell^3=0\) whenever smooth. The section over L is
\[
   D_{v,L}:\ \gamma(v)s^3+\psi_c(y,Z)=0,\qquad
   \psi_c(y,Z)=aZ^3+bZy^2-cy^3,\qquad x=x_0y+sv .
\]
It is geometrically integral because \(\psi_c\) cannot be a cube over the algebraic closure. Smooth fibres have j-invariant zero.

At \(\gamma=0\) the unique L is \(v^\perp\) for the nonsingular \(Q_v\), and \(L\ne H\) by simplicity of that root. Taking \(\ell(w)=1\) gives
\[
       3 Q_v(w,w) s y^2+G(w)y^3+aZ^3+bZy^2=0,
\]
where \(Q_v(w,w)\ne0\) since \(Q_v|L\) has radical exactly v. This cubic is geometrically integral by primitivity and linearity in s. At \(L=H\) the fibre is the smooth \(\gamma(x)+aZ^3=0\). The proper family of plane sections therefore has geometrically integral fibres throughout. Outside finitely many primes this holds in reduction by spreading out. Every specialization above the remaining primes is locally soluble, since a geometrically integral plane cubic over a finite field of characteristic above three has a smooth point by the elliptic curve bound or normalization, and this point lifts by Hensel.

## 2. The map to the c-line

Its poles on \(\Gamma\) are the three points above \(\gamma=0\), simple, and both points at \(L=H\), triple. For the first kind put \(h=Q_v(v,w), q=Q_v(w,w)\) for affine w as before. Then \(h^2=\gamma q\), q is a unit, \(\gamma\) has order two and \(G(x_0)=G(w)-qh/\gamma\). At \(L=H\) take w regular independent of v, dropping the affine normalization. The restriction of the defining equation to \(L=H\) is the binary Hessian of \(\gamma\) up to a factor, with two simple roots disjoint from \(\gamma=0\), by diagonalization of a separable binary cubic. Hence \(\ell(w)\) vanishes simply there. Diagonalization also shows \(G(w-(h/\gamma)v)\ne0\) at the limit. Dividing this vector by \(\ell(w)\) proves the pole claim. In particular c has degree nine.

Whenever \(C_c\) is smooth the fibre consists of its nine flexes with tangent lines. A flex at infinity is impossible by nonsingularity of \(Q_v\) there. A finite flex with tangent meeting infinity at a zero of \(\gamma\) is impossible by degree. All others determine a unique v and L, and conversely. The two values where
\[
                   \Delta(c)=-4ab^3-27a^2 c^2
\]
vanishes necessarily give smooth \(C_c\). Otherwise a singular affine point of \(C_c\) paired with the double root of \(\psi_c(1,Z)\) would give a singular point on X.

## 3. Simultaneous local solubility after a small extension

Lifts of \(\ell(x)=1\) to pairs \((v,L)\) with \(x\in L\) are cut out by the binary quartic
\[
                 R_x(v)=\gamma(v)Q_v(x,x)-Q_v(v,x)^2.
\]
For general x all four roots are simple. Indeed this incidence scheme is the affine part of the tautological projective line bundle over \(\Gamma\). Its projection is dominant as L varies, and the equation cuts it out scheme-theoretically since v and x determine L. Apply generic smoothness. Any finite set of exceptional pairs can be avoided at all four roots.

At each bad place in §1, including the infinite places, take a local X-point with affine projection and étale there for \(X\to\mathbf P_x^2\), possible by smooth local density. Nearby local x still lift. Choose one global x satisfying these open conditions and avoiding the exceptional loci by weak approximation. Require all \(C_c,\psi_c\) above these roots smooth/separable. Adjoin one root of a factor of degree prime to three, necessarily at most four. Over the resulting field \(k'\), the corresponding j-zero plane section D is everywhere locally soluble. At each old place the chosen x lifts already over the original completion and lies on D after every specialization since \(x\in L\). At every other place use §1.

## 4. What this implies for the Fano class

Replace k by \(k'\). On \(Y_c:G_c(x)+\psi_c(y,Z)=0\) the tangent hyperplane at \(P=(x_0,0,0)\) cuts out the cone over D with vertex P. Each point \((s,y,Z)\) of D gives the line joining P to \((sv,y,Z)\). These lines land over the marking \(b_0=(x_0,x_0,x_0)\) in fano-binary-pencil.md, since \(3x_0\sim H_{C_c}\). Hence \(\theta_{b_0}\) is locally \(\lambda\)-Kummer everywhere.

There is a limitation. For a general line on Y, intersection with this tangent hyperplane and projection from P gives a rational map from the Fano surface to D, extending by properness and the absence of rational curves on D. It induces a map of Albanese torsors \(T\to D=\operatorname{Alb}^1D\). Consequently
\[
        T(k)\ne\varnothing \iff T_{b_0}(k)\ne\varnothing
                              \iff D(k)\ne\varnothing.
\]
For this marking the residual torsor class lies in a split summand \(\mathbf F_3(\varepsilon)\subset K[\lambda]\). Indeed the three points of D at \(s=0\) are collinear flexes, so their differences in the Jacobian of D generate a group of order three. Their three corresponding lines give distinct points of T modulo \(i(A)\) as shown in §4 of fano-binary-pencil.md. Their differences therefore give a Galois-stable line complementary to \(E[3]\varepsilon\).

## 5. A nonflex marking that moves over a rational parameter

Keep the chosen v but allow an affine w with \(\ell(w)=1,\ \Phi(v,v,w)=0\) and parameter r satisfying
\[
        3Q_v(w,w)=\frac{b\gamma(v)}{a} r^2.
\]
The resulting conic U with point \((x_0,0)\) is rational. Indeed the form on the plane orthogonal to v is nonsingular if we choose \(\det Q_v\ne0\), as we may in §3. Its coefficient on the infinite direction is nonzero since v is not a Hessian root of \(\gamma\), likewise arranged. Put
\[
           c=-\frac{G(w)}{1+\gamma(v)r^3/a}.
\]
For each root z of \(az^3+bz-c=0\) let \(P_z=w+rvz\). The identity
\[
       G_c(w+rvZ)=\frac{\gamma(v)r^3}{a}\psi_c(1,Z)
\]
gives a collinear marking \(b_r\), specializing at zero to the triple flex. Moreover, for \(\rho^3=-\gamma(v)/a\) there is the graph line in the specified fibre
\[
        x=w y+rv Z,\qquad (y',Z')=r\rho(y,Z),
\]
where \(y',Z'\) are the binary coordinates of Y and \([y:Z]\) parametrizes the line. Use r nonzero.

On projectivizing with coordinates \([w:r]\) write \(t=\ell(w)\). Then \(c=-G(w)/(t^3+\gamma(v)r^3/a)\). A base point would have \(t\ne0\) and, after normalizing \(t=1\), would give the line \(x=w y+rv Z\) on X, with Z the last coordinate of X. Thus v would be one of the finitely many projections of intersections of geometric lines of X with \(\ell=0\). No line lies in that plane since \(\gamma(x)+aZ^3=0\) is smooth. Exclude these finitely many v in §3. The map \(c:U\to\mathbf P^1\) has degree six.

The six points above either value \(c_*\) with \(\Delta(c_*)=0\) are distinct for general v. Write d for the repeated binary root. Each of the six tangent contacts P on \(C_{c_*}\) from v is finite by excluding the directions of tangents at infinity. They are distinct by avoiding its nine flex directions. The six contacts are the simple ramification points for projection from v by Riemann–Hurwitz. Put
\[
           r=\frac{\Phi(v,v,P)}{d\gamma(v)},\qquad w=P-rdv .
\]
Then \(\Phi(v,v,w)=0\) and \(3Q_v(w,w)=-3\gamma(v)r^2d^2=b\gamma(v)r^2/a\). The equation of \(C_{c_*}\) at P gives the required c-value. Here r is nonzero since we excluded the flex directions.

## 6. Local solubility of the moving marking

Assume now that each finite singular fibre of \(G+c\ell^3\) has a single ordinary node. This holds in the displayed diagonal-plus-cube example. Critical points on \(\sum x_i=1\) have \(a_i x_i^2\) constant, hence are obtained by normalizing \(x_i=\pm1/\sqrt{a_i}\) modulo common sign. No normalizing sum vanishes, by squarefreeness of the binary restriction. The Hessian on \(\sum dx_i=0\) is nonsingular since \(\sum 1/(a_i x_i)\ne0\) after normalization. The four critical values are distinct since equality of squared sums for different signs would force equality of two coefficients.

**Claim.** There exist nonempty open local conditions on U at finitely many places, with arbitrary additional Hilbert irreducibility conditions allowed, such that for every rational parameter satisfying them and avoiding the globally degenerate parameters the specified \(T_{b_r}\) is everywhere locally soluble.

Here is the only monodromy input. Around a finite nodal c-value let g be a geometric local loop on \(\Lambda=T_3 K\), a free rank-three module over \(\mathcal O=\mathbf Z_3[\zeta_3]\). Then g has order three and \(g-1\) has rank one over \(\mathcal O\), with primitive image. In fact \(Y_c\) at the singular parameter has one isolated singularity, analytically with special equation \(u_1^2+u_2^2+\psi_c(y,Z)=0\). Its Milnor number is four since the quadratic partials of a separable binary cubic are a regular sequence. The constant deformation has nonzero derivative in the base direction there. By the [Milnor bouquet theorem](https://agag-mschulze.math.rptu.de/download/agmc.pdf#page=16) and the vanishing-cycle sequence, variation on \(H^3\) has rank at most four. Use the Abel–Jacobi identification of [Clemens–Griffiths](https://publications.ias.edu/sites/default/files/intermediatejacobian.pdf) to transfer this bound to J and comparison to work over \(\mathbf Q_3\). The factor \(A=E^{B_c}/E\) already contributes rank two over \(\mathbf Q_3\) by Picard–Lefschetz for the plane nodal curve, as \(B_c\) is unramified. Thus the rank on K over \(\mathcal O\) is at most one. The action on \(\Lambda/\lambda\Lambda\cong K[\lambda]\) includes the nontrivial transvection on \(\varepsilon E[3]\) since the plane nodal fibre is type \(I_1\) and the parameter is transverse. This proves rank one and primitivity. Finiteness follows from isotriviality of K. Indeed the pure tangent Eisenstein type gives constant periods and the polarization gives finite stabilizer. Thus the nontrivial eigenvalue is a root of unity in \(\mathbf Q_3(\zeta_3)\) congruent to one modulo \(\lambda\), and has order three.

This description holds at specializations approaching each such value modulo any prime outside a fixed finite set, with inertia acting through a power of g. For precision, over a finite extension of the constants trivialize the polarized isotrivial K by a finite étale cover away from the exceptional parameters. One can use the finite scheme of polarized isomorphisms to a fixed fibre, which exists after extension by rigidity. Compactify and spread the finite cover, the constant variety, polarized trivialization and ramification sections over the integers outside a finite set. The local ramification remains tame there, with the inertia group at a specialization a subgroup of the inertia of the branch section by the local model \(s\mapsto s^e\) in strict henselizations. Extending constants is unramified outside a finite set, which does not change geometric inertia. Thus \(T_3 K\) has torsion-free inertia coinvariants even when the intersection multiplicity exceeds one. This also covers the ordinary good parameters where inertia acts trivially.

For the local application let L be a finite extension of \(\mathbf Q_p,\ p\ne3\), with maximal unramified extension \(L^{nr}\). If inertia acts cyclically on \(T_3 K\) and its generator g has \(g-1\) of saturated image, then
\[
            H^1(\operatorname{Gal}(L^{nr}/L), K(L^{nr}))[3^\infty]=0 .
\]
Indeed \(K[3^\infty]^I\) is divisible by the saturation assumption, via Smith form applied to \((g-1)\) acting on \(\Lambda\otimes\mathbf Q_3/\mathbf Z_3\). Thus \(K(L^{nr})\) is 3-divisible as every point over a finite unramified extension is 3-divisible there up to a 3-primary torsion point, by compactness and the open pro-p subgroup. A class of order dividing a power \(3^n\) therefore lifts from \(K(L^{nr})[3^n]\) by the Kummer sequence. But Frobenius minus one on the divisible group \(K[3^\infty]^I\) has finite kernel by finiteness of local torsion, hence is surjective. This kills the lifted cocycle, since the Galois group is procyclic.

Enlarge the fixed exceptional set to include small primes, places where \(\gamma(v)/a\) is a nonunit, and all bad reductions of the preceding finite data. At every remaining place use the following cases.

1. If c has a pole modulo the place, then in primitive coordinates \(t^3+\gamma(v)r^3/a\) vanishes modulo the prime and r,t are units. Indeed their simultaneous vanishing is excluded by the conic equation at infinity. Thus \(-\gamma(v)/a\) is a local cube by Hensel and the graph line supplies a point.
2. If \(\Delta(c)\) vanishes in reduction with c integral, \(C_c\) has good reduction. The isolated binary root i lifts by Hensel. For the other two j,k the marked points already coincide in reduction. Use their homogeneous formula w+rvz in primitive conic coordinates. This vector is nonzero even at t=0 because w is independent of v by orthogonality and the conic equation. Then \(P_j-P_k\) has a unique third in the formal group, with sign changed if the roots are swapped. The explicit formula of fano-binary-pencil.md §4 gives a rational fixed point on \(T_{b_r}\).
3. Otherwise c reduces at a good parameter or one of the finite nodal parameters. The graph line gives an unramified splitting of the specified torsor, since \(-\gamma(v)/a\) is a unit. Its class is killed by three. Now apply the local lemma.

At the finite set of exceptional places impose small neighborhoods of \((x_0,0)\) on U. The class there is soluble by §4, and the family of K-torsors is smooth on a neighborhood of this parameter by the abelian scheme and marking construction. Local solubility persists by smoothness. Weak approximation with Hilbert irreducibility on U now proves the claim.

## 7. Cyclic descent on the genus-two base independently of the Fano argument

Drop the extra nodal hypothesis of §6 and retain the sextic hypothesis at the start. Use the double cover \(\widetilde\Gamma\to\Gamma\) adjoining an order on
\[
  \alpha+\beta=3c/b,\quad
  \alpha\beta=-b/(3a),\quad
  (\alpha-\beta)^2=-\Delta(c)/(3a^2b^2).
\]
The binary normalization is
\[
  \psi_c/\gamma=d_1(Z-\alpha y)^3+d_2(Z-\beta y)^3,\qquad
  d_1=-\frac{a\beta}{(\alpha-\beta)\gamma},\quad
  d_2=\frac{a\alpha}{(\alpha-\beta)\gamma}.
\]
In particular \(d_1d_2=-a^3 b^3/(\Delta\gamma^2)\equiv\gamma/\Delta\) modulo cubes. A change of local frame for v changes \(\gamma\) by a cube and is harmless.

The cover has eighteen simple branch points R, nine over each zero of \(\Delta\), by §2, hence genus twelve. The following valuations are on that double cover, in regular local frames. Denote by \(P_i\) the three points of \(\Gamma\) above \(\gamma=0\) and by \(Q_j\) the two with \(L=H\).

| location | number | orders of \((d_1,d_2)\) |
|---|---:|---|
| R | 18 | \((-1,-1)\) |
| above \(P_i\) with \(\alpha\) a pole | 3 | \((0,-2)\) |
| above \(P_i\) with \(\beta\) a pole | 3 | \((-2,0)\) |
| above \(Q_j\) | 4 | \((6,0)\) or \((0,6)\) |

Indeed over a pole of c one of the two roots has that pole order and the other vanishes to that order. The function \(\gamma\) has order two at each \(P_i\). All remaining valuations vanish modulo three.

Fix a mark from §3 and use \(g=\psi_{c_0}\) at that mark. Denote its elliptic companion **curve** by \(\mathscr E_t:tS^3+g(U,V)=0\), with Jacobian \(E_t\). Let \(\mathscr D_g\) be the normalization of \(\Gamma\) in the projective root identifications \(g\to\psi_c\). In a local lift M write \(\psi_c(MY)=d\,g(Y)\). Take the further cyclic cover \(\mathscr C_t\to\mathscr D_g\) by \(z^3=\gamma/(t d)\). Its points give isomorphisms from the companion to the section by \(s=S/z,\ (y,Z)=M(U,V)\). Different lifts do not change the construction.

Over the algebraic closure, diagonalize g as \(g_1 U^3+g_2 V^3\). In these coordinates \(\mathscr C_t\) is the cover
\[
                q_1^3=t d_1/g_1,\qquad q_2^3=t d_2/g_2
\]
of \(\widetilde\Gamma\), with inverse section isomorphism
\[
             [s:y:Z]\longmapsto
       [s:q_1(Z-\alpha y):q_2(Z-\beta y)] .
\]
The q-quotient \(q_1/q_2\) gives \(\mathscr D_g\). Both cubic characters are independent geometrically by the two kinds of \(P_i\). Consequently

* \(\mathscr D_g\) has genus 40, with six ramification points over the double cover.
* \(\mathscr C_t\to\mathscr D_g\) branches over the 54 letters above R, and \(\mathscr C_t\) has genus 172.
* The product quotient \(\mathscr W_t\) given by \(q_1q_2\) over the double cover has genus 58, branched at 24 points. The cover \(\mathscr C_t\to\mathscr W_t\) is étale of degree three. Its deck group acts by translations on the companion since \([s:U:V]\mapsto[s:\zeta U:\zeta^{-1}V]\) has no fixed point there. This quotient descends, being the translation subgroup in the isomorphisms. Over \(\Gamma\) the sign involution interchanges the two binary coordinates, with invariant product, so the geometric product-only cubic quotient over \(\Gamma\) has genus 25, branched at \(18+3\) points.

In choosing the mark in §3 we may require degree four, with the field of the mark disjoint from any fixed finite extension, and g with full root group \(S_3\) over that field even after composing with the fixed extension. Indeed the ordered-root scheme of \(\psi_c\) over \(\Gamma\) is geometrically connected by the sign double cover and the cubic quotient just computed. Pullback to the plane incidence in §3 stays geometrically connected since the extra line coordinate is rational. Apply Hilbert irreducibility with the earlier local requirements, retaining geometric transitivity for the degree-24 cover after the fixed extension. Thus in particular if the initial field excludes cube roots of unity, one can keep the binary sign independent of the cyclotomic sign.

There is a rational mark on \(\mathscr D_g\) via the identity isomorphism and the corresponding point on \(\mathscr C_{t_0}\) at \(t_0=\gamma(v_0)\). The companion at \(t_0\) is everywhere locally soluble by §3. A single t with \(\mathscr E_t(k)\ne\varnothing\) and a divisor of degree one on \(\mathscr C_t\) would suffice for an X-point, by properness, pushforward and Alexeev–Schreieder. Finiteness of Tate–Shafarevich alone does not yield those simultaneous properties with this argument.

## 8. Line evaluations and their exact degree

Every geometric line m on X intersects each section in §1 in exactly one point since all fibres are integral. This gives morphisms \(p_m:\Gamma\to X\) and \(\phi_m:\mathscr C_t\to\mathscr E_t\) by the displayed inverse isomorphism and properness. The map \(p_m\) to m has degree four. Indeed the family of planes through the Z-vertex is parametrized by L in the dual x-plane with line bundle of degree four by the incidence computation. The two linear restrictions defining the intersections with m have no common zero.

For distinct geometric lines the exact degrees of the difference maps to \(E_t\) are
\[
              \deg(\phi_m-\phi_n)=
           \begin{cases}72& m,n\ \text{skew},\\
                          144& m,n\ \text{meeting}.
           \end{cases}
\]
To prove this, count the inverse image of zero. On the smooth family this is the pullback of coincidences of \(p_m,p_n\); a generic isomorphism of smooth elliptic curves extends at every place of good reduction of both, after choosing sections locally. Coincidences occur precisely for planes through the common point of m,n when it exists, with total degree four on \(\Gamma\), and 72 after pullback. Indeed the two intersecting lines have distinct tangent directions and the marked intersection on each line moves from the common point to exactly the order of contact of the plane family with the hyperplane of planes through that point. This computes the diagonal ideal at any smooth point of the fibre.

All selected line intersections lie in the smooth loci even at cusps, since a line through the singular point would be contained in the tangent plane to X and thus contradict integrality of the section. There is one extra simple zero at every lift of a cusp, in addition to any coincidence order. Here are the local calculations.

* At R use \(h=Z-\alpha_0 y\), where \(\alpha_0=\alpha=\beta\) is the double root in the special fibre. Every smooth point has \(h\ne0\). After setting \(h=1\), s is a coordinate on the smooth part of the cusp by \( \gamma s^3+a(Z+2\alpha_0 y)=0\). On the total cover take the uniformizer u with \(\alpha-\beta\) of order three. Both \(q_i\) have simple poles. The target coordinate \(s/(q_1(Z-\alpha y))\) at the limiting flex therefore equals u times a regular function reducing to a fixed nonzero scalar times s. Its difference at two sections has order one plus the order of their coincidence, using this relative coordinate also when they meet.

* At \(P_i\) assume \(\alpha\) has the pole. Set \(y=1\), which covers the smooth part. In the notation of §2 the regular affine coordinate in the moving line basis \((w,v)\) is \(s'=s-h/\gamma\), and Z is a coordinate on the smooth part by the linear equation for \(s'\). In the uniformizer u upstairs, \(h/\gamma\) has a pole of order three, \(q_2\) a pole of order two and \(\beta\) a zero of order three. The target coordinate \(q_2(Z-\beta)/s\) at the limiting flex is u times a regular function reducing to a fixed nonzero scalar times Z. The other ordering is identical upon relabeling.

Thus the extra contributions total \(18\cdot3+6\cdot3=72\) as required. Moreover the difference maps factor through \(\mathscr W_t\) because the subgroup acts by translations. Their degrees on this quotient are 24 and 48 respectively. This exhibits a concrete fixed factor and explains why descent on one cyclic cover alone leaves 3-adic issues. The degree calculation does not assert integral saturation of the corresponding lattice.

Equivalently, the cyclic cover of \(\Gamma\) by \(\rho^3=\gamma(v)\) has genus seven. Over a general c its 27 points are the lines on the cyclic cubic surface \(G_c(x)=z^3\): each tangent at a flex lifts to three lines under the cyclic projection, and the displayed normal form gives their three labels. After pulling back to the rational ordered-binary cover of the c-line and applying the binary scalar twist this is exactly the construction of \(\mathscr C_t\).

## 9. Removing the sextic and nodal restrictions when there are no Eckardt points

Assume X has no geometric Eckardt point. Use a rank-two polar in fano-binary-pencil.md. A rank-one polar away from X would instead express X as a cyclic cubic surface, which has geometric Eckardt points at the flexes of its smooth plane branch cubic. As before assume the binary restriction \(\gamma\) separable.

The two binary forms \(\gamma\) and \(\delta(v)=\det Q_v\) have no common zero. Indeed for a zero v of \(\gamma\) its polar for X is the same ternary quadric extended by zero in the Z-coordinate. If \(\delta(v)=0\), the full polar has rank at most two and its restriction to the tangent plane to X vanishes. To see this, quotient by its kernel and use that the orthogonal complement of a nonzero isotropic vector in a binary nondegenerate form is the same isotropic line. The tangent section is then three lines through v, necessarily distinct by smoothness of X, contradicting the assumption. Thus \(\delta\) is nonzero. In characteristic zero all finite \(C_c\) are geometrically integral, since a line component would meet infinity at some such v and give a two-dimensional totally isotropic space for \(Q_v\), impossible.

At every zero of \(\delta\) the polar \(Q_v\) has rank two. A rank-one polar here again gives a rank-one polar for X, excluded above. Hence the binary quadratic defining \(\Gamma\) has no identically zero fibre. A repeated zero v of \(\delta\) is exactly double. To see this, write \(p=\ker Q_v\), choose u completing v to a basis of H, and use the derivative of the determinant to obtain \(Q_u(p,p)=0\). Together with \(Q_v(p,p)=0\) this makes p a singular point of some affine member \(C_c\), since p cannot lie at infinity by separability of \(\gamma\). In the basis \((v,u,p)\), \(Q_v\) has last row zero and \(Q_u(v,p)=Q_v(u,p)=0\). Also \(Q_u(u,p)\ne0\) since otherwise the plane cubic has a triple point at p. The coefficient of \(t^2\) in \(\det Q_{v+tu}\) is \(-\gamma(v) Q_u(u,p)^2\) in these coordinates and is nonzero.

Use the normalization of \(\Gamma\). It is irreducible by ramification at the three simple \(\gamma\)-roots. Its genus h is two when \(\delta\) is squarefree and one otherwise. The arguments of §§1–5 and 7–8 still apply. The poles over \(\gamma=0\) and \(L=H\) are unchanged since they are smooth points of the incidence curve (the latter by transversality to \(L=H\)). The quartic incidence argument applies away from finitely many exceptional points. The genera of \(\widetilde\Gamma,\mathscr D_g,\mathscr C_t,\mathscr W_t\), the product-only quotient, and the 27-line curve become, respectively,
\[
            2h+8,\quad 6h+28,\quad18h+136,\quad
                  6h+46,\quad3h+19,\quad3h+1.
\]
The degree computation of §8 is unchanged.

## 10. A simpler arithmetic local argument allowing a further prime-to-three extension

In §§4–5 the moving torsor is split by the **same constant extension** \(k(\rho)\) for every ordinary parameter, since the displayed graph line uses only \(\rho^3=-\gamma(v)/a\). This permits the following argument without any monodromy at the bad fibres.

Let \(\mathcal T\to U^0\subset\mathbf P^1_k\) be a smooth proper family of geometrically integral varieties with a rational section after an extension of constants. Suppose one k-rational fibre is everywhere locally soluble. Then for every sufficiently large degree n there are closed points of degree n inside any prescribed Hilbert subset with everywhere locally soluble fibre over their residue field.

This follows from [Harpaz–Wittenberg, Theorems 5.1 and 6.2](https://www.math.univ-paris13.fr/~harpaz/fibration_method.pdf#page=14), with zero horizontal Brauer subgroup. Here are also direct details for this special case. Put the chosen point at \(u=0\), and let M be a squarefree polynomial vanishing at all finite bad parameters. Shrink the base if needed away from 0 so the section is everywhere regular there. Fix a finite set S of places covering bad arithmetic reduction, infinity, and any nonunit coefficients in the leading term and the constant term of M. Outside S, ordinary integral specializations with M unit give locally soluble fibres over every finite extension of the completion, by spreading out, uniform Lang–Weil and Hensel.

Choose one further finite place p completely split in the constant extension, so every ordinary parameter is safe there. Consider the polynomial
\[
                   u^n+M(u)\,q,\qquad q\in k.
\]
Take \(n>\deg M\). Its incidence over the q-line is rational, with projection \(u\mapsto -u^n/M(u)\) finite of degree n on suitable opens. By composing this map with the covers defining the desired Hilbert subset, ordinary Hilbert irreducibility gives an irreducible polynomial with a root satisfying those Hilbert conditions. This can be done with q simultaneously very small at S and integral off \(S\cup\{p\}\). Indeed a Hilbert subset contains a nonempty simultaneous open condition at finitely many other finite places, disjoint from \(S\cup\{p\}\), which can be taken integral. For each irreducible cover prescribe separately, at suitable fresh places, Frobenius in each conjugacy class in its Galois closure. Use Chebotarev on constants and Lang–Weil on the corresponding finite-field twists. A subgroup meeting every conjugacy class is the whole group by the derangement argument. Choose q by additive strong approximation off p with all these conditions.

At S all roots are close to 0 and still yield local points by the smooth implicit function theorem (one can use Hensel data at the original point, uniformly over extensions). Outside \(S\cup\{p\}\) the roots are integral by monicity, and none can reduce to a zero of M since \(M(0)\) is a unit. This proves the assertion. In particular the nonflex movement in §5 keeps its local Kummer property at a Hilbert-general closed parameter of arbitrarily large degree prime to three. One can keep its residue field disjoint from a prescribed finite extension. No assertion of global solubility follows from this local argument.

## 11. An exceptional split case, including the Hesse surfaces

Still assume ab nonzero. If \(\gamma\) has a rational root, X already has a point. Otherwise \(\gamma\) is irreducible, so any common zero with \(\delta\) forces proportionality or \(\delta=0\). Diagonalize \(\gamma\) after at most a quadratic extension by its two Hessian roots, and take \(\ell=w\). Translations of x,y by multiples of w yield
\[
 G=A x^3+B y^3+6dxyw+3(e x+f y)w^2+g_0 w^3.
\]
At \(v=(r,s,0)\) one computes
\[
 \delta(v)=ABrs(e r+f s)-d^2(A r^3+B s^3).
\]
Thus the common-root case forces \(e=f=0\). Here assume \(d\ne0\). The case \(d=0\) is a sum of two binary cubics in disjoint variables and becomes diagonal over a further extension of degree at most two.

For the chosen component of the flex correspondence take
\[
       v=(1,t,0),\quad x_0=(-2dt/A,0,1),\qquad
       c(t)=8d^3t^3/A^2-g_0 .
\]
The marked plane is \(y=t x+2dt^2w/A\) and the section is
\[
    (A+Bt^3)s^3+\psi_{c(t)}(w,Z)=0,\quad x=s-2dtw/A.
\]
The total incidence surface I is geometrically irreducible and its projection to X is finite flat of degree two, by the displayed quadratic equation and its homogenization including infinity. Indeed \(x=y=w=0\) is impossible on X. At infinity the fibre is the smooth \(A x^3+B y^3+a Z^3=0\). The only reducible fibres are at \(A+Bt^3=0\). There the parameter
\[
                       c_*=-g_0-8d^3/(A B)
\]
gives \(C_{c_*}\) a triangle of lines, so the binary \(\psi_{c_*}\) is separable by smoothness of X. Similarly \(\psi_{-g_0}\) is separable because \(C_{-g_0}\) is nodal. This also verifies directly that the incidence surface is smooth. At the common point of the three lines the derivative in t is nonzero because \(A+Bt^3\) has a simple root, and at every other singular fibre the cusp has \(s=0,w=1\) and \(c'(t)\ne0\).

Here replace mere local solubility of X by the Brauer–Manin premise. This property persists upon finite extension of the constants, since evaluation of a class upstairs on the old adelic points sums to evaluation of its corestriction downstairs. We may pass to a further quadratic extension without real places, disjoint from any prescribed finite extension. If needed this avoids introducing the cube roots of unity.

A mark with an everywhere locally soluble companion plane section exists over a further extension of degree prime to three, satisfying any Hilbert restrictions. Indeed apply [Harpaz–Wittenberg, Theorems 5.1 and 6.2](https://www.math.univ-paris13.fr/~harpaz/fibration_method.pdf#page=14) to \(I\to\mathbf P_t^1\), using zero horizontal Brauer subgroup. Here are the checks. Every fibre has a component of multiplicity one. The vertical Brauer group modulo constants is finite: residues at bad parameters are killed by the finite extensions of constants of the multiplicity-one components, and the unramified group of the parameter line is constant. Take a Brauer–Manin family on X and pull back to local degree-two cycles via I over the étale open. The pairing of any class on I with this family is the pairing of its corestriction with the original family. The corestriction on function fields extends to X by compatibility with residues and purity. It suffices to preserve the finitely many vertical evaluations. Thus for any sufficiently large \(n=2m\) prime to three take m nearby local points of X at the finitely many protected places, avoiding branch points and exceptional parameters, with disjoint reduced projected supports. Outside these places all the evaluations vanish after spreading out. One can at almost all places choose integral supports with the same open conditions modulo the place by Lang–Weil, and enlarge the protected finite set for the fixed m. Since the base is a projective line the projected cycles have the required common class n. There are no real places. The theorem gives a closed point in the chosen Hilbert subset of degree n and an effective family above it whose projection is that point over every completion. Thus its fibre is everywhere locally soluble.

The root group of \(\psi_{c(t)}\) is geometrically \(S_3\). Indeed \(a Z^3+bZ+g_0=8d^3t^3/A^2\) is a smooth plane cubic, hence gives an irreducible degree-three cover of the t-line, and the discriminant has six simple zeros. Thus the mark can have full binary group disjoint from the old data. The nonflex movement of §5, using §10 instead of §6, applies. For §5 the hypotheses needed are just the open conditions at the chosen mark, and here \(\delta(v)\ne0\) for general v.

## 12. The small cyclic cover in the Hesse case

In §11 denote the variable of the rational component by t and the companion scalar by \(\xi\). The cover \(U_g\to\mathbf P^1_c\) of projective root identifications \(g\to\psi_c\) has degree six, two transposition branch values at \(\Delta=0\), and one order-three branch value at infinity. Over the algebraic closure this follows by solving \(az^3+bz=c\) and taking the Galois closure. It has genus zero by Riemann–Hurwitz and the identity identification at the mark is rational. Thus \(U_g\) is a rational line over the marking field. Write \(c=f(u)\), and \(\psi_{f(u)}(M Y)=d(u)g(Y)\) as in §7.

The two curves of the simultaneous descent admit equations
\[
 \mathscr D_g:\quad t^3=\frac{A^2}{8d^3}(f(u)+g_0),\qquad
 \mathscr C_\xi:\quad z^3=\frac{B A^2}{8d^3}
                              \frac{f(u)-c_*}{\xi d(u)}
 \quad\text{above }\mathscr D_g .
\]
Here d without argument is the constant from G. The first cubic character branches at six distinct u above \(-g_0\), the second at twelve distinct u above \(c_*\) and above the two \(\Delta\)-values. All these letters are disjoint. For verification, over algebraically closed constants choose \(\alpha=u^3,\ \beta=C/u^3,\ C=-b/(3a)\) by the diagonalization in §7. Then \(f(u)=b(u^3+C/u^3)/3\), and \(d(u)\) agrees with \(-a\beta/(\alpha-\beta)=-a C/(u^6-C)\) modulo cubes. This follows by scaling the first diagonal coefficient to match the first constant coefficient, the ratio already being a cube over the ordering curve.

In particular \(\mathscr D_g\) has genus four. The degree-nine cover \(\mathscr C_\xi\) of the u-line has geometric group \(C_3^2\), genus 46, and an intermediate double character structure. Its four cubic subcovers have genera \(4,10,16,16\), since the two mixed characters have 18 branch letters each. The Jacobian is isogenous to the product of these four Jacobians, by decomposing rational cohomology into the four nontrivial rational character spaces. This decomposition need not be integral at three.

There is a further useful geometric decomposition. Put \(h=u^3\), \(\Phi_a(h)=h^2-3ah/b+C\) with subscript a here denoting a c-value. Up to cubes and constant scalars the three characters of \(\mathscr C_\xi\) over the h-line are
\[
            h,\qquad \Phi_{-g_0}(h),\qquad
                  \Phi_{c_*}(h)(h^2-C).
\]
They are independent by their separate zero sets. This is a \(C_3^3\) cover branched over eight points, namely 0, infinity and the six nonzero roots. Character \((i,j,k)\) has
\[
         r=[i\ne0]+2[j\ne0]+4[k\ne0]+[i-j+k\ne0]
\]
branch points and the corresponding cyclic quotient has genus \(r-2\le6\). Descent of the geometric splitting and the 3-primary defect of its isogeny matter. The degree of the cyclic projections alone does not transfer a degree-one divisor back from the quotients.

## 13. Cyclic surfaces

Now take \(b=0\), so \(X:G(x)+aZ^3=0\), where the plane cubic \(C_0:G=0\) is smooth. The Hessian is reduced: over the algebraic closure use [Hesse form](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/hesse09.pdf#page=4), whose Hessian is a linear combination of the sum of three pure cubes and their three-variable product monomial, either smooth or a triangle. The linear form \(\ell\) is free. A general \(\ell\) gives squarefree \(\gamma\delta\) by transversality and avoidance of the nine flexes. The construction of §§1–2 still gives \(\Gamma\) of genus two and the degree-nine flex parameter c. Instead of eighteen simple discriminant letters there are nine positions \(c=0\) where the section is three concurrent lines. The total surface of sections over \(\Gamma\) is smooth away from the positions with \(\gamma=0\). At the nine positions over zero the function c vanishes simply. All other singular fibres occur over \(\gamma=0\). At the latter, in the regular basis \((v,w)\) the singular point is \(s=1,y=Z=0\) and the total equation has leading coefficient \(\gamma\) of order two. Indeed the quadratic part in a uniformizer and y has determinant \(3h_0^2/4\ne0\), where \(h_0\) is the leading coefficient of h from §2. These are ordinary \(A_2\) surface singularities. The fibre remains generically reduced, so a component of multiplicity one persists.

Take a smooth projective resolution over the full base. We can again choose a Hilbert-general marked section locally soluble everywhere over a prime-to-three extension under the Brauer–Manin premise. Use the same argument as §11, now with the degree-four incidence map to X. Its function-field corestriction preserves unramified classes, and one can restrict the point choices to the finite étale locus. The important extra check for the positive-genus base is that the degree-four projections on \(\Gamma\) of the inverse images of points of X all belong to the same complete linear system: they are the incidence hyperplanes \(x\in L\) in the map of \(\Gamma\) to the dual x-plane. Thus with m copies the projected class is m times that fixed degree-four class. Take m prime to three and large, again eliminating the real places by a quadratic extension if necessary. The vertical Brauer group modulo the pullback of \(\operatorname{Br}(\Gamma)\) is finite by the residue argument as in §11, and the pullback group pairs trivially by the common global divisor class. All the required orthogonalities survive the local approximations. Theorems 5.1 and 6.2 of Harpaz–Wittenberg now apply.

Write \((\gamma_0,c_0')\) for the values at the mark, using \(c_0'\ne0\). The following ordering matters:
\[
 \mathscr D:\quad q^3=\gamma/\gamma_0,\qquad
 \mathscr C_\xi:\quad r^3=c/(\xi c_0'),\qquad
 \mathscr E_\xi:\quad \gamma_0 S^3+a Z^3-\xi c_0' Y^3=0.
\]
In suitable frames \(s=S/q,\ y=Y/r\) gives the map to X. Both covers have the marked point at \(\xi=1\). The first cover branches at the three \(P_i\), giving genus seven. The second branches at the 27 positions above the nine zeros of c, giving genus 46. Indeed c has pole order three after pullback at all its poles. The letters are exactly the lines on \(X':G(x)-\gamma_0 Z^3=0\) with the chosen frame sign, by the preceding flex construction. This auxiliary surface has a visible point at the marked v. The companion and the 27-letter permutation structure still remember the given X through the relative cube class \(-\gamma_0/a\).

Reversing the order and taking \(r^3=c/c_0'\) first makes the remaining \(\gamma\)-cover étale. Outside a fixed finite set where the étale cover has good models, any twist ramified in its cubic character has local index divisible by three, since the evaluation of the unramified covering class on every local point is unramified also after extension. Thus that ordering allows only finitely many locally admissible scalar twists. In the displayed ordering there are branch letters instead. This removes this particular local obstruction but does not by itself establish simultaneous global solubility.

## 14. Full affine monodromy of the moving threefold kernel

Under the hypotheses of §1 or §9, assume \(\gamma\) and \(\delta\) are disjoint and \(\delta\) has no triple root or rank-one point. This includes every case of §9. For the moment work over algebraically closed constants. The monodromy of the nine flexes of \(C_c\) is the full \(\mathbf F_3^2\rtimes\mathrm{SL}_2(\mathbf F_3)\).

The smooth plane members have nine flexes, a torsor under \(E[3]\), and the determinant on \(E[3]\) is trivial geometrically. The action is transitive by irreducibility of \(\Gamma\). Every singular finite member is integral by §9, either a node or an ordinary cusp, the latter possible at most once by the repeated-root calculation there. At least one node occurs: the gradient equations of \(G|_{\ell=1}\) have total length four by Bézout and separability of the restriction at infinity, and a cusp uses just two. The degeneration at a node is transverse, hence a transvection on \(E[3]\) and also has a fixed flex locally. Indeed the smooth locus of the nodal fibre is a torsor under the multiplicative group, where the flex equation has three distinct solutions. These lift by Hensel since multiplication by three is étale there. Equivalently use a local smooth section to identify the cubic with its generalized Jacobian near that fibre. At a cusp the linear action has eigenvalues reducing to \(-1\) modulo three, by type II monodromy.

If the linear action preserved a line, every nodal transvection would have this axis. Its affine lift having a fixed point, it acts trivially on the three cosets of the axis. At most one finite branch inertia would then act nontrivially on the cosets, by an affine permutation with linear part \(-1\), which has order two. These finite inertia loops generate the geometric group, contradicting transitivity. Thus the conjugates of a transvection include two with distinct axes, which generate \(\mathrm{SL}_2(\mathbf F_3)\) by elementary matrices. The translation kernel of the affine action is therefore either full or zero. Zero is impossible by transitivity since 9 does not divide 24.

The binary group \(S_3\) over the c-line is independent of this affine group. Their finite branch sets are disjoint by §2 and a nontrivial geometric cover of the projective line cannot branch only over infinity. The resulting product action on the kernel is explicit. Choose a flex O and order the roots \(i,j,k\). A lift of a generator of the top quotient in §4 of fano-binary-pencil.md is
\[
           d_O=\alpha(Q_i(O))-\alpha(Q_j(O)).
\]
This lies in K by the flex property, and is \(\sigma\)-fixed. Cyclically permuting the three indices preserves \(d_O\) because these three lines lie in the image of the three collinear flexes of the corresponding elliptic cone as in §4; a transposition negates it. Changing O by \(T\in E[3]\) changes the lift by \(i_i(T)-i_j(T)\), the identification of the bottom \(E[3]\varepsilon\). Thus \(K[\lambda]\) is the linearization of the flex affine plane by adjoining a last coordinate one and tensoring by the binary sign. In particular it has full geometric affine action with independent sign, regardless of the line group of the original X.

The same full monodromy persists upon pullback by §5 for general v. It suffices to check the degree-six map \(U\to\mathbf P^1_c\) is unramified above all finite branch values. This was checked for the binary values in §5. For the finitely many singular ternary values \(c_*\), the binary form \(\psi_{c_*}\) is separable. Avoid all v tangent at smooth flexes of those singular cubics or in the tangent cone of a singular point, so r is nonzero above these values. At t zero in the projective conic coordinates of §5 an inverse image of a fixed \(c_*\) would give an isomorphism from the binary triple \(B_{c_*}\) to the roots of \(\gamma\), sending the point at infinity of the binary parameter to v. Hence this too is avoided for general v.

The relevant lines meet \(C_{c_*}\) in three distinct affine smooth points, with affine coordinates \(s_i\). The condition is that the triple be affinely isomorphic to the binary root triple. Locally order the points; the mean fixes the origin w in §5, and a difference of two roots fixes the scale r. The remaining condition is one affine shape equation on the space of lines. To see that its zero locus is generically reduced, write a line as \(w+s v\), and vary w or v in a transverse direction u in H. The two root velocity vectors are \((a_i)\) and \((s_i a_i)\), where
\[
         a_i=-D_u G_{c_*}(w+s_i v)/D_v G_{c_*}(w+s_i v).
\]
If shape were stationary for both variations these vectors would belong to the span of 1 and \((s_i)\); distinctness then forces all \(a_i\) equal. In that case the polar for \(u+a_i v\) vanishes at all three points and hence on the entire line. Only finitely many lines do this, since there are finitely many singular polars with direction in H and each nonzero polar contains at most two lines. Therefore the shape curve is generically reduced. Its generically finite projection to the direction line is generically étale in characteristic zero. Equivalently, with v general, the inverse images in U of each \(c_*\) are reduced. The use of ordered roots here avoids any loss at a triple with an extra symmetry, such as the one at \(c_*=0\).

Consequently the Galois closure of the conic parameter map is disjoint geometrically from the original flex and binary splitting fields by the branch-locus argument. Hilbert specialization in §6 or §10 may preserve their full geometric groups, disjoint also from any fixed constant fields after separating cyclotomic signs. This supplies a large finite image for the local Kummer reduction. It does not yet put the class in the global Kummer image.
