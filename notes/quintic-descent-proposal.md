# Proposed quintic descent on cubic hypersurfaces by tangent jets

21 December 2026. Research argument for independent scrutiny. A second agent checked the underlying incidence and syzygy reconstruction. This working note makes no priority claim.

## Statement

Let \(k\) have characteristic zero and \(X\subset\mathbf P^n_k\) be any cubic hypersurface. If \(X\) has a point over a field extension of degree five, then \(X(k)\ne\varnothing\).

The external arithmetic input is [Alexeev–Schreieder, Theorem 1.2](https://arxiv.org/pdf/2609.15930v3#page=2) for cubic surfaces, including singular ones. The construction here is motivated by the skew tangent directions in their §4 and the description of length-ten self-associated schemes in [Eisenbud–Popescu, Theorem 9.10, pp. 168–169](https://eisenbud.github.io/papers/pdfs/2000-003.pdf#page=42). We give a generic smooth argument so no classification of potentially singular schemes is needed.

If the five conjugates of a point of degree five span at most a projective three-space, the surface theorem suffices at once. One may restrict to a containing rational three-space, or add dummy coordinates only after attending to lower-dimensional cases. Explicitly, a cubic on a projective line with a quintic point vanishes identically, and a plane cubic with a quintic point also has a rational point. For a smooth plane cubic the hyperplane divisor of degree three and the closed point of degree five give a rational divisor of degree one, so Riemann–Roch applies. A geometrically integral singular plane cubic has a unique singular point, and reducible ones either have a rational linear component or three conjugate lines. In the latter case a quintic field still acts transitively on the three lines, forcing a point over it to be the common intersection. Thus we need only treat a cubic in the rational projective four-space spanned by the five independent conjugates.

Choose vector representatives \(e_1,\ldots,e_5\) of these conjugates normalized by one rational linear form nonzero at them. Galois permutes the vectors. All matrices and equations below in this basis have the corresponding permutation descent datum. In particular the space of alternating matrices with this descent datum is a ten-dimensional \(k\)-vector space.

## 1. A generic alternating matrix comes from an elliptic normal quintic

For now work over an algebraically closed field of characteristic zero. Given a skew matrix \(V=(v_{ij})\) with nonzero rows, consider the length-ten scheme
\[
 \Gamma(V)=\coprod_i \left[e_i+\epsilon\sum_{j\ne i}v_{ij}e_j\right],\qquad \epsilon^2=0.
\]
The matrix is considered up to simultaneous scaling. We claim that for a nonempty open in \(\mathbf P^9=\mathbf P(\bigwedge^2k^5)\), this scheme is a quadric section of a smooth elliptic normal quintic \(C\) in \(\mathbf P^4\), and \(C\) is recovered canonically from the scheme.

To prove this, start instead with a smooth elliptic curve \(C\), ordered distinct points \(p_i\) with sum divisor \(D\), and a nontrivial two-torsion line bundle \(\eta\). Embed \(C\) by the complete series of \(H=\mathcal O_C(D)\otimes\eta\). This is an elliptic normal quintic, the five points are linearly independent since \(H(-D)=\eta\), and \(2D\) belongs to \(|H^{\otimes2}|\). Choose projective coordinates taking \(p_i\) to \([e_i]\).

We recall some elementary facts about this embedding. The restriction of forms of every degree to \(C\) is surjective. For degree two, take one general hyperplane meeting \(C\) in five distinct points. They are in linear general position inside that hyperplane since any four points impose four conditions on \(H\) by Riemann–Roch. Quadrics on the hyperplane separate those five points by products of pairs of linear forms. The hyperplane exact sequence then gives the assertion in degree two, and the same argument inductively works in every higher degree. Hence the homogeneous coordinate ring is Cohen–Macaulay. Its canonical module is the ring itself by \(\omega_C\simeq\mathcal O_C\), so it is Gorenstein. Its Hilbert function is \(1,5,10,15,\ldots\). Over \(S=k[x_1,\dots,x_5]\), its minimal resolution therefore has the form
\[
 0\longrightarrow S(-5)\longrightarrow S(-3)^5
 \longrightarrow S(-2)^5\longrightarrow S\longrightarrow S/I_C\longrightarrow0 .
\]
Indeed self-duality of the codimension-three Gorenstein resolution with final shift five and the absence of degree-one equations exclude any generator of degree at least three, since that would require a minimal syzygy of degree at most two. There are five quadratic generators by the Hilbert function.

Choose a quadric \(Q\) cutting out \(2D\) on \(C\). It is regular modulo \(I_C\). The space of quadrics through \(2D\) has dimension six and is \((I_C)_2\oplus kQ\). This follows by restricting to \(C\), where \(H^{\otimes2}(-2D)\) is trivial. The evaluation map of quadrics on the ten jets therefore has rank nine. Its unique linear relation involves the derivative at each \(p_i\) with nonzero coefficient. Indeed dropping that derivative gives the divisor \(2D-p_i\), and \(h^0(H^{\otimes2}(-2D+p_i))=1\), so evaluation still has rank nine. Write the tangent representatives as \(e_i+\epsilon \sum_{j\ne i}b_{ij} e_j\). Evaluating the relation on the monomials \(x_i^2\) shows all value coefficients vanish. On \(x_i x_j\) it says \(c_i b_{ij}+c_j b_{ji}=0\) with every \(c_i\ne0\). Thus \(v_{ij}=c_i b_{ij}\) is skew and unique up to a common scale, and \(\Gamma(V)=2D\).

The curve is recovered intrinsically as follows. Let \(A=H^0(\mathcal I_{\Gamma(V)}(2))\), and let
\[
 B=\ker(A\otimes S_1\longrightarrow S_3).
\]
Take the span in \(A\) of all contractions of \(B\) by elements of \(S_1^*\). This is precisely \((I_C)_2\). No linear syzygy can involve \(Q\), since \(Q\) is regular modulo \(I_C\) and \(I_C\) has no linear forms. Conversely all five quadrics of \(C\) are involved, since the resolution shows that linear syzygies generate every syzygy. If their contractions spanned a proper subspace, choose a basis adapted to it. Then no syzygy could involve the omitted basis vector, contradicting the Koszul relation with another generator. Their equations cut out \(C\), proving uniqueness.

The configurations just constructed have dimension nine. The elliptic curve with five ordered points up to isomorphism has dimension \(1+4=5\), taking the first point as origin. The two-torsion choice is finite. Projective coordinates placing five independent points at the prescribed positions have dimension four. Automorphisms fixing the marked points are finite. These parameter counts can equivalently be made using a one-parameter Legendre family with marked origin, four further points, and the diagonal coordinate torus. The algebraic map sending such a configuration to \([V]\) has finite fibres by the intrinsic reconstruction, since \(C,p_i,H\) recover \(\eta\) as well. Its image therefore has dimension nine and contains a nonempty open in \(\mathbf P^9\). This proves the claim.

Everything used in the reconstruction is compatible with base change and coordinate permutations. In particular over a characteristic-zero ground field a \(k\)-rational matrix in the good open, with our permutation descent datum, yields \(C\) over \(k\). We may take the good open invariant under the permutations and defined over the prime field by the construction or by taking the complement of the closure of the geometric failure locus. A \(k\)-rational quadric cutting out \(\Gamma(V)\) is obtained by choosing any element of the six-space outside the intrinsic five-space.

## 2. Imposing tangency to a cubic

Let \(\mathcal F\) be the affine space of cubics \(F\) vanishing on the five vertices. Over the splitting field write \(a_{ij}\) for the coefficient of \(x_i^2 x_j\), \(i\ne j\). These twenty coefficients are independent coordinates, together with the ten squarefree cubic coefficients. The required tangency on all five jets is
\[
 \sum_{j\ne i}a_{ij}v_{ij}=0\quad (1\le i\le5).
\]
This linear system has a good \(V\) for a general \(F\). To see it, choose any good \(V\) with all off-diagonal entries nonzero. Number indices cyclically modulo five and in row \(i\) set \(a_{i,i+1}=1/v_{i,i+1}\), \(a_{i,i+2}=-1/v_{i,i+2}\), with all other row entries zero. The five equations now hold and have rank five as linear equations in the ten skew coordinates, since the supports of the rows are disjoint. Over the rank-five open of \(\mathcal F\) the incidence is a projective bundle of relative dimension four. Projection of the open with good \(V\) is open, and the example shows it is nonempty. Hence for all forms in a dense open of \(\mathcal F\) a nonempty open of the projective four-space of solutions is good. The incidence is defined over \(k\), since the equations simply impose the containment \(\Gamma(V)\subset X\). As \(k\) is infinite, such a form defined over \(k\) has a good solution defined over \(k\).

## 3. Residual hyperplane section and specialization

For this general form, the section \(F|_C\) vanishes on \(\Gamma(V)\). If it is nonzero, divide by \(Q|_C\). The quotient is a \(k\)-section of \(\mathcal O_C(1)\), hence the restriction of a \(k\)-linear form. Its divisor is an effective degree-five cycle on \(X\) contained in a rational hyperplane. If \(F|_C=0\), use any rational hyperplane section of \(C\) instead. The cubic surface in that hyperplane has a closed point of degree prime to three, since its effective cycle has total degree five. Alexeev–Schreieder gives a rational point, with the identically zero restriction immediate.

Finally take the given original form \(F_0\) and any \(k\)-rational \(F_1\) in the dense open of §2. The pencil \((1-t)F_0+tF_1\) over \(k((t))\) is in the open and still vanishes on the five vertices. Its rational point specializes by properness to a \(k\)-point on \(F_0=0\). This removes every genericity or smoothness restriction on \(F_0\).

## Scope

This proves the asserted quintic descent if the argument is confirmed. It does not give descent from every degree prime to three. Combined with the separate octonary construction and its local clarification it would establish the Hasse principle for a nonempty open of cubic forms in eight variables, under the stated Swinnerton-Dyer finiteness input. The geometric argument in this note uses no such finiteness assumption.