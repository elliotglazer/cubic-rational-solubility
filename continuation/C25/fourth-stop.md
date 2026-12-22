# C25. Fourth-level stopping in the first commuting row

Use the common assumptions of [projected-stop.md](projected-stop.md), including full rotations, the compatible geometric seed and probes, finite mixed three-primary Sha over the final positive field on the terminal twist, and the one-polynomial rational prime-value conjecture, here allowing at most **four successive uses**. In particular $U=\gamma$, with $P$ the signed orthogonal projector onto $w$ and $L$ the negative commutant of that note. In this case [C12/fourth.md](../C12/fourth.md) does not directly apply. Write $R=LX$ and $j=J_{dr}$ on the rotation kernel $\Gamma=\ker(b,\psi,\gamma)$ after scalar removal. Assume (230) and (241) of C12/fourth.md, i.e.
$$
\begin{gathered}
               C_2=P N_2\ \text{second Selmer},\qquad
                    [P,\rho]=0\bmod\lambda^3,\\
  ([P,\rho]/\lambda^3)_{wd}=0,\qquad
               ([P,\rho]/\lambda^3)_{wr}=\beta_0 b+\kappa\psi
                             \quad\bmod\lambda,\\
 \omega=\rho_{wd}/\lambda^4\bmod\lambda
                 \text{ nonzero on }\Gamma\cap G_{K(\mu_9)} .        \tag{173}
\end{gathered}
$$
Here the last line is automatic if $\kappa\ne0$, by $d\omega=-(\beta_0 b+\kappa\psi)\cup b$ and the commutator of $\psi,b$. We allow $\beta_0=\kappa=0$, which is the case of a projector through length four. Assume also
$$
                   R\text{ fails first Selmer}\quad
                  \text{or}\quad j\ne0\text{ on }\Gamma .            \tag{174}
$$
We prove conditional actualness of the mark and the lower comparison on a common twist. In contrast to the seed condition in projected-stop.md, here it is enough to begin with the indicated compatible second Selmer. When $R$ is present we will adjust its cost separately. The assumptions do not assert the nonvanishing of either action test on every arithmetic input.

## 1. The collision needs only the projected scalar action

Use the Frobenius construction in (232) of C12/fourth.md, **omitting** the nested commutator. Since $U=\gamma$, that commutator cannot be used. After adjusting the cyclotomic value by a cube and multiplying by the signed conjugate, the old mixed action has zero first and second terms and a possible third term $D_3$ only between $d,r$. The signed cancellation uses the zero $w,r$ entry on $\Gamma$ in (173). The $w,d$ fourth entry remains nonzero: the conjugate doubles it and the cube contributes zero by the displayed differential of $\omega$. Adjusting $c,\tau$ and killing the two elliptic and one mixed second torsors by the four translations of (232) do not affect this statement. Equivalently the commutators in §2 of [dual-stop.md](dual-stop.md) realize precisely those translations. In each such translation the second input fixes the old action and kills $b,\psi$. At the chosen good split prime with $\mu_{27}$ the resulting old action thus satisfies
$$
          \rho_*=1+\lambda^3 D_3+\lambda^4 D_4\bmod\lambda^5,\qquad
                P D_3=D_3 P=0,\quad (D_4)_{wd}\ne0 .                \tag{175}
$$
The fourth digit here uses integer lifts of the preceding entries, zero outside the indicated pair. In particular the $w,w$ and $w,d$ comparison uses no lift of a nonzero third entry. By the polarization identity the fourth $w,w$ entry is zero and the $w,d$ entry is skew to the $d,w$ one. Indeed the integral signed norms have no order-one term and all products of the order-three corrections have order at least six.

Repeat [fourth-collision.md](fourth-collision.md) §§1–4 with (175). The comparison on the marked line and at the branches through level two uses only the old splitting through level three. In the local primitive (146) the fourth projection commutes with the action and is self-adjoint, even though the action on the **other** block need not be scalar. Every term in (146) depends only on the $w$ projections. Thus one may compute the primitive on this block alone, where the old action is still trivial through level four. In (147) the comparison with an actual lift uses its $w$ projection on this block, since $y=P x$ is supported there. At a complete branch the actual fourth torsion cocycle projected onto $w$ differs from the scalar reference on $w$ by
$$
                         \lambda^3 a_i P D_4 e .
$$
Indeed all terms involving $D_3$ are killed on the left by $P$, including its product with a scalar and with the lifting vector's first correction. This proves (148) with $D_4$ in place of the fourth reading, including the nonzero evaluation. At zero and the collision the projected unramified comparison still applies. Thus we set
$$
                                \langle[N_2],[C_2]\rangle=0.         \tag{176}
$$
All old probes are retained. If $R$ was absent its failed completion is retained. Where $R$ was present it is still first Selmer since $R$ is a first torsion Kummer at the fresh boundary places. We have not assumed that the collision preserves $\Phi_N(R)$.

When $R$ is present, use one preparatory split switch and assign a negative $T=y t$ on the two paired slopes for $j$, with opposite weights $\tau,-\tau$ and zero at the other old split places. Both $T,PT$ are first Selmer. By (153), $(R,T)_{\rm prim}\ne0$, since $t=d-w$. At new switches and retained inert places $X=0$ and the first scalar graph is preserved. Consequently $N_2\mapsto N_2+\lambda sT$ can set $\Phi_N(R)=0$. Make the simultaneous change $C_2\mapsto C_2+\lambda sPT$. This retains (176) by (239) of C12/fourth.md: on the paired probes and fresh switches $b=\psi=0$ so $P$ commutes through length four locally, and at the remaining split places the two tests are zero. The scalar costs, lower projection and primary quadratic term are precisely as for (207). No label of $T$ need be retained later.

## 2. A local third defect

Put $A=\beta_0\psi+\kappa b$. Use the third lift of $C_2$ with $D_0$ component $\lambda^2 A r$ in §7.1 of C12/fourth.md. At a scalar slope $a$ its projection agrees modulo local bottom Kummers with the projected actual one by $-a(\beta_0 b+\kappa\psi)=A$ on the two nonzero axes and vanishing of $b,\psi$ on the third. The exact comparison and all zero-cost probes therefore remain valid. If $R$ is present and $\Phi_C(R)\ne0$, condition (165) now applies and the minimal count concludes without any further use of (173).

Suppose that at some old split place a local third lift has $D_0$ component differing from $A r$ by a nonzero class modulo the projection of first Kummers. The scalar costs in §2 of C12/fourth.md apply with $U=\gamma$. Specifically choose a pure $D_0$ assignment $Z_v$ reading this defect. Against $Dd$ and $X-Q_w$ the two linear conditions on $(y,z)$ for $Z=y d+z r$ hold by isotropy. Two $Dr$ assignments at the nonzero $b$ axes remove the costs against $b,\psi$, a $Dd$ assignment at the $\gamma$ axis removes the cost against $\gamma$, and the two linear conditions remove the remaining costs. Opposite $Dr$ pairs on identical $b$ axes remove the quadratic cost $(y,z)$. These adjustments are on zero-defect sites. Consequently the assigned test gives $\Phi_C(Z)\ne0$. Add the standard basis triples and detector zeros. We detail the changes for the negative commutant.

* If $R$ fails, use the additional triple with $Z=X-Q_w$ of [dual-stop.md](dual-stop.md) §1 at a failed place, separate from the other assignments. This kills the opposite partner. Its cost against the third defect cancels by repetition. The dimensions, $\Phi_N(Z)=0$ control and conclusion are those of that section.
* If $R$ is present, we can assume $\Phi_C(R)=0$. First realize (156) of projected-stop.md with a positive $Y$ and $S=L Y$, using triples, the $j$ slope pair and (126). Thus $(R,S)_{\rm prim}\ne0$ and $\Phi_N(S)=0$. Use zero on the defect site and all future assigned copies. Then $\Phi_C(S)=0$ by triple cancellation and the zero-defect probe computations. In the next switch retain the scalar labels of $Y,S$ but no second lift of $Y$ is required. Prepare the just constructed $Z$ on disjoint copies, zero at the preceding switches. At its original support the old labels of $Y,S$ vanish. Hence the scalar adjustments work unchanged.

For the latter case, if every pure local $D_0$ first Kummer is preserved by $L$, take $Y'=L Z$. This preservation includes the new scalar sites automatically. If it fails at some place, take repeated copies witnessing the failure, inserting a pure $D_0$ class there three times into $Z$ and zero on a fourth copy. This excludes $L Z$ by subtraction. On disjoint copies of the same local data and on separate basis triples prepare an independent positive $Y'$ with its opposite mate excluded by that same failure. These additions have zero summed scalar costs and preserve the nonzero $\Phi_C(Z)$. At both stages choose the future supports in advance, splitting and repeating enough old places, or take identical copies above a place where the earlier partners were assigned zero. A failure of $L$ on a pure $D_0$ class need only be checked among the old exceptional places since the good unramified and scalar graphs are preserved. In either alternative there are exactly two new fixed classes $Z,Y'$, by the commutant calculation in projected-stop.md §1.

The target modulo torsions is then $X,Q_w,Y,Y'$ positive and $R,S,Z$ negative. The two blocks have dimensions $(2,0),(4,4)$ including torsions, so take $n=3$ and use the same coupled or separate incidence count. Prescribe $(Y,Y')_{\rm prim}\ne0$ with (122) for $Y$ and $\Phi_N(Z)=0$ with (126), using the independent main inertia differences as in (154). The negative primary radical is spanned by $Z'=Z+\xi R+\xi' S$. Since $\Phi_N$ vanishes on the three terms and $\Phi_C$ vanishes on $R,S$ but not $Z$, we have $\Phi_C(Z')\ne0$. The argument after (154) forces $X$ actual. Now $[N_2]$ is orthogonal to the entire negative first image, hence a multiple of $[Z']$, and (176) makes it zero. This settles every case with a local defect.

## 3. No local third defect

At all old places we may now use actual local third lifts of $C_2$ with $D_0$ component $\lambda^2 A r$. As in (234), the global lift with that prescribed component proves
$$
          \Phi_C(B)=0\quad\text{for any pure }D_0
                              \text{ negative first test }B.         \tag{177}
$$
Use the target (235) of C12/fourth.md,
$$
        X,\ Q_w,\ Y=u d+v r\quad(+),\qquad
                          S_1,\ S_2\quad(-),                         \tag{178}
$$
modulo torsions. All $S_i$ are pure $D_0$. We require $(S_1,S_2)_{\rm prim}\ne0$ and $\Phi_N(S_i)=0$.

If $R$ fails, add the triples excluding the opposite partner of each of $Y,S_1,S_2$ as in §2. For $Y$ use the same positive $X-Q_w$ on three copies with a zero comparison copy, and for the two negative ones use this value on disjoint triples with the opposite conjugation rule. Thus the absence of the negative commutant in C12/fourth.md §3 is replaced by these three independent local exclusions. All extra costs cancel in triples. Prepare $S_1$ on the preceding split switch as there, with $\Phi_N(S_1)=0$ by (126). At the switch attaining (178), the second readings (122) of $S_1$ and the independent third reading of $N_2$ give the other requirements.

If $R$ is present, set $S_1=R$, $S_2=L Y$. Use the triples of (156) and a paired $j$ assignment with $Y=\pm\tau r$ to force $(R,S_2)_{\rm prim}\ne0$. The two scalar labels of $Y$ produce exactly $Y,L Y$. No preparatory partner is needed. The value $\Phi_N(R)=0$ was arranged in §1, and $\Phi_N(S_2)=0$ uses (126) as in (156). Both cases have block dimensions $(2,0),(3,3)$, attained by the count of that section with $n=3$.

For the fourth pairing when $H=0$ in $P Y_2=\lambda H w$ use the following prescriptions already at the switch producing (178).

1. If $\beta_0=\kappa=0$, take the duplicated fixed Frobenius of (173) with two slopes one and zero, $Y=\pm\tau d$, as in §4 of C12/fourth.md. When $R$ is present this new $d$ assignment contributes nothing to $(R,L Y)$, since $L d=-r$ is orthogonal to (153). The $j$ pair itself may contribute to the fourth pairing. Choose the coefficient of the $d$ assignment to avoid cancellation, since its own fourth pairing has nonzero slope. The triples at failed places if used still cancel: one may choose identical fourth comparisons over the repeated copies, since the third-level $D_0$ discrepancy is zero there. Thus the required nonzero pairing holds.
2. Otherwise use (242)–(244) of C12/fourth.md §7, with $U=\gamma$. There is no case $U=0$. The available fourth-level readings are the primitives with differentials $-b\cup\psi$ and $-\gamma\cup b$, used respectively when $\beta_0\ne0$ or $\kappa\ne0$. They are independent of the additional $N_t$ commutator constraint as in §7.3 there. Use the nonzero main differences of $u$ or $v$ to prescribe the desired nonzero pairing. If $R$ is present, its primary entry with $L Y$ was entirely fixed at the old slopes and is unaffected by these choices. If it is absent, the (122) readings of $S_1$ are independent of all restrictions from $F$. In either case (126) remains independent. As in that reference the expression for the fourth cost uses only the prescribed upper $Y$ when $H=0$. Hence its nonvanishing can be arranged before knowing $H$.

In (178) all positive tests have zero primary row by alternation and the two given lifts, so $Y_2$ exists. Its $w$ bottom $H$ can be marked together with the old partner labels by the proof following (156) or (235). If $R$ is absent the two independent positive scalar labels from $S_i$ are excluded from any dependence of $H$ by the $r$ triples at the $b$ axes, as in (235). If $R$ is present the labels of $S_2$ are precisely the labels of $Y$, and the argument of (156) applies unchanged. Marking $H$ when nonzero gives no new fixed classes by the retained first tests on the field of (178).

## 4. Auxiliary and terminal switches

Use [projective-reading.md](projective-reading.md) with the indicated labels. The simultaneous extensions of $N_2,C_2,Y_2$, the free $Y$ third readings, and the extra reading for $H$ are precisely as in (149)–(151). Take $T=z r$ and, only if $H\ne0$, $T'=y t$ on separate spare scalar sites with $X=Y=S_i=0$, as in (237) of C12/fourth.md. Require
$$
            (S_i,T)_{\rm prim}=(S_i,T')_{\rm prim}=0 .
$$
When $R$ is absent the independent (122) readings of the two $S_i$ give these controls as in that reference. **When $R$ is present they are automatic.** Indeed use $L N_2$ and $L Y_2$ as global second cohomological lifts of $R$ and $L Y$ respectively. At the chosen old supports and new switches the associated upper $X$ or $Y$ is zero. Their bottom first Kummers are preserved by $L$ in the scalar graph. At retained inert sites $y=0$, and the same local comparison with $T$ uses the splitting of the fixed action through length three there, so $L$ also preserves the second torsion graphs. Unramified comparisons elsewhere and disjoint supports give the assertion.

Use (151) to force $\Phi_Y(T)\ne0$ and, for $H\ne0$, the independent (122) for $H$ to give $\Phi_Y(PT')\ne0$. Apply (238). This retains (176) by (239), because $P$ commutes through length four on the supports of the variations and the old first graphs split there. It retains the zero $\Phi_N(S_i)$, as well as (177) by the local third comparison on the same supports. Choose the $T'$ coefficient first when needed to make $\langle[C_2],[Y_2]\rangle\ne0$. This pairing was already nonzero if $H=0$. Then choose the $T$ coefficient to make $\langle[N_2],[Y_2]\rangle=0$.

Finally omit $y,z$ and reattain (178) with the same marked classes by the terminal switch of C12/fourth.md §6. The failed-place tests and all inherited labels are retained. The vanishing and nonvanishing CT entries are retained by (175), (201) of the references there. The nondegenerate negative primary pair is unchanged, and the chosen second lifts of $X,Q_w$ annihilate that pair. Thus on projecting the positive second lifts off the negative pair, the only nonzero pairing up to alternation is that of $C_2,Y_2$. The signed square-order argument of (199) forces $X$ actual. Its chosen $N_2$ is then a negative first image orthogonal to a nondegenerate pair spanning that image, so is actual as well. This proves the lower comparison on the same terminal twist.

The four possible prime-value applications are either the adjustment with $T=y t$ in §1 or the preparation of $S_1$ in §3, then (178), then the auxiliary and terminal switches. These two preliminary uses are mutually exclusive. The local-defect cases use at most three. Nothing here covers every case with both $R$ present and $j$ zero on the rotation kernel.
