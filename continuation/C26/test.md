# The ray tests at the first increase from two to three

This is a calculation in the framework of higher.md, clean.md and transfer.md. Use C10/primary.md §§9–10 with the full separated assignment probes as there. Assume full block monodromy as in C10/splitcurve.md. Denote the two-layer class in that family by $X_2$ and its successful primary specialization by the input zero, after a rational coordinate change. The first mark is fixed. All congruences below are through two layers unless stated otherwise. A simultaneous sign change of the angular convention merely changes the corresponding signs of the comparison operators.

## 1. Descent to the primary family

For $n=2$ use the preparatory deformation of clean.md and add a normalized angular class in the bottom layer, with coefficients $m_i\in M$. Call the new family class $X'_2$. In each following deformation, including the Chern-class step, keep a separated probe at which all the old roots, assigned residue fields and primitive coordinates are split, the old roots and derivative values are units with distinct reductions and the parameter $s$ has valuation one modulo three. Use all possible individual labelled replacements on the primitive clusters. This is precisely the auxiliary choice of C10/splitcurve.md §7. One may keep a previous probe when moving by retaining its single linear local factor; the later test arguments work over the previous **field of constants enlarged to the final field**, and then descend the comparison by the retained field properties, not by assuming the eventual boundary fields remain split at old probes.

At any such probe, for the angular coefficients $\ell_i$ of a test, the inertia vector of (1) in transfer.md at a boundary root is the sum of its cluster's coefficients. Indeed the normalized linear factors at another root have valuation one modulo three precisely in that cluster. The derivative of the old action is unramified and the subtracting term includes the scalar sum with the root coefficient repeated the entire cluster size, which is zero modulo three. All cluster sizes are divisible by three. An affine change sending the base to zero is harmless, choosing all relevant constants units and working with normalized factors. If the test comes from a single character as in (2), the cluster sums are identical for all roots.

At the Chern step comparison of two assignments differing only at one old root shows the coefficients descend to the previous labels. The equality of the regularized angular character with the common character descends as well: it holds after extending by the field of a point of a symmetric block, with no additive subextension, so the two additive characters already agree. At the deformation killing the regularized classes of $X'_2$, the same argument descends the coefficients. Here, however, the character identity initially descends only to the extension cut out by the regularized class $d_a$ of $X'_2$ at the corresponding preparatory root. Consequently at each preparatory root one has
$$
               r_{\ell,a}-\nu=P_a d_a                            \tag{5}
$$
over its field, for some linear map $P_a:M\to M$ in the common coordinate convention. The actual coefficient modules on both sides are $M\chi$, and the old root field contains the line field. This follows by factoring the difference through the image of the homomorphism $d_a$. It uses no disjointness between the different regularized classes.

At the preparatory probe, the inertia of $d_a$ is $\sum m_i$ on its cluster, even if its own coefficient is nonzero. Indeed the old regularization is unramified at this good split probe. The angular correction has regularized inertia $\sum_i(m_i-m_a)$ from that cluster, the repeated term vanishing by the cluster size. This follows by subtracting the scalar coboundary at the new root exactly as in (1). In particular the five independent differences of clean.md, with the label of the tested root held fixed, show that $d_a$ is surjective for **each** preparatory root, so that $P_a$ is uniquely defined and transports by conjugation.

Fix a label $a$ over a given old root in (5), and vary just the label over another old root in its cluster. Comparison of the inertias gives
$$
             \ell_i-\ell'_i=P_a(m_i-m'_i).
$$
This equation holds for every pair of labels at that second root. Their coefficient differences span the full module. Any two fixed labels, even above different old roots, can be compared using a third old root. Thus all $P_a$ are the same $P\in\operatorname{End}_G(M)$ and the coefficients $\ell_i-Pm_i$ descend to the primary parameter line. By the identical, linear regularization formula for angular bottom classes in (1), (5) descends to
$$
              r_{\ell^{\rm old},a}-\nu=P d_a^{\rm old}           \tag{6}
$$
over the primary root field after adjoining $L$. Here the absence of an additive subextension over that field for each preparatory block was arranged in clean.md §1. The symbol $d^{\rm old}$ denotes the regularization of the unmodified primary class.

## 2. The primary separated probe

Use the original nine-root probe enlarged to include all assignments, as in C10/primary.md §9. At the good separated prime the old constant cochain in (7) there is unramified. On the split completion the literal mark is zero. With the sign in (7), its geometric bottom coefficients are $-m_i^0$, with $m_i^0=x(g_i)+g_i p$, $p=z_0^*$. Hence the inertia of $d^{\rm old}$ on a full cluster of nine is $-\sum_i m_i^0$. The identity (6) implies that
$$
                      \ell^{\rm old}_i+P m_i^0
$$
is independent of the assigned label lifting a fixed original boundary point. At the reference point its stabilizer is $H_0=Z\rtimes S$, with $S$ the sign group and $Z$ the center. Thus for all $h\in H_0$ one has
$$
               (h-1)(\ell^{\rm old}+Pp)=-P x(h).              \tag{7}
$$
The endomorphism algebra consists of scalars and lower maps from the upper plane commuting with the signs, by notes/h3-twosigns §1. Taking a nonidentity central element in (7) kills the scalar part of $P$ since every coboundary is lower and $x$ has nonzero middle. Taking the sign complement then gives $\ell^{\rm old}=-Pp$, since the mark vanishes on that complement and $M^S=0$.

It follows that the ray annihilator has dimension **at most two**. The two possible operators are spanned by
$$
                       P_1=w_1w_1^\dagger,
             \qquad P_B=w_2w_2^\dagger+w_3w_3^\dagger .
$$
Indeed in the lower basis $u,z_0$ they are independent diagonal maps from the upper plane, since the latter has nonzero $z_0z_0^\dagger$ coefficient. For either candidate the full coefficient on a preparatory root is the old $-g_i Pp$ plus $P m_i$.

## 3. Converting the common character into the old local condition

Suppose (2) of transfer.md holds with $\nu$ the restriction of a global class $v\in H^1(k,M\chi)$. In §2 of that note choose the columns at the split error places to cancel the local correction $y_0$ there exactly. The obstruction against this test, up to sign, is
$$
                      \sum_{v_0\in S_0}
                         \operatorname{inv}_{v_0}
                           \langle a_{v_0}\cup v_{v_0}\rangle,    \tag{8}
$$
where $S_0$ is the original protected set before the split errors, and $a_{v_0}$ are the local Kummer corrections to the base length-three lift at those places. In fact the selected new primes can avoid all ramification of $v$, and the invariant in (4) is the ordinary local cup with this class at a split transfer prime. Reciprocity with the total additive correction $y$ gives (8), since its values at the split errors are zero. One can include any newly relevant ramification of $v$ among the original protected places since the candidate characters below are fixed before selecting the corrections.

This is useful also if $v$ is not in the corresponding first Selmer group. In that case the sum can be varied arbitrarily by changing a local Kummer lift at the offending place, by local duality. Such a change has no effect on the inflated Poitou constraints of higher.md §4 for $n=2$, since their dual group is zero.

## 4. The exchanged-pair obstruction vanishes

Write $p_B$ for the two primitive adjoints and $i_B$ for their polarized adjoint, so that $P_B=i_Bp_B$. Write $Z_{B,2}$ for the length-two Kummer of the actual pair points, using their literal first-division choices. Consider
$$
                      W=(p_B X'_2-Z_{B,2})/\lambda .
$$
This is an ordinary opposite pair cocycle over the parameter curve, with its twist independent first module. Its bottom image $i_B W$ has angular coefficients exactly those just computed for $P_B$. Indeed on the primary curve the actual pair centers at the boundary are $p_Bx(g_i)$, without the additional $p$-shift, as in C10/primary.md §10. Subtracting leaves $-g_iP_Bp$, then the preparatory correction adds $P_B m_i$. On a rational parameter line the difference between $i_BW$ and the normalized angular class is pulled back from the ground field by unramifiedness at every geometric point. This constant is $i_BW(0)$.

After the regularized splitting the angular regularization of this whole class is zero. To see this locally, both $X'_2$ and the actual two-layer pair Kummer are coboundaries at a split boundary, the former by construction and the latter by the deep formal point argument of C10/primary.md §10. Their difference divided by $\lambda$ is precisely a first-kernel Kummer of a torsion point, which has zero regularization in (1) by its own scalar derivative. The maps $i_B,p_B$ commute with the indicated actions. Thus the common character is the restriction of $-i_BW(0)$, up to the global signed convention. It is unique by the clean-root condition.

The sum (8) against this latter class vanishes. In the specialization at zero take the global length-three lift $Y$ and the actual pair length-three Kummer $Z_{B,3}$. Then
$$
                        (p_BY-Z_{B,3})/\lambda
$$
is a global length-two lift of $W(0)$ on the opposite pair. Likewise using the local Kummer lifts of $X'_2(0)$ gives local length-two Kummer lifts of $W(0)$ by the bottom exactness of Kummer. Their differences are $\lambda p_Ba_{v_0}$. Pair the global lift with itself through multiplication by three and subtract the local Kummer self-pairings. As in higher.md §4 the bottom-bottom term vanishes and the two cross terms agree, so that $\sum\operatorname{inv}\langle p_Ba_{v_0}\cup W(0)\rangle=0$. Adjointness gives the desired assertion. This works for every permissible local choice in (8).

## 5. The remaining distinguished projection

For $P_1$, the old affine shift vanishes because $p$ annihilates $u$. In (6) the common character is the negative of the distinguished regularized reading, which is a common nonzero multiple of $u y_-$ by C10/primary.md §10. The two-layer scalar of the unmodified primary family is used here. Thus the remaining target is (8) with the class $u y_-$. This class is not generally forced to be Selmer. For example at any active pole with $p\equiv4,7\pmod9$ the prescribed unramified reading of $y_-$ is nonzero, and $u$ is independent of the unramified good line in the lower inverse condition of C10/twosign.md §1. All local degrees used at this place can be taken prime to three or with an unchanged copy in the moving steps. The old adjustment of §3 then forces (8) to vanish, with no effect on the exchanged-pair obstruction.

Consequently these arguments together give a length-three Selmer specialization under the assumptions and retained probe and monodromy conditions above **when at least one such pole exists**. If $u y_-$ is Selmer, the last sum is still to be handled. It equals, up to a common normalization, the ordinary primary pairing of $W(0)$ with its diagonal signed component on the exchanged pair whenever that component lies in the opposite product Selmer. This follows by the same divided pair lift of §4, pairing against this component instead of against $W(0)$.
