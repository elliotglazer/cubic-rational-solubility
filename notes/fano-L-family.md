# The first character on the radical Hesse pencil

Proof note, 22 December 2026. Use fano-radical-hesse.md, fano-negative-pilot.md §§1, 10, 11, and fano-L-constant.md. The aim here is to justify passing to the **generic** character before applying the specializations in fano-L-constant, and to dispose of the dependence locus. This is independent of the final Selmer-rank issue in the negative-pilot argument.

## 1. Statement

Use the radical case of repeatedmixed.tex with \(d_0=9,\ m'=3\) in the notation there for the repeated determinant and singleton norm. In this note we instead use \(D_0\) for the cubic parameter below. Keep the sign \(\delta=1\) so that the rotations are odd. Then, after excluding finitely many geometric isomorphism classes, the first digit \(L\) in the negative-pilot description is independent of \(d,\theta\), even after any extension of the ground number field of degree prime to three. More precisely put
\[
 a=3\lambda m,\quad \lambda=\zeta^2-\zeta,\quad
 D_0=2m(m^2-1),\quad v=(m+1)/(m-1),\quad
 h=\frac{3m^2+1}{3(m^2-1)}=\frac{v^2+v+1}{3v}.
\]
For a choice of the two nonzero signs, the three characters have radicands
\[
                d=\epsilon\kappa(D_0),\qquad
                \theta=\epsilon'\kappa(v),\qquad
                L=-\epsilon\kappa(h).
\]
The last formula uses the arithmetic specialization of fano-L-constant. All independence assertions concern classes after restriction to the positive group, or equivalently the corresponding odd characters over the base.

We recall why these are the relevant parameters. The Hesse-family note gives \(a^2\in\mathbf Q\) and \(a\in K=\mathbf Q(\zeta)\), and the sign of the discriminant of \(H\) is the squareclass of \(a^2\). The \(H\)-roots give the second rotation label on the Eckardt grid. The negative involution in this case inverts all rotation labels, so the permutation sign of these roots is \(\chi\). Indeed over \(K\) their nontrivial 3-cycle is in the line group; conjugation by a permutation on three objects inverts this cycle precisely for an odd permutation. Thus \(a\in\lambda\mathbf Q\), as asserted. Also \(2a(a^2+27)\) has the cube class of \(D_0\) over \(K\). Inverting the parameter exchanges the two axes of the Hesse equation and is harmless. Cube-class comparisons of rational numbers over \(K\) already hold over \(\mathbf Q\), by corestriction. The equations may therefore be used over the rational parameter line with these coefficients.

## 2. Generic lines, with both remaining grids

First work over \(K(m)\) and write \(M=-9(3m^2+1)/2\). Untwist the Hesse equation by \(\sqrt[3]{D_0}\), giving
\[
 x^3+y^3+3txy+G(z,t)=0,\qquad
 G=-\frac{(M^2+2M)z^3+(M^2-6M)z^2t-12Mzt^2+36t^3}{2(M+18)},
 \qquad H=G+t^3 .
\]
The three Eckardt points have a grid of nine lines with labels the three vertices and the three roots of \(H\). For completeness all the other lines are also defined over the same two cubic radicals. Let \(A,B,C,D\) be the coefficients of \(H(z,1)\) in descending order, \(\Delta\) its discriminant and
\[
                    J_0(z)= H(z,1)+\frac{\Delta}{27A^2}.
\]
Factor \(x^3+y^3+3txy-t^3\) as the product of \(X_i=\zeta^i x+\zeta^{-i}y-t\), \(i=0,1,2\). For an ordering of the three roots \(r_i\) of \(H\), and a root \(u\) of \(J_0\), put
\[
 X_i=c_i(z-r_i t),\qquad
 c_i=\frac{3(r_i-u)}{\prod_{j\ne i}(r_i-r_j)} .
\]
The sums of \(c_i\) and \(r_i c_i\) are \(0,3\) respectively by Lagrange interpolation, and the product of the \(c_i\) is \(27 A^3 H(u,1)/\Delta=-A\). Thus these equations are consistent, give \(x,y\) as linear forms, and satisfy the surface equation. Their eighteen distinct choices give the missing lines. This calculation is on the open where the normalizations make sense.

For either of the two cubics use \(q=2B^3-9ABC+27A^2D\), changing the constant coefficient and discriminant when passing to \(J_0\). The two values of one choice of the Cardano radicand \((q+\sqrt{-27A^2\Delta})/2\), with independent square-root choices, are
\[
 \frac{27(3m+1)^3(3m^2+1)^3}{64(m-1)^2(m+1)},\qquad
 -\frac{27(3m+1)^3(3m^2+1)^3}{64(m-1)(m+1)^2}.
\]
These identities follow by substitution. The discriminants are
\[
 -\frac{243m^2(3m^2+1)^4}{16(m-1)^2(m+1)^2},
 \qquad
 -\frac{243m^2(3m^2+1)^4}{(m-1)^2(m+1)^2(27m^2+5)^2}.
\]
Thus the positive line field is exactly
\(K(m)(\sqrt[3]{D_0},\sqrt[3]v)\). The inclusion in one direction follows from the formulas. In the other direction one recovers the three vertices and the roots of \(H\) from their grid; the two radicals are independent by their orders at \(0,1\). In particular no third positive rotation parameter is present generically.

## 3. Passing from the given specializations to generic elliptic directions

It suffices to argue when the set of the given parameters is infinite. In particular we do **not** infer the existence of a geometric endomorphism on a generic fibre solely from an unbounded sequence of isogeny relations.

Over a nonempty open in the parameter line use the polarized family of intermediate Jacobians of the smooth cyclic cubic threefolds (equivalently their Fano Albaneses), with the deck action. Geometric majority elliptic vectors of each fixed positive norm \(n\), including any finite tuples and their fixed pairings and first-kernel labels, vary in a constructible locus. One way to see this is to take maps from the fixed deck elliptic, based at zero, and their graphs in the product. With a fixed relatively very ample multiple of the polarization, degree on the elliptic source is fixed by \(n\); thus the Hilbert polynomial of the graph is fixed. Being the graph of a map, the homomorphism condition, fixing the origin, the deck action and the equalities of the Rosati products and finite-torsion data are constructible conditions. Here one may pass first to a finite cover providing a line marking, then take the finite union of admissible markings. The norm itself can be measured by the degree of the pullback. Finiteness on each geometric fibre also follows directly from the positive definite Hom lattice of the specified deck type. Complements of these constructible conditions are constructible too.

Consequently the generic fibre has the indicated orthogonal norm-three vectors \(w,b,w'\), the equianharmonic pair with integral \((w'-w)/\lambda\), and exactly the three projective norm-two vectors in the pair, since all of this holds on the infinite set by §1 of the Hesse-family note. Here projective for a shortest vector means up to a unit. On a fibre with the indicated properties, the two-space spanned by the norm-two vectors is intrinsic. Its two coordinate axes \(w,w'\) are intrinsically the two eigenlines of the order-three rotation \(\alpha:(x,y)\mapsto(\zeta x,\zeta^{-1}y)\), by the three reflections, equivalently by their tangent directions. This identification also holds generically by the same constructibility. To label the axes one may use their eigenvalues. The axes are preserved individually by positive Galois, and also by conjugation because conjugation inverts both the automorphism and its eigenvalues.

The third projective direction \(b\), of norm three and orthogonal to this pair, is stable. Here is a useful rigidity check that does not require proving generic absence of all further isogenies. Over a splitting field of the lines take the indicated reduction of \(b\) in the fixed plane. Two distinct norm-three directions in the complement having the same reduction would give a vector \((b_1-\zeta^i b_2)/\lambda\) of norm at most two: choose \(i\) to make the real part of the inner product nonnegative. An integral divided vector exists because the maps agree on the first kernel, hence the difference factors through the isogeny. A norm-one direction is impossible by indecomposability, and norm two there is excluded. Over the positive group the reduction is fixed by all the rotations because it lies in the fixed plane, as may be read on the dense set of the marked specializations where the two radicals are independent. Over the negative group its line is stable likewise. The finite line action on this open is the one just calculated; all specializations retaining the two independent radicals retain the whole joint line and sign group. Thus after changing a sign the same uniqueness applies. These arguments also show that choosing an orientation of a shortest vector introduces at most the usual deck unit.

The scalar of \(b\) agrees with that of one of the first two axes on the positive group. In more detail, the argument of §4 of fano-radical-hesse applies over the function field: the maps, degree identities and equalities of divisors used there may be taken on the indicated open by the graph argument, or obtained directly on the generic fibre once the three vectors have been supplied. The argument gives \(\tau_b=1/h\) and \(\tau_H/\tau_b\) of class \(D_0\). The two axes have parameters \(\tau_H D_0^{\pm1}\), since they are obtained from the untwisted pair by the two inverse characters of \(\alpha\). Thus precisely one agrees with \(b\), and the first-digit ratio of the other to this one is a nonzero multiple of \(\kappa(D_0)\). All these comparisons are over the positive field.

For the other rotation coordinate, the element acting by \(\alpha\) on the labels has zero \(\theta\)-reading. Indeed \((\alpha-1)T\) lies in the saturated pair, whose reduction is spanned by \(z\) and \(y\). On the rotation model the middle of its value at \(h\) (the extreme lattice vector, not the scalar parameter) is \(-x\). Thus \(x\) is proportional to \(y\), so \(x_3=0\). Its \(d\)-reading is nonzero. On the other hand the generator rotating the \(H\)-roots alone has zero \(d\)-reading by the just-computed ratio. This proves that \(d,\theta\) are separately the two asserted characters up to sign, rather than unspecified linear combinations.

## 4. The character and its support

Use the neighbor of fano-negative-pilot §11. Over the positive field the residual action on the neighbor is trivial, and over the negative sign it is scalar \(-1\). Removing the common scalar of \(w/\lambda,b\), the calculation of that section gives a first digit
\[
  \left.D^\circ\right|_{b,b^*,e}=
 \begin{pmatrix}0&L&-\theta\\ 0&0&0\\0&-\theta&d\end{pmatrix}.
\]
It is intrinsic once the residual bases are chosen: changing lifts does not change the first digit on the positive group when the residual action is trivial. The coefficient therefore gives an odd Kummer class \(L\) over \(\mathbf Q(m)\). Here one may choose sign-compatible lifts or extend the positive readings with value zero on the order-two complement. The extensions agree as cohomology classes.

The possible divisorial support of this character is the one used in fano-L-constant §1. Indeed when the displayed Hesse form has \(D_0,h\) units and the two binary forms \(G,H\) have separable reductions over a residue field of characteristic different from \(2,3\), the surface and the cyclic threefold have smooth reduction. At a singular point of the surface the first two derivatives either force \(x=y=0\), which would give a multiple root of \(G\), or prescribe the two nonzero coordinates in terms of \(t\), giving a multiple root of \(H\). This also works in coordinates \(U,V\), independently of whether the auxiliary change to \(z,t\) is invertible, and without a resultant condition on \(G,H\). In fact the change \(z=V-U,\ t=[M V-(M+6)U]/6\) has unit determinant. The discriminant formulas now give precisely the stated possible geometric support, and good reduction also holds for the Gauss valuation at every constant prime outside two and three. Unramifiedness follows on the Tate modules, hence on all stable lattices, neighboring lattices and specified characters. At geometric valuations use the same argument in residue characteristic zero. The elementary-divisor and conic-pencil computation in fano-L-constant therefore applies. Its finite-field check with \(p=97\) was independently repeated: the four derivatives are \(10,87,32,32\) and the self-evaluation is the cube \(22\bmod97\).

## 5. Independence away from finitely many parameters

Set \(v=(m+1)/(m-1)\). Then \(D_0\sim v(v+1)\) modulo cubes and \(h=(v^2+v+1)/(3v)\). Dependence would imply, for some \(a_1,a_2\in\{0,1,2\}\),
\[
                     v^2+v+1 =3 v^{a_1}(v+1)^{a_2} w^3
\]
with \(w\in\mathbf Q\). The use of the ground field here is legitimate by corestriction. There are two simple geometric branch points at the primitive cube roots of unity. Other branch points on the projective line occur at \(0,-1,\infty\) respectively when
\[
              a_1\ne0,\qquad a_2\ne0,\qquad 2-a_1-a_2\ne0\bmod3.
\]
If there are at least four branch points, the smooth model has genus at least two by Riemann--Hurwitz, and Faltings gives finiteness. Otherwise precisely one more occurs, and the pairs are \((0,0),(2,0),(0,2)\). By replacing \(v\) by \(1/v\), or by \(-1/(v+1)\), the equations reduce to \(v^2+v+1=3w^3\). Putting \(X=12w,\ Y=12(2v+1)\) gives \(Y^2=X^3-432\). This is the Fermat cubic via \(X=12/(A+B)\), \(Y=36(A-B)/(A+B)\) with \(A^3+B^3=1\). Its rational points are finite by the classical exponent-three theorem, including the finitely many missing coordinates of the birational map. Thus the dependence locus has only finitely many rational parameters. This proves the asserted independence with the same finite-exception convention as the geometric reduction.
