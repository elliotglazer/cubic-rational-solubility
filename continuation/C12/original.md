# C12. Stopping on the original fivefold with only the compatible second lift

This criterion uses the single final twist of [gluing.md](gluing.md) and the exact global length-two **Selmer** comparison of [angular.md](angular.md), [C25/direct.md](../C25/direct.md) and [C25/secondary.md](../C25/secondary.md). The length-two lift is the input. We do not assume the mixed mark is globally Kummer or has any third lift. The rank and scalar conditions below are extra conditions on this very twist. The same isogeny pairing identity is used for a different decomposition in [C23/result.md](../C23/result.md) §5.

## 1. A scalar test for the primary row of the original mark

Use $K=k(\zeta)$ and the signed first modules of [result.md](result.md) §1. Denote the principally polarized original fivefold by $J$, its neighbour by $J'=E_+\times E_-\times W$, using the integral models at three. On lattices let $f:J\to J'$, $g:J'\to J$ both be the maps $\lambda$. Their compositions are $-3$, their polarizations give $f^\dagger=-g$, and they exchange signs. All naturality statements may equally be read with the localized maps at three. Let $S_J$ be the joined first Selmer over $K$, $U_J$ its primary torsion Kummers, and $R_J$ the radical of the primary Cassels–Tate pairing. A superscript $+$ or $-$ denotes the full signed subspace. Write $S_W$ and $S_\pm$ for the first mixed and elliptic Selmers, using scalar coordinates on $E_\pm$.

For $Y\in S_J$, the image $fY$ is represented by a scalar character times $Q=e_++e_-+e$. Indeed the first module $T/\lambda T$ on the old lattice maps by $\lambda$ into $T'/\lambda T'$. It kills $T_0=T\cap T'$ and sends the top generator $h$ to $Q$. The scalar is the image on the old top quotient, which is constant over $K$; coboundaries have zero image. In particular the whole image is a first Selmer on the neighbour by functoriality. Define two scalar spaces over $\mathbf F_3$:
$$
 \begin{split}
  H_{\rm top}&=\{x:\ fY=xQ\text{ for some }Y\in S_J^+\},\\
  H_\cap&=\{x\in H^1(K,\mathbf F_3)^\epsilon:\
                 x\in S_+\cap S_-,\ xe\in S_W\}.
 \end{split}
$$
Then $H_{\rm top}\subseteq H_\cap$. In fact $Q$ has sign $-\epsilon$ and $f$ changes sign, so the scalar has sign $\epsilon$.

Suppose actual elliptic lifts $R_E$ and a mixed length-two Selmer $N_2$ satisfy $p(R_E,N_2)=\eta$ as in (12). Let $\langle\, ,\,\rangle_J$ denote the Cassels–Tate pairing on the indicated images in Sha, and similarly for $W$. Then the original primary row is
$$
 \boxed{\qquad
  \langle[\eta],[Y]\rangle_J=-\langle[N_2],[xe]\rangle_W
                \quad (Y\in S_J^+,\ fY=xQ).
       \qquad}                                                       \tag{109}
$$
Indeed $p$ on the specified subgroup is the restriction of $g$ to length two, as in [gluing.md](gluing.md) §2. The two elliptic lifts have trivial image in the Weil–Châtelet groups. Apply adjunction for $g$, and take the mixed component of $fY$. The opposite sign pairs to zero by conjugation invariance. The formula also makes sense without finiteness, using the Cassels–Tate pairing before dividing by its radical.

Consequently $\eta\in R_J^+$ if $H_{\rm top}=0$, in particular if $H_\cap=0$. More generally it suffices that every $xe$ for $x\in H_{\rm top}$ lift to **mixed** length-three Selmer. Such a class maps into $\lambda^2\mathrm{Sha}(W/K)$, and $\lambda^2[N_2]=0$. A test for the row just on $H_{\rm top}$, not on every pure mixed Selmer class, is exact by (109).

A simple sufficient case of $H_\cap=0$ is that one elliptic first Selmer is spanned by its torsion and chosen point, with the sign conventions of [gluing.md](gluing.md) and the two seed probes giving $c,\tau$ independent modulo the rotations. Its conjugate then has the analogous description. Indeed these spans in the scalar character space are
$$
                \langle\tau+\psi,c-b\rangle,\qquad
                \langle\tau-\psi,c+b\rangle .
$$
The four characters $\tau,c,\psi,b$ are independent under the full rotations hypothesis. Comparing the $\tau,c$ coefficients first shows the two spans intersect in zero.

## 2. An original-radical alternative to (72)

Assume finite $\mathrm{Sha}(J/K)[3^\infty]$. At the seed probes of [gluing.md](gluing.md) §1 each elliptic point is nontorsion, since its first label is independent of its torsion digit. On both elliptics the primary torsion is killed by $\lambda$ by the scalar inertia at a retained fresh prime. Thus $J'(K)$, and hence $J(K)$, have free Eisenstein rank at least two, using the isogeny over $K$. There is no assumption on the mixed rank here.

The following conditions on the one final twist suffice for solubility by the original mark:
$$
 \boxed{\qquad H_\cap=0,\qquad
                   \dim_{\mathbf F_3}(R_J/U_J)\le3 .\qquad}         \tag{110}
$$
In the first clause one may use either weaker sufficient test for (109) above.

For the proof let $G=\mathrm{Sha}(J/K)[3^\infty]$. Its alternating pairing is perfect, and $\lambda$ exchanges the two signs with adjoint $-\lambda$. Each sign has square order, and the two images of $\lambda$ from the two signs have equal order by adjunction and perfect duality. Thus $G[\lambda]$ has square order. The radical of the alternating form on $G[\lambda]$ has even dimension, since the form has even rank. This radical is the quotient of $R_J$ by the full first Kummer space. Modulo torsion the latter has dimension equal to the free Eisenstein rank, at least two. Hence (110) forces the quotient to be zero. By (109), $\eta$ is then actual. The argument of paper/fano.tex, Lemma fano:point applies on the common field, followed by prime-to-three descent. The proof only needed the two actual elliptic directions and the primary rank on $J$, once the exact length-two comparison was in place.

If there is an independent rank lower bound $r\ge2$ for $J(K)$ as Eisenstein module, replace three in (110) by $r+1$. For instance the mixed primary bound (72) makes $X$ actual by the length-two hypothesis and the argument in [gluing.md](gluing.md) §3, providing a third direction by the nontorsion test there. This last variant uses both original and mixed bounds.


## 3. Removing the scalar test by an inert specialization

**Main claim.** In the exchanged case $\epsilon=+1$, assume full rotations and the hypotheses yielding the compatible global length-two lift, including the usual seed probes. There is a further common extension of degree prime to three and a single twist with both elliptic points actual, the compatible mixed length-two Selmer lift, and
$$
                             \eta\in R_J^+ .                         \tag{111}
$$
There is **no** condition on the dimension of $H_\cap$, no mixed radical hypothesis, and no commutant hypothesis for (111). In particular this applies to the first exceptional row (78) under the stipulated geometric inputs. By §2 the remaining sufficient condition for solubility is the original joined radical bound $\dim R_J/U_J\le3$ on that same final twist, with finite original three-primary Sha. Neither this bound nor the vanishing of $H_\cap$ is asserted.

The point is to make all new ramified scalar places **inert** in the cyclotomic extension. A positive scalar character in $H_\cap$ then has to vanish locally at every one of them. Its corestriction is a class on the preceding field with controlled support. We arrange to kill every possible such corestriction. Actual vanishing of the class on the new field is unnecessary in (109).

### 3.1. A defective third lift and its elementary quotient

Use the preseed probes of [C25/probes.md](../C25/probes.md) §§2–3, including the probes spanning the evaluation kernel on the fixed additive data, the three axes, and the two sorts of $v=0$ probes at slopes zero and nonzero. Include all untwisted mixed and elliptic actions through level four in the fixed finite field $F_0$ of [tower.md](tower.md) §2. Take these data before the seed and keep the probes under all split copies and near-seed changes. Use the resulting signed length-two Selmer representative with the actual elliptic lifts. We use $k,K$ for this seed pair of fields.

Choose a global mixed length-three **cocycle** $N_3$ reducing to $N_2$, allowing defects in its local Kummer conditions. The obstruction in $H^2(K,M)$ vanishes by local lifting and the Brauer injection, as in tower.md §3. Take actual elliptic divisions through length three as well. Let $C/k$ be the finite field in tower.md §2 for this whole data at $m=3$, using signed representatives. Thus $C/K$ is a three-group extension and splits the seed modules through level four and all three chosen cocycles. In particular
$$
             \mathcal A(C)=\mathcal A(F_0)+\langle c,\tau\rangle      \tag{112}
$$
by (73), even though $N_3$ can have local defects. Here $\mathcal A$ denotes the characters over the positive field factoring through the indicated extension. The split-copy convention includes the base changes of the fixed fields in this notation. The actual six angular roots of the two-output family below already belong to $C$, since their cubic characters are $b\pm\psi$. No extra angular-difference markings or auxiliary attachment radicals are needed for the following construction.

On the seed, $H_\cap\cap\mathcal A(C)=0$. To see this, a positive scalar in (112) belongs to the fixed additive space alone: both $c,\tau$ are negative since $\epsilon=+1$, and the fixed space is conjugation-stable. At the fixed probe primes the scalar is unramified. A pure mixed class $xe$ unramified there must vanish since the first mixed Kummer at the probe is the graph of its first derivative, with injective projection to inertia by scalar ramification. The chosen probes span the kernel of the rotation evaluations on the fixed data and then all three rotation axes, forcing $x=0$. This proof still works over any preliminary field disjoint from $C$ and split at the probes. It uses no conclusion about new scalar characters over that field.

### 3.2. Marking roots with a negative stabilizer

Use the six-root chart of [fixed.md](fixed.md) §3 in which $q,s$ are both multiplied by $1+\sqrt{-3}\,z$ after a possible fractional linear change fixing zero. The two moving cubic outputs have three simple disjoint roots each, all finite and nonzero. Write $\mathcal B$ for their union. The third output is fixed up to a cube. Each triple separately is defined over $k$ since $\epsilon=+1$, and over $K$ the action is transitive cyclic via $b\pm\psi$. Let
$$
             H=\operatorname{Gal}(C/K),\qquad
             \operatorname{Gal}(C/k)=H\rtimes\langle s_0\rangle,
             \qquad s_0^2=1,\quad s_0\notin H .
$$
Such a lift exists by the odd order of $H$. It fixes every member of $\mathcal B$. Indeed $b,\psi$ are positive, so the permutation of $s_0$ on each triple commutes with the transitive cyclic action. The centralizer in $S_3$ has odd order.

Use [C25/height.md](../C25/height.md) §§2,4–7 with the following change in the attachment polynomial. Take $\alpha$ primitive for $C^{\langle s_0\rangle}/k$ and use
$$
                Q(u)=\prod_{h\in H}(u-h\alpha),\qquad
                              z=d u/Q(u).                           \tag{113}
$$
The index is now $H$, of cardinality $[C:K]$. Over $K$ each tail has field $C$, with one orbit and trivial stabilizer in $H$. These are exactly the conditions of §4 of that reference for gluing the old cocycle to the elliptic tails of §7. For precision, blowing up $d=Q=0$ over the henselization at $d=0$ gives a central line and a tail at each $h\alpha$, mapping isomorphically to the initial chart line by $z=h\alpha/(Q'(h\alpha)v)$ in the coordinate $u=h\alpha+dv$. Pulling back the cubic cover of the scalar gives three central copies over $K$, and one copy of that cover over each tail field. The old torsor on one central copy is $N_3$, transported to the others by the deck action. On a representative tail the elliptic combination of §7 of that reference gives the required mixed lift with the prescribed length-two quotient. All action and division data split over $C$, so the fibres both at the node and at each branch split there. Glue at the three node points by transport of one quotient-compatible fibre identification, and carry this to all the positive conjugate tails. There is no condition on the tail lift under $s_0$, since the torsor is constructed **over $K$**. The base family and its chart remain defined over $k$.

By the same proper henselian equivalence and descent to a pointed étale neighbourhood as in C25/height.md §5, retain the torsor, the quotient, its zero specialization, and the split branch fibres over $C$. Mark also the branch positions with their actual descent action. Their simple roots are indexed by $(a,h)\in\mathcal B\times H$, with $g\in H$ acting by $(ga,gh)$, and $s_0$ by $(a,s_0 h s_0^{-1})$. These markings follow by unique henselian lifting from the simple roots on the tails. Equivalently the six branches on the identity tail have lifted positions over the henselization with coefficient field $C^{\langle s_0\rangle}$, and the other positions are their positive conjugates.

Move to the smooth parameter open by [fixed.md](fixed.md) §2 in a prime degree extension $k_*/k$ disjoint from $C$, split at all original probes and protected places. Write $K_*=K k_*, C_*=C k_*$. The scalar family has root polynomials $g_i$ over $k_*$, one per $a\in\mathcal B$, monic of degree $|H|$. Indeed the marked roots are distinct and free under $H$, and each $s_0$-fixed representative $\alpha_i$ has field
$$
              L_i=k_*(\alpha_i)=C_*^{\langle s_0\rangle},
                    \qquad L_i K_*=C_* .                            \tag{114}
$$
The powers in the varying scalar modulo cubes are all one in the orientation of the normalized cubic cover, since the original output exponents are $1,-2$. The scalar has no branch at infinity.

Let $S$ be a finite set of places of $k_*$ containing the places above three, the seed defects, all the old finite data, all bad and model-exceptional places, the ramified places of $C_*/k_*$, and the bad reduction, denominator, leading coefficient and discriminant primes of the root polynomials and their product. As in C25/height.md §6, sufficiently close to zero at $S$ the global length-three cocycle on the specialized twist has the old local classes, with the same possible bottom defects. At every place away from $S$ specializing to a marked branch, the positive local field splits the old finite data. In fact its Frobenius fixes a root, and over $K_*$ the action on the roots is free. The finite étale torsor has split branch fibre over $C_*$. After passing to the local scalar cubic cover it therefore has trivial class by Hensel, and the cyclic scalar calculation of §6 of that reference makes it an actual length-three Kummer. The remaining places away from $S$ have the good unramified comparison. This applies after further field extension as well, using the same finite models. In particular every specialization considered below has the exact global length-two comparison and actual elliptic pair. At places where the new scalar ramifies and the old action is split the mixed first Kummer is the scalar line $\langle\tau_{\rm new}\rangle$ times the whole mixed space, by the first torsion calculation.


### 3.3. Killing the finite list of possible corestrictions

Let $V$ consist of the positive scalar characters of $K_*$ unramified outside $S$ and satisfying the local conditions of $H_\cap$ at $S$ on the **seed** twist. This is finite-dimensional, by the ordinary finiteness of the $S$-unit and class-group Kummer calculation. It satisfies
$$
                           V\cap\mathcal A(C_*)=0
$$
by §3.1 and the retained split probes. Thus its elementary character field $K_V$ is linearly disjoint from $C_*$ over $K_*$. An intersection would be an elementary subextension and give a common nonzero character. Since the characters are positive, $K_V/k_*$ is Galois with trivial conjugation action on $V^*$; it is a direct product after choosing an involution lifting the negative automorphism.

Choose a basis of $V^*$. For each basis member choose a distinct large prime of $k_*$ outside $S$ with a prolongation to the compositum having Frobenius $s_0$ on $C_*$ and having square equal to that basis member on $K_V/K_*$. This is possible by disjointness, invertibility of two, and Chebotarev. These primes are inert in $K_*$, and at each prime every $g_i$ has a simple local root by the fixed representatives in (114). At the place of $K_*$ the Frobenius readings on $V$ give the specified basis member, since the residue degree is two. Call this finite set of primes $\mathcal P$.

### 3.4. A last interpolation with all new support inert

Choose a large prime $n$ greater than $[C_*:k_*]$, three and $1+\sum_i\deg g_i$. We use a monic degree-$n$ polynomial $P$ over $k_*$ with the following prescriptions.

* At every finite place of $S$ prescribe $P$ split into distinct linear factors with all roots sufficiently near zero.
* At each $p\in\mathcal P$ choose one simple local root of a $g_i$. Prescribe $P$ split into distinct linear factors with all roots at distance of order **one** from the chosen root. Each of these $n$ branches has new scalar ramification. The other marked factors are units there.
* At an additional prime outside these sets require Eisenstein, taking it away from all the root data so the local evaluations at the $\alpha_i$'s are units.

Here is the interpolation guaranteeing that **every** further prime of new scalar ramification is also inert. Denote the prescribed local polynomial by $P_v$ and prescribe on $L_i$ the simultaneous local approximations
$$
                            r_i\ \sim\ P_v(\alpha_i)/\alpha_i^n .
$$
All values are nonzero. Outside the finite set in these prescriptions we can arrange the ideal of each $r_i$ to be the product of **one or two** distinct primes of relative degree one over $k_*$, all inert in the quadratic $C_*/L_i$, and with distinct primes of $k_*$ below all these factors and all indices.

Indeed take a finite ray modulus on $L_i$ containing all the finite prescribed places to the required precisions and containing the conductor of $C_*/L_i$, including the relevant real places for signs. Use a preliminary weak approximation element $r_i^0$ and ask for the product of the new prime ideals to have the same ray class as the part of $(r_i^0)$ away from the modulus. A generator of the remaining principal quotient congruent to one in the modulus gives $r_i/r_i^0$, retaining all approximations, including at places of nonzero prescribed order. If the required class has negative quadratic image take one prime in that class. If it has positive image factor it into two classes of negative image, possible by surjectivity of the quadratic quotient. Take one prime in each. Chebotarev in the ray field supplies these primes of relative degree one: primes of larger relative residue degree have density zero among primes of $L_i$, and any previously used underlying primes can be avoided. By (114) each underlying prime of $k_*$ is inert in $K_*/k_*$, since the chosen prime of $L_i$ has residue degree one.

Set $P(\alpha_i)=\alpha_i^n r_i$. Polynomial Chinese remaindering gives the unique remainder $R$ of degree less than $D=\sum_i\deg g_i$ modulo $G=\prod_i g_i$. Away from the finite old set the remainder is integral by the unit discriminants and resultants, since the $r_i$ are integral there. Take $P=R+G H_1$ with $H_1$ monic of degree $n-D$ and approximate the prescribed finite local quotients, keeping integrality away from the allowed set. Choosing the initial accuracies sufficiently high gives all three prescriptions. Eisenstein gives a degree-$n$ field $k'=k_*(\theta)$ and $K'=K_*k'$ with the cyclotomic degree still two.

At a fresh selected prime the norm of the corresponding $g_i(\theta)$ has valuation one, by the resultant identity with $P(\alpha_i)$ and the prescribed ideals. All other $g_j(\theta)$ have unit norm there. The factors are integral locally since $P$ is monic integral and the $g_i$ are integral. Thus precisely one prime of $k'$ has nonzero valuation in this product, and its order and relative residue degree are both one. It is inert in $K'/k'$, since the quadratic extension downstairs is unramified inert. At the probes every branch is inert by its split local degree one. All other places away from $S$ give no new scalar ramification, by the same norm calculation and the cube convention. In particular no splitting assertion on the whole discriminant of $P$ is needed.

### 3.5. The scalar corestriction and the pairing

Let $x$ be **any** class of $H_\cap$ on this last twist over $K'$. In particular $x$ is positive. At a new scalar ramification place $w'$ away from $S$ the first mixed local condition on $xe$ puts the scalar in the line generated by $\tau_{\rm new}$ by §3.2. This line is negative. Indeed the change in scalar is the Kummer character of an element of $k'$, and the fixed old action splits locally. Since the place is inert the local sign involution acts on this very completion. Thus
$$
                      x_{w'}=0
                    \quad\text{at every such place}.               \tag{115}
$$
At the other good places away from $S$ the scalar is unramified.

Now $x_*=\operatorname{cor}_{K'/K_*}x$ is positive by naturality, and unramified away from $S$. Local corestriction sends unramified characters to unramified characters even with ramification in the field extension, by restriction on units under local reciprocity. At every place over $S$ it is the sum of the local characters on the split copies. The three old local conditions defining $H_\cap$ hold for this sum, since the twists are identified there by the near-seed cube identifications. Hence $x_*\in V$. At every probe of $\mathcal P$ all $n$ copies satisfy (115), so $x_*$ vanishes at the probe. The readings span $V^*$. We have proved
$$
                  \operatorname{cor}_{K'/K_*}x=0
                          \qquad(x\in H_\cap(K')).                 \tag{116}
$$
Here $H_\cap(K')$ refers to the moving twist. This argument includes classes arising only after the last extension, without restricting their ramification at primes over $S$.

To compute the row, for each $w$ of $K_*$ over $S$ choose $y_w\in H^1(K_{*,w},M)$ so that adding $\lambda^2 y_w$ corrects the old defective third lift to a local Kummer. Such corrections exist because the second quotient is Selmer. The notation $\lambda^2$ here denotes the bottom inclusion in length three. At every split copy $w'$ of $w$ use the same correction via the local identifications of §3.2. At all other places use zero. The global length-three cocycle after specialization has zero differential and the given length-two quotient. Thus the lifting formula for the pairing, as in [tower.md](tower.md) §3 applied to the extension by the bottom first kernel, gives, up to a single convention sign,
$$
 \begin{aligned}
 \langle [N_2'],[xe]\rangle_W
   &=\pm\sum_{w\mid S}\sum_{w'\mid w}
              {\rm inv}_{w'}\,\beta(y_w\cup x_{w'}e)\\
   &=\pm\sum_{w\mid S}{\rm inv}_w\,\beta(y_w\cup x_{*,w}e)=0 .
 \end{aligned}
$$
Here $\beta$ is the first mixed Weil pairing, and the second equality is local projection. The same bottom corrections suffice since only the cohomology class of the unrestricted lift matters at each place. The last equality uses (116). Applying (109) proves (111).

In particular $\eta$ has a second Selmer lift on the **original** fivefold by the primary radical identity. No field in this argument depends on a list of classes on the final twist. The finite list $V$ is taken over $K_*$, after the markings and exceptional places have been fixed, and before the last interpolation. The prescribed splitting of extensions in this proof is at finite places only.
