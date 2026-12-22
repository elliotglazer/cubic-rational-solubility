# C12. Conditional stopping for the sign-irreducible first action

The inputs are those of [rank.md](rank.md), including the single-polynomial rational prime-value conjecture in [oneprime.md](oneprime.md), the common geometric hypotheses, full rotations, $\epsilon=+1$, and finite $\mathrm{Sha}(W_*/K)[3^\infty]$ for the mixed threefold on the terminal twist over the final positive field $K=k(\zeta)$. No elliptic Sha hypothesis is needed. We replace (158) by
$$
 \text{no nonzero proper signed subspace of }M
             \text{ is stable under every }B(g).                    \tag{173}
$$
Here $M=\langle e,r,t\rangle$, of signs $(-,+,\delta)$, with first action $\tau I+B$ as in that note. Precisely the cases excluded by (173) are
$$
                         \delta=-1,\quad G=\pm b,\quad V=0.
$$
This follows from the invariant-line calculation of [rank.md](rank.md) §1, using self-adjointness to take the orthogonal line of any invariant plane. In particular (173) holds throughout $\delta=+1$.

**Conclusion.** The primary mixed radical modulo torsions can be made exactly the line of the mixed mark $X=ce+\psi r$. The two actual elliptic points and the mixed second lift still give the exact lower comparison. Under the stated hypotheses the original mark is globally Kummer. The first Selmer groups may have extra classes. We first explain why the extra classes used to pair with inherited tests impose no lower-coordinate restriction in the argument.

## 1. A third cohomology lift along the terminal family

Use a seed with the compatible mixed second Selmer $N_2$, and suppose first that a third mixed Selmer $N_3$ reduces to it. The construction of such a seed under (173) is recalled in §2. More generally in this section it suffices to have a third **global cohomology** lift at the seed, with the old local errors paired to zero against the specific tests under consideration.

We use [split.md](split.md) with one permissible enlargement. Before the affine seed choose a fixed finite Galois extension $F_{\rm old}$ of the positive field, Galois also over the signed base and a three-group over the positive field. Include the fields of the rotations and all entries of $B$. Require the additive characters of this field among the preseed probes. Preserve the field under prime-to-three changes of constants. In (155) use
$$
 F_0=F_{\rm old}K(c),\qquad
 \mathcal L=\mathcal A(F_{\rm old}/K)+\langle c\rangle,\qquad
 F=F_0(N_t).
$$
Here and below the earlier fields denote their composita with the current positive field. The same proof gives
$\mathcal A(F/K)=\mathcal L,\ \tau\notin\mathcal L$.
Indeed $c,\tau$ are independent modulo the old additive characters by the two slope probes, and $K(c)$ is disjoint from the old field. Use $g$ with $\gamma(g)=1,\ \psi(g)=0$ and $h$ fixing the old field with $c(h)=1$. Their commutator lies in $\Gamma_{F_0}$ and reads nonzero on $N_t$ by its differential. All other uses of $F$ in [split.md](split.md) are unchanged. In particular $\psi$ can be varied over a fixed old boundary value since the boundary there is controlled by $c,b$. Transitivity of the block action and the two separated inertia comparisons apply to the regular label set of this larger $F$.

Work over $K$ on the parameter line with the final boundary of [split.md](split.md) §4 deleted, and denote the open curve by $\mathscr U$. The mixed second cocycle $N'_2$ of (156) gives a class in $H^1(\mathscr U,W[\lambda^2])$ for the varying twist. To check extension over the open line, the scalar twist is étale there, including at infinity because the scalar degree is a multiple of three. The actual elliptic points extend by properness, and their Kummers are unramified. The permutation sums in (156) have zero inertia away from the finite roots. At infinity their inertia cancels by the sum of weights and divisibility of the degree, as in §4 of that note. The last coordinate extends by the lower comparison because the fixed mark is constant in the parameter. Equivalently the finite torsor over the generic point has zero inertia at every point of this smooth open curve, hence extends by normalization.

At a geometric branch with arithmetic residue field $E$ on the positive line consider the complete local field $E((s))$. The field $E$ contains the specified $F$. On this local group the upper $X$ vanishes, the mixed first action is scalar, and the two bottom entries in (156) are
$$
                 N'_t=0,\qquad N'_r=-\rho_i(\tau+\xi).
$$
Indeed the unit factors have the same cube classes as at the branch, where (157) vanishes. The bottom elliptic entries are each multiples of $\tau+\xi$. Here is a local verification valid over this characteristic-zero residue field. On each elliptic factor the first label vanishes, and the actual point has a third Kummer lift over the complete field. Inertia acts through a primitive scalar, so the value of a third cocycle on a tame generator, lying in $\lambda W[\lambda^3]$ in the corresponding factor notation, can be removed by a coboundary. After this change the cocycle takes values in inertia invariants by normality, hence in the last kernel. Its length-two reduction is zero as a class. Thus the original elliptic second representative is a coboundary and its bottom is a multiple of the scalar first action. This is the local argument of [C26/higher.md](../C26/higher.md) §2. The fixed lower mark also vanishes at this branch since all the rotations do. The $p$-identity now makes the mixed bottom $e$-entry a multiple of the same scalar. Consequently the entire mixed $N'_2$ is a coboundary at the complete branch field.

The obstruction to a third cohomology lift belongs to $H^2(\mathscr U,M)$ over the positive field, by the sequence of the last kernel. It has zero residue at each boundary point by the preceding paragraph, so is the restriction of a class on $\mathbf P^1_K$. By the projective bundle formula its constant part is zero, by specialization at zero and the given seed lift. The remaining summand is a multiple of $c_1(\mathcal O(1))$ with coefficients killed by three, as in [C26/higher.md](../C26/higher.md) §3.

We kill this last summand while retaining the single orbit and every angular requirement in [split.md](split.md). Pull back by
$$
                           u=v^3-a v,\qquad a\in k .                 \tag{174}
$$
For the chosen reference root $\theta\ne0$ of the boundary, the generic polynomial $v^3-a v-\theta$ is irreducible over $E(a)$, since the rational function $(v^3-\theta)/v$ has degree three. Its discriminant $4a^3-27\theta^2$ is nonsquare. Choose $a$ by Hilbert irreducibility over $k$, preserving the finite Galois closure of this cover over $k(a)$, including the constant fields. This gives the same non-Galois cubic over $E$ and separability over all roots. Thus the pullback is still one orbit over $k$ and its new root field has no cyclic cubic subextension over $E$. Any additive character over $F$ which becomes zero on this field was already zero over $E$, and the same applies to a difference between the extra angular character and a restriction from $F$. Both angular requirements therefore survive. Regularization is unchanged by (174), by grouping the normalized factors over each old root as in [split.md](split.md) §4. Pullback by this degree-three map kills the Chern summand and retains the base input zero.

Exactness now supplies a third cohomology lift $N'_3$ on the new open curve. By adding a constant bottom class one may make its value at zero equal to the given $N_3$, because both lift the same $N_2$ and the bottom module is constant over $K$. Protect all places of bad integral extension of these finite data. On specializing sufficiently close to zero there, the local classes are identified with the seed classes by étale continuity. At other good places where the parameter avoids the boundary modulo the place the lift is unramified. We specialize integrally outside the protected set.

It follows that for each fixed first Selmer test $T$ whose coefficients belong to $\mathcal L$ and whose old restrictions are retained, the obstruction functional of lifting $N'_2$ to the third Selmer on the terminal twist vanishes on $T$. Indeed all new boundary primes split $F$, so $T$ is zero on their local groups. At protected places there is no error for a seed third Selmer, and at remaining good places use the unramified lifts. Apply the cochain comparison of [tower.md](tower.md) §3 to the global $N'_3$. With a seed having errors, the same argument copies their sum on $T$ multiplied by the field degree, by local restriction and the invariant formula. In particular once the terminal $X$ is actual and the mixed primary group is killed by $\lambda$, the resulting assertion is
$$
                          \langle[N'_2],[T]\rangle_{\rm CT}=0.        \tag{175}
$$
One can see this directly by subtracting the third Kummer of an actual point lifting $X$. The remaining second class is the bottom inclusion of a first Selmer class. Its lifting error to length three is precisely the primary lifting error of that first class, by the diagram of successive kernel inclusions. This proves (175) without imposing any restriction on the new partners used below.

## 2. Fixed tests and seed

For (173) the centralizer of every $B(g)$ in $\operatorname{End}(M)$ consists of scalars. Indeed decompose a commuting operator into its sign-preserving and sign-reversing parts. Both commute since the family of matrices is stable under sign conjugation up to a common minus. A sign-reversing operator has nonzero signed kernel by the unequal sign dimensions. A sign-preserving operator has a scalar eigenvalue on the one-dimensional sign space, and subtracting this scalar gives a nonzero signed kernel as well. Each kernel is $B$-stable, proving the assertion.

Use the height-three construction of [tower.md](tower.md) and [C25/commutator.md](../C25/commutator.md) §§1–6. The first and second steps are [support.md](support.md), [angular.md](angular.md), [C25/direct.md](../C25/direct.md) and [C25/secondary.md](../C25/secondary.md). The third step applies by the centralizer assertion and (67) of the commutator argument. It can modify the bottom of the second lift in the two directions perpendicular to $e$. We use **the resulting reduction** as $N_2$, so that the third lift is Selmer and the $p$-comparison remains exact. Start the tangent parameter at this new seed.

Here are the auxiliary field choices and probes, all specified before the initial seed.

* Use $F_{\rm old}$ containing the untwisted mixed and elliptic actions through length three and the primitives $W_w$ of (60) of [C25/commutator.md](../C25/commutator.md) on the subspace where the primitives exist, together with their conjugates. We can take the fixed field used in §2 of [tower.md](tower.md). Keep all slope-zero and slope-one split probes spanning the kernel of the rotations on the elementary quotient, and all three axis probes, as in §1 of [rank.md](rank.md). Include the two slopes for every commutator of lifts of basis vectors in the first-derivative and rotation evaluation space as in (62)–(64) of the commutator argument. These last probes have zero old elementary evaluations. We may use as many split copies of each type as desired by the all-branches choice of [rank.md](rank.md) §1.
* Include at least five good inert places with $B=0$, all fixed additive characters zero over the positive completion, scalar inertia primitive and $c=0$. Use the involution Frobenius in $F_{\rm old}/k$ and the order-two third-output prescription of [C25/result.md](../C25/result.md) §2 on all branches. These have no cubic or quadratic ray cost. They can be included in the original affine seed. Later near-seed choices retain the local data, taking split copies in all intervening changes of constants. For the initial plus chart, $V/U=B_{\rm ell}^2(s/q)^3$ is first chosen a scalar unit, with $B_{\rm ell}$ a scalar times a cube locally. Thus $s/q$ can be taken a scalar times a square, and remains so after the small perturbation enforcing order two. Since $x=sqR$ with $R$ scalar, $N_{K/k}(x)$ is a square at these inert probes. This remains so under scalar rescaling and local continuation of the points. Hence the possible quadratic extension splitting the node in [oneprime.md](oneprime.md) §1 is split there, and globally cannot contain the cyclotomic quadratic extension. The sign on the positive completion is retained.
* We keep the unbounded probe repetitions needed for the dimension estimates below separate from the bounded lists used to prescribe local partners. At any step after the seed one can make more identical copies of an individual protected split place by quadratic base extensions split there and at all other protected places, disjoint from the prescribed finite fields by a new ramified prime. The node extension itself may change a split probe completion by degree two, preserving its nonzero readings up to multiplication by a unit. Subsequent identical copies may be taken after that extension. All further changes of constants in [split.md](split.md) can be taken split at the retained probes.

Let $\mathcal T_\pm$ be the spaces of signed first Selmer tests
$$
 T_w=cw-\psi A-bH,\qquad
 w\in\langle r,t\rangle,\quad Bw=bA+\psi H+\gamma C                 \tag{176}
$$
of signs $+,-$ respectively, with $w$ of the opposite sign. This is exactly (59) of [C25/commutator.md](../C25/commutator.md). The requirement on $B w$ is equivalent to annihilation of $w$ by $B$ on the kernel of the rotations. These spaces are taken on the seed, so a direction contributes only when it really is Selmer. For arbitrary classes with coefficients in $\mathcal L+\langle\tau\rangle$, subtract first a torsion to remove $\tau$, then a multiple of $X$ to remove the $e$-component of the $c$-coefficient. At slope zero on the kernel of the rotations the remaining fixed part has to vanish, and at slope one the $c$-coefficient must be annihilated by the corresponding $B$. Evaluations at the three axes force exactly (176), by the local scalar-inertia graphs. Thus the inherited space is the direct sum of torsions, the mark in the positive sign, and the indicated $\mathcal T_\pm$. Independence follows from the coefficients of $\tau,c$.

Write
$$
 t_\pm=\dim\mathcal T_\pm,\qquad
 \mathcal R_\pm=\operatorname{rad}(\langle\, ,\,\rangle_{\rm primary}
                             |_{\mathcal T_\pm}),\qquad
 h_\pm=\dim\mathcal R_\pm .
$$
Prime-to-three base extensions preserve the membership of these fixed classes by local restriction and transfer, using the sum over all places above any old place. The primary pairing scales by the degree by the same local invariant calculation. In particular these four sizes can be used to make the final choice of inert places.

Perform §1, including (174). As the last quadratic extension, use [rank.md](rank.md) §1 with exactly $n$ ramified old inert places, and with all other old exceptional nonsplit places, including those above three, becoming split for the cyclotomic field. Keep the separated comparison split and impose disjointness from the finite Galois data as there, now including the Galois closure used for (174). The choice is
$$
 \begin{split}
 u&=\dim M^\chi,\qquad v=\dim M^1,\quad d_0=n-1,\\
 a&=u+1+t_++h_+,\qquad b_* =v+t_-+h_-,\\
                    (u-v)d_0&=a-b_* .                              \tag{177}
 \end{split}
$$
For $\delta=+1$, $u=1,v=2,\ t_+=0$, hence $n=1+t_-+h_-$ lies between one and five. For $\delta=-1$, $u=2,v=1$ and $t_\pm\le1$, so $n=3+t_++h_+-t_--h_-$ is also in that range.

## 3. The scalar localization model

Use $S$ for a finite set of split places including all old exceptions other than the selected $n$ inert sites. Include all places over three and all retained split probes. Protect every exceptional place of the family including the third cohomology lift. For each place of $S$ choose a positive completion. Write
$$
 \mathcal V=\bigoplus_{q\in S}H^1(K_{\tilde q},\mathbf F_3),
 \qquad \dim\mathcal V=2N,\qquad
 \mathcal H\subset\mathcal V\otimes M
$$
for the direct sum of the scalar spaces and the direct sum of the mixed local Kummers, respectively. The scalar form is the summed Hilbert pairing. The space $\mathcal H$ is Lagrangian of dimension $3N$ for its product with $\beta$.

Use the scalar localization construction of [C25/incidence.md](../C25/incidence.md) §§1–2. Off $S$ the old scalar conditions are unramified except at the $n$ selected sites, where the negative line is allowed and the positive line is zero. This describes the whole mixed first condition coordinate by coordinate, since the first graph at each such inert site is scalar with primitive inertia. The old localized negative and positive scalar spaces $G_0^-,G_0^+$ are mutual annihilators, of dimensions $N+d_0,N-d_0$, and both localization maps can be made injective by adding good split detection places. In particular
$$
       P=\mathcal L^-\oplus\langle\tau\rangle\subset G_0^-,
              \qquad Q=\mathcal L^+\subset G_0^+ .
$$
In this section $Q$ denotes a scalar subspace only. All fixed positive additive characters vanish at the chosen inert sites, as required.

For **any** $G$ with
$$
                \dim G=N+d_0,\qquad P\subset G\subset Q^\perp       \tag{178}
$$
one can specialize the family with new negative and positive scalar spaces localized injectively onto $G,G^\perp$. To apply the argument of the cited §§1–2 with the enlarged labels, the only substitution needed in its negative evaluation prescription is to take a hyperplane of $G\cap G_0^-$ containing $\mathcal L^-$ but excluding $\tau$. This is possible by (155). The positive evaluations kill $Q$ by the prescribed source localizations. The extra angular character of (157) is independent of all restrictions from $F$, so its unit column is still available. Every selected split switch and the single residual prime split $F$. The old scalar labels in $\mathcal L$ localize unchanged. The tuple formerly denoted by $\tau$ is now represented by the new scalar digit $\tau+\xi$, since $\xi$ vanishes at $S$. This scalar realization is the only use of the rational prime-value assumption.

Consequently the two terminal mixed first spaces localize to
$$
 \begin{split}
 A(G)&=\mathcal H\cap(G\otimes M^\chi+G^\perp\otimes M^1),\\
 B(G)&=\mathcal H\cap(G^\perp\otimes M^\chi+G\otimes M^1).
 \end{split}                                                       \tag{179}
$$
Their dimension difference is $(u-v)d_0$ by orthogonality or (160). With only $P,Q$ in place of $G,G^\perp$, the intersections are precisely the inherited spaces of §2. At a new switching prime all fixed tests (176) vanish and the new torsions satisfy the new graph. Off $S$ and the switches the scalar conditions just stated hold on all the fixed data. Thus the old and terminal inherited memberships agree.

## 4. Prescribing partners for the radical of the fixed tests

For each sign and basis vector of $\mathcal R_\pm$ we prescribe one partner $Y_j^\pm$ as a tuple in $\mathcal H$. The scalar components of all these tuples will be included in (178), on the side of the required coefficient sign. The primary pairing of a test (176) with any partner so realized is a linear functional of the partner's old local tuple alone. Indeed use (61) of [C25/commutator.md](../C25/commutator.md) with the actual elliptic second cocycles and the varied mixed $N'_2$. Its $W_w$ is fixed. At every new switch the upper is zero, the first graph is scalar, the total second cocycle is locally actual and $W_w$ vanishes. The resulting second lift of the test is locally actual because a common scalar graph is preserved by the coefficient map. Thus there is no local contribution there. At the retained inert sites the same argument applies with $c=0$ and the fixed cochains zero on the positive group. At all other unprotected places everything is unramified. At the old places in $S$, the lift agrees with its seed formula under the near-zero local comparison of [split.md](split.md) §2. A possible common scalar frame shift applies in the same way to the upper test by linearity. This proves the assertion and also shows that the primary restriction to $\mathcal T_\pm$ is unchanged on the fixed base.

At the retained commutator probes the old first graph is $\tau M$. A prescription $Y_j^\pm=\tau m$ there reads, up to the nonzero tame and sign factors, the linear functional
$$
                  w\longmapsto\beta(U_w(g,h)+a_q V_w(g,h),m)
                                                                        \tag{180}
$$
of (62)–(64) of that note. Both slopes $a_q=0,1$ are present. Use $W_w$ averaged in its differential's sign as in §4 of that note. The conjugate doubles the signed contribution. These functionals already separate the test space using $m\in\langle r,t\rangle$, by (65)–(67) and the scalar centralizer proved in §2. Choose the tuples independently on these probes so their pairing matrix with the chosen basis of $\mathcal R_\pm$ is the identity. Every old scalar label is zero or a multiple of $\tau$ at these probes. Thus all scalar orthogonality conditions between opposite sides, both with fixed labels and between the chosen tuples, hold there.

Add the following prescriptions on disjoint identical copies of good split probes. For each $j,\pm$, each of the spanning Frobenius types of §2, and each basis vector $m$ of $M$, assign to $Y_j^\pm$ the local graph vector $Dm$ on **three** identical copies. All other partners are zero on those copies. Keep a fourth copy with all partners zero. Use the same recipe also at a zero first-matrix probe. At all remaining places the partners are zero. The identical copies can be taken after the seed and node field, as in §2. At each triple the sum of contributions to every primary test and to every scalar pairing is zero in $\mathbf F_3$. Thus (180) is unaffected, and the enlarged labels $P',Q'$, obtained by adjoining the negative scalar components to $P$ and the positive ones to $Q$, satisfy $P'\perp Q'$. For example an $A$-partner contributes its $M^\chi$ coordinates to $P'$, and a $B$-partner contributes those to $Q'$. The triple and zero assignments also give independence of these scalar components modulo the old labels on their respective sides, by reading the inertia differences for each basis vector.

Set
$$
 T_A=P'\otimes M^\chi+Q'\otimes M^1,\qquad
 T_B=Q'\otimes M^\chi+P'\otimes M^1 .
$$
Then
$$
              \dim(\mathcal H\cap T_A)=a,\qquad
              \dim(\mathcal H\cap T_B)=b_* .                         \tag{181}
$$
Indeed an element of either enlarged space has the form of an old-label tuple plus a sum of constant matrix multiples $L_jY_j$. Each $L_j$ preserves signs for a same-sign partner and reverses them for an opposite-sign partner. Compare the assigned and zero copies for each $j,m$. Their difference has to be locally in the graph, hence $L_j Dm=D L_jm$ by its inertia coefficient. This gives $[L_j,B(g)]m=0$ for every chosen $g,m$. These $B(g)$ span the full first image, so each $L_j$ is scalar and the sign-reversing ones are zero. Subtracting the corresponding partners leaves precisely the old inherited intersection. The independence just proved gives (181).

## 5. Minimizing the two spaces

Choose $G$ uniformly among the spaces in (178) with $P'\subset G\subset (Q')^\perp$. The dimensions $p=\dim P',q=\dim Q'$ are bounded independently of the number of probe repetitions. The family is nonempty once $N$ is large. We bound the expected number of nonzero quotient vectors of $A(G)/(\mathcal H\cap T_A)$. Use signed support modulo $T_A$, namely the smallest signed $D'\subset M$ for which the vector lies in $\mathcal V\otimes D'+T_A$. Equivalently take the images of the two coefficient maps modulo their respective scalar labels and dualize to get the supporting coordinate subspaces. Write $i,j$ for the dimensions of the negative and positive parts of $D'$. For an individual candidate the probability is zero unless all required scalar orthogonality conditions hold, and otherwise is
$$
                 (1+o(1))3^{-i(N-d_0-q)-j(N+d_0-p)+ij}.             \tag{182}
$$
This is (107) of [C25/incidence.md](../C25/incidence.md), by counting $(N+d_0-p)$-planes in the $(2N-p-q)$-space $(Q')^\perp/P'$ containing $i$ independent vectors and killed by $j$ independent functionals. The error tends to zero uniformly for these bounded dimensions.

For each proper nonzero signed $D'$, arrange
$$
   \dim(\mathcal H\cap(\mathcal V\otimes D'))
                             \le (i+j)N-L                           \tag{183}
$$
for $L$ arbitrarily large. The argument is the local estimate of [rank.md](rank.md) §2. A good split place off three without ramified scalar contributes at most $i+j$ and each good split scalar-ramified probe contributes exactly
$$
                  i+j-\operatorname{rank}(D'\xrightarrow{B(g)} M/D').
$$
This rank is positive on some repeated type by (173). Even for a degenerate $D'$ the possible excess from all primes above the original bad set and three is bounded by a fixed multiple of the final absolute degree, by the full local Kummer dimensions there. The all-branches probe repetitions of §2 give at least the relative degree divided by two copies of each initial probe, so their initial number can dominate this bound by any required margin. This proves (183). Since there are at most $3^{up+vq}$ fixed-label translates and only finitely many signed support choices, (182) and (183) give arbitrarily small total contribution from proper nonzero supports.

At full support the linear orthogonality conditions on an $A$-candidate are exactly membership in $\mathcal H\cap T_B^\perp$. This space has dimension
$$
                     3N-uq-vp+b_*
$$
by (181) and the Lagrangian property. The $uv$ remaining orthogonality equations are the scalar Hilbert sums (163) of [rank.md](rank.md). Every nonzero combination has arbitrarily large quadratic rank by the repeated spanning probes, since a commuting skew-adjoint cross-sign operator must vanish. Restriction to the displayed linear subspace decreases the rank by at most twice its bounded codimension. The elementary Gauss-sum argument of (170) therefore bounds the candidate count by
$$
                    (1+o(1))3^{3N-uq-vp+b_*-uv}.
$$
It suffices for this bound to count every simultaneous zero, whether or not it has full support. Multiply by (182) for $i=u,j=v$ and divide by $3^a$ to count quotient vectors. The result is
$$
                  (1+o(1))3^{(u-v)d_0+b_*-a}=1+o(1)
$$
by (177). Support zero contributes no nonzero quotient vector. The total expectation is strictly less than two with enough copies. Since a nonzero quotient over $\mathbf F_3$ has at least two nonzero vectors, one $G$ gives exactly the inherited and prescribed space on the $A$ side. Equations (177) and (179) then give exactly the prescribed space on the $B$ side as well. Realize this $G$ by §3.

## 6. Stopping and the lower comparison

Torsions and the mark are in the mixed primary radical, the latter by the compatible second Selmer. The two signs are orthogonal for the primary pairing. In either sign the space of tests plus its partners is nondegenerate. Indeed any vector orthogonal to the tests has zero partner coefficients by pairing against $\mathcal R_\pm$, and its remaining test component lies in $\mathcal R_\pm$. Orthogonality against the partners then forces zero. In particular, inside this nondegenerate space the orthogonal complement of the tests is exactly $\mathcal R_\pm$. Thus
$$
                   R_W=U_W+\langle X\rangle .
$$
Finite mixed three-primary Sha and [gluing.md](gluing.md) §3 give that $X$ is actual. Moreover the finite primary group $\mathcal G=\mathrm{Sha}(W_*/K)[3^\infty]$ is killed by $\lambda$. In fact the radical on $\mathcal G[\lambda]$ is $\mathcal G[\lambda]\cap\lambda\mathcal G$ by perfectness and adjointness. It is zero here, and any nonzero $\lambda\mathcal G$ would contain a nonzero element killed by $\lambda$.

By (175), $[N'_2]\in\mathcal G$ is orthogonal to every fixed test. As the images of tests and partners now span $\mathcal G$, this puts $[N'_2]$ in the image of $\mathcal R_++\mathcal R_-$. Choose a representative $T$ in that test space. Subtracting its bottom inclusion from $N'_2$ gives an actual second Kummer, by equality in $H^1(K,W_*)$. The change to the old $p$-image is just $(e\cdot T)z$. By (176) this scalar belongs to $\langle b,\psi\rangle$, which is contained in the known global space $\mathcal D$ in [gluing.md](gluing.md) §3, supplied by the actual elliptic points and torsions. Hence (13) holds with $a=0$ in its notation, proving the original Kummer assertion. In particular no constraint on the $e$-coordinates of the partners was used.

The prime-value assumption remains essential to the present scalar realization step. This argument gives no uniform conclusion for the signed invariant-line case $G=\pm b,\ V=0,\ \delta=-1$. The construction of the third cohomology lift and (175) in §1 are independent of (173) once the indicated seed input is supplied.
