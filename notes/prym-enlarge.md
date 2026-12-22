# Enlarging both image Selmers and forcing a full intrinsic pairing

Proposed proof, 21 December 2026. This is conditional on the geometric group, the quiet Frobenius hypotheses and an initial size matching specified below. It does not establish those inputs. Its purpose is to avoid assuming independence between a linear sum of neutral-prime perturbations and the equations preserving the much longer torsion of the fixed abelian factor.

Use [image.md](image.md) §§1–2 and [prym-quotient.md](prym-quotient.md) §4 for the square and intrinsic pairing. For the local table see [prym.md](prym.md) §3. For the geometric independence see [jet-neutral.md](jet-neutral.md) §2. The cochain preservation and source arguments below also use [prym-odd-switch.md](prym-odd-switch.md).

## 1. Why full rank suffices

Use indices modulo two and write \(j=1-i\) in subscripts. The arrow \(g_i:R_i\to C_i\) is induced by the polarization on \(P_i\), the arrow \(f_i:C_i\to R_j\) by \(d_i\). The dual arrows are \(g_i^0:K_i\to D'_i\), \(-f_j^0:D'_j\to K_i\). The glue maps \(a_i:K_i\to R_i\), \(b_i:D'_i\to C_i\) are dual, with kernel \(A_i[N]\). Write
\[
 B_{R_i}=a_i\Sha(K_i),\quad B_{C_i}=b_i\Sha(D'_i),
 \qquad X_i=J_{g_i},\quad Y_i=J_{f_i}.
\]
As usual take the finite 3-primary groups, assuming finiteness. The two \(B\)'s in a grade pair perfectly by adjunction. Denote the induced pairing on the two image Selmers by \(\rho_i:X_i\times Y_i\to\mathbf F_3\). These use the \(B\)'s of image.md, not the larger images of prym-modified.md. Their quotients by global Kummers are precisely \(B_{R_i}[g_i]\) and \(B_{C_i}[f_i]\). The left and right radicals on these quotients are
\[
 B_{R_i}[g_i]\cap f_jB_{C_j},\qquad
 B_{C_i}[f_i]\cap g_i B_{R_i}.
\]
This follows from the adjointness of the two \(f\)-arrows up to sign and self-adjointness of \(g_i\).

Write \(X_i^{\rm tor}\), \(Y_i^{\rm tor}\) for the torsion Kummers. Suppose one has square sizes
\[
  n_i=\dim X_i/X_i^{\rm tor}
      =\dim Y_i/Y_i^{\rm tor}-\delta_i,\quad
  \delta_0,\delta_1\ge0,\quad \delta_0+\delta_1\le1.
\]
If \(\delta_i=1\), designate a fixed direction to omit on the \(Y_i\)-side, e.g. the marked branch cocycle \(\bar\eta\) independent modulo torsion. Suppose \(\rho_i\) has rank \(n_i\) in each grade. This allows for additional Kummers of infinite-order points. In particular the left radical on the quotient by all Kummers vanishes and the right radicals on those quotients have total dimension at most one.

**Conclusion.** All four arrows on the \(B\)'s vanish, so \(3B_{R_i}=3B_{C_i}=0\). Indeed let \(I_i=g_i B_{R_i}\). The composite \(\lambda_{C_i}=g_j f_i\) takes \(I_i\) to \(I_j\) with kernel precisely \(I_i\cap\ker f_i\), by the vanishing of the left radical in grade \(j\). As \(\lambda^2=-3\), the dimension of \(I_i[3]\) is bounded by the sum of the two right radical dimensions, hence at most one. Therefore \(I_i\) is cyclic. But \(g_i\) defines an alternating pairing on \(B_{R_i}\) with radical its kernel, so \(I_i\) carries a perfect alternating pairing and must be zero. The vanishing of the left radicals now gives \(f_i=0\) too. This is an exponent conclusion. It does not say that the \(B\)'s are zero.

For example, under \(3^e\Sha(A_i)=0\) this gives
\[
             3^{e+1}N^2\Sha(P_i)=0 .
\]
Indeed \(3^e x\) lifts to \(H^1(k,K_i)\) for \(x\in\Sha(P_i)\). Its local lifts are in the image of the connecting homomorphism from \(A_i(k_v)\), killed by \(N\) since \(rI=N\). Thus \(N3^e x\) lifts to \(\Sha(K_i)\), whose image on \(R_i\) is killed by 3. Hence \(N3^{e+1}x\) comes from \(H^1(k,A_i)\) by \(I\), and the preimage is killed by \(N\) by applying \(r\).

## 2. Local and arithmetic inputs

Write \(T_i=\ker g_i=\ker g_i^0\), \(U_i=\ker d_i\) for the original branch module, \(F_i=A_i[\lambda]\subset U_i\), \(V_i=U_i/F_i=\ker f_i\), \(V_i^*=F_i^\perp\subset U_i\). In particular \(V_i^*\) is the Cartier dual of \(V_j\) with the grade shift. The two composite kernel modules are
\[
 H_i=K_i[g_i a_i]=T_i\oplus A_i[N],\qquad
 E_i=D'_i[f_i b_i],\qquad
 0\to A_i[N]\to E_i\to V_i\to0.
\]
There is a natural fixed submodule \(V_i^*=\ker f_i^0\subset E_i\) whose composite to \(V_i\) is the usual map by the branch module. The image-Selmer groups \(X_i,Y_i\) are the projections of the ordinary composite Selmers on \(H_i,E_i\). All modules \(T_i,U_i,V_i,V_i^*\) are unchanged by the cubic twist. The displayed submodule of \(E_i\) stays fixed, although the composite kernel in general does not.

Take a finite old set \(\Sigma\) including all bad and support places, those over 3, infinity and the ramification of any fixed cochains. At added places we use \(\chi=+1,\epsilon=-1\), with \(F_i\) and both dual grades acyclic. This holds for identity line element, also for suitable 3-elements when detecting old classes. Consequently the same acyclicity holds for \(A_i[N]\) under every twist in use, by the filtration by \(F_0,F_1\) and local duality. All local cohomologies of the \(H,E\) sequences here identify with those of the residual projections. In particular \(H^1(V_i^*)\to H^1(U_i)\to H^1(V_i)\) gives isomorphisms locally, and by local duality for isogenies the Kummer conditions correspond. For instance \(F_i\hookrightarrow U_i\) and \(A_i[N]\hookrightarrow E_i\) give bijections after projection on local Kummer classes by the corresponding isogenies of points with acyclic kernel. One can also use the maps \(A_i\times K_i\to P_i\) and \(A_i\times D'_i\to Q_i\) with the same acyclic kernels. The branch pairing is the original dot form on \(U\) up to one fixed nonzero scalar. Use consistent Frobenius and tame generators.

The following are the geometric selection hypotheses at added places, as in prym-243.md and jet-neutral.md.

* Use a split grade identification and write \(s\) for Frobenius on the residual data, \(u=\dim U^s,\ t=\dim T^s\). The connecting map \(\partial:U^s\to T_s\) is from \(0\to T\to W\to U\to0\), with \(W=P[\lambda]\). One may prescribe its matrix, including the cases \(t=u-1,\ t=u,\ t=u+1\) below. There is a fixed branch letter and the marked lift can be made locally trivial. The two grades use the same geometric connecting map up to fixed units.
* Over the branch and arithmetic data the symplectic image on \(T\) is full and the shear on the relative module is \(\operatorname{Hom}(L/N_{\rm aff},T)\), where \(L\) is the branch permutation module and \(N_{\rm aff}\) the affine label functions. The shear acts on the degree-one direction as in jet-neutral.md. The selected additional old arithmetic cochains and ray fields must be compatible with the indicated prescriptions. The argument uses ray conditions only for multipliers of valuation one modulo three with old local cubes. Independent silent balancing places with zero relevant evaluations suffice if needed.
* For both grades every \(Y_i\)-class outside torsion and the designated marked direction is detectable in \(U_s\) at some allowed \(t=u\) place with \(\partial\) invertible. This is the separate detecting-class hypothesis of prym-243.md §5, with its extra calculations for smaller line groups where needed. The first cocycle tests in §3 below concern arbitrary old \(H^1(V_i)\), not just this detectable quotient.

Use ordinary Chebotarev with all the indicated finite fields. Multipliers may be required locally cubes at all previously added places, including unused candidates from an earlier stage. In a stage of mutually interacting primes one also needs the earlier multipliers trivial at later primes. This can be ensured by first adjusting the later Frobenius by inertia at the earlier primes and then prescribing the cross evaluations by the commutators described below. These commutators preserve the scalar characters. If using balancing primes, they have \(t=r_{\rm conn}=u\) and do not change any of the four individual Kummer conditions.

## 3. Growing \(Y_0,Y_1\) together

At a good prime \(q\) choose the branch permutation with the identity line element and inversion on labels, of order two including the internal actions. First choose an order-two lift on the fields of all the old \(H^1(G_{k,\Sigma},V_i)\) cocycles and the ray data, by the 3-group kernel. On the decomposition group every such old cohomology class is zero, since the unramified value on an involution is a coboundary. Choose the symplectic and shear actions to give
\[
          t=r_{\rm conn}=u-1,\qquad
          \ker\partial=\langle m\rangle\subset U^s.
\]
Take \(m\) nonconstant on at least one block, for example an internal difference at two fixed letters over the origin. These prescriptions are independent of the preceding lift since the geometric symplectic and shear part is perfect. The existence of the given dimensions is a geometric hypothesis. In particular the \(g\) structures do not change here.

For each grade choose a cocycle
\[
        w_q^i\in H^1(k,V_i^*)
\]
unramified outside \(\Sigma,q\), with tame residue \(m\) under the local identification and **zero local classes at \(\Sigma\)**. For this application of Poitou–Tate begin with strict zero conditions at \(\Sigma\) and ordinary unramified conditions elsewhere, then allow the residue at \(q\). Every dual test is an old \(H^1(G_{k,\Sigma},V_j)\)-class, and the desired residue is orthogonal to all of them because of the chosen involution. The same construction works at every prime of a pool, always using the original \(\Sigma\). Each \(w_q^i\) has a fixed global map into \(H^1(E_i)\) for every twist and its localization at any old place is zero.

For any selected set of these primes the new \(d\)-conditions have possible tame residue \(x_q m\) and their common unramified part is the annihilator of \(m\) by the local table and duality. Write the resulting equation as \(B(u_q,m)=\ell_q x_q\) on the unramified coordinate. The two slopes agree in compatible sign conventions, since the two conditions in the split grades agree and are dual for the alternating local branch cup. Equivalently use transpose matrices for the two grades in what follows.

Let \(b^i_{pq}=B(w_p^i(\operatorname{Fr}_q),m)\), using the unramified coordinate even for \(p=q\). By reciprocity \(b^i_{pq}=b^j_{qp}\) including the diagonal. The residue equation for the sum \(\sum_p x_p w_p^i\) is
\[
 M_i x=0,\qquad (M_i)_{qp}=b^i_{pq}-\delta_{pq}\ell_q,\qquad
 M_j=M_i^{\mathsf t}.
\]
No prior control of the three possible diagonal values is assumed. For \(p\) earlier than \(q\), the two values \(b^0_{pq},b^1_{pq}\) may be set arbitrarily, independently for each \(p\). Indeed let \(\delta_p\) be inertia giving the prescribed \(m\), and \(\nu\) an internal transposition in the selected block with \((m_a-m_b)^2\ne0\). Then \([\nu,\delta_p]\) changes the two tests by the same nonzero scalar since \(B(m,(\nu-1)m)=-(m_a-m_b)^2\). Conjugate the commutator by a \(\chi=-1\) element fixing the two letters, giving opposite shifts in the two grades. Internal permutations are available and the grades are distinct globally. These commutators fix the initial data and all tests unramified at \(p\), as well as the preceding multiplier characters since \(\chi(\nu)=1\). This gives precisely the required freedom.

Choose blocks of a fixed finite number \(b\) of candidate primes. Set all off-diagonal entries between different blocks equal to zero. Inside one block prescribe one triangular half of \(M_0\) to be 1 and the other to be the edge values \(c_{pq}\in\mathbf F_3\) of a fixed complete graph. Choose the graph so that every possible vertex assignment \(d_p\in\mathbf F_3\) has an edge with \(c_{pq}=d_p d_q\). Such a graph exists, since random independent uniform edge labels give failure probability at most \(3^b(2/3)^{\binom b2}<1\) for \(b\) sufficiently large, e.g. \(b=8\). This selection precedes the unknown diagonal values. After all candidates and their scalar multipliers have been selected, take an edge for the actual diagonal entries of \(M_0\). Its two-by-two submatrix has determinant zero and rank one. The transposed submatrix has the same property.

Use the product of the two edge multipliers as a single binary choice. The slopes do not depend on other selected multipliers because of the mutual cube conditions. Any collection of \(m\) such choices yields \(m\) independent new classes in each grade. Indeed the kernel of each two-by-two matrix supplies a combination of the \(w_q^i\), and each satisfies all local conditions in \(E_i\) by the acyclicity and the old zero localizations. They even belong to the Selmer group for \(f_j^\vee\) on the fixed submodule \(V_i^*\). The projections are independent by their disjoint nonzero residues.

Conversely, for any new projected class subtract the \(w_q^i\) with its residues. The remaining class is unramified off \(\Sigma\), so it has zero evaluation in local cohomology at every candidate prime by the initial involution choice. Therefore the original residues must obey \(M_i x=0\). The class after subtraction is an old candidate in \(H^1(G_{k,\Sigma},V_i)\). We preserve precisely the old liftability conditions in §5. This shows that the two dimensions increase by **exactly** \(m\) and that the new classes are all from the fixed submodule as claimed.

## 4. Matching growth of \(X_0,X_1\)

One additional prime per binary choice of §3 can be used for simultaneous \(X\) growth. Take \(t=u+1\), \(r_{\rm conn}=u\), so that the branch structures do not change. The common unramified \(T_i\)-condition for the polarization has codimension one and the tame residues lie on a line \(\langle n\rangle\subset T^s\) annihilating \(\operatorname{im}\partial\subset T_s\). Choose the Frobenius such that **every** old \(H^1(G_{k,\Sigma},T_i)\)-class evaluates into this annihilator of \(n\) for both grades. The independence justification is given in §6. It suffices that the old evaluations can be set to zero modulo Kummers of the fixed \(\lambda\)-torsion. The latter evaluate into \(\operatorname{im}\partial\) by their definition.

Poitou–Tate as in §3 gives \(T_i\)-classes \(z_q^i\) with this residue and zero old localizations, unramified elsewhere. At other active polarization sites make their unramified evaluations pair trivially against the designated residues. The forward directions are free as before, now using \(\nu\) in the symplectic group with \(n\) and \((\nu-1)n\) pairing nontrivially and a similitude of multiplier \(-1\) to separate grades. Backward directions follow by reciprocity.

For clarity, the conjugating similitude need fix only the vector \((\nu-1)n\), not also \(n\). At the source itself the needed unramified evaluation is zero by pairing the global class with itself: the local polarization cup is symmetric, all other local terms vanish, and the term at the source is twice the indicated evaluation. The new local Lagrangian with residue line \(n\) demands this same zero evaluation, since the pure tame line through a uniformizer is isotropic. Consequently the resulting classes satisfy the new local conditions. They lift by \((z_q^i,0)\) in \(H_i=T_i\oplus A_i[N]\). By subtracting them and preserving old liftability as in §3 one finds that \(X_i\) has increased by exactly the same \(m\) as \(Y_i\). Between the polarization and branch sites no further cross conditions are needed because the other structure remains unramified. Simultaneous ray choices include all earlier sites.

## 5. Why the number and complexity of the preservation equations stay bounded

There are two stages, growth and neutral variation of the pairing. In both, freeze only the following liftability tests. For each class in **the original** \(H^1(G_{k,\Sigma},T_i)\) and \(H^1(G_{k,\Sigma},V_i)\) ask for a global lift to \(H_i,E_i\) meeting the old local Kummer conditions at \(\Sigma\), unramified outside the enlarged support. At every added site require only unramified projection. By the acyclicity of \(A_i[N]\) the tests are precisely the original ones at zero twist. After growth the same tests continue to work. The local conditions at the growth sites are dealt with explicitly by §§3–4: any possible new residues can be subtracted by the fixed-submodule cocycles, and for any remaining old candidates the new linear conditions are automatic by construction. Later neutral primes keep their projections unramified and the scalar twist ratios are local cubes at all growth sites. Thus **no new tests for new global vectors** enter the polynomial constraints.

The argument of prym-odd-switch.md §4 gives a bounded-degree indicator of these tests, equal to 1 at the empty choice and to zero on failure. More explicitly, lift each fixed residual cocycle by a set-theoretic section to the composite kernel, and list the finitely many possible old local lifts. The obstruction to modifying the global lift with these local data is a relative cochain equation in the \(A_i[N]\) kernel. Include adjustments by lifts of residual local invariants if necessary.

Use the fixed finite filtration by \(F_0,F_1\). At each layer the relative \(H^1,H^2\) have bounded dimension independent of the number of added sites by localization and acyclicity also on the duals. Use linear splittings of residual boundaries, obstruction coordinates and cohomology representatives, extended linearly to the ambient cochain spaces. Branch over the bounded lists of residual \(H^1\)-choices. The twisted actions and the old local transports are cubic scalars with exponents linear in the indicators, and operations on fixed finite groups have bounded polynomial degree in fixed digit coordinates. The linear operations on cochains preserve the degree bound by applying them to polynomial coefficients. Consequently the list of obstruction coordinates has bounded length and degree **depending on the original data only**. Require all coordinates to have their value at the initial choice, including those on unsuccessful branches. Multiplying \(1-f^2\) over the differences \(f\) gives the indicator. Extra fixed-factor tests of the same form may be included if their number and complexity likewise do not depend on the growth. This last proviso matters.

At the growth stage use indicators in \(\{0,1\}\). For arbitrarily many binary choices there is a successful subset of arbitrarily large cardinality. Indeed a nonzero multilinear polynomial of degree \(D\) on the Boolean cube is nonzero on a proportion at least \(2^{-D}\) by induction, while the proportion of any bounded weight tends to zero. Alternatively, take a maximal monomial, set all variables outside its support to 1, and then make the surviving polynomial nonzero. Select enough choices that the resulting \(m\) exceeds the rank thresholds of §8. In the neutral stage use coefficients in \(\mathbf F_3\), allowing either nonzero valuation at every selected prime.

## 6. Evaluating a single polarization row independently

Here are details on the group-theoretic condition used in §§4 and 8. They use the full shear group of §2. Let \(\mathcal T\) be the geometric kernel acting by the shears
\(\operatorname{Hom}(L/N_{\rm aff},T)\)
on the relative extension, over the full geometric symmetric, symplectic and arithmetic linear data. Over the complete residual action including \(\mathcal T\), restrictions of any list of \(T_i\)-valued cocycles are homomorphisms. The only linear dependences among these restrictions come from inflation. For the group without the shear, the central symplectic minus sign annihilates \(H^1\) on \(T_i\).

By inflation-restriction every possible inflated class is therefore determined by its restriction on the shear, an equivariant map \(\mathcal T\to T_i\). By absolute simplicity of the natural symplectic module, this is evaluation at an invariant vector of \(L/N_{\rm aff}\) with the grade sign. Every such vector lies in \(L^0/N_{\rm aff}=V\): subtract an internal transposition; any resulting affine function supported on two letters is zero. Thus the function is constant on each block, of degree zero by divisibility of block sizes by three. Evaluation at this vector is exactly the restriction of the global torsion Kummer from \(C_i[\lambda](k)\), computed by the differential of a lift in \(R_i[\lambda]\). Conversely the full shear moves every nonzero vector above \(V_i\), and the symplectic module has no invariants, so \(R_i[\lambda](k)=0\) under this strong hypothesis. For a weaker shear one needs the corresponding assertion that the only inflations on \(T_i\) are torsion Kummers. The argument requires also that if additional finite data are included their independent geometric part has no new \(T_i\)-quotient.

After dividing out the torsion Kummers the restrictions are therefore linearly independent in each grade. Their joint image is the full direct sum by absolute simplicity, the scalar endomorphism ring, and nonisomorphism of the two grades for the full sign group. The latter follows from the independent cyclotomic multiplier and the scalar centralizer on the symplectic subgroup. The evaluations can be prescribed while preserving any list of \(V_i\)-evaluations and abelian 3-ray data. On the common kernel the latter targets are trivial under the geometric symplectic group. Taking differences under the symplectic minus sign kills them and preserves the full \(T_i\)-image. The same argument, or jet-neutral.md §2, permits variations of the connecting map leaving arbitrary prescribed \(V_i\)-values fixed. For the old evaluation test of §4 set all the independent evaluations to zero and note that the torsion Kummers evaluate into \(\operatorname{im}\partial\); the local \(F_i\)-acyclicity identifies the quotient connecting map with the original one.

## 7. The exact neutral variation on the large free part

Fix the successful growth and write \(X^{\rm old}_i,Y^{\rm old}_i\) for the old subspaces inside the projected groups, and \(X^{\rm add}_i,Y^{\rm add}_i\) for the new directions from §§3–4. The latter have the fixed-submodule lifts specified there. On the old spaces we still divide out torsion and omit the designated marked direction on the \(Y\)-side. Choose fixed complements.

Take neutral primes with \(t=r_{\rm conn}=u\). At each new prime let
\(\partial_q:U^s\overset{\sim}\longrightarrow T_s\)
be the connecting isomorphism. For a valuation \(z_q\bmod3\), the pairing entries with at least one added argument change by
\[
 \boxed{\displaystyle
 \rho_i^{\rm new}(x,y)-\rho_i^{\rm old}(x,y)
 = c_i\sum_q z_q\, B\bigl(\partial_q^{-1}x(s_q),y(s_q)\bigr),}
\]
where the values are unramified coinvariant classes, \(B\) is the branch form and \(c_i\ne0\) is fixed by the grade and conventions. No assertion of this form is needed on the old-by-old submatrix.

For an added \(x\) its lift is \((x,0)\). The composition sequence computing the pairing for \(X\in S_{g_i a_i}\) and \(y\in S_{f_i}\) pulls back along \(T_i\) to
\[
 0\to V_j^*\to D'_j[\lambda]\to T_i\to0.
\]
Indeed \(D'_j[\lambda]\) is exactly the preimage of \(K_i[g_i^0]=T_i\) under \(f_j^0\). The kernel \(V_j^*\) pairs with \(V_i\). The pullback computes the pairing by the ordinary isogeny pairing for \(g_i^0\) and \(f_i\), or directly by its lift formula with the indicated submodule. For the first interpretation note that \(x\) is in \(S_{g_i^0}\): at old places its localization is zero and elsewhere the acyclic identifications give exactly the required condition. For an added \(y\), lift it instead to a class of \(S_{f_i^0}\) on \(V_i^*\) as in §3. Pair this against \(x\in S_{g_i}\) using the sequence
\[
 0\to V_j\to C_j[\lambda]\to T_i\to0.
\]
Both descriptions agree when both vectors were added, by the definition of the image pairing. The point of having these two descriptions is that both middle modules are \(\lambda\)-torsion and remain literally unchanged. There is no unknown lift depending on the twists of \(A[N]\) in either comparison.

The formula is now the calculation in jet-neutral.md §1 in each of the two fixed sequences. To spell it out, take \(m=\partial_q^{-1}x(s_q)\). Under acyclicity it is a rational \(\lambda\)-torsion point on the appropriate local target: in the submodule case \(I^\vee m\in F_i^s=0\). Its polarization Kummer gives the desired \(T_i\) value. A local lift for the new composite is its \(\lambda\)-Kummer class. On a \(\lambda^2\)-division the scalar twist gives inertia equal to a fixed unit times \(z_q m\). The old lift is unramified. Pairing the difference against the unramified other argument gives the formula. The ordinary global cochains are the same for the two twists because the finite sequence is fixed; old local data agree and other unramified local terms contribute zero. In particular there is no dependence on the local unit of the multiplier at a neutral prime.

These linear perturbations span the entire simultaneous matrix spaces on the entries with at least one added argument. Indeed, in one grade and one row prescribe the \(x\)-values so all the other rows in both grades are zero, by §6. For any nonzero vector in the permitted \(Y_i\)-complement choose a detecting Frobenius with a nonzero coinvariant value. The free \(T\)-value in the chosen row now detects it via the connecting isomorphism and the perfect pairing of invariants and coinvariants. Thus the span on that row has zero annihilator and is the entire row space. The choice of \(T\)-evaluations did not change the branch tests. If a ray adjustment is needed, use a balancing neutral prime with all independent row evaluations zero and opposite ray class, under the compatibility hypothesis in §2. Each resulting multiplier is allowed any exponent in \(\mathbf F_3\). Uniform scalar conventions per grade are immaterial for spanning. Choosing finitely many such multipliers gives the required surjective linear map. New primes can be chosen successively avoiding the finite ramification already introduced.

## 8. Extraction without an independence assumption

Retain only the constant-complexity tests of §5 in this last selection. Let \(P(z)\) be their indicator on the neutral multiplier exponents. It has \(P(0)=1\) and degree bounded by \(D\) **independent of** the common growth \(m\). The linear variation in §7 gives an affine surjection from these exponents to both matrix spaces together, omitting the old-by-old entries. Compose with an affine right inverse through \(z=0\). Reduce the resulting nonzero polynomial by \(x^3=x\) on \(\mathbf F_3\). Degree stays at most \(D\).

Take any monomial of maximal total degree. In each of the two square matrices let \(I\) be the old rows together with the rows occurring in this monomial, and \(J\) the old columns together with the columns occurring in it. The counts are at most \(n_i+D\) each, where \(n_i\) is the initial size before adding \(m\) rows and columns. Arrange \(m\ge\max_i n_i+2D\). Then \(|I|+|J|\le n_i+m\) in each matrix. Choose a permutation taking \(I\) outside \(J\). Set all the available entries outside \(I\times J\) to the corresponding permutation entries, separately in the two matrices. All such entries are available because the entire old-by-old block lies inside \(I\times J\).

Every completion of either matrix is invertible: the matrix is the chosen permutation plus a matrix supported on \(I\times J\), and multiplying by the inverse permutation leaves the identity plus a square-zero correction. Meanwhile the chosen monomial coefficient of the indicator survives the specialization, as any other monomial giving the same one would be a strict multiple before specialization. The restricted polynomial is reduced and nonzero, hence nonzero at some remaining input. This gives the desired twist with the preservation tests satisfied. The actual values of the old-by-old entries, even if nonlinear in all the choices, cannot affect the conclusion. Section 1 applies.

## 9. Boundaries of the argument

An initial match of the two sizes in §1, compatible quiet actions in §2, the prescribed geometric shear and the detection of the chosen complement remain hypotheses. In particular the common enlargement does not correct a mismatch between the two original dimensions. Additional conditions involving a growing number of non-acyclic old local tests cannot simply be included in §5. Nor does the exponent bound imply that a sufficiently long lift of the marked class has been achieved. Those are separate arithmetic tasks.


## 10. Keeping the new ordinary polarization tests under control

The added \(X\)'s in §4 are also ordinary polarization Selmer classes, and so can add final \(j\)-tests in jet-prym.md §9. They can be handled by making **both** the full square submatrix of §8 and its added-by-added block invertible. This strengthened extraction has an extra step.

First the old-by-old entries on successful inputs agree with polynomials of uniformly bounded degree in the last neutral choices. Here "old" always means **before growth**, and we allow the polynomial for each entry to be arbitrary on unsuccessful inputs. This claim concerns a fixed number of entries. For each old \(x\), use §5 to choose a lift \(X(z)\) to \(H_i\) with prescribed \(T_i\) projection and with bounded-degree cochain coordinates on successful inputs. Indeed the tests in §5 kept the obstruction coordinates of every branch the same, so choose a single successful branch over the initial twist and its corresponding polynomial lifts over all inputs. The old local matching cochains in the \(A[N]\) term are part of that procedure.

For a fixed old \(y\), use the composition pairing in prym-quotient.md §4, lifting \(X(z)\) through
\[
 0\to V_j^*\to D'_j[\lambda_{C_j} b_j]\to H_i\to0.
\]
All coefficient groups and set-theoretic sections are fixed finite sets with actions modified by scalar cubic characters. The global differential of the chosen lift on successful inputs takes values in the fixed \(V_j^*\). Its cup against \(y\) has uniformly bounded-degree coordinates as a 3-cochain in \(\mu_3\). Fix an \(\mathbf F_3\)-linear primitive operator on 3-boundaries extended linearly to all cochains. Such a primitive is available on successful inputs by \(H^3(k,\mu_3)=0\) for a number field. One can use absolute cochains, including the union of all ramification of the finitely many resulting primitives among the places at which to take invariants. A growing number of summands does not increase the degree of a sum.

At \(\Sigma\) use the transported old lifts and the chosen coboundary corrections. At each added place choose a local Kummer lift of the fixed \(T_i\)-projection in \(D'_j[\lambda]\) for the local scalar twist class, as in §7. There are boundedly many possible local twist classes, determined by valuations and unit coordinates linear in \(z\). The \(A[N]\) component of \(X(z)\) is a local coboundary by acyclicity. Solve for its cobounding point by fixed linear operators on the successive residual layers, or by matching finitely many evaluations for the fixed finite group \(A[N]\) on each local twist class. A bounded number of evaluations suffices since every two possible coboundaries are separated by one group element. Lift this point by a section and add its coboundary to the local lift. At other good places one can take unramified local lifts. Thus the local terms in the finite-module pairing have bounded-degree cochain representatives. Apply linear extensions of the local invariants on 2-cocycles and add. This proves the claim about the old-by-old entries with a degree bound depending on the original data and finite kernel sizes only, regardless of how many sites lie in the pool.

Consequently the preservation indicator \(P\) in §8 may be multiplied by the tests that these old-by-old entries equal their values \(D_i\) at zero neutral input. Use the enlarged uniform degree bound \(D\). In the affine coordinates of §8, write the matrix in either grade as
\[
 \begin{pmatrix}
 D_i(z)&A\\ B&C
 \end{pmatrix},
\]
where \(C\) has the added \(m\) rows and columns. For a maximal monomial of the indicator let \(I,J\) be the **added** rows and columns it touches. Choose \(m\ge2D+\max n_i\). Within \(C\) reserve a disjoint identity block of size \(n_i\) avoiding \(I,J\). On the remaining rows and columns choose a permutation sending \(I\) outside \(J\), leaving \(I\times J\) free. As in §8 this stays invertible under every such free assignment. Its inverse has zero block on \(J\times I\): for the permutation inverse this is the choice of permutation, and inverting the square-zero correction preserves the zero block.

Leave \(A[:,J]\) and \(B[I,:]\) free. On the reserved identity block put \(A=D_i-\mathrm{Id}\) and \(B=\mathrm{Id}\); elsewhere in \(A,B\) use zeros. Then \(AC^{-1}B=D_i-\mathrm{Id}\) independently of all free entries. Every variable of the maximal monomial is still free, so as before there is a successful choice, simultaneously in both grades. Its Schur complement is the identity and \(C\) is invertible as well.

For the application to a final \(j_i\)-lift, one may change a preceding \(d_i\)-lift in the \(Q_i\)-Selmer group by any of the newly added ordinary \(d_i\)-classes from §3. The change in its obstruction against each newly added ordinary \(j_i\)-test is exactly the corresponding entry of \(C\). This follows from adjunction since both displayed lifts are in the fixed submodules \(T_i,V_i^*\), and their images in \(\Sha P_i,\Sha Q_i\) pair by precisely the image pairing. Thus every obstruction against the **added** tests can be eliminated. Old Kummer tests give nothing, and a test with image \(I\theta\) still gives zero when the adjusted lift maps by the preceding chain to the same \(j_0\tau\), by the alternating-form calculation of jet-prym.md §9. Such a change does not affect that projection, since the new \(d_i\)-class maps to zero by \(d_i\). Old non-Kummer tests outside that calculation require additional control.

For completeness the ordinary polarization group acquires no unexplained new classes beyond the chosen ones if the old evaluations in §4 obey the stated annihilation. Subtract the \(T\)-classes \(z_q^i\) to remove all new residues. What remains is unramified off the original \(\Sigma\) and satisfies the original ordinary local conditions, since the subtracted classes have zero restrictions at \(\Sigma\). The analogous assertion holds for the original \(d\)-groups if the old \(U\)-cocycles are included in the involution choices of §3. These are fixed finite lists and their fields over the branch group are 3-extensions.

