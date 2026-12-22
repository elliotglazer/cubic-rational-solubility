# Hesse coordinates for the threefold kernel and an arithmetic specialization

Working note. Write \(Y:G(x)+\psi(y,z)=0\) for a smooth split ternary–binary cubic threefold as in fano-binary-pencil.md, \(C:G=0,\ E=\operatorname{Jac}C,\ B:\psi=0,\ \varepsilon=\operatorname{sgn}B\). Write J for the Albanese of its Fano surface S and K for the connected kernel of the triple-point map. Use the polarization and the residual description of that note, in particular the polarization of K has type \((1,1,3)\). Our cube-root ring is \(\mathcal O=\mathbf Z[\zeta]\), and \(\lambda=\zeta-\zeta^2\) up to unit.

## 1. An integral lattice

Work first over the algebraic closure. Put G into Hesse form
\[
        x_1^3+x_2^3+x_3^3-3p x_1x_2x_3,\qquad p^3\ne1.
\]
For cyclic order \((i,j,k)\) and \(\beta^3=1\) the flex \(P_{ij}^\beta=e_i-\beta e_j\) has tangent spanned by this vector and \(v_{ij}^\beta=-p\beta e_i+e_k\). Restriction of G to that plane gives \((1-p^3)s^3\) where s is the coefficient on v. Thus each flex gives an elliptic curve on S by the lines of the cone with vertex P and base
\[
                  D_*:(1-p^3)s^3+\psi(y,z)=0.
\]
Let \(E_*=\operatorname{Jac}(D_*)\). The corresponding homomorphism \(j_{ij}^\beta:E_*\to J\) lands in K since the projected triple is the triple P. Use the automorphism \(s\mapsto\zeta s\) on the source for the \(\mathcal O\)-module structure. It corresponds to the inverse of the binary deck rotation on K.

These elliptic curves are among those studied by [Roulleau, §§2–4](https://arxiv.org/pdf/0804.1861). They have degree two under the principal polarization of J. Here is an argument keeping track of the normalization. Let j denote one inclusion and let \(\gamma:J\to E_*\) be the homomorphism induced by projection to the cone from the Fano surface. The Albanese map being an embedding, j is an embedding. By Roulleau, Theorem 13 and Lemma 29, \(j\gamma=-1-\Sigma\) where \(\Sigma\) is the induced automorphism of the Eckardt involution, and \(\gamma j\) has degree four. The endomorphism \(j\gamma\) is self-adjoint, since the involution preserves the principal polarization. Therefore \(\gamma\) factors through the polarized dual \(j^\dagger:J\to E_*\) with connected kernel. Since \(j^\dagger j\) is multiplication by the positive degree n of the restricted polarization, \(n^2\) divides four. The case \(n=1\) would split off a principal elliptic factor, contradicting irreducibility of the theta divisor. Thus \(n=2\).

Identify \(\operatorname{Lie}K\) with the three ternary coordinates using the tangent bundle theorem. The tangent to each embedded elliptic curve is its vertex line. The exact action of a ternary symmetry g preserving G is \(\det(g)g\) on these coordinates: the residue description of \(H^{2,1}(Y)\) is the linear polynomial representation times determinant under pullback, and the tangent representation is dual to the cotangent pullback. Choose the common scale so \(j_{12}^1\) is the vector \(e_1-e_2\). Cyclically permuting coordinates and applying \(\operatorname{diag}(1,\beta,\beta^{-1})\) now give
\[
                 j_{ij}^\beta=\beta(e_i-\beta e_j).
\]
Indeed the latter symmetry carries the vector v for \(\beta=1\) to \(\beta^{-1}v_{12}^\beta\), so composes the source parameter with multiplication by \(\beta^{-1}\).

By invariance under the determinant-one diagonal group and permutations the induced Hermitian form is scalar, and the degree-two computation fixes it to the standard form. The \(\mathcal O\)-span of the displayed vectors is
\[
              \Lambda=\{(u_1,u_2,u_3)\in\mathcal O^3:
                                  \textstyle\sum u_i\in\lambda\mathcal O\}.
\]
It contains \(e_1-e_2,e_2-e_3,e_1-\zeta e_2\), which generate this index-three submodule by determinant. The homomorphism lattice \(\operatorname{Hom}(E_*,K)\) is free over \(\mathcal O\) of rank three and recovers K by tensoring with \(E_*\), by the pure tangent type in fano-binary-pencil.md §3. Its Hermitian determinant is three because the restricted polarization has degree nine, and \(\Lambda\) already has this determinant. Thus equality holds integrally. In particular the inclusion into \(\mathcal O^3\) is a degree-three isogeny
\[
                         q:K\longrightarrow E_*^3
\]
in this marking.

## 2. Descent after choosing one order-three subgroup

Choose a cyclic subgroup \(H\subset E[3]\) over k, available after an extension of degree prime to three from its four choices. The three cosets in the flex set are triples of collinear points. Their joining lines are the three sides of a triangle. Indeed a generator of H acts on the plane by a translation preserving the hyperplane bundle, with three distinct projective eigenpoints because a fixed line would meet C. In eigen-coordinates the cubic is invariant under \(\operatorname{diag}(1,\zeta,\zeta^2)\), since the eigenpoints are off C. This gives the diagonal-plus-product form and the coordinate lines are exactly the three indicated triples. Use the cubic étale algebra L of their labels, with \(\delta=\operatorname{sgn} L\). Choosing a Galois-permuted linear form for each of the three sides gives
\[
           G=\sum_{i=1}^3 A_i x_i^3 + d x_1x_2x_3,\qquad
           B_*=A_1A_2A_3+d^3/27\ne0.
\]
Here \(A=(A_i)\in L^\times\) and \(d\in k\). Define over L
\[
    E_i=\operatorname{Jac}\bigl(A_i B_* s^3+\psi(y,z)=0\bigr).
\]
Then q descends to a k-isogeny
\[
       q_H:K\longrightarrow M_H=
           \left(\operatorname{Res}_{L/k}E_i\right)^\delta
\]
of degree three, where the superscript is quadratic twist by negation.

For verification choose \(r_i^3=A_i,\ R=\prod r_i\), and normalized coordinates \(X_i=r_i x_i\) with \(p=-d/(3R)\). The constant \(1-p^3=B_*/(A_1A_2A_3)\) is defined over k. Changing the frame by \(r_i\mapsto s_i r_i,\ s_i^3=1\) carries the conjugate of the embedding \(j_{12}^1\) back to the old frame as \(j_{12}^{s_1/s_2}\) composed with multiplication by \(s_3^{-1}\) on its source: substitute in the two spanning vectors in §1. By the same calculation for all \(\beta\) the action in the three lattice coordinates is diagonal with factors
\[
                           (s_i\textstyle\prod s_j)^{-1}.
\]
Permutations act by signed permutations. For instance swapping 1 and 2 fixes \(j_{12}^1\), and a cyclic permutation carries \(j_{12}^1\) to \(j_{23}^1\). For the swap at arbitrary \(\beta\), the point with vector \(e_1-\beta e_2\) goes to the point labeled \(\beta^{-1}\), and the coefficient of the remaining coordinate in v is unchanged. This also gives the stated sign on the whole lattice. Conjugating \(\zeta\) simply makes these operations semilinear. The local identifications of \(E_i\) with \(E_*\) use multiplication by \(r_i R\) on s, giving exactly these diagonal descent factors, in addition to the signed action on the coordinate labels.

## 3. Tracking the residual class without losing the degree-three defect

Use \(K[\lambda]\) as in fano-flex.md §14. Under \(q_H\) one has
\[
 0\longrightarrow \varepsilon H\longrightarrow K[\lambda]
 \longrightarrow \mathbf F_3[L]_0\otimes\varepsilon\delta
 \longrightarrow 0\ ,
\]
where the subscript denotes coordinate sum zero. Indeed the image in \(M_H[\lambda]\) is precisely the augmentation plane by the lattice computation. For a flex O on side k with other coordinates i,j, the difference \(d_O\) of the two fixed cone-line points has image, up to consistent orientation, \(e_i-e_j\). This follows by evaluating \(j_{ij}^\beta\) on the difference of the two binary roots. Thus differences of \(d_O\) for the same side vanish, identifying the kernel as \(\varepsilon H\). It has character \(\varepsilon\chi\delta\) since the generator of H is diagonal with exponents 0,1,2 modulo common translation; permutation sign and cyclotomic conjugation act by the stated two signs.

Take a marking \(b=(P_r)\) as in fano-binary-pencil.md §4. Its fixed torsor class \(\theta_b\) maps to the classes \(\theta_i\) on the three axes, interpreted by Shapiro when the axes are permuted. These must all be Kummer in the respective \(E_i^\delta\) if the specified torsor has a rational point. Sufficiency requires an extra check. Once the pushed torsor has a rational point, choose one such point. Its inverse image is a torsor under \(\varepsilon H\), and the class of this lift in
\[
        H^1(k,\varepsilon H)\big/
             \partial_{q_H} M_H(k)
\]
must vanish. This follows by the torsor exact sequence and is also sufficient. This is why solving only three elliptic tests can leave a genuine gap.

Here is an explicit test for \(\theta_i=0\) as a finite cohomology class. Work over the field of the side i. Take a flex O on this side, let \(\phi:E\to E/H\), and write \(\hat\phi\phi=[3]\). A trivialization is a Galois-equivariant collection \(y_{rst}\in E/H\), indexed by orderings of the three binary roots, satisfying
\[
 \hat\phi y_{rst}=P_s-P_t,\qquad
 y_{rts}=-y_{rst},\qquad
 y_{str}=y_{rst}+\phi(P_t-O).
\]
The last term is independent of O on that side. To prove the test, represent a fixed point as in fano-binary-pencil.md §4 with root r and \(3x=P_s-P_t\). Relative to \(Q_r(O)\) its remaining triple in \(E^B/E\), in order \(r,s,t\), is
\[
                       (P_s-O-x,\ 0,\ x).
\]
Replacing x by a translate under H does not change its side-i image, so use \(y_{rst}=\phi(x)\). Moving the label to s and subtracting \(Q_r(O)-Q_s(O)\), which has zero side-i image, replaces x by \(x+P_t-O\) by subtracting a common diagonal vector. Interchanging the last two labels negates x. The side has precisely three images, since H is exactly the kernel on the residual lower plane of that coordinate. These relations describe the whole finite torsor.

## 4. One residual coordinate can be forced to vanish

Suppose we have the everywhere locally soluble flex mark of fano-flex.md §§3–4, and use the nonflex deformation there. These assertions also apply to the chosen Hesse component in §11 when the mark is obtained from the Brauer–Manin premise. Enlarge constants by prime-to-three degree to choose one subgroup H at the initial flex member. Work on the finite étale cover of the ordinary parameter curve which chooses H, one of its three cosets i, and a witness for \(\theta_i=0\) as in §3. Include the flex mark in the ordinary locus. There is a rational point of this finite étale scheme above the mark: take the coset containing the marked flex, and all y zero. Use the smooth projective completion of the connected component containing this point, denoted R, with rational point \(R_0\).

There is a Hilbert-general closed point on R of degree prime to three such that the chosen \(T_b\) over its residue field remains everywhere locally soluble. Here the direct polynomial argument of fano-flex.md §10 is replaced by [Harpaz–Wittenberg, Theorems 5.1 and 6.2](https://www.math.univ-paris13.fr/~harpaz/fibration_method.pdf#page=14) since R need not be rational. We spell out the checks.

Pass to an auxiliary imaginary quadratic extension if necessary, preserving any required disjointness. On a smooth projective model of the family over R, there are no multiple fibres since a constant extension gives the graph section of fano-flex.md §5 on the generic fibre, extending by properness. In particular every geometric fibre has a component of multiplicity one, which suffices also for a multiplicity-one component over the residue field. The special fibre at \(R_0\) is an ordinary smooth torsor and everywhere locally soluble. The vertical Brauer group modulo pullback from R is finite by the residue check of fano-flex.md §11. At \(R_0\) all vertical classes evaluate as constant classes pulled back from the residue field by smoothness.

For sufficiently large n prime to three use the divisor class \(nR_0\). At protected places take effective reduced local members of \(|nR_0|\) sufficiently close to the multiple point, so they lift to effective local cycles with reduced projection on the total space. Indeed a neighbourhood of \(R_0\) admits local analytic sections after choosing the point on the fibre locally, also over finite extensions by the same Hensel data. A general perturbation has distinct support by very ampleness. Local constancy preserves the evaluations of the finite vertical list. Outside the protected places take integral ordinary supports by spreading out and using the nonempty open in the projective linear system modulo sufficiently large primes, with lifts to the smooth fibre points by Lang–Weil and Hensel. Enlarge the protected set for the fixed n as needed. The resulting family pairs trivially with the finite list by reciprocity at \(R_0\), and with pullbacks since the projections have a common rational divisor class. Use zero horizontal Brauer subgroup, no real places and the multiplicity-one clause in the cited theorems. The resulting effective cycles above the Hilbert point give local points as claimed.

## 5. The remaining elliptic test and the residual lift

Over the chosen field one side, say 1, is fixed. The other two give a quadratic étale algebra L'. The augmentation plane in §3 has an equivariant splitting on the vectors \((1,1,1)\) and \((0,1,-1)\), of characters \(\varepsilon\delta\) and \(\varepsilon\) respectively. The first coordinate now vanishes in cohomology by the imposed witness. The projection to the other summand is the binary affine class \(\beta_B\), up to simultaneous sign, because on every \(d_O\) from side 1 the last two coordinates are \(1,-1\) in a common orientation, while the lower plane maps into the diagonal. Thus over L' the two nontrivial coordinates are opposite binary classes.

Consequently triviality of the pushed torsor on \(M_H\) is equivalent to solubility over L' of
\[
                    A_2 B_* s^3+\psi(y,z)=0.
\]
This notation means the corresponding pair of cubics over the two components when L' is split. Indeed negating a class does not affect solubility, and the class of this plane cubic is exactly the image of \(\beta_B\) in its Jacobian, by using the three fixed points \(s=0\). The quadratic twist \(\delta\) disappears over L'. Apply Shapiro. If this elliptic test succeeds, one still needs the single degree-three lift of §3. The target lift group has character \(\varepsilon\chi\delta\). Conflating this second test with local solubility, or discarding it as a degree-three ambiguity, would not be justified.

Under the full monodromy assumptions of fano-flex.md §14 one can keep L' a field and guarantee the nonflex nature of the moving specialization. Over geometric constants, first choose H and the coset. The remaining group on the flex and binary data contains independent signs \(\delta,\varepsilon\). The first comes from the negative scalar on the two-dimensional linear part of the affine plane, after centering on the selected coset. The remaining translations include the full order-three group H acting on its chosen coset, and an independent copy acting on the binary roots. They have distinct conjugation characters \(\delta,\varepsilon\). Adjoining one witness of §3 leaves the signs intact since this is an extension of degree one or three. On the common kernel of the two signs the witness character has weight \(\varepsilon\delta\), distinct from both translation characters. Hence the two independent translations survive: restriction to the witness kernel cannot remove any linear combination of their two independent characters. The flex action is still without a fixed point and the binary triple remains irreducible. Impose these splitting conditions by Hilbert irreducibility in §4. In particular the remaining elliptic test is then over a genuine quadratic field and is not tautological from an existing rational flex.
