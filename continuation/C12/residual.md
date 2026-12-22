# C12. Residual primary obstruction and a two-dimensional stopping test

Continue [invariant.md](invariant.md) with (184), allowing (185) to fail. The arithmetic assumptions remain the single-polynomial rational prime-value conjecture and the terminal mixed finiteness assumption of [extended.md](extended.md). The first linear obstruction below does not use finiteness. Use the $w,d,r$ basis of (186) and $Q_w=P_wX=-cw$. Suppose $cw$ is first Selmer on the seed. If it is not, [invariant.md](invariant.md) already applies without (185).

## 1. An exact test for the primary row

Choose lifts in the three signed directions orthogonal for the integral Hermitian form on the mixed lattice. They can be chosen by first averaging in their respective signs and then orthogonalizing in order, since each residual norm is a unit and the involution carries the form into its conjugate. The reductions of the norms are all $-1$. For the second action digit $J$ write
$$
         j_1=J_{w,d},\qquad j_2=J_{w,r}.
$$
These are additive characters, of signs positive and negative respectively, since the first derivative is block diagonal, cancellation of the scalar twist is exact off the blocks and the second power of $\lambda$ has positive sign. The opposite entries are $-j_1,-j_2$ by the off-block entries of the polarization identity at order two. More explicitly the first derivative product has zero off-block entry, as do the scalar similitude and all carries of the first entry. The first-coordinate equation of (187) consequently holds on the whole group, in these lifts.

If (185) fails, write
$$
          j_1=\alpha b+\beta\psi,\qquad j_2=\rho\gamma-l U.          \tag{194}
$$
This is possible by the two signs. We allow all $l$ for which the second equation holds. Define the negative first tuple
$$
       Z_l=(-\alpha\psi-\beta b)w
            +\bigl(-(\alpha+l)\psi-\beta b\bigr)d+l c r .            \tag{195}
$$
The difference for two choices is a multiple of $T_r$. Here the negative sign of $Z_l$ on the first module is the correct sign for the bottom of a positive length-two class. Use $P_w$ also for the coordinate projection on the length-two module in the chosen lifts. It is equivariant through that level.

Use the fixed elementary labels and repeated probes of [extended.md](extended.md) §§1–4, including the kernel, axis and slope probes separately from any partner prescriptions. Enlarge to include $j_1,j_2$ if needed. With the old scalar spaces $P,Q$ of §3 of that note put
$$
         T_B^0=Q\otimes\langle w,d\rangle+P\otimes\langle r\rangle .
$$
The primary row of $Q_w$ at an old mixed tuple $Y\in\mathcal H$ is the sum of the local primary discrepancies of $P_w N_2$ against $Y$ on the split sites, up to the common signed doubling. This is a linear functional $\ell_w$. At later terminal switches and the retained inert sites the upper is zero and the first graph scalar, so this is all of the row on any global partner obtained by (178). We have the equivalence
$$
 \ell_w|_{\mathcal H\cap(T_B^0)^\perp}=0
    \quad\Longleftrightarrow\quad
 \text{some } C_2=P_w N_2+\lambda Z_l
                \ \text{is a second Selmer on the seed}.             \tag{196}
$$
In particular the right side is a concrete finite system of local Kummer tests. In (196) one can take the seed over the last field of constants just before the split switches.

To prove this, let $R$ denote the tuple of bottom differences of $P_w N_2$ from actual local lifts. Then $\ell_w$ pairs with $R$. Orthogonality in the symplectic $\mathcal V\otimes M$ and $\mathcal H^\perp=\mathcal H$ identify its vanishing on the left with $R\in\mathcal H+T_B^0$. Thus a correction by $\lambda Z$ on the old labels makes all second restrictions actual, and conversely. The fixed labels meet all required conditions outside the split sites. At the retained inert sites all the fixed positive data and $c$ vanish, while $\tau$ is the allowed scalar line. All other sites away from the split set are good unramified.

Subtract a multiple of the torsion $Dr$ to remove any $\tau$ in $Z_r$. This preserves the asserted local property by bottom exactness. Write $Z=Z^0+lcr$, with $Z^0$ on the old fixed characters of the preseed. At a prescribed good probe of slope $a$, $X=a D e$, and the discrepancy modulo the first graph is $a[P_w,J]e$ by the calculation of (187). The inertia of the corrected difference is $la$ times the scalar inertia on $r$, so its first graph vector would have to be $la Dr$. Thus, on the corresponding unramified Frobenius,
$$
    Z_w^0=a j_1,\qquad Z_d^0=a j_1+la b,\qquad
                        Z_r^0=a j_2+la U.                            \tag{197}
$$
The slope-zero kernel and third-axis probes force $Z^0$ to factor through $b,\psi$, so $Z_r^0=0$ by sign. Slope one at the kernel requires $j_2+l U$ to vanish there, and the two nonzero first axes have $\gamma=0,\ b=-a\psi$, $a=\pm1$. These three axes span the rotation quotient. Consequently $j_2+lU$ lies in $\langle\gamma\rangle$. The two equations for $w,d$ determine the remaining coefficients exactly as in (195). These deductions use both slopes on a spanning set of the elementary kernel and do not depend on off-kernel representatives for the first two axes. This proves (196). The same calculation, before assuming (194), forces (194) if a correction exists.

If $C_2$ in (196) exists, it persists over the fixed-label family of [split.md](split.md) with $N'_2$ in place of $N_2$. Indeed $Z_l$ has no $\tau$ term, so the same characters work, and they vanish on the new split sites. Near the old inputs both second comparisons are unchanged. At a complete boundary field $N'_2$ is a coboundary by [extended.md](extended.md) §1 and $Z_l$ vanishes. Therefore $C'_2=P_w N'_2+\lambda Z_l$ is also a coboundary there. Applying (174) once kills the two Chern obstructions simultaneously. We can take third global cohomology lifts of both, matching any given seed third cohomology lifts at the input. Existence of the seed cohomology lifts follows from the constant bottom and the Brauer injection, and does not assert their local Kummer status.

## 2. Extending the stopping argument when a correction fails

When $\ell_w|_{\mathcal H\cap(T_B^0)^\perp}\ne0$ and some old Kummer space is coupled, [invariant.md](invariant.md) §2 still proves the stopping conclusion without (185). We justify how to prescribe the positive partner when its row requires several old places at once.

At the old split sites take a tuple $Y\in\mathcal H\cap(T_B^0)^\perp$ giving a nonzero entry. We can impose all elementary scalar orthogonality conditions for its coordinates against old labels by that definition. Use identical copies, with $Y$ on just one copy of each, and retain untouched detecting probes. If further labels are used take them in the initial $T_B^0$. To enforce also the two scalar quadratics $(Y_w,Y_r)=(Y_d,Y_r)=0$, use additional disjoint pairs of identical split copies at spanning first probes. At such a pair choose $Dm,-Dm$. The linear costs and primary contributions cancel, and the quadratic contributions double:
$$
              2\big(( (Dm)_w,(Dm)_r ),( (Dm)_d,(Dm)_r )\big).
$$
As $m$ and the spanning probes vary, these vectors span $\mathbf F_3^2$, by the commuting skew-adjoint argument of (163), valid here because no sign-reversing matrix commutes. Repeating pairs once or twice adjusts either coefficient. If required the negative partner $Z$ of [invariant.md](invariant.md) §1 has disjoint support, so all its mutual costs with $Y$ vanish. The preserving triples of [extended.md](extended.md) §4 and the coupled triples can now be added exactly as in (188). All copies can be made by preliminary quadratic changes split on the protected finite places. The last adjustment of the retained inert list can produce additional split sites, where all partner tuples are taken zero. This proves the coupled assertion.

In the uncoupled case the same extension of [invariant.md](invariant.md) §§3–6 applies if $\ell_w$ is nonzero already on the intersection of $\mathcal H\cap(T_B^0)^\perp$ with the pure $D_*$ space. Use the same argument there with just the second scalar quadratic, whose nonzero readings are obtained at a $b$-axis probe. Keep these assignments disjoint from all the pairs used to introduce $z_1,z_2$. At all old places needed in $Y$ the first scalar prescription $z_1$ is zero, so its further linear cost is zero. The old primary value remains unchanged under this first preparatory switch by the common scalar graph and near-old restrictions. Thus the second switch and the argument for (192) still apply.

## 3. Rank bounds without (185)

Under (184), suppose $cw$ is first Selmer and the additional row tests of §2 do not give stopping. The split-prime method still gives the following bounds on a single twist:
$$
 \begin{array}{c|cc}
  &\dim R_W^+/U_W^+&\dim R_W^-/U_W^-\\ \hline
  \text{some old coupling}&\le2&0\\
  \text{all old blocks separate}&\le3&0 .
 \end{array}                                                       \tag{198}
$$
In each case $X$ belongs to $R_W^+$ and is nontorsion modulo $U_W^+$.

Indeed in the coupled argument of [invariant.md](invariant.md) §2 omit $Y$ altogether, keeping $Z$ if $f_r=1$. Only one of those partners was required to pair the negative test. This changes (188) to $a=4,\ b_*=1+2f_r,\ n=4-2f_r$, all allowed. The incidence estimate and the negative nonzero pair when needed are unchanged. The positive first group modulo torsions then consists of $X,cw$ alone. Alternation and $X$ in the radical force the entire positive first group to be radical.

In the separate-block case choose a purely $D_*$-valued positive tuple $Y$ by the triples of [invariant.md](invariant.md) §3, with zero on the (185) probes, which are no longer required. All of its scalar costs cancel and it gives precisely one new positive class, by the same triple argument. The negative classes are as there. If $f_r=1$, use the nonzero pair with $Z$ from §1 of that note. Otherwise use both $z_i r$ and the optional $z_i w$ of (191), with the nonzero pairings furnished by (192). The two-block dimensions and the simultaneous count are identical. The positive radical modulo torsion has dimension at most three, because the optional $z_i w$ are a nondegenerate pair and the other classes modulo torsion are at most $X,cw,Y$. This proves (198). When the right side of (196) holds, the positive radical in this calculation has dimension exactly three: $cw$ also lies in the radical by its explicit second lift throughout, and alternation leaves the remaining direction. More generally if $Y$ is supported just on the repeated triples, its cost against $cw$ vanishes by cancellation and the same dimension statement follows.

In either case the negative first space modulo torsions is zero or one symplectic primary pair. In the first case of (198), if $X$ is actual then the lower comparison follows under finite mixed Sha. In detail let $\mathcal G=\mathrm{Sha}(W_*/K)[3^\infty]$. The radical in $\mathcal G[\lambda]$ has even dimension by [gluing.md](gluing.md) §3. Since $X$ is actual and nontorsion, this dimension is at most one, hence zero. Thus $\lambda\mathcal G=0$ and the argument after (175) applies. In the second case of (198), if $X$ is actual one can still handle the lower comparison without assuming $\lambda\mathcal G=0$. Indeed the image of $N'_2$ in $\mathcal G$ is then killed by $\lambda$ and has negative sign. The primary pairing on the negative first quotient is perfect by (198). If that quotient consists of $T_r,Z$, (175) puts $[N'_2]$ in the span of $T_r$. The calculation of (175), by subtracting an actual lift of $X$, needs only $\lambda[N'_2]=0$, not annihilation of all of $\mathcal G$. In the alternative pair case both negative representatives have zero $e$-component. Thus (13) follows in both cases.

More precisely, when the positive radical modulo torsion in (198) has dimension three, the free Eisenstein rank is one or three, all in the positive first quotient. If the first quotient has dimension two instead, the free rank is zero or two. These assertions follow from exactness and the even dimension of the radical image in $\mathcal G[\lambda]$. A useful sufficient test in dimension three is that a basis $X,T,Y'$ of the positive radical modulo torsions have second Selmer lifts $N_2,C_2,H_2$ such that
$$
   \langle[N_2],[C_2]\rangle_{\rm CT}
   =\langle[N_2],[H_2]\rangle_{\rm CT}=0,\qquad
                 \langle[C_2],[H_2]\rangle_{\rm CT}\ne0.             \tag{199}
$$
To justify the test carefully, the length-two representatives of these positive uppers have **negative** images in $\mathcal G$ under the ordinary torsion inclusion. Their choices can differ by images of negative first classes, whose span $B_-$ in $\mathcal G[\lambda]$ is nondegenerate. In (199) use representatives made orthogonal to $B_-$ by subtracting bottom first Selmers, or equivalently compute the pairing after orthogonal projection off $B_-$. This projection is essential if the negative pair is present. After projection the lifts are unique in $\mathcal G$, because the full negative $\lambda$-kernel is $B_-$. The pairing on their span is $\mathbf F_3$-valued since all are killed by $\lambda^2=-3$, and its pullback to the three-dimensional positive radical quotient is alternating. Any actual positive first class admits an actual second lift and therefore belongs to its radical. At least one such class is nontorsion by the parity just proved. Under (199) this radical is exactly the line of $X$, so $X$ is actual. This yields the lower comparison as above.

Neither (198) by itself nor a nonzero alternating form with unspecified kernel proves that $X$ is actual. In particular (199) highlights the need to handle a specific higher entry between $X$ and $cw$ in the remaining cases.

## 4. A purely $w$-supported nonzero cost also suffices

This completes the reduction to (196) when every local first Kummer splits into $w,D_*$ blocks. Suppose $\ell_w$ is nonzero on $\mathcal H\cap(T_B^0)^\perp$ but zero on its pure $D_*$ subspace. Then it is nonzero on the pure $w$ subspace, since both $\mathcal H$ and $T_B^0$ are split. Write $y w$ for a tuple there with nonzero cost. Its scalar $y$ is orthogonal to every old positive label, in particular to $\psi$. We can use the following local identity.

At an old split site let $x_*$ be the local upper $X_{D_*}$, and let $s w$ be a pure $w$ first Kummer. The cost of $Q_w=P_w X$ against $s w$ is the first pairing of $s w$ against the $w$-bottom of an actual local second lift of $x_*$. Indeed $Q_w+x_*=X$, so the sum of any local second lifts of the two pure first classes differs from $N_2$ by a bottom first Kummer. Projecting that first Kummer onto $w$ keeps it locally Kummer by the splitting assumption. Subtract the lift of $Q_w$ from $P_wN_2$ and take the $w$-pairing. This proves the identity modulo the common choice of sign. In particular the cross entry of a global first class supported in $D_*$ against one on $w$ is read locally by this same formula when the former has upper $x_*$ there. To verify the global statement, choose a global second cohomology lift of the $D_*$ class and project to $D_*$, using the first action as for (118) of [C25/axis-partners.md](../C25/axis-partners.md). It contributes zero on $w$ everywhere. At every switch include $j_1,j_2$ in the fixed root data, so the cross term in the local torsion lifts vanishes at all new support; it also vanishes at the retained inert sites. In the present application these data are in the preseed elementary span, and all the switches respect it.

Use the following additional positive tuples, assigning repeated identical copies of each old split completion. All three use disjoint copies except for the stated overlap.
* Put $y_1w=yw$ on one copy of the old list.
* Put $y_2w=yw,-yw$ on two other copies.
* Put $Y_*$ equal to $X_{D_*}$ on three copies, one of them the first copy used by $y_2w$, the other two new.

All are zero elsewhere for now. The first two have scalar rank costs zero against the old labels by construction. The third has zero linear and scalar quadratic costs by triple cancellation. The single overlap adds only the scalar cost of $y$ against $\psi$, which is zero. Add dedicated identical triples, with untouched comparison copies, on separate spanning probes to realize precisely the indicated sign and block of each vector. For each of the first two tuples it suffices to use $\tau w$ at a $b$-axis triple. Indeed a scalar multiple along $d$ or $r$ alone of this scalar cannot meet the nonzero off-diagonal $b$ graph. For the third tuple use both $d,r$ basis triples of [invariant.md](invariant.md) §3. These triples add no linear or quadratic scalar costs or primary values. Keep the new assignments disjoint from all the other dedicated probes. By the local identity, the following entries hold up to nonzero fixed normalizations:
$$
  (cw,y_1w)\ne0,\qquad (cw,y_2w)=(cw,Y_*)=0,\qquad
                                (y_2w,Y_*)\ne0 .                    \tag{211}
$$
For the last entry, only the overlapping copy contributes, giving exactly the nonzero functional on $yw$ up to sign. Thus these four positive classes modulo torsion and the mark give a nondegenerate matrix, irrespective of the other entries.

In the $D_*$ block the fixed dimensions must be $3,3$. On the positive side take $Dd,X_{D_*},Y_*$. For $f_r=1$ take the negative classes $Dr,T_r,Z$ of [invariant.md](invariant.md) §3 with the commutator probe disjoint from these assignments. For $f_r=0$ take $Dr,z_1r,z_2r$ of (191) by its preparatory step and (192). In the latter case the two optional $z_iw$ if present are orthogonal to $cw,Y_*$. For $cw$ use the calculation in §6 of that note; for $Y_*$ use the block comparison and disjoint supports, including zero $Y_*$ at the first preparatory switches, and the zero off-block entries at the terminal switches. The entries of these optional classes with $y_1 w,y_2 w$ need not vanish. However the latter span an isotropic subspace **in the inverse matrix** of the quartet (211) on the corresponding dual coordinates, since the complementary rows $cw,Y_*$ pair to zero and their two-by-two pairing with $y_1 w,y_2 w$ is invertible. Equivalently add multiples of $cw,Y_*$ to each $z_i w$ to remove its two unspecified entries. This leaves their mutual nonzero pairing unchanged. The adjustable negative and optional positive pairings of (192) are therefore still sufficient.

On $w$ the dimensions are $4+2\nu,0$, taking $\nu=1$ just for the optional pair. Use $n=5+2\nu$ retained inert places, preparing seven instead of five in [extended.md](extended.md) §2 if necessary. The joint incidence estimate of [invariant.md](invariant.md) §5 now applies word for word, and the same lower argument finishes. If a preparatory switch is needed, keep the original copies of the tuples above at the old split sites, prescribing $z_1$ as zero there; introduce $z_2$ only on its dedicated sites. Later identical copies of the original list may be used instead, with single, double and triple assignments just as specified. This preserves all the stated costs. The $w$- and $D_*$-dimensions and prescribed tuples involve only boundedly many scalar labels even if the tuples have large support.

Together §§2 and 4 show that failure of the right hand side of (196) suffices for conditional stopping under (184). In the remaining case see [secondary.md](secondary.md) for a different use of the explicit correction (195).
