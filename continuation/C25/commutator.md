# C25. Removing common-kernel tests by auxiliary mixed Selmer classes

22 December 2026. This strengthens [C12/tower.md](../C12/tower.md) §8. Retain all its assumptions on the geometric data, full rotation image, the initial height-two construction and the simultaneous field choices. Replace the hypothesis of trivial lower common kernel in that section by the weaker condition
$$
        \{L\in\operatorname{End}_{\mathbf F_3}(M): LB(g)=B(g)L
                                        \text{ for all }g\}
                              =\mathbf F_3 I.                         \tag{58}
$$
Here $M=\langle e,r,t\rangle$ is the mixed residual module and $B=D-\tau I$ the fixed self-adjoint part of the first derivative. For **either** exchange sign, any finite target height is attainable under (58). At height three it suffices to exclude only commutants of negative sign. In particular for $\epsilon=\delta=1$ the entire argument goes through without any lower-block hypothesis. No uniform assertion on Sha or primary radical dimension is included.

The key change is to modify the previously obtained height-$(m-1)$ lift before raising it. The correcting class is itself a first mixed Selmer class on one further variation, with precisely controlled primary pairings on the exceptional tests. Its $e$-component can always be taken zero, which preserves the lower comparison even when $m=3$. We prove the arithmetic claim in §§1–5. The small finite classification used to deduce (58) is in §6.

## 1. Exceptional tests and their fixed second primitives

Use the original positive field $K_0$ before the seed and its successive extensions of degree prime to three. Let
$$
 M'=\langle e_+,e_-\rangle\oplus M,\qquad
 y_0=e_+-e_-,\quad Q=e_++e_-+e,\quad
 B'=\operatorname{diag}(\psi,-\psi,B),\quad D'=\tau I+B'.
$$
The scalar characters $b=b_0,\psi,\gamma$ are independent. The signed basis of $M$ has signs $(-\epsilon,1,\epsilon\delta)$, the first derivative has the extra negative sign, and the normalizations give
$$
 B e=-b r-\gamma t,\quad B'y_0=\psi(e_++e_-),\quad
 X'=cQ+\psi r-b y_0,\quad X=ce+\psi r .
$$
Here $X'$ is the total upper on $M'$, not a variation of $X$. The projection to the old mark is the prescribed one.

Put $P=\langle r,t\rangle$. For $w\in P$ annihilated by $B$ on $\ker(b,\psi,\gamma)$ write
$$
            Bw=b A+\psi H+\gamma C,\qquad T_w=cw-\psi A-b H.         \tag{59}
$$
The coefficient vectors $A,H,C$ are linear in $w$. After the seed probes of [probes.md](probes.md) the mixed tests using the coefficients of (73) of C12/tower.md are, modulo torsion and $X$, precisely among these $T_w$. Indeed subtract $D u$ to eliminate $\tau u$, use the slope-zero probes on $\ker(b,\psi,\gamma)$ to force the fixed part to factor through the rotations, and the slope-one probes to force the kernel condition on $w$. Remove its $e$-component by subtracting a multiple of $X$. At the nonzero first and second axis probes $b=-a\psi,\gamma=0$ for $a=\pm1$, and at the third $b=\psi=0,a=0$. Since $c=a\tau$ there, (59) gives $T_w=aD w$. The required fixed part is uniquely determined by the three axes. This proves the assertion. The same argument applies after all the near-zero split changes retaining the probes. A test in sign $\nu$ has $w$ of sign $-\epsilon\nu$ by the independence of $c$.

Define a linear map $L=L_w:M'\to M$ by
$$
 L e=w,\quad L r=-A,\quad L t=-C,\quad
 L y_0=H,\quad L(e_++e_-)=0 .
$$
Then $LQ=w$, $LX'=T_w$, $L D'Q=Dw$. Set $C_g^L=L B'_g-B_g L$, so $C_g^L Q=0$. Define the fixed bilinear two-cocycle
$$
                F_w(g,h)=C_g^L(\psi(h)r-b(h)y_0).                    \tag{60}
$$
For each $w$ for which its cohomology class vanishes on $G_{K_0}$ take a fixed primitive $W_w$ with $dW_w=F_w$, linearly on that subspace. Include the finite fields of these cochains and their conjugates in the preseed field $F_0$ of C12/tower.md §2. These additions remain three-groups over $K_0$, since the differential is a polynomial in additive characters and the multiplication law on their values and the primitive has elementary abelian central kernel. One can include the elementary quotient in the initial probes as there.

Every $T_w$ which is a **first Selmer test** on a later field belongs to this subspace of $w$. To see this, take the global total length-two cocycle $X'+\lambda Z'$ of the actual elliptics and the mixed height-two lift already established. A continuous second cocycle for $T_w$ exists, without a local condition, by local liftability and the Brauer injection, as in C12/tower.md §3. Its bottom $Z_T$ satisfies
$$
       d(Z_T-L Z')= -D\cup T_w+L(D'\cup X')=F_w .
$$
The vanishing of this class descends to $K_0$ by restriction and corestriction, since the extension degree is prime to three. We can therefore use
$$
                              Z_T=L Z'+W_w                             \tag{61}
$$
as the bottom of a global second cocycle for each such test on every variation. No higher primitive for $T_w$ is required.

## 2. The readable commutators

Use fixed coordinates through $\lambda^3$ and write the two actions as $1+\lambda D+\lambda^2 J$ and $1+\lambda D'+\lambda^2 J'$ there. For elements $g,h\in G_{K_0}$ define
$$
 \begin{split}
 U_w(g,h)&=F_w(h,g)-F_w(g,h),\\
 V_w(g,h)&=L[B'_g,B'_h]Q-[B_g,B_h]w .
 \end{split}                                                         \tag{62}
$$
The bracket on matrices is their commutator. The first quantity is the value of the chosen primitive on $[g,h]=ghg^{-1}h^{-1}$, by the inhomogeneous differential. The second is $(LJ'Q-Jw)([g,h])$ before twisting. This follows by multiplying the two matrices and their inverses to order two, since both first derivatives are additive and the scalar commutes. The latter difference is unchanged by a common scalar twist on the whole group, by $LQ=w$ and $LD'Q=Dw$.

Before the initial affine seed construction prescribe finitely many large good split places with Frobenius these commutators in the fixed field $F_0$. It suffices to use all pairs of lifts of basis vectors in the finite additive evaluation quotient of $B',b,\psi,\gamma$. For each pair take both a scalar-ramified slope $a=0$ and $a=1$, at separate places. Every fixed additive character vanishes on these Frobenii, in particular all rotations and all entries of $B'$. Thus these are ordinary probes of [probes.md](probes.md) §2. They have zero Artin costs, and zero contribution in the single-output argument of [C12/angular.md](../C12/angular.md) §5. All later extensions preserve their designated local branches by the split and near-zero choices. Use one chosen positive component of each.

At such a place $D'=\tau I$ and $X'=a D'Q$. Indeed the actual two elliptic upper coordinates equal $a\tau$, and the other entries follow from the rotation conditions. The first local Kummer graph on every factor is $\langle\tau\rangle$ times its whole residual space. Consequently
$$
       Z'=a J' Q\pmod{\langle\tau\rangle\otimes M'},\qquad
       Z_T-a J w=U_w(g,h)+aV_w(g,h)
                     \pmod{\langle\tau\rangle\otimes M}.              \tag{63}
$$
On the right we mean the unramified character with the indicated Frobenius value. For the first assertion use the actual local lift of $X'$ and compare with the second Kummer of the torsion point $aQ$. Their difference lies in the bottom inclusion of the first local Kummer by exactness. The latter torsion cocycle has bottom $aJ'Q$ by the divided difference through $\lambda^3$. The second assertion now follows from (61), the unramified fixed data and scalar-twist independence. It uses a true local lift $aJw$ of $T_w$ for comparison. The formula does not require choosing the mixed lower representatives in any particular frames.

Let $\beta$ be the mixed form $\operatorname{diag}(1,-1,1)$. The primary pairing of $T_w$ with a first Selmer class whose local restriction here is $\tau v$ has this place's contribution, up to the common sign and a nonzero tame factor, equal to
$$
                          \beta(U_w(g,h)+aV_w(g,h),v).                \tag{64}
$$
Indeed use the global second lift (61) in the primary comparison of paper/negativerank.tex, paragraph “Cochain comparison.” Its differential is zero, so the pairing is the sum of the bottom differences from actual local lifts cupped with the first test. The nonzero tame factor in (64) is the invariant of the unramified unit character cupped with $\tau$, nonzero since $\tau$ ramifies. We will take $v\in P$, so the test reads precisely the $P$-projection. Using the two slopes separately reads both terms of (62).

## 3. Globalizing the auxiliary class

Fix a raising step $m\ge3$, with a signed mixed height-$(m-1)$ Selmer lift satisfying the earlier comparison. Choose a global height-$m$ reference $N_m$ with this reduction as in C12/tower.md §3, allowing local errors. Use the full field $C$ of (73), the marked family of [height.md](height.md) §7 and the field $\widehat C$ of C12/tower.md §4 with the angular and attachment markings. Thus the family through the reference has all the asserted mixed and elliptic lifts with old discrepancies retained. Place all preceding probes, all old exceptions and the attachment tags in the protected set, taking split copies on the preliminary prime-degree extension as there. Include the four coordinate radicals and the output radicals in the auxiliary splitting field as permitted by [angular.md](angular.md) (54) and its proof. Adjoining their roots after that calculation adds at most their own elementary span, by restriction to the previous field.

We claim one can make the new first mixed Selmer class $Y$, of sign $\nu=(-1)^m$, have **arbitrary** prescribed restrictions $\tau v$ with $v\in P$ at each selected positive component of the probes of §2, replicated at every chosen split copy. Use the signed restrictions at their conjugates. It will vanish at all other old places except possibly at the coordinate probes, the common-output probes and the attachment tags, where it will be unramified.

Here are the scalar Poitou–Tate costs in detail. Before taking signs, give the desired local values on one positive component per probe, zero on its conjugate. For each coordinate separately the resulting sum pairs trivially with every character of $\mathcal A(F_0)+\langle c,\tau\rangle$, because the fixed characters vanish and $c=a\tau$ locally. Enlarge to all of $\Theta=\mathcal A(\widehat C)$, on its base change to the preliminary extension. By (54) and C12/tower.md §4 the only additional characters are in the span of the four input classes, the three outputs and the tagged norms. Modulo the preceding space the three outputs contribute at most one dimension, represented by $[f_3]$. The four coordinate probes and the common-output probe give independent inertia evaluations on the four inputs and $[f_3]$, while all fixed characters and $c,\tau$ are unramified there. Adjust each scalar prescription by unramified characters there to kill those costs, by the nondegenerate tame pairing. Finally the attachment tags have independent inertia evaluations on the tagged norms, and all preceding elementary data there are unramified. Use unramified characters there to kill all remaining costs. These are good unramified local Kummer conditions. Additional costs on the tagged norms from earlier adjustments are harmless by this last step.

Project the tuples to the required signs, using the stability of the full test space under conjugation. Choosing twice the desired values initially on one component gives the requested exact values after projection. Each place now has all scalar coordinates in the same local line, so every pair of coordinate prescriptions has zero cup invariant there. Thus the successive scalar Poitou–Tate construction and final interpolation of C12/tower.md §7 apply verbatim, now just in the two coordinates of $P$. The interpolation puts all old branches near the seed, makes the extra scalar correction primes ramify with the prescribed local lines, and makes every other new output prime split in the fixed data and both scalar correcting fields. Take $Y$ to be the restriction of the two resulting scalar classes in the directions $r,t$ on that final twist. It is everywhere first Kummer locally. The $e$-coordinate is identically zero. The original height-$m$ reference on the varied twist remains locally admissible off the old places, since every new scalar ramification splits in the full $C$ including at these two correcting primes. We have not yet modified that reference.

## 4. Exactly the prescribed primary values

On the resulting field the primary pairing with $T_w$ has only the contributions (64) and their signed conjugates. At the old places with zero prescription this is immediate. At the four coordinate probes, common-output probes and attachment tags, $W_w$ is unramified and all actual local lifts and actions are unramified by good reduction. Thus (61) is unramified and the local primary contribution vanishes. At every other unramified good place all the data are unramified. At any new scalar ramification the old field $C$ splits. In particular all the fixed $W_w$, $B'$ and untwisted higher actions vanish there, and $c=a\tau$ for the local slope. Formula (63) with zero constant readings proves that (61) is locally a second Kummer there. This applies also at the two extra correcting primes of §3.

The signed pairing of $T_w$ and $Y$ in their common sign $\nu$ has the same contributions at conjugate places. One can either use equivariance of the primary pairing on classes or use an equivariant primitive in (61). In the latter construction $L$ transports signs with factor $\nu$, so one can average $W_w$ in its differential's sign, extending linearly from a signed basis. The bottom argument of the first cup has the extra sign of $\lambda$, which cancels the conjugation sign on scalar invariants. Thus (64) is multiplied by two and by the total number of split copies. Both factors are units mod three. More intrinsically, even without equivariant representatives one may first sum with a class before sign projection and project using invariance of the global primary pairing. In using the local formula with signed representatives, averaging does not affect the commutator values, determined by (60) alone.

Consequently on the subspace of surviving $w$ of the required sign, the primary pairing of $Y$ with $T_w$ can be chosen as any functional annihilating
$$
 \mathcal E=\{w:\operatorname{pr}_P U_w(g,h)
             =\operatorname{pr}_P V_w(g,h)=0\text{ for all }g,h\}.    \tag{65}
$$
Here $w$ ranges over the common-kernel directions of (59). Indeed the coordinate pairing on $P$ is perfect, the $v$ in (64) are independent, and the two slopes give the two linear maps independently. A sign subspace or any smaller space of surviving tests uses the restricted annihilator. The pairings with actual torsion and with $X$ vanish automatically, since the marked first class has the length-two Selmer lift throughout.

## 5. Consequence for raising the height

Suppose (65) is zero on the sign under consideration. Before the §3 variation compute the signed linear obstruction of C12/tower.md §3 for $N_m$ on all first Selmer tests with coefficients in $\mathcal A(F_0)+\langle c,\tau\rangle$. Concretely it is the sum of invariant first pairings of the bottom errors with the test, independent of the chosen actual local lifts. It vanishes on torsion and on $X$ by that section. Its remaining values are a functional on the subspace of $w$ whose $T_w$ is a first Selmer test. The formulas are linear in $w$. Only these $w$ need their $W_w$ primitives, whose prior existence was proved in §1.

After the §3 variation every relevant first test on the new field reduces to one of these old tests on replacing the two new scalar labels by the old ones. Indeed the original probes give the same description, and at the split old places all the local Kummer conditions agree. At the other places of the earlier field, such a test is unramified with the good unramified condition, since we protected all old exceptions and all ramification of the fixed characters. The functional of the varied reference on such tests is thus the old one multiplied by the degree. This follows from the old near-zero comparisons and local admissibility everywhere new. The contributions (64) have precisely the same degree multiplier if all split copies of each designated component are used. Hence one can choose the coefficients of §3 **before** the final interpolation so that the primary functional of $Y$ cancels this obstruction. The overall sign is chosen according to whether bottom errors were actual minus global or global minus actual. This is a free choice of scalar multiples in (64).

To implement this cancellation, take any global length-two cocycle $R_Y$ lifting $Y$, again by the local Kummer property and the Brauer injection. Change the varied height-$m$ reference by
$$
                               \lambda^{m-2} R_Y.                     \tag{66}
$$
The reduction to height $m-1$ is still locally Kummer since the change there is a bottom inclusion of $Y$. For $m=3$ the change in height two is $\lambda Y$, invisible to $p$ by $Y\in P$. For $m\ge4$ the height-two reduction is unchanged. The new bottom-error functional differs by exactly the primary functional of $Y$, by comparing (66) to actual local second lifts of $Y$. The reference can be taken in the required sign by averaging choices. Thus the linear test (74) now vanishes on the full required elementary intersection, even when (75) is false.

For clarity this linear vanishing persists through the preparatory opposite-prime step of C12/tower.md §§5–6. At old places the restrictions are copied and weighted by the degree as above. At the two new pairs the required test is a sum of torsion, possibly $X$, and $T_w$. Locally its value is $\tau$ times the **same** vector on the two positive components, because their slope is the same and the fixed characters vanish. The opposite unramified errors then give canceling invariants by identical nonzero inertia orders. Their conjugates cancel as well. At other places the reference is admissible. After rebuilding the field (73), (57) of [angular.md](angular.md) and the attachment tags again eliminate the surplus elementary tests. This verifies the precise linear hypothesis used in C12/tower.md §7. Its pairwise cup adjustment, Poitou–Tate correction and final interpolation therefore raise the height. Every probe and fixed character used here is chosen before the initial seed, for the given finite height target. The proof can be repeated at each required height step.

## 6. The finite obstruction is exactly the first commutant

Here is the classification of (65). For each signed subspace, the assignment $w\mapsto L_w|_M$ identifies (65) with
$$
 \{L_0\in\operatorname{End}(M): [L_0,B_g]=0\ \forall g,\quad
                                L_0 e\in P\},                        \tag{67}
$$
in that sign. Every $L_0$ here is self-adjoint. In fact $e$ and the $B_g e$ span $M$. Commutation determines $L_0$ from $w=L_0e$, gives $B_g w=-b(g)L_0r-\gamma(g)L_0t$, and implies (59) with $H=0$. Conversely in this case $L_w$ extended by zero on the elliptic pair commutes with $B'$ in the sense $L_w B'_g=B_g L_w$, so (62) vanishes. To see self-adjointness, $(L_0^\dagger-L_0)e$ pairs to zero with $e$ and every $B_g e$, by symmetry of $B_g$ and commutation. Thus it vanishes, and both operators commute with $B_g$, giving equality everywhere.

We verify the nontrivial implication from (65) to (67) by the following explicit finite calculation. Use a sign-preserving linear section of the evaluation quotient onto the three rotations $b,\psi,\gamma$, with respective signs $\epsilon,+1,\delta$. On this section
$$
 B=\begin{pmatrix}0&b&-\gamma\\-b&u&v\\-\gamma&-v&z\end{pmatrix},
 \qquad u,z\text{ of sign }-1,\quad v\text{ of sign }-\epsilon\delta .
$$
Each lower entry is a linear form in the rotations of its sign. Each signed projective $w$ has coordinates $(0,x,y)$ with $(x,y)=(1,0),(0,1)$ or also $(1,\pm1)$ when $\epsilon\delta=1$. Compute $A,H,C$ by multiplying $w$ by the three consecutive basis matrices for $b,\psi,\gamma$. On each such basis matrix form
$$
 R=bw-uA+vC+B A,\quad T=-\gamma w-vA-z C+B C,\quad Z=-B H.
$$
These are $C_g^L$ on $r,t,y_0$ respectively. Its value on $Q$ is zero. The two alternating forms corresponding to (62), up to an overall sign in the first, are
$$
           R\wedge\psi-Z\wedge b,\qquad
                 -R\wedge b-T\wedge\gamma+Z\wedge\psi .             \tag{68}
$$
For the second use $B'Q=-br-\gamma t+\psi y_0$ and $L B'_g Q=B_gw$. The program [commutator_check.py](commutator_check.py) enumerates all indicated lower entries, tests the last two coordinates of both forms on the three pairs of basis vectors and compares with $R=T=Z=0$ on all three vectors. The following counts for each projective $w$ agree exactly for those two conditions.

| $\epsilon,\delta$ | Matrices per direction | $r$ | $t$ | $r+t$ | $r-t$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $+,+$ | 1 | 0 | 0 | 0 | 0 |
| $+,-$ | 81 | 2 | 6 | — | — |
| $-,+$ | 81 | 6 | 2 | — | — |
| $-,-$ | 729 | 36 | 36 | 36 | 36 |

In particular $Z=0$ implies $H=0$, since $H_e=0$ and the $e$-row of $B$ on the section separates $r,t$. Hence $R=T=0$ gives $[L_w|_M,B]=0$ on the section. If both signs occur among the rotations, vary the signed section by an arbitrary kernel vector of matching sign on a basis vector. The values $A,H,C$ do not change, by the common-kernel hypothesis defining $w$. Thus commutation holds also on the entire kernel by subtraction. If only the positive sign occurs, the first row of the table already excludes every nonzero $w$. The signed splitting and decomposition are valid because conjugation on the additive quotient has order two. This concludes (67).

Since subtracting a scalar multiple of $I$ arranges $L_0e\in P$, condition (58) kills every case in (65). It follows automatically from the earlier trivial-common-kernel assumption, but can hold also for $B$ entirely generated by the rotations. The first row of the table is one such example. At $m=3$ the relevant sign is negative, so only the negative part of (67) needs to vanish. The residual nonscalar commutant cases and the actual primary-radical bound at the final twist remain open in this approach.
