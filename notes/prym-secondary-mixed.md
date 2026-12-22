# The third mixed difference for one marked and one pure Prym lift

Candidate argument for audit, 21 December 2026. Uses the notation of [prym.md](prym.md), [prym-secondary-lower.md](prym-secondary-lower.md) and the three-axis method of [secondary.md](secondary.md). This only treats one mixed row on the 3-Selmer group. It does not prove the required initial Selmer configuration, the global monodromy, the vanishing of the other entries, or the rationality of the marked class.

## 1. Orientation and hypotheses

Set \(Q=P^\vee,\ j:P\to Q,\ d:Q\to P^\chi,\ e=d^\vee:Q^\chi\to P\). Write \(\lambda=dj\), taking the convention \(\lambda^\chi\lambda=-3\) up to the customary sign on \(e\). Let \(T=\ker j\), \(W=P[\lambda]\), \(U=jW=\ker d\). Let \(I:A\to P\), \(r=I^\vee j:P\to A\) come from a CM principally polarized abelian variety with \(I\) intertwining the rotations. Put \(F_A=A[\lambda]\), \(F=jI F_A\subset U\). We use the symmetric pairings \(B_U,B_A\) of prym-secondary-lower.md §1. Thus
\[
 B_U(jw,jI f)= B_A(rw,f).
\]
All multipliers or identifications of graded modules in the sequel are chosen consistently. Index twists by \(\chi\) are necessary. For this argument take **the marked class on the grade \(P^\chi\)**. Switch the names of both grades first if needed.

Write
\[
 \tau\in Z^1(k,W^\chi),\quad \eta=j^\chi\tau,\quad
 x=r^\chi\tau=\theta\in Z^1(k,F_A^\chi),\qquad
 \alpha_i\in Z^1(k,F_A^\chi),\quad i=1,\ldots,m.
\]
Assume the following.

1. There are 3-Selmer lifts \(Y_0,Y_i\) in \(P[3]\) of \(\tau,I^\chi\alpha_i\) under \(\lambda\). The initial \(j\)-Selmer group vanishes. The \(d\)-Selmer group vanishes, or more generally vanishes upon localization at every new prime below.
2. A Frobenius prescription \(s\) on the initial finite data has \(\chi(s)=1\), acts by \(-1\) on \(F_A\), and has \(t=r_{\rm conn}=u\) in the notation of prym.md §3. Here \(r_{\rm conn}\) is the rank of the connecting map, unrelated to the morphism \(r\). In particular \(W_s\simeq U_s\) and \(W^s=T^s\). The local \(j,j^\chi,d,e\) conditions are unchanged under a tame ramified twist at such a prime. Normalize \(\tau(s)=\alpha_i(s)=0\), and require that the classes \(Y_i\) for \(i>0\) remain locally Kummer after such a twist. A sufficient condition for the last assertion is \(Y_i(s)=0\) after compatible choice of representatives. We do **not** need \(Y_0(s)=0\).
3. The cocycle values of \(\eta\) over \(G_{k(\zeta_3)}\) span \(U\) geometrically. This holds for the orbit differences of a branch letter under a transitive branch action over this field. The initial finite data include the relevant module actions, cocycles, and previous Selmer conditions to be retained.
4. The action on \(F_A\) and the sign \(\chi\) factors through a group \(G_0\) containing a central sign acting by \(-1\) on both grades. On \(G^0=\ker(G_k\to G_0)\) the image of \(\theta\) is all of \(F_A\) (identifying geometric grades). The space of \(y=\sum b_i\alpha_i\) under consideration contains no nonzero combination whose restriction to \(G^0\) is \(L\theta\) with \(L\) self-adjoint. If there are such combinations, apply the result to a complementary space. Every \(L\) that arises is equivariant by conjugation and the corresponding relation holds in cohomology by the central sign.

Under these assumptions the candidate conclusion is arbitrary simultaneous prescription of
\[
 \left(H(Y_0,Y_i)\right)_{1\le i\le m},
\]
where \(H\) is the alternating 3-Selmer Cassels–Tate pairing using the polarization \(j\), and the classes are transported by the corrections below. All four local Selmer structures for \(j,j^\chi,d,e\) and the primary pairings on the old marked data can be retained. No independence of the other 3-Selmer entries is asserted.

## 2. One arm of the grid

Let \(L/k\) be a finite Galois field splitting \(F_A,\chi\), on which \(\theta,\alpha_i\) vanish as cocycles. Take just the field cut out by these data. Then \(s\) has order two on \(L\). Write \(D=\mathbf F_3[\operatorname{Gal}(L/k)]\), \(\Delta=\sum[g]\), with augmentation and dot product.

Take a pair of new good primes \(q^+,q^-\) with chosen places giving the same Frobenius \(s\) on the initial data and on a finite list of auxiliary cochains to be specified. The primes of \(L\) obtained from these choices have degree two over the given primes. Prescribe equality of their classes modulo cubes in the ray class group of \(L\) for a sufficiently deep modulus at all may-not-change places. For identical chosen Frobenius this holds automatically on including the normal closure of the ray extension, by taking the square of the chosen lift. Hence choose \(a\in L^\times\) having valuations \(1,-1\bmod3\) at these two primes in that order, zero modulo three at all others, and locally a cube over all protected places. Use \(\operatorname{Nm}_{L/k}a\) as the multiplier. Its two valuations are \(2,-2\bmod3\).

Write \(c\in Z^1(k,D\otimes\mu_3)\) for the Shapiro representative of \(a\), rescaled by the fixed unit giving the first-order twist, and \(A_1=\operatorname{aug}c\). Thus the new action is the original one times \(1+\lambda A_1\) on \(P[3]\) in graded notation. Choose
\[
 t_i([g])=-\alpha_i(g),\qquad p_i=c\cup t_i,\qquad
 d p_i=-A_1\cup\alpha_i .
\]
The cup contracts the regular module, as \(d t_i=\alpha_i\operatorname{aug}\). The new pure lifts \(Y_i+Ip_i\) are 3-Selmer: the old-place transport agrees up to a coboundary as in prym-secondary-lower.md §3, the corrections are local coboundaries at the two active primes as \(H^1(k_q,F_A)=0\), and elsewhere all is unramified. Cochains can be taken unramified off a fixed old set and the two active primes because at every other place of good reduction away from 3 the modules are unramified and a local unramified cohomology class has zero restriction to inertia as a cochain.

There is also a new 3-Selmer lift \(Y_0+p_0\) of \(\tau\), with \(p_0\) a \(W\)-valued cochain satisfying \(d p_0=-A_1\cup\tau\). Here are details for this less automatic assertion. The dual of the kernel of \(\lambda\) is the kernel of the dual composition \(Q^\chi\xrightarrow e P\xrightarrow j Q\). Its Selmer group is generated by the image of \(\operatorname{Sel}_e\), since the \(j\)-Selmer group vanishes. This remains true after the twist, and the \(e\)-Selmer group is unchanged. The marked class stays locally Kummer: it vanishes at the active primes, and elsewhere the cube identification or good reduction applies. Its obstruction to lifting through \(P[3]\) pairs against those dual classes by the exact-sequence Cassels–Tate pairing (see [Morgan–Smith, §§3,6](https://arxiv.org/pdf/2103.08530)). For each representative \(z\) of a basis of \(\operatorname{Sel}_e\) take
\[
 d g_z=B_U(\eta\cup z).
\]
A primitive with trivial coefficients exists by local Kummer duality after restriction to \(k(\zeta_3)\), Brauer reciprocity, and restriction-corestriction. In this comparison \(\eta\) is locally \(e\)-Kummer by composition; over the cyclotomic field the two orientations agree up to a sign. On changing the twist the primary three-cochain changes, up to one fixed unit, by \(A_1\cup B_U(\eta\cup z)\): the change of differential of a lift of \(\tau\) is \(A_1\cup\tau\), and the dual pairing against \(z\) factors through \(j\). A primitive of the change is \(-A_1\cup g_z\). At old places use identical lifts over the cyclotomic field since the multiplier is a local cube. At the active primes \(\tau\) is zero as a cochain and lifts can be taken zero. Hence the variation is the sum of opposite valuations times equal Frobenius evaluations of \(g_z\), including these cochains in the finite prescription. It is zero. At all other places the contributions are unramified. This proves the lifting assertion by the radical theorem for the pairing. Choose the top projection equal to \(\tau\) on the nose by coboundary adjustment. The stated equation for \(p_0\) follows. The same simultaneous-prime trick retains any other fixed primary entries with the same local comparison.

Two observations at the active primes will be essential. Since \(\tau\) vanishes on the decomposition group, \(p_0\) is a local cocycle. Its inertia values belong to \(W^s=T^s\) by tame Frobenius compatibility and \(\chi(s)=1\). Thus \(j p_0\) is **unramified** at its own active primes, although \(p_0\) need not be.

## 3. Independence of arms at each other's primes

Use three axes, each with many choices of a single arm. An actual twist is the product of one arm on each axis. No two arms on the same axis co-occur. At a prime of one axis the other two multipliers must be local cubes and their corrections coboundaries in \(W\). For every later arm prescribe local cubes over all earlier primes through the ray class condition. For every earlier arm we require that its character have value zero at the Frobenius prescribed for later primes. This can be arranged by multiplying the lifted Frobenius by inertia at one prime of that earlier arm, as all other arms are unramified there. For the \(p_i,\ i>0\), local coboundary is automatic at a passive prime by \(H^1(k_q,F_A)=0\). There are two issues for \(p_0\).

**Earlier correction at a later prime.** For an earlier arm let \(\delta\) be inertia at one of its active primes with \(A_1(\delta)\ne0\). On \(G_{k(\zeta_3)}\) one computes
\[
 j p_0([h,\delta])=-A_1(\delta)\eta(h).
\]
Indeed inertia fixes all the initial module and cocycle data, \(j p_0(\delta)=0\), and \(d j p_0=-A_1\cup\eta\). The commutator changes neither \(A_1\) nor any other arm’s cochains unramified there. By the spanning hypothesis we can make \(j p_0\) literally zero at the future prescribed Frobenius, preserving the initial prescriptions. Consequently \(p_0\) is cohomologically zero at the future prime because \(W_s\to U_s\) is an isomorphism. Make this choice once on the first two axes successively. The lift for all primes on a later axis is identical on all previous arm data, with the exception of the controlled fourth commutators in §6, which kill those data.

**Later correction at an earlier prime.** At a selected earlier prime \(q\), realize all desired tame residues of \(U^\chi\) by global classes \(z\) satisfying the original \(e\)-conditions everywhere except \(q\). In fact the comparison sequence of Poitou–Tate for the relaxed condition is surjective to the quotient there since the opposite \(d\)-Selmer classes localize to zero. Use representatives for a basis of these residues. As in §2 choose \(d g_z=B_U(\eta\cup z)\); the only relaxed place has \(\eta=0\) locally. Include all these cochains among the fixed earlier data on which the two new primes must agree.

For the new arm consider the 2-cocycle
\[
 B_U(jp_0\cup z)- A_1\cup g_z .
\]
The sign follows by applying \(d\) to the two terms. At an old place the invariant vanishes. Indeed over the cyclotomic extension \(A_1\) is literally zero there, the two marked 3-Selmer lifts are locally Kummer in the same abelian variety, and their difference \(p_0\), valued in \(W\), is therefore locally \(\lambda\)-Kummer. Its image is \(d\)-Kummer, orthogonal to \(z\). Restriction of degree at most two detects the invariant. The same proof applies to any protected earlier prime other than \(q\). At the two new primes \(jp_0\) and \(z\) are unramified and the \(g_z\) terms give opposite invariants by the identical Frobenius prescription. At the remaining good places everything is unramified. Include all ramification of the auxiliary \(g_z\) among the protected places. Global reciprocity implies that \(jp_0\) at \(q\), an unramified class, pairs to zero against every residue. It is zero in cohomology, and then so is \(p_0\) by \(W_s\simeq U_s\).

These two arguments show that the lifts for a product of three arms can be taken by adding the three \(p_0\)'s or the corresponding three \(Ip_i\)'s to the original \(Y\). To check the claim at an old place, restrict to the cyclotomic field where all multipliers are trivial as local characters. Each difference then belongs to the old 3-Kummer image and so does their sum. At a selected prime the passive corrections are local coboundaries even in the active twist because \(W\) is unchanged as a module. The other places are unramified.

**Colors.** Color choices on an axis by the local cochains \(c,p_0,p_i\) at a fixed finite old set \(\Sigma\), at all selected earlier primes, and by their values at the chosen future Frobenius lift on the earlier axes. There is a finite bound for each place independent of the number of trials: a Shapiro cocycle locally trivial in cohomology is a coboundary, and for each value of \(A_1\) the possible restrictions of a correction differ by local 1-cocycles, a finite set. At earlier selected primes the modules are unramified, and the bound is uniform since the new cochains there are unramified. Individual colors at future primes cost only the values at one common lift per future axis. More explicitly, on each of the first two axes one may first construct an arbitrarily large pool with no cross-conditions among its members. After the pool is fixed, adjust the lift for the next axis for all members at once by the preceding inertia and commutator argument. These adjustments do not change any unramified data already prescribed for previous axes. One can now select a monochromatic subpool and discard the others. On a later axis this procedure preserves the previously fixed lift on all earlier unramified data. Thus differences of two choices on one axis vanish **as cochains** at \(\Sigma\) and the selected primes on both other axes. With \(n+1\) retained choices on each of the first two axes, the number of colors on the third axis is at most \(B_0 B_1^n\) with constants independent of \(n\).

## 4. Preparing the first two axes

Take reference choices indexed by 0. For one nonreference choice on each of the first two axes let the differences of the normalized multiplier characters be \(A,B\). Denote the corresponding differences of \(r p_0\) by \(p,q\), and of \(p_i\) by \(p',q'\), suppressing \(i\). Thus \(dp=-A\cup x,\ dq=-B\cup x\), and analogously for \(y=\alpha_i\). The cochains have values in \(F_A\), the top \(x,y\) in \(F_A^\chi\).

Use \(R_{12}=\mathbf F_3[z,w]/(z^2,w^2)\). Its variables have Galois character \(\chi\). Change signs on the variables for conjugation. Equip \(F_A^\chi\otimes R_{12}\) with its graded action multiplied by \(\Psi_{12}=(1+z A)(1+w B)\). Complete
\[
 P_{12}^{\rm tot}=x+zp+wq+zwP_{12},\qquad
 Q_{12}^{\rm tot}=y+zp'+wq'+zwQ_{12}
\]
to cocycles. These symbols denote formal cochains, not the abelian varieties. For the first cochain the obstruction in \(H^2(F_A^\chi)\) is the class of
\[
 (AB)\cup x+A\cup q+B\cup p
\]
where \(AB\) is a pointwise product. It vanishes locally at \(\Sigma\) and all selected primes on the first two axes by the color and zero-top conditions. It is unramified elsewhere. The assertion for the other cochain is the same.

We need completions unramified off \(\Sigma\) and the first two pools. This is possible by a fixed enlargement of \(\Sigma\) **before** choosing the axes. Indeed for \(S\) containing the initial old set the kernel of localization of \(H^2(G_{k,S},F_A^\chi)\) is dual by Poitou–Tate to the kernel of localization of \(H^1(G_{k,S},F_A)\). The latter is zero for all required \(S\) after the fixed enlargement. For the starting set the \(H^1\) is finite, and any globally nonzero class is detected at some place: a class locally zero everywhere vanishes on the kernel of the finite residual action by Chebotarev, then by inflation and the central sign. Add detecting places for all starting classes, and observe that every class locally trivial at newly allowed primes is already unramified there. This proves the assertion for all further \(S\). No normalization of the top coefficients at \(\Sigma\) is needed.

Form the 2-cocycle
\[
 G=[B_A(P_{12}^{\rm tot}\cup\overline{Q_{12}^{\rm tot}})]_{zw}
\]
with trivial coefficients, the second factor translated with the conjugate action. Its restriction to \(L\) vanishes in cohomology. In fact \(x,y\) vanish there, so only the terms \(-B_A(p\cup q'+q\cup p')\) remain. At the fixed embeddings of the old places and the first two pools these vanish literally after restriction there. To check **all** places of \(L\) over them, note that \(G\) at the fixed place over \(k\) already vanishes on the local subgroup of \(G_L\), so its local class vanishes at all conjugate places by naturality. Everywhere else the cocycle is unramified. Since \(\mu_3\subset L\), Brauer reciprocity applies. Thus choose a cochain \(g\) in \(D\) with
\[
 dg=\Delta G
\]
by Shapiro. It can have additional ramification. Include that ramification in the ray condition over \(L\) for third-axis arms, without adding it to the colors. Make all these choices for all \((i,j)\) pairs of first and second axis indices and all \(y\)'s before the third axis.

## 5. Computing the third mixed difference

For differences of two third-axis arms use \(C=\operatorname{aug}c_C\) with \(c_C\) the difference of their Shapiro cochains. Write \(a,a'\) for the differences of \(r p_0,p_i\). Extend the ring by \(l^2=0\), put \(\Psi=\Psi_{12}(1+lC)\), and set
\[
 X=x+zp+wq+la,\qquad Y=y+zp'+wq'+la'.
\]
For the three Boolean choices of arm versus reference let \(\Delta_{123}\) denote alternating sum over the eight corners. For the Cassels–Tate integral on \(H(Y_0,Y_i)\), the third mixed difference of the global three-cochains, up to a common nonzero unit, is
\[
 \mathcal T=[B_A(d_\Psi X\cup\bar Y)]_{zwl}.
\]

Here is the justification for this assertion in the presence of a nonprincipal polarization. Lift each 3-Selmer cocycle on \(P\) to a 9-torsion cochain by first lifting the reference and then adding the three Boolean indicators times arbitrary fixed lifts of the correction differences. The reference and differences use zero-preserving sections. A lift of a \(W\)-difference takes values in \(P[\lambda^3]\), since its triple belongs to \(W\). The 3-adic Tate lattice is free over the local CM ring by torsion-freeness; alternatively use only its filtration by powers of \(\lambda\). The action on 9-torsion changes by the product of three factors each congruent to \(1+\lambda A_j\) modulo \(\lambda^2\) for an active choice, and equal to 1 for reference. In the global cochain
\[
 e_{9,j}(d\widetilde Y_0\cup\widetilde Y_i)
\]
the differential is always 3-torsion, and every coefficient of its Boolean expansion is therefore 3-torsion. Relative to the full length-four module, each indicator introduces at least one factor of \(\lambda\) on either side. The sum of the exponents in any mixed term is at least three. Four or more gives zero by skew adjointness and \(\lambda^4=9\). Only total three survives. The two possible exponent pairs are \((3,0)\) and \((2,1)\). Both give the residual form on the images under \(j\) of the length-one coefficients, up to the **same** unit after the sign \((-1)\) for the single power in the second entry. Indeed move that single power to the first entry by skew adjointness, use \(-\lambda^2=3\), and use the definition of \(B_U\) with one \(\lambda\)-division. The length-one coefficient of the reference identifies with its original top image under \(\lambda\) up to the common sign from \(\lambda^2=-3\); the length-one coefficient of a difference is its original \(W\)-value with the same convention. Thus the formal mixed coefficient first uses \(B_U\) with top entries \(\eta,j^\chi I^\chi y\) and other entries \(j p_0,jI p_i\). The second entries all come from \(jI\); contraction against them through \(r\) gives precisely \(B_A\) in the display. Semilinear signs are already included by the grade of each variable. This computation uses the associated graded for the mixed coefficient only.

The cochain identity of secondary.md §4 now gives
\[
 \mathcal T=C\cup G+d\mathcal W,\qquad
 \mathcal W=[B_A(a\cup\overline{Q_{12}^{\rm tot}})]_{zw}
       -[B_A(zwP_{12}\cup\bar Y)]_{zwl}.
\]
For verification, add \(zwP_{12},zwQ_{12}\) to \(X,Y\). The change is the differential of the second bracket in \(\mathcal W\), since both old differentials start in degree two. The new first differential is \(l(d_{\Psi_{12}}a+C\cup P_{12}^{\rm tot})\), giving the first bracket and the \(C\)-cup. In particular a primitive for the mixed difference is
\[
 -c_C\cup g+\mathcal W
\]
with dot product on \(D\). It suffices to use this primitive since the difference from any other global primitive contributes zero by reciprocity.

At \(\Sigma\), and at every prime of the first two axes, the primitive above vanishes: \(c_C,a,a'\) are zero there. The actual local lift terms at every selected prime and at \(\Sigma\) have zero mixed difference. Indeed the actual actions and all the lifted cochains there depend on at most one axis by the colors. Choose local Kummer lifts also depending just on that axis. Unselected and good places contribute zero by unramifiedness. At any additional place of ramification of \(g\), the third-axis \(c_C\) is a local coboundary \(db\) by the ray condition. Then \(c_C\cup g\) differs from an unramified cochain by a coboundary, since \(dg=\Delta G\) is unramified there. This explains why these places do not enter the colors.

At a selected active prime of the third axis \(x,y,p,q,p',q',A,B\) vanish. Thus \(G=0\) locally, \(g\) is an unramified cocycle, and \(\mathcal W\) is a sum of cups of \(a,a'\) against the now local cocycles \(P_{12},Q_{12}\). The classes of \(a,a'\) vanish as \(H^1(k_q,F_A)=0\), so these latter cups give zero invariant. Hence the total variation is a common unit times the signed sum of the identity-coordinate \(g\)-values at the selected Frobenii **of \(L\)** on the third axis. This follows by local Shapiro and the invariant of corestriction: only one place of \(L\) above each active prime has nonzero valuation modulo three. Subtract the corresponding signed sum for the reference arm. At a prime of \(k\) with prescribed lift \(s'\) the relevant element on \(L\) is \((s')^2\).

## 6. Fourth commutators and simultaneous control

It remains to justify the Frobenius perturbation at the positive member of a third-axis arm, while the negative member keeps the same base lift. Fix one nonreference arm on each of the first two axes, and take inertia \(\delta_1,\delta_2\) at their respective positive primes with \(A(\delta_1)=B(\delta_2)=1\). For \(v,w\in G^0\) put
\[
 h=[v,\delta_1],\qquad h'=[w,\delta_2],\qquad z_*=[h,h'].
\]
Both \(h,h'\) fix the initial data, since the inertias do, and belong to \(G_L\). They kill all the multiplier characters. Restricted to their subgroup the corrections are additive. The correction equations give
\[
 p(h)=-x(v),\qquad p'(h)=-y(v),\qquad
 q(h')=-x(w),\qquad q'(h')=-y(w),
\]
and zero for the other-axis evaluations. For instance \(p\) is an \(F_A\)-cochain, the coefficient action of \(v\) is trivial and the terms involving \(p(\delta_1)\) cancel in the commutator. For every other choice on an axis the corresponding difference has zero on its distinguished commutator, since that nonreference prime is disjoint from the other choices and reference. The tops \(x,y\) vanish on both commutators. Thus for this one pair of arm indices,
\[
 g(z_*)=\pm\Delta\,\big(B_A(x(v),y(w))-B_A(x(w),y(v))\big),
\]
and it vanishes on all other pairs. Indeed on the indicated subgroup the two formal cocycles are additive, so \(G\) is bilinear and the commutator evaluates its antisymmetrization. The formal cocycles vanish on \(z_*\), and multiplying the Frobenius by \(z_*\) adds \(2g(z_*)\) on squaring, since \(\Delta\) is invariant. The factor 2 is harmless.

The perturbation preserves the other conditions. On \(G_L\) the ray extension is abelian, so the fourth commutator preserves the prescribed ray comparison, also on conjugate components. Every earlier \(p_0,p_i,c\) vanishes on \(z_*\), since \(h,h'\) fix the initial data and kill the multiplier characters. For every earlier test \(g_z\) from §§2–3 the same commutator gives zero because \(\eta(h)=\eta(h')=0\). Its cup formula adds no cross term when multiplying the prescribed Frobenius since \(\eta(s)=0\). The values of the test \(z\)'s themselves do not change either, as they are additive on the subgroup of the two inner commutators. This argument applies when a test \(z\) is ramified at an earlier prime. All conditions concern continuous finite cochains, so we can prescribe the resulting actual lift in a finite Galois quotient and choose primes by Chebotarev.

The span of the resulting row vectors has annihilator exactly the combinations \(y=Lx\) from hypothesis 4. Indeed if the displayed determinant vanishes for all \(v,w\), first take \(v\) with \(x(v)=0\) and use \(x\)-surjectivity to force \(y(v)=0\). This gives a linear \(L\) and the displayed determinant then says \(L\) is self-adjoint. Thus over the chosen complementary space all row arrays can be prescribed by products of the fourth commutators. This does not assert that any of the exceptional entries vanish.

Finally let \(Q_0=3^m\) be the number of row values. With \(n\) nonreference choices on each first and second axis, choose a third arm for each of the \(Q_0^{n^2}\) prescribed arrays. One color contains at least \(Q_0^{n^2}/(B_0 B_1^n)\) of these. Take one reference there. By the third-difference identity the actual row for array \(M_k\) is a common unit times \(M_k(i,j)\) plus a common array and two arbitrary functions of \(k,i\) and \(k,j\). If any prescribed row value were absent, the count of possible nonreference arrays would be at most
\[
 Q_0^{2n}(Q_0-1)^{n^2}.
\]
This is smaller than \(Q_0^{n^2}/(B_0 B_1^n)-1\) for sufficiently large \(n\). Thus the desired mixed row occurs. If \(m=0\) there is no assertion to prove.

## 7. Limitations

This proof controls the mixed row even when a pure lift has no mobile first compensator. It does not by itself arrange a particular complementary alternating form at the same time. The analogous **third** mixed variation on a pure–pure pair is zero because \(F\) is isotropic. That pair may have nonzero **first** variation as in prym-secondary-lower.md. One must also check that the required initial Frobenius allows the pure lifts to remain locally Kummer, a stricter requirement than preservation of \(d,e,j,j^\chi\). Finally, vanishing of a marked row at one level need not imply a global point without a suitable bound on the remaining radical, or a separate exponent argument.

