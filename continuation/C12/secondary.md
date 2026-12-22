# C12. Adjusting the second lifts and using one secondary pair

We continue [residual.md](residual.md) under full rotations, $\epsilon=+1,\delta=-1,\ G=b,\ V=0,\ U\ne\gamma$. In particular use the common geometric hypotheses and the one-polynomial prime-value assumption of [extended.md](extended.md), allowing two successive applications. Assume finite mixed three-primary Sha on the terminal twist over the final positive field only. This note treats the case when $cw$ survives and has the particular second Selmer lift $C_2$ of (196). Put
$$
     j_1=\alpha b+\beta\psi,\qquad j_2=\rho\gamma-lU,\qquad
      \kappa_0=\alpha-l+\rho,\qquad
      B_d=(\alpha+l)(\gamma-U)\wedge\psi+\beta\gamma\wedge b .
$$
The symbol $\wedge$ here denotes a formal alternating form on the additive evaluation space, not a Brauer class. The principal special case below is
$$
             f_r=0,\qquad (\beta,\kappa_0)\ne(0,0).                  \tag{200}
$$
For this case the stopping argument will use a positive first quotient of dimension two and a negative one of dimension one, each modulo torsions. There are no nonzero primary pairings. We make a secondary pairing nonzero in a specified row. In contrast with the calculation for (199), the cross pairing between the **specific** second lifts will be needed for the lower comparison.

## 1. Constancy of a Cassels–Tate value on the split family

We record the cohomological fact used for the second of the two switches. Work on the positive field $K$, and let $\mathscr U$ be the projective line with the finite boundary deleted, containing zero and infinity, as in [extended.md](extended.md) §1. Let $A=W[3]$, with its Weil pairing to $\mu_3$, for the varying mixed abelian scheme. Take $x,y\in H^1(\mathscr U,A)$, both Selmer at zero and at the specializations in question. Suppose $y$ is zero as a cohomology class over the complete local field of every boundary point. After a further degree-three parameter change of the type (174), and for sufficiently close approximation to zero at a fixed finite set and integral specialization elsewhere, one has
$$
       \langle[x(u)],[y(u)]\rangle_{\rm CT}
                  =\langle[x(0)],[y(0)]\rangle_{\rm CT}.             \tag{201}
$$
When the constants have subsequently been enlarged the right hand side is taken over those constants, scaling the input by the degree. The degree-three change here only concerns the parameter and does not scale the input value.

Here is a cochain verification. Use multiplication by three from $W[9]$ to $A$ and a cochain lift $\widehat x$, with $z=d\widehat x$ an $A$-valued two-cocycle. The class $z\cup y\in H^3(\mathscr U,\mu_3)$ vanishes on the complete boundary disks and therefore extends to the projective line by localization. Its constant summand vanishes by evaluation at zero, since $H^3(K,\mu_3)=0$ for the totally imaginary number field $K$. The remaining summand is killed by (174) by the projective bundle formula, just as for (175). Thus we can take a two-cochain $W_0$ on the new open line with $dW_0=z\cup y$. We use continuous cochains on the arithmetic fundamental group. For this smooth punctured line the comparison with étale cohomology for finite locally constant coefficients follows also by the two Hochschild–Serre spectral sequences: over an algebraic closure the geometric fundamental group is free profinite, and the curve has vanishing higher cohomology above degree one. These last statements follow from the punctured complex sphere by finite-cover and finite-coefficient comparison. Both computations agree in degrees zero and one by torsors. All relevant cochains factor through finite quotients.

At a specialization and completion choose an actual local $9$-Kummer lift $x_{\rm loc}$ agreeing with the first representative at level $3$. The local Cassels–Tate expression is the invariant of
$$
                 (\widehat x-x_{\rm loc})\cup y-W_0 ,
$$
with a common choice of sign, by the finite cochain comparison of paper/negativerank.tex applied to multiplication by three. This is constant close to zero at the fixed finite set by étale continuity of the finite data and local Kummer cosets. For the local lifts, twists sufficiently close to the input are isomorphic by the near-one scalar frame; lift a matching local class by the same point and adjust any difference of representatives by a coboundary. Away from the fixed set and the boundary all data spread out as unramified data, and the unramified actual lift gives invariant zero.

At a boundary point with residue field $E$, write $y=d t$ after the local trivialization. This holds over an étale neighbourhood of the boundary on its punctured part, since a point of a finite torsor over the completed local field is defined over the henselian local field. Equivalently use the ordinary local comparison of [C25/third-reading.md](../C25/third-reading.md) §2. On this punctured neighbourhood the local contribution reduces modulo a coboundary to the Brauer class
$$
                            z\cup t-W_0 .
$$
Indeed $d(\widehat x-x_{\rm loc})=z$. The residue of this Brauer class is a character $\theta_E\in H^1(E,\mathbf F_3)$. In a parameter $1-u/a$ at that root, its difference from the cup of this character with the parameter is unramified across the branch by localization, after passing to the corresponding étale neighbourhood over the residue field. All these finite data spread out after excluding finitely many primes. Hence at each remaining prime reducing to the root, the invariant is the order of the parameter times the Frobenius reading of $\theta_E$, with the same fixed orientation. The regular part gives zero since it extends over the local integers and the finite residue field has trivial Brauer group. The étale neighbourhood has the required local section by Hensel. A change in the chosen $t$ adds $z$ cupped with an invariant element, which has zero invariant at the specializations since the local lift exists. One can fix one choice over the henselian field throughout the argument.

For each closed point, sum these terms by reciprocity over its field $E$ applied to the character and the normalized parameter $1-u/a$. At the protected places the parameter is close to one; elsewhere all nonzero valuations are exactly the reduced boundary incidences, with one degree-one place at each simple root encountered. The choice of integral model excludes collisions and nonunit root coordinates. This yields zero total at all fresh primes, proving (201). The specialization at zero has no such terms. This argument applies to each orbit over $K$. The non-Galois cubic in (174) can satisfy the extra comparison conditions of [C25/third-reading.md](../C25/third-reading.md) §1 by the same Hilbert approximation; a further pullback of this type also preserves every independence from that note, since there is no cyclic cubic subextension.

## 2. The three difference characters

Continue with the signed lifts of [residual.md](residual.md), so that $C_2=P_wN_2+\lambda Z_l$. Use the single-boundary family of [split.md](split.md) with
$$
       F_0=K(c,b,\psi,\gamma,U),\qquad F=F_0(N_{2,t}) .
$$
Here $N_{2,t}$ denotes the bottom $t$-coordinate, and $F_0$ is elementary. Higher fixed actions used in the seed need not be included in the branch labels. The projected $C_2$ persists by (196), with complete-branch coboundaries. Take global third cohomology lifts $N_3,C_3$ through the family by (174). To avoid extra symbols, each twist and its actual elliptic second classes are understood at the current parameter.

The projection $P_w$ commutes at length two. In length three, its failure to commute is $\lambda^2[P_w,J]$. Write
$$
              C_3-P_w N_3=\lambda Z_l+\lambda^2 L .
$$
Use signed coordinate lifts and equality of the lower representatives. On the positive group this is a first and a second digit of a cochain whose differential gives
$$
                       dL=[P_w,J]\cup X-D\cup Z_l .                 \tag{202}
$$
There is no characteristic-nine carry in this equation, because the difference has zero upper and $\lambda W[\lambda^3]$ has exponent three. For the commutator, use $d(P_wN_3)=(\rho P_w-P_w\rho)\cup N_3$ with the group action $\rho$.

Let $R_\Delta$ denote half the difference of the two elliptic bottom entries in the order of upper labels $c-b,c+b$. Thus $dR_\Delta=\tau\cup b-\psi\cup c$. Write $N_e,N_r,N_t$ for the three bottom coordinates of $N_2$, with
$$
 dN_e=-\tau\cup c-b\cup\psi,\qquad
 dN_r=b\cup c-(\tau+U)\cup\psi,\qquad
 dN_t=\gamma\cup c+b\cup\psi .
$$
These identities use $G=b$. Expanding (202) in the $w,d,r$ basis gives
$$
 \begin{array}{c|l}
 H_r=L_r-lN_e+\rho N_t&
 dH_r=\kappa_0 b\cup\psi+\beta b\cup b\\
 H_d=L_d+(\alpha+l)N_r-\beta R_\Delta&
 dH_d=(\alpha+l)(\gamma-U)\cup\psi+\beta\gamma\cup b\\
 H_w=L_w+\alpha N_r-\beta R_\Delta&
 dH_w=((\rho-\alpha)\gamma-(\alpha+l)U)\cup\psi-\beta\gamma\cup b .
 \end{array}                                                       \tag{203}
$$
For example the $d,r$ components of $[P_w,J]X$ are $-j_1 c,-j_2 c$; its $w$-component is $-j_1c+j_2\psi$. Subtracting $D Z_l$ and applying the three bottom identities gives (203).

We may take the $H_i$ to be fixed primitives from the base field. Indeed (203) at the input supplies them. The differences from any resulting $H_i$ on the family have zero differential and can be removed by a bottom change of $C_3$. Normalizing the fixed primitives at zero retains the specified global lift there. On the branch stabilizer over $E$ the first matrix is scalar, $j_1,j_2$ vanish, and the upper classes vanish. Consequently $P_w$ commutes also through the third level there. The $N_e,N_r,N_t,R_\Delta$ on the punctured complete branch are all multiples of the scalar derivative, by [extended.md](extended.md) §1. Their contributions to the bottom difference are coboundaries. Thus the regularized readings of $C_3-P_w N_3$ are exactly the restrictions of the $H_i$. In particular those on the $d,r$ coordinates are the readings of $C_3$ itself, and the contraction of the difference with $t=d-w$ reads, up to the same fixed unit,
$$
     H_t=H_d-H_w,\qquad
                dH_t=-\kappa_0\gamma\cup\psi-\beta\gamma\cup b .     \tag{204}
$$
These statements concern regularizations of cocycles on the branch stabilizer; the difference cochain itself need not be a cocycle globally.

On $\Gamma_F$ the three primitives are characters. Any linear combination whose displayed differential has nonzero alternating part is independent over this group of restrictions of all additive characters over $K$. Indeed use commutators of elements in the additive evaluation space of $b,\psi,\gamma,U,c$, lifted to the positive Galois group. The only additional commutator constraint to be in $\Gamma_F$ is the form $\gamma\wedge c+b\wedge\psi$ from $N_t$. Since none of (203) uses $c$, any value of this latter form can be cancelled by multiplying by a commutator on the $\gamma,c$ pair without changing the other readings. Nonzero alternating part gives a nonzero value on such a product, while additive characters over $K$ vanish on it. The same reasoning applies to linear independence of several readings with independent alternating parts. The no-additive-subextension property of [split.md](split.md) §4 retains these conclusions over $E$; each reading is compatible with the additional angular character $Z_i$ of (157).

Under (200) the alternating part of (204) is nonzero, and at least one of $H_d,H_r$ has nonzero alternating part, by independence of the three rotations. The nonzero forms among $H_d,H_r$ are independent: the latter has a $b\wedge\psi$ coefficient and the former lies in the span of products of a negative with a positive character. Also the $r$-reading of $N_3$ is independently adjustable from all restrictions from $F$ and the other two $N_3$ readings, by (126) of [C25/third-reading.md](../C25/third-reading.md). Use the additional separated comparison at the second norm deformation specified there. In the next steps we use the reciprocity and controllability formula (127) of that note, with the same reference root for all prescribed switch places and the single residual prime.

## 3. One preparatory change of the chosen second lifts

First use the family of §2, the scalar realization (178), and the uniform near-input conditions. At an old split probe with zero fixed elementary readings and slope zero prescribe a positive scalar tuple $y=\tau$ there and zero at every other split place. It is orthogonal to $P$ of [extended.md](extended.md) §3 since all old labels there are in the line of $\tau$. Ensure $y\notin G_0^+$ by adding good split detection places with prescribed value zero, just as for (123) of [C25/defect-partner.md](../C25/defect-partner.md). Take $G$ so that $y\in G^\perp$. This is possible since adding one functional to the fixed $Q$ keeps enough dimension in (178). No rank minimality is imposed at this step. The resulting global negative first classes
$$
                         T=y t,\qquad P_w T=-y w
$$
are both Selmer, since the tuple on its support belongs to the scalar old graph, the new graphs are scalar, and the positive label is zero at the retained inert places.

We claim that the following two values can be prescribed simultaneously:
$$
   \langle[T],[P_wT]\rangle_{\rm CT}=0,\qquad
        \langle[C_2],[T]\rangle_{\rm CT}
          -\langle[N_2],[P_wT]\rangle_{\rm CT}\ne0.                 \tag{205}
$$
The first is automatic. It suffices by alternation to pair $y d$ against $y w$, and both are locally scalar Kummers at all places of ramification of $y$. A global second cohomology lift of $y d$ exists by the constant bottom and the Brauer injection. Project to the $D_*$ block at length two. At the fresh switches and the chosen old scalar probe we have $B=0,\ j_1=0$, so the torsion lift on $d$ has zero $w$ coordinate. Hence the primary cost against $y w$ there vanishes. At other old split places $y=0$, at retained inert places $y=0$, and at all remaining places actual unramified lifts give zero against unramified characters; in the latter calculation the projected global lift has zero $w$-coordinate everywhere. This is the block argument of (118) of [C25/axis-partners.md](../C25/axis-partners.md).

For the second value in (205), pair the two chosen global third lifts with $T,P_wT$, respectively. By bottom duality both lifting formulas have the same nonzero overall unit. At old split places the terms are fixed by the old localizations. At the retained inert places both tests vanish. At the switches the new contribution to the difference, by self-adjointness of $P_w$, is the reading (204) against the positive scalar $y$. It is therefore a fixed nonzero unit times
$$
                   \sum_i (m_i-m_*) H_t(F_i)                        \tag{206}
$$
using the notation of (127). The conjugate doubles the signed contribution. At least one prescribed main difference is nonzero. Indeed the old negative evaluations $C$ in the proof of (178) are surjective on the main columns, and reciprocity with each old negative character prescribes $C^{\mathsf t}(m-m_*{\bf1})$. If all main differences were zero, $y$ would annihilate $G_0^-$ and hence lie in $G_0^+$. Auxiliary evaluations of old characters are zero and we set the auxiliary $H_t$-readings to zero. Thus the main differences are determined by the chosen old localization before prescribing (206). By §2 one can now vary $H_t(F_i)$ at a main index with nonzero coefficient while keeping all old scalar evaluations, the angular $Z_i$ and the matrix parameters of (178). The independent private ramification for the scalar matrix is taken away from the fixed fields of the readings. At the residual prime reciprocity over the root field forces the negative sum, as in (165). This gives (205).

On this same preparatory twist, replace the chosen second representatives by
$$
                  N_2+\lambda s T,\qquad C_2+\lambda s P_wT,
                          \qquad s\in\mathbf F_3 .                  \tag{207}
$$
This keeps both upper classes, both local Selmer properties, and the formula $C_2=P_wN_2+\lambda Z_l$. It also keeps the exact lower comparison since $e\cdot t=0$. At the level of abelian-variety cohomology the bottom inclusions are ordinary inclusions of first torsion. The CT pairing of the two new representatives is affine in $s$, with zero quadratic term and nonzero linear coefficient by (205), up to the sign. Choose $s$ so this CT pairing vanishes. No finiteness assumption is used on this preparatory twist.

## 4. The final three classes

Use the same degree-nine nodal line again with zero translated to the parameter giving the successful preparatory twist, as in [C25/defect-partner.md](../C25/defect-partner.md) §2. Make anew the family of §2, including the further parameter change in §1 for (201). The elementary labels required are just $c,b,\psi,\gamma,U$, with $\tau$ independent on the retained probes. In particular $y$ from (207) need not be marked. Its effect on $N_t$ is additive, so the commutator verification for $F$ is unchanged. The identity between the two lower representatives persists by (207), so all the formulas (202)–(204) apply afresh. Take the final quadratic choice with $n=3$, preserving every required completion as in [invariant.md](invariant.md). The test $T_r$ if eligible is still absent, since its local failure on the original seed is retained and the new graphs allow all fixed tests. All fixed-label spaces and prescribed lifts are taken on this one final field.

Prescribe one negative partner
$$
                               Z=y_d d+z_r r
$$
with both coefficients nonzero and independent of the respective old label spaces. Use only identical triples of spanning first probes with zero comparison copies, applying (186) to each basis vector $d,r$, with zero on the remaining places. Take all these probes disjoint from the untouched detecting copies. As in [invariant.md](invariant.md) §3 the scalar components satisfy every required orthogonality condition, the common commutant calculation on $D_*$ adds exactly $Z$ in its sign and no new opposite class, and the components are independent of the old labels by their inertia differences. Enlarge $S$ with extra zeros so that $y_d\notin G_0^+$ and $z_r\notin G_0^-$ by the same detection argument as for (206). These are conditions on the new tuple, independent of any global realization so far.

The desired fixed dimensions and spaces are precisely
$$
 \begin{array}{c|c|c}
         & +&-\\ \hline
   w     &Dw,\ cw &0\\
   D_*   &Dd,\ X_{D_*}&Dr,\ Z .
 \end{array}                                                       \tag{208}
$$
Here $X_{D_*}=X+cw$. This notation indicates the pure classes, also when there is a coupled local condition. At a coupled place we need no further assignment to rule out $P_wZ$, since $Z$ has no $w$-part and its possible images were already controlled by the signed commutant from $D_*$. In the coupled case the full incidence argument of [invariant.md](invariant.md) §2 gives exactly (208), with $a=4,b_*=2$ and the difference $n-1=2$. In the uncoupled case §5 there applies with fixed dimensions $2,0$ on $w$ and $2,2$ on $D_*$. It uses only equality of the two fixed dimensions on $D_*$. Thus choose the same scalar realization (178) with $y_d\in G^\perp,z_r\in G$ and (208) in either case.

Denote by $\Phi_A(Z)=\langle[A],[Z]\rangle_{\rm CT}$ the lifting functional of a specified second lift $A$, with the fixed common normalization. In implementing (178) prescribe
$$
                         \Phi_{N_2}(Z)=0,\qquad
                         \Phi_{C_2}(Z)\ne0.                          \tag{209}
$$
To see the joint freedom, use $D^N_i,D^C_i$ for the regularized third readings of the lifts. At the switches the $d,r$ components of $D^C_i$ are the restrictions of $H_d,H_r$, since $P_w$ has zero projection there. The formula for the new terms of $\Phi_{C_2}(Z)$, up to a common nonzero scalar, is therefore
$$
                 \sum_i\big((m_i-m_*) H_d(F_i)
                            +(n_i-n_*) H_r(F_i)\big),
$$
where $m,n$ are the positive and negative scalar inertias of $y_d,z_r$. Each list of main differences is fixed and nonzero as a vector, by the two exclusions from $G_0^\pm$ and the proof of (127). Old terms are fixed by the tuple. At the retained inert sites choose the seed third lifts locally actual by weak approximation on bottom characters. This is allowed in (203), which uses the resulting seed primitives. Use $H_r$ at an index with $n_i-n_*\ne0$ if $\kappa_0\ne0$, and otherwise $H_d$ at an index with $m_i-m_*\ne0$. The other reading may be kept fixed by the independence in §2. A zero alternating form here already gives a restriction of an additive character modulo a term in $b^2$, zero on the root stabilizer. Then keep these values fixed and adjust the $r$-reading of $N_3$ at a main index with $n_i-n_*\ne0$, by (126)–(127). The zero auxiliary readings and the independent scalar matrix choices work exactly as for (206). This yields (209). The residual prime is supplied by the single-polynomial hypothesis. By (201) and (207) the same final twist has
$$
                         \langle[N_2],[C_2]\rangle_{\rm CT}=0 .       \tag{210}
$$

## 5. Stopping

The mixed first Selmer modulo torsion has basis $X,Q_w$ in the positive sign and $Z$ in the negative sign. The primary pairing is identically zero. Indeed both positive classes lift to the second Selmer, and alternation gives the assertion on the single negative class. Hence (209) is independent of all choices of second lifts, because a change at that level has abelian-variety image in the first Selmer image.

The order of the mixed $\mathcal G[\lambda]$ is a square for finite mixed three-primary Sha, by the signed adjointness argument of [gluing.md](gluing.md) §3. Thus this three-dimensional first quotient contains a nonzero actual class. The negative line is not actual by $\Phi_{C_2}(Z)\ne0$. For an actual positive first class the pairing of any second lift with $Z$ vanishes: choose an actual second lift and use the preceding independence. Therefore by (209) the only possible actual line is that of $X$, which is consequently actual.

Finally $[N_2]$ has negative sign and is killed by $\lambda$ since $X$ is actual. Hence it is a multiple of $[Z]$. By (210) and the nonzero entry of (209) that multiple is zero. Thus $N_2$ is itself an actual second Kummer. Together with both actual elliptic points and the exact $p$-identity this proves (13) with no need to control the $e$-coordinate of $Z$.

This settles (200) under the stated inputs, including cases with no first local coupling. No uniform assertion on the remaining coefficients in (194), or on the commuting case $U=\gamma$, follows directly.

## 6. Allowing the additional negative test when $\beta\ne0$

The hypothesis $f_r=0$ can be omitted when $\beta\ne0$. We give the details since some of the third readings are related to primary pairings in this case.

Assume $f_r=1$, so $U=s_0\gamma$ with $s_0=0,-1$ and $T_r=-\psi d+c r$ is a genuine negative first test. Start with $N_2$ the reduction of the seed third Selmer as in [invariant.md](invariant.md), so $\Phi_{N_2}(T_r)=0$. The same lifts with (195) hold for all $l$ on this seed, because changing $l$ by one and $\rho$ by $s_0$ adds precisely the bottom $T_r$ to $C_2$.

For the primary row of $T_r$ use the global second cohomology lift, supported on $D_*$, with bottom
$$
      -N_r+G_d,\qquad N_e-s_0N_t+G_r,\qquad
      dG_d=(1-s_0)\gamma\cup\psi,\quad
      dG_r=(s_0-1)b\cup\psi .                                      \tag{212}
$$
Indeed its differential is $-D\cup T_r$ and the existence of fixed primitives follows by subtracting the indicated mixed coordinates from any global second lift on the seed. Such a lift exists by the Brauer injection, and projection to $D_*$ preserves its differential. One may also obtain (212) by differencing (203) for the two choices of $l$. Choose this global lift locally actual at the selected inert places by bottom approximation. The formulas using the new mixed $N_2$ therefore extend this lift through the whole split family, with the same regularized readings $G_d,G_r$ on the split branch. No local actualness of this auxiliary lift is required elsewhere. Their alternating forms are nonzero and independent. The alternating part of (204) is independent of the $G_d$ form by the term $-\beta\gamma\wedge b$.

In the preliminary §3 operation impose also
$$
                         \langle[T],[T_r]\rangle_{\rm CT}=0.
$$
This uses the reading $G_d$ at an index with $m_i-m_*\ne0$, because $T=y(d-w)$. Its joint prescription with (206) is possible by the last independence. Hence (207) still has $\Phi_{N_2}(T_r)=0$, first by (175) and then by the added orthogonality. At this same preparatory switch impose, without minimizing rank, a positive first tuple
$$
                      Y_1=u_1d+v_1r
$$
on fresh dedicated triples of the $D_*$ basis probes with untouched comparison copies, as in [invariant.md](invariant.md) §3. Its two scalar components have signs negative and positive. Keep the tuple zero on the support of $y$, so the two scalar localization requirements are compatible. At the preparatory output $Y_1$ is a genuine first class and $u_1,v_1$ are independent modulo the respective scalar labels by inertia at the dedicated copies.

Evaluate $\Phi_{C_2}(T_r)$ after (207). If it is nonzero, use a final family **without** marking $u_1,v_1$, and prescribe just the inherited classes. The table (208) with $T_r$ in place of $Z$ follows by precisely that count: the fixed $D_*$ dimensions are already $2,2$. The two entries against $T_r$ persist by (175), since this test vanishes on the switching groups. Equation (210) persists by (201). The proof of §5 applies as written.

Assume instead that $\Phi_{C_2}(T_r)=0$. In the last split family include $u_1,v_1$ in the elementary field $F_0$. Use the unchanged original nodal line, and the enlarged elementary labels with $N_t$ adjoined as in §2. The independence of all the commutators used there and in (212) is unchanged: the new labels are additive, and the same products cancelling the $N_t$ reading still fix the elementary field. The new labels are independent of $c,\tau$ and the preseed space, by the triple probes against untouched copies. The occurrence of $y$ from (207) in $N_t$ does not affect its commutator law.

Using new disjoint triples as above, prescribe one more positive class $Y_2$ on $D_*$ and two negative classes
$$
                S=y_S d+z_S r,\qquad Z=y_Z d+z_Z r .
$$
All three use the two basis vectors at the spanning probes. Choose them to have disjoint old supports, at which $u_1,v_1$ vanish because those places were protected during the preliminary switch. Require all three zero at the first switch places. Enlarge the old split list with zeros by the detection argument in (123), so that $z_S,z_Z$ are **linearly independent modulo $G_0^-$**, $y_Z\notin G_0^+$, and the $d$-coordinate of $Y_2$ is outside $G_0^-$. For the first condition apply the argument to every nonzero combination, all nonzero locally by disjoint support. It follows that the two main vectors of negative inertia differences for $z_S,z_Z$ are linearly independent, since these are exactly their coefficient lists modulo $G\cap G_0^-$ in the basis of (101).

The enlarged target spaces are
$$
 \begin{array}{c|c|c}
       & + & -\\ \hline
 w&Dw,\ cw&0\\
 D_*&Dd,\ X_{D_*},\ Y_1,\ Y_2&Dr,\ T_r,\ S,\ Z .
 \end{array}                                                       \tag{213}
$$
For each new pair of scalar labels coming from one test, comparing a triple to a zero copy forces the coefficient map from $D_*$ to $M$ to commute with each $B(g)$, hence to be a scalar inclusion in the same sign or zero in the opposite sign. This applies also to $Y_1$ by the retained copies of its old probes. No other old-label tuples enter, by (176). Every displayed tuple is individually admissible on this fixed space, including $Y_1$ on the earlier switch sites by its actual first Selmer property there. All scalar costs are zero by the triple construction and the orthogonality of the already global labels. The dimension difference is again two, so take $n=3$. The coupled and separate incidence calculations of §4 apply with boundedly enlarged labels, giving exactly (213).

The following pairing prescriptions can be imposed **together** during the realization of this scalar localization:
$$
 \begin{array}{lll}
   (Y_1,Y_2)_{\rm prim}\ne0,&
   (T_r,S)_{\rm prim}\ne0,&(T_r,Z)_{\rm prim}=0,\\
   \Phi_{N_2}(S)=0,&\Phi_{N_2}(Z)=0,&\Phi_{C_2}(Z)\ne0 .
 \end{array}                                                       \tag{214}
$$
Here is the order of the choices.

1. Use a global second cohomology lift of $Y_1$ on $D_*$, taken locally actual at retained inert places. Its two regularizations are given by (121)–(122) of [C25/defect-partner.md](../C25/defect-partner.md) with weights $u_1,v_1$. They are independent modulo restrictions from $F$, the old angular $Z_i$ of (157), and the original $d_i$ to be split. To check, successively vary the $u_1$ and $v_1$ readings of another label in the first separated cluster at fixed old boundary, $\psi$, and sign. This changes the two readings independently with the two earlier ones fixed. They remain independent after splitting $d_i$ and the later non-additive pullbacks. As in (125), the nonzero main inertia difference vector for the $d$-coordinate of $Y_2$ permits a nonzero primary pairing. Fix these readings and the angular evaluations.
2. Fix the $G_d$ evaluations in any consistent way. Vary the $G_r$ readings at the main indices, which permits the two primary prescriptions against $T_r$ independently by the two independent negative inertia difference vectors. The nonzero $\gamma\wedge b$ coefficient in $H_d$ is independent of both these forms. The $H_r$ form is a multiple of that of $G_r$, so their restrictions differ by a fixed old additive reading after the same scaling. Thus one may next vary only $H_d$ at an index with nonzero positive inertia difference for $y_Z$, attaining the last entry of (214). All these freedoms are modulo restrictions from the positive ground field by §2. The readings chosen in step 1 can be held fixed because their independence was modulo **all** restrictions from $F$.
3. Finally the free $N_3$ regularization on $r$ from (126)–(127) is independent of all the preceding readings, including those of $Y_1$, which descend from the earlier labelled field. The other two third coordinates can be held fixed. The same two independent negative difference vectors therefore give both zero values of $\Phi_{N_2}$. As before take zero auxiliary readings and use independent private inertia for the scalar matrices. These prescriptions concern finite data before invoking the final single-prime specialization.

In addition the two zero $\Phi$-values on $T_r$ persist by (175), and (210) holds by (201). The two positive primary radical classes modulo torsions are exactly $X,Q_w$, since $Y_1,Y_2$ are a nondegenerate pair and both fixed uppers lift. In the negative first quotient the primary radical is one line, generated by $Z'=Z+\xi T_r$ for some scalar $\xi$ chosen to make its pairing with $S$ zero. The entries in (214) imply
$$
          \Phi_{N_2}(Z')=0,\qquad \Phi_{C_2}(Z')\ne0.
$$
A change of a second lift by a first bottom class does not alter its pairing with this radical test. The total first quotient has dimension seven, hence contains a nontorsion actual class by the square-order parity. Actual classes lie in the primary radical. The two last displayed entries show the only possible actual line is $X$, as in §5. Now $[N_2]$ lies in the negative first image and pairs to zero with **all** of it by (214) and the zero on $T_r$. It is therefore a multiple of $[Z']$. Equation (210) and the nonzero entry against $C_2$ make this multiple zero. This proves the claimed extension for $\beta\ne0$, including the actual lower comparison.
