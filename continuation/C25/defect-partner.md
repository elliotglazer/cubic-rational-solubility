# C25. The uncoupled missing test via a freely variable second discrepancy

Continue [axis-partners.md](axis-partners.md), with (113), the same compatible seed and the same prime-value conjecture for one rational polynomial. This argument uses the conjecture **twice successively**. It supplies the remaining case $\delta=0,\epsilon_L=0$ of that note. It also gives a way to force a primary pairing between a first test with a new independent scalar coordinate and a new terminal partner. No third Selmer of the mixed mark is needed.

## 1. Preparing an independent scalar

Use (101) for a first, preparatory switch with three retained inert places. All labels and $\mathcal L$ in this section refer to the local space just before that switch. In the uncoupled case the subspace $\mathcal L_{D_0}$ is Lagrangian. Put
$$
       K_d=\{s:s d_0\in\mathcal L_{D_0}\},\qquad
       K_r=\{s:s r\in\mathcal L_{D_0}\}.
$$
The two pure intersections have the same dimension, by projecting onto the two coordinates and using orthogonality. We claim one can choose $\mu\in\{0,1\}$ and $u\in V$ with
$$
        T=-\mu\psi d_0+u r\in\mathcal L_{D_0},\qquad
        L T\notin\mathcal L_{D_0},\qquad
                            u\in Q^\perp .                            \tag{120}
$$
Here $Q=\langle b,\psi\rangle$. If $K_d\ne K_r$, take $\mu=0$, $u\in K_r\setminus K_d$. If $K_d=K_r$, the projections of the Lagrangian onto the two coordinates coincide. Since $X_{D_0}=-c d_0+\psi r$ belongs, take $\mu=1$ and choose a lift of $-\psi$ in the first coordinate. Then $u-c\notin K_r$ by the failure of $LX$. This gives $u-c\notin K_d$, equivalently $LT\notin\mathcal L_{D_0}$. In either case $u\in Q^\perp$ by pairing $T$ with $Dd_0,X_{D_0}$ and using the old orthogonality $P\perp Q$.

On the untouched detecting probes of (103) and untouched two slopes require $u=\mu c$. This is possible since $LX$ is locally admissible at these probes, so $u-\mu c$ is locally in $K_r$. At these particular places $K_r=K_d$ locally, as seen on the scalar graph and on the $b$-axis graph where both are zero. Thus this replacement preserves $u-\mu c\notin K_d$. At a separate $\gamma$-axis probe put $u-\mu c=\tau+\gamma$. This excludes $u-\mu c$ on the $w$ axis and makes $u$ independent modulo $\langle c,\tau,\gamma\rangle$ by the untouched probes. Make all the same arrangements on the finitely many dedicated slope and $\gamma$-axis probes for the future partner, except that there $u=\mu c$.

By (101) choose any $G$ containing $P+\langle u\rangle$ and contained in $Q^\perp$, possible with the repeated probes. Thus $u$ is now a genuine negative scalar character and $T$ a genuine negative first Selmer class. The old $\tau$ tuple is represented by the new scalar, still denoted $\tau$. The mark and actual elliptics are retained by [C12/split.md](../C12/split.md). This step has no requirement on rank. The old test $LX$ and $LT$ both still fail at some protected place. At new switches the local graph is scalar, so the uncoupled condition persists. In later changes of constants retain split copies of every old exceptional completion, with the final inert choices as in §3 below.

## 2. The extra independent reading

Use a new split family of C12/split.md through this seed, with $u$ included in the elementary field $F_0$. Keep its notation $F,E_1,E_2,E$, its two readings $d_i,Z_i$ from (157), and its orientation $\kappa$. The commutator detecting $N_t$ in (155) still kills all additive labels. The old slopes and dedicated $\gamma$ probe show $\tau$ remains independent of these enlarged additive labels. The boundary on the initial nodal parameter still depends only on $b,c$, so $u$ can vary over a fixed boundary value keeping $\psi$ and the sign fixed. One may use the original nodal parameter with its base point moved to the preceding specialization: the degree-nine boundary is merely translated, and the actual two points and fixed first labels are those on that original family. More explicitly the preceding parameter was pulled back by maps of projective lines. At its chosen input take the image on the initial nodal line and normalize the scalar change by its nonzero value there. All boundary field and sign facts are unchanged.

Choose a global second cohomology lift $U$ of $T$. It exists by the constant bottom and the Brauer theorem as in the proof of (118). We may prescribe that it be locally actual at the retained inert places: change the lift by a constant bottom character using scalar weak approximation for cube classes over $K$, then sign-average. Protect all places of new ramification. This choice is made before constructing the next split family and is separate from the seed mixed second lift $N$.

For the $r$ component set $\rho_i^u=u(g_i)$, extending $u$ to the signed group by the crossed law $u(gh)=u(g)+\chi(g)u(h)$ with zero on the chosen involution. Over the positive group $\rho_{gi}^u=\rho_i^u+u(g)$. The formula
$$
       U'_r=U_r+\xi u-\kappa\sum_i\rho_i^u u_i                     \tag{121}
$$
is exactly (156) for this coordinate. Here $u_i$ are permutation cochains, and $\xi u$ is the pointwise product. Use the same formula with $-\mu\psi$ in the $d_0$ coordinate and zero upper coefficient on $w$. Its differential in each coordinate is the old one minus the cup of the scalar change with the corresponding upper character. This gives a second global cohomology lift on the new family, specializing to the old lift in the near-one frame at protected places. The signed formulas are compatible with the involution: the negative weight $u$ and Kummer sign together give positive bottom $r$ sign, and the positive weight $-\mu\psi$ leaves negative bottom $d_0$ sign. Equivalently choose conjugate Kummer roots in pairs.

At the reference branch the extra reading is the character over $E_1$
$$
        D^T_i=U_r+\rho_i^u\tau
                -\kappa\sum_{j\ne i}(\rho_j^u-\rho_i^u)
                                      u_j\big|_{\text{branch }i}.     \tag{122}
$$
Here $U_r$ is additive on $\Gamma_F$ because the upper $T$ vanishes there. Formula (121) yields the local expression $-\rho_i^u(\tau+\xi)+D^T_i$ in the sense of (157). At the separated comparison prime all constant data, including $U$, are unramified. Change the label of just one other member of the cluster with fixed old boundary value, sign and $\psi$, varying $u$. The difference of inertia readings on (122) is nonzero while those on $d_i,Z_i$ are unchanged. The two original comparisons of C12/split.md §3 now prove that **all three** characters $d_i,Z_i,D^T_i$ are independent modulo restrictions of additive characters over $F$.

After adjoining the cubic for $d_i$, and making the final transitive norm deformation, $Z_i,D^T_i$ remain independent modulo such restrictions. Indeed an additive character killed on the first cubic is a multiple of $d_i$ and no further cyclic cubic occurs over that cubic in the last root field. In pulling back (121) the weight sums vanish for the regular label set, and differences within a fiber are zero, exactly as for (157). Thus the two readings on the final field $E$ are the indicated restrictions. Both can be prescribed independently of all restrictions from $F$ at main and auxiliary switches. In particular the choices in (101) remain free. To see independence from the successive scalar sources as well, these are additive characters over $K$, hence restrict from $F$, and their independent private ramification is imposed away from the fixed arithmetic data.

## 3. The terminal incidence problem

Apply the final auxiliary quadratic choice, taking precisely three inert places above the previously retained inert list, ramified over the base as in [imbalance.md](imbalance.md). Earlier changes of constants may split every place in that list, and the final extension may split the cyclotomic quadratic at all other old exceptional places. The retained scalar order is doubled again, hence remains primitive. All further bad places of $U$ and the other finite data can be included in the split list. At a former inert place made split the scalar graph remains scalar. At old split exceptional places keep copies with unchanged completion. Thus $\delta=0$ still holds. Use $S$ containing all the indicated split places; at the three remaining inert ones the lift $U$ was chosen locally actual. In particular its local cost is zero there regardless of the other class.

Use (101) with $P$ enlarged by $u$ in accordance with §2. Also require $z\in G$, for the tuple $z$ of (115) supported on its own slope and $\gamma$ probes. This last requirement is only an incidence restriction. We may ensure that
$$
                               z\notin G_0^- .                        \tag{123}
$$
Indeed there are finitely many old global negative characters satisfying the off-$S$ conditions with this prescribed nonzero localization. Add finitely many split good places detecting each such character by Chebotarev, and extend $z$ by zero at those places. Any new realization with those zeros would already have been an old realization. This enlargement can be done together with the injectivity step in [incidence.md](incidence.md) §1.

The enlarged fixed spaces are now exactly
$$
    A_{\rm fix}=\langle D w,Dd_0,X,cw,z d_0\rangle,\qquad
    B_{\rm fix}=\langle Dr,T,zr\rangle .                             \tag{124}
$$
For detail write $v=u-\mu c$. On the untouched detecting probes $v=z=0$, giving the old restrictions of (103). On the separate $\gamma$ copies detect $v$ and $z$ independently, excluding each on the $w$ line. On the $A$ side $v d_0$ is excluded by $v\notin K_d$, whereas $z d_0$ is present. On the $B$ side a candidate beyond $Dr,zr$ is a combination of $LX$ and $v r$. The known relation $T=\mu LX+v r$ and absence of $LX$ show that just the one additional line occurs. This also proves independence.

On $w$ the fixed dimensions are $2,0$ and on $D_0$ they are $3,3$. The simultaneous argument following (119) therefore applies with $d=2$. It uses only the boundedness of the enlarged label dimensions, retained arbitrarily many untouched axis copies, and (107). Pick one $G$ achieving precisely (124). By (117) its two additional positive classes $cw,z d_0$ pair nontrivially. The old $u$ character is unchanged as a global character at this switch, since all new sites split $F$ and it has the indicated localization.

## 4. The variable negative entry

Under the scalar implementation of (101), write $n_i$ for the inertia of the global negative scalar representing $z$ at each prescribed switch, using the common scalar orientation, and $n_*$ at the one residual prime. These values are fixed by the implementation data before prescribing the extra reading (122). More explicitly the coefficients on the main single-prime sources are the coordinates of $z$ modulo $G\cap G_0^-$ in the basis $R_i$ of that construction. They equal $n_i-n_*$ at the main primes, since the common negative transfer has inertia one at every switch. Auxiliary sources have zero localization. At least one main difference is nonzero by (123). This observation is unaffected by any elimination using auxiliary sources.

Pair the global second lift (121) with the first test $z r$. At old protected split places the cost is fixed by localization in the near-one frame. At retained inert places it is zero by construction, and away from these and the switches the unramified conditions give zero. At each switch the upper $T$ vanishes, so an actual lift there may be taken zero. The scalar-graph multiple in the local formula after (122) is orthogonal to $z$. Thus up to a common nonzero factor the sum of the new terms is
$$
                 \sum_{i\ \mathrm{prescribed}}
                       (n_i-n_*)D^T_i(\operatorname{Frob}_i).         \tag{125}
$$
This uses the same reference embedding at each prime as in (165) of [C12/rank.md](../C12/rank.md). Reciprocity over $E$ with the single normalized root factor gives the residual reading as the negative sum of the prescribed ones. The weights, scalar inertia and tame invariant orientation are the same at each chosen positive component. Conjugate components double the pairing of the two negative classes.

Set the extra readings at the auxiliary primes to zero and vary one main reading having nonzero coefficient. By §2 these choices are independent of every scalar matrix prescription and the required $Z_i$ readings. Thus (125) can make the total primary entry $(T,z r)_{\rm prim}$ nonzero. The prime-value assertion then realizes the selected finite data and one residual prime.

The mixed radical modulo torsion is now exactly the line of $X$ by (124). The negative first Selmer has $e$-projection in $\langle b,\psi\rangle$, proving (146). This finishes the remaining case of [axis-partners.md](axis-partners.md) under (113) and the stated hypotheses. Both actual elliptic points, the mixed second Selmer and its lower comparison are all on the last twist.
