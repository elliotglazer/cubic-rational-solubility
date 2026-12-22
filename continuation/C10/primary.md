# C10. Full primary lift retaining the exchanged point and both odd indices

This argument combines C10/lower.md, C10/splitcurve.md and C26/hessian.md with the specialization of C26/pair.md. Keep the geometric and arithmetic hypotheses there. In particular the line field has group
$$
             G=H_3\rtimes S,\qquad S=C_2\times C_2
$$
with independent signs $(\chi,\sigma)$, and the line mark has the nonsingular skew upper of notes/h3-twosigns §1.

**Claim.** Over a number field of degree prime to three, disjoint from the original line data, one can simultaneously obtain the following on a single scalar.

1. The actual mark on the original fivefold has a global **length-two Selmer lift**.
2. Its adjoint projection onto the exchanged pair is Kummer of the explicit pair of points of C26/pair.md, nontorsion modulo first torsion readings.
3. The two index sums for the normalized mixed surface and the distinguished elliptic curve are odd.

Under the finiteness assumptions of C26/pair.md, the rank consequences are at least one on each of these last two factors and at least two on the exchanged pair. The lifting assertion does not use that finiteness. This is not a proof of a global Kummer mark on the original fivefold.

## 1. Input point, local data and notation

Use the initial point of C26/hessian.md, including its additional probe prime. Denote the field after the Hessian step by $k$ and the scalar by $T_0$. Choose a rational tangent parameter $z$ with that point at infinity. Modulo cubes its scalar is $T_0$ times a polynomial norm of degree nine after trivialization on the parameter line. The simple finite boundary roots $\theta_i$ are one orbit of size nine, indexed by the lines of $T=0$ on the auxiliary surface. Choose the origin away from them, and choose the local chart at the probe so they are integral units there.

We require the distinguished global length-two Selmer lift of lower.md §7 with its compatibility with local original lifts. The lower.md construction applies with the following changes to the initial point in hessian.md.

* Before the last interpolation there is a preliminary quadratic center step split at all old places. Construct the two auxiliary additive characters of marking.md and lower.md §5 over the field before this preliminary step, as detailed below. At every active pole use the all-zero scalar and equal-reading prescriptions of marking.md. Approximate the Eckardt center at these places, the numerator places away from three, and the cyclotomic completion at three, preserving all the inputs of lower.md. The numerator unramified constructions there also work over an unramified completion of degree twenty instead of eight. In each case the degree is even and prime to three, and the residue-size estimate is more than sufficient. The active-pole reciprocity equation is just multiplied by the common initial degree.
* At the two kinds of auxiliary completions above three in hessian.md both nearby outputs, including the special two-Hessian input and the two-square input, are near the same point $B$ or $A$. In the notation of lower.md §4 take the same limiting point for all the roots at each one completion. Near $B$ the scalar class is $[q]$; near $A$ it is zero. The numerator field of degree nine still kills $\alpha,\psi$ there, and the denominator cubic still kills $\psi$. The denominator $[q]$-test in lower.md §5 follows from the same ordinary opposite pairing with $(\alpha,-\alpha)$ regardless of which of these two scalars is used. Thus both Poitou equations for the lower correction still hold. At the cyclotomic completion use the numerator input of lower.md §3 or the denominator near-$B$ input. There is no need for an additional odd quadratic branch of matching.md since the new parity mechanism is the Hessian extension.
* One can reserve the two auxiliary scalar primes before the preliminary center step, provided the two characters are chosen over the initial field before that step. Choose the same limiting prescription for the characters at both members over each initial place before adjoining the center. Above either special place of hessian.md §2 the conjugate preliminary center is near the same $A$ or $B$ as the first center. For its ordinary outputs use the corresponding two-square prescription near the same opposite point, as in §3 there. At the other old primes use the same pair conditions on both preliminary factors. Hence the prescribed characters can be constructed **before** choosing the preliminary center, with their two extra degree-one prime places already known. Use the split preliminary prescription near $A$ at both those extra places, and the auxiliary pairs at every interpolation root there, as in C26/auxiliary.md. Prescribe zero for the characters at all the pre-reserved good places, including the probe prime. The designated negative ordering sign in lower.md §5 is obtained by changing only one interpolation root at one of the positive-cyclotomic auxiliary places. These changes do not affect the parities after the final Hessian extension. Any later good primes added for the center and interpolation require only unramified characters and unit outputs.
* At the probe prime choose a good split completion with the unit outputs of C26/hessian.md. The pair correction there is unnecessary since the fivefold and pair have good reduction and all twists there are unramified. At the selected final completion of the probe the line field is split and the three roots on one row have pairwise differences of valuation one, with all other pairwise differences units. The residue field can be taken arbitrarily large.

This supplies the lower result over the field of the auxiliary point before adjoining the square root of its Hessian. All cohomological consequences restrict to $k$, and the two odd indices over $k$ follow from C26/hessian.md. In particular the first marked class is Selmer.

Use the signed Tate lattice $T$ at the scalar $T_0$, with $M=T/\lambda T$. Suppress the tensor sign in the notation $M\chi$ for its dual. Write the residual quadratic space in the sign-equivariant coordinates
$$
      M=U^*\oplus\mathbf F_3\oplus U,\qquad U=\langle u,z_0\rangle ,
$$
where $u=\bar w_1$, $z_0=(\bar w_2-\bar w_3)/2$ and the middle has norm one after common scaling and compatible coordinate choices. Write $p=z_0^*$ for the upper dual to $z_0$, and use the form $2h(v)+t^2$ on $(h,t,v)$. The signs on $u,z_0$ and their duals are $\chi\sigma,\chi$, and the middle has sign $\sigma$. In these coordinates a positive element acts by
$$
     (h,t,v)\mapsto
        (h,t+h(a),v-ta-\tfrac12 h(a)a+Ch)
$$
with $a\in U$, $C:U^*\to U$ skew. Take a line cocycle $x=\eta$ vanishing on the sign complement $S$; its upper on the positive group is $Ja$ with $J$ nonsingular skew. Set
$$
                 W=u^\perp,\qquad P=M/\langle u\rangle .
$$
Thus the dual of $W\chi$ is $P$. The symbol $W$ in this proof denotes this four-dimensional subspace, not the mixed abelian surface.

## 2. Localizing the old error at split primes

There is a global length-two cocycle $X$ with first cocycle literally $x$, satisfying every old local Kummer condition with the possible exception of a finite set of arbitrarily large good primes split in the line field. At each such prime it suffices to change its bottom layer by a prescribed $W\chi$-valued cocycle to obtain a local Kummer. We may include the probe among the protected places where no error is allowed.

Here are the details. By lower.md §7 fix the global distinguished length-two lift with its matching local lifts of $x$. Take a global cochain on $T/\lambda^2 T$ having first cocycle $x$ and this prescribed distinguished projection, using the surjectivity of the adjoint on the first layer. Its differential divided by $\lambda$ is in $W\chi$, and is locally a coboundary there by the matching. We first check the global obstruction.

Every inflated class in $H^1(G,P)$ is a linear combination of the image of $x$ and the class of $\alpha z_0$. Indeed on the positive group the upper is a linear function $h(a)$, since it factors through the abelianization. The order-three norm on the quotient $P$ imposes
$$
                           h(a)(a)\,p(a)=0 .
$$
The quadratic form $h(a)(a)$ vanishes on the three projective directions where $p(a)\ne0$, so it vanishes identically. Thus the upper is a multiple of $Ja$. After subtraction, take a representative zero on the complement. The middle is then an equivariant additive homomorphism on the positive abelianization with character $\sigma$, which is impossible since its two signs are $\chi,\chi\sigma$. The last coordinate has sign $\chi$, giving the asserted lower class. Both classes lift from $H^1(G,M)$. The latter lower class comes, up to scale and addition of the discarded $u$-coordinate, from the sum of the two primitive pair projection products applied to $x$, an actual self-adjoint endomorphism on the signed lattice.

No nonzero class in $H^1(G,P)$ is trivial on every cyclic subgroup. At the center the mark has nonzero middle value and coboundaries have only lower value. For the second class take a nonidentity pure displacement $a\in\langle u\rangle$ with skew term zero. The $z_0$-coordinate of every coboundary is zero, whereas $\alpha(a)\ne0$. By Chebotarev this also proves that the everywhere-locally-trivial group in $H^1(k,P)$ vanishes: restriction to the line kernel must vanish first by testing Frobenius there. Poitou–Tate now gives the same vanishing for the dual degree-two group of $W\chi$. We may therefore choose a global cocycle $X_*$ with the required distinguished projection.

Enlarge the protected finite set to include its ramification and every bad place. For each place in it the difference of a matching local lift and $X_*$, divided by $\lambda$, is a cocycle on $W\chi$. The Poitou equations to globalize these differences with unramified conditions elsewhere are tested against classes on $P$ unramified outside the set. On the inflated tests the equations hold. Indeed lift the test to the indicated original Selmer class on $M$; the sum is the primary obstruction of $x$ against this test, with global primitive zero since $X_*$ is a cocycle. It vanishes by alternation for $x$ and by alternation and self-adjointness for the projection product. Off the protected set the unramified lifts supply zero local difference in this sum.

On the remaining tests allow ramification at finitely many fresh split-line primes. The evaluations of the tests on these primes, against arbitrary vectors of $W\chi$, span the dual of the test space modulo the inflated subspace. The common kernel consists exactly of classes whose restrictions to the line kernel vanish, by Chebotarev applied to the simultaneous finite data. At a split prime local ramification pairs perfectly with the unramified evaluations. Thus the missing equations can all be met by prescribing residues there. Poitou–Tate gives the desired global correction and hence $X$. At the new primes the distinguished projection is unchanged and the old mark is literally zero. The remaining local error is consequently in $W\chi$ and is determined modulo the unramified subspace by its inertia value.

## 3. The deformed family and its universal lift

Take $r\in S$ with signs $(+,-)$. In splitcurve.md §§2–3 and §6 replace the block-label field $L^S$ by
$$
                            F=L^{\langle r\rangle}.
$$
It has relative degree six over $K=k(\theta)$, where $\theta$ is one chosen original boundary point. We use the version of §6 of that note of degree 108, with blocks of size 18 in place of 36. The proof there applies verbatim with the following specifications. Let $b_0$ be a nonzero primitive element of $L/k$, and $P_0$ its monic degree-108 polynomial. The deformation is
$$
        f(t)=P_0(t)/(s t),\qquad P_0(t)-s\theta t=N_{F/K} C(t).
$$
At $s=0$ the assignment for the representative $b_0$ is one label in the six-element fibre over each original root. This is arbitrary and then extended equivariantly, as $b_0$ has trivial stabilizer. The norm factor derivative is again invertible by the same Chinese remainder theorem. Use the generic and approximation conditions of splitcurve.md §6 on $b_0$, together with those below. Move to a point of the deformed curve over $k'/k$ of large odd prime degree, preserving all the transitivity assertions and the repeated-pair local algebras in §4 there at all specified places. In particular $s$ is arbitrarily small locally at every completion over each specified place.

The $972$ new boundary points $\xi_i$ form a single orbit over $k'$. For a root $\xi$ in the chosen block,
$$
                 E=k'(\xi),\qquad E\cap Lk'=Fk' .
$$
Its stabilizer therefore acts on the line data through $\langle r\rangle$. The field $E$ contains the cyclotomic field. Each boundary label determines an affine center
$$
                 m_i=g_i*p=g_i p+x(g_i)
$$
where $g_i\in G$ takes the chosen label to that one. This is well defined because $r p=p$ and $x(r)=0$. In particular $x(g)=m_i-gm_i$ on the corresponding boundary field.

Write the new scalar as $T(t)$. Then
$$
               [T(t)/T_0]=[N_{E/k'}(1-t/\xi)]                 \tag{6}
$$
in the cube quotient. Indeed the simple zeros are the indicated orbit and all other valuations are divisible by three, with the constant fixed by evaluation at zero. Take the signed Kummer normalization under which the scalar action through length two is $1+\lambda b$, choosing one overall sign if necessary. Use the affine module
$$
   \mathcal D=\chi\otimes(\mathbf F_3\oplus M),\qquad
   g(a,m)=\chi(g)(a,gm+a x(g)).
$$
Corestrict the Kummer class of $1-t/\xi$ times $(1,p)$ from $E(t)$ to $k'(t)$, and call the resulting cocycle $(b,U_*)$. This is legitimate since the untwisted vector $(1,p)$ is fixed by the boundary stabilizer. By (6) the scalar part is the required twist. On the new family a length-two cocycle lifting $x$ is
$$
                   \mathcal X=X+\lambda(bx-U_*).               \tag{7}
$$
Here $bx$ denotes the pointwise product of first cochains. Direct expansion gives $d(bx-U_*)=-b\cup x$, exactly cancelling the change of differential. The corestriction uses the normalized root one at $t=0$, so the specialization at zero agrees with $X$. Equivalently one can use the transport by the old scalar coboundary as in notes/h3-twosigns §5. Changes of scalar representatives have no effect on the local Kummer assertions under this transport.

## 4. Correcting the old errors

Order the original nine roots at the probe so the three colliding ones form a row $I$. For each original root select the block containing the root near $b_0$ at the initial degenerate input. If $g_i$ represents its label, write $a_i$ for its positive displacement and $\epsilon_i=\chi(g_i)$. For fixed original root either choice of $\epsilon_i$ is possible among the six labels. We choose one exceptional sign in the row and all eight other signs equal. Thus
$$
                 \sum_{i\in I}\epsilon_i\ne0,\qquad
                 \sum_{i=1}^9\epsilon_i\ne0
$$
in $\mathbf F_3$. These are choices of the nine initial labelled blocks, not choices of the final Galois actions. On a conjugate cluster over $g b_0$ the parallel choices follow equivariantly.

The nine displacements run through the plane $U$ once. The upper of $m_i$ is $Ja_i+\epsilon_i p$. Hence their sum $S_*$ lies in $W$ with nonzero upper on $p$. The sums for all 108 clusters at the degenerate input are exactly $g S_*$, since $9x(g)=0$. They span $W$: subtracting a positive translate with nonzero evaluation on the upper gives a middle vector modulo the lower, and then translating this difference fills the lower plane. In this assertion the entire span is stable under the group.

At a split-line prime chosen for an old error, specialize at $t=1$. For sufficiently small $s$ all roots are split at that completion. The Kummer values of the nine roots close to a given $g b_0$ agree with the one value of $1-1/(g b_0)$. The scalar change is thus zero, since each occurs nine times. The old mark is literally zero there. The change in (7), divided by $\lambda$, is exactly
$$
                  -\sum_{g\in G} [1-1/(g b_0)]\,gS_*
$$
with the fixed signed Kummer convention. Choose the conjugate coordinates of $b_0$ by weak approximation at all these split primes to give the required residues from §2. The spanning assertion proves that this can be done. The good unramified local condition then holds. It persists at all the local extensions over the place and for parameters sufficiently near one. At the other old places take $t=0$ or sufficiently close, except for the separate probe input of §6 below.

## 5. The regularized boundary classes

At the chosen root $\xi$, restrict the family over $E$ and choose a lift $\tilde p$ of $p$ to length two. Write $R_b$ for the twisted lattice action and $R_0$ for the base action. The first cocycle is the coboundary of $-p$. The divided cocycle
$$
   \mathcal H_\xi=
     \frac{\mathcal X+(R_b-1)\tilde p}{\lambda}
     =\frac{X+(R_0-1)\tilde p}{\lambda}+b p-U_*                 \tag{8}
$$
takes values in $M\chi$. It is unramified at $\xi$, since the coefficient of the local Kummer of $1-t/\xi$ cancels. Its value there defines a class $H_\xi\in H^1(E,M\chi)$. All formulas at the other roots are the conjugates, using $m_i$ in place of $p$. More explicitly (8) on the boundary field subtracts the affine coboundary of the chosen center before division. Under a change of this center lift with the same first vector only a bottom-layer coboundary changes. Under conjugation the center is transported by the affine action and the divided class by the linear action on $M\chi$.

To check the last point directly, for a group element $g$ transporting the root use the center lift $\mathcal X(g)+R_b(g)\tilde p$. Its first value is $g*p$; the cocycle law for $\mathcal X$ transports the numerator of (8) by $R_b(g)$. After division this is the prescribed linear action. Any change of the lift with the same first vector has the harmless effect just described.

At $E$, $\chi$ is trivial and the invariant space of $M\chi$ for the remaining involution $r$ is the hyperbolic plane with basis $p,z_0$. Put
$$
                         h=\langle p,H_\xi\rangle
                                 \in H^1(E,\mathbf F_3).
$$
This is an ordinary additive character measuring the **lower** invariant coordinate. At a split place where the boundary splits completely, the corresponding characters on the roots are measured by the vectors
$$
                      q_i=\chi(g_i)g_i p .
$$
The cyclotomic factor is essential because the numerator of (8) has been divided by $\lambda$. Namely the pairing is invariant on the residual space and the divided coefficient has one extra factor $\chi(g_i)$. This gives the displayed formula even for embeddings that change the cyclotomic sign.

## 6. Changing the lower character at one good place

This is the extra role of the probe. Work at the distinguished old completion of $k$ and, after moving, at its single copy from splitcurve.md (2). The line field splits. All classes of the old good twist and of $X$ are unramified here, and $x$ is literally zero. We may prescribe the 108 conjugate values of $b_0$ to be units pairwise distinct on reduction, since the probe residue field was taken large. Thus the roots of $P_0$ are mutually separated there and every derivative at them is a unit.

Take $s$ sufficiently small with positive valuation $l$ divisible by three at this copy. This is an open local choice in the smooth deformation curve since $s$ is an étale parameter at the degenerate point. In the moving lemma one may first choose the local degree-one point exactly at the degeneration and then perturb the local divisor slightly to make this point have the indicated nonzero parameter. The evaluation of the complete linear system at the simple point is onto, so this perturbation is available while preserving the disjoint duplicated factors. At the other copies of that place use the base input zero.

At each root $b_j$ of $P_0$ the nine roots of the new boundary near it are given by the inverse of the local analytic map $P_0(t)/t$, evaluated at $s\theta_i$. This map has unit derivative there. Consequently the differences within each cluster have value $l$ except for pairs inside the distinguished row $I$ where the value is $l+1$. The differences between separate clusters are units. At the cluster of $b_0$, choose a local input $t$ close to $b_0$ with $P_0(t)/t=s z$, where the unit $z$ avoids every $\theta_i$ on reduction. Thus $t-\xi_i$ has valuation $l$ on this entire cluster and zero on the others. All factors used in (7) are unramified Kummer classes by divisibility of $l$ by three. Therefore the specialized lift is locally Kummer, since the twists are good and the resulting classes unramified. The only local change below is a unit change in $z$.

We compute the local ramification of the characters of §5. At a split place, after restricting to the root labelled by $i$, formula (8) has extra terms exactly
$$
             \sum_{j\ne i}[1-\xi_i/\xi_j]\,(m_i-m_j),            \tag{9}
$$
with the fixed signed Kummer convention. The constant term is unramified by good reduction and the choice at §2. Thus within the selected cluster the character is unramified except on the distinguished triple. For $i\in I$ the inertia vector in (9) is, up to one common unit,
$$
        \sum_{j\in I}(m_i-m_j)=-S_I,\qquad
                        S_I=\sum_{j\in I}m_j .
$$
There is the same description on the other clusters, whose input ratios below are cubes.

Write $Q_I=\sum_{i\in I}q_i$. The three displacements $a_i$ in this row form an affine line in the displacement plane, and $p(a_i)$ runs once through $\mathbf F_3$. Indeed fixing one ordered label fixes $\alpha+\psi$ or $\alpha-\psi$; the $z_0$-displacement is a nonzero multiple of $\psi$, independent of either. The displacements sum to zero. In the flag coordinates of §1 we get
$$
   Q_I=\sum_{i\in I}
       (p,p(a_i),-\tfrac12p(a_i)a_i+C_i p)\in U ,
   \qquad p(Q_I)=-\tfrac12\sum_{i\in I}p(a_i)^2\ne0 .
$$
Here $C_i$ is the positive skew coordinate; skewness gives $p(C_i p)=0$. The cyclotomic factor in $q_i$ has cancelled the sign on $p$. The upper of $S_I$ is $(\sum_{i\in I}\epsilon_i)p$. Hence
$$
                           \langle Q_I,S_I\rangle\ne0.            \tag{10}
$$

Use an interpolation polynomial with local roots as in §7. Change just one root in this completion between two such inputs $t,t'$ arising from $z,z'$. The ratio of the local interpolation values at $\xi_i$ is $(\xi_i-t')/(\xi_i-t)$. It is a principal unit at every other cluster. On the chosen cluster it is a unit reducing to $(\theta_i-z')/(\theta_i-z)$, by the local inverse with common derivative. All three ratios on $I$ therefore have the same reduction. The change of the Artin value of the character $h$ on the ray requirement for the designated prime is, up to a common nonzero factor, (10) times the cubic residue reading of
$$
                           (\theta_I-z')/(\theta_I-z)
$$
where $\theta_I$ is the common residue of that triple. This follows from local reciprocity for a tamely ramified additive character on units by (9); the unramified characters contribute zero. Every cubic residue reading can be prescribed while avoiding the finitely many forbidden residues of $z'$ by taking the probe prime large. This change does not affect the quadratic signs because the line extension there is split. It does not affect the old indices or the local Kummer checks. The calculation uses just one distinguished copy of the local field and one interpolation root.

## 7. One-prime specialization

We now use the argument of C26/pair.md §4 with the boundary polynomial
$$
                         G(t)=\prod_i(t-\xi_i)
$$
of degree 972 and the root field $E$. It is irreducible and monic. Enlarge the finitely many protected places so that outside them the roots are integral units and mutually separated on reduction over a splitting extension; the base twist, all constant representations and cochains are unramified there; and the boundary fields, the character $h$ and both signs have good unramified data. This enlargement is made **after** the deformation. At any newly included place the base input zero gives the required local Kummer conditions, by §2 and restriction. Use nearby inputs to get the same open conditions. At a good place away from this set where all the evaluated linear factors are units, all relevant cocycles are unramified. This is seen after an unramified splitting extension, where the individual terms are Kummer classes of units. Near infinity one can equivalently use $1/t$ as parameter. The scalar has trivial inertia there by the degree, and the entire affine residue sum is zero:
$$
                \sum_i (1,m_i)=0.
$$
Indeed for each original root the six labelled blocks have size eighteen. Thus in the chart at infinity each linear factor may be divided by $t$ when computing the geometric ramification. These observations also handle nonintegral specialized parameters.

Take a prime degree $n>972$ sufficiently large for disjointness as in pair.md. Prescribe local monic degree-$n$ interpolation polynomials with all roots distinct and near the required inputs at the protected places. Impose one extra Eisenstein prescription at a good prime, away from every excluded place and unramified in the fixed fields. There the parameter reduces to zero, the boundary polynomial is a unit, and all data are unramified. Disjointness follows from total ramification and the degree choice.

We require the Frobenius at the unique designated prime of $E$ to be $r$ on $EL/E$ and to have $h$-reading zero. Both are abelian conditions. The two adjustments to the ray requirement are independent. First select a further large good prime of $k'$ with a simple rational root of $G$ on reduction and line Frobenius $r$. Such primes exist by Chebotarev since $\operatorname{Gal}(EL/E)=\langle r\rangle$, taking a lift fixing the root. At one interpolation root there change an ordinary unit-output input to one differing from the lifted boundary root by a uniformizer cubed times a unit. The change in valuation on that root is three and on all others is zero. This toggles the required quadratic character while leaving the unramified order-three value of $h$ unchanged. The scalar and all Kummer classes of the linear factors remain unramified, so the local lift is still Kummer. This is the single-sign version of C26/reparam-sign.md. Then use §6 to set the $h$-reading to zero without changing the required quadratic character. All choices can be made by comparing the finitely many ray requirements before choosing the final prime.

For clarity let $F_v(t)$ be the resulting local polynomials and $J$ the ideal of $E$ recording all their evaluations $F_v(\xi)$ over these protected places. Approximate these evaluations by $a_0\in E^\times$, with deep enough precision including the conductor of the two abelian extensions. The target ray class is $(a_0)J^{-1}$, and its images on the two extensions are exactly the values adjusted above by local reciprocity. Choose by ray-class Chebotarev a prime $\mathfrak P$ of absolute degree one in this class, outside every protected place. Take $a\in E^\times$ close to the local evaluations with $(a)=J\mathfrak P$. Use the power basis for $\xi$ to interpolate a degree-$n$ polynomial $F$ with $F(\xi)=a$, as in pair.md. In detail, take the representative of $a$ of degree below 972 and add a polynomial multiple of $G$, approximating the local quotients with coefficients integral outside the protected places and with monic leading term. This is possible by approximation in the ring of integers with the protected primes inverted; include the discriminant primes of the power basis in the protected set. The prescribed Eisenstein condition ensures irreducibility. Write $t_*$ for a root, $k''=k'(t_*)$.

Outside the protected places the norm-resultant formula shows that exactly one place of $k''$ has a nonunit boundary value. Its residue degree over the underlying prime is one and its valuation is one. Indeed $F,G$ are monic and integral there and the resultant has valuation one at that base prime and zero elsewhere, so there is precisely one such summand. The Hensel root of $G$ at this place corresponds to $\mathfrak P$ by the interpolation. Thus the scalar is ramified there with valuation one modulo three. All other places already satisfy the local Kummer conditions of (7).

## 8. The last local condition

At this one place, subtract the boundary-center coboundary as in (8). The regularized class is unramified and its Frobenius value equals that of $H_\xi$ at $\mathfrak P$, transporting the label if necessary. Indeed the self term cancels identically, and every other linear factor differs from its boundary value by a principal unit; this can be checked over the unramified splitting extension, or by continuity of the finite étale specialization of (8) on the integral neighborhood of this simple root. The latter gives equality on Frobenius coinvariants as well. By choice of Frobenius these coinvariants identify with the $r$-fixed plane $\langle p,z_0\rangle$ on $M\chi$, and $h(\mathfrak P)=0$ kills the lower coordinate.

There is a global rational first-kernel torsion point with residual vector $z_0$ on the source for the length-two Kummer: its first-kernel coefficient module is $M\chi$. Pair its global length-two Kummer by the Weil pairing with (7) specialized at $t_*$. At every other place both cohomology classes are Kummer, so their local invariant is zero. At the remaining place the first class after the coboundary is $\lambda$ times the unramified reading just computed. The first reduction of the torsion Kummer on inertia is a nonzero multiple of $z_0$, by scalar inertia of valuation one. Reciprocity thus gives zero for the pairing of the remaining Frobenius coordinate with $z_0$. It kills the upper coordinate as well. The local class of (7) at this place is therefore zero. This finishes the length-two Selmer proof.

All protected local factors retain their index parities. The moving extension at those places has one ordinary copy and two identical extra collections, and interpolation repeats the prescribed classes an odd number of times. The special choices at the probe and at the quadratic adjustment are unramified at good places. At the designated prime $\chi=+$, so the local indices away from three vanish. The other untouched primes have good reduction. The field stays totally imaginary, with the number of complex places still even. Thus both old odd index sums persist. The tangent parametrization still gives the actual points on the exchanged pair. Their first readings remain nontorsion modulo the torsion line by the new scalar valuation and the independence of the old labels, as in C26/pair.md §5. All field degrees used are prime to three. This proves the three simultaneous assertions, subject to the input hypotheses stated above.

## 9. Additional freedom for a subsequent stage

One can retain all the conclusions with arbitrarily many independently labelled primitive orbits in §3. Use splitcurve.md §7. Then the map has degree $108h$ and the single boundary orbit size is $972h$ for some positive integer $h$. The correction in §4 only needs one representative with the prescribed sign pattern and its translates. At those primes prescribe the classes of $1-1/b$ to vanish for every conjugate in the added orbits. At the probe in §6 choose the local input near the original distinguished representative with all the conjugate roots from all the orbits separated on reduction. No other cluster contributes to the variation. At a new split probe with all old roots separated one may choose any desired valuation of $s$ and the initial input zero so the specialization stays unramified. These new probes can be chosen outside the support of $X$ after fixing the number of desired clusters. The interpolation degree is increased correspondingly. If precise distances are desired also after the last interpolation one may use split interpolation roots near zero there. Thus one may require at a new split completion a list of clusters realizing every label pattern on the nine initial boundary roots, or merely a chosen set of single-coordinate changes of one reference pattern.

## 10. A distinguished component of the regularized class

There is also a constraint on any attempt to split the regularized classes of this particular family. Let $y_-$ be the negative-ordering additive character in lower.md §5. Over the full line field and the new boundary field the upper reading on $u=\bar w_1$ of (8) agrees up to a nonzero scalar with the restriction of $y_-$. In particular that field need not retain every additive extension on further splitting the boundary classes.

Here are details. Restrict the whole family to the line field. Let $Z_2(t),Z_3(t)$ denote the actual ordered pair point Kummers through length two, with the signs of the marked readings. Their first cocycles and that of $\mathcal X$ vanish literally on the line kernel. Thus
$$
       \big(p_1\mathcal X(t)+Z_2(t)+Z_3(t)\big)/\lambda          \tag{11}
$$
is an additive class there, using the three coordinate bases to identify their bottom layers. The two pair Kummers over the original parameter line are unramified away from the nine boundary points: away from them the elliptic twists are smooth and the point extends by properness. At a boundary point the two affine inertia centers of these pair Kummers are uniquely determined by the first readings. Indeed their transformation law is the affine one with upper labels $(\psi+\alpha,\psi-\alpha)$, by the cocycle law and the scalar inertia digit. The stabilizer of the reference original root contains the sign complement fixing that reference label. There is no invariant vector on the pair for this complement, so its affine fixed vector is unique. Choose the reference displacement zero, with affine fixed pair vector zero. Hence the pair centers on every original boundary point are precisely its two upper mark readings. Pullback leaves those centers unchanged. The extra $p$ in the affine center of §3 has zero $u$-reading. The sum of the three upper mark readings vanishes. Consequently (11) is unramified also at every new boundary root and so is constant, by the absence of geometric unramified additive characters on the projective line.

At the input zero, the distinguished coordinate was taken from lower.md §7 and the other two are the original uncorrected point Kummers. The relation $w_1+w_2+w_3=\lambda q_C$, applied to that construction, gives zero for the corresponding sum with the corrected pair on the line kernel, since the first literal mark vanishes there. Hence (11) is the sum of the two coordinates of the correction $y$, namely $2y_-$ in the stated basis. Changes of the length-two global lifts with the same first representative give only a bottom coboundary in this comparison.

At a boundary point the regularized classes of both actual elliptic points vanish on the line kernel. In fact in the completed function field after scaling to the constant curve by the cube root of the scalar, the points approach the origin since $X_i,Y_i$ are units at a general boundary intersection off the other lines. The formal group is uniquely three-divisible in this residue characteristic zero local calculation. The division descends by uniqueness, so the full point Kummer class vanishes. The regularized class is obtained by inflation-restriction on the scalar inertia invariants as in C26/higher.md §2. Its formation is additive in these coordinate comparisons after restricting to the line kernel: the sum of the center corrections cancels in (11), and any difference in a higher choice of center lift contributes only a coboundary. This proves the asserted regularized reading.

The auxiliary ramification of $y_-$ at its negative-cyclotomic, negative-ordering prime shows that its restriction to the original line field is nonzero. It stays nonzero after the prime-to-three ground extensions. With the full within-block monodromy of splitcurve.md §7, adjoining the new boundary root to that enlarged line field does not kill this character, since its degree-$18h$ extension has no cubic subfield. Accordingly a demand for no new additive subextension when killing the regularized class requires a further step, such as a change of the angular terms on additional boundary orbits.
