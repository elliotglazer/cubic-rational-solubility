# C12. Stopping by the fourth off-block digit

Use the geometric assumptions, full rotations and signs of [invariant.md](invariant.md), so $G=b,\ V=0,\ U\ne\gamma$ and $(\epsilon,\delta)=(+,-)$. Use the single-polynomial rational prime-value conjecture of [oneprime.md](oneprime.md), allowing up to **four successive applications**. Assume finite mixed three-primary Sha on the terminal twist over the final positive field only.

Write $w=e+t,\ d=e-t,\ D_*=\langle d,r\rangle$ and let $P$ project orthogonally onto $w$ in an integral signed orthogonal lift. Write $\rho$ for the untwisted action. The following is a further sufficient action criterion:
$$
 \begin{split}
     &[P,\rho]\equiv0\pmod{\lambda^4},\qquad
       K_4(g)=\lambda^{-4}[P,\rho(g)]\bmod\lambda,\\
     &k(g)=(K_4(g))_{wd}\ne0\quad\text{for some }g\text{ fixing }
                       b,\psi,\gamma,U,\mu_9 .                     \tag{229}
 \end{split}
$$
Here fixing characters means evaluating to zero, and fixing roots of unity means pointwise fixing. The bracket is the additive matrix commutator. The readings are twist-independent and additive, by the same argument as (216). We treat the case
$$
                 C_2=P N_2\quad\text{is second Selmer},             \tag{230}
$$
where $N_2$ is the compatible mixed second reduction of the third seed Selmer of invariant.md §1. Our conclusion is actualness of $X$ and the exact lower comparison (13), hence the original mark is Kummer on one admissible twist. No claim is made that (229) holds in general.

If the first $cw$ test is absent or (196) fails, the earlier stopping arguments already apply. In the presence of $U,\gamma$ independent, (229) makes (230) the only remaining possibility since $j_1=j_2=0$ and hence (195) is zero. For dependent $U,\gamma$ with $f_r=1$, all possible corrections (195) are multiples of the genuine first test $T_r$, so (196) again implies (230).

## 1. Setting the pairing of the chosen second lifts

We begin by making
$$
       \langle [N_2],[C_2]\rangle_{\rm CT}=0,\qquad
                \Phi_N(T_r)=0\ \text{ if } f_r=1.                  \tag{231}
$$
Here $\Phi_N(A)=\langle[N_2],[A]\rangle_{\rm CT}$ and similarly for other specified second classes. The second equality holds initially by the third Selmer, and we preserve it. We use the local construction of [C25/fourth-collision.md](../C25/fourth-collision.md) §§1–4, with the following proof that the required prime is available. Include the fixed mixed action through $\lambda^5$, the elliptic actions and $\mu_{27}$ in the preseed field, and use separate kernel slope probes so $c,\tau$ are independent modulo these fixed data. Here $\tau$ is the varying total scalar derivative. All preliminary fields in the positive tower have degree prime to three over the original positive field. This preserves the image of the fixed three-primary data.

We need a Frobenius element $q$ with
$$
 \begin{gathered}
   b=\psi=\gamma=U=c=\tau=0,\qquad q|_{\mu_{27}}=1,\qquad
   \rho_*(q)=1+\lambda^4 R\bmod\lambda^5,\quad R_{wd}\ne0,\\
   q \text{ kills the two elliptic actions through level three,
    the two elliptic second cocycles and }N_2 .                      \tag{232}
 \end{gathered}
$$
Here $\rho_*$ is the actual seed action. We only need these conditions, not a specified expression for $q$ as a single commutator.

Start with $g$ of (229). Multiplication by a cube of an element can arrange that $g$ fixes $\mu_{27}$, since the positive field has degree prime to three over $\mathbf Q(\zeta)$ and the cyclotomic image there has order nine. This does not change any additive reading. Normalize the mixed action by the scalar deck power removing the first scalar $\tau$, so its first digit is $B$. This is a representation over the positive field, and still signed under conjugation. Multiply $g$ by its conjugate by the negative involution on the finite data. The new $k$-reading is $2k(g)\ne0$, because $w,d$ have equal signs and the fourth power is even. In the normalized action $B_g=0$. Its second digit is skew-adjoint by the similitude, since $\mu_9$ is fixed. It is block diagonal, hence only $d,r$ entries can occur. These have negative sign, so they cancel on multiplication by the conjugate. Through degree three the two matrices multiply additively beyond the identity. The third degree has only a possible $d,r$ pair remaining, because the diagonal entries have negative sign and there are still no cross-block entries. This calculation may be made using integer representatives of the second residual coefficients, which are unaffected by conjugating the coefficient ring. The surviving third matrix is self-adjoint.

Remove this last pair by multiplying by a suitable power of a nested commutator. Take $g_b$ with $B_b$ exchanging $d,r$ and killing $w$, using sign separation, and $h_0$ with $B_{h_0}$ diagonal with distinct $d,r$ entries, possible by $U\ne\gamma$. The group commutator $[h_0,[g_b,h_0]]$ starts in degree three with the nonzero scalar multiple of $B_b$ given by the corresponding double matrix commutator. It has zero $k$ and all additive readings zero. Thus the normalized action now vanishes through level four. Adjust $\tau,c$ to zero using elements fixing the full preseed data. This does not affect the normalized action. In particular the actual seed mixed action agrees with the required one. Each elliptic action is also trivial through level three, by its zero first digit and the one-dimensional polarization identity with $\mu_9$ fixed.

It remains to kill the second cocycles. The two elliptic bottoms together with the mixed bottom form a vector of $Q^\perp$ by the exact comparison, since the uppers and $\eta$ vanish. Here $Q=e_++e_-+e$ as in [result.md](result.md). Choose $h_\tau,h_c$ fixing all preseed data with $(\tau,c)=(1,0),(0,1)$. Commutators involving either preserve all required torsion actions since on mixed and elliptic lattices these two act by scalar deck powers through the needed precision. At the second torsor level the commutator translations are $D_g X'_h-D_h X'_g$ up to orientation, where $X'=cQ-b(e_+-e_-)+\psi r$. Those of $h_\tau$ with $h_c$, with a pure $b$ reading and with a pure $\psi$ reading give $Q,e_+-e_-,r$ up to units and earlier directions. That of $h_c$ with a $\gamma$ reading having $b=\psi=0$ gives $t$ modulo $Q$, since $B e=-b r-\gamma t$. This spans $Q^\perp$. Multiplying by the resulting translations gives (232).

Choose a large split prime with this Frobenius, using the fixed embedding on the positive component. Here $R$ is skew-adjoint by the similitude since the cyclotomic action is trivial through the required precision. The residue comparison (148) therefore uses the nonzero $\beta(R e,P e)$ supplied by $R_{wd}$. All line choices, attachments, Kummer comparisons and reciprocity of C25/fourth-collision.md now apply. In detail that proof after (144) uses only (232), commutation through level three, $X=ce+\psi r$, and the local equalities $X=a_i\tau e,\ T_r=a_i\tau r$ at the split branches. These hold here. At the chosen prime all third digits vanish, so the third-cost formula (142) is zero when $T_r$ is used. No global operator taking $X$ to $T_r$ is required, since the local formula only uses the indicated values at the branches and the chosen prime. If $T_r$ was absent retain its original failed place. Selecting zero, one or two copies as in (148) gives (231). This preliminary operation uses no prime-value hypothesis.

All subsequent switches use the fixed-label family, scalar localization (178), and the choices of old split and inert places of [secondary.md](secondary.md). All inherited first tests on the fixed labels vanish at the switches, and the classes $N_2,C_2$ are zero in cohomology over the complete branches. Equations (175) and (201) thus preserve (231) up to the degree of the constants, which is a unit modulo three. Use sufficient copies of old probes and separate copies for each additional requirement below. Repeating the final quadratic choice with $n=3$ is allowed throughout. At retained inert sites take split fixed actions through level five before scalar twisting and $X=0$, as in [C25/projected-stop.md](../C25/projected-stop.md) §1.


## 2. Removing all old local third defects

At every old split place $v$, choose an actual local third lift of $C_2$, matching representatives at level two. Its $D_*$-component is a bottom character $B_v\in H^1(K_v,D_*)$, since $C_2$ is purely on $w$ and the action splits at level three. Its class modulo ${\rm pr}_{D_*}\mathcal K_v$ is independent of choices by bottom exactness, where $\mathcal K_v$ is the first local Kummer space. Vanishing is equivalent to existence of an actual third lift supported on $w$. In this statement one can work with cocycles. After removal by a bottom local Kummer and adjustment by a bottom coboundary one has zero $D_*$-coordinate. If the representative at second level was itself changed by a coboundary on $w$, lift that coboundary on $w$ as well.

Suppose some such obstruction is nonzero. By orthogonal duality and the self-duality of $\mathcal K_v$ there is a pure $D_*$ local first Kummer $Z_v=y_v d+z_v r$ with nonzero pairing against $B_v$. We can use this single assignment to force
$$
                    \Phi_C(Z)\ne0,\qquad \Phi_N(Z)=0                 \tag{233}
$$
on a global negative test $Z$. Indeed a global third cohomological lift of $C_2$ exists and may be projected onto $w$. Thus its $D_*$-reading is zero, and the local cost on $Z_v$ is the indicated nonzero value up to sign. At old ramified scalar probes, with primitive scalar inertia and unramified fixed data, the local third obstruction is zero. To see this, represent $C_2$ by a second torsion Kummer, using the first torsion graph and then a bottom first Kummer. The torsion formula divides the action difference by $\lambda$. Projecting its third lift onto $w$ is still a torsion lift since the action commutes through level four. This also applies at every fresh switch, and at the retained inert scalar sites. At good unramified sites use unramified lifts. The conjugate component doubles the signed cost.

Here are details to pay the scalar costs of $Z_v$ without changing that entry. Use both coordinates $y,z$ of signs positive and negative respectively. For this paragraph write $(a,b)$ for the sum of the ordered local scalar Hilbert pairings on the chosen split components. The desired linear equations are
$$
     (y,\tau)=(y,\gamma)=(y,U)=(y,c)=0,\qquad
                         (z,b)=(z,\psi)=0 .
$$
Two relations already hold on each assignment:
$$
                   (y,\tau+\gamma)+(z,b)=0,\qquad
                         -(y,c)+(z,\psi)=0 .
$$
These are isotropy against $Dd$ and $X_{D_*}$. The latter is locally actual since $cw$ is first Selmer. On each of the two $b=-a\psi\ne0,\gamma=0,\ c=a\tau$ axes with $a=\pm1$ use a multiple of $Dr$. The readings on $z$ against $b,\psi$ are proportional to $(-a,1)$ with nonzero factor, since $z=\tau+U$ has nonzero inertia. These two assignments pay both $z$ costs. Next use multiples of $Dd$ on the $b=\psi=c=0$ probes. The unramified entries $\gamma,U$ there range over their full joint space by sign separation. The $y=\tau+\gamma$ readings therefore pay both remaining independent costs against $\gamma,U$, including the case of a relation between the two labels. The displayed relations then pay every linear cost. An opposite pair of identical $Dr$ assignments on a $b$-axis changes only the quadratic cost $(y,z)$, by twice the nonzero $(b,\tau+U)$ there. Use up to two pairs to make this cost zero. Each of these adjustments uses only the good probes where $B_v$ vanishes. All other tuple supports can be kept disjoint. Add the full $d,r$ basis triples and zero copies, and the detection zeros of secondary.md §4. The triples introduce no further costs. In that count, subtracting the untouched copies still forces precisely the scalar endomorphisms in the indicated sign.

When $f_r=0$, take the exact dimensions (208) with this $Z$. The prescribed localization and pure $w$ global lift yield the nonzero value in (233). Use the independent third $r$ reading (126) to impose the zero in (233). Together with (231) this proves stopping by secondary.md §5.

When $f_r=1$ and $\Phi_C(T_r)\ne0$, the same proof works with $T_r$ in place of $Z$. In the remaining case use (213), preparing $Y_1$ on disjoint triples in a preceding switch. Prescribe zero for $Y_1$ at all sites just used, including the old defect and adjustments, and take $Z$ zero at the switches of that preparation. The two scalar labels of $Y_1$ then introduce no extra linear cost. Use the old triples of $Y_1$, fresh disjoint triples for $Y_2,S$ of (213) and the additional assignments above for $Z$. The count and (214) apply with the following explicit replacement. The nonzero $\Phi_C(Z)$ is already forced by the local defect. The primary $Y_1,Y_2$ entry uses (122). The two entries against $T_r$ use the $G_r$ of (212) on the two independent negative main difference vectors. Finally (126) independently prescribes $\Phi_N(S)=\Phi_N(Z)=0$. No freedom in $H_d$ of (203) is used. The other zero entries against $T_r$ and (231) persist. The proof after (214) gives the conclusion.

Henceforth assume that at **every** old local component $C_2$ has a pure $w$ actual third lift. This property now persists at every specialization we use, by near-input identifications and the torsion computation above. In particular
$$
                     \Phi_C(S)=0
             \quad\text{for every pure }D_*\text{ first test }S .    \tag{234}
$$
Use again a global third cohomological lift on $w$ and these local lifts on $w$. If $f_r=1$ the statement includes $T_r$.


## 3. Reaching the first spaces and a third positive lift

We construct the exact first quotients, modulo torsions,
$$
 \begin{array}{c|c}
  +& X,\ Q_w=P X,\ Y=u d+v r\\
  -& S_1,\ S_2
 \end{array}
 \qquad S_i\text{ pure on }D_*,
 \qquad
 \begin{cases}
      (S_1,S_2)_{\rm prim}\ne0,\\
      \Phi_N(S_1)=\Phi_N(S_2)=0 .
 \end{cases}                                                       \tag{235}
$$
All new partners in this section use the two full basis triples on spanning old probes with separate untouched copies, as in secondary.md §4, with disjoint supports among new assignments. This ensures that all their scalar labels are independent modulo the previously marked data including $\tau$. The commuting-operator argument gives precisely each new partner in its assigned sign and no new partner of the opposite sign. There is no negative commutant since $U\ne\gamma$.

Prepare $Y$ with its basis triples and also two probes with the same fixed Frobenius as in (229), with respective slopes one and zero, prescribing $Y=\tau d,-\tau d$. Normalize the two inertia orientations equally, or compensate their units. The probes can be assigned at the preseed stage. Here $B=0$ and $X=a\tau e$ with $a=1,0$ respectively. These two values contribute zero scalar costs together, including the quadratic cost. Require $Y=0$ at other old split sites except the triples. Reserve separate untouched scalar sites for §5.

If $f_r=1$ use $S_1=T_r$. Its zero cost persists by (231). Otherwise prepare a negative $S_1$ on $D_*$ by the triples in a separate initial split switch with no rank requirement. Use the detection zeros for its $r$-coordinate and prescribe $\Phi_N(S_1)=0$ by (126)–(127). Retain its labels in all subsequent switches. Set $Y,S_2$ zero on that preliminary support and at those new switches. Keep their dedicated sites unused during the preparation.

Now use $n=3$ and the exact count with fixed dimensions $2,0$ on $w$ and $3,3$ on $D_*$, including torsions. This is the count of invariant.md §§2 and 5, according to whether any local condition is coupled or all split. The full dimension difference is two, and the two dimensions of $D_*$ agree as required. It gives precisely the first spaces in (235). In the case $S_1=T_r$ prescribe the primary $S_1,S_2$ entry by (212). Otherwise use the second-cohomology-lift readings (122) on the two scalar labels of $S_1$. They are independent by changing the corresponding labels in the first separated comparison. Either argument uses a nonzero main difference vector of $S_2$, ensured by the detection zeros. The $r$ main vector and the independent (126) then give $\Phi_N(S_2)=0$, irrespective of the two other third coordinates. All earlier entries persist by (175) and (201). This proves (235).

The first two positive entries have second Selmer lifts, so $Y$ also has a signed second Selmer lift $Y_2$ by alternation and the primary radical description. Write $P Y_2=\lambda H w$, with $H$ an additive positive scalar character. It is either zero or independent of the other marked labels. To see this, at every old $b$-axis probe the projected second lift is locally actual on $w$ by the projection of torsion representatives. Hence $H$ is there a multiple of $\tau$. At the untouched two $b$ axes all new partner labels vanish, so dependence would force the coefficients of $b,\psi$ to vanish by their separate unramified readings. On a $d$ triple of $Y$ at a $b$ axis, $v=b$ is nonzero unramified. At an $r$ triple of each new $S_i$ there, its positive $d$ label is $b$. All other new labels vanish by disjointness. These separate comparisons force each remaining positive coefficient to vanish. The negative labels have the other sign. This proves independence.

Mark $H$ if nonzero, together with $u,v$ and the labels of $S_i$, at the next switches. This adds no first tuples to the fixed-label count. Every candidate passing the old local tests on these labels was already first Selmer at (235). Indeed the labels are global there, all old exceptional places are retained by unchanged split copies or scalar graphs, and at retained inert sites $H=0$ by projection and its positive sign. At good places a previously unramified condition is automatic. Include any ramification of $H$ in the old split set. The comparison with $\tau$ uses the current scalar at each stage, which agrees locally at all old copies. The dimensions of (235) therefore exclude any extra class. The inert sites retained or split later cause no issue: $H$ vanishes at the original retained sites and all old labels there are in the scalar graph.

## 4. The fourth reading if $H=0$

When $H=0$ we have
$$
                           \langle[C_2],[Y_2]\rangle_{\rm CT}\ne0 .   \tag{236}
$$
To prove this choose a global cochain lift of $C_2$ in the $w$ block at length four. The action splits there by (229). Its differential divided by three pairs identically to zero with $Y_2$ in the other block. Thus the comparison cochain of (145) of C25/fourth-collision.md can be taken zero. At a place with $Y=0$, take an actual fourth lift of $C_2$ lifting the pure $w$ local third of §2. Its $D_*$-component begins at $\lambda^3$, so the local difference divided by three pairs trivially with the bottom-only $Y_2$. Unramified comparisons outside the finite list contribute zero as usual.

At each of the assigned probes $X=aDe$ for its slope $a$. A fourth torsion lift of $N_2$ for a vector $a e+\lambda m$ can be used locally. To match representatives one may alter the lifting vector by multiples of $\lambda$, as in (218). Use the corresponding lift for $C_2$ with vector $P(a e+\lambda m)$. By commutation through level four, this agrees with the projection through level three. The difference at the fourth level is
$$
               \lambda^3 a K_4 e
$$
up to orientation, by dividing the matrix commutator by $\lambda$. Only its $D_*$ projection matters for (236). After dividing by three the residual pairing therefore reads $a\,{\rm pr}_{D_*}K_4 e$ against the upper $Y$, with a common nonzero normalization. The identical triples sum to zero, irrespective of their first matrices. The slope-zero member of the pair has zero cost. The slope-one member contributes a nonzero value, since $K_4$ is self-adjoint by the similitude and $e=-w-d$, giving $(K_4 e)_d=-k$. The conjugate component doubles it. At the new scalar switches $X=0$; there the projected fourth torsion lifts have zero difference, even if $Y\ne0$. The same applies at the retained inert scalar sites. This proves (236).


## 5. The auxiliary switch

Use the simultaneous transfer of [C25/projective-reading.md](../C25/projective-reading.md) §§1–3. That proof only needs $P$ commuting through level three, the common $N_t$ formula $dN_t=\gamma\cup c+b\cup\psi$, and the scalar graphs at new switches. These hold here. The first-label comparison for $H$, if present, is exactly the weight (122). Extend $Y_2$ on $d,r$ by its two weights $u,v$, keeping $H$ on $w$. Split the two $Y_2$ defects and the $N_2$ defect together in the second norm deformation. Their independence, the independent $Y$-third readings (151), and the retention of all further second readings for the $S_i$ are as in that proof. When $S_1=T_r$, use (212) for its second readings instead. The extra primitive restrictions there come from $F$, independently of the second and third comparisons.

With no rank constraint, prescribe one negative test $T=z r$ and, only if $H\ne0$, another $T'=y t$, with $P T'=-y w$. Here $z$ is a negative scalar, $y$ a positive one. Each has value $\tau$ at a separate reserved good scalar probe of slope zero and zero at every other old split site. The probes have $X=Y=S_i=0$ there, and $H$ is in the same scalar line there by the projection argument. Thus all scalar orthogonality requirements hold, including the one between the two new labels. Include detection zeros for both. The two classes and both their projections are first Selmer on the new twist, as in §3 of secondary.md. At the retained inert sites $y=0$ and $z$ is in the scalar graph. At all new switches the first graph is scalar.

Impose jointly
$$
 \begin{split}
   &(S_i,T)_{\rm prim}=(S_i,T')_{\rm prim}=0\quad(i=1,2),\\
   &\Phi_Y(T)\ne0,\qquad
               \Phi_Y(P T')\ne0\quad\text{if }H\ne0 .               \tag{237}
 \end{split}
$$
Omit all terms in $T'$ if $H=0$. Use a global second cohomological lift of $S_i$ supported on $D_*$, by projection. Its two readings (122) are independent using its two scalar labels at the first separated comparison. The $r$ reading controls the entry with $T$, and the $d$ reading that with $T'$, since $P T'$ is in the other block. In the case $S_1=T_r$, $G_r,G_d$ of (212) give the same two controls. Their alternating forms are independent because $U=s_0\gamma,\ s_0\ne1$. Use the nonzero main inertia differences of $z,y$, respectively. When $H\ne0$, the independent (122) for $H$ is precisely the third $w$ reading of $Y_2$. Thus it gives the nonzero value against $P T'$ on the same $y$ vector. Last use (151) on $r$ for the nonzero value against $T$. These prescriptions are compatible with the scalar matrices and residual reciprocity by (127) applied to each independent weight. They are made before taking the prime value. The independent weights here are finite in number and the earlier switch labels have already been chosen.

Now replace
$$
     N_2\longmapsto N_2+\lambda(sT+s'T'),\qquad
     C_2\longmapsto C_2+\lambda s'P T',\qquad
                            s,s'\in\mathbf F_3 .                    \tag{238}
$$
The exact lower comparison survives since $T,T'$ both have zero $e$-coordinate. Also $C_2=P N_2$ persists. Equation (234) applies anew. Indeed the change of $C_2$ is supported on the scalar graphs at slope zero and at fresh switches, where pure third lifts still exist by the projection of the torsion lifts. Away from the protected places unramified lifts suffice. In particular $\Phi_C(S_i)=0$, and (237) gives $\Phi_N(S_i)=0$ after (238).

We verify explicitly that the pairing in (231) remains zero. For $A=T,T'$ we have
$$
               \Phi_C(A)=\Phi_N(P A),\qquad
                 (A,P T')_{\rm prim}=0 .                            \tag{239}
$$
For the first assertion project a global third cohomological lift of $N_2$ onto $w$. On all old split supports of $A$, and at new switches and retained inert places, projection of a local actual third lift remains actual, by commutation through level four and the scalar-inertia torsion calculation. At other old places the tests are zero, and at good unramified places take unramified comparisons. This gives the equality by self-adjointness. For the second assertion use alternation to remove the $P T'$ part of $T'$ itself. Each remaining test is purely in $D_*$. Its second cohomological lift may be projected there, and the projected actual local second lifts at common scalar supports are admissible on that block since $P$ commutes through level three. At a place where that first test is zero use a zero actual lift, and where $P T'$ vanishes there is no cost. This proves (239) by the primary comparison. Expanding the pairing of (238) now gives zero by (231) and (239).

If $H\ne0$ choose $s'$ to make (236) true, by the second nonzero entry of (237). For $H=0$ take $s'=0$ and use §4. In either case next choose $s$ to set
$$
                            \langle[N_2],[Y_2]\rangle_{\rm CT}=0       \tag{240}
$$
by the first nonzero entry of (237). This last choice does not change $C_2$ or (236). All CT values under consideration lie in the order-three subgroup because the second classes are killed by three.

## 6. Terminal switch and stopping

Repeat the marked family of §5 omitting $y,z$, with $N_2,C_2$ now as in (238). The additive field for the first labels does not need these two characters. In particular the $N_t$ commutator law survives adding the $t$-bottom character of (238). Retain the old labels of (235), including $u,v,H$ and the $S_i$ coordinates, but no new partner. Apply the same incidence count of §3 with $n=3$ to get exactly (235) again. To check that no extra tuple occurs, use the unchanged copies of all old places at the first realization of (235). At the subsequent scalar switches all retained labels except $\tau$ are zero, and $\tau$ is in the graph. The extra $H$ was already handled in §3. The three second classes $N_2,C_2,Y_2$ are Selmer at the end and trivial over each complete boundary by the split defects. Hence (201) retains (231), (236), (240); (175) retains the zero pairings of $N_2,C_2$ against the negative first space. For the primary pair of $S_i$, one can either use the first-class version of (175), or carry their second cohomological lifts with (122) and require the unchanged pair. Both upper labels are zero at every new switch, and their old local costs are unchanged.

The positive radical modulo torsions has dimension three, with basis $X,Q_w,Y$. The negative first quotient is the nondegenerate primary pair $S_1,S_2$. In (199) of [residual.md](residual.md), projection off the latter pair changes neither $[N_2]$ nor $[C_2]$ because of their four zero entries. It can change $[Y_2]$, without changing either pairing with these two classes. Thus (231), (236), (240) give exactly (199) on the projected lifts. Finite mixed three-primary Sha and the signed square-order argument of that note imply that $X$ is actual. The class $[N_2]$ is consequently a negative first image, and its orthogonality to the nondegenerate pair makes it zero. The original mark is Kummer by the actual elliptic points and the exact $p$-identity. This proves the stated conditional result. The preliminary collision and local computations use no prime-value conjecture. The four possible prime-value applications are the optional preparation of $S_1$, (235), the auxiliary switch of §5 and the final switch.


## 7. The same result without a fourth-level projector

Here is a broader version including the entire residual third action of (226) when the indicated single fourth reading is nonzero. Retain the geometric, arithmetic and seed hypotheses including (230). Replace (229) by
$$
 \begin{gathered}
  [P,\rho]\equiv0\bmod\lambda^3,\qquad
  K_3=\lambda^{-3}[P,\rho]\bmod\lambda,\qquad
  (K_3)_{wd}=0,\qquad (K_3)_{wr}=\beta b+\kappa\psi,\\
  \omega(g)=\lambda^{-4}\rho(g)_{wd}\bmod\lambda,\qquad
  \boxed{\ \omega(g)\ne0\ \text{for some }g\text{ fixing }
                           b,\psi,\gamma,U,\mu_9.\ }                 \tag{241}
 \end{gathered}
$$
The scalar letters $\beta,\kappa\in\mathbf F_3$ are new in this paragraph, with $\beta(-,-)$ still denoting the polarization. The matrix entry defining $\omega$ is divisible by $\lambda^4$ by the first line. If $\kappa\ne0$, the boxed test is **automatic**. If $\beta=\kappa=0$ this is (229).

Indeed, $\omega$ is twist-independent, even in the signed action, with
$$
                      d\omega=-(\beta b+\kappa\psi)\cup b .
$$
This follows by multiplying the two action matrices: only the path $w,r,d$ contributes a new product of order four, and the order-one $r,d$ entry is $b$. Thus $\omega([g_\psi,g_b])=\kappa$ on a pure $\psi,b$ pair, with the group commutator convention of §1. This proves automatic nonvanishing. In the construction of (232), cubes still have zero $\omega$ since $\binom32$ is divisible by three. All subsequent conjugate sums, nested commutators, scalar adjustments and bottom translations preserve the nonzero reading, up to the same factor two. For nested commutators use the zero first readings of the inner one. For each bottom translation one input kills both $b,\psi$. The order-three $w,r$ entry vanishes on the kernel of $b,\psi$. Thus the proof of (232) gives exactly the same prime, with $R_{wd}=\omega(q)\ne0$, and the rest of §1 is unchanged.

### 7.1. A corrected third lift

Put
$$
                             A=\beta\psi+\kappa b .
$$
For the pure $w$ third lift of §2 now use a third lift of $C_2$ with prescribed $D_*$-part $\lambda^2 A r$. This is possible in cohomology: first project a third cohomological lift to $w$, then add this bottom character. At old scalar probes the prescribed projection agrees with that of an actual third lift modulo a bottom local first Kummer. Indeed the fourth commutator is no longer required for comparing thirds. At a slope $a$ one obtains, from (218) and the fact that $P N_3$ has zero $D_*$-component,
$$
             -a\,{\rm pr}_{D_*} K_3 e
                      =-a(\beta b+\kappa\psi)r=A r .
$$
For the two nonzero axes use $b=-a\psi,\ a^2=1$. For slope zero one has $b=\psi=0$. These identities require no restriction on $U$. At the fresh switches and retained inert sites $A=X=0$ and the same conclusion follows. At good unramified sites all relevant differences are unramified.

If an old projected third differs from $A r$ modulo ${\rm pr}_{D_*}\mathcal K_v$, use exactly that difference in place of $B_v$ in §2. The old-probe costs are still zero by the preceding calculation. This gives the previous stopping argument. Otherwise every old component admits an actual local third with the indicated $D_*$-part. The result (234) remains valid because the chosen global and local thirds now have **equal** $D_*$-parts. This local property persists throughout the switches, including (238), since on the supports of the added classes the upper $X$ is zero and $b=\psi=0$.

### 7.2. The fourth cochain

For §4 suppose again $H=0$. Instead of a fourth cochain on $w$, use a lift $\widehat C$ of $C_2$ having zero $D_*$-part of its **differential**. Its $w$-component can be any lift. Seek its $D_*$-part in the form
$$
             \lambda^2 A r+\lambda^3 (L_d d+L_r r).
$$
The required equations are
$$
 \begin{split}
       dL_d&=-b\cup A,\\
       dL_r&=(\beta b+\kappa\psi)\cup c-(\tau+U)\cup A .
 \end{split}                                                       \tag{242}
$$
Indeed the old upper of $C_2$ is $-cw$, and the $r,w$ entry of the third action is $\beta b+\kappa\psi$, by skew-adjointness of $K_3$. No characteristic-nine carry occurs in these equations since the $D_*$-part through length four is divisible by $\lambda^2$.

Both right sides are locally exact at the seed after the collision. At every completion take an actual fourth lift of the corrected local third of §7.1. Its $D_*$-coordinates solve (242). Consequently both equations are solvable globally by the Brauer injection. Put $R_\Delta$ as in (203), so that $dR_\Delta=\tau\cup b-\psi\cup c$, and write $N_r$ for the $r$ bottom of $N_2$. We can choose
$$
 \begin{array}{ll}
    L_d=\beta G_1+\kappa b^2/2,& dG_1=-b\cup\psi,\\
    L_r=\beta N_r-\kappa R_\Delta+\kappa G_2,& dG_2=-U\cup b .
 \end{array}                                                       \tag{243}
$$
Only request $G_1,G_2$ when their coefficients are nonzero, taking $G_2=0$ for $U=0$. Their existence follows from (242) and the displayed differentials for $R_\Delta,N_r$. They can be fixed already at that seed and transported throughout the fixed-label family: the same equations use the new $N_r,R_\Delta,\tau$, with the other labels unchanged. Signed representatives can be used by averaging. Formula (243) indeed gives (242) since $d(b^2/2)=-b\cup b$.

Since $d\widehat C$ is supported on $w$, its divided cup with $Y_2$ is still zero. Thus the global comparison term is zero as in §4. At each place choose the fourth Kummer lift of a corrected third as in §7.1. Its $D_*$-component agrees with $\widehat C$ through the third level. Hence only the upper $Y$ is read, so the cost is independent of the choice of $Y_2$ having $H=0$. In particular all old terms depend only on the assigned old localizations and lifts. At a fresh switch $A=0,\ X=0$, and the old rotations and $U$ vanish. The local fourth comparison for $C_2$ can have zero $D_*$-coordinate there, since the projector commutes through level four on this decomposition group and $C_2$ has zero upper. In (243) the terms $N_r,R_\Delta$ on this group are scalar graph multiples by the mixed and elliptic second Selmer constructions. They have zero cost. The remaining regularized fourth comparison on $D_*$ is therefore
$$
                                (\beta G_1,\kappa G_2).              \tag{244}
$$
The same argument applies at retained inert scalar sites; one can arrange $G_i$ unramified there with zero value by bottom approximation when needed, or retain the fixed local term.

### 7.3. Ordering the fourth prescription

If $\beta\ne0$, or if $\kappa\ne0,\ U\ne0$, at least one entry in (244) has nonzero alternating differential. The two nonzero entries are independent modulo additive base restrictions on the split root field. Indeed their alternating forms are $-b\wedge\psi,-U\wedge b$, independent when $U\ne0$ by signs and full rotations. The correction using the $\gamma,c$ commutator in (203) removes the one $N_t$ constraint without changing either. All assertions after restriction to the root field follow by the same no-cyclic-subextension argument.

At the switch producing (235), ensure that both scalar labels $u,v$ of $Y$ have nonzero main inertia difference vectors by the usual detection zeros. The calculation for (127), applied to (244), lets us make (236) nonzero whenever $H=0$. One prescribes this value for the expression using $Y$ before knowing $H$; if $H\ne0$ use the separate method of §5. The prescription is compatible with all earlier constraints. If $S_1=T_r$, first use the $G_d$ form of (212) to prescribe the primary pair after fixing (244). Its alternating part $(1-s_0)\gamma\wedge\psi$ is independent of the two in (244), since $U=s_0\gamma,\ s_0\ne1$; take a nonzero main difference vector for the $d$ coordinate of $S_2$. The $G_r$ reading of (212) may already be fixed, which is harmless. If $S_1$ is new, its ordinary second readings (122) are independent modulo every restriction from $F$. Finally (126) controls $\Phi_N(S_2)$ independently. At the auxiliary and residual primes use the zero auxiliary readings and normalized reciprocity as in (127).

There remains $\beta=0,\ \kappa\ne0,\ U=0$. Now $L_d=\kappa b^2/2,\ L_r=-\kappa R_\Delta$ in (243), so all fresh costs in (244) are zero. Use the opposite slope pair detecting $\omega$ in (241), with the same prescribed $Y=\pm\tau d$ as in §3. At those two probes $b=\psi=0$, so $P$ commutes through level four locally and $L_d=0$. Thus exactly the order-four computation of §4 gives the nonzero pairing from the slope-one member. The basis triples still cancel, since the local comparisons (242) there are identical on the three copies. The zero-cost assertion at retained inert sites follows here also from the scalar-graph membership of the actual elliptic bottoms. This proves (236) when $H=0$ in every case.

The rest of §§5–6 applies verbatim to these choices. In particular the projection identity in (239) uses only commutation through level three on a scalar graph with $X=0$, by the torsion calculation. For (238) on other old sites nothing changes. This establishes the stopping conclusion under (241) with the same four-use bound.
