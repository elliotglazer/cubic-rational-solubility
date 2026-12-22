# C25. The other off-diagonal reading in the first commuting row

Continue [axis-partners.md](axis-partners.md), [defect-partner.md](defect-partner.md) and [third-reading.md](third-reading.md). This is a conditional mixed rank and lower comparison argument using the same one-polynomial rational prime-value conjecture, applied at most twice successively, and finite mixed three-primary Sha only on the final twist. No elliptic Sha is assumed.

Write $A_2,C_2,D_2$ as in (72), restricted to the kernel of the rotations. Assume
$$
      D_2=0,\qquad J_0=A_2+C_2\ne0 .                                \tag{128}
$$
Keep the compatible marked seed and all the retained probe assumptions of [incidence.md](incidence.md). Write $\Phi_N$ for the signed sum of the local bottom errors of a global third lift of the mixed second Selmer $N$ paired against a first test, as in [C12/extended.md](../C12/extended.md) §1. It is independent of the global third lift by reciprocity. We require just the following additional seed condition:
$$
        \epsilon_L=0\quad\text{or}\quad \Phi_N(LX)=0 .                \tag{129}
$$
In particular if $A_2-C_2\ne0$, one may take the seed with a genuine mixed third Selmer by [second.md](second.md) §§1–2 and [commutator.md](commutator.md) §§3–6 under their hypotheses, before applying this note. The flags and coupling are tested on the resulting seed. If $A_2=C_2$ and $LX$ is Selmer, we have **not** proved (129) in general.

Under (128)–(129) one can attain the mixed primary radical modulo torsion exactly equal to $\langle X\rangle$ and the actual lower comparison on the same final twist.

## 1. Rows and fixed labels

In the basis $w,d_0,r$ of [incidence.md](incidence.md) the two commutators of (110) on the rotation kernel become
$$
          [P_w,J]e=J_0 r,\qquad
                    [L,J]e=J_0 w-C_2d_0 .                           \tag{130}
$$
The first computes the row of $P_wX=-cw$, so a sign changes on using $cw$. The second computes the row of $LX$. Use both scalar slopes $0,1$ with the same fixed Frobenius as in (110).

When necessary include the $w,r$ entry $j$ of the mixed second derivative in $F_0$ and in the fixed negative scalar labels $P$. It is globally additive, of negative sign, independent of scalar twisting, exactly as for the $w,d_0$ entry of [axis-partners.md](axis-partners.md) §1. Its restriction to the kernel is $-J_0$. It is independent of the old fixed labels by the paired scalar and $\gamma$ probes. An untouched scalar probe with $j$ nonzero forces any occurrence of $j$ in the old fixed spaces to have zero coefficient, since all other old labels are zero or a multiple of $\tau$ there. Include the fixed second action in the preseed data so that this extra reading is zero at the retained inert sites. In particular $j$ vanishes also at every switch in a family with this extra marking.

We use [C12/extended.md](../C12/extended.md) §1 on the single boundary, with the separated comparison of [third-reading.md](third-reading.md) when specified. Every old test with coefficients in the marked elementary labels retains its value of $\Phi_N$ up to the degree multiplier, even if the seed third lift has errors. Thus (129) persists if applicable. In the final comparison under finite mixed Sha, once $X$ is actual and Sha is killed by $\lambda$, the functional on a first test $H$ is the primary pairing of $[N]$ with $[H]$ up to a unit, by (175) of that reference. Here $[N]$ has negative sign. It is enough for the lower comparison that $[N]$ be represented by a negative first class whose $e$ coordinate is in $\langle b,\psi\rangle$, by [C12/compare.md](../C12/compare.md) §2.

When $\delta>0$ use [incidence.md](incidence.md) §6 directly, without adding $j$ to the root field, and retain (175). This gives the radical assertion by (109). The negative first quotient by torsion is either zero or exactly the symplectic pair $LX,Z$. In the latter case (129) puts $[N]$ in the span of $LX$, proving the required comparison. We henceforth take $\delta=0$, so $\epsilon_w=1$.

## 2. Bounded prescriptions on the two blocks

We will use the following local tuple in the $D_0$ block:
$$
        T=y d_0+z r\quad\text{negative},\qquad
        Y=LT=-z d_0-y r\quad\text{positive}.                         \tag{131}
$$
Here $y$ is a positive scalar tuple, $z$ a negative one. At a scalar pair with $J_0\ne0$ prescribe $y=\tau,-\tau$ and $z=0$. The slopes of that pair are either $1,0$ (type I) or $0,0$ (type II). Also use three identical copies of one nonzero $b$-axis graph, setting $(y,z)=(\tau,b)$ on each. On two further triples at the $\gamma$-axis put $(y,z)=(\tau+\gamma,0)$ and $(0,\tau+\gamma)$ respectively. Set both tuples zero elsewhere. Use distinct new copies for each such prescription, with untouched copies for the old-label detections.

Both tuples of (131) lie in their old local Kummers. On the $b$-axis the pairs $Dd_0,Dr$ are exchanged up to sign by $L$. On each of the other probes the two $D_0$ lines agree. Scalar pairings with all old opposite labels, including $j$ when present, cancel by the identical triples and the opposite scalar pair. The pairing of $y,z$ itself is zero by the same calculation. Each of the two scalars is independent modulo the corresponding old labels. Adjoining $z$ to $P$ and $y$ to $Q$ adds exactly $Y$ and $T$ to the fixed spaces on the positive and negative sides. Indeed the dedicated $\gamma$ triples exclude both from the $w$ line, and the nonzero $b$ graph forces equality of the two possible coefficients on each side. This remains true after the first implementation for a pair made into genuine global characters, by inspecting the retained copies of these same probes and using actual membership of $Y,T$ everywhere. Orthogonality and independence with earlier such pairs follow from disjoint supports on the retained places. For the first tuple realized globally, its scalar $z$ may be forced outside $G_0^-$ by (123). This may be repeated for a terminal tuple by adding good split places to the final $S$.

A separate scalar tuple on the $w$ line uses $\tau,-\tau$ at a scalar pair and $\tau-\gamma$ on a dedicated $\gamma$ triple, zero elsewhere. It adds just its own $w$ direction by the distinct $\gamma$ graphs. The scalar pair may be shared with one of (131), since all active coordinates there are multiples of $\tau$. Its $\gamma$ triple is separate.

## 3. The uncoupled case without $LX$

Take the preparatory $T_0=-\mu\psi d_0+u r$ of (120), with $LT_0$ absent. Use the extra marking $j$ if desired. At every probe reserved for (131) put $u=\mu c$ as in the proof of (120). Force $u\notin G_0^-$ by extending it by zero at extra split detection places as in (123); this extension is compatible with (120) if $\mu=0$. For $\mu=1$ the $d_0$ coordinate at extra good places is the unramified $-\psi$, so zero on $r$ is still a local Kummer by good reduction. All scalar costs there are zero. The old $G_0^-$ detection argument applies verbatim.

Apply the preparatory switch as in [defect-partner.md](defect-partner.md) §1, now using (127) to set
$$
                             \Phi_N(T_0)=0 .                         \tag{132}
$$
At the next switch include $u$ in $F_0$ and use one terminal pair (131) of type I instead of the pure $z$ of (124). The fixed spaces become
$$
      A_{\rm fix}=\langle Dw,Dd_0,X,cw,Y\rangle,\qquad
      B_{\rm fix}=\langle Dr,T_0,T\rangle .
$$
The old detection proof of (124) is unchanged for $u$, and §2 applies to the new pair since $u=\mu c$ on its support. Thus the fixed dimensions on $w$ are $2,0$ and those on $D_0$ are $3,3$. Take $d=2$ and attain both simultaneously by the argument after (119).

The pair $cw,Y$ is nonzero by (130) and the type I pair, with all triple contributions canceling. The pair $T_0,T$ can be made nonzero by (122)–(125): its $r$ reading is independent of $Z_i$ modulo restrictions from $F$, and its $d_0$ reading descends from the old coefficient $\psi$ and the corresponding second primitive. More explicitly (121) for coefficient $-\mu\psi$ gives the same regularization as $-\mu d_i$ plus a restriction from $F$, hence a restriction from $F$ after splitting $d_i$. The $d_0$ costs can therefore be held fixed while varying the $r$ reading. The main inertia differences in that coordinate are nonzero somewhere by $z\notin G_0^-$. This proves the radical bound. By (132) and (175), $[N]$ belongs to the span of $T_0$ in the negative quotient, which suffices for the lower comparison.

## 4. The uncoupled case with $LX$ and $C_2\ne0$

Choose a Frobenius in the rotation kernel with both $J_0,C_2$ nonzero. This is possible since two proper hyperplanes do not cover a vector space. Prescribe the positive scalar $y$ as in the type I pair of §2, with only its own $\gamma$ triple besides the scalar pair. Then the extra fixed classes are $y r$ on the positive side and $y d_0$ on the negative side. Both are actual local tuples and the $w$ position is excluded by the triple. The block dimensions are again $2,0$ and $3,3$. At $d=2$ the primary entries of $cw$ against $y r$ and $LX$ against $y d_0$ are both nonzero by (130). The old $LX$ has zero $\Phi_N$ by (129) and (175). Thus the radical and lower conclusions both hold.

## 5. The uncoupled case with $LX$ and $C_2=0$

Include $j$ in the fixed root field at both stages. Use first a type I pair $T_1,Y_1$ of (131) in a preparatory switch, with the single-incidence constraints on $y_1,z_1$. Use three retained inert places as in [defect-partner.md](defect-partner.md). By (127) arrange $\Phi_N(T_1)=0$. No rank bound is imposed in this preparation. The type II pair $T_2,Y_2$ is then used at the terminal switch. The terminal $F_0$ includes $y_1,z_1$ as well as $j$, using the retained detecting probes to keep the necessary label independences. For this new family use the original normalized nodal line translated to the image of the successful first input, as in [defect-partner.md](defect-partner.md) §2. Retain the original finite unit and discriminant exclusions and avoid the exceptional tangent inputs. Choose all protected copies and the final three inert sites as there.

At the terminal step add also a negative scalar $s$ on the $w$ line supported on the type II scalar pair with the same signs as $y_2$, and a positive scalar $v$ on the $w$ line with an independent type I scalar pair. Use their separate $\gamma$ triples as in §2. The fixed blocks are now
$$
 \begin{array}{c|cc}
           &A&B\\\hline
 w& Dw,\ cw,\ s w&v w\\
 D_0&Dd_0,\ X_{D_0},\ Y_1,\ Y_2&Dr,\ LX,\ T_1,\ T_2 .
 \end{array}                                                       \tag{133}
$$
All fixed shifts by the old $y_1,z_1$ vanish on the newly assigned copies. Conversely where the first pair is detected all later assignments vanish. This proves the claimed exactness by §2 and (103). The dimension differences are $2,0$, so the argument after (119) gives a $G$ attaining exactly (133).

The positive quotient modulo torsions and the mark is represented by $cw,Y_1,s w,Y_2$. Its primary matrix is nondegenerate. Indeed $cw$ pairs nontrivially with $Y_1$ by (130), and has zero entries against $s w,Y_2$ since their scalar probes are all of slope zero. At a place of the type II pair, $Y_2=-y_2 r$ has a local torsion lift with $w$ component equal to $\mp j$, and the products with $s$ at the two probes add. In the comparison use a global second cohomological lift of $Y_2$ projected to the $D_0$ block, as for (118). The new switches and retained inert sites have $j=0$ and scalar first graph. Their actual local lift of $Y_2$ can involve both $d_0$ and $r$ torsions. To eliminate the other cross entry as well, note that the $w,d_0$ entry is additive of positive sign and zero on the rotation kernel by $D_2=0$, hence in $\langle b,\psi\rangle$ and already killed there. The other old supports of $Y_2$ and $s$ are disjoint. Thus $(s w,Y_2)_{\rm prim}\ne0$, proving the assertion irrespective of other entries.

In the negative quotient the row $LX$ pairs nontrivially with $v w$ by (130) and vanishes against $T_1,T_2$ since $C_2=0$ on the rotation kernel, with triple contributions zero. At the preparatory switches, where $T_1$ could have new support, $X=0$ and the scalar graph is preserved by $L$, so there is no further cost. The same applies at all terminal switches.

It remains to set the pair $(T_1,T_2)_{\rm prim}$ nonzero and $\Phi_N(T_2)=0$ jointly. Use the second cohomological lift of $T_1$ of (121) with weights $y_1,z_1$ for its two components. By the same first separated comparison as (122), its two readings are independent modulo the original $Z_i,d_i$ and all restrictions from $F$: vary $y_1,z_1$ independently over the same old boundary value, sign and $\psi$. They remain independent modulo $Z_i$ and the restrictions after adjoining the splitting cubic for $d_i$ and making the subsequent non-additive pullbacks. Thus vary just the $r$ reading at a main prime where $z_2$ has nonzero inertia difference, ensuring the nonzero primary pair by (125), with the $d_0$ reading held fixed. The choices and all positive inertia differences are legitimate by the last two paragraphs of [third-reading.md](third-reading.md). Independently use (126)–(127) at this prime to force $\Phi_N(T_2)=0$. Both controls apply before imposing the prime-value assertion.

The two signs now have the required radical. In the negative quotient $[N]$ is orthogonal to $LX,T_1,T_2$ by (129), (175) and the two chosen costs. Since $T_1,T_2$ are a nondegenerate pair orthogonal to $LX$, this puts $[N]$ in the span of $LX$. Its $e$ projection is allowed. This finishes the proof of the stated conditional assertion.
