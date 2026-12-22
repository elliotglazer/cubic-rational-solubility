# Short lines and quadratic residual points on smooth cubic surfaces

Research note, 21 December 2026. Results in §§1–4 are elementary or use standard surface geometry. Section 5 examines the announced effective Vojta inequality. None of these results gives a general least-point algorithm.

## 1. An effective reduction of height at the cost of a quadratic extension

Let \(X=(F=0)\subset\mathbf P^3_{\mathbf Q}\) be smooth, with \(F\) a primitive integral cubic of coefficient sup norm \(A\). For a rational point use the Euclidean length \(H\) of a primitive integral vector. For a rational linear space use the corresponding Plücker height, equivalently the covolume of the saturated lattice. For an algebraic point use the absolute multiplicative projective height, Euclidean at infinity. Write \(h=\log H\). Implied constants in this section are absolute and effective.

**Proposition.** Let \(P\) be a least rational point of \(X\), of height \(M\). Either \(M\ll A\), or there is a rational line \(L\) through \(P\) of height \(B\ll M^{2/3}\) meeting \(X\) in \(P\) and a conjugate pair \(Q,\bar Q\) over a quadratic field \(K\), with
\[
 H(Q)^2\ll AB^3/M\ll AM,\qquad
 |\operatorname{Disc}K|\ll A^2B^4/M^2\ll A^2M^{2/3}.
\]
More precisely, any line through \(P\) with \(B\le c M A^{-1/3}\) for a sufficiently small absolute \(c>0\) has nonsplit quadratic residual scheme. The first alternative of the proposition is allowed when there is no line that short.

**Proof.** Orthogonal projection of \(\mathbf Z^4\) modulo the primitive vector \(P\) gives a rank-three lattice of covolume \(1/M\). Minkowski gives a primitive projected vector of length \(\ll M^{-1/3}\). Its lift together with \(P\) spans a saturated rational line of height \(\ll M^{2/3}\).

Now take an arbitrary rational line \(L\) through \(P\). A reduced lattice basis \(u,v\) has lengths \(U,V\), say \(U\le V\), with \(UV\asymp B\) and sine of the angle bounded below. If \(L\subset X\), then \(M\le U\ll\sqrt B\) by minimality. Otherwise write \(P=au+bv\) with \((a,b)=1\). Gauss's lemma gives
\[
 F(su+tv)=(bs-at)\,(q_{20}s^2+q_{11}st+q_{02}t^2)
\]
with integral quadratic coefficients. Replace \(s,t\) by \(s/U,t/V\). The left side has coefficient norm \(\ll A\), and the first factor has norm \(\asymp M/(UV)\). In fixed degree the norm of a product is comparable to the product of the coefficient norms, by compactness on the two unit spheres and absence of zero divisors. Consequently
\[
 |q_{20}|\ll AU^3 V/M,\qquad
 |q_{11}|\ll AU^2 V^2/M,\qquad
 |q_{02}|\ll AUV^3/M .
\]
The discriminant bound follows, since for a nonsquare integral discriminant the field discriminant is at most four times its absolute value.

For either geometric factorization of the residual quadratic, its two roots \(Q_1,Q_2\) viewed in \(L\) satisfy
\[
 H(Q_1)H(Q_2)\ll A(UV)^3/M .
\]
Indeed, a factor \(\alpha s+\beta t\) gives the point \(\beta u-\alpha v\), whose Euclidean norm at any archimedean embedding is comparable to \(UV\max(|\alpha|/U,|\beta|/V)\). At finite places, the lattice basis extends to an integral unimodular basis of \(\mathbf Z^4\), and the point norm is the Gauss norm of the factor. The product of those finite norms is the Gauss norm of the integral quadratic, at most one, by multiplicativity. Using the archimedean estimate above and the product formula gives the claim, also when the two roots coincide. In the split case the left side is at least \(M^2\). This excludes split residuals for \(B\le c MA^{-1/3}\) if \(c\) is small. The contained-line case is excluded in that range by the earlier \(M\ll\sqrt B\) after shrinking \(c\). Substituting the Minkowski bound proves the proposition.

The secant of \(Q,\bar Q\) returns exactly \(P\). A second independent descent is needed to turn this reduction into a rational height bound.

## 2. Height facts used to test the proposed descent

If distinct rational lines \(L,L'\) meet at \(P\) and span the plane \(\Pi\), then
\[
 H(P)H(\Pi)\le H(L)H(L').
\]
Extend \(P\) to a primitive lattice basis on each line. Project the two extra basis vectors perpendicular to \(P\). Their area is at most the product of their lengths. The resulting rank-three lattice has covolume at least that of the saturated plane lattice.

If an integral homogeneous polynomial tuple of degree \(d\) in two variables has no geometric common zero on \(\mathbf P^1\), its height at a primitive pair of parameter height \(T\) is \(\asymp T^d\). The archimedean bounds follow by compactness and the gcd of the values is bounded by the homogeneous Nullstellensatz applied to powers of each variable. The constants depend on the tuple.

For a line family over \(\mathbf P^1\), suppose two integral rows of the same degree \(e\) annihilate the line and their wedge never vanishes. Their specializations span a sublattice of bounded index in the lattice of integral plane equations through the line, by the gcd bound on the wedge. Both row lengths are \(O(T^e)\), while their wedge has size \(\gg T^{2e}\). Hence every plane through the line has height \(\gg T^e\), by the smaller singular value bound.

## 3. A checked example with no second rational point on lines of height below the three-quarter power

On the soluble smooth surface
\[
 X\colon x^3+y^3+z^3=3w^3
\]
there are, for every \(\epsilon>0\), Zariski-dense rational points \(P\) of arbitrarily large height \(M\) for which no rational line through \(P\) of height \(<M^{3/4-\epsilon}\) contains a second rational point of \(X\). The point \(P\) in this assertion is allowed to be far from least. This distinction is essential.

Let \(\zeta^2+\zeta+1=0\). Fix an integer \(s\equiv1\bmod 7\), and for variable \(t\) put
\[
 u=t+s\zeta,\quad f=-u(u+1),\quad l=2(u^2+u+1),\quad
 A_0=(\zeta(f-lu),\,f-l,\,f+l(u+1),\,f),\quad B_0=\overline{A_0}.
\]
These points lie on \(X\). For example \(A_0\) is the tangent construction from \((\zeta,1,1,1)\) in direction \((\zeta u,1,-u-1,0)\). Let \(T\) be the symmetric trilinear polarization of \(F\), so \(T(v,v,v)=F(v)\). Define
\[
 g=T(A_0,A_0,B_0),\quad j=T(A_0,B_0,B_0),\quad
 P(t)=j A_0-g B_0 .
\]
Conjugation negates the last vector, so its projective class is rational. The formula follows from \(F(aA_0+bB_0)=3ab(ag+bj)\).

Here are small checks over \(\mathbf F_7\) to certify the needed generic conditions. Use \(\zeta=2\), \(\bar\zeta=4\), \(s=1\), and list coefficients in increasing powers of \(t\). Then
\[
 \begin{aligned}
 A_0&=([2,6,5,3],[1,6,4],[1,4,1,2],[1,2,6]),\\
 B_0&=([4,5,4,6],[1,1,4],[1,4,6,2],[1,5,6]),\\
 g&=[1,2,0,4,1,3,4,3,3,6],\\
 j&=[3,6,2,1,5,6,4,2,5,4].
 \end{aligned}
\]
The determinant of the matrix with rows \(t^i g\) then \(t^i j\), \(0\le i<9\) in each group, is \(3\bmod 7\). Thus \(g,j\), homogenized in degree nine, have no common zero. If \(A_0,B_0\) became dependent then both polarizations would vanish, which excludes dependence everywhere, including at infinity. The tuple \(P(t)\) homogenized in degree twelve has no base point. Section 2 gives
\[
 H(P(t))\asymp_s |t|^{12},\qquad H(L_t)\asymp_s |t|^6,\qquad
 L_t=\langle A_0,B_0\rangle .
\]
Here and below, divide anti-invariant vectors by \(\zeta-\bar\zeta\) before measuring rational height. The line \(L_t\) has only the one rational point \(P(t)\) on \(X\), since its other two intersections are distinct conjugates.

For a plane through \(L_t\), the \(12\times12\) map
\[
 (l_i)_{1\le i\le4}\longmapsto
 \bigl(\textstyle\sum_i l_i A_{0,i},\ \sum_i l_i B_{0,i}\bigr)
\]
from degree-at-most-two polynomial rows to two degree-at-most-five polynomials has determinant \(1\bmod7\). The columns are grouped by \(i\) and powers \(0,1,2\), the outputs by \(A_0,B_0\) and powers \(0,\ldots,5\). This certifies an isomorphism over the quadratic field. The leading coefficients of \(A_0,B_0\) have common annihilator spanned by \(e_2,e_4\). Starting with \(e_2t^3,e_4t^3\), solve uniquely for corrections of degree at most two making each row annihilate \(A_0,B_0\). The solutions are rational by conjugation and uniqueness. Their wedge is a nonzero constant times the dual Plücker tuple of \(L_t\), since both have degree six, the latter is basepoint free and the leading rows are independent. Every rational plane through \(L_t\) therefore has height \(\gg_s |t|^3\).

Any other rational line through \(P(t)\) consequently has height
\[
 \gg_s |t|^{12+3-6}=|t|^9\asymp_s H(P(t))^{3/4}.
\]
For density, vary \(s\) as well. At \(s=1,t=0\bmod7\), the unreduced vectors \(P,\partial_sP,\partial_tP\) in the displayed formula are respectively
\[
 (2,2,2,2),\quad(2,0,4,2),\quad(3,0,5,5)
\]
and have rank three. The two-parameter rational map to \(X\) is dominant in characteristic zero. Infinitely many allowed \(s\), with all sufficiently large positive integers \(t\) for each \(s\), are Zariski dense in the parameter plane. This proves the assertion.

The same construction works on every soluble member of a nonempty geometric Zariski-open subset of the smooth cubic parameter space. Take conjugate centres over \(\mathbf Q(\zeta)\) with independently variable tangent frames after extending scalars. The tangent formula in a direction \(V\) at centre \(C\) is \(F(V)C-3T(C,V,V)V\). The coprimality and rank tests above are open conditions on the framed centres. For general frames the common leading annihilator is a rational plane of rows, for which one uses any rational basis in the correction calculation. The family of pairs of framed centres is smooth over the smooth cubic parameter space, so the image of this nonempty open is open. For each soluble surface in that image, rational choices are dense in the restriction of scalars of the framed-centre variety. This follows from [Segre's unirationality theorem, as recalled by Kollár](https://arxiv.org/abs/math/0005146), adjoining frames over an open, and restriction of scalars of a dominant parametrization. The Jacobian test ensures that varying the two parameters still gives a dominant map. This extension uses no claim about the Galois action on the 27 lines of the displayed diagonal example.

## 4. Sharpness of the quadratic discriminant bound

In §3 the residual field was fixed. The opposite behaviour is possible. For every integer \(g\ge2\), on a split smooth cubic surface one can obtain Zariski-dense examples with a parameter of height \(T\) tending to infinity for which
\[
 \begin{aligned}
 M=H(P)&\asymp T^{3g+7},&
 B=H(L)&\asymp T^{2g+4},\\
 |\operatorname{Disc}K|&\asymp T^{2g+2}\asymp B^4/M^2,&
 H(L')&\gg T^{2g+5}\quad (L'\ne L,\ P\in L').
 \end{aligned}
\]
The constants may depend on a fixed curve in the construction. The exponent \((2g+2)/(3g+7)\) for the discriminant tends to \(2/3\). The other line exponent is \(2/3+1/(9g+21)\). Thus for each such family and large \(T\), no other line of Minkowski size through \(P\) can improve the discriminant. The examples test an attempted descent for general points, and do not show that least points are unbounded.

### The family

Blow up six rational points \(p_1,\ldots,p_6\) of the plane in general position, obtaining the anticanonically embedded split cubic \(X\). Write \(\ell\) for the plane line class, \(E_i\) for the exceptional curves, \(H=3\ell-\sum_i E_i\). Choose a rational point \(O\) of the plane off all joining lines and all conics through five of the centres. Avoid also the tangents at \(p_1\) to each such conic through \(p_1\). On \(S=\operatorname{Bl}_O X\) write \(E_O\) for the new exceptional curve. Projection from \(O\) gives \(\pi:S\to\mathbf P^1\). Use the same symbols for classes pulled back to \(S\).

Take coordinates \(O=(0,0,1),\ p_1=(1,0,0)\), and choose \(z\) generally subject to these conditions. In the equation of each of the six conics through five centres the coefficient of \(z\) (a linear form in \(x,y\)) is to be nonzero as a polynomial. Indeed the coefficient of \(z^2\) is nonzero because \(O\) avoids the conics, and replacing \(z\) by \(z+\lambda y\) avoids each of the finitely many offending choices.

Let \(D\) be the strict transform of the plane curve
\[
 G=a_g(x,y)z^2+c_{g+2}(x,y)=0.
\]
Choose \(a_g,c_{g+2}\) products of distinct rational linear forms of the indicated degrees, no common factor, \(y\mid c_{g+2}\), \(x\nmid a_gc_{g+2}\). Make general choices within these conditions, avoiding \(p_i\) for \(i>1\). Split binary forms are Zariski dense in the coefficient spaces in question, as seen by parametrizing the roots. The polynomial \(-ac\) has \(2g+2\) simple roots on the parameter line. On blowing up \(O\) the equation on each ruling is the binary quadratic \(a z^2+c w^2\) in fibre coordinates. Thus \(D\) is smooth of genus \(g\), double over the base. The point \(p_1\) is a smooth ramification point, and blowing it up in the surface does not change the curve. We have
\[
 D\sim(g+2)\ell-g E_O-E_1,\qquad H\cdot D=3g+5.
\]

Each length-two fibre \(D_t\) spans a line \(L_t\) in the anticanonical space. For ordinary ruling lines this follows since the plane line is embedded as a twisted cubic. At a ruling through one of the centres the strict line is a conic. The only extra case is \(p_1\), where the strict transform of the ramified fibre on \(D\) is supported at the intersection with \(E_1\). Its tangent direction is transverse to \(E_1\). At the blown-up point \(O\), the curve \(D\) meets \(E_O\) transversely at the simple roots of \(a\), so these tangent directions also survive contraction to \(X\). These assertions can be checked in a local equation \(s=\text{unit}\cdot v^2\) for a simple ramification point.

No \(L_t\) need be contained in \(X\). Here is the verification including the exceptional fibres. Each \(E_i\) meets \(D\) in at most one point counted with multiplicity. A strict transform of a joining line maps with degree one under \(\pi\), and cannot contain a length-two fibre. For a conic through five centres the restriction of \(\pi\) has degree two. For a general ruling to have its full pair on that conic, the two binary quadratics must be proportional. This requires the conic's coefficient of \(z\) to vanish at the parameter, leaving at most one fibre per conic. Away from the fibre of \(p_1\), the ratio \(c/a\) can avoid any finite list of prescribed values there. The finitely many fibres through \(p_i\) for \(i>1\) can be dealt with by avoiding the finitely many intersection points of their strict lines with any of the 27 lines, since \(D\) misses the corresponding \(E_i\). At \(p_1\), the choice of \(O\) makes the point on \(E_1\) disjoint from the other lines, and transversality excludes \(E_1\) itself. These cover the 27 lines and require only nonempty open conditions.

### Computing the degrees and the lower bound for all other lines

Let \(\mathcal F=(\pi|_D)_*\mathcal O_D(H)\). This has rank two and degree \(2g+4\) by Riemann–Roch on \(D\) and on \(\mathbf P^1\). The four anticanonical sections generate it because they separate each length-two fibre as just verified. Hence \(t\mapsto L_t\) has Plücker degree \(2g+4\). In the lines convention let \(J\) be the tautological hyperplane class on the ruled surface \(\mathbf P(\mathcal F^\vee)\), which maps fibrewise to the lines \(L_t\). The projective bundle formula gives \(J^2=\deg\mathcal F=2g+4\). The natural relative map embeds \(D\) on this ruled surface by the fibrewise length-two separation, and \(J\cdot D=3g+5\). Pulling back the cubic gives \(D\) plus a section, since no full fibre is contained in the cubic. The residual point map \(p(t)\) therefore has degree
\[
 J\cdot(3J-D)=3(2g+4)-(3g+5)=3g+7 .
\]

The kernel \(\mathcal K\) of \(\mathcal O^4\to\mathcal F\) is \(\mathcal O(-g-2)^2\). Indeed a syzygy of degree \(g+1\) gives
\[
 \sum_{i=0}^3 u_i(x,y)F_i(x,y,z)=G(x,y,z)\,R_2(x,y,z),
\]
where \(F_i\) are a basis of the cubics through the six centres and the \(u_i\) are homogeneous of degree \(g+1\). The identity follows by restriction to the irreducible plane curve. Since the order of \(G\) at \(O\) is \(g\), the quadric \(R_2\) vanishes at \(O\). It must also vanish at \(p_2,\ldots,p_6\). There is no such nonzero conic. If the left side is identically zero, restricting to a generic pencil line forces all \(u_i\) to vanish there as coefficients. Indeed the restrictions of \(F_i\) to that line are independent, because otherwise a conic would contain all six centres. Thus \(H^0(\mathcal K(g+1))=0\). Splitting on \(\mathbf P^1\) and the degree \(-2g-4\) give the assertion.

Apply §2 to the two plane rows. Every plane through \(L_t\) has height \(\gg T^{g+2}\). Every other line \(L'\) through \(p(t)\) consequently has height
\[
 H(L')\gg T^{3g+7+g+2-(2g+4)}=T^{2g+5}.
\]

### Arithmetic of the residual field

Use integral \(t=y/x\to+\infty\). The residual pair is defined over \(\mathbf Q(\sqrt{f(t)})\), where
\[
 f(t)=-a_g(1,t)c_{g+2}(1,t).
\]
Clear denominators by a square so \(f\) is an integral constant times \(2g+2\) pairwise nonproportional integral linear polynomials of nonzero slope. There are arbitrarily large \(t\) for which the square part of \(f(t)\) is bounded. To see this, place in a fixed finite set the primes dividing the constant, leading coefficients or pairwise resultants, and all primes up to \(2g+2\). Prescribe a progression fixing valuations at those primes, by taking a sufficiently deep congruence to any integer at which \(f\ne0\). Outside the set at most \(2g+2\) classes modulo \(p^2\) are excluded by the squarefree condition. Sieving through a fixed bound \(R\) leaves positive density bounded below independently of \(R\) by convergence of the product. For \(t\le T\), if \(p>R\) has \(p^2\mid f(t)\), it must divide a single nonzero linear factor to order at least two, so \(p\ll\sqrt{T}\). Summing the residue-class bounds gives \(O(T/R+\sqrt T)\), discarding any finitely many roots. Taking \(R\) large proves the assertion. For these \(t\),
\[
 |\operatorname{Disc}\mathbf Q(\sqrt{f(t)})|\asymp T^{2g+2}.
\]
In particular the residual pair consists of two distinct conjugates for large \(t\).

Finally one can avoid any fixed proper closed subset of \(X\). For an ordinary fixed ruling parameter away from \(p_1\), varying \(z\) by a multiple of \(y\) varies the midpoint of the two roots on that ruling. Varying the scalar in \(c/a\) varies their squared separation. This gives a dense set of pairs on a twisted cubic. Its chords sweep \(\mathbf P^3\), with a general point on a unique secant, and the tangent chords alone do not cover \(X\) (the tangent developable is a quartic). Equivalently the secant parameters are obtained by the usual two-term recurrence for a sequence of four consecutive homogeneous coordinates on the rational normal cubic, with tangent pairs corresponding to a repeated root. The rational residual points as the pair varies therefore dominate \(X\). Choose the coefficients so the corresponding residual map is not contained in the given closed subset. Only finitely many \(t\) then lie in it.

## 5. Moving targets, Vojta and the elliptic obstruction

The following observations use the inequality stated in [OpenAI, Theorem A of the Vojta preprint](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex). They concern its numerical application and do not require taking a position on independent validation of the announcement.

* On the incidence space \(I=\{(P,L):P\in X,\ P\in L\}\), write \(H\) for the point hyperplane class and \(B\) for the Plücker class. Then \(K_I=H-3B\). Indeed \(I=\mathbf P(\mathcal Q|_X)\) in the lines convention, with \(\mathcal Q\) the universal rank-three quotient on \(\mathbf P^3\), \(\det\mathcal Q=\mathcal O(1)\), and relative tautological class \(B-H\). For \(r\) lines through the same point the formula becomes \((2r-1)H-3\sum B_i\). At the simultaneous scale \(h(L_i)=2h(P)/3+O(1)\), this is \(-h(P)+O(1)\) for every fixed \(r\).
* For a member \(C\in|mH|\) through \(P\), set \(N=\dim|mH|=3m(m+1)/2\). The incidence in \(X\times\mathbf P^N\) has canonical class \((m-1)H-NH_C\) by adjunction. The single linear condition on the coefficients has height at most \(m h(P)+O_{X,m}(1)\). Siegel's lemma produces \(N h(C)\le m h(P)+O_{X,m}(1)\) in any fixed integral basis. At the upper endpoint there is again a deficit of \(h(P)\). A better auxiliary choice might change the calculation. Siegel's estimate alone does not.
* For an actual moving point on a fixed smooth projective curve \(p:C\to X\), blow up the graph in \(C\times X\), with exceptional divisor \(E\). The joining line to \(Q\) has Plücker class \(B=p^*H+H_Q-E\), because the minors generate the graph ideal. Thus \(K_{\mathrm{Bl}}=p^*H+K_C-B\). For rational \(t,Q\) off a proper exceptional locus, the empty-boundary inequality gives
  \[
  h(L(p(t),Q))\ge h_H(p(t))+h_{K_C}(t)-\epsilon h_{\mathcal A}(t,Q)-O(1)
  \]
  using the pullback of a big ample product height. For \(C=\mathbf P^1\) and degree \(d\) the leading lower bound is \((d-2)h(t)\). This is a repulsion inequality for general split secants. With the first parameter ranging over the entire surface, the same calculation on \(\operatorname{Bl}_\Delta(X^2)\) gives just \(K=-B\).
* On a single smooth plane cubic section through \(P\), every residual pair from a line in that plane represents the same class \(H|_C-P\) in \(\operatorname{Pic}^2 C\). Subtracting different such pairs gives zero. Counting these lines therefore cannot by itself produce independent points of the elliptic Jacobian.

An algorithm bounding the height of just one soluble plane section would suffice given a decision procedure for individual plane cubics. The short-line construction does not bound that height independently of the unknown least point. The explicit examples obstruct a uniform descent for arbitrary large points, even after omitting a proper closed subset. They do not disprove the existence of a computable bound for least points.

## 6. An arithmetic refinement of the Cartan-cubic construction

This section uses the notation and the triple-product lemma of [the accompanying index note](E6-index.md). The bounds below compare two heights for fixed data. No uniform bound on the height of the starting point is assumed.

**Proposition.** Work over \(\mathbf Q\), assume that the Galois-invariant geometric Picard lattice of \(X\) has rank one, and fix the starting universal torsor \(U_0\) of the index note. In particular the rank hypothesis holds for a transitive action on the 27 lines, since their classes span the rational Picard space. One can use finitely many constant twists, depending only on the fixed data, so that any rational \(P\) off the lines gives a rational three-dimensional vector space \(W_P\) of global sections on one of the twists. Every section in it has image in the affine cone over the minuscule orbit, hence has zero Cartan norm. In fixed rational bases one can arrange
\[
 H_{\rm Pl}(W_P)\asymp_X H(P),\qquad
 H(s_L)\asymp_X H(L)/H(P)^{1/3}
\]
where \(L\) ranges over rational lines through \(P\) and \([s_L]\) over the rays of \(W_P\) via a projective isomorphism. Here the subscript \(X\) also permits dependence on the initial torsor, splitting data, equations and chosen bases. In particular a Minkowski line from §1 gives a nonzero rank-one section of height \(O_X(H(P)^{1/3})\). The exact Plücker comparison explains a limitation of the reduction.

### Recovering products from a line

Let \(S\) be the diagonal torus in the weight coordinates, \(T\subset S\) the marked torus, \(R=S/T\), and \(\rho:S\to R\) the quotient. Fix equivariant coordinates \(x_i\) on \(U_0\) for the 27 sections cutting out \(D_i\). These are obtained by choosing bases over line fields and transporting them by Galois. Thus the coordinates on the open torsor form an \(S\)-valued map with quotient \(\phi\). Use the right action convention \(x_i(ut)=D_i(t)^{-1}x_i(u)\). Similarly write \(y(u)\) for the four anticanonical evaluations, of weight \(H\) in this convention. For a tritangent plane with equation \(\ell_\tau\), where \(\tau\) consists of three indices, we have
\[
 \prod_{i\in\tau}x_i(u)=c_\tau\ell_\tau(y(u))
\]
for a fixed nonzero scalar over the splitting field. This follows by comparing divisors of sections of the same line bundle.

Choose linear forms \(a_i,b_i\) cutting out \(D_i\) over its field of definition, equivariantly. For a line \(L=\langle p,v\rangle\) put
\[
 d_i(p,v)=a_i(p)b_i(v)-b_i(p)a_i(v).
\]
Changing the basis of \(L\) rescales all entries by the same scalar. For a general \(L\) meeting \(X\) at \(P,Q,R_1\), all entries are nonzero. There is a fixed \(b\in R(\mathbf Q)\) such that
\[
 \rho(d(p,v))=b\,\phi(P)\phi(Q)\phi(R_1).
\]
Here the tuple \(d\) is taken in diagonal coordinates. To verify the claim, the product of \(d_i\) over \(\tau\) is a nonzero constant depending on \(\tau\) times
\(F(\ell_\tau(p)v-\ell_\tau(v)p)\).
Indeed, on that plane \(F\) is the product of the three line equations up to a constant, and each \(d_i\) can be computed using \(\ell_\tau\) and an independent equation through \(D_i\). Factoring the binary cubic on \(L\) now shows that its displayed evaluation is a scalar independent of \(\tau\) times \(\ell_\tau(P)\ell_\tau(Q)\ell_\tau(R_1)\) for chosen representatives. Dividing by the tritangent products of the three lifted points yields a common scalar times fixed constants. The common-product calculation in the index note says exactly that a tuple whose tritangent products are all the same lies in \(T\). This proves constancy in \(R\). The constant descends to \(\mathbf Q\) by equivariance, since the product of the three intersection points is symmetric. The same identity holds when \(P\) is fixed off the lines and the direction is generic.

For \(c\in R(\mathbf Q)\), multiplying the \(x_i\) by the entries of a geometric lift of \(c\) gives coordinates \(x_{c,i}\) on a constant twist \(U_c\) with quotient \(c\phi\). Indeed if \(z\in S(\overline{\mathbf Q})\) lifts \(c\), twist the Galois action on \(U_0\) by right multiplication by \((z^{-1}\sigma z)^{-1}\). Then \(z x\) is equivariant for that action. As in the finite-twist argument of the index note, the fibre class at \(P\) runs through a finite set, by properness and spreading out. Since \(S\) is quasi-trivial, the connecting map from \(R(\mathbf Q)\) onto \(H^1(\mathbf Q,T)\) is surjective. Choose \(c\) from a fixed finite list so that \(U_c(P)\) is trivial, and take a rational lift \(u\) in that fibre. Choose anticanonical evaluations \(y\) on each such twist. They represent \(P\) in the same projective coordinates.

Let \(a\in R(\mathbf Q)\) be the constant in the index note with \(a\phi(Q)\phi(R_1)\phi(X^\times)\) in the image of the minuscule cone. On the output twist \(U_{ac/b}\) use the section whose coefficients in its weight-section bases are
\[
 m_i(u,v)=\frac{d_i(y(u),v)}{x_{c,i}(u)}.
\]
The coefficient tuple defines a rational section for rational \(v\), since its entries are permuted equivariantly. For general \(v\), its quotient in \(R\) is \((b/c)\phi(Q)\phi(R_1)\), so multiplying the output coordinates gives precisely the required triple-product translate. The preimage in \(S\) of the image of the all-nonzero part of the cone is that part itself by \(T\)-stability. Vanishing of the cone equations extends to all of the torsor by density, and to all \(v\) by polynomiality. This construction avoids extending any estimates to variable quadratic fields.

### Rank and control of denominators

The entries of the linear map \(m(u,-)\) are regular functions on \(U_c\), even above a line. Indeed \(a_i(y)/x_{c,i}\) and \(b_i(y)/x_{c,i}\) are evaluations of regular sections of the classes \(H-D_i\), since the numerators vanish on \(D_i\). They have scalar weight two, and \(y\) has scalar weight three, with the inverse right-action convention. The kernel is exactly the span of \(y(u)\), even over geometric points of the boundary. Otherwise a line through the base point would meet every \(D_i\) not containing that point. A line not contained in \(X\) meets at most nine of the 27 lines, since each of at most three intersection points lies on at most three lines by the tangent-plane section. A line contained in \(X\) meets ten of the other 26 lines, directly from the marked lattice. At most three lines are excluded by the base point. This proves the rank assertion everywhere.

For the height normalization, use compact subsets of \(U_c(\mathbf Q_v)\) giving lifts of all locally liftable points. Outside a fixed finite set take the integral model, which works by properness and triviality of torus torsors over the integers of a good local field by Lang's theorem and Hensel lifting. At the remaining places the locally liftable locus is compact. Indeed each fibre class is locally constant by applying smooth local sections on the corresponding twist. Thus the liftable locus is closed in the compact \(X(\mathbf Q_v)\), and finitely many local lift charts with compact closures suffice. For each \(P\) as above choose such a bounded adelic lift and compare it to any rational lift, obtaining an element of \(T(\mathbf A)\).

Here the quotient by \(T(\mathbf Q)\) and the positive archimedean scalar torus is compact. For a quick justification, pass to a finite Galois splitting field \(K\). The logarithms of the idele norms on characters give a Galois-invariant functional, which is proportional to the scalar cocharacter by the rank-one hypothesis. A positive archimedean scalar kills this functional. Apply [norm-one idele class compactness](https://math.stanford.edu/~conrad/676Page/handouts/compactidele.pdf) in each split coordinate. The resulting decomposition is \(\gamma b_0\) with \(\gamma\in T(K)\) and \(b_0\) in a compact subset. For each automorphism \(\sigma\), the discrepancy \(\gamma^{-1}\sigma\gamma\) lies in the intersection of the discrete \(T(K)\) with a fixed compact subset, hence has finitely many possibilities. Choosing one \(\gamma\) for each possible tuple of discrepancies leaves only multiplication by \(T(\mathbf Q)\). Intersecting the resulting compact subset with the invariant adeles gives the claimed compactness.

We can therefore choose the rational lift \(u\) bounded at all finite places in fixed compact sets, integral outside a fixed finite set, and with its archimedean coordinates obtained from a compact lift by a common scaling \(z>0\) in weight one. The anticanonical tuple \(y\) has no common zero. Its finite norms are one at good places and uniformly bounded above and below elsewhere. Its archimedean norm is comparable to \(z^3\), so \(z^3\asymp_X H(P)=M\).

In fixed rational coordinates the matrix \(m(u,-)\) has bounded denominators. At infinity its three nonzero singular values are comparable to \(z^2\) by the everywhere rank calculation and compactness. At good finite places its reduction still has rank three, by spreading out the rank statement, and its kernel is generated by the base vector modulo the prime. At the finitely many bad places its nonzero maximal minors have maximum absolute value bounded below on the compact lifts. Thus if \(p\) is primitive for \(P\) and \(v\) extends \(p\) to a saturated basis of \(L\), then \(m(u,v)\) has finite norms uniformly controlled above and below. In detail, \(p\wedge v\) is primitive at every prime. At a good prime this excludes reduction into the kernel. At a bad prime the triples of local lifts and integral \(p,v\) with \(p\) representing the base point and \(p\wedge v\) primitive form a compact set on which \(m(u,v)\) does not vanish.

Finally the real distance from \(v\) to the line \(\mathbf R p\) is \(H(L)/M\). The section height is consequently comparable to \(z^2 H(L)/M\), proving the formula. For a lattice basis \(p,v_1,v_2,v_3\) of \(\mathbf Z^4\), the projection of the last three vectors perpendicular to \(p\) has covolume \(1/M\). Its image has covolume comparable to \(z^6/M\) at infinity. The finite-place wedge norms of the images are uniformly controlled by the same rank argument and unimodularity. This gives \(H_{\rm Pl}(W_P)\asymp_X M\).

This is a comparison of heights for fixed data. A new step would be needed to bound a nonzero section independently of the unknown \(M\), or to turn a smaller section into a strictly smaller rational point. The existence of the plane of sections does not supply either step.

## 7. The inverse secant construction has sharp exponent six

Retain §6 and restrict to lines whose three intersection points \(P,Q,R_1\) are distinct and off the 27 lines. The projective section \([s_L]\), with its fixed output twist identified, determines \(P\) by an explicit reconstruction. One has
\[
                       H(P)\ll_X H(s_L)^6 .
\]
For this reconstruction the exponent cannot in general be reduced.

Indeed let \(m_i\) be the coefficients of the section in §6. Up to fixed nonzero constants for the given twist, the 45 tritangent products \(\prod_{i\in\tau} m_i\) form the projective tuple
\[
                 \big(\ell_\tau(Q)\ell_\tau(R_1)\big)_\tau .
\]
The constants are known from the products for \(x_c\) and \(d\). These are evaluations of the quadratic polynomial \(B(\lambda)=\lambda(Q)\lambda(R_1)\) on the dual space. The evaluation map on quadrics is injective. To see this, a quadric vanishing on all 45 planes would contain, for each geometric line \(D_i\), the whole dual pencil of planes through \(D_i\), since that pencil contains five tritangent planes. A smooth quadric cannot contain all these dual lines, since three of them are pairwise incident at each tritangent while the two rulings have bipartite incidence. A quadric cone cannot contain two skew lines, and a union of two planes cannot contain all the pencils since each dual plane corresponds to a point lying on at most three lines of \(X\). This exhausts the possibilities over the algebraic closure.

Linear interpolation gives \(H(B)\ll_X H(s_L)^3\). Factoring \(B\) recovers the unordered pair \(\{Q,R_1\}\) and \(H(Q)H(R_1)\asymp H(B)\) by fixed-degree archimedean norm comparison and the finite-place Gauss norm. The residual point on their line is rational and is recovered by the trilinear formula of §3. Its bidegree \((2,2)\) gives \(H(P)\ll_X H(Q)^2 H(R_1)^2\), as required.

For sharpness one can fix a soluble surface with transitive line action in the open family of §3. Such choices exist by [Hilbert irreducibility](https://www.math.univ-paris13.fr/~wittenberg/parkcity.pdf). In detail, the incidence base of smooth cubic forms with a marked point away from the lines is rational, being open in a projective bundle over \(\mathbf P^3\). The degree-27 cover marking also a line is irreducible. Before imposing the open conditions, over pairs consisting of a point and a line missing it, the conditions of vanishing on the line and at the point are independent linear conditions on cubics. This gives a projective bundle over an irreducible base. The cover over smooth cubics is finite étale, as each line has normal bundle \(\mathcal O_{\mathbf P^1}(-1)\) on the surface. Thus one may specialize in the stated open with the line fibre irreducible. Take general tangent centres and frames there as in §3, so that their tangent cubics avoid being contained in the 27 lines. A fixed choice of \(s\) with nonconstant residual map off the lines then gives, apart from finitely many parameters, \(H(L_t)\asymp M^{1/2}\). By §6 this yields \(H(s_{L_t})\asymp_X M^{1/6}\). One of the finitely many twists occurs infinitely often.

This last example gives a lower bound on the cost of recovering the **original** point. It leaves open an argument finding a different rational point of smaller height.

## 8. A generic one-equation test inside rank-one sections

Here is a partial converse to §6. On a nonempty geometric open in the moduli of smooth cubic surfaces, a single additional **linear** condition on the 45 normalized tritangent products of an all-nonzero rank-one section suffices to recover a rational point. This condition is cubic in the coefficients of the original section. The argument does not produce a section satisfying it.

Work first over an algebraic closure. Normalize tritangent equations by \(\ell_\tau(y(u))=\prod_{i\in\tau}x_i(u)\) for the initial torsor. In these coordinates the Cartan cubic is \(\sum_\tau c_\tau\prod_{i\in\tau}z_i\), with all \(c_\tau\ne0\). Take a lift \(A\) of the constant \(a\) of the triple-product lemma in the index note. If the section on a twist has expression \(s_i=m_i x_i\) after geometric identification with the initial torsor, put
\[
 n_\tau=\prod_{i\in\tau}m_i/A_i,\qquad d_\tau=c_\tau\prod_{i\in\tau}A_i .
\]
Here the product in \(n_\tau\) means the product of the three individual ratios \(m_i/A_i\). Changing a lift or the identification by \(T\) rescales \(n\) by a common scalar. For a rational section the projective tuple thus descends with the Galois permutation action. If one changes the scale of any \(\ell_\tau\) by \(\lambda_\tau\), rescale the corresponding evaluation coordinate \(n_\tau\) by \(\lambda_\tau^2\) throughout the linear tests below.

### The pencil constraints

Rank one means that all first derivatives of the Cartan cubic vanish along the section. Multiplying the derivative at index \(i\) by \(z_i\), and using that \(X\) spans its ambient space, gives
\[
             \sum_{\tau\ni i} d_\tau n_\tau\ell_\tau=0
                 \quad\text{in the pencil through }D_i.
\]
Here we use nonvanishing of all coefficients. The triple-product lemma shows that every \(n_\tau=\ell_\tau(Q)\ell_\tau(R_1)\) with \(Q,R_1\in X\) satisfies this linear system. These tuples span evaluations of all quadrics on the dual projective space, since \(X\) spans the primal space. On one pencil, evaluation of a binary quadratic at five distinct points has rank three. The two pencil constraints are independent, since the \(\ell_\tau\) in that pencil span a two-space and the \(d_\tau\) are nonzero. Consequently the global linear system is exactly the requirement that the five entries on **each** pencil come from some binary quadratic on that pencil.

Let \(L\) denote the matrix of these \(54\) constraints, two for each line. Any linear map \(f:\operatorname{Pic}(\bar X)/\mathbf QH\to V\), using rationalized geometric classes and the four-dimensional primal vector space \(V\) over the geometric field, gives a relation among the constraints. Contract the \(i\)-th vector equation with \(f(D_i)\) and add, using \(\sum_{i\in\tau}D_i=H\). The dimension of the space of relations so obtained equals the rank of the map
\[
 Z:f\longmapsto\big(\ell_\tau(f(D_i))\big)_{i\in\tau}.
\]
Indeed for each \(i\) the five covectors span the pencil, so evaluation on them identifies exactly the functional used on that pencil. Both matrices can be formed without knowing any \(d_\tau\).

The modular calculation below gives \(\operatorname{rank}L\ge34\) and \(\operatorname{rank}Z\ge20\) generically. Since the sum is at most \(54\), the two generic ranks are exactly 34 and 20. Thus \(\ker L\) has dimension eleven. The ten-dimensional quadratic evaluation space from §7 has codimension one in it. This last linear condition is defined over the field of definition of the surface by descent, since both subspaces are Galois-stable.

### The cubic relations

Partition a common set of nine lines into tritangents in two ways, say \(\mathscr U,\mathscr V\) of size three each. The products of the three equations on \(X\) are proportional because their zero divisors coincide. Write their ratio as \(r\), in the order \(\mathscr U/\mathscr V\). In the initial normalization \(r=1\) by construction. In the arbitrary scales used for computation, normalized tuples satisfy
\[
              \prod_{\tau\in\mathscr U}n_\tau
                   -r^2\prod_{\tau\in\mathscr V}n_\tau=0.
\]
Restrict these relations to the ten-dimensional evaluation space by \(n_\tau=B(\ell_\tau)\) for a variable quadric \(B\). There are 120 such relations from the doubly partitioned sets. They vanish for \(B(\lambda)=\lambda(Q)\lambda(R_1)\) with \(Q,R_1\in X\).

The space of all cubics in the ten coefficients of \(B\) vanishing on those products has dimension \(220-190=30\). To see this, the substitution into a cubic gives a symmetric biform of degree \((3,3)\) on \(X\times X\). All such biforms occur. Cubes of linear forms span the nineteen-dimensional space \(H^0(X,\mathcal O_X(3))\). For linear forms \(l,m\), put \(x=l(Q)m(R_1)\), \(y=m(Q)l(R_1)\). Then \(x+y\) is linear in \(B\) and \(xy=B(l)B(m)\). Thus \(x^3+y^3=(x+y)^3-3xy(x+y)\) is in the image, and these tensors span the symmetric square of the nineteen-dimensional space. This proves the dimension assertion.

The modular calculation gives rank at least 30 for the restricted relations, hence equality generically. If the section satisfies the extra linear condition, all cubic equations of the product locus vanish at its interpolated \(B\). In particular the three-rowed minors vanish, giving rank at most two. Over the algebraic closure a nonzero quadric of rank at most two is a product \(\lambda(Q)\lambda(R_1)\). To see that the factors lie on \(X\), use the cubics inducing \(F(Q)G(R_1)+G(Q)F(R_1)\) for every cubic \(G\) on the primal space. Their existence follows from the same cubes-of-linear-forms argument before restricting to \(X\). If \(Q\ne R_1\), choose \(G\) separating them. If \(Q=R_1\), choose \(G(Q)\ne0\). Both factors must lie on \(X\). By the injective interpolation in §7 their unordered pair descends. Two rational factors or a double factor immediately give a rational point. For conjugate factors use the third intersection with the rational joining line, or any rational point on the line if it is contained in \(X\).

### Reproducible rank certificate

The code uses the blow-up of six plane points. The 45 tritangent equations are represented by cubics on the plane, either the line through \(p_i,p_j\) times the conic through all centres except \(p_j\), or the product of the three lines of a matching. Evaluating at four test points identifies the four-dimensional anticanonical space with the coordinate space of the covectors, by the asserted rank-four check. The coordinates of \(D_i\) modulo \(H\) use \(h=\sum e_i/3\). All matrix ranks are lower bounds for the generic characteristic-zero ranks, since the open pivot conditions and nonzero minors lift from this example. This pure Python calculation was run and returned the three ranks indicated.

```python
from itertools import combinations, combinations_with_replacement, permutations
from math import prod

p = 1009

def transpose(rows):
    return list(zip(*rows))

def null(rows):
    a = [[x % p for x in row] for row in rows]
    w, h, piv = len(a[0]), len(a), []
    for j in range(w):
        r = len(piv)
        i = next((i for i in range(r, h) if a[i][j]), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        inv = pow(a[r][j], -1, p)
        a[r] = [x*inv % p for x in a[r]]
        for i in range(h):
            if i != r and (c := a[i][j]):
                a[i] = [(x-c*y) % p for x, y in zip(a[i], a[r])]
        piv.append(j)
    basis = []
    for j in range(w):
        if j not in piv:
            b = [0]*w
            b[j] = 1
            for r, k in enumerate(piv):
                b[k] = (-a[r][j]) % p
            basis.append(b)
    return basis

def rank(rows):
    return len(rows[0]) - len(null(rows))

def quad(v):
    return [x*y % p for x, y in combinations_with_replacement(v, 2)]

def dot(v, w):
    return sum(x*y for x, y in zip(v, w)) % p

def triple(x, y, z):
    return [sum(x[i]*y[j]*z[k] for i, j, k in set(permutations(t))) % p
            for t in combinations_with_replacement(range(len(x)), 3)]

P = [(1,0,0), (0,1,0), (0,0,1), (1,1,1), (2,3,1), (5,7,1)]
V = [(1,2,5), (1,1,0), (1,0,1), (0,1,1)]
I = range(6)
pairs = list(combinations(I, 2))
assert all(rank(list(t)) == 3 for t in combinations(P, 3))
assert rank([quad(v) for v in P]) == 6
lines = [null([P[i], P[j]])[0] for i, j in pairs]
conics = [null([quad(P[i]) for i in I if i != j])[0] for j in I]
sets, forms = [], []
for i in I:
    for j in I:
        if i == j:
            continue
        k = pairs.index(tuple(sorted((i, j))))
        sets.append({i, 6+j, 12+k})
        forms.append([dot(lines[k], v)*dot(conics[j], quad(v)) % p for v in V])
for t in combinations(range(15), 3):
    if len(set().union(*(pairs[k] for k in t))) == 6:
        sets.append({12+k for k in t})
        forms.append([prod(dot(lines[k], v) for k in t) % p for v in V])
assert len(sets) == 45 and rank(forms) == 4
q = [quad(v) for v in forms]
assert rank(q) == 10

L, Z = [], []
b = pow(3, -1, p)
D = [[int(i == j) for j in I] for i in I]
D += [[2*b-1+int(j == i) for j in I] for i in I]
D += [[b-int(j in t) for j in I] for t in pairs]
for i in range(27):
    t = [j for j, S in enumerate(sets) if i in S]
    assert len(t) == 5
    K = null(transpose([q[j] for j in t]))
    assert len(K) == 2
    for k in K:
        r = [0]*45
        for j, x in zip(t, k):
            r[j] = x
        L.append(r)
    for j in t:
        Z.append([d*x for d in D[i] for x in forms[j]])

parts = {}
for t in combinations(range(45), 3):
    S = frozenset().union(*(sets[j] for j in t))
    if len(S) == 9:
        parts.setdefault(S, []).append(t)
R = []
for z in parts.values():
    if len(z) != 2:
        continue
    u, v = z
    e = next(i for i in range(4) if all(forms[j][i] for j in u))
    def value(t):
        return prod(forms[j][e] for j in t) % p
    ratio = value(u)*pow(value(v), -1, p) % p
    r, s = [triple(*(q[j] for j in t)) for t in (u, v)]
    R.append([x-ratio**2*y for x, y in zip(r, s)])
assert len(R) == 120
print(rank(L), rank(Z), rank(R))  # 34 20 30
```

## 9. A smooth chart and an all-surfaces version of the extra linear test

The following strengthens §8 without the numerical rank calculation. It also supplies a tangent space for an improved height bound. We use only the triple-product lemma of [E6-index.md](E6-index.md) and the weight decomposition of the Cartan cubic. Let the base field have characteristic zero.

### An explicit chart with twelve parameters

Work first geometrically and mark the six exceptional classes. Denote the six centre vectors in the plane by \(p_i\), the equations of the joining lines by \(L_{ij}\), and the conics through the five centres other than \(p_i\) by \(C_i\). Thus the plane has underlying vector space \(V_3\) of dimension three. Write \(\xi\) for the vector of the three coordinate sections of class \(h\) evaluated on the marked torsor. We can choose the scales of the twenty-seven sections so that the components are
\[
 x_{e_i}=x_i,\quad x_{ij}=L_{ij}(\xi)/(x_i x_j),\quad
 x_{v_i}=C_i(\xi)/\prod_{j\ne i}x_j,\qquad
 v_i=2h-\sum_{j\ne i}e_j.
\]
These identities follow by comparing the divisors and weights in the plane model. Any change of scales is absorbed in the constants of the triple-product identity.

Use the normalized coordinates \(m_i/A_i\) of §8, in which a product of two lifted points gives its twenty-seven componentwise products. Call the three groups of normalized coefficients \(E_i,Z_{ij},Y_i\) in the order above. Let \(\Lambda\in\operatorname{Sym}^2 V_3\) be viewed as a quadratic form on the dual plane. Define
\[
 \Phi_i(\Lambda)=2\operatorname{tr}((C_i\Lambda)^2)
           -(\operatorname{tr}(C_i\Lambda))^2
\]
using symmetric matrices. Direct expansion gives \(\Phi_i(q\odot r)=C_i(q)C_i(r)\) where \(q\odot r=(qr^\top+rq^\top)/2\).

**Claim.** On the chart \(\prod_i E_i\ne0\) the scheme of tuples whose section has vanishing Cartan gradient identically on the surface is isomorphic to
\((\mathbf G_m)^6\times\operatorname{Sym}^2 V_3\) by
\[
 Z_{ij}=\frac{\Lambda(L_{ij})}{E_iE_j},
 \qquad
 Y_i=\frac{\Phi_i(\Lambda)}{\prod_{j\ne i} E_j}.
 \tag{9.1}
\]
In particular this scheme is smooth of dimension twelve on the chart.

First substitute (9.1) into the gradients, evaluated at an arbitrary fixed third lifted point off the lines. The derivatives in the \(Y_i\) coordinates involve only terms of type \(E_j Z_{ij}\). The derivatives in \(Z_{ij}\) involve \(E_iY_j,E_jY_i\) and products of two other \(Z\)'s. These expressions have respective degrees one and two in \(\Lambda\). They vanish for all \(q\odot r\) by the triple-product lemma, first with both plane points away from the boundary and then by density. Every rank-at-most-two symmetric matrix is of this type over the algebraic closure. Its locus is the reduced irreducible cubic determinant hypersurface, so these lower-degree expressions vanish identically.

The remaining derivatives vanish by the weight identities. Each Cartan monomial has weight \(H\). Contracting the weighted Euler identity with the coefficient of \(h\) gives three times the norm on one side and a sum involving only the \(Y,Z\) derivatives on the other. Thus the norm vanishes. Contracting with the coefficient of \(e_i\) leaves only \(E_i\) times the corresponding derivative, with the fixed nonzero scale of the third point if required. Since \(E_i\ne0\), this proves the remaining equations.

Conversely use the torus to normalize all \(E_i=1\), keeping the \(h\) coordinate fixed. For each \(i\) the \(Y_i\) derivative says that \((Z_{ij})_{j\ne i}\) satisfies two independent linear conditions. Indeed its five terms are nonzero multiples of the five distinct sections of the pencil \(h-e_i\) corresponding to the lines through \(p_i\) and the five other centres. The allowed three-space therefore consists precisely of evaluations of binary quadrics on that pencil, by the forward implication and interpolation.

The six pencils in the dual plane are six lines \(\ell_i\) with no triple intersection. Their intersections are exactly the points \(L_{ij}\). The interpolated quadratic sections agree at their nodes, so they glue to a section of \(\mathcal O(2)\) on \(\bigcup_i\ell_i\). Such a section extends uniquely to the dual plane. Indeed the kernel sheaf for restriction is \(\mathcal O(-4)\), whose zeroth and first cohomology both vanish. Thus there is a unique \(\Lambda\) with these \(Z_{ij}\). For each pair \(i,j\), the \(Z_{ij}\) derivative determines \(Y_i,Y_j\) uniquely, because their coefficients are nonzero multiples of the independent sections corresponding to \(C_i,C_j\) in the pencil of conics through the other four centres. The previously constructed solution has exactly those values. These arguments use linear interpolation and regular division by units only, so they also prove the scheme assertion and its tangent-space consequence.

### The determinant is visible in the tritangent products

For every all-nonzero tuple on this chart let \(n_\tau\) be the normalized tritangent products of §8. Denote by \(J\) the ten-dimensional evaluation space of quadrics on the dual anticanonical projective three-space. Then
\[
                         n\in J\quad\Longleftrightarrow\quad \det\Lambda=0.
 \tag{9.2}
\]
Indeed \((\prod E_i)n_\tau\) is homogeneous cubic in \(\Lambda\), by (9.1). When \(\det\Lambda=0\), the tuple comes from two plane points and lies in \(J\) by §7 and density. Thus its image in the quotient by \(J\) is a fixed vector times \(\det\Lambda\). To prove that this vector is nonzero, it is legitimate to test a tuple with some zero entries.

Use the five edges \(12,23,34,45,51\) of a pentagon. The five points \(L_{ij}\) in the dual plane corresponding to these edges are in linear general position. Any three contain a consecutive pair, and the third joining line cannot pass through their shared centre. Let \(\Lambda_0\) be the nonsingular conic through these five dual points. No other \(L_{ij}\) with \(i,j\le5\) lies on the conic, since the pencil through each of the first five centres already has two intersections with it. At most two of the five \(L_{6j}\) lie on it. Choose a nonvanishing \(6j\) and a perfect matching of the four remaining indices using the complementary pentagon. The corresponding tritangent product is nonzero at \(\Lambda_0\).

If this tuple were represented by an evaluation quadric on the dual anticanonical three-space, that quadric would contain the five dual pencils corresponding to the five pentagon lines of \(X\). Each pencil contains five distinct zero entries. The incidence graph of these five pencils is a five-cycle, since the original strict transforms meet exactly for disjoint edges, and two distinct lines in projective three-space are coplanar exactly when they meet. A smooth quadric has bipartite line incidence, a quadric cone has no skew pair, and a union of two planes cannot contain all five lines because no three are pairwise incident. This contradicts the nonzero matching entry and proves (9.2).

The linear test is intrinsic over the ground field. The span of \(J\) and the normalized products of the rank-one tuples has dimension eleven by the argument just given, independently of the rank of the full pencil-constraint matrix in §8. Here one can restrict to all-nonzero tuples by density. In these coordinates \(J\) is Galois-stable by the scaling convention of §8. A nonzero linear functional cutting out \(J\) on that span can thus be chosen over the ground field. If the tuple is rational and passes the test, its two plane points avoid all the joining lines and conics since all entries are nonzero. They lift to points of \(X\). Interpolation in §7 recovers their unordered pair over the ground field, so a rational point follows by the secant or directly. This proof does not assume that the marked plane itself descends.

## 10. A twelve-plane with a height bound at a conjugate pair

Assume the rank-one arithmetic Picard hypothesis of §6. Let \(Q,R_1\in X^\times(\overline{\mathbf Q})\) form an unordered pair defined over \(\mathbf Q\), and put \(L_0=H(Q)H(R_1)\). There is a finite list of twists, depending only on the fixed data, on one of which the four Cartan cubics admit a rational twelve-dimensional vector subspace \(W\) of solutions with
\[
 H_{\rm Pl}(W)\ll_X L_0^2.
 \tag{10.1}
\]
In particular there is a nonzero rational solution of height \(\ll_X L_0^{1/6}\). For a least rational point of height \(M\), §1 consequently gives a solution of height \(\ll_X M^{1/6}\). This improves the exponent in the [second-derivative bound](E6-height.md) by using a distinct residual pair. It concerns the four cubics, without imposing that the resulting short vector itself be rank one.

### Product torsors and bounded representatives

The contracted product of the two copies of the starting \(T\)-torsor on \(X\times X\), using multiplication \(T\times T\to T\), descends to a torsor on \(\operatorname{Sym}^2 X\). For a direct verification split the torus over a fixed Galois extension. In each coordinate one has a line bundle on each factor. Around an arbitrary pair choose a common open trivializing each line bundle at both points, possible by triviality over the semilocal ring of the two points. On its symmetric square the new frame has transition functions given by products of the original transition functions at the two points. These products are invariant under interchange, so descend on the finite quotient. The construction is intrinsic under changes of split coordinates and descends by Galois descent. Equivalently one can work on the geometric marking and transport the construction back to the ground field.

The symmetric square is proper. Exactly as in §6, finitely many constant twists of this product torsor suffice to lift all rational unordered pairs, and a rational lift can be balanced to lie in fixed compact sets at finite places, integral outside a fixed set, and in an archimedean compact set up to weight-one scaling by a positive number \(z\). The class \(H\) on the product has sections the symmetric products of the four anticanonical coordinates. They give the quadratic form \(\lambda(Q)\lambda(R_1)\) on the dual anticanonical space and have no common zero. Thus, by the same compactness argument as §6 and Gauss norm comparison as in §7,
\[
                              z^3\asymp_X L_0 .
\]
The twenty-seven componentwise products of the lifted points, multiplied by the fixed triple-product translate, give a rational rank-one section on an output twist. More explicitly if the product torsor in split coordinates is twisted by a lift \(c\in S\) with class \(\bar c\in R(\mathbf Q)\), its rational coefficients have quotient \(\bar c\,\phi(Q)\phi(R_1)\). Using them on the output twist with quotient multiplier \(a/\bar c\) gives the required section by the argument in §6. All changes of geometric frames or bases here are by fixed constants from a finite list. In the chart of §9 the normalized coefficients are precisely the products up to the chosen torus frame.

### Why tangent vectors solve the four cubics

Take \(W\) to be the affine tangent space, viewed as a vector subspace, to the rank-one cone of sections at that coefficient tuple. By §9 it is intrinsic and twelve-dimensional. It is defined over the ground field since the tuple and the section equations are. Every \(w\in W\) extends to a formal arc in the chart by its smoothness. Evaluate this arc at a third point off the lines and write it as \(p+tw'+t^2r+\cdots\) in weight coordinates. For the symmetric polarization \(n\) of the Cartan cubic the identically zero gradient gives
\[
 n(p,w',-)=0,\qquad n(w',w',-)=-2n(p,r,-).
\]
Evaluating the second identity at \(w'\) and using the first gives \(N(w')=0\). As the third point is arbitrary on a dense open, the four scalar cubics vanish identically on \(W\).

### Plücker coordinates across the boundary

In the coordinates (9.1), take the six tangent columns \(E_i\partial_{E_i}\) and the six ordinary coordinate derivatives in \(\Lambda\). Denote a twelve-row determinant by \(P_I\), with row classes \(D_j\) for \(j\in I\). Each is homogeneous of weight
\[
                          \sum_{j\in I}D_j-6h
\]
on the product torsor. This uses the \(h\)-weight of each coordinate of \(\Lambda=\xi(Q)\odot\xi(R_1)\). We show that the common rescaling \((\prod E_i^2)P_I\) is regular on the product torsor, including above the boundary. It suffices to check after geometric pullback to the ordered pair, which is smooth and normal, and there to check divisors. The rescaled expressions are invariant under interchange and thus descend by the finite quotient.

The only possible poles are the exceptional divisors where one of the \(E_i\) vanishes. At a generic such divisor \(E_i\) is a uniformizer and \(\Lambda\) reduces into the three-space
\[
                         U_i=p_i\odot V_3\subset \operatorname{Sym}^2 V_3 .
\]
The rows with a denominator \(E_i\) have numerator a regular unit times a polynomial \(f(\Lambda)\) vanishing identically on \(U_i\). For joining lines this uses \(L_{ij}(p_i)=0\), and for conics it uses \(C_j(p_i)=0\) for \(j\ne i\). Choose three derivative directions along \(U_i\) and three transverse directions. Write \(\Lambda=\Lambda_\parallel+E_i\delta\) with \(\Lambda_\parallel\in U_i\) and \(\delta\) transverse over the local ring. All logarithmic and parallel derivative columns are regular. Multiplying the transverse columns by \(E_i\) makes them regular too. This at first costs three powers of the uniformizer.

One power is recovered by dependence on reduction. In each affected row the value \(f(\Lambda)/E_i\) reduces to \(df_{\Lambda_\parallel}(\delta)\). The \(E_i\partial_{E_i}\) column therefore reduces to the negative of the linear combination of the three rescaled transverse columns specified by \(\delta\), since the derivative in this column holds \(\Lambda\) fixed. In rows without such a denominator the same dependence holds because these four columns all reduce to zero, including in the \(E_i\) row itself. Consequently every rescaled minor is divisible by \(E_i\), proving the pole order is at most two. This argument applies independently at each divisor.

The rescaled minors have weights
\[
 \sum_{j\in I}D_j-6h+2\sum_{i=1}^6e_i
             =\sum_{j\in I}D_j-2H .
\]
Their scalar degree is \(12-6=6\). Evaluating the regular functions on the balanced lift gives archimedean norms \(O_X(z^6)\) and finite norms bounded uniformly, at most one away from fixed places. The geometric determinant tuple gives the Plücker point up to fixed changes of basis and common scaling, which also applies over a fixed splitting field by absolute height. Hence \(H_{\rm Pl}(W)\ll_X z^6\ll_X L_0^2\), proving (10.1).

Finally take the short line in §1. If its quadratic residual pair meets the geometric lines, a point incident to only one line would force an orbit of lines of size at most two. The sum of that orbit is invariant and has anticanonical degree one or two, impossible because \(H\) is primitive and the invariant Picard lattice has rank one. Points incident to two or more lines form a fixed finite set. In the exceptional nonsplit-pair case the conjugates then determine at most finitely many residual points \(P\), since the joining line cannot be contained in \(X\) by the same Picard argument. For those \(P\), or when \(M\ll A\), enlarge the surface-dependent constant and use §6. Otherwise \(L_0\ll AM\) and the lattice of rational vectors in \(W\) yields the asserted bound by Minkowski.

### Remaining loss

There is no deduction here that a short nonzero \(w\in W\) satisfies the rank-one equations, much less the extra linear test (9.2) on its cubic products. The index lemma of [E6-index.md](E6-index.md) gives existence of a rational point, without a recovery cost strictly better than exponent six in \(H(w)\). A height reduction with a strict gain would require an additional argument.
