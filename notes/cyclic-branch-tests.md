# Rotations, branch tests, and the local skew witness for a cyclic surface

Working argument, 21 December 2026. This note supplies residual geometry and local tests for the reflected construction. It does not assume a lift of the skew form to an integral endomorphism and does not prove the mixed-derivative statement in the whole-Prym calculation.

## 1. The modules

Retain [cyclic-hesse.md](cyclic-hesse.md), [cyclic-reflected.md](cyclic-reflected.md), [cyclic-nonsplit.md](cyclic-nonsplit.md). Take full independent rotations and the cyclic permutation on the positive-cyclotomic subgroup. Write
$$
 V_0=\{v\in\mathbf F_3^3:v_0+v_1+v_2=0\},\qquad
 F=V_0\oplus\mathbf F_3 u.
$$
Here $F=N[\lambda]$ is the translation space of the 27 labels, and $u$ names the bottom coordinate. Write $d=(d_i)$ for a **trace-coordinate** exponent vector. On $F$ the corresponding rotation has action
$$
                    (v,u)\longmapsto(v,u+d\cdot v)
$$
after fixing the common sign of $u$. These $d$ are independent since the matrix $d_i^{\rm axis}+d_{i+1}^{\rm axis}-d_{i+2}^{\rm axis}$ is invertible. The common scalar rotation acts trivially here. The permutation $p$ cyclically permutes the three coordinates and fixes $u$. The negative cyclotomic lift has either trivial permutation with common sign $a=1$, or permutation a transposition with $a=-1$. It acts on $V_0$ by the permutation times $a$ and on $u$ by $-a$, up to the independent binary sign $\epsilon$ acting on the entire $F$ by a scalar. The splitting used here can be chosen invariant under that permutation action: represent $V_0$ by vectors of ordinary integral coordinates lifted modulo $\lambda^2$, where rational multiples of three vanish.

The possible invariant symmetric forms on $F$ with values in the trivial character or $\chi$ are just the multiples of the untwisted top square. The possible skew forms are the multiples of the wedge on $V_0$, of character $a$. To see this, invariance under every shear forces the bottom to be in the radical of each form. Indeed in a bilinear form $b$ the coefficients of $b(u,u)$ and $b(u,v)$ are forced to vanish by fixing $v$ and moving another vector independently; the same holds on the other side. On the plane $p$ acts by a nontrivial transvection. Its invariant symmetric forms are exactly the top square, and its invariant alternating forms all multiples of the area. The transposition sign gives the displayed character of the latter. In particular the symmetric form is induced up to a unit by $\alpha:N\to N^\vee$, the product form on the plane. The skew form is denoted $S:F\to F^*a$ and its bottom radical is precisely the last line.

## 2. All quadratic inflations are detected on labels fixed by pure rotations

Let $H$ be the line group just described without the independent binary sign, and let $e$ be either zero or one. For a class
$$
          f\in H^1(H,\operatorname{Sym}^2F^*\otimes\chi^e),
$$
represented by homogeneous quadratic functions on labels, the quantities
$$
                  f(r_d)(z),\qquad r_d z=z
$$
depend only on the cohomology class. Their joint kernel is zero.

Indeed vanishing first gives zero on the scalar-rotation kernel since it fixes all labels. We can thus work on the quotient by this kernel, with the rotations now parametrized by every linear form $l$ on the plane. The quadratic $f(l)$ vanishes on the hyperplane $l(v)=0$, hence is of the form
$$
                f(l)=l(v)\{A_l(v)+b_l u\}.
$$
Homogeneous quadratics over $\mathbf F_3$ can be recovered from values by polarization, so the divisibility assertion is literal. The commutation relation on two nonzero shears gives $b_l=b_{l'}$, comparing the multiple of $l l'$. Subtracting a coboundary from $u^2$ kills this common coefficient. The map $l\mapsto l A_l$ is now additive. For independent $x,y$ its values at $x+y,x-y$ imply that $A_x-A_y$ is divisible by both $x+y$ and $x-y$. As it is linear, it is zero. Thus subtracting the coboundary of a multiple of $u A_x$ kills the restriction to the rotation group.

What remains is inflated from the quotient acting on the rotation invariants, namely $\operatorname{Sym}^2 V_0^*\otimes\chi^e$. Its first cohomology vanishes. Restrict first to the cyclic group of order three, which has prime-to-three index. On the symmetric square of the transvection it acts by a single Jordan block of length three, a free module. This proves the assertion without a computation of individual representatives.

For the branch groups in [prym-small-W.md](prym-small-W.md), take $L=\mathbf F_3[\Omega]$, $U=L^0/\mathbf 1$, and $V=U/F^*$, identifying $F^*$ with linear label functions. The underlying affine set now has order 27. Its dimension three is sufficient for the proof there: quadratic functions have degree and first moment zero with the chosen block size divisible by three. At a split cyclotomic prime with binary sign minus, the element $-r_d$ has no fixed direction in $F$. Above $\pm z$ use a two-cycle and subtract twice a fixed letter over zero. This is an invariant zero-moment vector pairing against the quadratic by $2 f(r_d)(z)$. The single-origin letter also annihilates the ordinary degree displacement at this Frobenius. Thus all these quadratic inflations have the same type of detection as in prym-small-W, in either grade, without requiring the whole group to preserve a perfect form on $F$.

## 3. A protected local witness at the split rotation

Use the nonsplit Hesse case $a=\chi$. Take a prime of type $Q$ in cyclic-nonsplit, split on $\chi$ and $\epsilon$, with pure trace-coordinate rotation
$$
         d=(0,1,2),\qquad w=((1,1,1),0)\in F.
$$
Any rotation with these three distinct slopes and sign-normalized choice will do. Require the translation part of $\theta$ literally zero. Such primes occur already in the initial $Q$ stage and can be taken as large as needed once the ample system is fixed. They have no Euler or parity cost for the branching argument. They are away from three, with the untwisted incidence and all covers having good reduction, and ramify in the chosen cubic twist. The eventual twist has valuation prime to three there. Preserve the local twist at this place.

In the subsequent slice specialization choose Frobenius $g$ on labels given by $r_d$, acting on letters by the same label permutation and preserving each index within a block. Take an origin letter $R$ giving the marked displacement and its translates $R_+$ and $R_-$ by $w,-w$. These three are fixed since $d\cdot(1,1,1)=0$. Impose $\tau(g)=0$ and take the symplectic Frobenius on $T$ to have no eigenvalue one, for instance $-1$. This is allowed over the split prime, with the marked degree-one condition by the relative shear group in cyclic-reflected §6. Equivalently, for this calculation it suffices to arrange zero connecting map on the following invariant branch vector:
$$
               m=R_++R_- -2R \in U^g,\qquad s m=0.
$$
Here $s$ is the first moment. With no fixed $T$ the connecting condition is automatic, and the choice of $\tau(g)$ can also be normalized by the $T$-lift of $R$. The fixed-letter conditions on all fixed labels in [image.md](image.md) §5 can be imposed simultaneously.

There is a lift $\widetilde m\in W^g$ for $W=P[\lambda]$, so $r\widetilde m=0$ and $\widetilde m$ lies on $K=\ker r$ even if taking its identity component (the component group is prime to three). The cubic twist acts trivially on this residual module. In particular $\widetilde m$ gives a rational local point of $K[\lambda]$ on the twisted variety. Its Kummer for $\lambda$ has tame residue a nonzero common scalar times $\widetilde m$. In fact inertia acts trivially on the untwisted Tate module, while a tame generator on the twisted module multiplies by $\zeta^{\pm1}$. Dividing the point by $\lambda$ and taking the generator difference proves the assertion because $(\zeta^{\pm1}-1)/\lambda$ is a unit. Both grades identify at this place.

Consequently a class in $H^1(k_Q,W')$ mapping from $H^1(k_Q,U)$ and annihilating the homogeneous local Kummers of $K$ must have its projection in $H^1(k_Q,V)$ pair trivially with this Kummer. Indeed the induced pairing on $U\times U$ is a common unit times the dot product, and the Kummer of $\widetilde m$ maps to a class in the annihilator of $F^*$, because the point can be divided within $K$. If the projected dual class is unramified with Frobenius represented by a block function $b$, the condition reads
$$
                     b(w)+b(-w)-2b(0)=0 .                             \tag{1}
$$
This expression ignores affine changes. It is unchanged by a Frobenius coboundary since the chosen letters are fixed. For a homogeneous quadratic $f(r_d)$ it reads $2 f(r_d)(w)=0$.

The same test applies to the extra relative dual extension
$$
             \mathcal M'=(W'\oplus N^\vee[\lambda^2])/F^* ,
$$
with the common residual submodule identified by $J$ and signs suppressed at this split place. The upper skew cocycle $S\theta$ vanishes here. Locally we may therefore use a representative in the residual $W'$ layer. More generally, with upper representative zero locally as a cocycle, a global correction by an upper invariant changes the residual layer only by a cocycle in $J F^*$, since its lift may be taken inside $N^\vee[\lambda^2]$. Such changes annihilate the entire Kummer from $K$ and do not affect (1). If the residual tester has zero $T$ projection, it can indeed be taken in $U$ by exactness. If the projection is zero only in cohomology, first remove the corresponding coboundary on $W'$. The assumption $T^g=0$ ensures no ambiguity on $H^1(U)$ in doing so. An allowed dual tester for this extra step must annihilate the homogeneous prior Kummers from $K$ since such points divide in $K$ and contribute identically zero to the additional projected equation. This is why the argument does not require relaxing the old projected targets.

## 4. The specific commutator term and its sign

Here is the finite part of the near-leading calculation, independent of the synthetic induction. Work with positive signs and use the dual module as the ordinary contragredient over the common coefficient ring of length two. Equivalently, in a Hermitian CM convention the dual uniformizer coordinate has its sign reversed. Take the geometric translation $z$ by $w$ preserving letter indices, and a lift of the Frobenius $g$ from §3. They commute on the branch permutation representation. Normalize so that $z$ acts trivially on the CM lattice through length two. This prescription is compatible with the affine action in the full-translation setup, since the additional order-three scalar character has positive sign under the independent binary involution and all translations have negative sign.

Put $h=[g,z]$. For a lift $\widehat\theta$ of the primary cocycle through length two, acting on these elements, the residual value at $h$ is zero. Its stationary coefficient is
$$
          X_1(h)=(g-1)\widetilde w/\lambda\pmod{\lambda}
$$
modulo the image of $g-1$ on $F$. Here $\widetilde w$ is any integral lift of $w$. Indeed the two actions commute, so the cocycle on the commutator is $(g-1)\widehat\theta(z)+(1-z)\widehat\theta(g)$. Only the first term survives. Its image on the augmentation plane is
$$
                       c_0 d+c_1(1,1,1),\qquad c_0\ne0.
$$
In fact the action on the trace coordinates has factors $\zeta^{d_i}$, up to a common scalar and orientation, and $(\zeta-1)/\lambda$ is a unit. Rational lifts of the three entries one with sum zero modulo $\lambda$ may be used. An arbitrary change of lift modifies the stationary term by a shear difference, which has only bottom coordinate. Pairing against $Sw$ gives a nonzero value $A_0=\langle X_1(h),Sw\rangle$ because $d$ and $(1,1,1)$ are independent in the plane.

Suppose now the corresponding upper dual lift of $S\theta$ in $\mathcal M'$ has zero residual projection to $T$. Use a residual $U$-valued correction $\xi$ to a chosen pointwise lift in $N^\vee[\lambda^2]$. Its class modulo $J F^*$ is a cocycle in $V$; assume it is a quadratic inflation, possibly plus an ordinary marked displacement. On the commutator the two additional residual terms are
$$
                    (g-1)\xi(z)+(1-z)\xi(g) .
$$
The first pairs to zero against the displacement $\eta(z)=zR-R$ since the two letters are fixed by $g$. The second pairs to zero by §3: the pairing is, up to sign,
$$
                    \xi(g)(R_+)+\xi(g)(R_-)-2\xi(g)(R).
$$
Indeed the incidence assignment identifies the residual inclusion from $N^\vee$ with the linear functions, and the Frobenius lift here is taken at the actual prescribed $Q$. Any graded global coboundary or a local residual linear function is immaterial. The ordinary marked displacement is zero there as well. The remaining contribution, the first-order term of $(g-1)\widetilde{Sw}$ paired with $w$, is $-A_0$ in the contragredient convention. This follows directly by expanding
$$
          \langle g\widetilde w,g\widetilde{Sw}\rangle
                           =\langle\widetilde w,\widetilde{Sw}\rangle
                           \pmod{\lambda^2}
$$
since $w$ and $Sw$ are both fixed modulo $\lambda$. Thus the two terms in the antisymmetric comparison with $z$ differ by $2A_0\ne0$. In the Hermitian convention the second raw coefficient has opposite sign and the cup has a conjugation, giving the same nonzero difference.

This checks the local and finite cancellation issue only. Using it inside a global near-leading movement additionally requires control of the lower systems, crossed cochains and primitive terms. In particular the calculation does not assert that an arbitrary $X_1$ is itself an unramified lift at the comparison prime. The only local admissibility used above is that of the dual correction in §3.

## 5. Untwisted skew in the oriented case

There is also a residual skew inflation when $a=1$ and the top branch step $n$ is odd. It is $J S\theta$ in $U$ in the untwisted grade. The single-translation movement of whole-jet §7 uses one element of the branch kernel and so vanishes on this affine test. The following modification uses two translations. It is under the same finite-data, primitive comparison, sign, and triangularization hypotheses as whole-jet §§2–7 and whole-jet-audit §§2–5. No first-order defect calculation is required in this case.

Take $g,h$ acting as translations on the labels by $v,w\in F$, preserving letter indices, with
$$
                      (Sw)(v)\ne0 .
$$
Take positive line, cyclotomic and binary signs and trivial action on $T$. Choose commuting actions on the full marked residual module. Indeed, fix a vector-space splitting of the marked module over the letter module extending the equivariant fixed lift on the affine functions. The actions using that splitting and acting as identity on $T$ commute. They are realized by the full shear group since their difference from any prescribed lift is zero on those affine functions. Consequently $\tau([g,h])=0$, their linear actions on $W,W'$ commute, and their actions on $F,F^*$ are trivial. This is a prescription on the finite marked group, not an assertion that the Galois elements commute in larger extensions. Remove earlier scalar characters by multiplying by their private inertias; that leaves these prescriptions unchanged.

At $n=1$ use $[g,h]$. The commutator leaves the marked action and the linear actions unchanged and has zero projection on $T$ for every dual class by the trivial actions there. Its possible change of a dual $U$ value maps to zero in the coinvariants of $W'$ at the neutral connecting isomorphism. With literal marked vanishing on the final Frobenius, the local primitive correction is therefore zero as in whole-jet §7. On the projected test the primitive increment is the usual nonzero antisymmetrization $-(Sw)(v)+(Sv)(w)$.

Suppose $n\ge3$ odd and write $m=n-1$. For a designated tuple of the preceding private inertias $\delta_1,\ldots,\delta_m$ write
$$
 \ell(a)=[\delta_1,[\ldots,[\delta_m,a]\ldots]],\qquad
              C=[\ell(g),h]\,[\ell(h),g]^{-1}\,\ell([g,h])^{-1}.         \tag{2}
$$
This perturbation has trivial linear action on the formal coefficients and preserves the earlier formal cocycles. To verify this, let $Z$ stand for such a cocycle, $z_i$ its signed square-zero scalar variable at $\delta_i$ (zero if absent), and $v_m=Z(\delta_m)$. Then
$$
 Z(\ell(a))=\Big(\prod_{i<m}z_i\Big)\{z_m Z(a)+(1-a)v_m\}.
$$
Indeed the inner commutator has trivial linear action, and every outer inertia after the first just multiplies by its variable. The first two terms of (2) take the difference after applying $1-h$ and $1-g$ respectively. The source terms cancel by commutation of the two linear actions. The remaining expression is
$$
            \Big(\prod_{i\le m}z_i\Big)
               \{(1-h)Z(g)-(1-g)Z(h)\}
            =\Big(\prod_{i\le m}z_i\Big) Z([g,h]),
$$
exactly canceled by the last term. This works even for noninflated formal cocycles.

We record the primitive check at lower cost. In the following, a primitive attached to a primal and dual pair has differential the negative or positive cup according to the common convention. Its increments may equivalently be computed in the central extension attached to the bilinear pairing: lift a Galois element to its linear action, its two cocycle values and the central coordinate. The product of two such tuples adds the central coordinates with cross term $\pm\langle X(a),aY(b)\rangle$. Thus an element acting trivially with zero cocycle values is central, and commuting with it gives zero. An omitted private index which is neither a source nor a variable has just this property. As in whole-jet-audit §5, the only earlier maximal-cost primitive requiring the extra check has a dual source at an omitted index and the original marked primal system at shift zero. A primal source is fixed by both $g,h$ on its $T$ residue. Lower-cost source terms cannot fill the tuple.

For the first two factors of (2), only a source at the innermost index can survive. In that case the inner nested commutator has zero primal component and dual component $(1-g)b$ or $(1-h)b$ times the product of the other variables, where $b$ is the dual source value. The outer commutators contribute, up to a common factor,
$$
       \langle h^{-1}\tau(h),(1-g)b\rangle-
       \langle g^{-1}\tau(g),(1-h)b\rangle=0.
$$
The last identity is the crossed-cocycle identity on $h^{-1},g^{-1}$, using $\tau([g^{-1},h^{-1}])=0$. The two commutators have zero primal components at that cost, so there is no extra product term. For $\ell([g,h])$ a missing index with a dual source can occur anywhere. If it is outer to the first commutation the possible pairing with the primary term of the previous nested element uses $\tau([g,h])=0$; if innermost it uses the same zero and the trivial linear action of $[g,h]$. This proves preservation at the required lower cost. In using this count, as in whole-jet, one uses the unshifted marked system only for the maximal external test. A shifted lower system there would have to have a strictly smaller number of earlier indices. A dual source paired with a primal source cannot alter the conclusion: the latter is in $T$, fixed by the translations and orthogonal to the dual $U$ source.

Finally project onto $F,F^*$ for the test $J S\theta$. Both $g,h$ now act trivially on the residual pair, their values are $v,w$ and $Sv,Sw$, and there is no projected primal inertia among the first derivatives. Thus on the desired full tuple the first factor of (2) gives
$$
               -(Sw)(v)+(-1)^m(Sv)(w).
$$
The second factor inverts the swapped expression. The third factor gives zero because the commutator $[g,h]$ acts trivially there and has zero residual values on both projected cocycles, so its projected residual lift is central. More explicitly, with the formal scalar values of $g,h$ zero their formal projections are additive on the subgroup generated by them, their commutator has zero values in every coefficient, and the central primitive increment is killed by the first inertia commutation. The total increment for even $m$ is consequently $-4(Sw)(v)$ up to a common unit, nonzero modulo three. It is zero on unmatched tuples by omission of an index. The increment on other noninflated tests need not be zero. One first obtains their independent increments by the existing projected and kernel movements, which are zero on the skew inflation, and then uses (2) to supply the one further independent coordinate.

This modification concerns the residual untwisted skew only. The nonsplit even-step skew in §§3–4 requires a different movement at the next lower degree.
