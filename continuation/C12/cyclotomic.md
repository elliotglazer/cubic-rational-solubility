# C12. Removing the roots-of-unity restriction from the fourth collision

This supplements [fourth.md](fourth.md) and [C25/fourth-stop.md](../C25/fourth-stop.md). The last condition of (241) can be replaced by
$$
                \omega|_{\ker(b,\psi,\gamma,U)}\ne0 .                \tag{245}
$$
The same conclusion replaces the last condition of (173) when $U=\gamma$, under the other assumptions there. Use the same geometric hypotheses, up to four successive one-polynomial prime-value conjecture applications and finite mixed three-primary Sha on the terminal twist over the final positive field. The collision alone, through §4 below, has neither of these arithmetic requirements. The entire argument is about torsion on the mixed abelian variety, not the existence of an algebraic projector.

## 1. The local Frobenius

Apply the Frobenius construction of fourth.md §1 and §7, omitting the adjustment on $\mu_{27}$ and also omitting the nested commutator. The element with the prescribed nonzero $\omega$ may act nontrivially even on $\mu_9$. For the normalized first scalar zero, its second coefficient is a scalar plus the skew $d,r$ part. The product with its signed conjugate kills that skew part, doubles the nonzero $w,d$ fourth entry and preserves a scalar second coefficient. This uses (241) for additivity on the kernel, and $\overline\lambda^2=\lambda^2$. The skew sign is negative since the fixed basis signs are opposite on $d,r$. The scalar second part includes the entire second coefficient of the similitude divided by two. There is no need to specify the internal third digit. The adjustments of $c,\tau$ and of the translation cocycles work verbatim, since their auxiliary commutator inputs kill $b,\psi$. All untwisted data through the indicated precision are included in the finite preseed field.

We obtain an element $q$ killing $c,\tau,b,\psi,\gamma,U$ and the actual two elliptic and mixed second cocycles. In the seed action
$$
     \rho_*(q)\equiv 1+\lambda^2 j I\bmod\lambda^3,\qquad
       [P,\rho_*(q)]\equiv0\bmod\lambda^4,\qquad
        \lambda^{-4}\rho_*(q)_{wd}=\omega(q)\ne0\bmod\lambda.        \tag{246}
$$
Here $j$ is scalar, and the two elliptic actions through $\lambda^3$ also equal $1+\lambda^2 j$, since they have zero first digit and the same similitude. The full order-three commutation in (246) follows by (241) on this kernel. Choose a sufficiently large split prime $\mathfrak p$ with this Frobenius on one specified positive completion. All the statements in (246) and the matching scalar property hold for the conjugates of $q$, with the fourth entry assertion needed only at the chosen completion and its signed mate.

## 2. Marking a prescribed branch torsor

Use the split twelve-root affine line and the local choice (136) of [C25/collision.md](../C25/collision.md) §§1–2. That choice requires only $\mu_3$, the splitting of the two angular ratios and the zero seed labels at the chosen completion. Let $C/k$ be the finite Galois field of the line roots and the required old torsion and translations, enlarged to include the fixed data through (246). Take $q$ there to be the chosen Frobenius after extension to the line roots, all of which split at $\mathfrak p$. Use
$$
                                H=C^{\langle q\rangle}.
$$
In particular $H$ contains $K$, every line root, all fixed rotations and all second modules and input cocycles in the sense of splitting. The actions through level three coincide on $G_H$ in the two elliptic and all three mixed scalar coordinates. We do not require them to be trivial. The same statements hold for the conjugates of $H$.

Repeat [C25/height.md](../C25/height.md) §§2,4,5,7 at height two, with a primitive $\alpha$ of $H/k$ in (51). Over each of the two arithmetic orbits of tails use the actual elliptic linear combination of §7 there. Its construction requires only the splitting through **level two** and the splitting of the seed second cocycles at the attachments. Indeed both second modules before scalar twisting are constant there, and the quotient check uses only these modules and the zero rotations. The fact that $H$ need not be Galois makes no difference. The tails are indexed by its embeddings, with stabilizer $G_{gH}$ at the embedding $g$; the gluing proceeds by transport from one representative in each orbit over $K$.

Here is the replacement for the split-point marking on a branch. Work first over one original tail over $H$ at a branch of slope $a\in\{0,\pm1\}$, the coefficient of $c$ relative to the scalar derivative. On the cyclic cover the two elliptic sections specialize to first-kernel points. Both points have coefficient $a$ in the chosen generators. For detail, near the branch the difference between a section and its value in the special fibre has a unique first division specializing to zero, by étaleness. This division descends with the deck equivariance, since the zero-specialization condition is invariant and unique. The torsion point itself has first Kummer equal to its coefficient times the scalar derivative, whose inertia is primitive. The upper slope therefore gives exactly its coefficient.

At the branch on the cover, the two second division torsors have class given by the second Kummer of these points. Their action there is the old one, and the coefficient in each coordinate is $\lambda a j_H$, where $j_H$ denotes the common scalar second character on $G_H$. This follows by using the numerator $a$ and dividing the action difference by $\lambda$. The linear combination with coefficients $-1,-1\bmod\lambda$ thus has class $\lambda a j_H e$. It is precisely the class of the old mixed second Kummer of the first-kernel point $a e$. Mark an isomorphism of this latter finite torsor with the branch fibre, over its field of definition. This is a marking of torsors on the cyclic cover, without requiring a deck-invariant isomorphism. It lifts by the henselian equivalence at the branch sections just as the split point did there. All the data descend together by finite presentation. One can transport the choices to all conjugate sections, and the asserted cohomology class of the fibre is also preserved by signed averaging of the global lift.

Over the complete field downstairs at a resulting branch the second class is therefore the torsion Kummer of $a e$ on the actual twist. Indeed after the ramified cubic base change their difference is trivial by the marked isomorphism and henselian lifting. The upper difference downstairs is zero since the common first label on the cyclic cover vanishes on the branch and inertia gives $a$ on both sides. A cocycle for the difference thus factors through the cyclic order-three quotient, acting by primitive scalar on the second module. Its values are in the bottom kernel, and every such cocycle is a coboundary because the scalar difference spans this whole bottom. This proves the assertion. It gives also an actual fourth Kummer for the comparison at the branch, without any assumption of fourth torsion splitting. The projected second class is locally the torsion Kummer of $a P e$, since the action commutes through level three there. The first test $T_r$, or $R$ in C25/fourth-stop.md, is $a\tau r$, also a torsion Kummer.

By the same henselian comparisons and spreading away from finitely many primes as in fourth-collision.md §2 these assertions specialize at every good new boundary prime. In particular only the above matching of the third actions was needed to ensure the second Selmer at new support. At an unchanged good place away from the boundary, unramified classes are locally Kummer.

## 3. A torsion self-pairing identity

We give explicitly the change in [C25/fourth-collision.md](../C25/fourth-collision.md) §3 when the $\mu_9$ action is nontrivial. Let $T$ be a three-adic lattice with a Galois-equivariant alternating pairing into $\mathbf Z_3(1)$, written additively over any of the fields used below. Suppose $t\in (1/3)T$ and $x(g)=g t-t\in T$. Then
$$
                   [x\cup x]=0\quad\text{modulo }3^n
                                    \quad\text{for all }n\ge1        \tag{247}
$$
if $\langle t,g t\rangle\in(1/3)\mathbf Z_3(1)$. The latter holds automatically from $\langle t,g t\rangle=\langle t,x(g)\rangle$. Indeed the cochain $B(g)=\langle t,g t\rangle$ satisfies
$$
                 dB(g,h)=\langle g t-t,g(h t-t)\rangle .
$$
Thus $3B\bmod3$ is a cocycle in $\mu_3$. It lifts to a cocycle into $\mathbf Z_3(1)$ by Kummer theory, by taking compatible roots of a field element, adjusting a representative by a lifted coboundary if necessary. Subtract one third of this cocycle from $B$ to get an integral primitive. This proves (247).

At the chosen completion of $\mathfrak p$, the varying mixed action through length four preserves the two blocks by (246). The $w$ action agrees to this level with an integral rank-one unitary similitude module with the actual cyclotomic multiplier. More precisely let $d_w$ be the integral $w,w$ entry of the old Frobenius and $\nu$ its multiplier. The off-block entries are divisible by $\lambda^4$. Hence $d_w\bar d_w\equiv \nu\bmod\lambda^8$ by the integral diagonal Hermitian form. Replace $d_w$ by
$$
                      u=d_w\sqrt{\nu/(d_w\bar d_w)}
$$
using the square root near one. This is unchanged even through degree four. Use the unramified rank-one action with Frobenius $u$, multiplied by the actual moving scalar deck power. This is a continuous action since an element of the profinite unit group defines a continuous homomorphism out of $\widehat{\mathbf Z}$. The alternating three-adic pairing on the $w$ line has multiplier $\nu$ as required. The same comparison works over every finite extension of the local field, since the old off-block entries have order at least four.

Work on the local affine line minus its branches. The class $x\cup P x$ at level two is zero. Indeed it is the self-pairing of the $w$ projection. Over the complete field of each branch that projection is the Kummer of the corresponding synthetic rank-one torsion point, by §2 and agreement through order two of the action. Apply (247) with $t=a P e/\lambda$, using any integral lift in the $w$ line. The class consequently extends over the affine line and vanishes by specialization at the old unramified input. The Kummer injection used in fourth-collision.md §3 remains valid here.

Now form the primitive (146) of that note, **with values in the genuine $\mu_9,\mu_3$ modules**. The verification of (146)–(147) uses equivariance of the Weil pairings, and with the usual coefficient actions gives the same identities. For example the first term in $dH(g,h,k)$ is $\langle g x(hk),P g z(h,k)\rangle_3$. No trivialization of $\mu_9$ as a Galois module occurs. Since every term involves only the $w$ component one can form this primitive entirely on that block. For a local unramified reference fourth cocycle the resulting closed class is zero by cohomological dimension and the injection from $H^2(\mu_3)$ to $H^2(\mu_9)$. For the synthetic fourth torsion cocycle it is zero by the same injection and (247) instead of a cyclic inflation argument. These statements hold over each branch field as well. This supplies every local primitive comparison needed there.


## 4. Evaluation and counts

All branch roots need no longer split at $\mathfrak p$. Their fields are unramified there. The identity embedding of $H$ gives a degree-one factor by construction. Choose $\alpha$ so that its residue conjugates are distinct nonzero units in the splitting completion, using approximation and sufficiently large residue field. Concretely for each residue degree choose distinct orbits of elements generating that residue extension, with nonzero representatives. The bound needed here depends only on the degrees of the fixed data and the bounded degree of the initial chart. The identity tail is therefore present, and all other tails have disjoint residue from it.

Use precisely (136)–(138) at the identity tail. The chosen value $u_*$ is rational locally and is an ordinary point of this tail, so the unramified comparison by the two actual elliptic Kummers still holds there. The degree-three Chern pullback with small coefficient splits over each unramified local root field and does not change the valuation sum. Normalized factors of other tails are units at this value. Hence the weighted valuation sum, counting all geometric factors, is $2\bmod3$.

At a local branch of slope $a_i$ compare the actual fourth torsion lift from §2, projected onto $w$, with the synthetic torsion lift on $w$ for $a_i P e$. One may choose the numerator vector $a_i e+\lambda m$ for the actual lift to match the precise second cocycle, by adding a lifted coboundary. For the synthetic lift use the projection of this same numerator. The difference of the fourth representatives on $w$ is, modulo $\lambda^4$,
$$
                       \lambda^3 a_i P R_4(1-P)e ,
$$
where $P R_4(1-P)=\lambda^{-4}P\rho_*(1-P)\bmod\lambda$ on the local group. This follows by division by $\lambda$, since the $w,w$ entry agrees with the synthetic action even in degree four, and all off-block degrees below four vanish locally. The mixed scalar twist drops out of this order-four off-block coefficient. This comparison replaces the fourth torsion formula just before (148). The extra residue in (148) is now a common nonzero unit times
$$
                     a_i^2\,\beta(R_4(1-P)e,P e)\cup\tau .
$$
The coefficient is the restriction of a fixed unramified nonzero character on the chosen completion, equal up to sign to the $w,d$ fourth entry there. This uses only $e=-w-d$, with no condition on the diagonal fourth coefficient.

For each irreducible local branch orbit subtract the **corestriction** of the residue symbols over its field, with the normalized linear parameter $1-v/\theta_i$. The residue at that closed point is precisely the given character. To check directly, after base change to a splitting field these are the terms from all its conjugates, and at the chosen point itself the degree-one residue contribution is that of its own embedding. Equivalently use the local tensor decomposition at the closed point: its own simple linear factor occurs over its residue field, all other factors are units in the parameter. The difference of the Brauer classes is therefore unramified on the affine line as in fourth-collision.md §4. When evaluated, the local invariant of each corestriction is the invariant over the orbit field. For the extra term with fixed unramified character the sum weights the orders by residue degrees, exactly the full geometric count of $2\bmod3$. The other residue terms still cancel the new support by global reciprocity over each branch field. No splitting of all local roots was needed.

This proves the same nonzero change of $\langle[N_2],[C_2]\rangle$ per selected copy of $\mathfrak p$. The conjugate contribution is equal because the $w,d$ entry has equal basis signs and the degree is even. Take zero, one or two copies as before to set the value to zero. Both actual elliptic points and the exact lower comparison persist by §2.

If there is an additional negative test $T_r$ in the case $U\ne\gamma$, this collision need not preserve $\Phi_N(T_r)$. Restore it to zero on one preliminary split switch. Use $T=y t,\ PT=-y w$ from secondary.md §3 supported at one old scalar site of slope zero with $X=0$. By (212) the $G_d$ form $(1-s_0)\gamma\wedge\psi$ is nonzero as $U=s_0\gamma,\ s_0\ne1$. The nonzero positive scalar main difference vector for $y$ allows $(T_r,T)_{\rm prim}\ne0$ as in (206). Use (207) for the desired correction. The just established zero pairing of $N_2,C_2$ persists by (239), since $X=0$ on the supports and $P$ commutes through length three, through length four at the scalar probes with all rotations zero. The rest of fourth.md applies. This preliminary switch is only used if $S_1=T_r$, so the initial preparation of a new $S_1$ is omitted and the bound of four prime-value applications still holds. In the case $U=\gamma$ use precisely the correction at the end of [C25/fourth-stop.md](../C25/fourth-stop.md) §1 when $R$ is present. This proves (245) under the respective assumptions.

## 5. Remaining action test for independent $U,\gamma$

Combine (245) with (226). Any failure of the collection of stopping criteria when $U,\gamma$ are independent now requires, in a signed orthogonal basis, the action conditions
$$
 [P,\rho]=0\bmod\lambda^3,\qquad
 (K_3)_{wd}=0,\qquad (K_3)_{wr}=\beta b,\qquad
                \omega=\beta b^2/2+\alpha b+\delta_0\psi .           \tag{248}
$$
Indeed (241) eliminates $\kappa\ne0$. Thus $d\omega=-\beta b\cup b$ and $\omega-\beta b^2/2$ is an additive positive character. Condition (245) eliminates it outside the displayed span. The coefficient $\alpha$ can be removed by the signed change of integral basis $I+\lambda^3 H$ to this order, with $H$ self-adjoint modulo $\lambda$ and only the $w,r$ and $r,w$ positions nonzero. The order-four shift at $w,d$ is $[B,H]_{wd}=-H_{wr} b$. Orthogonalize at higher orders if needed. This change does not affect $P$ on the second module.

No assertion here makes (248) sufficient for failure, or determines the fourth $w,r$ entry from the displayed data.
