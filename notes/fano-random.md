# Varying a primary alternating pairing with a reducible algebra

Proof note, 21 December 2026. Use fano-fixed-block and the marker constructions of fano-interpolation and fano-higher. Sections 1–3 are finite linear algebra. Sections 4–6 apply to the **opposite** primary pairing for arbitrary nontrivial line 3-group with independent negative sign. In particular the proof does not require irreducibility on the middle. We account explicitly for the possible last full direction when there are exceptional proper submodules. No claim about the higher primary lifts of the exceptional vectors is made here.

## 1. Random alternating forms

Let $M$ be the five-dimensional residual orthogonal space with form $\beta$. Let $\mathcal A\subset\operatorname{End}(M)$ be a unital algebra over $\mathbf F_3$ closed under adjoint, containing the line action. Let $H$ be a vector space with linear readings $R_i:H\to M$ jointly injective. Linear combinations of readings are permitted. Write
$$
 H_U=\{x\in H:R_i x\in U\text{ for all }i\},
 \qquad U_x=\sum_i\mathcal A R_i x.
$$
The indexing space can be taken finite by linearity. Given an alternating form $C$ on $H$, add a uniformly random element of the linear span $\mathcal P$ of
$$
 \Delta_{ij,A}(x,y)=
    \beta(R_i x,A R_j y)-\beta(R_i y,A R_j x),
                         \qquad A\in\mathcal A .                     \tag{1}
$$
Put $n=\dim H$. If $U_x=U$, every available change of the row at $x$ vanishes on $H_{U^\perp}$. Its annihilator in $H$ has dimension at most
$$
                  \dim H_{U^\perp}+(\dim U)^2 .                     \tag{2}
$$
Indeed if $y$ is in this annihilator the correspondence
$$
                   \sum A_i R_i x\ \longmapsto\
                      \sum A_i R_i y\bmod U^\perp
$$
is well-defined and $\mathcal A$-linear from $U$ to $M/U^\perp$. Pair a prospective relation on the right against each $B R_j x$ and use (1) with $A_i^\dagger B$. The pairings vanish if the original sum vanishes. The kernel of the correspondence as a function of $y$ is exactly $H_{U^\perp}$. The same calculation proves symmetry of the corresponding bilinear form on $U$.

Write $r_U=\operatorname{rank} C(H_U,H_{U^\perp})$. A candidate radical vector with $U_x=U$ must already kill $H_{U^\perp}$ in $C$. This leaves at most $3^{\dim H_U-r_U}$ candidate vectors. By (2) each has probability at most $3^{\dim H_{U^\perp}+(\dim U)^2-n}$. Therefore the expected number of projective radical lines of this type is bounded by
$$
          \frac12\,3^{\dim H_U+\dim H_{U^\perp}-n-r_U+(\dim U)^2}.   \tag{3}
$$
Using the dimension of the space of symmetric $\mathcal A$-linear maps in place of $(\dim U)^2$ is valid. In particular the expectation for the full type $U=M$ is bounded by the absolute constant $\frac12\,3^{15}$, and more sharply by $\frac12\,3^s$ where $s$ is the dimension of the self-adjoint part of the commutant of $\mathcal A$.

## 2. A deterministic last step with bounded probability cost

Suppose a family of such spaces and forms is available, for fixed $M,\mathcal A$. Call a proper nonzero submodule *exceptional* if it is among an assigned list of allowed exceptions. Assume for all other proper nonzero submodules that
$$
                r_U-(\dim H_U+\dim H_{U^\perp}-n)\longrightarrow+\infty.
                                                                    \tag{4}
$$
As there are finitely many submodules, the probability of even one radical vector of a nonexceptional proper type tends to zero. The following argument keeps this conclusion while addressing the full type. It needs only one suitable low-rank operator.

For any nontrivial 3-subgroup of the Weyl group one of the following operators is in its group algebra on $M$.

* A nonzero self-adjoint rank-one operator $P$. In fact a rotation $g$ of support one or two has $(g-1)^2$ of rank one, self-adjoint. For a unipotent single block of length five use $(g-1)^4$. These cover all nontrivial 3-subgroups up to conjugacy except the scalar subgroup, by the elementary Sylow model in Weyl-prime-to-three.
* For the scalar subgroup a skew-adjoint operator $P$ of rank two with $P^2=0$, namely $g-1$. Here $g-1$ has square zero and rank two since the exponent vector is nonzero isotropic.

The assertion follows also for any group containing such a subgroup. In the first case write $P=c\,p\,p^\flat$, using the pairing to identify vectors with functionals. Let $\pi x$ be the list of scalars $p^\flat R_i x$. By (1) we can add every exterior product of two of their linear combinations, of rank at most two. If the radical contains a vector of full type, one might have $\pi x=0$ for that particular $x$, because the readings themselves need not span $M$. Avoid this issue by including all readings $A R_i$ for $A\in\mathcal A$ from the beginning. This does not change the space (1), or $H_U$ for stable $U$. Then full type implies $\pi x\ne0$.

For the skew rank-two case let $\pi x$ instead record the images of $R_i x$ modulo $\ker P$, a list of vectors in a two-dimensional space with its nondegenerate alternating form induced by $P$. Available changes include the pullback of this alternating form by every single linear combination of the readings, again of rank at most two. Here a full $x$ gives a list spanning the plane. If $y$ has $\pi y$ not proportional to $\pi x$, some such change is nonzero on $x,y$. Indeed two linear maps $X,Y$ to a plane with $X$ onto and $X(t),Y(t)$ dependent for all $t$ must be proportional: use two inputs with independent $X$-images, their sum, then additions from $\ker X$. The proportionality assertion also follows immediately in the self-adjoint rank-one case from the available exterior products.

**Conclusion.** Under (4) we can arrange that the following holds. There is a subspace $R_0$ of codimension at most one in the radical every nonzero member of which has exceptional proper type. In particular, if there are no exceptional proper types and $n$ is even, we obtain a nonsingular form. If there are no exceptional proper types and $n$ is odd, we obtain a radical of dimension one.

Here are the details justifying the simultaneity. By (3) and Markov, with probability at least $3/4$ the number of projective radical lines of full type is bounded by a fixed constant. If the radical of dimension $d$ contains one full vector $x$, choose five readings on $x$ forming a basis, enlarging the family as above. Every vector in the radical with the identical five readings is full, and this gives at least $3^{d-25}$ distinct projective lines since no two such vectors are proportional. Thus on this event either there is no full vector or $d$ is bounded by an absolute constant $d_0$.

Now add a bounded number of independent random rank-at-most-two changes as just described, using uniformly random scalar coefficient lists at each step. Every new intermediate form remains uniform on the original affine space of forms. Whenever the radical contains a full vector and the projection of the radical has dimension at least two, there is a probability bounded below by an absolute positive constant that the chosen change is nonzero on two radical vectors. Indeed only four prescribed scalar readings of the random lists on these two vectors are needed in either case, and some choice works, so a lower bound is $3^{-4}$. Such a change increases rank by exactly two and leaves the new radical contained in the old one. For proof, a rank-two alternating addition nonzero on two radical vectors splits off their plane, and every old vector can be corrected by that plane to annihilate the two defining linear forms of the addition. The remaining form is the old form on a complement to the plane. Thus after at most $d_0$ successful steps we reach a form with no full radical vector or with radical projection of dimension at most one. The event of reaching such a stage within the fixed number of steps has probability bounded below independently of $n$. On the other hand the probability of *any* nonexceptional proper radical vector at *any* of these stages tends to zero by (3) and the union bound. Choose a successful stage free of those vectors. Take $R_0$ to be the entire radical if there is no full vector, and otherwise its intersection with $\ker\pi$. This proves the conclusion without using an infinite-field genericity argument.

## 3. A sharper full-vector test

Let $\mathcal D$ be the space of symmetric operators commuting with $\mathcal A$. For $F\in\mathcal D$ define
$$
 H(F)=\{x\in H:\text{there exists }y\in H,\ R_i y=F R_i x\ \forall i\},
 \qquad q_F(x)=C(x,y)\quad(x\in H(F)).
$$
The vector $y$, denoted $Fx$, is unique by injectivity. The function $q_F$ is quadratic. For full $x$, the exact annihilator of the available row changes consists of the $Fx$ so defined, by the calculation in §1 and its immediate converse. Moreover distinct such $F$ give distinct $y$ since $x$ is full. With $\omega$ a primitive complex cube root, an upper bound for the expected number of full radical lines is
$$
                   \frac1{2\cdot3^n}
                      \sum_{F\in\mathcal D}\sum_{x\in H(F)}
                                      \omega^{q_F(x)} .                \tag{5}
$$
For each full $x$ this is character orthogonality on the annihilator of a row, with the factor $1/2$ converting vectors to lines. Including the other $x$ is a valid upper bound: their individual sums over $F$ also vanish or are nonnegative, since the allowed $F$ form a subspace for fixed $x$. A summand for $F$ in (5), before the factor $1/2$, has absolute value at most
$$
                      3^{-\operatorname{codim} H(F)
                               -\operatorname{rank}(q_F)/2}.           \tag{6}
$$
This is the elementary Gauss sum bound, with rank meaning the rank of the polar form.

For example for $V,B,P$ the symmetric commutant of the line group is $\langle1,N\rangle$ with $N=z z^\flat$. For $V$ commute with the three rotation differences minus their inverses. For $B,P$ use the single length-five block $g$ of order nine and an augmentation rotation; the centralizer of $g$ consists of polynomials in $g-1$, and imposing the latter commutation and symmetry leaves $1,(g-1)^4$. See also the elementary routine below. In these three groups full type is equivalent to a nonzero pole among the enlarged readings: a vector with a pole generates $M$ under the rotations for $V$, or by the length-five block for the other two. If $n$ is even, a singular radical containing a full vector thus gives at least three full projective lines. Unless $N$ lies in $\mathcal D$, (5) is at most $3/2$. If it does and either $H(N)\ne H$ or $q_N$ is nonzero, (5) is at most $5/2$: for a nonzero quadratic form the real part of its normalized Gauss sum is at most $1/3$ (zero in odd rank), and otherwise use codimension one. Thus, under (4), in all these cases **every** radical vector can be confined to the proper exceptional types.

If $N$ lifts to all $H$ and $q_N=0$, it is self-adjoint for every form under consideration, by polarization. On $H/\ker N$ the formula $C(x,Ny)$ defines an alternating form, and additions of (1) with $A=1$ give every alternating form there, since $N$ has rank one on the coefficient module. If the quotient has even dimension, the probability this induced form is nonsingular is bounded below uniformly: for a space of dimension $2r$ the probability equals $\prod_{j=1}^r(1-3^{1-2j})$, by counting symplectic bases or eliminating a pair successively. Then all radical vectors lie in $\ker N$ and have proper type. In the remaining odd-rank case §2 still applies. The possible one-dimensional excess is real in abstract linear algebra: on an odd number of free copies of the two-step indecomposable module for $\mathbf F_3[N]/N^2$, a self-adjoint $N$ can force an odd induced alternating block.

A reproducible check of the small centralizer calculation uses just the $25$ entries of a matrix $Y$. Over $\mathbf F_3$ impose $Y^t\beta=\beta Y$ and $Yg=gY$ for the chosen generators. In the unadjusted $h,e_1,e_2,e_3,z$ basis of fano-independent use $\beta(h,h)=2$, $\beta(h,z)=1$, $\beta(e_i,e_i)=2$ and other entries zero up to symmetry. For $V$ use the three axis rotations. For $B$ take $r_{(1,0,0)}p$ and $r_{(1,-1,0)}$ and for $P$ add $p$, the coordinate cycle. A rotation $r_a$ sends $h$ to $h-a-(a\cdot a)z$, $e$ to $e-(a\cdot e)z$ and fixes $z$. In all three cases the coefficient matrix on the entries has rank $23$, and the two displayed operators are solutions.

## 4. Simultaneous second-digit tests

Now assume the joint image is $S\times\langle\chi\rangle$ for a nontrivial line 3-group $S$ and independent negative sign. Write $L_0$ for the joint field, $M=J[\lambda]$ and use $T=\chi T_3(J)$ as in fano-fixed-block. The algebra $\mathcal A$ is generated by $S$ and the original first digits over $L_0$. It is closed under adjoint. The two grade algebras are independent copies by the central negative involution.

The gauge of fano-neighbor §1 can be imposed **simultaneously on every stable submodule**, whether isotropic or not. Indeed let $\mathscr F$ be the span of the first digits on $G_{L_0}$, which is stable under the signed adjoint action of the group by conjugation with the residual matrices. Use a basis of the lattice with integral Gram matrix over $\mathbf Z_3$. Modulo $\lambda^2$ write the action as $(1+\lambda f_g)\rho(g)$ times the coefficient conjugation as usual, using the constant subring $\mathbf F_3$. The cocycle of the self-adjoint $f_g$ modulo $\mathscr F$ inflates from the joint group, so it is a coboundary by the central negative sign. Changing lifts by the corresponding first-order isometry gives $f_g\in\mathscr F$ everywhere. A further scalar twist causes no difficulty since the unital algebra contains scalars. In particular any $\mathcal A$-submodule $U$ has a basis lifted by ordinary integral coordinate representatives in this new basis with first-digit stability as in fano-fixed-block §1.

For $\gamma\in G_{L_0}$ write
$$
           \rho_T(\gamma)=1+\lambda\tilde f_\gamma
                                +\lambda^2 D_\gamma\bmod\lambda^3,
$$
where the tilde on the first digit means integral representatives in $\mathbf Z_3$. The second digit modulo $\lambda$ is unambiguous since changing such a representative costs $\lambda\cdot3$. The maps $b_U(\gamma)$ of fano-fixed-block §2 are exactly $D_\gamma|_U\bmod U$, since lifts of vectors and ordinary basis changes use $\mathbf Z_3$ coordinates. Call a proper nonzero $\mathcal A$-submodule exceptional if it is also preserved by every $D_\gamma$. The property is independent of scalar twisting because twisting changes that digit by a scalar and a multiple of the first digit. There are no exceptions if the two successive digits together with $S$ act irreducibly.

The argument of fano-fixed-block applies to *all* stable submodules here. The proof of (1) there needs only that $U$ be orthogonal to $U^\perp$, and the subgroup $W$ of the two-layer kernel, the probe formula (3) and the PT argument use no isotropy of $U$. Pair the submodules $U$ and $U^\perp$, now with no required inclusion. Prepare an arbitrarily large rank as there for every nonexceptional $U$ simultaneously. One can use a fixed protected set $\Sigma$ containing all previous places and the initial split scalar inertia prime, and arbitrarily many additional inert line-identity primes. Call their total number $m$, including the auxiliary PT primes. The ranks on all nonexceptional pairs tend to infinity. The witness subspaces may be taken with zero values at $\Sigma$.

Write $A,B$ for the positive and negative first Selmers. During these inert additions $A$ can only decrease, and $\dim B=5m+O(1)$ by the standard Euler difference: at each such place the positive local condition changes from full unramified of dimension five to zero and the negative goes from zero to full. For any stable $U$ we have
$$
 \dim B_U\le m\dim U+O(1),\qquad
 B_U=B\cap\operatorname{im} H^1(k,U\chi).
$$
Indeed after removing the new residue coordinates the class is unramified off the fixed old set, and inclusion of $U\chi$ into $M\chi$ is injective on these new inertia readings. The same formula applies to $U^\perp$. All constants are uniform in $m$.

## 5. A universal gauge for the opposite pairing

This step spends a fixed amount of simultaneous growth. In particular it does not assert that the positive pairing is already in its intended final form.

Use the zero-input singular growth of fano-higher §2.1 and fano-interpolation §12, increasing both Selmers by $5r$ with $r$ a fixed sufficiently large multiple of three. Choose the parity of $r$ if necessary. The construction uses scalar effective blocks, no irreducibility anywhere. It gives $r$ independent free copies of $M$ in each grade. At the chosen original effective vertices the equal residues on their physical duplicates can be prescribed freely on the new kernel vectors in $M^r$. Use for the dummy digit-one columns the protected old split inertia. The witnesses from §4 vanish there. Since all actual columns used in this growth are zero or the indicated inertia evaluations, each old witness remains the same global cocycle with zero localization at the newly used places. In particular the witness ranks are unchanged by the local formula (1) of fano-fixed-block. The number of actual sites can be bounded independently of $m$, since this is the scalar zero-input system with fixed $r$. The dimension bounds in §4 thus persist.

Take generators $g_1,\ldots,g_d$ of $S$ with $d\le r$, arbitrary lifts $\gamma_i$ of positive sign, and the distinguished tame inertias $\tau_1,\ldots,\tau_d$ of $d$ of the new positive free packets. Choose a single additional prime $q_0$ of Frobenius
$$
                  \sigma\prod_{i=1}^d[\gamma_i,\tau_i],
                                                               \tag{7}
$$
where $\sigma$ is an involution lifting the pure negative sign in a finite quotient carrying the joint action, all positive Selmer cocycles and the protected elementary ray data. The extra kernel can be taken to be a 3-group, so this is possible. The displayed element is negative on the sign and trivial on the lines. Its elementary ray class is trivial since the first factor has order two and the others are commutators. Thus choose the scalar ramification just at this one prime modulo cubes, unchanged at all the old sites.

The reading of (7) on $A$ is onto
$$
              IM=\sum_i(g_i-1)M=(M^S)^\perp .
$$
The involution reads zero as it acts trivially in the positive grade. The commutator gives $(g_i-1)$ on the indicated free input, independently. This proves both inclusion and surjectivity. Write $s=\dim M^S$. Hence after ramification the new positive Selmer is the kernel of a map of rank $5-s$, while the negative grows by exactly $s$ by the Euler difference, containing every old negative cocycle. The new negative torsion Kummers have $q_0$ inertia precisely $M^S$ by scalar ramification, whereas every former negative class is unramified and indeed locally zero at $q_0$. Thus
$$
       B_{\rm new}=B_{\rm before\ }q_0\ \oplus\ T_{\rm new}
$$
as vector spaces of global classes. Use $H=B_{\rm before\ }q_0$ as the complement. On this **actual** complement all readings at $\tau_0$, the new normalized tame inertia at $q_0$, vanish, and $f(\tau_0)=1$. The positive classes have zero reading there automatically. This is a global gauge. Unlike a local-space gauge, it requires no ability to project arbitrarily to the socle using the first-digit algebra.

On $H$ take the readings $R_i$ to be all scalar evaluations of the restriction to $G_{L_0}$ (a finite basis suffices). They are jointly injective by the central sign and inflation–restriction. For the same reason on $M/U$ their common inverse image of $U$ equals $H\cap B_U$. There is no adjusted-evaluation loss now, since $R_{\tau_0}=0$ on $H$. Thus
$$
    n=\dim H=5m+O(1),\qquad
    \dim H_U+\dim H_{U^\perp}-n=O(1)
$$
where only an upper bound in the last relation is needed. The witness ranks are unchanged because $q_0$ is inert and the previous negative classes have zero localization there.

## 6. Making the perturbations available without losing the rank tests

First prepare arbitrary marker readings of the form $A R_i$ on $H$ in the negative grade, zero on the positive grade. It is enough to use bases and their linear combinations. The word readers of fano-higher §2.2 and fano-interpolation §§6,12 suffice. Indeed their only algebraic input for one reader is the desired coefficient in the joint algebra, here $(0,A)$, since the two copies are independent. The original term $R_{\tau_0}$ vanishes on all these classes. Use an invertible word path with zero effective old correction. Each old class has a unique continuation with its previous old coordinates, hence still zero at $\tau_0$. Its new readings are the residues at the designated actual sites, on the continued representatives. Since old torsion is continued to fresh torsion, this gives the same normalized complements. We retain the original notation $H,R_i$ as coordinates, rather than redefining them using all new Galois elements.

For rank preservation, take three identical copies of the **entire** marker operation in one selection. Use identical types and identical effective constant matrices, with zero cross blocks of the balanced matrix $P^0$ between copies. Take the same self colors at corresponding actual sites using the finite-color argument of fano-interpolation §5, and identical readings on the second-digit characters, including them in the original scalar data. This is possible because the characters $b_U|_{G_{L_0}}$ are additive and unramified away from finitely many old primes. All three copies give identical residue vectors for each continued class, since the full effective old correction is zero and the actual matrices are block diagonal in these copies.

For a witness in $B_U$ all the new residues still lie in $U$. Indeed the regular matrices and digits preserve it, so the inverse preserves it too; every corresponding corestriction of sources still has values in $U\chi$. Its old coordinates are unchanged even in the smaller module: the zero effective output calculation uses exactly the same word path, restricted to $U$, with invertible auxiliary blocks and zero output. One can also see this last point from the formula for the old correction as an actual sum of source columns: the three copies give three identical terms, also on the submodule. Apply the same argument to the witness in $B_{U^\perp}$.

At a fresh line-split site the local fixed entry is again the pairing of $b_U(\operatorname{Fr})m$ with the opposite residue $e$, as in fano-fixed-block (3). To check this for positive sign, use the torsion point $m/\lambda$ and its lift $m/\lambda^3$ as there. The local first Kummer is transverse to the unramified group by scalar inertia, so represents the required class once its residue agrees. The submodule inclusion on cohomology is injective locally since all coefficients are constant there. Modulo the two-layer lift of $U$, the remaining class is unramified with the stated second digit; the scalar unit correction acts only on $U$ at this precision. Hence the three new local contributions cancel. At old places (1) of fano-fixed-block gives the same entries as before. This proves (4) of §2 for the pairing at the end of the preparation, on the **old-coordinate** $H$ and all nonexceptional proper types.

For the last operation use the terminal construction of fano-middle-interpolation §7, now over $L_0$ itself. Take a product $c$ of commutators of the marker inertias and their products. These are all commutators inside $G_{L_0}$. Consequently $c$ kills every scalar character upstairs, both Selmer readings, and the additive first digit. Take a large multiple of three of effective columns of type $\tau_0$ with zero constant block. Their digit is one, giving an invertible system with zero old correction. In its physical realization use Frobenius $\tau_0$ for all actual columns of this type, $1$ for the zero columns, and at the two copies of one original effective vertex replace $\tau_0$ by $\tau_0 c$ on the finite cochain data. This does not change the scalar readings or the first digit. Treat this modified pair as a separate self-color type. The Chebotarev specification is compatible with the scalar construction: earlier new scalar sources have independent private inertia outside the prescribed finite cochain data. These operations keep the previous normalized cocycles literally, because they vanish on every actual indicated Frobenius. Dimensions are unchanged.

The primary variation formula of fano-higher §6 now gives, up to a fixed nonzero multiplier, the primitive reading on $c$: the number of $\tau_0$ columns before the replacement is divisible by three, and the modified contribution has multiplier two. Since the primitive on a commutator inside $G_{L_0}$ reads the alternating product of the two input values, this realizes every element of (1), with **zero change at this terminal step on the positive side**. No assumption on the shape of the full local-space gauge is needed. All selections were made in finite groups and the additive span in (1) is physically available, so the random arguments above are existence arguments for allowable twists.

Consequently, for every nontrivial pure 3-group $S$ with independent sign and under the stated interpolation inputs, the opposite primary radical modulo torsion can be confined to the proper submodules stable under both digits, **up to at most one residual dimension**, in the precise sense of §2. In the even case with no such submodules the opposite form is nonsingular modulo torsion. For $V,B,P$ the extra tests of §3 remove that last dimension except in the indicated odd-rank, lifted-symmetry case. This is a statement about the opposite pairing, not yet a proof of the required positive pairing or of the Kummer conclusion.

## 7. What this does and does not give in coupled sign cases

The finite argument, including (3)–(6), applies in each grade to any group and to any available operators and jointly injective readings with (1). If perturbations in the two grades are coupled but the marginal distributions are uniform on each grade's space (1), the same union bounds apply without independence. For example with no proper exceptions on either side and nonscalar terms in (5) tending to zero, two even-dimensional nonsingular targets cost at most $2\cdot(3/2)/4+o(1)<1$ in total. But the unlimited-rank probes, central-sign gauge, and pure one-grade readings in §§4–6 used the independent sign. In particular the gauge proof cannot use (7) with trivial line action if every negative involution acts nontrivially on the lines.


## 8. Removing the last direction for $V,B,P$

For these three groups the pole rank in §3 can be arranged even **at the same time as** the parity of $n$, so that with even $n$ the entire opposite radical modulo torsion is contained in the union of the exceptional proper submodules. No condition on the projected middle first-digit algebra is needed.

Indeed all three groups contain a rotation $g$ of nonzero dot square. Its difference $g-1$ has rank two, with kernel of dimension three contained in $z^\perp$. In §5 first choose the parity of the sufficiently large multiple $r$ of three in the free growth so that the resulting dimension of the space of pole characters of $B$ is even. That dimension increases by precisely $r$. If needed, include one extra singular block of the construction in fano-interpolation §12 with zero effective input, acting as $g-1$ on the opposite grade and identity on the positive grade, using the independent sign to separate them. This needs only constant group algebra blocks. The off-diagonal paired construction and the transpose create exactly three additional classes in each grade, and the new negative parameters belong to $\ker(g-1)$. Thus this operation changes the parity of $n$ without changing the pole rank. The block can be used simultaneously with the free growth and only changes the dimension estimates by a fixed amount.

All auxiliary matrices preserve $z^\perp$ whenever $N=z z^\flat$ commutes with the algebra, the only case in §3 requiring the pole count. The zero-input constant singular calculation has its nonfree auxiliary coordinates determined by invertible blocks. In passing to the quotient by $z^\perp$ these remain invertible by the finite-dimensional invariant-subspace argument. Old classes with zero pole thus have a continuation of zero pole, and a homogeneous new class from the stated kernel has zero pole. Conversely if any new class has zero pole, all its new residues have zero pole. Subtracting the actual scalar sources for these residues then leaves an old class of zero pole, and the homogeneous free parameters for a difference of such continuations have zero pole at the designated original coordinates. The free $M$ parameters permit arbitrary independent pole residues, while $\ker(g-1)$ contributes none. This proves the count. The old-witness argument of §5 still applies, using the same original zero or scalar-inertia types.

The space $H$ after the inert gauge is precisely this previous negative Selmer. In the last case of §3 the rank of $N$ on $H$ whenever it lifts is the pole rank: the list of readings records every homomorphism on $G_{L_0}$, and a pole class inflated from the joint group in the negative sign is zero by the central sign. The even-rank argument of §3 now applies. In its other cases the expectation is already strictly below three full lines and no such parity condition was needed. Thus in every case with $n$ even a simultaneous successful selection exists.
