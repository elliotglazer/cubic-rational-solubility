# The secondary pairing on lifts of pure lower Prym classes

Working note for independent audit, 21 December 2026. This treats a residual piece of the degree-243 argument. It gives a conditional variation lemma and a criterion for a residual class to have to acquire a mobile compensator. It does **not** verify the independence hypotheses, the existence of the necessary initial Selmer configuration or control of the marked class.

## 1. Conventions

We use [prym.md](prym.md), [prym-affine.md](prym-affine.md) and [prym-243.md](prym-243.md). Twist all objects if necessary so that the following calculation uses \(P\), not \(P^\chi\), as source. Write \(j:P\to Q=P^\vee\) for the polarization, \(\sigma\) for a primitive deck generator over \(\mu_3\), and \(\lambda=\sigma-\sigma^2:P\to P^\chi\), with \(\lambda^\chi\lambda=-3\). Set
\[
 W=P[\lambda],\qquad U=jW,\qquad T=\ker j\subset W.
\]
Thus \(0\to T\to W\to U\to0\) is the branch kernel sequence. There is a symmetric nondegenerate \(\mathbf F_3\)-pairing \(B\) on \(U\) characterized up to a common sign by
\[
 B(jx,jy)=e_{3,j}(v,y),\qquad \lambda v=x,\quad x,y\in W.
\]
Here and below we suppress the cyclotomic twist in a geometric formula, identifying it by the chosen \(\zeta_3\), and use additive Weil pairings \(e_{n,j}(s,t)=e_n(s,jt)\). The two occurrences of the cyclotomic character (the inverse of \(\lambda\), and values in \(\mu_3\)) cancel in \(B\). To see the formula is independent of choices, note that \(W=\lambda P[3]\) geometrically, so \(e_{3,j}\) vanishes on \(W\times W\) by skew adjointness. The expression is symmetric by the same skew adjointness and alternating Weil pairing. Its right radical on \(W\) is exactly \(T\), by perfect duality between \(P[3]\) and \(Q[3]\). This agrees with the ordinary symmetric form used for the branch condition (up to the convention for inversion).

Use a principally polarized CM subvariety with maps
\[
 I:A\longrightarrow P,\qquad r=I^\vee j:P\longrightarrow A,\qquad
 r I=[N].
\]
The map \(I\) intertwines rotations. Assume \(I,jI\) injective on 3-primary torsion and \(9\mid N\). The latter divisibility is natural for lifted slices: on passing to a pullback curve the degree multiplies by 243, while dividing all root maps by \(\lambda\) costs a factor of three. One should verify the actual polarization for the chosen slice. The argument also works whenever \(rI\) is an isogeny killing \(A[9]\). Since \(jI\) has kernel of order prime to three, its dual \(r\) has connected kernel up to a prime-to-three component group. In particular every 3-primary element of \(\ker r\) is divisible by 3 within that kernel over an algebraic closure.

Write \(F_A=A[\lambda]\), \(F=jI F_A\subset U\). The image is isotropic by \(3\mid N\). For \(w\in W\), \(jw\in F^\perp\) if and only if \(rw=0\). Indeed the formula for \(B\) reduces this test to the nondegenerate symmetric form on the \(\lambda\)-kernel of the principally polarized \(A\), since a division of \(Ix\) may be taken in \(I A[3]\). Put \(M=F^\perp/F\).

## 2. The compensators

Suppose that \(Y_i\in Z^1(k,P[3])\) represent classes in the 3-Selmer group, with
\[
 \lambda Y_i=I^\chi\alpha_i,\qquad
 \alpha_i\in Z^1(k,F_A^\chi),\qquad rY_i=0
 \tag{1}
\]
as cochains. The last condition can be arranged if \(rY_i\) vanishes in \(H^1(k,F_A)\). For example if the ordinary \(\lambda\)-Selmer group of \(A\) is zero, \(rY_i\), which has values in \(F_A\), is locally Kummer for \(\lambda\) since its image in \(H^1(k,A)\) is locally zero. To replace \(Y_i\) by a cohomologous cocycle with \(rY_i=0\), use \(r:W\to F_A\) surjective by the pairing just established. The first equality itself may be arranged from its cohomology version by lifting a cobounding element through \(\lambda\).

Choose arbitrary 1-cochain lifts \(h_i\in C^1(k,A[3])\) of \(\alpha_i\) under \(\lambda\). Then
\[
 Y_i=Ih_i+\beta_i,\qquad
 \beta_i\in C^1(k,W\cap\ker r),\quad d\beta_i\in I F_A .
\]
Thus \(m_i=j\beta_i\bmod F\) is a **cocycle** in \(M\). This cocycle is independent of the \(h_i\). Let \(L/k\) be a finite Galois extension splitting \(F_A,\mu_3\) on whose absolute group the \(\alpha_i\) vanish. We may take \(L\) cut out just by these data, using the semidirect product of the modules with their linear group. Over \(L\), \(Y_i\) already takes values in \(W\). It is locally \(\lambda\)-Kummer because it is locally trivial as a \(P\)-torsor. Hence
\[
 [B(m_i\cup m_j)]|_L=0\qquad\text{in }H^2(L,\mathbf F_3).
\]
Indeed over \(L\) these are the cups of the \(d\)-Kummer classes \(jY_i\) with \(jY_j\); the dual isogeny equals the original one up to sign there, so local duality and the Brauer invariant theorem apply. We do not need the cup to vanish over \(k\).

For possible use in forcing independence, put \(G_v=\ker(H^1(k_v,A)\to H^1(k_v,P))\) on the 3-primary parts. This finite group is killed by \(N\) by composition with \(r\); let \(G_v^\chi\) be its twisted counterpart. Suppose a linear combination of the \(Y_i\) can be represented in \(I A[3]\) globally. Then its corresponding \(\alpha\), viewed in \(H^1(k,A^\chi)\), has localization in \(\lambda G_v\subset G_v^\chi\) at every place. Indeed the representing class on \(A[3]\) has local image in \(G_v\). This argument applies immediately if the map from \(H^1(k,F_A^\chi)\) to \(H^1(k,W^\chi)\) is injective; otherwise one must allow changing \(\alpha\) by a class in the kernel. More generally a lift through \(s\) further factors of \(\lambda\) that stays in the \(I\)-factor forces local divisibility to that depth in these finite groups. This gives a finite bound for purely lower lifts of a class with nonzero local defect. It does not guarantee that the first compensation is visible in \(M\): a \(T\)-valued compensation is also possible.

## 3. A norm twist and the correction cochains

Put \(H=\operatorname{Gal}(L/k)\), \(D=\mathbf F_3[H]\), with its left regular action, standard dot product and augmentation \(\operatorname{aug}\). Write \(\Delta=\sum_{g\in H}[g]\). By Shapiro there are 1-cochains \(g_{ij}\) on \(k\) with values in \(D\) satisfying
\[
 dg_{ij}=\Delta\,B(m_i\cup m_j).
 \tag{2}
\]
Choose a new good prime \(\mathfrak q\) split on \(\chi\), with Frobenius of order two on \(L\) and acting as \(-1\) on \(F_A\). Let \(\mathfrak q'\) be one prime of \(L\) above it, trivial in an exponent-three ray class quotient with sufficiently large exponents at old places. Thus there is \(x\in L^\times\) with valuation one modulo three at \(\mathfrak q'\), all other finite valuations zero modulo three, and locally a cube at every old place of \(L\), including the primes above 3. Use \(C=\operatorname{Nm}_{L/k}x\) as the twist multiplier. Its valuation at \(\mathfrak q\) is two modulo three. Let \(c\in Z^1(k,D\otimes\mu_3)\) be a Shapiro representative of \(x\). Then \(a_C=\operatorname{aug}c\) represents the Kummer character of \(C\).

Recall that on 3-torsion the twisted action is obtained by multiplying the old action by \(1+\kappa a_C\lambda\) for a fixed \(\kappa\in\mathbf F_3^\times\). All formulas with \(\lambda\) over \(k\) include its semilinear sign. We use \(\mu_3\otimes F_A^\chi=F_A\). Define a 0-cochain \(t_i\in\operatorname{Hom}(D,F_A^\chi)\) by \(t_i([g])=-\alpha_i(g)\). The cocycle formula gives \(dt_i=\alpha_i\operatorname{aug}\). Consequently
\[
 l_i=\kappa\, c\cup t_i,\qquad
 dl_i=-\kappa\,a_C\cup\alpha_i .
\]
The contraction here evaluates the functional on the \(D\)-coordinate. It follows that
\[
 Y'_i=Y_i+I l_i
\]
is a cocycle for the twisted action. The \(m_i\) are unchanged.

At an old place write \(c=db\), \(a_C=da\) with \(a=\operatorname{aug}b\). Then \(l_i=\kappa d(b\cup t_i)-\kappa a\alpha_i\). Thus the local transport from the new to the old module given by the deck scalar \(\sigma^a\), with exponent convention chosen to give \(1+\kappa a\lambda\) modulo three, takes \(Y_i'\) to \(Y_i\) up to the coboundary of a point of \(I F_A\). At the new prime assume the original cochains have been normalized to vanish on a decomposition group. This can be arranged if their local classes vanish and the required cobounding elements can be taken in \(\ker r\) with \(\lambda\)-image in \(I^\chi F_A^\chi\). In this case our correction is a coboundary in \(I F_A\), since \(H^1(k_{\mathfrak q},F_A)=0\). At other good places the cocycles remain unramified. Hence the \(Y'_i\) are 3-Selmer classes. All finitely many places of ramification of fixed cochains or modules are included among the old places.

## 4. Comparing the two 3-Cassels–Tate pairings

Use the 3-Selmer pairing from \(P[9]\) with second entry pushed by \(j\), as in [Morgan–Smith, Definition 3.2 and §6](https://arxiv.org/pdf/2103.08530). Choose cochain lifts
\[
 \widetilde Y_i= I\widetilde h_i+\widetilde\beta_i\in P[9],
 \qquad
 \widetilde\beta_i\in\ker r\cap P[\lambda^3],\qquad
 3\widetilde Y_i=Y_i
\]
using 3-division in \(\ker r\). The \(\widetilde h_i\) are arbitrary lifts by multiplication by three. Replace them by lifts of \(h_i+l_i\) for the new pairing and leave \(\widetilde\beta_i\) unchanged. In particular both lifted cochains are in \(\ker r\), since \(9\mid N\).

Here is the calculation, with a fixed choice of signs for the Weil pairing. On \(P[9]\times P[9]\) write \(E=e_{9,j}\). If the first entry has order dividing three, pairing it against the second is the same as pairing via \(e_{3,j}\) against three times the second entry. The global 3-cochain used by the pairing is
\[
 z_{ij}=E(d\widetilde Y_i\cup\widetilde Y_j)
       =E(d\widetilde\beta_i\cup\widetilde\beta_j).
\]
All terms involving \(I A[9]\) disappear by \(r\)-orthogonality. The same holds for the twisted global term. When the action on \(\widetilde\beta_j\) is changed in the cup, its difference is 3-torsion because \(\sigma-1\) is an associate of \(\lambda\). This contributes zero: the differential of \(\widetilde Y_i\) in the relevant action is itself 3-torsion and \(E\) vanishes on two such elements. Thus the only change comes from the differential in the first entry:
\[
 z'_{ij}-z_{ij}
   =\kappa_1\,a_C\cup B(m_i\cup m_j),\qquad
 \kappa_1\in\mathbf F_3^\times .
 \tag{3}
\]
Indeed \((\sigma^a-1)\widetilde\beta_i\) is a \(\lambda\)-division of \(\pm a\beta_i\), with a fixed common sign, by \(\lambda^2=-3\) and reduction of the unit modulo \(\lambda\). Its \(E\)-pairing against \(\widetilde\beta_j\) is precisely the form of §1. Equation (3) is an identity of cochains, as follows also by evaluating a triple \(g,h,l\): the first differential varies by \((\sigma^{a_C(g)}-1)g\widetilde\beta_i(h)\) and the second argument is \(gh\widetilde\beta_j(l)\).

Using (2), we therefore take the change in the global primitive to be
\[
 -\kappa_1\,c\cup g_{ij},
\]
contracting the two regular modules by their dot product. This is why no primitive for \(B(m_i\cup m_j)\) over \(k\) was assumed.

For the local comparison let \(\widetilde Y_{i,v}\) denote any local 9-Kummer cocycle lifting \(Y_i\) on the nose, obtained by dividing a local cobounding point by three. Our convention for the local term before subtraction of the primitive is
\[
 E\big((\widetilde Y_i-\widetilde Y_{i,v})\cup\widetilde Y_j\big).
\]
At an old place identify the new module with the old by the scalar transport above, also on 9-torsion. The new 3-cocycle becomes \(Y_i+d I u_i\), \(u_i\in F_A\). Use \(\widetilde Y_{i,v}+d I\widetilde u_i\) as the transported local lift. The difference of the new and old *global* lifts after transport is
\[
 (\sigma^a-1)\widetilde\beta_i + I p_i
\]
for a cochain \(p_i\) in \(A[9]\); its triple is \(d I u_i\). After subtraction of the change of local lifts this is 3-torsion. Pairing the \(I\)-part against the new global second lift gives zero. The nonconstant term paired against the second lift gives \(\kappa_1 a B(m_i\cup m_j)\) by the same computation as in (3). The old difference of lifts, paired against the change of second lift, contributes a coboundary. In fact it gives \(e_3(r(\widetilde Y_i-\widetilde Y_{i,v}),du_j)\), and \(r(\widetilde Y_i-\widetilde Y_{i,v})=-r\widetilde Y_{i,v}\) is a cocycle in \(A[3]\). Meanwhile
\[
 -\kappa_1 c\cup g_{ij}
   =-\kappa_1d(b\cup g_{ij})+\kappa_1 a B(m_i\cup m_j).
\]
Hence the local invariant of the difference is zero.

At the new prime we use the zero normalizations of the \(Y_i\), and take \(h_i=\beta_i=0\) there, with the corresponding zero lifts. These 1-cochain lifts can be made globally by using set-theoretic sections taking zero to zero. The new \(Y'_i\) are local coboundaries in \(I F_A\), so every local lift can be taken in \(I A[9]\) and the first local term vanishes. Because \(m_i\) vanish there, \(g_{ij}\) are local 1-cocycles. The difference therefore has invariant that of \(\kappa_1 c\cup g_{ij}\). At a remaining good place all cochains are unramified and one can use unramified local lifts, giving zero.

By local Shapiro, the dot product and the invariant of corestriction, the contribution at the new prime is a fixed nonzero scalar times the value at \(\mathrm{Frob}_{\mathfrak q'}\) of the identity component of \(g_{ij}\) on \(G_L\). Choose the prime \(\mathfrak q'\) corresponding to the identity coset. Indeed \(c\) corresponds to \(x\) and has a nonzero valuation only at that one prime modulo three; all components of the second cocycle are unramified. In particular this is an **ordinary primary variation on the compensator classes**, even though the pairing being varied is the 3-Selmer pairing on lifts.

## 5. Independent perturbations under a mobile-image hypothesis

Suppose the data permit a choice of Frobenius with the conditions above, including preservation of all other required local Selmer structures, a fixed branch letter, and the imposed ray condition over \(L\). Suppose also there is a subgroup \(G_*\subseteq G_L\) fixing all the finite module actions and auxiliary fixed data relevant to those conditions, on which the \(m_i\) have joint image containing \(D_0^r\) for the \(r\) indices under consideration, with \(B|_{D_0}\ne0\). The fixed data here need not include the values of those cocycles, and the ray extension of \(L\) need not be added to \(G_*\). For the perturbations below require additionally that the relevant \(Y_i\) are homomorphisms on \(G_*\) and that no other required Frobenius tests change on its commutator subgroup.

On \([G_*,G_*]\), equation (2) gives
\[
 g_{ij}([h,l])
   =\pm\Delta\big(B(m_i(h),m_j(l))-B(m_i(l),m_j(h))\big).
\]
The values are independent since one can isolate any pair of indices and use two vectors pairing nontrivially in \(D_0\). These commutators kill all \(Y_i\), preserve the ray prescription over \(L\) by abelianity, and do not change the initial actions. Multiplying the Frobenius \(s\) by such a commutator \(z\) changes the value of \(g_{ij}\) at \((sz)^2\) by \(2g_{ij}(z)\), because \(m_i(z)=0\) and \(\Delta\) is invariant. This is still independent as \(2\) is invertible. Chebotarev in a common finite extension realizing the cochains then gives any desired alternating perturbation on this submatrix. A natural candidate \(D_0\) is the image of within-block differences, provided the compensator classes are independent after projection modulo block constants.

This calculation treats only the indicated submatrix. It does not grant simultaneous freedom for pairings involving a marked class whose projection to \(\lambda\) is not of pure lower type, nor does it prove that every residual lower class has a nonzero mobile component on its first lift. These are genuine additional requirements.

