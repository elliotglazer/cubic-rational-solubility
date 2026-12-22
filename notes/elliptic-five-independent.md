# Five conjugate tangent jets and a seven-point consequence

Independent check of the elliptic reconstruction in [quintic-descent-proposal.md](quintic-descent-proposal.md), 21 December 2026. Characteristic zero throughout. This note concerns rational points, not bounds on how to find a point of degree five in the first place.

## 1. What must descend

Let a cubic form have a zero over a quintic field extension. Either we have a rational point already, or a closed point of degree five. The span of its conjugates is rational. If it is a three-space, or lies in a rational three-space in the ambient projective space, restrict to that three-space. [Alexeev–Schreieder, Theorem 1.2](https://arxiv.org/pdf/2609.15930v3#page=2) applies to singular cubic surfaces as well, and a zero restriction is immediate. In ambient dimension at most two, a nonzero binary cubic cannot have a degree-five closed zero. A smooth plane cubic has a rational divisor of degree one by subtracting the degree-five point from twice the hyperplane class, so Riemann–Roch suffices. A geometrically integral singular plane cubic has a unique singular point. In the geometrically reducible case either a line is rational or the three lines are conjugate. The latter stay transitive over a quintic extension because an irreducible cubic cannot acquire a root in that extension. A point on one line over the quintic extension therefore lies on all three. Their common intersection is rational, if nonempty.

The remaining case has five independent conjugate vectors in a rational five-dimensional vector space \(V\). Choose representatives \(e_i\) permuted exactly by Galois, for instance by normalizing with a rational linear form avoiding the points. In the resulting geometric basis, a projective bivector \(v\in\mathbf P(\bigwedge^2 V)\) with all rows nonzero gives a length-ten scheme
\[
\Gamma_v=\coprod_{i=1}^5 [e_i+\epsilon\sum_{j\ne i}v_{ij}e_j],\qquad \epsilon^2=0.
\]
Constructing this scheme is compatible with the Galois action. The projective space of bivectors over the ground field is split.

## 2. Independent reconstruction and the dimension issue

Start over the geometric field with an elliptic curve \(C\), ordered distinct points \(p_1,\ldots,p_5\), \(D=\sum p_i\), and nontrivial two-torsion \(\eta\in\mathrm{Pic}^0(C)\). Set \(H=\mathcal O_C(D)\otimes\eta\). Then \(2D\in |2H|\) and the points are independent in the complete embedding by \(H\) because \(h^0(H-D)=0\). Place them at the prescribed vertices.

The degree-five elliptic normal embedding has a projectively normal coordinate ring. For a direct argument, take a transverse hyperplane section of five points. Any four impose four independent conditions on \(H\) by Riemann–Roch. Hence products of two linear forms on that hyperplane separate the five points, by vanishing on two disjoint pairs avoiding the chosen point. Multiplying by a linear form nonzero at all five points gives surjectivity in every degree at least two on that section. Induction using the hyperplane exact sequence, starting from completeness in degree one, gives surjectivity on \(C\).

Consequently the evaluation of quadrics on \(2D\) has rank \(10-1=9\), since \(2H-2D\) is trivial. Deleting any one derivative keeps rank nine since \(h^0(2H-2D+p_i)=1\). In the affine coordinate chart \(x_i=1\) write the tangent vector at \(p_i\) as \(b_{ij}\) for \(j\ne i\). The unique relation among ten evaluations has nonzero coefficients \(\lambda_i\) on all derivatives, and evaluating \(x_i^2\) forces the value coefficients to vanish. Evaluating \(x_ix_j\) now gives
\[
\lambda_i b_{ij}+\lambda_j b_{ji}=0.
\]
Thus \(v_{ij}=\lambda_i b_{ij}\) yields a well-defined projective bivector. Changing the local parameters changes the derivative coefficients inversely and leaves \([v]\) unaffected.

The subtle point is recovering the curve from these jets. Put \(S=\bar k[x_1,\ldots,x_5]\), \(A=I_{\Gamma_v}(2)\). It has dimension six and splits as \((I_C)_2\oplus\bar k Q\), with \(Q|_C\) cutting out \(2D\). The ordinary resolution of \(C\) is
\[
0\to S(-5)\to S(-3)^5\to S(-2)^5\to S\to S/I_C\to0.
\]
See [Fisher, The invariants of a genus one curve, §5](https://www.dpmms.cam.ac.uk/~taf1000/papers/g1inv.pdf#page=17). It also follows from projective normality and trivial canonical sheaf, giving a Gorenstein ring with last shift five. By self-duality, a generator of degree at least three would force a minimal first syzygy in degree at most two, impossible for a nondegenerate curve. The number of quadrics is \(15-10=5\).

Take the kernel of multiplication \(A\otimes S_1\to S_3\) and contract by \(S_1^\vee\). No syzygy involves \(Q\), which is regular modulo \(I_C\), since \(C\) is integral and spans projective space. The contractions span all five quadrics of \(I_C\). Otherwise every linear syzygy would omit a basis vector adapted to the span. Since the linear syzygies generate all syzygies of those five quadrics, even the Koszul syzygy involving the omitted vector would have to omit it. Hence the intrinsic contractions recover the ideal of \(C\).

This verifies the dimension count without a classification of singular quintics. The Legendre parameter, four freely varying points with \(p_1\) the origin, and four diagonal coordinate choices give a nine-dimensional parameter family, with a fixed nontrivial two-torsion section. The fibre above a general projective bivector in the image is finite. Indeed the embedded curve, the five ordered points and \(H\) are recovered, whence also \(\eta\), and there are only finitely many corresponding Legendre models and marked automorphisms. The algebraic image therefore contains an open of \(\mathbf P^9\). The good open may be chosen permutation invariant over the prime field by using this intrinsic reconstruction and smoothness, or by intersecting the finitely many permuted opens. All its rational bivectors yield curves over the ground field. Choosing \(Q\) over the field is just choosing a vector outside the recovered hyperplane in \(A\).

## 3. Tangency and proper specialization

Write \(a_{ij}\) for the coefficient of \(x_i^2x_j\) of a cubic through the vertices. Containment of the jets is equivalent to
\[
\sum_{j\ne i}a_{ij}v_{ij}=0\qquad(1\le i\le5).
\]
On the open of bivectors with all off-diagonal entries nonzero this incidence is a vector bundle of rank \(30-5=25\). It dominates the 30-dimensional space of cubics through the vertices. In fact, after deleting any one of the ten columns, the coefficient matrix of these equations in the bivector variables has rank five generically. To see this choose an oriented five-cycle avoiding the deleted edge and set only the five corresponding oriented coefficients to one. The five columns are then signed coordinate vectors. Simultaneous rank five for all deletions is an open dense condition. Its kernels are five-dimensional and contained in no coordinate hyperplane. Thus the bundle dominates, and restricting the bundle to the dense open of good bivectors still dominates. By constructibility, for a general form there is a nonempty open of good solutions in its projective kernel. This is a split projective space over the ground field by the permutation descent, so it has a rational solution over any infinite ground field.

For that solution, if \(F|_C\ne0\), division by \(Q|_C\) gives a rational section of \(H\) and hence a rational hyperplane. Its degree-five intersection with \(C\) lies on \(F=0\), including any multiplicities. If \(F|_C=0\), any rational hyperplane suffices. A degree-five effective cycle has a constituent of degree prime to three, and the surface theorem in this hyperplane gives a rational point. For a special original form \(F_0\), choose any rational general form \(F_1\) through the same vertices. The pencil \((1-t)F_0+tF_1\) has generic point in the required open over \(k((t))\). Its point specializes over \(k[[t]]\) by projectivity. This avoids needing any control of degeneration of the quintic itself.

## 4. Degree seven on a cubic threefold

A cubic threefold \(X\subset\mathbf P^4_k\) with a point over a degree-seven extension \(L/k\) also has a rational point. First, if the cubic is geometrically reducible and there is no rational linear factor, it is a product of three conjugate linear forms. Their common kernel is a rational linear space and is nonempty in \(\mathbf P^4\). A cone has a rational vertex space, obtained as the joint kernel of the directional derivatives. Otherwise [Kollár, Theorem 2](https://arxiv.org/pdf/math/0005146#page=1) gives \(L\)-unirationality. Taking Weil restriction of an \(L\)-parametrization gives a dominant rational map from a rational affine space over \(k\) to \(\operatorname{Res}_{L/k}X_L\), geometrically the product of the seven conjugate copies. Thus one can choose the seven conjugates in linear general position since \(X\) spans \(\mathbf P^4\), and since \(k\) is infinite.

Seven points in such position lie on a unique rational normal quartic over the geometric field. For an explicit proof put the first five at the vertices, the sixth at \([1:\cdots:1]\), and the seventh at \([a_1:\cdots:a_5]\) with all \(a_i\) distinct and nonzero. On a rational normal quartic choose the sixth and seventh parameters to be infinity and zero, and the vertex parameters \(t_i\). The five coordinate quartics must be proportional to \(\prod_{j\ne i}(t-t_j)\) respectively. Their leading coefficients agree by the sixth point, and the seventh forces \(t_i\) proportional to \(1/a_i\), fixing the image uniquely. Conversely these formulas give the desired quartic, since evaluation at the five parameters proves independence. By uniqueness the curve descends. If contained in \(X\), it has a rational divisor of degree one from its rational degree-four hyperplane divisor and degree-seven orbit (\(2\cdot4-7=1\)), so genus-zero Riemann–Roch gives a rational point. Otherwise Bézout gives a rational effective residual cycle of degree \(12-7=5\). Its constituents either include a point of degree one or two, or a degree-five point. Degree two descends by the secant, and degree five descends by §§1–3.

This last argument requires the seven conjugates to span a four-space, and does not establish descent from degree seven in all ambient dimensions.

## 5. Degree eight on a cubic threefold

A cubic hypersurface in \(\mathbf P^4_k\) with a point over an extension of degree eight also has a rational point. One may again suppose the cubic is geometrically integral and nonconical, and use the Weil restriction of the unirational parametrization over the degree-eight field to choose an orbit of eight points in linear general position, as in §4.

We first treat a sufficiently general configuration of eight points in the ambient projective space. The passage to such a configuration is justified below by deforming the points together with the form. Work geometrically with vectors \(p_1,\ldots,p_8\) representing the points and chosen compatibly with Galois conjugation. Let \(V\) have dimension five, and form the kernel
\[
 W=\ker\bigl(k^8\longrightarrow V,\quad e_i\longmapsto p_i\bigr).
\]
Here the notation \(k^8\) means the vector space with its basis permuted over the geometric field, descended with that permutation action. The eight covectors \(q_i=e_i^*|_W\) give the Gale-dual points in \(\mathbf P W^*\). They are general plane points when the original points are general. Indeed, the three-dimensional kernel of a general full-rank matrix is a general three-space in the eight-space, and restriction of the coordinate covectors to a general such three-space with a basis gives a general matrix of eight triples.

For general eight points in the plane there is a smooth plane cubic through them, with the eight point conditions independent. Both properties are open where the matrix of conditions has full rank. For nonemptiness choose distinct points on a smooth plane cubic. On that curve cubic sections have degree nine and dimension nine, and the sections vanishing at the eight points have dimension one by Riemann–Roch. Restriction from ambient cubics is surjective. This proves the assertion. Thus a smooth cubic \(C\) through the \(q_i\) can be chosen over the infinite ground field, by the resulting split linear system.

On \(C\) put \(D=\sum_i[q_i]\) and \(H=\mathcal O_C(1)\). The degree-five line bundle \(L=\mathcal O_C(D)\otimes H^{-1}\) gives the desired elliptic normal quintic through the original eight points. Here is the explicit identification. Choose a nonzero regular differential \(\eta\) over the ground field. For \(f\in H^0(C,L)\) the residue of the \(H^{-1}\)-valued differential \(\eta f\) at \(q_i\) is \(b_i(f)q_i\), using \(H^{-1}_{q_i}=\langle q_i\rangle\). These simple-pole coefficients are defined intrinsically in the indicated fibres and depend linearly on the value of \(f\) as a section of \(L\). Applying the residue theorem to \(\eta f h\) for every linear form \(h\) on the plane gives
\[
                         \sum_i b_i(f)q_i=0.
\]
The map to the row of \(b_i\)'s is injective since vanishing of all coefficients would put \(f\) in \(H^0(C,H^{-1})=0\). Its dimension is five, so its image is the full annihilator of \(W\), namely \(V^*\) via evaluation on the \(p_i\). Thus the embedding by \(L\) sends the \(q_i\) to the \(p_i\) over the ground field.

If this quintic is contained in the cubic threefold, \(2D-3L\) has degree one on \(C\), and Riemann–Roch gives a rational point. Otherwise the residual divisor after subtracting \(D\) has degree \(15-8=7\). A rational effective cycle of degree seven contains a closed point of degree one, two, four, five or seven. The preceding arguments apply in each case.

Finally, starting with the eight points in linear general position on the original cubic \(F\), move their representatives to \(p_i+\tau r_i\), with general \(r_i\) compatible with Galois. The generic configuration lies in the desired open over \(k((\tau))\), since the space of choices is a split affine space after permutation descent. Evaluation of cubics at the initial eight points is surjective. To separate one point, partition the other seven into groups of four and three, choose a hyperplane through each group avoiding the chosen point, and multiply the equations with one further linear form nonzero there. Hence the evaluation map over \(k[[\tau]]\) remains surjective, by the unit minor criterion over the ground field in descended bases. The evaluations of \(F\) at the moving points are divisible by \(\tau\). Subtracting \(\tau\) times a suitable family of cubic forms gives a lift of \(F\) vanishing at all eight moving points. The rational point obtained over \(k((\tau))\) specializes by projectivity. This proves the reduction, without assuming an arbitrary degree-eight extension is a tower of quadratic extensions.
