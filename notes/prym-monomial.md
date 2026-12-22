# Monomial action with cyclotomic inversion on the 243-cover

21 December 2026. Working argument. This addresses the **lower** Selmer groups and the elliptic companion in prym-243.md. It assumes the indicated geometric hypotheses and old-place condition. It does not address the mobile quotient or the final divisibility problem. The conditions here are not asserted for every surface.

## 1. The skew obstruction

Use the marking of neighbor.md and three-elliptic.md §6. Write $\chi$ for cyclotomic inversion, $\epsilon$ for the independent companion discriminant. The residual kernels of the sixfold isogeny and its dual are
$$
 F=\epsilon\oplus\epsilon\chi\mathcal R,\qquad F'=F\chi,\qquad
 \mathcal R=R/3\Lambda .
$$
Write $i$ for the scalar coordinate and $h,e_1,e_2,e_3,z$ for the root basis, with $h=\lambda_d^{-1}(1,1,1)$ and $z=\lambda_d e_j$ for the internal Eisenstein uniformizer $\lambda_d$. Let $\mathbf e=e_1+e_2+e_3$. The ordinary local sixfold Kummer conditions are $\mathcal A,\mathcal A'$, and $\mathcal L'$ is the possibly larger lower condition on $F'$ from prym-243.md. Write
$$
 Z=(\mathcal L')^\perp\subseteq\mathcal A .
$$
Assume the marked class $\theta=(c,b)$ belongs to $\operatorname{Sel}_Z$ and the $h$-coordinate $\gamma$ of $b$ is nonzero. The companion has primary marked class $c\ne0$.

In this note the action of simultaneous negative conjugation on the internal Eisenstein coordinates has sign $\delta=\chi$. The permutations on the three internal coordinates may include odd permutations, in which case they act with their sign, i.e. the actual linear operation is minus the permutation for odd permutations. Write $\rho$ for their sign. In particular $\rho$ may be trivial in this section. The signed action preserves $\Lambda/R$: on the augmentation plane of three residues modulo constants an odd permutation acts by minus one before the added sign. The simultaneous rotation $z_0$ of all three Eisenstein coordinates is conjugated into $z_0^{-1}$ exactly by elements of cyclotomic sign minus. Consequently
$$
 D=z_0-z_0^{-1}:M\longrightarrow M^\chi
$$
is a graded geometric homomorphism for the sixfold of neighbor.md. It is skew-adjoint, commutes with external $\lambda$ and has square $-3$. It preserves the lattice and its reductions. On the residual groups it maps $h\mapsto\mathbf e,\ e_j\mapsto z$, kills $i,z$, and has image
$$
 K=\langle z,\mathbf e\rangle\subset F'.
$$
Indeed on the scalar representative $\lambda\ell$ it gives $\lambda D\ell$ with $D\ell\in R$. The residual dot product $\beta$ of neighbor.md gives a perfect alternating pairing on $K$ with values in $\mu_3$ by
$$
 [Dx,Dy]=\beta(x,Dy).
$$
Well-definedness and nondegeneracy use $\ker D=K^\perp$ and skew-adjointness. In particular $K$ is its own Cartier dual.

Let $\mathcal K$ be the preimage of $\mathcal L'$ on $K$ locally. Its annihilator under local duality is precisely the image $D Z$. This follows by transposing $K\hookrightarrow F'$ under the indicated pairing. Since $D$ is geometric,
$$
 \mathcal K^\perp=D Z\subseteq D\mathcal A\subseteq
 (\text{preimage of }\mathcal A'\text{ on }K)\subseteq \mathcal K .
$$
As $D\theta$ has nonzero $\mathbf e$ projection $\gamma$, it is nonzero and lies in $\operatorname{Sel}_{\mathcal K^\perp}$. All global cohomology inclusions used here are injective since the absent degree-zero invariants of the quotients follow from the independent scalar $\epsilon=-1$. The Greenberg–Wiles formula therefore gives
$$
 \boxed{\quad
 \dim\operatorname{Sel}_{\mathcal L'}\ \ge\ \dim\operatorname{Sel}_{\mathcal K}
 \ \ge\ 1+\tfrac12\sum_v\dim(\mathcal K_v/\mathcal K_v^\perp).\quad} \tag{1}
$$
Indeed the same Euler formula for the self-dual coefficient module and its two mutually dual local structures, subtracted from itself with the structures exchanged, gives the half-sum. This argument works with $\mathcal A'$ alone as well. **No auxiliary twisting can offset even one strict old defect on $K$ while the old local conditions stay fixed.** In particular there is no analogue with arbitrary old excess and target $\operatorname{Sel}_{\mathcal L'}=\langle D\theta\rangle$.

If $\rho=1$, there is another obstruction. The scalar direction in $F$ and the bottom $z$ line in the root part give an equivariant symmetric map $F\to F'$ with off-diagonal entries $i\mapsto z$, $v\mapsto\gamma(v)i$, up to the normalization of the pairing. Applied to $\theta$ it is a lower class in the kernel of the map to the branch module: it is the difference of the quadratic function $i\,\gamma(v)$ under translations, modulo constants, with the $\chi$ twist. Its scalar coordinate is nonzero and it is independent of $D\theta$. The construction below uses $\rho\ne1$.

## 2. A conditional positive result with the signed transposition

Assume all the following.

* The monomial group contains the full three independent rotations and cyclic permutation $p$, the signed transposition acting by $-(12)$, and independent simultaneous negative conjugation $\delta$ aligned with $\chi$. The companion sign is independent. Assume full affine translation image $F$ for $\theta$ over this linear field.
* At all protected old places the defect in (1) is zero. This includes places above three. All bad, ramified, marked and archimedean places are protected. Assume the ordinary marked and lower hypotheses above.
* Auxiliary Chebotarev choices and valuation-one cubic twists have the independence and geometric local properties of prym-243.md §§1,3. In particular we can require zero affine shifts, a fixed letter over each fixed label, the ordinary lower condition at the new primes, and local solubility of the norm fibre. We give the verification relevant to the lower condition below. Any further simultaneously imposed requirements need their own compatibility check.

Then there is a twist, a local cube change at every old place, giving
$$
 \operatorname{Sel}_{\mathcal L'}=\operatorname{Sel}_{\mathcal A'}
      =\langle D\theta\rangle,\qquad
 A=\langle c\rangle,\quad B=0, \tag{2}
$$
where $A,B$ denote the companion isogeny Selmer groups on $\epsilon$ and its dual on $\epsilon\chi$. Each new place also preserves zero defect on $K$. This is a first-isogeny result only. In particular this argument alone does not show that $D\theta$ or $\theta$ is globally Kummer on the final twist.

At a split-sign order-nine $\Gamma_2$ place as calculated in prym-affine.md, the old defect on $K$ is zero. A rotation with nonzero sum times $p$ has $\mathcal R$-coinvariants spanned by $h$. Thus the unramified $K$ line maps to zero. A ramified $z$ residue requires a nonzero scalar Frobenius discrepancy from $(p-1)e_j$ in the internal lift $\lambda_d e_j$, giving a nonconstant augmentation class in $\Lambda/R$. The extra unramified root condition of prym-affine.md does not permit that scalar discrepancy. This leaves just the unramified $K$ line. In contrast, at the pure $p$ version with the same unramified-root excess the surviving unramified $z$ is also admitted and gives a strict defect. It is important not to impose that latter protected prime in this construction.

## 3. Modules and notation for the proof

Put
$$
 \alpha=\epsilon\rho,\qquad
 \gamma_0=\epsilon\chi\rho,\qquad \omega=\epsilon\chi .
$$
The four characters $\epsilon,\omega,\alpha,\gamma_0$ are distinct. The scalar class $\gamma$ has coefficient $\gamma_0$. For the permutation coordinates use the successive grades
$$
 \langle\mathbf e\rangle\subset \{(x_j):\textstyle\sum x_j=0\}\subset\mathbf F_3^3
$$
and call the three coordinates at the graded level $e_b,e_m,e_t$ (bottom, middle and top). The middle acquires the additional permutation sign $\rho$. We have
$$
\begin{array}{c|ccccc}
 & i & z & e_b,e_t & e_m & h\\ \hline
 F'&\omega&\alpha&\gamma_0&\omega&\alpha\\
 F &\epsilon&\gamma_0&\alpha&\epsilon&\gamma_0.
\end{array}
$$
Write
$$
 Q=F'/K,\quad Q_0=\ker(Q\longrightarrow h),\qquad
 H=Q^*\chi=\ker(D:F\longrightarrow F'),\quad
 J=H\cap\mathcal R_{\epsilon\chi}.
$$
Here $H=\langle i\rangle\oplus J$, and $J$ consists of $z$ and the augmentation plane in the $e_j$ coordinates. Also $Q_0$ consists of $i$ and the permutation coordinates modulo constants. In particular $Q_0\to e_t$ is a character quotient.

On $Q$ take the image of $\mathcal L'$ and on $H$ the preimage of $Z$, which are dual. On $J$ take the preimage of the latter condition. Denote by $S_Q,S_H,S_J,S_K$ the resulting global Selmer groups, with $S_K$ for $\mathcal K$. A zero $S_Q$ and one-dimensional $S_K$ suffice for (2) on the sixfold. Write $X=\operatorname{pr}_i S_H\subset H^1(k,\epsilon)$.

The following elementary evaluation freedoms will be used. Independent scalar classes of one of the four signs can be tested arbitrarily after quotienting by the marked line $\langle c\rangle$ for $\epsilon$, or $\langle\gamma\rangle$ for $\gamma_0$. For the other two signs there is no such line. Indeed an inflated class on the linear group vanishes by the central companion involution. Over the affine group it therefore comes from an equivariant map on the translation kernel, whose only character quotients are $\epsilon,\gamma_0$: internal rotation differences span $z,e_1,e_2,e_3$. This also gives joint freedom across distinct signs. On $Q_0$ there are **no** affine inflation classes. A map from the translation module must factor through the two indicated character quotients, whereas $Q_0$ has only $\omega$ in its socle: the $p$-invariant part of the permutation quotient by constants is the middle line. These arguments use the vanishing of positive-degree cohomology on the linear group for modules on which the central companion involution acts as minus one.

The ray condition does not affect these tests. The signed transposition inverts $p$ and $\delta$ inverts rotations, so there is no abelian cubic quotient of the linear image. The companion involution kills the translation quotient and separates the evaluated classes from the ray data. We assume the same independence from the geometric auxiliary groups as in prym-243.md. For nonabelian testing modules this follows in these uses from the absence of auxiliary quotients contributing the indicated sign types. We ask for zero translations first and vary by elements fixing the whole affine marking. At each scalar nonvanishing request at most two simultaneous proper hyperplanes of a given sign will have to be avoided.

## 4. Local calculations

All moves use good primes away from $2,3$ and a common cubic twist ramified in valuation one modulo three, a local cube at earlier primes and the protected set. The auxiliary Frobenius can have no eigenvalues $\pm1$ on the symplectic module called $T$ in prym-243.md. For example use $-I$ at split $\chi$ if only absence of $+1$ is needed, and at inert $\chi$ use repeated two-dimensional blocks of determinant $-1$ and trace $1$ with neither eigenvalue $\pm1$. Choose the block permutations to act trivially on the internal indices. Then both unramified intersections in the branch groups are zero by prym.md §3. Moreover the maps from the unramified lower groups on $F,F'$ are injective even for the nonsemisimple line actions: differences of fixed letters over a fixed label and the origin test every invariant direction by the evaluation pairing with coinvariants. For the negative eigenspace use the difference of letters over a label and its negative exchanged by Frobenius. These differences are branch vectors of total degree zero. Thus the two local lower conditions are ordinary. Indeed the ordinary inclusions attain every inertia direction and have zero unramified intersection by the scalar CM inertia calculation.

Write $\nu$ for the signed transposition on internal coordinates, $p$ for the cyclic permutation, and $r_d$ for rotation by exponents $d=(d_1,d_2,d_3)$. In a line-action column $\delta$ means the **operator** of negative conjugation. The first four moves are inert in $\chi$, and the last split.

| move | $\epsilon$ | line action | new $K$ | new $Q$ |
|---|---:|---|---|---|
| $N$ | $-$ | $\delta$ | ramified $z$ | ramified $h$ |
| $N'$ | $-$ | $\delta\nu$ | ramified $\mathbf e$ | ramified $e_t$ |
| $P'$ | $+$ | $r_{(1,-1,0)}\delta\nu$ | ramified $z$ | ramified $i$ with nonzero unramified $e_t$ |
| $P_0$ | $+$ | $\delta p$ | ramified $\mathbf e$ | ramified $i$ with nonzero unramified $h$ |
| $R$ | $+$ | $r_{(1,1,0)}$ | ramified $z$ | three independent inertia directions |

For every row the $K$ condition is a line transverse to the old unramified line. This preserves self-annihilation by (1) locally, or by inclusion $\mathcal K^\perp\subseteq\mathcal K$ and the local dimension two. The new $Q$ condition intersects its unramified subgroup trivially. At $P',P_0$ the old $H$ cohomology evaluates only in the scalar $i$ after mapping to the unramified $F$ group, and the old $J$ local conditions are retained. At $R$ the old evaluations of $H$ in $F$ give the scalar and the two-dimensional quotient of permutation coordinates by $\langle(1,1,0)\rangle$. The **pure** new $J$ images in $F$ have dimension at most one.

Here are details verifying the table. Choose a generator of $E[\lambda^2]$ and identify the sixfold $\lambda^2$ module with $M_{\rm lat}/\lambda^2 M_{\rm lat}$ as in prym-affine.md. Inertia acts by a scalar $1+u\lambda$ with $u$ a unit, so allowed residues in $F'$ are precisely vectors on which the full Frobenius action on $F'$ has eigenvalue $\chi$. Each determines a unique Kummer class. Its unramified discrepancy is obtained by lifting the residue to the lattice, taking its Frobenius discrepancy and dividing by external $\lambda$, up to units. In particular the possible extra CM scalar term is proportional to the residue itself. It vanishes in coinvariants when $\chi=-1$. An exact eigenlift of the line action then contributes zero. For coordinates use $w=(1,-1,0)$, $\ell=\lambda_d^{-1}w$, and representative $\lambda\ell$ for $i$.

* For $N,N'$ there is no rotation. Lifts respecting the involution may be chosen by averaging. Thus the image in $Q$ is obtained directly from the negative eigenspace, and $K$ is semisimple here. On $J\subset F$ both moves replace one unramified dimension by two ramified ones, so $\Delta\kappa_J=1$ at either.
* At $P'$ the action on $\mathcal R$ is internal conjugation followed by $(12)$ and the rotation $d=w$. On the negative generalized eigenspace the three coordinates $h,e_m,z$ form one Jordan block: the first difference of the rotation takes $h$ to $w$ modulo $z$, and the next takes $w$ to a nonzero multiple of $z$ since $w\cdot w=2$. On the positive space the two symmetric permutation coordinates are fixed, up to replacing lifts. Equivalently use that the rotation commutes with the conjugated transposition. The negative eigenvectors on $F'$ are $i,z$. Use the lift $\lambda_d e_3$ of $z$, which is an exact eigenvector. For $i$ the discrepancy after division is $(r_d-1)\ell$ up to sign, whose permutation-coordinate part is a nonzero multiple of $(1,1,0)$. Its sum is nonzero, hence the stated $e_t$ discrepancy. The old $K$-coinvariant $\mathbf e$ injects into the positive coinvariants of $F'$. In the opposite grade the $J$ unramified images are zero because $e_m,z$ are in the image of the nilpotent difference and $e_b$ has negative sign.
* At $P_0$ the negative eigenvectors on $F'$ are $i,\mathbf e$. The vector $\mathbf e$ has an exact lift. The discrepancy on $i$ projects to a nonzero $h$ since $(p-1)w$ is nonzero constant modulo three. The old $K$-coinvariant $z$ injects into $F'$. In the opposite grade the augmentation plane in $J$ consists of permutation differences and $z$ has negative sign.
* At $R$ the rotation differences in $\mathcal R$ span $z$ and the vector $d=(1,1,0)$ modulo $z$. Invariants on $F'$ are $i,z$ and the plane $d^\perp$ in permutation coordinates. The $K$ invariants are $z$ only, with lift $\lambda_d e_3$ fixed, and its coinvariant $\mathbf e$ injects in the quotient by $d$. The other three invariant directions remain independent as inertia residues in $Q$ because $\sum d_j\ne0$. The image of the augmentation plane on unramified $F$ is the full quotient by $d$. A pure $J$ residue can involve only $z$ and the vector $w$ spanning the intersection of that plane with $d^\perp$. But the lift of $w$ has a nonzero discrepancy in the scalar $i$: the difference $(\zeta_d-1)w$ is a nonzero multiple of $\lambda_d w$ modulo $3R$ and gives the generator in $3\Lambda/3R$, which maps after division by external $\lambda$ to the scalar. Thus the $w$ residue is impossible in $J$.

In particular the asserted dimensions on $K$ also hold for the preimage condition, since unramified classes inject and inertia is unramified on the coefficient modules. At an inert move the companion conditions become full on $A$ and zero on $B$ for $N,N'$, with the reverse for $P',P_0$. At $R$ both ordinary lines change transversely. The scalar $c$ and the marked $\theta$ remain present since both vanish locally at all these primes.

For $S_K$ each switch at one prime changes its dimension by exactly one. If an old evaluation is nonzero there, reciprocity blocks the new residue and the dimension drops by one. If every evaluation is zero, the dimension rises by one: the global localization from the relaxed Selmer group is a self-annihilating line by Poitou–Tate, and the old and new lines are the only two isotropic lines in the local hyperbolic plane. This uses the symmetric local pairing from the alternating coefficient pairing.

## 5. The first two sequences

Choose $a$ sufficiently large compared to the old data, then $b$ much larger than $a$. Use $a$ primes $N$ and then $b$ primes $N'$. All $O(1)$ constants in what follows can be taken independent of $a,b$ and of the chosen primes. In particular they can be bounded using the dimensions of fixed old scalar Selmer spaces with unrestricted old conditions and the finite sum of the old local cohomology dimensions.

At the $N$ primes kill the scalar $\omega$-group with full conditions at old places, unramified elsewhere and zero at these successive primes. This is possible since $\omega$ is not a marked scalar character. It stays zero at $N'$, so in particular $B=0$. Put $u=\kappa_A$ initially. Then
$$
 \dim A=a+b+u .
$$
The pure $i$ subgroup of $S_H$ gains both sets of available inert residues at $N,N'$ in the Euler formula, so
$$
 \dim X\ge a+b-O(1).
$$
Here we only need the Euler lower bound on the preimage structure on that scalar, which has change $+1$ at each of these primes.

At $N'$ kill the scalar $\alpha$-group with unrestricted old conditions, full conditions at $N$ and zero at these successive $N'$ places. Its dimension before the $N'$ moves is at most $a+O(1)$, and $\alpha$ has no marked obstruction. By scalar duality the $\gamma_0$ space with unrestricted old conditions, zero at $N$ and full at $N'$ has dimension at most
$$
 b-a+O(1). \tag{3}
$$
Indeed its dual subgroup with zero at the old places is zero. All these agreements concern the primes already used. At all as yet unused good primes impose unramified conditions.

By the local table the $h$ projection of $S_Q$ is in the indicated $\alpha$ group and therefore zero. In $Q_0$ the $e_t$ projection is in the indicated $\gamma_0$ space. We now arrange also that no nonzero $S_Q$ member has $e_t$ in $\langle\gamma\rangle$. Classes in $Q_0$ with $e_t=0$ are already zero, as the two remaining coordinates have sign $\omega$ and are zero locally at $N,N'$. There is thus at most one line to remove. If present, choose a further $N'$ among the $b$ primes detecting the class on a $c'$ or $e_m$ coordinate (here $c'$ means $i$ in $F'$). Indeed its restriction to the marked kernel is nonzero by §3, with image in these two coordinates, and both survive in coinvariants at $N'$. At this prime $\gamma$ is locally zero and any new such class would have zero $e_t$ residue, hence be zero locally on $Q$ and belong to the old group. This subspace therefore cannot grow. We have proved
$$
 \dim S_Q\le b-a+O(1),
$$
with injection into the $e_t$ space even modulo $\langle\gamma\rangle$.

The $z$ submodule of $K$ has sign $\alpha$ and the same scalar conditions at the new primes, so $S_K$ injects under projection to its $\mathbf e$ quotient of sign $\gamma_0$. The image satisfies (3), contains $\gamma$, and hence $\dim S_K\le b-a+O(1)$. To get the matching lower bound, complete the $\alpha$ tests and the extra quotient test within the first $a+O(1)$ primes $N'$. On every remaining $N'$ **make all current $S_K$ evaluations zero**. This is possible: take the prescribed order-two Frobenius with zero affine translations, and in the finite extension also recording the $K$ cocycles lift it to another order-two element, since the kernel is a 3-group. The cyclic order-two cohomology is zero, giving the required unramified vanishing. The ray condition is automatic for an involution in a cubic quotient. The stated independence allows the other auxiliary data to be prescribed afterwards. Each such step increases the dimension by one. Thus
$$
 \dim S_K=b-a+O(1). \tag{4}
$$

Finally the projection of $S_J$ onto $e_m$ has dimension at least $2a-O(1)$. The local calculation gives $\dim S_J\ge a+b-O(1)$. The kernel of the projection has $e_b$ quotient of sign $\alpha$, forced zero by the same scalar group as above. Its remaining $z$ coordinate of sign $\gamma_0$ satisfies (3). This proves the lower bound. In taking these preimages no hidden inertia can enter: the coefficient inclusions are injective on inertia, and the first two Frobenius types act semisimply.

## 6. Removing the quotient

Use exactly $a+b+u-1$ moves of types $P',P_0$ in total. We first make
$$
             l=b-a+C
$$
moves $P'$, where $C$ is a fixed positive integer large enough to dominate the upper bounds of (3),(4) and $\dim S_Q$ after subtracting $b-a$. Choose $a$ sufficiently large for the comparisons below. During this first group both $A$ and $X$ have dimensions at least $2a-O(1)$: each nonzero $A$ evaluation loses one, and $X$ can lose at most one because after mapping into $F$ an old $H$ evaluation has only its $i$ coordinate at $P'$. More explicitly the old global classes in $S_H$ with this coordinate zero remain in the new group by the preimage definition. Moreover $S_J$ contains its old group throughout.

At each such move make simultaneous nonzero evaluations on one class of $A$ and one projection in $X$ outside the marked line of $c$. These are at most two tests of sign $\epsilon$. The former reduces $A$ by one with $B$ still zero. The latter forbids all new $Q$ residues by reciprocity against the old $H$ class: the only possible new residue has nonzero $i$ component. Hence the new $S_Q$ is exactly the old subgroup whose evaluation is zero. While $S_Q\ne0$ require a nonzero $e_t$ evaluation on one of its classes, of sign $\gamma_0$. This is possible by the injection modulo $\gamma$ from §5. It drops the dimension by one.

Simultaneously, while $\dim S_K>1$ and until its first drop to one, require a nonzero evaluation of a $\mathbf e$ projection outside $\langle\gamma\rangle$. Such a projection exists by the injection proved in §5, preserved under these drops since a drop adds no new classes. This is at most the second test of sign $\gamma_0$. It decreases $\dim S_K$ by one. Thereafter it can increase by at most one per step. By (4) there are only boundedly many steps after that first drop. Consequently at the end of this part
$$
 S_Q=0,\qquad \dim S_K=O(1),\qquad
 \dim X\ge 2a-O(1).
$$

## 7. Bounded conversions to restore scalar evaluations

At this point perform a bounded number of split moves $R$ as in §4. Each will keep $S_Q=0$, preserve both companion dimensions and **increase** $\dim X$ by at least one. We explain the simultaneous requirements carefully.

Demand a nonzero evaluation of one $A$ class outside $\langle c\rangle$ and of one scalar projection from $X$ outside that line. Choose two members of $S_J$ whose $e_m$ projections are independent modulo the span of $c$ and these two classes. This is possible by the lower bound $2a-O(1)$, since only a bounded number of conversions is needed, and at most the dimension of a local condition is lost at each. All these scalar projections have sign $\epsilon$. Prescribe the two $e_m$ evaluations to be $1,0$ respectively. In addition make the $\mathbf e$ evaluation on the second member nonzero, so that the two members evaluate onto the full permutation quotient by $d=(1,1,0)$.

For the last adjustment let $s$ be a lift of the cyclic permutation, and let $l$ be in the kernel of the affine marking with nonzero $e_m$ value for the second member. The commutator $[s,l]$ leaves all scalar evaluations unchanged since $s$ has trivial signs. On $J$ the class on this commutator is $(p-1)$ applied to its value on $l$, a nonzero multiple of $\mathbf e$ in permutation coordinates. The line $\mathbf e$ survives modulo $d$ and the only other possible change is in $z$, invisible in the target coinvariants. The commutator lies in the marked kernel and preserves the abelian ray prescription. Thus we may make the stated choice.

These evaluations give rank three on $H$ in the old unramified $F$ group. They pair perfectly against the three new inertia directions in $Q$ by the local calculation in §4: on the permutation part the annihilator of $d^\perp$ is $\langle d\rangle$, and the augmentation plane is complementary to that line. Thus $S_Q$ remains zero by reciprocity. The companion old evaluation forbids any new $B$ residue by the same argument, and its Euler ratio is unchanged, so $\dim A$ is unchanged. The old and new local $Q$ dimensions are both three (its old coinvariants have dimension three). Consequently $\dim S_H$ is unchanged. In contrast, $S_J$ loses at least one dimension. The image of its old evaluations in $F$ has rank two, and for a new member its local image in $F$ belongs to a space of dimension at most one. Classes with zero local image belong also to the old subgroup with that image zero. Hence
$$
 \dim X_{\rm new}=\dim S_{H,{\rm new}}-\dim S_{J,{\rm new}}\ge \dim X_{\rm old}+1 .
$$

Choose the number $m$ of conversions large enough that the new $\dim X$ is greater than the remaining number $a+b+u-1-l=2a+O(1)$ of inert moves. This needs only bounded $m$. Choose its parity so that
$$
 \dim S_{K,\rm initial}+a+b+(a+b+u-1)+m\equiv1\bmod2 .
$$
The unused one extra conversion to adjust parity, if necessary, is allowed by the same bounds. Thus $\dim S_K$ is still bounded after this stage.

## 8. Finish

Use the remaining $2a+O(1)$ moves of types $P',P_0$, at each step choosing nonzero evaluations in $A$ and $X$ as before. For $P_0$ too the only possible new residue of $Q$ has an $i$ component, hence is forbidden. The old $J$ evaluations again remain allowed and the dimension of $X$ drops by at most one. Thus $S_Q$ stays zero, $B$ stays zero and $\dim A$ drops steadily to one. The number of available steps suffices by the inequality on $\dim X$.

Choose the type as follows. If $\dim S_K>1$ and some $\mathbf e$ projection lies outside $\langle\gamma\rangle$, take $P'$ detecting that class in sign $\gamma_0$. Otherwise, if $\dim S_K>1$, subtract a multiple of $D\theta$ from an independent class and obtain a nonzero pure $z$ class of sign $\alpha$. Take $P_0$ detecting it. The unramified $z$ scalar injects on $K$ at $P_0$, and this additional test is independent of both $\epsilon$ tests. Either choice makes $\dim S_K$ drop by one. Whenever the dimension equals one take either type: the mandatory marked line remains and the dimension rises by one. The number of steps exceeds the bounded starting dimension and the parity choice in §7 thus gives final dimension one. Together with $S_Q=0$ and the presence of $D\theta$ in the ordinary group, this proves (2).

## 9. What this would and would not settle

The construction allows arbitrary old excess away from the projected defect of (1). It depends essentially on the signed transposition for the four distinct characters, the full translation hypothesis, and enough rotation freedom for the two special vectors in §4. It does not construct old geometric data of zero defect in general. It does not show that the other isogeny Selmer groups can be minimized simultaneously or that a marked class vanishes in Tate–Shafarevich. The local computations and independence requirements should be independently checked before this lemma is used in a proof of the surface theorem.
