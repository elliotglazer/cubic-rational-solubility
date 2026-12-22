# C25. Stopping with the projected third action and the negative commutant

Use the first commuting row of [incidence.md](incidence.md), with the common geometric, seed and probe hypotheses, the one-polynomial prime-value conjecture of [C12/oneprime.md](../C12/oneprime.md), and finite mixed three-primary Sha on the terminal twist over the final positive field. We use this conjecture **at most three times successively**. We do not assume elliptic finiteness. Write $d=d_0,\ D_0=\langle d,r\rangle$, $P=P_w$, so $U=\gamma$ in [C12/third.md](../C12/third.md). We treat simultaneous survival of the two first tests $Q_w=P X=-cw$ and $R=L X=-\psi d+c r$. Here $Lw=0,\ Ld=-r,\ Lr=-d$. We make the following assumptions:
$$
\begin{gathered}
 P\text{ in an integral signed orthogonal basis commutes through }\lambda^3,\qquad
            C_2=P N_2\text{ is second Selmer},\\
 j=J_{dr}\ne0,\qquad (k_d,k_r)\ne(0,0)
                   \quad\text{on }\ker(b,\psi,\gamma).                \tag{152}
\end{gathered}
$$
These are the internal skew entry of the second digit after scalar removal, and the two entries (216)–(217) of C12/third.md, respectively. The first line is assumed on the compatible seed with $\Phi_N(R)=0$. Such a vanishing is available by constructing the mixed third Selmer first via (72) of [second.md](second.md), since $j\ne0$ is exactly the remaining internal skew reading after the two cross-block entries vanish. One tests the projected second condition on that reduction. No third Selmer condition is required subsequently.

**Conclusion.** On a common admissible terminal twist the mixed mark $X$ is actual and the exact lower comparison is soluble with the retained actual elliptic points. This is a conditional stopping argument using a second pairing, even when the primary radical is larger than the mark.

## 1. Preparations and conventions

We use [C12/split.md](../C12/split.md), (101)–(108), the choice of inert places in [imbalance.md](imbalance.md), and the proof after (119) of [axis-partners.md](axis-partners.md). At each new switch we use the original degree-nine parameter translated to the current input as in [defect-partner.md](defect-partner.md) §2. For the first such parameter choose a permissible general nodal line through the current seed. The earlier collision if used precedes this line choice. Each subsequent field change is disjoint from the needed finite data, preserving split copies of the listed old places. The final quadratic choice for each switch uses $n=1$ or $3$ of the earlier inert scalar sites, splitting the positive quadratic at all other exceptional places. After an initial choice of three such sites one may repeat with three again or keep just one. A retained inert scalar inertia stays primitive under quadratic ramification. Require the fixed actions through the needed precision trivial there before scalar twisting, and $X=0$ there. All constant scalar labels coming from the old input or the given higher actions are marked or retained by the probes as needed. The scalar label $\tau$ stays independent of the elementary data by retained untouched slope probes. The first labels $b,\psi,\gamma,c$ remain fixed through the split families.

Use the untouched copies of all the tests of (103). On separate repeated split good probes also prescribe the following:
* Paired slopes $1,0$ with $B=0$ and specified fixed Frobenius on the kernel in (152). The scalar $\tau$ has the same nonzero inertia orientation on both copies. In each pair with prescribed opposite weights the scalar costs against fixed labels cancel and the costs against $c,\tau$ vanish individually. Extra copies can be taken with slope zero at the same Frobenius. Use compensating units or split copies with identical orientation as in (110).
* Triples of identical split probes for each axis, and zero copies for comparison, as in [C12/secondary.md](../C12/secondary.md) §4. The local graph assignments $D m$ are made for both $m=d,r$ on different triples. The repeated assignments have zero sum in every fixed linear and quadratic scalar constraint. Use untouched separate copies for detecting the old labels. At places where the only values are on scalar lines the pairwise scalar costs are zero individually.
* Spare copies of the third-axis probes ($b=\psi=c=0$, $\gamma$ nonzero unramified) and scalar probes ($b=\psi=\gamma=0$) at which each of the initial assignments is zero unless specified. At later switches additional identical copies can be taken by the disjoint constant extensions, including identical values of every label previously made global.

For a local positive test $Y=u d+v r$ use $S=L Y=-v d-u r$ as a negative test. Both are first Selmer on the indicated graphs because $L$ commutes with the first action. The triples force exactly these two additional fixed tuples on the labels $u,v$, of negative and positive scalar signs. Indeed a coefficient map $D_0\to M$ subtracting the old-label values at each zero copy must commute with all the first matrices. The $b$ matrix kills $w$ and is invertible on $D_0$, so the image lies in $D_0$. Its commutant there consists of the scalar identity and the exchange of $d,r$, which have opposite signs. This works also with a second test on disjoint copies. The labels are independent of the old ones by inertia differences. At the inert sites the positive scalar is zero and negative scalars are in the scalar line, so these tests are locally admissible there. We apply (101) to exactly the indicated tuples. A future old support is protected by prescribing zero early, or the indicated specific value if desired. Whenever a main inertia difference is needed for a new scalar label, enlarge the old split set with extra split good zeros to exclude it from $G_0^\pm$, as in (123). This is possible because the tuples at their assigned old supports are nonzero, whereas all classes meeting the unchanged local conditions elsewhere form a finite space. All scalar controls (122), (127), (149), (151) are applied before the relevant prime-value step.

For the primary pairing of $R$ use the global second lift $L N_2$. On a slope-$a$ probe its discrepancy is, up to the common pairing orientation,
$$
                        a[L,J]e=a j d\pmod{\tau M}.                  \tag{153}
$$
Here $J$ is block diagonal, with internal skew matrix $\left(\begin{smallmatrix}0&j\\-j&0\end{smallmatrix}\right)$ on $D_0$, plus a scalar, on the indicated kernel. This is (70). The upper $R$ vanishes at new switches, and $L$ preserves the scalar graph there, so these give no primary cost. The repeated triples cancel. Both $X$ and $Q_w$ have second Selmer lifts and hence zero primary rows.

Every inherited second lift used below has a global third cohomological lift over the split family as in [C12/extended.md](../C12/extended.md) §1. Keep all necessary complete-boundary trivializations. Pairings with a previously marked first test persist by (175), and between specified second lifts by (201) of C12/secondary.md. This means multiplication by the extension degree on changing constants. All degree-three changes for these comparisons can be made after the separated comparisons, preserving the single orbit and all non-descent conditions by (174).

## 2. The case $k_r\ne0$

Use a preparatory switch. Choose a negative test $T=y r$ on a slope pair for $k_r$ with opposite weights $\tau,-\tau$ and zero elsewhere. Its old costs satisfy the scalar conditions and $P T=0$. At the same time prepare $Y,S$ by the triples and a separate slope pair for $j$ with $Y=\pm\tau r$, giving
$$
                      (R,S)_{\rm prim}\ne0
$$
by (153). No rank bound is needed on this switch. By (218) of C12/third.md,
$$
          \Phi_C(T)\ne0,\qquad (R,T)_{\rm prim}=0.
$$
Indeed $T$ reads $k_r$ at the first slope and is orthogonal to the $d$ discrepancy of (153). At new switches $X=0$, the graph is scalar and the difference formula (218) gives zero. The same applies at retained inert sites. Change $N_2$ by $\lambda s T$ to make $\langle[N_2],[C_2]\rangle=0$. This preserves $C_2=P N_2$, the lower comparison since $T$ has no $e$ coordinate, and $\Phi_N(R)=0$.

If $\Phi_C(R)\ne0$, omit all extra labels at the final switch. The target is $X,Q_w$ positive and $R$ negative modulo torsions; the block dimensions including torsions are $(2,0)$ on $w$ and $(2,2)$ on $D_0$. Take $n=3$. These are attained by (106) and the count after (119), since the full difference is two and the inequality on the block differences is equality. The argument in §5 of C12/secondary.md with $R$ in place of $Z$ gives the conclusion.

Otherwise mark the two scalar labels of $Y,S$ only, in addition to the standard data. Add a fresh negative tuple $Z$ on $D_0$, with its positive partner $L Z$, using new triples with the two basis vectors and one new $k_r$ slope pair with $Z=\pm\tau r$. Use disjoint old supports from $Y,S$. Thus
$$
          (R,Z)_{\rm prim}=0,\qquad \Phi_C(Z)\ne0
$$
by (153) and (218). All fixed costs cancel as above. The resulting target first quotient is
$$
    \begin{array}{c|c}
       +& X,\ Q_w,\ Y,\ LZ\\
       -& R,\ S,\ Z .
    \end{array}                                                      \tag{154}
$$
Use $n=3$. The block dimensions including torsions are $(2,0)$ and $(4,4)$. The incidence argument of §1 gives exactly (154), whether there is local coupling or not.

Impose $(Y,L Z)_{\rm prim}\ne0$ via the two second readings (122) for the labels of $Y$ in its global second cohomology lift. These readings are independent by the first comparison, allowing either nonzero main difference vector of $L Z$. Use (126)–(127) independently to arrange $\Phi_N(Z)=0$ via the $r$ component. At the new switches $\Phi_C(Z)$ is unaffected because $P Z=0$ and $X=0$. The earlier zero costs against $R$ persist. Thus the primary radical has positive part $X,Q_w$ and negative part $Z'=Z+\alpha R$ for the scalar giving orthogonality to $S$. We have
$$
                      \Phi_N(Z')=0,\qquad \Phi_C(Z')\ne0.
$$
By the signed square-order and radical argument of C12/secondary.md §5 the only possible actual line modulo torsions is $X$, and it is actual since (154) has odd total dimension. More explicitly an actual class belongs to the radical, and pairings of any of its second lifts with radical tests vanish, because one can replace the lift by an actual one with difference a bottom first class. The displayed costs exclude the negative line and the other positive direction.

Now $[N_2]$ is a negative first image. Its vanishing pairing with $R$ excludes the $S$ coefficient. Its pairing with $[C_2]$ is zero and $\Phi_C(R)=0$, so the $Z$ coefficient is zero as well. Only $R$ remains. Its $e$ projection is $-\psi$, an allowed contraction by the two actual elliptic points. This proves the lower comparison by the argument of (146) in [C12/compare.md](../C12/compare.md) §2, which here needs only the indicated representative of $[N_2]$.

## 3. The case $k_d\ne0$, first switch

This argument also works when the nonzero $k_d$ is proportional to $j$ on the rotation kernel. Apply [fourth-collision.md](fourth-collision.md) first. We have
$$
              \Phi_N(R)=0,\qquad\langle[N_2],[C_2]\rangle=0.          \tag{155}
$$
The old probes remain available. Prepare $Y,S$ as in §2 with the triples and $j$ slope pair. At a separate pair of identical old scalar probes of slope **zero** and fixed Frobenius detecting $k_d$ also put $Y=\pm\tau d$ in order, hence $S=\mp\tau r$. Reserve this last support for the third switch. The scalar costs at this pair are zero, and it adds nothing to (153).

Use $n=3$ and the fixed-space count to attain precisely
$$
    \begin{array}{c|c}
       + & X,\ Q_w,\ Y\\
       - & R,\ S
    \end{array}
       \qquad\text{modulo torsions},\qquad
       (R,S)_{\rm prim}\ne0,\quad \Phi_N(S)=0 .                      \tag{156}
$$
The block dimensions with torsions are $(2,0)$ and $(3,3)$. The nonzero primary pair is (153). The $r$ component of $S$ has a nonzero main difference vector by the choice on the $d$ triples and the extra detection zeros. Thus the last constraint follows from (126)–(127). Both equations of (155) persist. Here and below this incidence count permits bounded enlargements of the label spaces. With coupling, split repetitions make the two proper-support contributions in (106) arbitrarily small, using (108) with the bounded projected label dimensions; the excess from full support is at most $1+o(1)$ for the prescribed total difference. Without coupling the block dimensions are exactly those required by the two good-event argument after (119).

The first positive quotient has just the three indicated generators, of which $X,Q_w$ lift to second Selmer. Thus $Y$ is in the primary radical by alternation and has a signed second Selmer lift $Y_2$. This uses the primary radical description by Poitou duality and no finiteness. We do **not** assume that the $w$ component of this representative vanishes. Write
$$
                     P Y_2=\lambda H w .
$$
It is a positive scalar character $H$. If nonzero, it is independent of the other positive scalar labels $b,\psi,v$ (here $Y=u d+v r$). Indeed at a split $b$ axis the $w$ graph is the line $\tau$. The lower of $P Y_2$ lies on that graph since $Y$ has zero $w$ component and the scalar graph splits in blocks through the second Kummers. In detail a Kummer through level two on this ramified scalar graph comes from the second torsion Kummer for its inertia, modulo bottom first Kummers; the projected discrepancy is zero since $P$ commutes through length three. At the untouched two $b$ axes $v=0$, forcing the coefficients of $b,\psi$ to vanish by their independent unramified readings. On a $d$ triple of a $b$ axis the value $v=b$ is nonzero unramified, so that coefficient also vanishes. Negative scalar labels are independent by sign. The old slope and triple assignments retain the independence of $\tau$ modulo the other negative labels.

At all subsequent switches mark $u,v,H$ in the elementary data, omitting $H$ if zero. No further first tests are forced by $H$. Indeed every tuple on these labels and the old fixed ones, before adding new partners, would already be first Selmer on the field of (156) if it passes the old conditions. All labels are genuine global characters there. In subsequent extensions retain unchanged split copies of every relevant old split completion, split the old inert places not retained, and use the scalar lines at retained inert places. On the former inert sites $H=0$ because it is a positive scalar on the local first scalar line by the same through-length-three projection as above. The other labels already satisfy the scalar conditions there. Any possible old unramified conditions away from this list are automatic. The old $\tau$ tuple is represented by the new twist at every protected local comparison. Therefore (156) excludes additional first classes. In the uncoupled case in fact $H=0$, since a $w$ bottom then always lies in the local first graph wherever $Y$ is zero, and at its other supports the preceding graph computation applies. Thus $H w$ would itself be a negative first class on $w$, absent in (156).

## 4. Second switch and the two second-level pairings

Use [projective-reading.md](projective-reading.md) §§1–3 with these labels. In particular extend the chosen $Y_2$ as well as $N_2,C_2$, with both extra second defects split over the root fields. Require $Y,S$ zero at every new scalar support by their labels. At the previous scalar switches the first graphs already split, as needed in the projection computations.

Prepare two negative classes
$$
                         T=y r,\qquad Z_1=z_1 w
$$
on disjoint old supports, both disjoint from $Y,S$. Take $y=\tau$ at a spare slope-zero scalar site where $X=0$ and zero elsewhere. For $z_1$ use opposite weights $\tau,-\tau$ on a new pair of slopes $1,0$ for $k_d$. Also put $z_1=\pm(\tau-\gamma)$ on two identical spare copies of a third-axis probe with $Y=0$. Require all remaining split values zero. The copies may be taken after $H$ has been chosen. The differential costs against $b,\psi,\gamma,c,\tau,u,v$ cancel as above. Against $H$ the only opposite scalar here is $y$, which lies on the same scalar line at its support. Also $y$ and $z_1$ have disjoint supports. Thus the required scalar localization is admissible. As usual include extra detection zeros so neither scalar tuple is old global. Use $n=3$, with no exact bound on the first spaces this time.

There are three important orthogonalities:
$$
       (R,T)_{\rm prim}=(S,T)_{\rm prim}=(Z_1,T)_{\rm prim}=0,
                       \qquad \Phi_C(T)=0 .                          \tag{157}
$$
For $R$ this follows by (153) or $X=0$ on this support. For $S$ use the global second cohomological lift $L Y_2$. At the old support of $T$ and at the new scalar switches $Y=0$, so this is locally actual since $L$ preserves the first scalar graph. At retained inert sites $Y$ can be a scalar multiple of a torsion graph, and $L$ commutes through level three there by the initial fixed-action splitting. For $Z_1$ use any global second cohomology lift of $T$ projected to $D_0$. At a scalar switch a second torsion lift on that block is still supported on the block by (152), so it has zero cost against $Z_1$. At old sites the tests have disjoint supports and at retained inert sites $Z_1=0$. Finally use (218) against $T$ with $P T=0$ and $X=0$ wherever the new or old ramified $T$ is supported. The good unramified comparisons elsewhere contribute zero. These arguments use only first classes and the specific cohomological or Selmer lifts just indicated.

Prescribe
$$
                  \Phi_N(Z_1)=0,\qquad \Phi_Y(T)\ne0.                 \tag{158}
$$
Here $\Phi_Y$ denotes the functional of $Y_2$. In (127) use first (149) against the nonzero positive main difference vector of $z_1$, and then (151) against the nonzero negative one of $y$. These readings are independent of the scalar realization and of each other. Also
$$
                               \Phi_C(Z_1)\ne0 .                     \tag{159}
$$
Indeed $P Z_1=Z_1$. The difference $\Phi_C(Z_1)-\Phi_N(Z_1)$ is the comparison (218). At the slope-one member it is a nonzero multiple of $k_d$ paired with $\tau$, by (217), while the slope-zero member has no cost. At the third-axis copies $X=0$ and the first graph is preserved by $P$. At new switches the difference vanishes, and there is no cost at retained inert places.

Now set $N_2\leftarrow N_2+\lambda s T$ for the unique $s$ making $\langle[N_2],[Y_2]\rangle=0$, using (158). This retains the exact lower comparison since $e\perp r$. The projection $C_2$ does not change, and (157) retains all three zero pairings of $N_2$ against $R,S,Z_1$ and its zero pairing against $C_2$. This step does not assert $T$ will survive.

## 5. Third switch and stopping

Use the same split construction and (149)–(151) again, **omitting $y$** and marking $z_1$ as an additional positive scalar. The change of $N_2$ did not affect either $N_t$ or $P N_2$. The labels remain independent: the extra difference of $z_1$ on the two identical third-axis copies distinguishes it from all earlier characters including $H$. This difference also forces $z_1$ to occur only on $w$ in a first test, since the $w$ and $D_0$ lines there are distinct. Once this pure $w$ tuple is subtracted the argument after (156) excludes any further first test on these labels. In detail, in checking the earlier tuples one may use the unaltered copies of every old exceptional place. On the new second-switch sites the old first labels except $\tau$ vanish and the new scalar is the graph, so they create no additional freedom. A new angular test of type (122) can use weight $z_1$ independently of all previous weights.

Add **one** new negative tuple $Z_2=z_2 w$. On the reserved pair of identical slope-zero scalar probes of §3 with $Y=\pm\tau d$ put $z_2=\pm\tau$ with the same signs. Also use opposite weights $\pm(\tau-\gamma)$ on two new identical third-axis copies with all previous assignments there zero except possibly $H$ and the old fixed labels. At other split places put $z_2=0$. All scalar conditions hold, in particular the old $u$ and $z_2$ are on the same line at their common support. Use further detection zeros to put $z_2$ outside $G_0^+$. The difference on the two new third-axis copies again forces only the $w$ occurrence.

Take $n=1$. The fixed block dimensions with torsions are now $(2,2)$ and $(3,3)$. Thus the total difference is zero and the block count used for (156) gives exactly
$$
      \begin{array}{c|c}
        + & X,\ Q_w,\ Y\\
        - & R,\ S,\ Z_1,\ Z_2
      \end{array}
                       \qquad\text{modulo torsions}.                 \tag{160}
$$
The three positive classes have preserved second Selmer lifts. On the negative side the two $D_0$ classes $R,S$ retain their nonzero primary pairing. Their pairings with $Z_1,Z_2$ are zero. For the latter assertion one may project a second cohomological lift of either $D_0$ class to $D_0$ since the action splits through length two. At every common support the old graph splits in blocks through second torsion lifts by (152); if the $w$ test is zero one need not check the other class there. At every fresh scalar support the same comparison applies, and at retained inert places the $w$ tests vanish. The claim for the earlier $R,S$ pairing follows also by (153), with all triples preserved.

Prescribe together
$$
        (Z_1,Z_2)_{\rm prim}=0,\qquad
                      \Phi_N(Z_2)=0,\qquad \Phi_Y(Z_2)\ne0.          \tag{161}
$$
The first uses (122) for a cohomological second lift of $Z_1$, with weight $z_1$. The second uses (149). Both use the same nonzero main difference vector of $z_2$ and independent readings. If $H\ne0$, the last uses the independent third $w$ reading for $Y_2$ in §3 of projective-reading.md, with weight $H$. If $H=0$, take a global third lift of $Y_2$ supported in $D_0$. At the two common scalar probes the projected $w$ discrepancy is $\pm k_d$ up to orientation, by exactly the torsion calculation of (218) with $Y=\pm\tau d$. Paired with $z_2=\pm\tau$ these give twice the same nonzero value. Elsewhere on its support $Z_2$ meets $Y=0$ and a block scalar graph, so the discrepancy gives zero by commutation of $P$ through length three. In particular this nonzero value is already forced when $H=0$.

All earlier pairings involving $N_2,C_2,Y_2$ and the marked first tests persist by (175), and the two prescribed second-level zero pairings by (201). Also $\Phi_C(Z_2)=\Phi_N(Z_2)=0$ by (218) because $P Z_2=Z_2$ and $X=0$ on the relevant supports. Hence on the primary radical modulo torsion we have
$$
 \begin{array}{c|cc}
       & Z_1 & Z_2\\ \hline
      \Phi_N &0&0\\
      \Phi_C & *&0\\
      \Phi_Y & ?&*
 \end{array}                                                        \tag{162}
$$
where both stars are nonzero and the remaining entry is immaterial. This radical is precisely $X,Q_w,Y$ positive and $Z_1,Z_2$ negative, by (156), (160)–(161).

The signed square-order result and odd dimension seven in (160) force a nonzero actual class modulo torsions, using finite mixed three-primary Sha on this twist. Actual classes are in the primary radical. Both negative directions are excluded by (162) since their images must pair to zero with any second lift. In the positive directions, a second lift of an actual class pairs to zero with the negative primary radical because it differs from an actual lift by a bottom first class. Thus (162) forces $X$ actual. Now $[N_2]$ is in the negative first image. It pairs to zero with $R,S$, so it is in the span of $[Z_1],[Z_2]$. Its two prescribed zero pairings with $[C_2],[Y_2]$ force it to vanish by (162). Therefore $N_2$ itself is an actual second Kummer and the lower comparison follows immediately. This proves the stated conditional result in both cases of (152).
