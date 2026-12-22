# C09. A two-prime norm for the odd letter preserving the first lift

This is an application of the product theorem in `paper/normprimes.tex` and the frozen split lemma in `paper/frozensplit.tex`, assuming those arguments. I use the stronger elementary Artin observation of C16 §5 and give the odd version with signs here. An initial global $X_2$ is required. This argument does not require Sha finiteness and does not claim to preserve a longer lift.

## 1. Input and output

Keep the notation of `firstlift.md` with a single odd degree field $k$, cyclotomic sign $\chi$, fixed negative involution $c$ and old positive scalar $\tau$. Write $N_0$ for the kernel of the line and sign action. We have $\eta=d(b+b^*)+\theta y-d\theta z$ and $X_2=\eta+\lambda \xi$, a local Kummer everywhere. Use the actual elliptic $E_1$ and its true map $B$, with $B^\dagger X_2$ a two-layer lift of $d$. Write $S$ for the old sites, including all bad and ramified sites and those over $2,3$ and infinity. Enlarge by good sites as needed, in particular killing the class groups modulo three of $k,k(\zeta)$ outside $S$. Also kill the class group modulo three of the line and sign field outside $S$ and include places whose Frobenius elements detect every cyclic subgroup of its Galois group. Such an enlargement by good places is possible by Chebotarev. At old sites use
$$
 K_z=K_1^+ +K_2^+ +K_{F,e,\rm pure}^+,\qquad
 U_z=\text{odd scalar Selmer with conditions }K_z^\perp.
$$
The good unused conditions are unramified. These hypotheses suffice:

1. The local $\theta$ belongs to $K_z$ at every old site. If $d=0$ and $\chi$ is split there, $\theta y$ itself is a first Kummer on the opposite $J$.
2. $\tau\notin U_z+\langle d\rangle$. The first condition defining $U_z$ is the intersection of the two odd elliptic conditions and the odd projection on $F,e$, by local duality. Thus a place excluding $d$ on $E_2^-$ and another excluding $d$ from the odd $e$ projection suffice. At the former $\tau+a d$ would force $a=-1$, at the latter $a=1$.

The mixed profile in `firstlift.md` has both properties. For the first, use the explicit point on the scalar $D$ at default places and the positive wild places. At fillers and all new ramified sites the line readings vanish. At $d=0$, split with $\theta\ne0$, both elliptics have unramified first conditions and $\theta$ is unramified. The two pure axes on the first neighbor give $\theta(e_2-e_1)$ and after shortening give $\theta y$ up to an unramified multiple of $z$, removable by the first elliptic. This remains true at a toric place where only the other summand has bad reduction.

**Output.** One can make one change of the scalar, locally trivial at $S$, with only three new split ramified places $o,p,q$. On each scalar direction of $Y$ the first spaces in both signs have the frozen continuation. There is a new locally Kummer $X'_2$ with first $\eta$, the same $h$ projection at the lower layer, and $B^\dagger X'_2$ the genuine two-layer elliptic Kummer of an actual $d$-point. In particular the independent additive letter $s$ and its companion $s-\theta$ are unchanged.

We first prove compatibility of the norm choice and then solve the remaining cochain equation. In all applications the prime theorem is applied *once*, after all Frobenius tests have been fixed.

## 2. The ordered plane with odd first letter

Use $E:y^2=x^3+T^2/4$, corresponding to $Y(Y+T)=X^3$, and $T_0=(0,T/2)$. Normalize the two-letter $E$-reading $D_2=B^\dagger X_2$ as $dR_0+Y T_0$, $\lambda R_0=T_0$. Here $Y$ denotes a lower cochain only in this section. Write $\epsilon_0\kappa(y-T/2)$ for the elliptic Kummer relative to $T_0$ over the positive field. Then
$$
 gR_0=\chi_g(R_0+\tau_g T_0),\quad
 \tau=-\epsilon_0\kappa(T),\qquad \partial Y=-\tau\cup d .
$$
In fact the descent function has divisor $3(T_0)-3(O)$ and regularized value $1/T$ at $T_0$. Restriction to $k(\zeta)$ detects the cohomology class, and changing $R_0$ by a multiple of $T_0$ normalizes the representatives. If a different unit is used on $D_2$, orient the indexing by its actual first letter.

Let $L=k(\sqrt[3]D)$ with embeddings indexed by $j\in\mathbf F_3$ and permutations $j\mapsto d_g+\chi_g j$. The chosen embedding $j=0$ has stabilizer $G_L$ containing $c$. On local points $P$ realizing $D_2$, choose divisions $R$ with the specified local cocycle. Put $Q=\lambda R$, $Q_j=Q+jT_0$, $w_j=T/x(Q_j)$. Thus $gQ=\chi_g(Q+d_g T_0)$ and the $w_j$ are an ordered element of $L\otimes k_v$. Avoid zero denominators and coincident roots by changing the local point by a $\lambda^2$-multiple. The formula for $x(\lambda Q)$ yields
$$
 w^3+3x(P)w+T=0,\qquad \operatorname{Tr}w=0,\quad Nw=-T.
$$
Conversely a nonzero global trace-zero $w'$ gives $T'=-Nw'$ and the same polynomial with one $x$ in $k$. Its discriminant is $-108(x^3+T'^2/4)$ of squareclass $-3$, since the permutation sign is $\chi$. Hence it gives a rational point. The $\lambda$-division labels are the three roots over $k(\zeta)$, so its first class is $\pm d$, and the point sign and the choice of division give $d$ literally. An equivariant labeling is unique for this global $S_3$ permutation action.

Here is the precise relation between the two-layer class and the ordered plane. Put $P_L=\operatorname{Ind}_{G_L}^{G_k}\mu_3$ and $A=P_L/\mu_3$ with diagonal denominator. Use coordinates sum and moment $\sum j X_j$ on the quotient. Then
$$
 g(a,b)=(\chi_g a,\ b+d_g\chi_g a).
$$
The image of the ordered Kummer cocycle in $A$ is the class
$$
       -\epsilon_0(\tau,\ d\tau-Y)
$$
where $d\tau$ denotes pointwise product. To see this, take the product of the three cube roots equal to the chosen root of $-T$. Then the sum is $\kappa(T)$ literally and the two moment cochains have differential $-d\cup\kappa(T)$. On positive elements killing $d$ the moment of the ordered roots represents the Kummer of
$$
  w_1/w_2=x(Q-T_0)/x(Q+T_0)
       =-(y(Q)+T/2)/(y(Q)-T/2)
       \sim y(Q)-T/2.
$$
The equality uses the chord formula and the last equivalence uses $x(Q)^3=y(Q)^2-T^2/4$. This is precisely the lower Kummer of $Q$ read via the division $R$. Thus on the entire positive local group the difference of the two moments is a multiple of $d$, removable by a coboundary in $A$. Restriction and corestriction prove the cohomological identity on the full local group. The very same calculation applies to a global point.

The old global class $-\epsilon_0(\tau,d\tau-Y)$ lifts globally to $P_L$ because it does locally and the map of $H^2(k,\mu_3)$ to the product of its localizations is injective. Choose the lift as $w^0\in L^\times$ by Shapiro. The local ordered plane elements can be multiplied by base scalars to agree with $w^0$ modulo cubes by exactness. This changes their norms by cubes only. Include the support of $w^0$ in $S$. For any fixed old finite Frobenius quotient over $L$, the product Artin condition on the plane then has trivial image in its elementary abelian three-quotient. Indeed the ideal of the local elements differs from $(w^0)$ by a cube, and their local ratios with $w^0$ are cubes at all prescribed sites. This is the principal idele argument of C16 §5.

## 3. Choice of the three new sites

First prescribe an old finite quotient supporting all old cochains, including the dual tests and primitives of §5. These are finite sets fixed before choosing $o,p,q$. Use the quotient generated by their actions and values, not a larger auxiliary extension with arbitrary higher levels. The following two properties will be used:

* Its restriction to $N_0$ is elementary abelian. On this subgroup the line action and $\eta$ vanish and all the cochains to be specified restrict to characters.
* The positive subgroup over $L$ has exponent three on the data in use. For the old scalar characters this is immediate. For the old $X_2$ note that on $d=0$, positive, the vector $y=(w_2-w_1)/\lambda$ on the actual lattice has exactly the first elliptic scalar, since the two elliptic actions agree there. The residual action is $1+\theta N_\theta$ with $N_\theta^2=0$. Thus summing $(1+g+g^2)X_{2,g}$ kills both its upper $\theta y$ with that scalar lift and its arbitrary lower $\lambda\xi_g$ modulo $\lambda^2$. In particular $X_2(g^3)=0$. Only the action on this subspace is used for this assertion, so one takes the quotient by the common kernel of the cocycles on $N_0$, without imposing the full two-layer matrix. For the dual cochains of §5 the assertion follows from their displayed differential with $d=0$ and $1+2=0$ in $\mathbf F_3$.

The quotient in this description can be taken Galois over $k$ by retaining the translations and first digits on the upper values of $X_2$ and their conjugates. To check exponent three also on a conjugate, the full order modulo $\lambda^2$ of a positive $g$ killing $d$ is enough. Write $g-1=\theta N_\theta+\lambda f$ there. Its cube modulo $\lambda^2$ is $\lambda\theta^2 N_\theta f N_\theta$. Both $b,z$ are true scalar lines, so $f$ preserves their span, which is killed by $N_\theta$. Hence the cube is zero. This also gives the assertion for the full two-layer action. Consequently the abelianization over $L$ introduces at most the cyclotomic sign besides its elementary three-quotient. Multiplication of a prescribed plane vector at a sign-inert site by the cube of a base uniformizer toggles that sign by local reciprocity, with no effect on the cubic tests. Include such a good site if necessary.

Choose $o$ split completely on this old quotient. Let $X_o,Y_o$ be the additive and odd sources of the frozen split lemma with residue one at $o$, zero at $S$. For the plane prescribe the additional local factor
$$
         (w_0,w_1,w_2)=(\pi u,1,-1-\pi u)
$$
where $\pi$ is a uniformizer and the unit $u$ makes the scalar change the class $Y_o$. Normalize residue coordinates and scalar orientations together, so the change of $\tau$ has residue one. This place changes no old Artin tests. On $X_o$ the total prescribed Artin value is zero by reciprocity against $Y_o$, with every old place trivial and all other terms unramified. The two private characters have independent signs and add independent coordinates on the line kernel by their private ramification.

Choose an element $\delta$ odd under $c$ in the old elementary line kernel, with $\tau(\delta)=1$ and $U_z(\delta)=0$. This is possible by hypothesis 2, since the kernel of restriction of odd characters to $N_0$ is $\langle d\rangle$, and taking the odd projection preserves all odd scalar readings. At $p$ take this old Frobenius, at $q$ the identity on old data. At both the new private $X_o$ evaluations are opposite and nonzero, and require $Y_o(q)\ne0$. All these choices are compatible with the total Artin product over $L$. Indeed $\delta$ is in the commutator of $G_L$ since $c$ fixes the zero embedding and negates $\delta$ in the elementary kernel. The private odd component is in this commutator for the same reason. The private additive component has total zero as required. This uses the old quotient above enlarged only by the two private characters. Apply `normprimes:product` to obtain one global $w'$ and take the single new scalar $T'=-Nw'$. The two prescribed primes of $L$ are above distinct primes $p,q$ split on the lines and sign. Use embeddings for which the degree-one prime prescribed in the theorem is the coordinate $j=0$.

Thus the switch $\psi=\tau'-\tau$ is the actual frozen switch. The scalar conclusions follow from `frozen:split` since every old additive character vanishes at $p,q$ by parity and the old odd characters vanish at $q$. The lower $h,b,b^*$ coordinates of old $X_2$ vanish at $p$ as well: on $N_0$ they are additive under $c$ by the sign reversal at the second layer. They vanish at $q,o$ by complete old splitting. On the positive line kernel the first action digit restricted to $y,z$ is exactly scalar $\tau$. This follows from the true $w_i$ lines and their ratio. There is no requirement of scalarity on $b^*$.


## 4. The remaining four affine coordinates

The scalar change and lower displacement must give a cocycle
$$
 U=(\psi,\ \psi\eta-\xi'+\xi)\in Z^1(k,\chi V)
$$
in the affine module of `firstlift.md`. Restrict to the submodule with basis
$$
  r,\ u=b+b^*,\quad y,\ -z .
$$
It has two consecutive copies of $A$ in the indicated basis, with $d$ carrying the first vector of each pair into the second. The $\theta$ generator carries the first pair into the second by the identity. This is the tensor product of $A$ and the additive two-step extension with digit $\theta$, since the mixed term of $\eta$ is $-d\theta z$. In particular, for $U=(C,Q)$ the equations are
$$
                  \partial C=0,\qquad \partial Q=-\theta\cup C .
$$
The genuine global $d$-point of the new scalar has two-layer Kummer $D'_2=d R'_0+Y'T_0'$. Fix
$$
                  C=(\psi,\ d\psi-(Y'-Y)).
$$
This matches the $B^\dagger$ projection, since $B^\dagger$ on the lower correction detects precisely the $b^*$ coefficient. The upper lift used in the adjoint is unchanged by scalar extension of the twist coordinates. The ordered calculation identifies $[C]$ with the image of $-\epsilon_0\kappa(w'/w^0)$ in $A$. In particular $C$ is a coboundary at $S$. This is a statement about the quotient $A$, not a claim of identically zero lower cochains in arbitrary old frames. At each of $o,p,q$ the $j=0$ coordinate of $w'$ has valuation one and the other two coordinates are units with ratio reducing to $-1$. This follows at $p,q$ from the ideal statement of the norm theorem, the trace-zero relation and the chosen embeddings. Thus on the split local group the moment of $w'$ is zero. The old moment is zero there by the choice of old Frobenius. Hence $C=(\psi,0)$ literally at those places. Both old and new cochains are unramified off $S,o,p,q$.

At $S$ write $C=\partial c_v$ locally. The local choice
$$
                    Q_v=\theta\cup c_v
$$
makes $U$ a full affine coboundary. It is therefore allowed, by identifying scalar frames and changing the lower cochain by a coboundary. Also allow every local $K_z$ in the second coordinate of $Q_v$, and at split $d=0$ allow multiples of $\theta$ in the first coordinate. These are homogeneous Kummer corrections by hypothesis 1. At $o,p,q$ both $d,\theta$ vanish. The upper class and the $h,b,b^*$ lower values already vanish. On $y,-z$ take any local $Q_v$ cancelling the old lower coordinate, so that the new cocycle there is zero. Allow homogeneous additions from the scalar graph $\tau+\psi$ on both coordinates. These are the coboundary lifts at these split primes, since the old action on these vectors is scalar and the inertia digit of the new scalar is nonzero. Elsewhere use the unramified conditions.

## 5. Poitou–Tate for the last pair

The dual module $A^*=\operatorname{Hom}(A,\mu_3)$ has coordinates $(a,c)$ with $a$ additive and $c$ odd in the filtration, and on the positive group the matrix uses the upper-right digit $-d$. Let $b_0=(a,c)$ be a global dual test, unramified outside $S,o,p,q$, orthogonal to the homogeneous local choices. Then $c$ has the old $K_z^\perp$ conditions and all three new scalar graphs. By the odd part of the frozen lemma $c$ is an old member of $U_z$ without any new term since $\delta$ annihilates $U_z$. In particular $c$ vanishes at $o,p,q$ as a local cocycle. For such a $c$ there is an old unramified-off-$S$ lift $b^0=(a^0,c)$ whenever the new $b_0$ exists. Indeed subtract additive characters to cancel the three new inertia values of $a$. Their residues can be prescribed freely while allowing ramification at $S$, by killing the class group modulo three outside $S$ in $k(\zeta)$ and projecting to the additive sign. No old local restrictions are imposed in choosing $b^0$.

Include all such old lifts in the finite Frobenius tests of §3. They vanish at $o,p,q$: the $c$-coordinate was just checked and the first coordinate on $N_0$ has additive sign under $c$-conjugation. Here one can normalize cocycles to vanish at the sign involution; on $N_0$ this does not change readings. Thus the difference $b_0-b^0$ is an additive character satisfying the three scalar graphs, and hence is old and vanishes on the new primes by the additive part of the frozen lemma. We conclude that $b_0$ itself is old and zero on all new local groups.

For every such old dual class $\theta\cup b_0$ is locally zero in degree two. At a site with $d\ne0$ the invariants of $A$ are the second coordinate, and the obstruction there is just $\theta\cup c$, zero by hypothesis 1. This also holds when $d=0$ and the sign is nonsplit. At $d=0$ with split sign the extra test is $\theta\cup a$, killed by allowing the local $\theta y$ shift. Outside $S$ the two entries are unramified. Thus there is a global cochain $Z$ unramified off $S$ with
$$
                       \partial Z=\theta\cup b_0.
$$
Indeed the strict degree-two kernel for $A^*$ is dual to locally trivial degree-one classes in $A$ by Poitou–Tate. For restricted ramification the strict dual test is trivial at $S$. Its restriction to the line and sign field is an everywhere unramified character trivial over $S$, hence zero by the class group condition. The remaining inflated class is trivial on every cyclic subgroup by the chosen Frobenius elements. Alternatively use the smaller splitting field of $A$ given by $d$ and sign, whose class group conditions we may impose too. In that quotient a cyclic subgroup of order three suffices by restriction and corestriction. To pass from the full line quotient to this smaller one, first use the cyclic test on the kernel generated by the $\theta$ rotation, which acts trivially on $A$. This proves the kernel is zero. The same argument works with $A$ and $A^*$ interchanged. The old finite lists in §3 include one such $Z$ for each relevant $b_0$. The quantifier order is harmless since they can be taken for all old classes with these old conditions.

Use the cup evaluation $A\otimes A^*\to\mu_3$. A primitive for $(-\theta\cup C)\cup b_0$ is
$$
                  J=(\theta C)\cup b_0-C\cup Z,
$$
where the first product in parentheses is pointwise. This follows from $\partial(\theta C)=-\theta\cup C-C\cup\theta$. Hence the Poitou–Tate sum for $Q$ against $b_0$ uses $Q_v\cup b_0-J$. At the old sites this equals $\partial(c_v\cup Z)$ by the displayed local choice. At the new sites only $C\cup Z$ remains. There the only relevant reading is the first coordinate $Z_r$ evaluated on the new Frobenius. On $N_0$ this is additive under the sign involution because $d,\theta$ vanish and the cochain can be normalized at the involution; one may average with its conjugate, with the representatives of $b_0$ normalized similarly. It therefore vanishes at $p$, and it vanishes at $o,q$ by complete old splitting. These tests cost no higher exponent over $L$: with $d=0$ and positive sign the differential is simply a product of two characters, so $Z(g^3)=0$. Outside the indicated places the unramified terms contribute nothing.

This verifies every global test on the new equation and proves the claimed existence of $Q$, hence $X'_2$. The $h$ displacement is zero, and the $B^\dagger$ equality is built into $C$. The argument uses neither a mutual symbol of $p,q$ nor an unprescribed second twist.

## 6. Scope of the two-letter calculation

This proves the stated continuation for the odd norm switch with the specified local conditions. Keeping a prescribed system of scalar primary *pairings* additionally requires comparing them under the switch. In particular, an argument that merely freezes the scalar first spaces does not by itself claim their primary radicals are unchanged. Nor does a two-layer global Kummer on the $B^\dagger$ projection establish a Kummer on $J$. These issues are distinct from the ordered-plane compatibility proved above.


## 7. Keeping the scalar primary forms

There is in fact a choice preserving the primary pairings of $E_1,E_2,F$ on both signs, under the usual scalar torsion gauge. Assume their torsion images are exactly the scalar first-digit rows on the odd sign (as ensured by a scalar inertia in the good split data). First select the projected $\delta$ of §3 on the elementary quotient. Gauge all old odd spaces by zero evaluation on this $\delta$. This is a legitimate change of section since all $\tau_i(\delta)=1$ and all torsion directions are independent there. On the additive sign all classes vanish on $\delta$ already. The frozen continuations of every one of these chosen representatives are literal equalities, since their evaluations at $p$ vanish. They vanish locally at all three new places. Their earlier localizations identify the new spaces modulo the new torsion rows, without requiring the new scalar multiplier to vanish on an arbitrarily chosen lift of $\delta$.

For each pair $y_1,y_2$ in a basis of the gauged space of one system in one sign, use the residual Gram form and choose a cochain $H$ with
$$
             \partial H=\beta(y_1\cup y_2).
$$
The right member has trivial coefficients. At nonsplit places its local degree-two cohomology is zero. At split places it vanishes by local Kummer orthogonality, since the two signs are then identical. Thus global primitives unramified off $S$ exist by the same duality argument as in §5, now for scalar modules. Normalize each $H$ at the sign involution, using sign-compatible representatives of the odd characters. Include these finitely many primitives in the old quotient. They have exponent three on the positive group killing $d$ since their differentials are products of characters. They need not be characters on $N_0$. This does not obstruct the choice of Frobenius.

Indeed choose $g$ in the enlarged line kernel lifting one half of the earlier odd $\delta$. Replace its lift in the Frobenius prescription by
$$
                        \widehat\delta=g c g^{-1} c^{-1}.
$$
It has the prescribed earlier readings, is a commutator over $L$, and $c\widehat\delta c^{-1}=\widehat\delta^{-1}$. Consequently $H(\widehat\delta)=H(\widehat\delta^{-1})=-H(\widehat\delta)$, since the two input readings vanish there and the signs in their contraction cancel. Thus $H$ is zero at $p$. The total Artin compatibility is unchanged and $H$ is also zero at $q,o$. For clarity, the order-three and normalization assertions about the involution refer to its action in the finite quotients. The lifts of order two exist because the positive kernel is a three-group.

To see preservation of the pairings, the change of the two-layer extension operator is $\psi I$. In the primary obstruction for $y_1$ tested against $y_2$ the resulting global three-cocycle has primitive $-\psi\cup H$. At an old place where $\psi=\partial a$, the compatible local lower solution changes by $-a\cup y_1$ for the convention $\partial Y=-f\cup y_1$. Its tested value and the primitive cancel up to a coboundary by the product rule. At the new places the two first classes are zero and only the $\psi\cup H$ term remains, with zero invariant as just proved. Elsewhere the unramified terms vanish. This is also the scalar primitive calculation of `notes/fano-two-primes-elliptic.md` §3 applied to a diagonal system with common change. Hence all these primary forms can be retained simultaneously, including the two-dimensional surface system.

In particular, if before the switch the primary radicals after removing torsion are $d,s$ on the two signs of the first elliptic, $s-\theta$ alone for the second and $dt$ alone for the surface, they remain so. Under finiteness of the relevant three-primary Sha groups, the image of each total primary radical in Sha has even dimension (C16 §4). The new genuine $d$ kills one of the two possible dimensions for the first elliptic. Therefore every scalar primary radical now maps to zero, and $\lambda$ kills the finite groups of all three systems. Thus $\lambda^3$ kills the finite groups of $J$ and a length-four Selmer lift would suffice. This last conclusion is conditional on the stated pre-terminal ranks and does not assert such a lift.


## 8. Matching the third digit of the actual elliptic point

For C16's terminal comparison one may prescribe the old local $D_{3,v}$ independently at the sites in $S$, provided each is a genuine local Kummer continuation of the fixed $D_2=B^\dagger X_2$. A global old $D_3$ is unnecessary for this particular step. On the new twist take the genuine $D'_3$ of the ordered norm point. The following assertion is in the sign field, which detects the required sums by restriction and corestriction.

At each old place choose the local point realizing $D_{3,v}$ and a $\lambda^3$ division $R_{3,v}$ with *that cocycle*. This can be done by modifying a division by a torsion point. Let $R_v=\lambda R_{3,v}$ and $Q_v=\lambda R_v$ in §2. In particular the literal first and second digits agree with the old $D_2$. The local point can be moved in its open Kummer neighborhood to ensure all three $x(Q_{v,j})$ are distinct and finite and that the descent functions are defined. The same choices of local roots and the same cubic-class argument as in §2 select a unit or general base scalar $b_v$ so that the prescribed ordered plane vector is $b_v w_v$, with old norm $-b_v^3 T$. Make the approximation in the prime theorem sufficiently close at every old place.

Now identify the new elliptic curve with the old one by the local cube root $a_v$ of $T'/T$ near $b_v$, the isomorphism from old to new being $(x,y)\mapsto(a_v^2x,a_v^3y)$. Under this identification the new ordered $\lambda$-division $Q'$ is near the old $Q_v$. Indeed their ordered $x$ coordinates agree to the prescribed precision by $w'_j/a_v$ near $w_{v,j}$. There are only the two local signs over an $x$ coordinate. The wrong sign would interchange the other two distinct labels, which is impossible in the chosen disjoint neighborhoods. This argument holds even when the *local* $d$ is trivial, since the global label was fixed by the ordered norm.

By the local inverse function theorem choose a $\lambda^2$ division of this normalized $Q'$ near $R_{3,v}$, with $\lambda^2$ image exactly $Q'$. Its Kummer cocycle over the local field is the old one under the identification. For example, use disjoint neighborhoods of the finite translates of $R_{3,v}$ in a finite local extension containing the points and torsion. The local Galois translates of the new division stay in the corresponding neighborhoods by uniqueness of the inverse branch and Galois invariance of the absolute value. Their differences are torsion and thus exactly the old differences. The chosen **global** division of the new point can differ from this comparison division only by a point of $E[\lambda^2]$, since their images under $\lambda^2$ are the same $Q'$. On the positive local group the coboundary of such a point changes only the last coefficient and by a multiple of $\tau$. In particular no uncontrolled multiple of the second matrix digit occurs. The latter would be possible without the ordered $\lambda$-division.

Consequently, in the twist cochain notation of C16, the old-to-new comparison is multiplication by the scalar frame $1-\lambda c_v+O(\lambda^2)$ on the full three-layer local $D_{3,v}$, up to a last multiple of $\tau$. The same $c_v$ satisfies $P_v=c_vd$ on the positive local group for $P=\psi d-(Y'-Y)$, by the literal two-letter comparison. At $d\ne0$ that determines the frame in the affine prescription. At $d=0$ choose the indicated frame in that prescription, since its $r$ coordinate is then free on the positive group. In the comparison with the tests of C16 (2), the remaining multiple of $\tau$ pairs to zero against $u$. Indeed $u-p_v$ lies in the first additive elliptic condition and $p_v$ is the $t$ projection of an additive surface Kummer. The odd elliptic torsion $\tau$ and the pure odd surface torsion $\tau t$ annihilate these two terms. More generally when $d=0$ changing the old scalar frame in the final comparison costs only $c_v H$, zero under C16 (1). Thus the statement used here is the third-digit identity *in the terminal pairing*, which is enough even if the auxiliary local choice of division does not agree globally.

## 9. A support and pure-line check

An auxiliary odd character $h$ with $[H]=[d\cup h]$ as in C16 (3) can introduce additional old primes. First form the finite list of possible tester characters $v,q$ using the old recording set. Enlarge $S$ by the support of the chosen $h$'s and any primitive ramification, imposing the usual unramified local conditions at those additional good sites. The frozen lemma may be applied with this enlarged set, and all its full ray characters can be included in the Frobenius tests. The actual $v,q$ obtained from (2) still belong to the smaller list: the common unramified elliptic and surface conditions at each of these added good places force their readings unramified by subtraction, in exactly the same way as the common scalar graph at the three fresh sites. This prevents a circular choice of supports.

At a split toric site, $zv$ a first Kummer implies $v$ unramified even when $\theta$ is unramified nonzero. In fact the tame rank-one inertia image reduces on $J$ to $b+kz$, since multiplying its primitive generator on $F$ by $\lambda$ has that nonzero reduction. The first Kummer inertia lies in the reduction of this saturated image by the torsion argument of `result.md`. Its intersection with the $z$ line is zero. Thus $s\cup v$ vanishes locally there for the unramified choices in `wild.md`.
