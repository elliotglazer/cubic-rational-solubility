# Simultaneous first dimensions in the numerator case

Use oneprime.md, hence C10/oneorbit.md with $F=L$, the finite-precision seed of induction.md, and the one-polynomial rational prime-value assumption. Keep the full line group over the fixed field and the signed pure and normalized mixed identifications used in C10/wild.md. Here assume $v_3(u)>0$, all active poles have $t=0$ with the C10/lower.md prescriptions, and at least one retained active pole has a **nonzero** unramified second reading on the good exchanged axis in the opposite pair correction. This holds for any retained $4,7\bmod9$ pole using the original choices. At the auxiliary numerator completions over three use the split-constant case $\alpha=\psi=0$ after adjoining $\zeta$, and at the ordinary cyclotomic completions use $t=\pm\psi$ of C10/wild.md. At all other places keep the scalar prescriptions of C10/lower.md §4, including any further split or involutive good scalar inertia.

Write $s=\chi\sigma,\ \bar s=\sigma$. The three first systems and their opposites are as follows, with each row in matching coordinate order.

| Factor | $\mathcal A$ | $\mathcal B$ |
|---|---|---|
| Distinguished elliptic $E_1$ | $s$ | $\bar s$ |
| Exchanged pair $B$ | $s,\chi$ | $\bar s,1$ |
| Normalized mixed $W$ | $s,1$ | $\bar s,\chi$ |

The mixed row is $e_2,e_1$ in the opposite orientation to the literal mixed kernel in notes/h3-mixed-terminal §1. The first mixed mark on this row is $\psi e_2$ up to a unit, by the projection in C10/lower.md §7. Use $e_F=\dim\mathcal A_F-\dim\mathcal B_F$ for the signed differences, on the current field. This note treats the following numerical hypothesis as an input.
$$
                               e_{E_1}=1.                      \tag{1}
$$

**Claim.** One switch makes all three first dimension pairs equal to
$$
\begin{aligned}
 E_1&:\ (1,0),\\
 B&:\ \big(\max(2,1+e_B),\ \max(1,2-e_B)\big),\\
 W&:\ \big(\max(1,2+e_W),\ \max(2,1-e_W)\big).
\end{aligned}                                                  \tag{2}
$$
In particular for $(e_B,e_W)=(1,-2)$ these are $(2,1)$ and $(1,3)$ on the last two factors. Assuming the rank consequences of induction.md, the pure factors then have zero three-primary Tate–Shafarevich groups on both signs. On the mixed factor a single nonzero primary pairing on the three-dimensional opposite side would suffice to reach the same conclusion for the *primary radicals* and all longer survivors, up to one layer of precision loss as detailed in §5.

## 1. Containment of the two single-coordinate conditions

On $B,W$ pull back each local first condition to the first indicated coordinate by setting the second to zero. These two signed inverse conditions are contained in the respective $E_1$ conditions at every place. We verify the assertion also after the switch.

* At an active pole one exchanged axis is good and the other ramified. Their first conditions are respectively the unramified line and $\langle\alpha\rangle$. A single sum or difference coordinate requires membership in both, so is zero. On $W$ both scalar digits $m=t+\alpha,m_1=t-\alpha$ are ramified and their first images are $\langle\alpha\rangle$ on each axis, the same as the distinguished curve. Indeed the two first-kernel points give these inertia readings and zero Frobenius readings by C10/stopping.md, exhausting the first dimension two.
* Over the ordinary numerator completion at three the two exchanged and the distinguished conditions coincide by C10/wild.md §2. The single mixed $e_2$-condition is $\langle t\rangle$, contained in the same plane, by formula (1) there. These inclusions persist under any later extensions at this place when $t=\pm\psi$ and $\psi$ stays nonzero: the **mixed** assertion is the same torus computation, and the elliptic equality should be kept by using split copies at these places. Accordingly take all subsequent local extensions split here. This costs no centered Euler sum since $\chi$ is already trivial.
* Over the auxiliary places at three, after adjoining $\zeta$, the three pure coefficients coincide modulo cubes. The mixed scalar $t=0$ gives the torus line times the whole local Kummer space in C10/wild.md §1, with zero inverse $e_2$ condition. For nonzero $t$ the inverse is the line of $t$, supplied on the pure curve by torsion. These computations apply over the auxiliary extensions as the torus line remains isotropic with both coordinates nonzero and the period was already a cube over the original cyclotomic field. Restriction and corestriction give the nonsplit assertions.
* At a numerator prime away from three the nonzero unramified scalar gives the unramified first spaces by the Tate argument in C10/stopping.md. Indeed the mixed inertia is trivial through first order and the local upper projection is unramified there. For the mixed first space directly, the unramified scalar acts on the two inertia-invariant Tate directions with no unit eigenvalue congruent to one through the next layer when $\alpha=0$. Equivalently one may use the torus computation of C10/wild.md §1 in residue characteristic different from three. In that computation $t$ is a nonzero unramified character, so $t^\perp=\langle t\rangle$ on the two-dimensional local scalar space, and the entire mixed image is unramified. Keep the scalar nonzero by using split copies at these places as well, after the initial cyclotomic completion.
* At all other good unramified places, pass to the sign field if necessary and use good reduction as in C10/lower.md §4. At a good scalar inertia place split the lines by the extension of degree at most two. All first graphs then use the **same** scalar digit on the separated systems. This includes every newly ramified place. These inclusions again descend by restriction and corestriction.

At the active place in the hypothesis write $W_1=e_-y+e_+b$ as in induction.md. Both $y,b$ have nonzero unramified component there, since one axis has that component and the other is ramified. In particular $y$ fails the distinguished opposite condition, and $b$ fails the projection of the mixed condition to its second coordinate. After the switch the analogous actual divided pair still has the same local classes there, since the angular additions vanish at the protected places.

## 2. Fixed dimensions in the switch

Take references spanning the full space of evaluations on $H^1(\Gamma_{L,S},\mathbf F_3)$, together with the extra independent reading of oneprime.md §4. Include the old signed classes $y,b,t_0$ among the protected data. For a first system, the kernel on the old Selmer of the prescribed evaluations is exactly its inflated subspace. On the inertia space $K_A\oplus V$ of oneprime.md (3), the vectors with zero first component in $K_A$ in the right kernel are exactly
$$
                    (0,v),\qquad R_A(v)\in\operatorname{im}E_A.
$$
Their lifts to actual new classes are well defined modulo the inflated subspace. Call their combined dimension, including that inflated subspace, the fixed dimension. Use the transpose for the opposite side. The values are

| Factor | Inflated $\mathcal A,\mathcal B$ | Extra uniform residues $\mathcal A,\mathcal B$ | Fixed totals |
|---|---|---|---|
| $E_1$ | $1,0$ | $0,0$ | $1,0$ |
| $B$ | $1,0$ | $1,1$ | $2,1$ |
| $W$ | $1,1$ | $0,1$ | $1,2$ |

Here are the checks. The only possible inflated coordinates are multiples of $\psi$ on sign $s$ and $\alpha$ on sign $\chi$, since the positive abelianization has those two characters. In the exchanged pair the active good coordinate must vanish, giving the single line supplied by the mark. In the mixed row $\psi e_2$ is the projection of the mark. The class $\alpha e_1$ belongs to the opposite system. At all numerator places $\alpha=0$, at active poles it has the ramified line condition, at unramified places it is unramified, and at good scalar inertia it vanishes after splitting the lines by degree at most two. Its nonvanishing globally follows by the retained group.

Use the four readings of oneprime.md §4. No uniform residue can have nonzero sign-$s$ coordinate, by the extra independent test. On sign $\chi$, the reading $-t_0$ is supplied by the actual torsion Kummer on the pair and the opposite mixed factor, up to the inflated corrections. These torsion classes have nonzero uniform residue because the new scalar has order one. On the opposite pair the two readings are proportional to $y,b$. Their allowable combinations form just one line. Indeed the unramified component on the ramified axis must vanish at the retained active pole, a nontrivial equation since both readings have nonzero unramified component. One line is attained by the divided pair for the new $X_2$, with both uniform residues nonzero in view of the primary shift of C10/oneorbit.md. On the mixed factor the uniform sign-$1$ residue is excluded by $b$ at the active place, and on the opposite side the uniform sign-$\sigma$ residue is similarly excluded by $y$. In the latter check the extra sign-$\chi$ coordinate cannot compensate on the first axis because both mixed conditions at the pole are ramified. There are no inflated corrections of sign $1$ or $\sigma$.

## 3. What remains after fixing the distinguished matrix

Fix the matrix for $s,\bar s$ to attain the $E_1$ dimensions $(1,0)$ by (1) and oneprime.md §5. We claim that on either of the two remaining systems, every vector in the kernel of (4) of oneprime.md with **zero nonuniform second-coordinate residues** is already in the fixed part above. The same holds for the transpose. Here nonuniform refers to the first summand $h$ of (3) there. Thus the complementary coordinate has the same residue at all switched primes, including $q_*$.

To prove this, take any actual realization of the matrices with the specified $s$-block. Elimination of the auxiliary pivots preserves the stated zero-residue condition on the free second coordinate because auxiliary cross entries connect only matching signs. Project a class in question onto that second coordinate and subtract its matching angular $Z_v$. The remainder is unramified outside $S$. Its old evaluations must cancel $R_v$ by the graph, so by the spanning choice of references it is uniquely determined modulo inflation. This argument applies to the complementary coordinate alone, even if the original two-coordinate class was ramified at some switches on the first coordinate.

* On $B$, sign $\chi$, subtract the torsion Kummer to remove the common residue, then the marked class to remove an inflated multiple of $\alpha$.
* On opposite $B$, sign $1$, subtract the actual divided pair to remove the common residue. There are no inflated classes left on that coordinate.
* On $W$, sign $1$, a nonzero common residue would force a nonzero multiple of $b$ at the active place, which is impossible by §1. Thus this coordinate already vanishes.
* On opposite $W$, sign $\chi$, subtract first the torsion Kummer and then an inflated multiple of $\alpha e_1$.

What remains is a single-coordinate class. By §1 this lies in the corresponding distinguished first system. On sign $\bar s$ it is zero. On sign $s$ it is a multiple of $\psi$. In the exchanged pair this is impossible unless zero by the active good axis, and on the mixed system it is the fixed marked class. This proves the claim in every case.

## 4. Simultaneous full rank

Quotient out the fixed uniform right and left kernel spaces of §2 in (4) of oneprime.md. The remaining matrix on either system has the form $H_0+Q^{\rm t}CP$, with $C$ replaced by its transpose on the other system. Here $P,Q$ are the projections to the nonuniform second-coordinate residues on the two sides. They are well defined on the quotients. By §3 there is no right kernel vector of $H_0$ in $\ker P$, and no left kernel vector in $\ker Q$.

For completeness these hypotheses imply that a uniform random $C$ gives full possible rank with probability strictly greater than $1/2$. In bases adapted to $\ker P,\ker Q$ only the complementary rectangle varies, and it is uniform there since $C$ is unrestricted. Pivot first on the fixed block between the two kernels. The remaining rows in $\ker Q$ must be independent on the complementary columns, and the remaining columns in $\ker P$ independent on the complementary rows. Pivot on these too. The remaining rectangle is uniform, by restricting the free entries to the remaining rows and columns and translating by the other entries. More explicitly, after changes of complementary bases the last two fixed blocks are identity matrices with zeros elsewhere. Their pivots simply discard those rows and columns of the variable rectangle. The full-rank probability for a finite uniform rectangle over $\mathbf F_3$ is at least $\prod_{j=1}^d(1-3^{-j})>1/2$, with $d$ the smaller size. This follows by exposing successive vectors and summing the finite geometric tail bound.

As transposition preserves uniform measure, the two success sets have nonempty intersection by the union bound. Therefore no further simultaneous condition costs any dimension. The difference of the final dimensions is unchanged by (5) of oneprime.md, and full rank after removing the fixed spaces gives exactly (2). All switches use one family and one scalar at its final specialization.

## 5. Remaining mixed calculation

For the stated target indices the total first dimensions on $E_1,B$ equal the rank lower bounds plus the respective total first torsion dimensions zero and one. Hence both signs are Kummer there and the three-primary Tate–Shafarevich groups vanish by composition, as in oneprime.md §5. On $W$ the opposite three-dimensional system has the torsion line $(t+\alpha)e_1$ and the independent $\alpha e_1$. If the first obstruction pairing on this side is nonzero it has rank two, since it is alternating and kills the torsion line. Its radical is exactly that line. The first system on the other side has dimension one and hence zero obstruction pairing. Under the mixed odd rank hypothesis the sum of these radical dimensions, two, is exhausted by rank and torsion. Thus every class lifting through length two on either sign is first Kummer. Induct on length by subtracting a compatible Kummer of the first class and dividing by $\lambda$, using bottom exactness. Any length-$j+1$ Selmer class then reduces to a global Kummer at length $j$. This is enough for the finite precision return to the original lattice of paper/properprecision.tex, with one additional layer.

This final nonzero mixed pairing, the Euler tuning and the stated arithmetic and geometric hypotheses remain separate requirements. In particular (2) by itself does not make the original line mark globally Kummer.
