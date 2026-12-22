# C25. A nonzero internal skew character supported on the rotation axes

Use the setting and assumptions of [fourth-stop.md](fourth-stop.md) through (173), including the one-polynomial prime-value conjecture and finite mixed three-primary Sha on the terminal twist. Replace (174) by the following conditions, in the notation of (166)–(167) of [dual-stop.md](dual-stop.md).
$$
      R_2=L N_2\ \text{is second Selmer},\qquad
      [L,J]=\operatorname{diag}(0,-\kappa_0\gamma,\kappa_0\gamma),
      \qquad \kappa_0\ne0 .                                         \tag{179}
$$
Thus $R=LX$ survives. We also require a compatible seed on which
$$
              \Phi_N(R)=0,\qquad \langle[N_2],[C_2]\rangle=0,        \tag{180}
$$
or enough variation in §1 below to attain these two equalities. We prove conditional stopping with the exact lower comparison using at most four successive one-polynomial applications. The new step is to use both signs of two different pure $D_0$ tests and give just one sign a nonzero primary pair.

## 1. The joint seed condition

On $\Gamma'=\ker(b,\psi,\gamma)\cap G_{K(\mu_9)}$ take the joint readings
$$
                          a=(B_3 e)_r,\qquad\omega                    \tag{181}
$$
of (164) and (173). These are additive there. The simultaneous variation of the two entries of (180) contains their joint image up to fixed nonzero coordinate factors. As always the unchanged entries also scale by the degree of the prime-to-three extension of constants. In particular it suffices that the joint image have rank two, or that $\Phi_N(R)=0$ already and $\omega$ be nonzero on the kernel of $a$ there.

In fact use §1 of fourth-stop.md, retaining the possibly nonzero $D_3$ on the other block in (175). The cube adjusting the cyclotomic value does not change $a$. The order-three term of an action cube, when the first digit is $B$, is $B^3-B=0$ since the matrices on $D_0$ are simultaneously diagonalizable over $\mathbf F_3$, and the $w$ block is scalar. The cube also has zero $\omega$. Multiplication by the signed conjugate doubles both readings, by the opposite signs of the $r,e$ entries at odd order and the equal signs of $w,d$ at even order. The adjustments of the scalar, upper and second translations of (164) preserve the readings. Thus at this same prime the third comparison (142) gives the first change via $a$, and the projected fourth comparison of (175) gives the second via $\omega$. These comparisons also apply with either entry zero. Use independent selected copies as in (164). Applying $L$ to the new second class preserves its local Kummer conditions by the proof after (166). The analogous assertion for $P$ is part of the fourth comparison.

When $\kappa\ne0$ in (173), the commutator on a pure $\psi,b$ pair has nonzero $\omega$ and zero $a$. Indeed the first action on the pure $\psi$ element is zero after removal of the twist, and its second action is scalar by (179), polarization and vanishing of the cross block. Thus the old commutator vanishes through degree three. This verifies the second sufficient test when $\Phi_N(R)$ is already zero, and rank two if $a$ is nonzero anywhere on $\Gamma'$.

If $\Phi_C(R)\ne0$ use the minimal terminal argument following (165), since (180) already holds. In what follows suppose
$$
                              \Phi_C(R)=0 .                          \tag{182}
$$
All arguments use the marked split switches and the conventions for copies, basis triples, global detection zeros, retained inert scalar places and repeated field extensions of [projected-stop.md](projected-stop.md) §1. In particular $n=3$. At every such switch $R_2=L N_2$ continues to be second Selmer and is a coboundary on the complete branches, as in (170).

## 2. A nonzero local third discrepancy

Use the corrected lift with $D_0$ component $\lambda^2 A r$, where $A=\beta_0\psi+\kappa b$, as in fourth-stop.md §2. If some old place has nonzero discrepancy modulo projected first Kummers, assign a negative pure $D_0$ tuple $S$ reading that discrepancy. The assignments correcting all scalar costs on the two $b$ axes and the $\gamma$ axis are those of that section. Include the two basis triples and detector zeros. We obtain $\Phi_C(S)\ne0$. If $L$ preserves the pure $D_0$ first Kummers at all old places take $Y=L S$. Otherwise exclude $LS$ by the repeated failure on three additional copies and a zero comparison, and assign an independent positive $Y$ on disjoint copies, with $LY$ excluded by the same test. These extra triples have zero summed costs. All these assignments can be made in one switch.

The first quotient modulo torsions is exactly
$$
                     X,\ Q_w,\ Y\quad(+),\qquad R,\ S\quad(-).       \tag{183}
$$
Indeed the basis and failure tests give this fixed list by the argument of fourth-stop.md §2. The block dimensions with torsions are $(2,0),(3,3)$, so the count at (156) applies. All primary entries are zero by the lifts $N_2,C_2,R_2$, the signs and alternation. Require also
$$
                       \Phi_N(S)=0,\qquad \Phi_{R_2}(Y)\ne0 .        \tag{184}
$$
For $Y=LS$ the readings of (172), followed by (126), give (184) exactly as in dual-stop.md §4. In the independent case the $r$ coordinate of $S$ and the $d$ coordinate of $Y$ have independent main difference vectors. Indeed the disjoint triples make all their nonzero linear combinations nonzero assigned tuples, and detection zeros exclude all such combinations from the old global space. In the cohomological comparison (172), the third $r$ reading of $N_2$ pairs against $S_r$ in the first equation and against $-Y_d$ in the second. This uses $L$ just on the fresh graph and the cohomological lifts, with no assumption on $LY$ at the old places. All other readings and all old costs can be fixed first. Hence (126) gives (184) in this case too.

Use §5 of dual-stop.md with the positive second lift of $Y$ and one auxiliary $T=z r$ to make its pairing with $[N_2]$ zero. In the independent case the extra condition $(S,T)_{\rm prim}=0$ uses (122) for the labels of $S$, independent of the readings of $Y$ in (151). The $w$ bottom label of the positive lift, if nonzero, is independent of these labels as well, by the untouched $b$ probes and disjoint $d$ or $r$ triples as after (156). The other orthogonalities follow by that same argument. In particular $\Phi_C(T)=0$ because its support is disjoint from the old discrepancy and the new graphs have $X=b=\psi=0$. Restore (183) at the terminal switch with the indicated labels. The two independent secondary rows of the positive lifts of $Q_w,Y$ and the zero row of the lift of $X$ give precisely the conclusion of dual-stop.md §5, including actualness of $N_2$.

## 3. Two signs with different primary pairings

We may now suppose there is no such discrepancy, hence (177) holds for every negative pure $D_0$ test. Write
$$
            Y_i=u_i d+v_i r\quad(+),\qquad S_i=L Y_i\quad(-)
                          \qquad (i=1,2).
$$
Here the subscripts index **first** classes. Write $B_2$ for a second lift of $Y_2$.

First prepare $Y_1,S_1$ on the basis triples, with extra zeros as above. At two identical split copies of a third-axis probe choose
$$
                 b=\psi=c=0,\quad \gamma\ne0\ \text{unramified},
       \qquad Y_1=\pm(\tau+\gamma)d,\quad
                       Y_2=\pm(\tau+\gamma)r.                        \tag{185}
$$
The ramified $\tau$ is the same on the two copies. Use matching signs on each copy, interchanged on the second. The assignment to $Y_2$ is reserved for the next switch. Give $Y_1$ zero on all the future basis triples and other extra supports. The opposite weights of (185) have zero scalar costs against fixed labels. The costs against one another are zero individually since they lie on the same scalar line. At the first switch prescribe
$$
                      \Phi_N(S_1)=0,\qquad\Phi_{R_2}(Y_1)\ne0         \tag{186}
$$
by (172) and (126). No first bound is needed on this switch.

On the next switch mark $u_1,v_1$. Assign $Y_2$ on disjoint basis triples, the reserved two copies in (185), and the optional slope pair in §4, with fresh detector zeros. The old labels of $Y_1$ vanish at these other sites. Above the reserved copies use just one pair and zero assignments on any extra copies. By the same commutant tests and count as (154) attain precisely
$$
              X,\ Q_w,\ Y_1,\ Y_2\quad(+),\qquad
                              R,\ S_1,\ S_2\quad(-)                  \tag{187}
$$
modulo torsions. Indeed the block dimensions are $(2,0),(4,4)$ with torsions, and the disjoint basis triples still test each coefficient map separately. Impose
$$
                (Y_1,Y_2)_{\rm prim}=0,\qquad
                (S_1,S_2)_{\rm prim}\ne0 .                          \tag{188}
$$
The first value can be prescribed by the two independent ordinary second readings (122) of $Y_1$. The second then follows automatically.

To see this take a second cohomological lift of $Y_1$ projected to $D_0$. Its image under $L$ lifts $S_1$. In the difference of the two primary comparisons all global terms cancel by $L^2=1$ and self-adjointness on $D_0$ modulo $\lambda$. At a place where $Y_1=0$ take zero actual lifts of the uppers. Where $Y_2=0$ there is nothing to pair. At unramified good places take unramified comparisons. At retained inert places the old untwisted actions split through level three, so $L$ preserves the relevant second torsion graphs. At the two remaining places (185) the first Kummers are $D m_i$ with $m_1=\pm d,m_2=\pm r$ and $D=\tau I+B$. Compare the second torsion Kummer of $m_1$ with that of $L m_1$. Up to the common nonzero orientation the difference paired with $S_2$ is
$$
                       \beta([L,J]m_1,L Dm_2) .                     \tag{189}
$$
Indeed the two first digits agree and the second difference is the commutator, as in (153). Any change of the torsion representatives adds a local first Kummer. The two terms from (185) have matching signs in their products and each is a fixed unit times $\kappa_0\gamma\cup\tau$, nonzero by tame duality. Conjugate places double these contributions. This proves (188).

## 4. Simultaneous higher comparisons

In arranging (187) impose also
$$
                     \Phi_N(S_2)=0,\qquad \Phi_{R_2}(Y_2)=0 .        \tag{190}
$$
Thus $Y_2$ is in the primary radical by (188), the signed orthogonality and the second lifts of the two other fixed positive tests. Choose a positive second Selmer lift $B_2$, with $P B_2=\lambda H w$. If $H=0$ we also need
$$
                       \langle[C_2],[B_2]\rangle\ne0.              \tag{191}
$$
Here is the order of the choices, including the provision for (191) **before** knowing $H$.

* When $\beta_0=\kappa=0$ in (173), use a pair of slopes $1,0$ at the same fixed Frobenius detecting $\omega$, with $Y_2=\pm\tau d$ and $Y_1=0$. This gives (191) by the fourth calculation in fourth-stop.md §3. The additional pair (185) contributes zero in total. The fourth cost depends only on the upper $Y_2$, and identical local comparisons can be used at those two places. The basis triples likewise cancel.
* Otherwise use the regularized values (244) in [C12/fourth.md](../C12/fourth.md), with $U=\gamma$. Their primitives have alternating differentials $-b\wedge\psi,-\gamma\wedge b$. At least one occurs with nonzero coefficient. The nonzero main differences of both $u_2,v_2$ permit the nonzero fourth cost. This is the expression for the pairing when $H=0$, using only the upper, as in §7.2 there.
* Next use $H_r$ of (172), with differential $\kappa_0\gamma\cup\psi$, to set $\Phi_{R_2}(Y_2)-\Phi_N(S_2)=0$. Its coefficient uses the nonzero main differences of $v_2$. The alternating form $\gamma\wedge\psi$ is independent of the two for (244). As usual the $\gamma,c$ commutator compensates any $N_t$ constraint, without changing any of the three readings. The $H_d$ reading may have been fixed already.
* Then prescribe the ordinary (122) values of $Y_1$ for (188), independently of the preceding restrictions from $F$, and finally (126) for $\Phi_N(S_2)=0$ using the main differences of $u_2$. This proves (190).

All these prescriptions use the normalized residual-prime rule (127). The earlier values (180), (182), (186) persist up to nonzero degree by (175), (201). Also
$$
                            \Phi_C(S_1)=\Phi_C(S_2)=0                \tag{192}
$$
by (177). The two untouched $b$ axes and the $d$ triples of each $Y_i$ force $H$, if nonzero, independent of $b,\psi,v_1,v_2$ by the argument after (156). Marking it in the next switches creates no additional first tuples by that same argument, since all their first local conditions were already tested in (187).

## 5. The auxiliary comparison and the terminal first space

Use [projective-reading.md](projective-reading.md) §3 with $B_2$ and $N_2$, marking the labels of both $Y_i$ and the possible $H$. Prepare negative $T=z r$ and, when $H\ne0$, $T'=y t$ on separate spare slope-zero scalar sites with $X=Y_1=Y_2=0$ as in (237). For $A_*=T,T'$ impose
$$
                         (S_i,A_*)_{\rm prim}=0\quad(i=1,2).
$$
For $i=1$ use the two (122) readings on the independent labels of $S_1$, with the independent scalar main differences of $z,y$. The $r$ entry pairs with $T$, and the $d$ entry with $T'$ whose projection to $D_0$ is $y d$. For $i=2$ the global lift $L B_2$ gives zero automatically on these supports, since at old split supports and new switches the upper is zero and the local first scalar graph is preserved by $L$. At retained inert places apply the splitting through length three as before. We also have
$$
                       (Y_i,L A_*)_{\rm prim}
                             =(S_i,A_*)_{\rm prim}=0 .               \tag{193}
$$
Here $L A_*$ is first Selmer on the scalar supports. Compare a cohomological second lift of $Y_i$ projected to $D_0$ with its image under $L$, as in (189). The discrepancy is zero on every common support by the same local comparisons. In particular (193) does not require $Y_1$ to have remained in the primary radical on the intervening field.

Use (151) to prescribe $\Phi_{B_2}(T)\ne0$ and, if $H\ne0$, use (122) on $H$ for $\Phi_{B_2}(P T')\ne0$. These readings are independent of the preceding ones. Make the changes
$$
            N_2\longmapsto N_2+\lambda(sT+s'T'),\qquad
                         C_2=P N_2,\qquad R_2=L N_2.               \tag{194}
$$
Their $e$ projection is unchanged in the compatible mixed comparison. The second and third assignments are second Selmer since $P,L$ preserve the first graphs on the chosen supports. Equation (193) preserves (186), (190), and $R_2$ being a second lift gives the primary zero protecting $\Phi_N(R)$. The zero between $N_2,C_2$ persists by (239), since $b=\psi=0$ at the supports of the changes and the upper there is zero. The same local comparison retains (177), hence (182), (192). More explicitly the new part of $C_2$ is the bottom of a pure $w$ label on these scalar graphs, admitting a local third correction with zero $D_0$ component. At the other places use the old correction. First choose $s'$ to obtain (191) when $H\ne0$, omitting it otherwise. Then choose $s$ to set
$$
                         \langle[N_2],[B_2]\rangle=0 .              \tag{195}
$$

At the terminal switch omit $y,z$ and realize (187) again. The comparison preserving the second lifts of $N_2,C_2,B_2$ is (151), with $R_2$ extended by $L N_2$. It retains the pairings (180), (191), (195) by (201) and all indicated pairings against the marked first classes by (175), as in fourth-stop.md §4. The pairings (188) persist by the corresponding first-class comparison. The same fixed tuple counts use the unchanged old copies, and the extra scalar labels of the auxiliary switch are no longer imposed. This uses four successive prime-value applications in all, for the preparation of $Y_1$, (187), the auxiliary and the terminal switches.

## 6. Stopping and the lower comparison

Modulo torsions, the positive primary radical is the entire four-dimensional positive part in (187), and the negative radical is generated by $R$. The pairing of a second lift with a primary radical test is independent of its bottom first correction. Thus (186) excludes $R$ from actual classes and excludes a nonzero $Y_1$ coefficient of any actual positive class, by adjointness of $\lambda$ and (180), (182), (190). It remains to test $X,Q_w,Y_2$.

Subtract bottom first classes from $B_2$ to annihilate the nondegenerate pair $S_1,S_2$. This changes neither (191) nor (195), since $N_2,C_2$ already annihilate this pair. All three chosen second lifts now annihilate the whole negative first image, including $R$ by adjointness and (190). If a positive combination of the corresponding upper classes is actual, its chosen second lift maps into that negative first image. Its pairings with all three chosen lifts must therefore vanish. Equations (180), (191), (195) force just the $X$ line. The total first quotient dimension is seven, so the signed square-order argument with terminal finite mixed three-primary Sha gives a nonzero actual class. Consequently $X$ is actual.

Finally $[N_2]$ lies in the negative first image and is orthogonal to $S_1,S_2$. Thus only a multiple of $[R]$ remains. Its $e$ coordinate is a multiple of $-\psi$, an allowed contraction by the two actual elliptic points, as in (146) of [C12/compare.md](../C12/compare.md). This proves the exact lower comparison on the same twist. We have not concluded actualness of the specified $N_2$ itself in this last case.
