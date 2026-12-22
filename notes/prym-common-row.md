# Common Prym rows and the local cross matrix

Working calculation, 21 December 2026. Use [prym-243.md](prym-243.md), [prym-secondary-lower.md](prym-secondary-lower.md) and [prym-secondary-mixed.md](prym-secondary-mixed.md). This note joins their variation calculations under explicit mobile-image and Frobenius assumptions. It does not supply geometric monodromy, prove all compensators mobile, or bound the higher radical.

## 1. One common primary row

Take \(P_0\) the marked Prym, \(Q_0=P_0^\vee\), \(j_0:P_0\to Q_0\), \(d_0:Q_0\to P_1\), \(d_0j_0=\lambda_0\), and opposite quadratic twist in grade 1. Thus in the mixed-pairing note \(P=P_1\) and \(P^\chi=P_0\). Write \(I_i:A_i\to P_i\) for the fixed principally polarized sixfold, \(r_i=I_i^\vee j_i\), \(r_iI_i=N\). Require all kernel identifications and rotation compatibilities of the cited notes. Put \(F_i=A_i[\lambda_i]\), \(U_i=Q_i[d_i]\), \(W_i=P_i[\lambda_i]\). The marked class and fixed-factor cocycle satisfy
\[
 \tau\in S_{\lambda_0:P_0\to P_1},\qquad
 \theta=r_0\tau=(c,b)\in S_{\lambda_0:A_0\to A_1}.
\]
Let \(S_L\) be the inverse image of \(S_{d_0}\) in \(H^1(k,F_0)\) via \(j_0 I_0\). It contains the ordinary sixfold Selmer group \(S_A=S_{\lambda_0:A_0\to A_1}\). For any \(w\in S_{\lambda_0:P_0\to P_1}\) and \(\alpha\in S_L\) define
\[
 C(w,\alpha)=\langle[w],[j_0 I_0\alpha]\rangle_{P_0,Q_0},
 \qquad \beta=r_0 w\in S_A .
\]
The brackets denote Tate–Shafarevich classes. On \(S_A\) this row is exactly the ordinary sixfold pairing of \(\beta\) with \(\alpha\), by adjunction. The two classes \((c,0),(0,b)\) map to zero individually in \(H^1(k,U_0)\) by the two invariant quadratic functions on the branch labels. Thus \(C\) vanishes on their span, including when neither belongs to \(S_A\).

For the [finite-module pairing](https://arxiv.org/pdf/2103.08530) lift the second argument through
\[
 0\longrightarrow Q_1[\lambda_1]\longrightarrow
 Q_1[d_0\lambda_1]\xrightarrow{\lambda_1} Q_0[d_0]\longrightarrow0.
\]
Its left term has Cartier dual \(P_0[\lambda_0]\). Use a global cochain lift \(j_1 I_1 h\) with \(h\in C^1(k,A_1[3])\) lifting \(\alpha\) by \(\lambda_1\). Local Kummer lifts are taken on \(Q_1\), where they exist by definition of \(S_L\). No local solubility of \(\alpha\) on \(A_0\) is required.

Let \(B\) be the symmetric nondegenerate residual form on \(F_0\) obtained by untwisting the value of the isogeny pairing. Adjunction identifies the restricted pairing against \(w\) with pairing against \(r_0 w=\beta\). The class \(B(\alpha\cup\beta)\in H^2(k,\mathbf F_3)\) is zero. Over \(k(\mu_3)\) both grades agree and this is the cup of the \(d_0\)-Kummer class \(j_0 I_0\alpha\) with the opposite \(d\)-Kummer class \(j_0w\) by the branch form. Those classes are everywhere locally complementary. Apply the Brauer invariant theorem there and restriction-corestriction. Fix continuous primitives
\[
 d v_{\alpha,\beta}=B(\alpha\cup\beta)
\]
bilinearly on the chosen cocycle spaces.

Take a good prime \(q\) with \(\epsilon=-1,\chi=1\), trivial line element, a fixed branch letter and \(t=r_{\rm conn}=u\) in the notation of prym.md §3. On \(F_i\) the action is \(-1\), hence \(H^1(k_q,F_i)=0\). All four \(j,d\) structures persist under a cubic twist of nonzero valuation there by the local table, as do the sixfold structures. To preserve the specific \(w\), require \(w\) locally zero or check its new Kummer condition separately. Normalize \(\alpha,\beta\) by coboundaries to vanish at the prescribed Frobenius \(s\), using \(s-1\) invertible on \(F_0\). Any change of \(\beta\) by a coboundary can be matched on \(w\) by the surjection \(r_0:W_0\to F_0\). Take \(h\) by a section at zero and exclude all ramification of the finite cochains. Thus \(\alpha,\beta,h\) vanish literally at \(q\).

For a cubic multiplier with Kummer character \(a\), trivial locally at all protected old places, valuation \(n\ne0\bmod3\) at \(q\) and valuation zero modulo three elsewhere, primary comparison gives
\[
 C^{\rm new}(w,\alpha)-C^{\rm old}(w,\alpha)
       =c\,n\, v_{\alpha,\beta}(\operatorname{Frob}_q),\qquad c\in\mathbf F_3^\times .
\]
Indeed the change of differential of \(h\) is a fixed nonzero multiple of \(a\cup\alpha\) in \(F_1\), since \(\zeta^a=1+c'\lambda a\bmod\lambda^2\) with \(c'\ne0\). Thus after pairing with \(w\), a primitive for the change of the global three-cochain is \(-c'a\cup v_{\alpha,\beta}\) up to uniform sign. At old places use identical local Kummer lifts. At \(q\) the global lift vanishes and one takes the zero local lift of the second argument. Elsewhere unramified local terms have zero invariant. The ambiguity of the global primitive contributes zero by reciprocity. Equivalently compute over the cyclotomic extension, where both primes over \(q\) give equal contributions, then divide by the extension degree.

## 2. Freedom on the full Weyl group for the marked row

Assume the residual affine group and independence of prym-243.md. Let \(H\) be the kernel of all the quiet data on \(W,\tau\), the branch and linear data and signs. Require that the additional kernel over the branch and linear data has no quotient contributing to a homomorphism to \(F_0\), as for the full symplectic group and the allowed natural translation modules. The ray condition for the new prime can be taken trivial in the exponent-three ray quotient prescribing local cubes at all old places. The indicated base prescription is compatible under these hypotheses since the quiet group has no quotient of order three.

Take \(h\in H\) and \(h'\) acting trivially on the linear data but with arbitrary \(\theta(h')\). Multiply the chosen Frobenius by \([h,h']\). This preserves the quiet data, abelian ray conditions and all old cocycle values on the linear modules. The primitive changes by
\[
 \pm B\bigl(\alpha(h),\theta(h')\bigr).
\]
Indeed on the common linear kernel the two cocycles are homomorphisms, and the defining equation of the primitive on a commutator gives the antisymmetrization, with \(\theta(h)=0\).

A linear combination annihilating all variations must vanish on \(H\) by surjectivity of \(\theta\) and the perfect residual form. Thus it inflates from the quiet group. The independence hypothesis, then absence of a 3-quotient on the product of symmetric groups, give inflation from \(C\rtimes G_0\) in the notation of prym-243.md. Since \(\epsilon\) acts centrally by \(-1\) on \(F_0\) on the linear group, \(H^1(G_0,F_0)=0\). Restriction to the translation subgroup identifies the possible classes as \(L\theta\) with \(L:F_0\to F_0\) equivariant. For the full independent Weyl group these maps are diagonal on the two summands. The corresponding classes map to zero in \(H^1(k,U_0)\).

Consequently products of commutators can prescribe the row arbitrarily on the quotient by those two components. In particular one can make both the \(P\)-row on all lower classes and the \(A\)-row on all ordinary classes zero by a single twist. An offset at the original Frobenius is harmless since the row is identically zero on the exceptional classes. This needs no section of the lift of the entire symmetry group.

## 3. The fixed cross matrix when the upper projection is zero

Drop grade 0 from notation. At each place put
\[
 G_v^P=\ker(H^1(k_v,A)\to H^1(k_v,P)),\qquad
 G_v^Q=\ker(H^1(k_v,A)\to H^1(k_v,Q)),\qquad
 E_v=G_v^Q[\lambda].
\]
These finite kernels are killed by \(N\). Assume the opposite ordinary sixfold Selmer group is zero. Then \(S_L/S_A\simeq E=\bigoplus_v E_v\) by the Kummer sequence, the local description of \(L\) and Poitou–Tate. Similarly if the opposite enlarged lower Selmer group vanishes and \(Z=S_{(L')^\perp}\), then \(S_A/Z\simeq\bigoplus_v(G_{1,v}^Q[\lambda])^*\). Here the star on a group denotes the finite Pontryagin dual.

For \(w\) as in §1 with \(\beta=0\) choose a representative with \(rw=0\) literally. For each \(v\) choose \(p_v\in P(\bar k_v)\) with \(d p_v=w_v\). Thus \(r p_v\in A(k_v)\) and the class of \(r p_v\) modulo \(rP(k_v)\) is independent of the choice of \(p_v\).

Using the local duality pairing of \(H^1(k_v,A)\) with \(A(k_v)\) via the principal polarization, one has, up to a single common sign convention,
\[
 \boxed{\displaystyle C(w,\alpha)=\sum_v\langle [\alpha_v],r p_v\rangle_v.}
\]
To prove this, lift the first argument instead through
\[
 0\to Q_1[d_1]\to Q_1[\lambda_0d_1]\xrightarrow{d_1}P_0[\lambda_0]\to0.
\]
The left dual is \(Q_0[d_0]\). Take the global lift \(\widetilde w\) in \(D'_1=\ker I_1^\vee\) via the isogeny \(D'_1\to K_0=\ker r_0\), assuming these kernels connected up to prime-to-three components as in image.md. Its differential pairs to zero identically with \(jI\alpha\), by adjunction through \(I_1^\vee\). For a local lift take the coboundary of \(y_v\) with \(d_1 y_v=p_v\). Its difference from the global lift has \(I_1^\vee\)-image equal up to sign to the \(\lambda_1\)-Kummer cocycle of \(r p_v\), since \(\lambda_1 I_1^\vee y_v=r p_v\). The local term is precisely the displayed Tate pairing by naturality of the kernel pairings. This proves the identity without requiring \(w\) to lift everywhere locally to a trivial class on \(K_0\).

Suppose \(j w\) is the lower class of \(\gamma\in S_L\). Change by a coboundary if needed to write \(w=I\gamma+t\), \(t\in Z^1(k,T)\). Then \(rw=0\) since \(N\) kills \(F\). For each place define
\[
 D_v:E_v\longrightarrow H^1(k_v,T)/L_{j,v}
\]
by lifting \(-I[\gamma_v]\) via \(T\) in local cohomology of \(P\). This is well defined by the \(j\)-Kummer sequence, with kernel \(G_v^P[\lambda]\). The global \(t\) solves precisely the congruences \(t_v\bmod L_{j,v}=D_v[\gamma_v]\).

For an explicit formula choose local \(u_\gamma\) with \(d u_\gamma=jI\gamma_v\) and \(p^0_\gamma\) with \(j p^0_\gamma=u_\gamma\). Then \(t_\gamma^0=d p_\gamma^0-I\gamma_v\) represents \(D_v[\gamma_v]\). Let \(Y_v\in Q(k_v)/jP(k_v)\) be determined by
\[
 \partial_j Y_v=t_v-t_\gamma^0 .
\]
One can choose \(p_v\) as \(p_\gamma^0\) plus a lift of \(Y_v\) via \(j\), with a correction in \(T\) for a coboundary. Hence
\[
 C(I\gamma+t,\alpha)=\sum_v\langle [\alpha_v],I^\vee u_\gamma\rangle_v
                  +\sum_v\langle [\alpha_v],I^\vee Y_v\rangle_v .
\]
The second sum factors in its first variable through \(D_v[\alpha_v]\), since its term is the pairing of \(I[\alpha_v]\) with \(Y_v\). Equivalently it is, with the relevant sign, the local \(T\)-pairing of \(D_v[\alpha_v]\) with \(t_v-t_\gamma^0\). This identifies the part depending on a global solution of the \(T\)-congruences precisely.

Assume that all lower classes have such lifts and that the global \(j\)-Selmer group consists of classes mapping to zero on \(\Sha P\). Then this defines an alternating form on \(E\): independence of the correcting \(t\) follows by the second assumption, and alternatingness by the polarization and \(j(I\alpha+t')=jI\alpha\). Classes from \(S_A\) pair to zero in both slots by §1. The class of either component of \(\theta\) in \(E\) is in the radical. On \(\ker D=\bigoplus_v G_v^P[\lambda]\) one can take \(t=0\). In that case \(I\gamma_v=d p_\gamma^0\) locally, and the entry against every \(\alpha\) is the direct local sum with no global correction. More precisely the radical intersected with this kernel is the direct sum of the local kernels
\[
 G_v^P[\lambda]\longrightarrow (G_v^Q[\lambda])^*,
 \qquad [\gamma_v]\longmapsto
       \bigl([\alpha_v]\mapsto\langle[\alpha_v],r p_\gamma^0\rangle_v\bigr).
\]

There is a useful intrinsic description of this kernel. Set
\[
 H_v=\ker\bigl(H^1(k_v,A_0)\to
        H^1(k_v,(Q_0/j_0I_0 F_0)^\vee)\bigr)
\]
as in prym-quotient.md §2. Then for the lower alternating form \(\Omega\) just obtained
\[
 \boxed{\displaystyle
  \operatorname{rad}\Omega\ \cap\bigoplus_v G_v^P[\lambda]
      =\bigoplus_v H_v[\lambda].}
\]
Indeed use a vector \(\gamma\) in the indicated \(G^P\)-sum as the second argument of the displayed formula with \(\alpha,\gamma\) interchanged. All \(Y_v\)-terms vanish. What remains pairs \([\gamma_v]\) against \(I^\vee u_\alpha\), precisely the obstruction \(\xi_v(\alpha)\) of prym-quotient.md §2. Replacing a local lift of \([\alpha_v]\) by an ordinary Kummer changes this obstruction by \((N/\lambda)M\) modulo \(I^\vee Q(k_v)\), annihilating \(G_v^P[\lambda]\) by skew adjointness and \(3\mid N\). The obstruction on the entire local lower condition has image the dual of \(G_v^P/H_v\), by local Tate duality. Since \(S_L\) projects onto \(E\), the asserted direct-sum formula follows. In particular the fixed radical contains \(\bigoplus_v(\lambda_1 G_{1,v}^Q)[\lambda_0]\). No invertibility away from this subspace is asserted.

## 4. A quiet Frobenius for moving compensators

Now assume all hypotheses of the two secondary notes, including \(9\mid N\). Write \(Y_i\), \(1\le i\le m\), for the pure lifts in \(P_1[3]\) with \(\lambda_1Y_i=I_0\alpha_i\) and \(r_1Y_i=0\). Here \(i\) indexes classes, not grades. Assume \(Y_0\) is a lift of \(\tau\). Write \(m_i\) for the pure compensator cocycles in \(M=F^\perp/F\), with the indicated twist. Suppose their joint restriction to the kernel of the branch and linear action has no nonzero linear combination with all values block-constant modulo \(N_{\rm aff}\), the space of affine functions of labels. This is the mobile-image condition.

Their joint image then contains the direct power, one copy per class, of the span of within-block differences in \(M\). To see this, the vectors of coordinate differences at two letters of one block, as the pair and the kernel element vary, span \(\mathbf F_3^m\) by the mobile-image assumption. Subtracting a transposition translate isolates that vector times the corresponding difference of two letters. Conjugating by the internal symmetric groups and the transitive action on blocks proves the claim. These differences lie in \(F^\perp\) and the form on their span is nonzero. This argument can also impose vanishing of every auxiliary cocycle through linear modules, including the \(\alpha_i\), since an internal transposition acts trivially there. Restriction further to the kernel of \((T,W,\tau)\) preserves this image under the perfect-kernel independence hypothesis: a common quotient of a perfect group and an additive group is trivial. Explicitly this hypothesis holds for the full symplectic group with a kernel which is a sum of natural translation modules. A quotient acting by part of those translations suffices if it still allows the quiet Frobenius below.

Start on the branch and linear group with the involution \(\chi=+1,\epsilon=-1\), trivial line element, permuting labels by negation with the origin fixed. Choose its internal lifts of order dividing two so a letter over the origin is fixed. We require this prescription to admit \(t=r_{\rm conn}=u\) by the independent symplectic and translation choices, and the marked class to be cohomologically zero there. This is a geometric dimension and monodromy hypothesis. The extension adding the values of the \(m_i\), the linear-module cocycles, the old primary primitives on those modules and the exponent-three ray data over the splitting field \(L\) of the pure \(\alpha_i\) and the fixed-factor action has 3-group kernel over the given branch data. For primitives this follows by restriction to the kernel of the cocycles in their defining cup. Take an order-two lift there by Sylow, with the modulus for the ray condition stable under conjugacy.

The perfect-kernel independence permits adjoining the desired action on \((T,W,\tau)\) to this lift, since a 3-group and a perfect group have no common nontrivial quotient. Denote the simultaneous prescription by \(s\). It need have order two only on the first data. On \(L\) it has order two since its action on \(F\) is \(-1\). Therefore the prime of \(L\) over a Chebotarev prime of \(s\) obtained from this embedding is trivial in the required exponent-three ray quotient, by taking the square. Normalize the linear cocycles to vanish at this lift. The primitives for products of such normalized cocycles then have value zero at the involution. To avoid any choice of quotient here, one can first normalize the cocycles on the involution of their finite quotient and then include the new primitives among the 3-group extensions before taking a further order-two lift.

The pure \(Y_i\) can be normalized to vanish at \(s\), keeping their top projections equal on the nose to \(I_0\alpha_i\) and keeping \(r_1Y_i=0\). Indeed \(Y_i(s)\in W_1\cap\ker r_1\). The projection to \(M\) is a coboundary on this cyclic action by the involution lift. Subtract a coboundary lifted through \(W_1\cap\ker r_1\to M\). The remaining image under \(j_1\) lies in \(F_1\) and can be killed by subtracting a coboundary in \(I_1F_1\), since \(s-1\) is invertible there. The remaining value lies in \(T_1\). Since \((W_1)_s\to(U_1)_s\) is an isomorphism by \(t=r_{\rm conn}=u\), it is \((s-1)w\) for \(w\in W_1\). Necessarily \(r_1w=0\) since \(F_1^s=0\). This proves the required normalization. The normalizations change none of the mobile-image test values on the common kernel.

## 5. Prescribing both secondary pieces in succession

Assume the pure labels \(\alpha_i\) are independent modulo self-adjoint \(L\theta\) as in prym-secondary-mixed.md §1. Assume the primary obstructions to the marked 3-Selmer lift are tested by the classes protected in §4, e.g. \(S_{j_1}=0\) and \(S_{d_0}\) generated by the marked projection and lower classes. Assume also the other support and normalization hypotheses of the two secondary calculations.

First prescribe the entire pure–pure alternating submatrix by the single norm-prime variation of prym-secondary-lower.md §§3–5. Its required commutators are available by §4: use two elements of the kernel of all the branch, linear, \(\alpha_i\), \((T,W,\tau)\) data with mobile values isolating the desired pair. On this subgroup the \(Y_i\) are additive because they have values in \(W_1\) and the action there is trivial. The commutator kills those cocycles and every protected primary primitive whose defining factors vanish there. It preserves the ray condition over \(L\) by abelianity. The changed value of the primitive for the pure compensator cup at the squared Frobenius is twice the antisymmetric evaluation of the two mobile vectors, as in the cited proof. Therefore the pure alternating submatrix is arbitrary. All old protected primary rows persist since their primitives are zero at the lift. In particular the marked class still has a 3-Selmer lift by the primary radical criterion. The transported pure classes have **the same** \(m_i\): the corrections are in \(I_1F_1\).

Now run the three-axis construction of prym-secondary-mixed.md on the resulting twist. Include all the pure primitives \(g_{ij}\) of prym-secondary-lower.md in the common fixed data for the two members of each arm. This does not require their values to be zero, only equality at those two members of the pair. The order-two condition for each new base lift is needed only on the data preceding the symplectic choices in §4. Further arbitrary lifts to the \(g_{ij}\) are allowed. The required ray equality over \(L\) follows by taking the square of the common lift. The perturbations by fourth commutators preserve every \(g_{ij}\): both inner commutators fix the initial data and have zero \(m_i\)-values. Thus their commutator has zero primitive value by the formula for \(d g_{ij}\).

Over a product of arms the pure correction cochains add and the \(m_i\) do not change. The pure–pure comparison of prym-secondary-lower.md §4 therefore gives the sum of the single-prime variations. In each arm the two Frobenius evaluations agree and the two valuations are opposite, so the sum is zero. The mixed calculation consequently varies the entire marked–pure row arbitrarily while keeping the prescribed pure–pure matrix. This uses the independence and counting argument of prym-secondary-mixed.md §§3–6, including all of its hypotheses on the passive primes. No conclusion about nonmobile pure lifts or a larger upper subspace follows from this simultaneous calculation.

A final caution concerns the exponent. Vanishing of the opposite \(\lambda\)-Selmer group does not by itself imply that the marked Tate–Shafarevich group is killed by \(\lambda\). At the level of paired finite groups one can take \((\mathbf Z/9)^2\) and \((\mathbf Z/3)^2\) with the standard alternating perfect pairings into \(\mathbf Q/\mathbf Z\), and opposite maps reduction and multiplication by \(-3\). They are negative adjoints, compose to \(-3\), and the map from the smaller group is injective. The primary radical on the kernel in the larger group is nevertheless nonzero.

