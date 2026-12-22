# A bounded exponent by walking along the grid neighbors

Proof draft for audit. Read with fano-neighbor, fano-fixed-block, fano-interpolation, fano-middle-interpolation and fano-grid-third. This result concerns the full three-rotation group with independent sign and full middle algebra in the last difficult case. It deliberately drops the requirement of a zero marked primary row. It supplies an exponent bound, **not** a proof of Kummer membership.

## 1. Setup and output

Write $K=k(\mu_3)$ and $L$ for the field of the sign and all the lines. Use the full joint group $V\times\langle\chi\rangle$ with $V=\mathbf F_3^3$, and write $a$ for the rotation characters. The old twist and all subsequent changes are as in fano-ambient. Assume as usual finiteness of the three-primary Tate–Shafarevich groups. All the isogenous varieties carry the transported CM and polarizations. We use the original neighbor $J_1=J'$ and the second neighbor $J_2=J''$ of fano-grid-third. We assume
* $B=\theta=0$ in the first neighbor, and coordinates with the second digit from $v$ to $E$ zero;
* the middle algebra on $E$ over $G_L$ is $\operatorname{End}(E)$.

We may extend the ground field by degree prime to three preserving all these hypotheses. In particular arrange that all places in a fixed old set containing the archimedean, bad and ramified places, those above three and all previously chosen scalar supports split on $\chi$. Use a quadratic extension with the corresponding local square classes, disjoint from a fixed finite field of action data by requiring ramification at a fresh prime. At good additional places all isogeny indices in use are zero. Also include a good sign-and-line split scalar support place as in fano-interpolation. Impose the simultaneous local Kummer conditions of the initial twist before doing this.

**Claim.** At a finite distance $j\ge 2$ on the chain below, one can arrange on $J_j$ that one first-isogeny pairing modulo the ordinary torsion Kummers have zero radical and the opposite one have radical dimension at most one. All new scalar supports fix a line, and the old local cube classes are retained. It follows that both original three-primary Tate–Shafarevich groups are killed by $3^{j+1}$.

This last assertion is elementary. On the finite groups $A,B$ for the chosen lattice let the opposite maps be $f,g$, with $fg=gf=3$, adjoint up to sign. The zero radical hypothesis on $\ker g$ follows from the Selmer assertion by passage to the finite groups. Therefore $B=\ker g\oplus fA$. Since $f(A[3])\subset fA\cap\ker g$, one has $\ker f=A[3]$. The radical on $\ker f$ is precisely $A[3]\cap gB=A[3]\cap 3A$, of dimension at most one. The alternating perfect form on $A$ gives paired elementary divisors, so this dimension is even. Thus $3A=0$ and $3B=0$ too. Across one neighboring step multiplication by $\lambda$ maps the old lattice integrally to the new and conversely. The composite is $-3$ after interchanging signs. Hence we lose at most a factor three in exponent per step. The result travels back through both earlier neighbors as well. This argument requires control of **both** signs.

In using this bound as part of another construction one has to keep the finite first-isogeny data at the selected lattice during any further changes of twist. The bound is not asserted uniformly over arbitrary scalar twists.

## 2. The possible lattices

Write $T_i=\chi T_3(J_i)$ and use integral hyperbolic lifts $H,Z$ for the two outside coordinates, with orthogonal middle $E$ of dimension three. At $i=2$ these vectors are $\lambda u,\lambda^{-1} v$. Subsequently the forward step means
$$
                     H\longmapsto \lambda H,\qquad
                     Z\longmapsto \lambda^{-1} Z .
$$

In each use the first digits preserve $Z$ on the full group, so the new lattice is admissible by fano-neighbor §1. Denote $U=\langle H,Z\rangle$. The residual representation is
$$
                M_i=J_i[\lambda]=E\oplus\chi^i U,
$$
with $E$ trivial. At the old twist attach to the lattices the integer height $h_i$ of fano-neighbor §4. Thus $h_i-h_{i+1}$ is the difference of the local isogeny indices, summed over the original old places, for the maps of $J_i$ and $J_{i+1}$ to the common quotient. These are finite-lattice heights prior to the subsequent twists. They have finite range by finiteness of the isogeny class over the fixed number field. The search will walk forward only on a **strict decrease** of this integer.

Here and below first digits refer to matrices over $G_K$, with semilinear continuation as in fano-neighbor. In sign-compatible lifts a first digit is of sign $\chi$ between equal residual signs and of sign one between opposite signs. At every step the first digit preserves $H$, acts on it by $c$, and has middle diagonal block $A$. At even steps there may initially be a mixed block from $Z$ to $E$, with its adjoint from $E$ to $H$. Either:
1. this is removable by a fixed change $Z\mapsto Z+w+tH$ for $w\in E$, with $t$ chosen for isotropy and the corresponding correction of the middle by $H$, or
2. we stop here and use §7.

Indeed the condition for removal is that the mixed block on $G_L$ be $-(A-c)w$ for a fixed $w$. It then holds on $G_K$ since these are negative-sign characters and all line characters are positive. The correction is an integral isometry fixing $H$ and keeping the preceding lattice unchanged. Use the corrected coordinates thereafter, possibly changing the first coefficient from $Z$ to $H$.

In all other cases the first digits are block diagonal between $E$ and $U$, with outside block
$$
                       c I+\theta_i\,H Z^* ,                           \tag{1}
$$
where $Z^*$ means the $Z$ coordinate. If $\theta_i\ne0$, stop and use §7. If $\theta_i=0$ the two second-digit columns $b_H,b_Z$ from the plane to $E$ are characters, of ordinary sign at even steps and negative sign at odd steps. At $i=2$ they are $-a$ and $k$ of fano-grid-reciprocity. The formula $b_H=-a$ at $i=2$ is unchanged even if $\theta_2\ne0$. At every later step $b_H=0$. The transition rules follow by rescaling the two columns. In particular the next mixed first digit from $Z$ to $E$ is the current $b_Z$, and the reverse mixed block is determined by adjunction. There is no second-order off-diagonal term on the plane when the first block is scalar, by isotropy of each column. This suffices for residual splitting at the next step. The middle action $A$ in the quotient by $H$ is unchanged. The new $b_H$ vanishes since this column is multiplied by $\lambda$ during the step and previously had no mixed first digit. These calculations can be made with an involution acting on the lifts by the residual signs and conjugation, using the finite-quotient averaging of fano-pointed-middle §2.

For $\theta_i=0$ the decision rule is as follows.
* At an even step with $b_Z\ne0$, stop. The fixed ranks of §5 apply.
* In every remaining case stop if $h_i\le h_{i+1}$. Otherwise take the forward step.

In particular every odd step is reached from an even step with $b_Z=0$, explaining why the removable-block alternative is needed only on the even steps. Every step after $i=2$ satisfies $h_i<h_{i-1}$. Finiteness of the height range forces termination.

Once the step is known we may replace the field by an arbitrarily large extension of degree prime to three splitting completely at the old places and disjoint from all the needed finite data. For instance impose a totally ramified auxiliary prime of degree five outside that data, together with the desired local splitting, by weak approximation on the defining polynomial. We use degree at least five. This repeats every original local space a fixed number of times. All height equalities, inequalities and the group-action data used at this step persist. New good places outside the old set contribute zero to the indices, even if ramified in the extension.

## 3. The two scalar projections and the old local form

We call the grade in which the plane has character $\chi$ the mobile grade. This is negative at the even steps and positive at odd steps. In the other grade, the test grade, the plane is trivial. All original old places are split on the sign. After choosing the same local sign identifications throughout, put
$$
            W_*=\bigoplus_{\text{old }w}H^1(k_w,\mu_3).
$$
Use the alternating scalar local cup form there. Denote by $\mathcal L$ the sum of the mobile local Kummer conditions in $(U\oplus E)\otimes W_*$. It is Lagrangian for the tensor of the coefficient pairing and local cup, by duality and the local sign splitting. Write
$$
       F_*=\mathcal L\cap (U\otimes W_*),\qquad
       P_*=\operatorname{pr}_{U}\mathcal L.
$$
These are exact annihilators inside $U\otimes W_*$, and $F_*\subset P_*$.

Choose as many extra inert scalar ramification sites with identity or axis line action as needed, outside the original old places. Every added site fixes a line. The test choices always permit inverse pairs with prescribed old ray classes, and the scalar can be a local cube at the old places. In the block diagonal setting (1), at an inert ramified site the local Kummer condition is full on the negative-character coordinates and zero on the trivial-character coordinates. For odd steps this uses the **absence of both mixed first digits**, including at axial elements. In fact scalar inertia makes all rational primary torsion lie in the first layer, and the kernel graph has unramified component in the other sign given by the mixed columns, as in fano-middle-interpolation §4. At even steps all five coordinates have the same sign, so the assertion applies even to the exceptional mixed case of §2.

Kill every ordinary scalar character unramified off the original old places and vanishing at all the new inert sites **apart from one gauge**. Use identity-line Frobenii to cut to inflations and the three axes to kill those. Equivalently test the finite elementary character space by lifts of these Frobenii of negative sign and use inverse pairs on the combined data. The gauge is a separate identity-line inert place of trivial ray class with two-power Frobenius on the finite old data. Thus:
* Every coordinate with trivial coefficient and zero local condition at all inert sites vanishes globally, before the split operations.
* For scalar characters with coefficient $\mu_3$ unramified off the old and inert sets we can prescribe all original old values and require zero gauge value. The dual obstruction is an ordinary character unramified outside the original places and gauge, zero at all other inert sites. At the gauge such a character is necessarily unramified since it is ordinary and the sign is negative. It is zero by the cuts.
* Each extra inert site increases the dimension of this scalar space by one after the cuts, by the same duality or Euler's formula. Single additional identity sites with trivial ray can be used for parity.

Normalize each grade by zero gauge inertia, splitting off exactly the usual torsion Kummers. Let $W$ be the scalar space of the second bullet, and choose a splitting $W=W_*\oplus W_0$ of localization at the original old places. Write $m=\dim W_0$. In the mobile Selmer gauge complement $\Sigma$, write $F$ for the pure plane classes and $P$ for the plane projection. At all even steps before further operations,
$$
       F=F_*\oplus(U\otimes W_0),\qquad
       P=P_*\oplus(U\otimes W_0).                                    \tag{2}
$$
Indeed each local plane assignment in $P_*$ can be completed at the original old places by a middle assignment, and each of its middle coordinates has the same scalar freedom. The entire test grade has already vanished at even steps.

At odd steps we have the same $F$, but the projection is initially just $F$, since ordinary middle characters have been killed. The next section supplies the rest of $P$. The test grade has only negative-character middle coordinates.

## 4. Supplying the whole middle at odd steps

This step occurs only if (1) holds. Apply fano-interpolation §§12–13 over $L$, using sign and the middle algebra to isolate the literal mobile middle block. Indeed the sign projectors distinguish the two middle copies. On diagonal pieces, the full middle algebra and the scalar algebra are disjoint simple factors. To get the middle projector lift the indicated diagonal components and square, killing any strictly upper triangular remainder on the plane. Arbitrary middle maps now follow. These same projectors can be used for later invertible word observations.

Take the matrix of fano-interpolation (10), with test inputs only on its upper half. Take $D_{\rm mob}$ the identity off the middle and zero on every mobile middle coordinate, and $D_{\rm test}$ the identity. Use enough upper types $h$ for their adjusted output columns $\widehat Z_h$ to span all possible middle outputs. In the singular equations (9) of that note the upper mobile middle unknowns are free, the upper mobile plane unknowns zero, and the lower unknowns solved uniquely in the mobile system. The mobile output $z$ is thus arbitrary in the displayed middle span. In the test system the upper unknowns vanish and $z=0$, with a solvability condition on the upper right side and possibly free lower entries. No inversion of the singular block is used.

For any admissible plane projection of (2), choose a local Kummer completion $y$ in the mobile middle at the original places. At the inert sites use zero middle values, and likewise at any added good places of localization, where the given plane characters are unramified. We claim this middle assignment belongs to
$$
    \operatorname{loc} H_{\rm mob,E}+
                \sum_h \operatorname{im}(\widehat Z_{h,\rm mob}|_E),
                                                                    \tag{3}
$$
where $H_{\rm mob,E}$ is the entire global middle space unramified outside the localization set **before** this operation, with no local Kummer constraints. Indeed the annihilator in local duality is the global test middle space annihilated by all adjusted readings. These are just the torsion Kummers in the test middle. To verify this, restrict to $G_L$ where the readings take place. The adjusted-reading equalities force a cocycle there of the form $A_g e$ for some $e\in E$. These are exactly the restrictions of the test torsion Kummers, since the full first digit has no mixed columns. Subtract the matching one: the remaining inflation has negative sign and is zero by the independent sign. This is also the adjusted-reading criterion in fano-interpolation §7.

The assignment annihilates these pure-middle Kummers by the local Kummer orthogonality of its chosen completion. This proves (3). Choose the global middle parameter and the upper free entries in the displayed system accordingly. In particular the continued gauge complement surjects onto the prescribed $P$ on **old scalar projections**.

Here and subsequently the old projection subtracts the new global source characters, multiplied by their actual residues. For the plane these sources operate coordinatewise by the same subtraction in any pair of scalar coordinates of the same sign, whether or not their residues arose from equations coupled at the new primes. Thus any linear relation on actual scalar character coordinates also holds on old projections. Conversely a continuation of an old pure plane member uses no middle coordinates: choose zero old middle input, zero free middle entries, and use the block diagonal character of all physical matrices and group operators. The upper plane output is zero, and the homogeneous plane equations with zero old inputs are invertible. Consequently the old pure plane parameters are still exactly $F$. A zero-output observation subsequently preserves these conclusions. At an even step no singular operation is needed. These arguments permit all scalar variations below to be made on the coordinates of (2), regardless of extra readings at the new auxiliary places.

Later we use arbitrary alternating changes on the quotient of $\Sigma$ by its pure plane part, by private middle readings. At the odd steps this requires that no positive middle inflation occur. Such an inflation would be $X a$ and still has zero reading at every retained inert axis by the block diagonal first digit, so $X=0$. At even steps and in the test middle of the odd steps the middle coefficient has negative sign and no such inflation exists. Thus adjusted readings over $L$ are faithful on the required middle images, since the gauge has been subtracted. The test plane at the odd steps remains zero throughout: the old test plane had zero values at the inert sites, and its new upper entries vanish, with no free lower plane coordinates or mixed inputs.

At odd steps add a free middle growth pair as in fano-interpolation §13 if necessary to give the test grade even dimension. This keeps (2). There is no parity requirement on the mobile grade in that operation, since the completion below will give corank at most one there.

## 5. Fixed ranks and scalar-plane variations

Use ordinary terminal commutator variations with the gauge place, as in fano-middle-interpolation §7, on the two residual modules, which split over $K$. Their first digits are additive over $K$ and $V$ is abelian. Hence the terminal Frobenii split all the lines and agree with gauge inertia on every first digit and normalized residual cocycle. The terminal switch preserves these cocycles and dimensions. A pair of evaluations on elements of $G_K$ adds the alternating contraction by the residual coefficient form.

In particular use the sign-negative scalar evaluations to vary the form on $\Sigma$ by every
$$
      \omega\otimes\beta_U\quad\text{on } P,\qquad
                     \omega\in\bigwedge^2 W^\vee .                  \tag{4}
$$
The phrase “on $P$” means pulling back by the old plane projection. An element of $W$ is a character on the sign field and the simultaneous evaluations over that field span the dual of any chosen finite list of such characters modulo their relations. By §4 the functionals through old projection are among them. In the even case these elements might also vary the middle pairing. They cause no mixed variation in (1), since plane and middle are orthogonal. A pure middle variation can be made at will after this choice by the two recorded middle elements of §4. At odd steps the mobile middle variation and the test middle variation can be chosen independently since both literal middle blocks are available separately. In (1) the recorded middle readings have no plane effect. As in fano-interpolation §12, choose the required triangular observations in advance, using a separate output on every coordinate to be read. The commutators realize elementary wedges of these readings. No assertion that the old pairing is unchanged during the preparation is necessary.

For a line $l$ in $U$ write $F_l=\{r:r\,l\subset F\}$ and $Q_l=\beta(l,P)\subset W$ with a generator understood. If $l$ is isotropic and stable under first digits, the fixed primary form on the pure $F_l$ block has radical of dimension
$$
        \dim Q_l+h_i-h_{\rm adj} ,                                   \tag{5}
$$
where the adjacent lattice is taken across $l$ ($i-1$ at $H$, $i+1$ at $Z$). To prove this, over a sign-split original place write $\ell_l$ for the dimension of the isogeny Kummer group of the quotient by $l$, and $\ell_{\rm adj}$ for that of the map of the neighboring lattice to the common quotient. These dimensions refer to the line kernels. The local annihilator relation implies
$$
 \dim F_l=m+\sum\ell_l,\qquad
 \dim Q_l=m+\dim W_*-\sum\ell_l.
$$
By the product formula for local cohomology, $\dim W_*$ is twice the number of original places with the archimedean ones counted: at each finite place away from three the dimension is two, each place above three has the additional local degree, and each complex place contributes zero. Therefore the difference is $2\Delta_l$ for $\Delta_l=\sum(\ell_l-1)$. By fano-neighbor §3 the local fixed pairing is the pullback of a nondegenerate alternating form on the quotient of dimension
$$
                   \ell_l+\ell_{\rm adj}-\dim H^1(k_w,\mu_3).
$$
All old pure assignments are attained by (2). Inert added places and new split scalar supports contribute zero since the pulled-back line condition has dimension at most one there and the local form is alternating. Good unramified places also give zero. Thus the global rank is exactly $\Delta_l+\Delta_{\rm adj}$, and subtraction gives (5).

At even steps let $Y$ be the pure middle subspace. If $b_l\ne0$ for a line preserved by all first digits, the rank of $C(F_l,Y)$ grows without bound by choosing enough inert supports. Indeed the local entries against a middle character at a fresh inert prime $q$, with normalized scalar valuation one, are a fixed unit times
$$
             r(I_q)\,\beta_E\big(b_l(\mathrm{Fr}_q),y(I_q)\big).
$$
This is fano-fixed-block §§1,2, or the plane computation of fano-grid-reciprocity §3. The contribution of a global lift vanishes because the first digit preserves the line. It applies here with only the sign as required residual splitting field. One can take Frobenius either identity on lines if $b_l$ is nonzero over $G_L$, or on one of the three axes detecting its nonzero inflation. Use as many inverse pairs as desired. The pure middle and pure line residues at these primes can independently be prescribed with zero original old conditions up to bounded codimension by the fixed elementary ray group. We therefore get the claimed rank. This argument also works over the algebraic closure of the coefficient field, simultaneously for all lines, by repeating a finite spanning list of the ordinary character readings.

There is a preparation qualification in this last assertion. When it is used at an even step the first digits are block diagonal. There is no singular preparation. The only split operations needed are invertible middle observations and, if (1) is nonscalar, the nilpotent $Z\to H$ observation below. Choose their types killing the ordinary characters $b_H,b_Z$ whenever used, by taking the sign-negative projections of the types as in fano-grid-reciprocity §3. In this choice all the reading and generator data needed for these operations are sign-negative. The old localizations are retained. At the new split places the mixed columns through the second digit vanish, so they give no contribution to these fixed-rank tests. This proves the rank assertion on the prepared system, before the final commutator variations. It continues to hold under (4) and under pure middle variations.

## 6. Scalar case of (1) and the two-dimensional incidence argument

Suppose first $\theta_i=0$. We claim that for a suitable choice of parity of $m$, the full mobile form can have corank at most one. The test form can be made nonsingular independently: it is absent at an even step, and at an odd step we have the even dimension arranged at the end of §4 and arbitrary alternating changes by recorded middle observations.

**Reduction to an infinite field.** Consider the allowed additions (4) and independent elementary wedges on the middle quotient. The actual plane additions can first be made pure by canceling any accompanying middle-only changes. Each elementary variable in (4) has rank at most four, and each elementary middle wedge rank at most two. The Pfaffian of any even principal minor thus has degree at most two in each variable. To see the degree bound use a basis in the minor putting that variable's alternating matrix on at most four coordinates. Simultaneous change of basis multiplies the Pfaffian by a constant. A nonzero polynomial of these separate degrees cannot vanish everywhere over $\mathbf F_3$, by univariate interpolation successively. Thus every maximal rank achieved over the algebraic closure is also achieved over $\mathbf F_3$. We work over the closure until the end of the rank argument.

It suffices to ensure
$$
                        F\cap\operatorname{rad} C=0.                 \tag{6}
$$
Indeed, once this holds, split off a nondegenerate part of the restriction to $F$ and choose dual partners outside $F$ for its remaining isotropic kernel. The rest of the space then injects into the middle projection. The partners can be chosen first, since their mutual entries do not affect the nondegeneracy on the partners plus their kernel. Remaining vectors orthogonal to the kernel can be made orthogonal also to the partners by adding kernel vectors, without changing their mutual entries. Arbitrary changes of the residual alternating form are therefore possible by middle variations. These use no plane change and achieve corank at most one.

**Vectors of rank one.** For fixed $l$, a potential radical vector $r l$ must annihilate the preimage of $\ker[\beta(l,-):P\to Q_l]$, since (4) is zero there in its row. Call the space of such $r$ by $R_l\subset F_l$. On the remaining columns the variable part is exactly $\omega(r,-)|_{Q_l}$. Its rank as a function of $\omega$ is $\dim Q_l-\mathbf 1_{r\in Q_l}$ for $r\ne0$. Thus:
* When $\dim R_l<\dim Q_l$, a generic choice excludes all these vectors by counting the projective parameter $[r]$ of dimension $\dim R_l-1$. This works uniformly over a one-dimensional family of $l$ as soon as the gap is at least two. These are incidence-dimension bounds, using linear fibers in the space of alternating forms and the finite rank stratification.
* When $\dim R_l=\dim Q_l$ but $R_l\ne Q_l$, the subset in $Q_l$ has smaller parameter dimension and off that subset the rank is $\dim Q_l$, again sufficient for a fixed line.
* For equality of the spaces and even dimension, the generic row map is invertible by the leading determinant, since on that space all alternating forms are available.

For $H$, the first case applies. At $i=2$ use the unlimited rank against $Y$. At every later step use (5) and the strict decrease from $i-1$. For $Z$ use either the unlimited rank against $Y$ at an even step with $b_Z\ne0$, or the stopping condition $h_i\le h_{i+1}$ and (5). This leaves at worst the equality $R_Z=Q_Z$ with a parity requirement on $\dim Q_Z$. We can toggle this parity with an extra identity-line inert site of trivial ray class by (2). To handle the parity choices simultaneously see below.

For a nonisotropic line $l$ we have $F_l\subset Q_l$. Any strict inequality has gap at least five by repetition of the old spaces in (2), so this eliminates all such lines at once. Equality means that $P$ decomposes under the two orthogonal projections onto $l,l^\perp$ and its whole $l$ projection is already in $F$. This follows by subtracting the $l$ projection of any member of $P$. For any such line it suffices to give $F_l$ even dimension. The old dimension on this summand is always $\dim W_*/2$, since $P_*=F_*^\perp$ and their projected $l$ parts agree. Thus this is a single parity choice on $m$.

If infinitely many such equalities occur, two projections with nonorthogonal distinct lines generate the entire matrix algebra on $U$. Hence the invariant space $P$ has the form $U\otimes W_1$ for some $W_1\subset W$ and $F=P$ by the two line projections. In that case choose $\dim W_1$ even by the indicated parity and make the restriction on $F$ nonsingular directly: the leading term of the Pfaffian is nonzero by taking $\omega$ nonsingular on $W_1$.

There is no parity conflict with the possible $Z$ equality. Indeed if there is a nonisotropic equality on $l$, write
$$
              P=l A\oplus l^\perp B,\qquad
              F=l A\oplus l^\perp C,\qquad C\subset B .
$$
The splitting of $F$ follows from $l A\subset F$. Both coordinates of $Z$ in this decomposition are nonzero and $Z$ is isotropic. Therefore $F_Z=A\cap C$ and $Q_Z=A+B$ under the scalar identifications. The potential obstruction $Q_Z\subset F_Z$ implies $A=B=C$, exactly the case just handled. One can make the choice **before** observations: presence of a nonisotropic equality depends only on the original old spaces, and if none occurs use the parity giving $Q_Z$ even. The additional inert site preserves all required strict inequalities.

**Vectors of rank two.** For a vector $x=(r,s)\in F$ with $r,s$ independent, the variable row on $P$ has rank at least $\dim P-3$. Indeed on the whole $U\otimes W$ the values $\omega(r,-),\omega(s,-)$ can be any functionals subject to the three skew constraints, and then restrict to $P$. If $\dim P>\dim F$, the gap is at least five by repetition, so the incidence bound on $[x]\in\mathbf P(F)$ excludes every such vector generically. Likewise, if $C(F,Y)$ has rank at least three, any possible $x$ lies in the corresponding fixed left kernel and the same bound suffices. In particular this handles step two by $b_H=-a$.

Suppose then that $P=F$ and the unlimited rank is unavailable. Here $i>2$ and the required strict inequality on $H$ and weak inequality on $Z$ were both obtained from **internal** fixed ranks by (5). Therefore the rank-one proof applies also to the restriction of the alternating form to $F$, ignoring all other columns. The space $F$ has even dimension because $F_*=P_*$ is Lagrangian in $U\otimes W_*$, $\dim W_*$ is even, and (2) adds $2m$. Choose a generic maximal-rank restriction to $F$ with no rank-one radical vector.

If its radical is nonzero it has dimension at least two. For any pair $x,y$ of radical vectors every variation (4) vanishes on that pair. Otherwise the minor consisting of a nondegenerate part and the two vectors has Pfaffian with a nonzero linear coefficient, contradicting maximality. Take $x=(r,s)$ of rank two. Its row against $y$ vanishing for every $\omega$ implies both scalar coordinates of $y$ lie in $\langle r,s\rangle$, by taking one functional vanishing on $\langle r,s\rangle$ and one arbitrary in an elementary wedge. Thus if $y$ is independent from $x$, its matrix relative to $x$ is nonscalar and has an eigenvalue over the algebraic closure. Subtracting that multiple of $x$ from $y$ gives a nonzero rank-one radical vector, a contradiction. This proves (6) in the remaining case.

## 7. Two earlier stops

**Nonscalar (1).** Here $\theta_i\ne0$, and remains nonzero over $G_L$ by its sign. The word algebra on the mobile plane contains the literal nilpotent $Z\mapsto H$ by subtracting the scalar from a first digit after projecting off the middle. This projection and the appropriate grade projection are available by the same argument as in §4. The zero-output observation followed by the commutator with a scalar reading gives the independent extra variation $\omega_Z(s,s')$ on the $Z$ coordinates for arbitrary alternating $\omega_Z$ (see fano-grid-reciprocity §4). We can use all the old $s$ readings, since the source characters are sign-negative and there are no such inflations. Any accompanying middle-only change is canceled as above. These elementary additions have rank at most two.

The rank-one argument on $H$ still applies, since its fixed rank is adequate by strict decrease or the step-two second digit. For any $x=(r,s)$ with $s\ne0$ the variable row on $P$ has rank at least $\dim P-2$: the cross term in (4) gives arbitrary $H$ tests annihilating $s$ before restricting to $P$, and the extra form supplies the analogous $Z$ tests independently. Thus a gap from $P/F$ or the step-two fixed rank gives the same incidence result. In the remaining $P=F$ case the generic maximal-rank proof on $F$ itself is simpler. Two independent radical elements must have proportional $Z$ coordinates by the extra alternating variation on that projection, hence a nonzero combination on $H$, already excluded. The same parity and completion arguments finish this case.

**Nonremovable mixed digit at an even step.** The plane is no longer invariant, but $H$ still is. Initially the pure $H$ space and the $Z$ projection have the dimensions from §3 by the unrestricted negative-character coordinates after inert preparation. In particular the pure $H$ internal radical has dimension strictly less than the dimension of the $Z$ projection by (5) and strict descent. This step cannot be step two.

Here the word algebra contains literal $Z\to E$ blocks and all middle operators. For clarity, its filtration is $H\subset H^\perp\subset M_i$. On the quotient by $H$, the extension of the scalar factor by $E$ cannot split: splitting is exactly a vector $w$ removing the mixed digit, excluded by hypothesis. The two simple factors are absolutely irreducible, inequivalent and occur with full endomorphism algebras. Thus the image algebra on this quotient contains the entire radical block $\operatorname{Hom}(Z,E)$. Indeed the kernel of taking diagonal blocks is a bimodule, hence all or zero, and in the zero case the representation would factor through a semisimple product.

Lifting these blocks to the full module, multiplication on the left by an element with middle diagonal identity and both scalar diagonals zero isolates the $Z\to E$ block modulo the $Z\to H$ corner. Adjoints within a single grade follow from self-adjoint first generators and scalar group action. Products supply the missing corner, so the blocks themselves and every middle block occur literally. The two grades are separated by the sign.

Use the invertible triangular middle observations of fano-middle-interpolation to read arbitrarily the quotient by pure $H$ in the mobile grade. Faithfulness follows directly since every character has negative sign and the readings on $G_L$ of any such character detect it. The pure $H$ classes continue as pure $H$ by stability, no old projection is lost, and the $Z$ readings remain available. Formula (5) is unchanged because the pure $H$ condition at each new split site has dimension one. The test grade is still zero. Ordinary scalar evaluations already allow all elementary wedges between the $H$ parameters and the $Z$ projection via the hyperbolic cross term of (4), meaning the restrictions of a common alternating form. By the strict dimension gap, the rank-one argument on $H$ in §6 eliminates every pure $H$ radical vector generically. It only uses the row against the $Z$ projection.
 Every elementary switch for this purpose can be taken of rank at most four, by using two actual readings with no middle components on the input. To explain the latter qualification, cancel their middle components on all the inputs by recorded middle elements, which are zero on both outside coordinates. The remaining readings have values in a plane and hence give rank at most four. Now the private middle readings on the quotient give arbitrary alternating adjustments modulo the pure $H$ space. Complete to corank at most one exactly as in (6) and descend the Pfaffian to $\mathbf F_3$. This proves the bounded-exponent claim.
