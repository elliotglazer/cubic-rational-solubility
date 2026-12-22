# C12. A geometric self-cup for the fourth obstruction

This continues [cyclotomic.md](cyclotomic.md) using the original geometric input of [support.md](support.md). We give a choice of compatible second Selmer with
$$
     C_2=P N_2\text{ second Selmer}\quad\Longrightarrow\quad
                  \langle [N_2],[C_2]\rangle_{\rm CT}=0 .           \tag{249}
$$
Here $P=P_w$ in the invariant-line case, $\epsilon=+1,\delta=-1,\ G=b,\ V=0$ and $b,\psi,\gamma$ independent. We assume the following part of (248) in an orthogonal signed basis:
$$
 \begin{split}
   [P,\rho]&=0\bmod\lambda^3,&
   \rho_{wd}&=\lambda^4(\beta b^2/2+\delta_0\psi)\bmod\lambda^5,\\
   \rho_{wr}&=\lambda^3\beta b\bmod\lambda^4 .
 \end{split}                                                         \tag{250}
$$
In (250) we have used the last basis change of cyclotomic.md §5. We require neither $U=\gamma$ nor the opposite assumption. These identities hold equally after any scalar twist, since the scalar deck power commutes and does not change the leading off-block entries. We use $B_0$ for the residual bilinear form to avoid confusion with $\beta\in\mathbf F_3$. There is no prime-value conjecture or finiteness of Sha in (249).

## 1. Choosing the local second representatives

We first strengthen the seed choice in [C25/direct.md](../C25/direct.md). At every original geometric direction retain at length two the **geometric mixed representative**, in the near-input identification, modulo a change of first division by a multiple of $e$. Thus its bottom changes by a multiple of $D e$ only. This is a statement about the lift of the old geometric direction's actual mixed point, without any claim that it persists as a global mixed point.

Use the choices of [angular.md](angular.md) and [relative.md](relative.md) §1, including the coherent phases (16). Include in the initial Brauer–Manin list the transferred class specified in §5 below. If necessary take one further quadratic constant extension making the positive field split at every original geometric place. Prescribe the positive quadratic completion at any nonsplit member of that finite list, and split at all old split probes. An extra split good place with nonsplit quadratic prescription keeps the global positive extension quadratic. All prescribed geometric sums then scale by the same degree. This change may be made before the initial specialization and with all fixed three-group data unchanged over the positive field.

For clarity about signs, take the involution in the finite data fixing the original reference line, as in [result.md](result.md) §1. At each pair of split completions take the prolongations related by this involution. The geometric lifts can be transported by it. Indeed the original cobounding point is the difference from the fixed reference line and its lift to the common variety is unique up to the kernel projecting onto $\langle Q\rangle$ at the neighbor. Transport thus changes the chosen first neighbor division only by a multiple of $Q$. Equivalently use the map induced by $\lambda$ in [gluing.md](gluing.md) §2 and lift the cobounding point to $J'$; the sign of that map is accounted for by $T=T_3(J)\chi$. The image of the ambiguity on the first neighbor division is again in $\langle Q\rangle$. Thus the averaged representatives of C25/direct.md §2 still differ from the geometric ones at the mixed bottom only by a multiple of $D e$. At a prescribed place the simultaneous elliptic division change of relative.md §1 is compensated by precisely such a multiple.

In (46) of C25/direct.md allow local corrections **only at the split probes** of angular.md §1, including the all-output probe. Indeed the linear annihilator of these allowed corrections, on the elementary coordinates $(\Theta\otimes\langle r,t\rangle)^+$, comprises tests satisfying the projected first local condition at those probes. The proof at (62) uses only those places, hence every such test lies in the span of projected torsion, $\psi r,br,\gamma t$ and the projected $T_w$ of (62). The indicated formal traces vanish on the entire span with the chosen old lifts, by angular.md §§1–6. In particular this does not require first Selmer at the places where corrections are forbidden. With the global reference cocycle of direct.md §2 these formal traces are precisely (46) up to one fixed sign. The same proof applies after the split degree extension of direct.md §3, since the probes have split copies and the trace scales by the degree. Linear duality gives (46) with the restricted corrections.

Condition (47) can then be arranged by (48) on four further copies of a split $b$-axis probe. Here $B_{rt}=b\ne0$ and $m=t$ is allowed since $\gamma=0$. The later steps of direct.md §§5–7 retain the old representatives, up to the frame and division changes of (50). A frame change acts by scalar deck power, a simultaneous division change by a multiple of $D e$. Thus they give exactly the claimed geometric representatives at the original places. The other places, apart from the original places and infinity, have good reduction with unramified data or good fixed data and ramified scalar. In the second case the upper is $X=aD e$, where
$$
       a\ne0\ \Longrightarrow\ \gamma=0,\qquad
       a=0\ \Longrightarrow\ \psi=b=0 .                             \tag{251}
$$
This includes the old split probes and new defect and output primes. None of the additional probes in angular.md has a ramified scalar outside these conditions. At a good unramified place with unramified twist the actual length-two class is unramified.


## 2. A self-adjoint operator at length four

Over the positive group let $A_j=T_W/\lambda^j T_W$, where $T_W$ is the mixed lattice. Use the genuine Weil modules $\mu_3,\mu_9$ on $A_2,A_4$, respectively, in the conventions of [C25/fourth-collision.md](../C25/fourth-collision.md) §2. With $P_r$ the orthogonal projection to $r$, take
$$
                         S=P+\lambda^2\beta P_r .
$$
Use an integer lift of $\beta$. This is self-adjoint for the integral alternating pairing, since both projections are Hermitian self-adjoint and $\lambda^2=-3$ is real. It agrees with $P$ on $A_2$. Write $E_{ij}$ for the matrix unit with row $i$, column $j$. Then
$$
 L_g=[S,\rho(g)]/\lambda^3\bmod\lambda
       =\beta b(g)(E_{wr}-E_{rw}+E_{rd}-E_{dr}),\qquad
                   L_g e=0,\quad L_g r=-\beta b(g)t .                \tag{252}
$$
Indeed $w,d,r$ have equal residual norms $-1$. The polarization identity through degree three gives $\rho_{rw}=\lambda^3\beta b\bmod\lambda^4$ and $\rho_{dw}=0\bmod\lambda^4$. The $d,r$ first block has both off-diagonal entries $b$. This proves (252) using $e=-w-d,\ t=d-w$ modulo $\lambda$.

Use $e=-w-d$ as an integral lift in this calculation. Put
$$
                  Q_g=[S,\rho(g)]e/\lambda^4\bmod\lambda .
$$
Then
$$
                        B_0(e,Q_g)=-2\delta_0\psi(g).                \tag{253}
$$
In fact, writing $\rho_{wd}=\lambda^4\omega,\ \rho_{dw}=\lambda^4\omega'$ through degree four, orthogonality of columns $w,d$ gives $\omega+\omega'=\beta b^2$. The third summand in that orthogonality is from $\overline{\lambda^3}\lambda=-\lambda^4$ at $r$. No multiplier or diagonal correction enters an off-diagonal identity at its first nonzero order. The term from $P_r$ has zero $e$ pairing, and the term from $P$ pairs as $-\omega+\omega'$, proving (253). Further, both the $e$ and $r$ components of $Q_g$ are additive on $\ker\gamma$. Indeed the product rule for the commutator gives
$$
                    Q_{gh}=Q_g+Q_h+L_gD_h e ,
$$
and $D_h e=\tau(h)e-b(h)r-\gamma(h)t$. Here $L_gD_h e$ may have an $r$ component if $\gamma\ne0$. Consequently the assertion about both components is used **on $\ker\gamma$**, where the correction is entirely in the $t$ direction. On the whole group we need only the $e$ assertion. These readings are unchanged by a scalar twist, since (252) annihilates $e$.

## 3. A fourth self-cup and its local meaning

Let $n$ be an $A_4$-valued one-cocycle reducing to $X=ce+\psi r$ or more generally with upper in $V_*=\langle e,r\rangle$. Although $S n$ need not be a cocycle, the two-cochain
$$
                          \mathfrak b(n)=n\cup S n                 \tag{254}
$$
is closed in $\mu_9$. All cups include transport by the action. Indeed $d(S n)(g,h)=-\lambda^3 L_g X_h$ is in the bottom $t$ line, orthogonal to the upper. This uses (252) and the bottom pairing rule of fourth-collision.md. That rule follows also by moving the factor $\lambda$ using adjointness and then reducing the Weil pairing.

The class of (254) is unchanged by adding $d m$ to $n$ whenever $\bar m=m\bmod\lambda\in\langle e\rangle$. Indeed $S d m=d S m$ by (252), so the terms involving this differential in the second entry are exact. In the remaining cross term $d m\cup S n$, the only possible obstruction to exactness is $m\cup d(S n)$, which is zero by the same orthogonality. A change of scalar frame preserves the class since the scalar commutes with $S$ and preserves the Weil pairing. In particular (254) gives a canonical Brauer class on the function field of the positive direction cover when formed from the geometric fourth Kummer with prescribed common first division. The ambiguity of that division is in $\langle e\rangle$, and changing all later divisions changes only the higher coordinates of $m$.

Now let $x=N_2$ be global second Selmer as in §1, and suppose $y=P x$ is second Selmer. Choose actual fourth Kummers $n_v$ agreeing with $x$ at length two. We claim
$$
       \langle[x],[y]\rangle_{\rm CT}
                         =\pm\tfrac12\sum_v\operatorname{inv}_v
                                          \mathfrak b(n_v) .         \tag{255}
$$
The sign is the uniform convention of the cochain comparison. The sum uses the Brauer images, with the factor interpreted on the odd-primary part. Indeed $x\cup y$ is exact by local Kummer isotropy and the Brauer injection over the positive number field. Choose $T_0$ with $dT_0=x\cup y$ and lift to $\widetilde T_0$ in $\mu_9$. For an arbitrary global cochain lift $n_*$ of $x$, let $d n_*=3z$. Use (146) of fourth-collision.md in the form
$$
 B(n_*)=\tfrac12\left((n_*\cup S n_*-d\widetilde T_0)/3-H(x,z)\right),
 \qquad H(x,z)(g,h)=\langle x(gh),Pz(g,h)\rangle_3 .
$$
This uses the coefficient inclusion $\mu_3\hookrightarrow\mu_9$. The only change in the derivative computation is the extra bottom term of $d(S n_*)$ from (252), killed by $X$ just as in (254). Thus $dB(n_*)=z\cup y$. The change-of-lift formula (147) is identical because $S=P$ on $A_2$. It follows that the local CT terms are up to sign the classes of $B(n_v)$, whose images in ${\rm Br}[9]$ are exactly $\tfrac12[\mathfrak b(n_v)]$. This proves (255). Neither the formula nor the construction of the Brauer class assumes constant $\mu_9$.


## 4. Boundary computation

Consider a good place away from three with all fixed data unramified, or the completion at a horizontal divisor of the positive direction cover. With unramified twist take unramified divisions. This gives zero residue, and zero local invariant at the finite places.

For a ramified twist, use the actual torsion comparison
$$
                 n(g)=(\rho(g)-1)(a e/\lambda+m)
                                               \pmod{\lambda^4}      \tag{256}
$$
with arbitrary integral $m$. Indeed at a finite place with primitive scalar inertia the actual upper $aD e$ comes from $a e$ in first torsion. Its torsion lift at length two differs from a chosen actual lift by a bottom first Kummer, hence by a multiple-vector graph $D m$, giving (256) as an actual fourth lift of the precise representative. The same follows by reduction over the ramified cyclic cover and unique division of the formal difference. At a horizontal divisor the argument of support.md §2 gives a first-torsion reduction for the geometric mixed point, necessarily a multiple of $e$ since only the $c$ coordinate has inertia and the divided inertia is invertible. Unique formal divisions change no Kummer class, and first division choices are allowed by the arbitrary $m$ in (256). The conditions (251) are those of support.md §2, or follow from $X=aD e$ by comparing $r,t$ coordinates.

Applying $S$ to (256) gives the torsion cocycle of the numerator $S(a e/\lambda+m)$ plus
$$
                        \lambda^3(a Q_g+L_g\bar m).
$$
The cup with the first summand is zero in cohomology. To see this, both torsion coboundaries are integral and both defining rational vectors belong to $\tfrac13 T_W$. Apply (247) to these vectors and their sum, then polarize the self-cups, which have symmetric cross terms in cohomology by the alternating pairing and degree-one graded commutativity.

The remaining cup sees just the upper $aD e$. When $a=0$ this term vanishes and $\psi=0$. When $a\ne0$, $\gamma=0$, and its $r$ contribution is unramified since both $b$ and the $r$ reading of $a Q+L\bar m$ are unramified characters. Here the fixed untwisted data are unramified and (252)–(253) give twist independence. Its $e$ contribution is a fixed unit times $-2a^2\delta_0\tau\cup\psi$, because $L\bar m$ is orthogonal to $e$. Since $a^2=1$ for either active slope, we conclude that there is a constant $j_0\in\mathbf F_3$, depending only on the pairing normalization and $\delta_0$, for which
$$
                  [\mathfrak b(n)]-j_0(\tau\cup\psi)
                    \quad\text{has zero residue}.                    \tag{257}
$$
In this formula a $\mu_3$ symbol is included in $\mu_9$. At good finite places this difference has zero invariant. In particular the result allows *arbitrary* second torsion representatives to meet the local projected adjustments of §1. The horizontal proof only needs the indicated equality of residues.

## 5. Geometric transfer

Over the function field of the direction cover after the positive constant extension take the geometric fourth mixed Kummer $n_{\rm geo}$ as in §3. The first mixed coordinate has the form $X=ce+\psi r$ by the common middle identity (10), valid over this field. The class
$$
                  [\mathfrak b(n_{\rm geo})]-j_0(\tau\cup\psi)        \tag{258}
$$
is well defined and unramified by §§3–4. Here $\tau$ is the first elliptic mean on the geometric scalar twist, so the unramified parts at the horizontal divisors are exactly the fixed mean and the scalar unit contribution. As in [quadratic.md](quadratic.md) §4, over the good open the finite data are étale. In particular evaluation at the prescribed geometric directions is given by the same division and cochain expression. The scalar coefficient identification uses the positive constants and their $\zeta$. Corestriction through the finite direction projection and the positive extension gives a Brauer test on the original surface by the purity and corestriction step of support.md. The argument uses a nine-primary Brauer class here.

Use this test in §1. The sum of its evaluations on the original Brauer–Manin data vanishes. The chosen two directions, both positive prolongations and all split copies of the original places give this sum multiplied by the extension degree. At the original places choose $n_v$ in (255) by continuing the geometric fourth representative under the near-input scalar identification. Its length-two reduction agrees with $N_2$ up to the frame and the allowed multiple of $D e$, by §1. Lift that multiple by a coboundary with residual vector in $\langle e\rangle$ to obtain exact agreement. Neither adjustment changes (254) by §3. At all other places the difference (257) has zero invariant, including unramified places and the auxiliary or defect places. The symbol $j_0(\tau\cup\psi)$ on the final twist has sum zero by global reciprocity. Consequently the sum in (255) vanishes. This proves (249).


## 6. Consequences for stopping

Assume now $U\ne\gamma$, the hypotheses of [fourth.md](fourth.md) apart from the nonzero reading, and (250). We use the compatible seed of §1 of this note in place of the seed with a mixed third Selmer. In particular suppose $P N_2$ is second Selmer. In the other case, whenever the corrected obstruction (196) is absent use the earlier [residual.md](residual.md) argument. For independent $U,\gamma$, (250) forces all corrections in (195) to be zero. If $f_r=1$, first set $\Phi_N(T_r)=0$ by the preliminary switch at the end of cyclotomic.md §4. That step uses only the second Selmer, the $G_d$ of (212) and equality (239) at its slope-zero and fresh supports. In particular the zero of (249) persists. With $f_r=0$ no such switch is needed. The fixed probes required there can all be included at the initial stage. The incidence arguments require only the restricted label list detected by those probes. If the tower construction elsewhere provides a third Selmer, it is not necessary here.

Under the single-polynomial prime-value and terminal finite mixed Sha hypotheses of fourth.md the same stopping conclusion holds in either of the following cases:
$$
 \begin{split}
   &\beta\ne0,\quad\text{or}\\
   &\beta=0,\quad
             j:=\rho_{wr}/\lambda^4\bmod\lambda
                  \text{ nonzero on }\ker(b,\psi,\gamma,U).
 \end{split}                                                         \tag{259}
$$
Indeed (249) replaces the collision in fourth.md §1. If $\beta\ne0$ the fourth cost comes from (244), taking $\kappa=0$ there, and the rest of that proof is unchanged. In particular $G_1$ comes from local exactness of (242) on the new seed if no projected third discrepancy works. No nonzero $w,d$ fourth entry is needed at any step after the collision for this case.

In the second case of (259), $P$ commutes through length four. The new reading $j$ is additive of negative sign and twist independent, by the first off-block order. Replace the assignments $\tau d,-\tau d$ in fourth.md §3 by $\tau r,-\tau r$ at the two slopes $1,0$ with the prescribed fixed Frobenius detecting $j$. Their scalar costs against the fixed negative labels cancel since $c=a\tau$ and the fixed readings of $\gamma,U$ are zero. Both use the same pure scalar graph. Their fourth cost in §4 of that note is nonzero since the $r$ component of $K_4 e$ there is $-j$. The sign of the test on $r$ is the prescribed positive scalar sign and conjugate costs double. All other assignments and the remaining steps are unchanged. These arguments use at most four successive applications of the prime-value hypothesis.

In particular when $U,\gamma$ are independent, a remaining failure of the collection of stopping tests through this point requires
$$
       [P,\rho]=0\bmod\lambda^4,\qquad
       \rho_{wd}/\lambda^4=\delta_0\psi,\qquad
       \rho_{wr}/\lambda^4=p\gamma+qU\qquad\bmod\lambda.              \tag{260}
$$
Here $p,q$ are constants in $\mathbf F_3$. This is a necessary form in some signed orthogonal lift, using (248), (259) and the opposite signs of the two fourth entries. It is not an assertion that any failure exists.


## 7. Local tests at the remaining fourth digit

Take $U,\gamma$ independent and (260), with $C_2=P N_2$ second Selmer and (249). Write $D_*=\langle d,r\rangle$. We may assume that at every old split site $C_2$ has a pure $w$ actual third lift, since otherwise fourth.md §2 already gives the conclusion. Here and below a pure lift is in the indicated summand on cocycles with the lower representative matched. Any specified local extension of an old positive completion can be inserted in the test by the method of extra.md §3. At an inserted field keep the same local scalar and restrict all the data, so (249) continues globally by restriction and corestriction.

The conclusion of fourth.md continues to hold if either of these local tests succeeds at any such site.

* Some pure $D_*$ first Kummer has no pure $D_*$ actual second lift.
* For a fourth actual lift of $C_2$ with pure $w$ third reduction, let $\lambda^3 B_v$ be its $D_*$ component. Then for some pure $D_*$ first Kummer $Y_v$ one has
$$
       \operatorname{inv}_v B_0((B_v-B_*)\cup Y_v)\ne0,\qquad
             B_*=(-\delta_0 b+q\psi)d-qc r .                         \tag{261}
$$
Here $B_*$ uses the current upper $c$. If the first test fails then the second test is independent of the fourth choice. Indeed two such lifts differ by an actual second Kummer multiplied by $\lambda^2$, with pure $w$ upper. Pair that second Kummer with a pure $D_*$ second lift of $Y_v$. Isotropy of the local second Kummers gives exactly zero on the difference in (261), using orthogonality of the blocks.

To prove these tests we recall the cost at the split scalar probes. At a probe of slope $a$, take the local fourth torsion lift with numerator $P(a e+\lambda m)$ as in fourth.md §4. Its $D_*$ entry divided by $\lambda^3$ is
$$
              a\big(\delta_0\psi\, d+(p\gamma+qU)r\big).
$$
Indeed the actual $w$ numerator is $-a w\bmod\lambda$, and the opposite fourth action entries are the negatives of the displayed upper-right action entries by the similitude. If $a=0$, then $b=\psi=c=0$. Otherwise $\gamma=0,\ b=-a\psi,\ c=a\tau$ and the difference from $B_*$ is $a q Dr$. Thus all probe costs in (261) vanish. At the fresh switches and retained inert scalar sites $X=b=\psi=0$ giving the same conclusion.

In the first test take three identical copies of the failure, assigning $Y_v$ on each and zero on a fourth. This has no scalar cost. At the stage (235) these assignments force $H\ne0$ for every global second Selmer lift $Y_2$, since $H=0$ would supply the forbidden pure lift locally. Thus §5 of fourth.md makes (236) nonzero.

In the second test use one copy of the nonzero assignment, with zero copies for all comparisons. Here are details of the scalar constraints on the positive $Y=y d+z r$, with $y$ negative and $z$ positive. The required linear costs are
$$
 (y,b)=(y,\psi)=(z,\tau)=(z,c)=(z,\gamma)=(z,U)=0 .
$$
There is already the relation $(y,b)+(z,\tau+U)=0$ by isotropy against $Dr$. We use the same scalar Hilbert conventions as fourth.md §2. On a probe $a=\pm1,\ b=-a\psi\ne0,\gamma=0$ take a multiple of $Dd$. The pair $(y,b),(y,\psi)$ is a nonzero multiple of $(-a,1)$, so the two axes pay these two costs. A multiple of $Dr$ at such a probe with $U\ne0$ changes neither, and has $(z,c)=a(U,\tau)\ne0$. Such a probe exists by independence of $U,\gamma$ and the signs of $b,\psi$. A multiple of $Dr$ at $b=\psi=c=0$ changes only the remaining free $(z,\gamma),(z,U)$ and can pay both by varying the unramified readings. Thus the relation pays the last linear cost. The quadratic cost $(y,z)$ is adjustable by an opposite pair of $Dd$ assignments at identical nonzero $b$ probes, contributing twice $(\tau,b)\ne0$ and zero linear costs. All these assignments have zero (261) cost.

Use these assignments for $Y$ in fourth.md §3 in addition to the usual basis triples and detection zeros, in place of the slope pair there. Prepare $S_1$ separately with disjoint supports and zero on the new sites, then take $S_2$ on disjoint triples. The first fixed tuple detection by subtracting the untouched copies and the dimension bounds of (235) are unchanged. In particular the possible $H$ still has the untouched $b$ probes and the separate $Y$ basis triples for its independence. If $H\ne0$ proceed as in §5 of that note. If $H=0$, use for the global fourth cochain of $C_2$ a lift supported on $w$ plus $\lambda^3 B_*$ on $D_*$. Its differential has zero $D_*$ projection by (260) and additivity of $B_*$, so the CT comparison has zero global primitive against $Y_2$. The local cost is (261) up to a common nonzero unit, since the two $D_*$ projections agree through length three. Thus the one nonzero assignment and its conjugate, with all corrections zero, prove (236). The remaining changes (237)–(240) have the same proof, with the auxiliary supports disjoint from the added tests.

Consequently in a remaining failure **every** pure local $D_*$ first Kummer lifts purely to length two, and $C_2$ locally has a fourth actual lift with $D_*$ part exactly $\lambda^3 B_*$. The last assertion uses self-duality: if (261) is always zero, $B_v-B_*$ belongs to the projection of the first Kummer space onto $D_*$, so one can subtract a bottom local first Kummer.


## 8. A single negative partner at any coupled place

Continue with independent $U,\gamma$ and (250). In fact if any local first Kummer space is not preserved by $P$, the hypothesis (259) is unnecessary. This includes a failure over any chosen finite extension of an old positive completion, using the insertion of §7. We may take $C_2=P N_2$ second Selmer, since otherwise the earlier argument applies. We have (249). The only fixed first tests modulo torsions are $X,Q_w=P X$, both positive.

At the old split sites prescribe a negative tuple $Z=z_w w+z_d d+z_r r$ by the full basis triples and zero copies of [invariant.md](invariant.md) §2, including the triple and untouched copy witnessing failure of the local projection. Thus $z_w,z_d$ are positive scalars and $z_r$ negative. Use disjoint triples as needed, with additional detection zeros as in secondary.md §4 so that the scalar main difference vectors of $z_w,z_r$ are both nonzero. We detail this last assertion. Each scalar has a nonzero entry on a scalar graph by its own basis triple. After specifying that triple take enough extra good split places, where the assignment is zero, to detect every nonzero old global scalar unramified outside the original protected set. Any equality to one of the enlarged global source spaces would be unramified at the extra places by the zero localizations there, hence belongs to the original set of scalars and would have to be zero. This is impossible on the triple. The positive and negative main difference assertions now follow as in (127) of [C25/third-reading.md](../C25/third-reading.md). All linear and quadratic scalar costs vanish by the identical triples.

Take the scalar realization with $n=3$, giving the exact first quotient
$$
                     X,\ Q_w\quad(+),\qquad Z\quad(-).              \tag{262}
$$
Indeed the torsion-inclusive dimensions are $4,2$, with difference two. The raw difference is $n-1$ by (99) of [C25/imbalance.md](../C25/imbalance.md). The commutant and triple calculation of invariant.md §2 gives just the one extra fixed class $Z$: there is no nonzero sign-reversing commuting map, and the witness forces the block scalars equal. Repeating a coupled site makes both proper support defects arbitrarily large. Hence the full count of [extended.md](extended.md) §§3–5 applies.

At the main split primes of this switch first use the independent $\Delta^N_w$ in (149) of [C25/projective-reading.md](../C25/projective-reading.md) to prescribe $\Phi_C(Z)\ne0$. A third lift of $C_2$ can be taken to be the projection of a third lift of $N_2$, since $P$ commutes through length three. Thus the fresh formula (127) uses only the $w$ coordinate with the already nonzero positive main difference vector. This use of that formula adds the $w$ summand to its two displayed coordinates; the residue and reciprocity proof is coordinatewise. All old costs are fixed by the assigned localizations. Keep the $w,d$ readings fixed and use $\Delta^N_r$ of (126) to set $\Phi_N(Z)=0$ with the nonzero negative main difference vector. These two prescriptions are compatible by (149) and (126) and do not affect the scalar realization. The two second lifts have trivial cohomology classes at the complete boundary, so (201) preserves (249).

All primary pairings in (262) are zero. The argument of secondary.md §5 applies with this $Z$: its only required properties are its sign, the two secondary entries and the dimensions. Explicitly the nonzero entry excludes $Z$ and excludes a nonzero $Q_w$ coefficient of an actual class, and odd dimension with finite terminal mixed Sha forces $X$ actual. Then $[N_2]$ belongs to the negative first image, where pairing with $[C_2]$ is injective; (249) forces $[N_2]=0$. This gives the exact lower comparison.

**Consequence.** In addition to (260), every remaining failure for independent $U,\gamma$ requires at every indicated local extension that the first and second Kummer spaces split into their two blocks. The first assertion follows from (262). By §7 every pure $D_*$ first class lifts purely at length two. Thus the projection to $D_*$ of the bottom of any actual second lift of a pure $w$ first class pairs trivially with the full pure $D_*$ first Kummer, by length-two isotropy against the pure lifts on that block. The latter first Kummer is self-annihilating on $D_*$ since the first Kummer space splits. Hence that bottom projection can be subtracted by a pure first Kummer to give a pure $w$ second lift. These two pure lift assertions and first splitting imply full second splitting by bottom exactness.
