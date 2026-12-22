# Rank and paired length-two tests for scalar third columns

Proof for audit, 22 December 2026. Read with fano-grid-reciprocity, fano-grid-height, fano-grid-shared, fano-grid-derivative, fano-grid-finite and the pointed and omitted-axis calculations. Assume their common geometric, arithmetic, interpolation, ordinary and higher variation hypotheses, including finiteness on all sign twists as usual.

Use the assumptions of fano-grid-shared, but take
$$
                     C_0=t I,\quad t\in\mathbf F_3.
$$
Keep $\delta=r^ta$ and $\theta_2=0$. We show:

* For $t\ne0$ the first and second ordinary preparations of fano-grid-shared apply verbatim with its fixed old test. In the absence of a forced $dZ$ this suffices already. In the presence of that extra class one can use fano-grid-derivative in place of fano-grid-shared §3 when the split derivative is non-inner.
* For $t=0$ the split derivative when non-inner suffices regardless of the heights. There can be many $eZ$ in the negative second-neighbor radical. We need one freely generated pair per such direction. These directions occur at length exactly two on the finite groups. They exhaust the possible matching opposite-grade defect.

These assertions are conditional on the preceding notes. We do not assume that the split derivative is always non-inner. In the $t=0$ calculation it is simply the second-digit mixed column $b_{3,Z_3}$ on the third lattice.

## 1. Common preparations

Retain the notation $C,D$ of fano-grid-shared for the negative first Selmer groups on $J_1,J_2$ respectively, mod gauge. Distinguish $\mathcal C_D$, the ordinary pairing, from its underlying space $D$. In $D$ write $Y$ for the pure middle subspace and $F$ for the pure plane subspace. Normalize with the scalar gauge of the notes.

Make all initially protected places split on $\chi$, and repeat the original old local data a large even number of times prime to three (a power of two, at least eight) as in fano-grid-height §§2–3, prior to imposing any inert conditions. This retains full action on the necessary finite fields. In particular one can impose total ramification at an unramified prime to guarantee disjointness. At the repeated old places retain the same local cube class and initial choices. The twisted sign presentations at a split place are identified once for all copies. We take the original old set to include the archimedean places. Extra places of good unramified local condition require no terms.

Work at first before the common split preparations. Put
$$
   W_*=\bigoplus_{\text{original old }w}H^1(k_w,\mu_3),
   \qquad 2b=\dim W_*.
$$
In particular $b$ is even. On $U=\langle H,Z\rangle$ the coefficient metric is hyperbolic. Write $\mathcal L\subset (U\oplus E)\otimes W_*$ for the sum of the original old local Kummer conditions on $D$. This is Lagrangian by local duality. Let $W=W_*\oplus W_0$ be the scalar character space of fano-grid-height §3 with zero gauge reading. Put $m=\dim W_0$. After the scalar cuts and all inert choices,
$$
       D_0=\mathcal L\oplus (U\oplus E)\otimes W_0,\qquad
                       \dim D_0=5(b+m).                         \tag{1}
$$
Indeed there is no inert graph restriction on $D_0$ beyond being unramified away from the allowed places. Poitou–Tate gives every old localization with the stated gauge. Adding further inert sites changes $m$ by their number.

For a plane line $l$ put
$$
  F_l=\{u\in W:ul\in D_0\},\qquad Q_l=\beta(l,D_0)\subset W .
$$
Each of these has the old local space plus $W_0$. Let $P$ be the plane projection of $D_0$. For every plane line with nonzero mixed second column $b_l$, the rank of its pairing against $Y$ can be made unbounded as in fano-grid-reciprocity §3. We use the following quantitative version when $t=0$. Choose all but $O(1)$ of the inert sites to be axial, using inverse pairs, repeating all needed axes. For $l$ with nonzero $H$-coordinate, $b_l$ is a nonzero multiple of $a$. Then
$$
                      \operatorname{rank}\mathcal C_D(F_l l,Y)
                                      \ \ge\ m-O(1).             \tag{2}
$$
To see this, prescribe independent residues there with zero values at the originally protected places up to bounded codimension. The ray constraints have bounded dimension. On each axis take the middle direction paired nontrivially with its column. The diagonal form on the uncut coordinate spaces has full rank by the normalized local residue formula. Imposing both sets of boundedly many linear restrictions costs at most the sum of the codimensions. No main term in (2) is lost.

For $t=0$ all the other assertions just used also hold with $C_0$ zero in the indicated formulas. For $t\ne0$ and $l$ having nonzero mixed column, one can arrange (2) on all axes, since the column then is a nonzero scalar times $a$. If required one can make the total number of retained inert identity supports large but fixed before taking the large axial family. The three-axis parity choice of fano-grid-reciprocity §2 and the identity choice allow independent prescribed parities of $\dim C_0^{\rm Sel}$ and $m$; here $C_0^{\rm Sel}$ denotes the pre-growth $C$, to avoid confusion with the matrix $C_0$.

The split preparations used below are the invertible ordinary observations and the pure common middle growth operations of fano-grid-shared and fano-grid-derivative. They have zero effective old correction. The plane and middle split on $J_2$ at every one of their physical sites, and both scalar columns on the plane have identical digit $c$. The plane systems have the same invertible Schur realization. Therefore, in the notation of (1),
$$
                D\simeq D_0\oplus G_-,\qquad
                \Sigma_{A_2}=G_+ ,                                \tag{3}
$$
where $G_\pm$ are the pure free middle additions of dimension $g$, with zero localization at all earlier places. Their contribution to $C$ and to the opposite $J_1$ system is the same corresponding pure addition. For $J_3$ they also have identical middle coordinates. Invertibility of the scalar system on the plane of that lattice means triangular invertibility on any nilpotent extension left by $\theta_3$. At all these sites $a=\delta=0$. The old projection on the plane acts identically on both coordinates, commuting with old plane projections and the identification of $F_l,Q_l$ above. There are no additional scalar characters. Old rank witnesses for (2) are preserved since both mixed second columns on $J_2$ vanish there.

Here are two details used repeatedly.

1. The pairing on $F_l l$ against the part with coefficients perpendicular to $l$ is fixed by plane variations. When $b_l=0$, the first digit is scalar on $l$, and the second digit stays on $l$ at all the fresh sites in question, this pairing is just the sum of the old local fixed blocks. Use a global two-layer cochain lift supported on the plane line, which pairs identically to zero with the other argument. At each of the fresh sites choose a local Kummer lift of the line supported there through two layers, which is possible by directing the scalar torsion numerator along the line; this uses its second digit.

   At the initially protected places use the original local terms from the lift formula. Each term is a well-defined bilinear form on the indicated local Kummer spaces: a change of lift in the line still pairs trivially, and a difference between local Kummer lifts is a kernel-layer Kummer, orthogonal to the second argument. Equivalently make the computation on restriction to the sign field and divide by two. This shows the rank is exactly the rank of the sum of the local forms, since the prescribed old projections are surjective. In particular that rank is either zero or grows with the initial repetition. The common growth blocks do not affect these local pairings.
2. After killing the relative positive row of $x$ on $J_1$ we have $dH\in\operatorname{rad}\mathcal C_D$. We can add every
$$
                 \omega\otimes\beta_U,\qquad
                 \omega\in\bigwedge^2(W/\langle d\rangle)^\vee     \tag{4}
$$
on the plane, pulling back by projection. All scalar coordinates here are those of (1). The ordinary marked controls and the negative middle completion are as in fano-grid-reciprocity §§4–5. For many growth blocks use their independent private readings, as detailed below. In particular once the left kernel on the pure plane $F$ against the whole of $D$ has been reduced to a prescribed space $K$ with even $\dim(D/K)$, the ordinary radical can be made precisely $K$ and $\mathcal C_C$ nonsingular if $\dim C$ is even. Indeed after splitting the block on $F/K$ with partners the residual coordinates inject in the middle. The two projected middle alternating changes, though correlated, have full individual ranges. Each nonsingularity probability is at least $5/8$, enough for simultaneity.

## 2. Nonzero scalar

Assume $t\ne0$. Use the test (2) of fano-grid-shared §1 to decide whether $dZ$ belongs to the ordinary radical. Write $\iota=1$ if so and $0$ otherwise. Take $g=\iota$, $\dim C$ even and $\dim D\equiv1+\iota$ modulo two. Thus $m+b$ is odd.

Only the anisotropic line
$$
                         l=tH+Z
$$
misses (2). If $\delta\ne0$, use the fixed pairing against its perpendicular $l'=-tH+Z$ from fano-grid-reciprocity §6. For this purpose choose an axis on which $\delta\ne0$ rather than an identity-line prime. Both diagonal second digits are defined, and their difference times $t$ is exactly the nontrivial contribution between the two lines. The extra second-digit terms from $l'$ into $E$ have zero pairing with $l$. Thus this rank grows without bound, by the same bounded-codimension argument on that axis. This suffices for the counting proof in that note. The marked second direction $dZ$ is left in the kernel precisely when prescribed by the fixed test.

Assume then $\delta=0$. If $F_l\ne Q_l$, the inclusion $F_l\subset Q_l$ has codimension at least eight by repetition. For a potential radical candidate in the pure plane of rank one modulo $d$ along this line, subtract a multiple of $dH$ to write the candidate uniquely as $u l$ with $u\in F_l$. Here it is important that $l$ and $H$ are independent and $dH$ belongs to $D$. Unless $u\in\langle d\rangle$, the variable row from (4) has rank at least $\dim Q_l-2$. Hence the expected number of such surviving candidates is bounded by $3^{-6}$. If $F_l=Q_l$, then $D$ decomposes under the two orthogonal projections onto $l$ and its perpendicular (with middle included in the latter). Any nonzero old cross rank between them gives the same probability bound by §1, bullet 1, since $\delta=0$ and the second digit preserves $l$ over the whole sign field. In fact restrict $u$ to the fixed left kernel and use the same row bound.

If all the cross ranks are zero, the component $d l$ of $dH$ is also in the radical, up to its nonzero coefficient; in particular $\iota=1$.

By the old local decomposition and the Lagrangian property that summand of $\mathcal L$ has dimension $b$. Consequently $\dim F_l=m+b$ is odd. On $F_l/\langle d\rangle$ the changes (4) give the full space of alternating forms, because $l$ is anisotropic. Nonsingularity has probability at least $5/8$ and excludes all the needed additional rows on this line.

All other rank-one directions and all rank-two vectors modulo $d$ are excluded with probability tending to one as in fano-grid-reciprocity §5. Rank zero merely tests $dZ$ modulo $dH$. The pure plane therefore meets the radical in $\langle dH\rangle$ or $\langle dH,dZ\rangle$ according to the fixed test. The middle completion of §1 proves the ordinary preparations claimed. Use fano-grid-shared for $\iota=0$, and when $\iota=1$ use the derivative in fano-grid-derivative if it is non-inner.

## 3. Zero scalar and the fixed core of the pure $Z$ row

Suppose $t=0$. Write $Q=Q_Z$ using the $H$-projection without its coefficient unit, and put
$$
 N_0=\ker(D\to Q),\qquad
 R=\{e\in F_Z:\mathcal C_D(eZ,N_0)=0\}.
$$
Then $Q=Q_*\oplus W_0$ and $R=R_*\oplus W_0$ with $Q_*,R_*$ direct sums of the old local spaces. This follows from §1, bullet 1: the $Z$ column is stable through the second digit, regardless of $\delta$. Thus the difference between the dimensions of $Q$ and $R$ is fixed, independent of inert choices and growth. Their equalities and inclusions are determined by the original old local spaces. We have $d\in Q$. Whether $d\in R$ is decided by its old local projection, known from the initial assignments.

For $e\in R$ the remaining row is a functional $L(e)$ on $Q$ vanishing on $d$, since $dH$ is radical. If $d\in R$, whether $L(d)=0$ is already known by the fixed old test in fano-grid-shared §1. Put
$$
 \begin{split}
    s&=\dim(R\cap\langle d\rangle),\\
    i&=\mathbf1_{\{d\in R,\ L(d)=0\}},\\
    \bar W&=W/\langle d\rangle,\qquad
    A=\operatorname{im}(R\to\bar W),\\
    B&=(Q/\langle d\rangle)\cap L(R\cap\langle d\rangle)^\perp .
 \end{split}
$$
Thus $\dim A=\dim R-s$ and $\dim B=\dim Q-1-(s-i)$. The row map reduced to $A\times B$ is well defined, and our available variation on it is the restriction of an arbitrary alternating form on $\bar W$, up to a unit. By elimination of the $d$ row, the dimension of the pure $Z$ radical equals $i$ plus the dimension of the left kernel of that reduced rectangular matrix.

We will achieve
$$
           r=i+\max\{0,\dim A-\dim B\}
            =i+\max\{0,\dim R_*-\dim Q_*+1-i\}                  \tag{5}
$$
as the dimension of this pure radical. In particular it is known before any growth or parity choices. The letters $r$ in (5) and in the expression for $\delta$ are independent. Choose $m+b$ odd, and take $g$ larger than $\dim W$ with $g\equiv r$ modulo two. Set the final dimension of $C$ even by the parity operations of §1. This order of choices is harmless: $g$ can be arbitrarily large of fixed parity after all the inert choices. We then have
$$
                      \dim D\equiv 1+r\pmod2 .
$$

To prove (5) let the variation in (4) be uniform. For unequal dimensions, apply the union bound to the projective lines of the smaller space. The rank of evaluation on a nonzero vector there is at least the larger dimension minus one. Thus failure of maximal rank has probability at most $1/2$. For equal dimensions $n$ and unequal spaces, vectors outside the intersection give evaluation rank $n$, and vectors inside it give rank $n-1$. The total failure probability is at most $1/2+1/3$, by counting the intersection as an extra $3^{-n}(3-1)$ per projective line there.

In the remaining case $A=B$, equality of dimensions and the old repetitions force $i=1$ and $\dim R_*=\dim Q_*$. Consequently $n=m+\dim Q_*-1$ is even by the even repetition and the imposed parity. The variable matrix on this space is an arbitrary alternating matrix added to an arbitrary fixed one, which need not be alternating. It is invertible with probability at least $(1/3)^{n/2}$. Indeed first require invertibility of a leading block of size $n-2$. Conditional on this and all entries except the last alternating pair, the determinant of the last two-by-two Schur complement has a nonzero quadratic coefficient in that pair. At least one of the three values is then successful.

These lower bounds dominate the probability of any other pure plane vector in the radical except $dH$ and the indicated pure $Z$ subspace. Indeed rank-one candidates modulo $d$ in the direction $Z$ reduce to pure $Z$ by subtracting multiples of $dH$. Every other rank-one direction has $H$-component nonzero and has the full rank (2) against $Y$. Thus at most $3^{O(1)}$ candidates in its boundedly many translates remain, each having row rank at least $m-O(1)$ in (4). For rank two modulo $d$, at most $3^{m+O(1)}$ candidates remain by (2) on $H$, and the row rank is at least $2m-O(1)$ as in fano-grid-reciprocity §5. The total failure probability is at most $3^{-m+O(1)}$, whereas $n=m+O(1)$. All constants here are independent of $g$: the plane space and old rank witnesses are the pre-growth ones, and the counts use just the rows on $F$ and the pre-growth pure middle. This proves the simultaneous rank claim.

Apply the middle completion of §1. We have now obtained
$$
        \operatorname{rad}\mathcal C_D
                 =\langle dH\rangle\oplus R' Z,\qquad
         \dim R'=r,\qquad \operatorname{rad}\mathcal C_C=0 .     \tag{6}
$$
Here $R'$ is the actual surviving subspace of $R$. All statements concern the gauge complements.

## 4. All positive growth blocks when $t=0$

Suppose now that the non-inner condition of fano-grid-derivative holds and $t=0$. We specify the growth used in §3. For the space $W$ of (1) take a basis of its dual by evaluations in the negative-sign part of $G_L$, or by linear combinations of these evaluations. They span the dual because no negative character inflates from the rotation group. Use the derivative growth block once for each of these evaluations, with any further zero-input common growth blocks to reach the chosen dimension $g$. Thus in the notation of fano-grid-derivative use the chosen evaluation in place of $I$ at the input where $d(I)$ appeared. The incoming type kills all positive-character evaluations, by its sign. All vanishing requirements on ordinary characters to be retained, including any $\delta$ or rotation character in the auxiliary types, are therefore satisfied. Inputs and symbols have zero rotation because they are over $L$.

Use a direct sum of the effective systems. The regular physical realization uses all recorded split site symbols simultaneously. Each positive free class $G_j$ has old projection zero, old localization zero, response supported on its own block in the physical system, and independent middle readings there. These facts follow exactly as for the single block: the free right kernel has zero old output, so the other blocks see zero input and the corresponding kernels can be taken to have zero coefficient. The left kernel gives the opposite addition. All old scalar systems are carried by the same invertible realizations. In particular each scalar character of the old $W$ that continues as a $Z_3$ projection in the new equations has precisely the corresponding effective test readings there. This is just the scalar inverse, since the first-digit block is triangular and the $Z_3$ row contains only $c$. It agrees with the continuation on $Z$ on the second lattice.

For any positive first class on $J_3$ with $Z_3$ coordinate $e$, the middle belongs to $G_+$ once we pass to normalized representatives. Indeed no mixed column enters the middle when $t=0$; at every inert support the middle vanishes, so the earlier cuts and then ordinary interpolation give exactly this assertion. Subtract this middle class, leaving $r_3H_3+eZ_3$. We have
$$
 \mathcal C_{A_3}(r_3H_3+eZ_3,-)|_{G_+}=\Gamma(e),\qquad
              \Gamma:W\longrightarrow G_+^\vee
                        \ \text{injective}.                       \tag{7}
$$
Here and throughout we read the $e$ on the pre-growth scalar space. To check (7), use fano-grid-derivative §§2–3 with $t=0$, any scalar $e$ in place of $d$, and any $H_3$ component. Its global correction is zero, since the mixed first digit is zero on the entire plane. The second digit from $H_3$ to $E$ is zero and the $Z_3$ mixed column is the derivative itself. Thus precisely the chosen evaluation occurs at the corresponding growth block, up to its known nonzero factor. There are no earlier terms, since $G_j$ has zero earlier localization. This computation needs no global class with $Z_3$ projection $e$ when none exists: it defines $\Gamma$ on all $W$ by the evaluations and computes the row whenever a class does exist. By taking the indicated full dual we have the required injectivity even on $R'$ selected only later.

The ordinary pairings restricted to the common $G_+$ are identical on all three lattices. Indeed the middle first and second diagonal blocks are identical. In the cochain formula take a common middle lift: its differential cupped against another middle input uses only that diagonal block. The old local terms agree by vanishing. At the split sites scalar inertia and the common second diagonal block give identical middle components of the two-layer torsion Kummer lifts. Contributions from plane coordinates are orthogonal.

In all earlier arguments the positive marked row on $J_1$ can be set against every $G_j$ independently. Use a rotation reading with the positive sign and one of the private positive readings on this $G_j$, killing the other $G$ readings. Earlier rotation readings may themselves be corrected to have zero private readings. The $E$ coordinate $Na$ is nonzero on two columns. These commutators vanish on the remaining old relative positive marked entries and all negative-sign characters. The relative tests with a growth term are sums of these ordinary classes and old relative tests, since $G_+$ itself is Selmer. All private negative readings and later negative middle choices are available as in fano-grid-shared. For the newly added **negative** kernel classes use the recorded left growth coordinates, or follow growth by further ordinary invertible observations. The output on the earlier negative relaxed system remains zero. Terminal Frobenii in these choices preserve the entire gauge-complement systems. They do not change (7), since a positive pure plane and a positive pure middle are orthogonal. The same holds for the following additional variations.

After $R'$ is known, choose a subspace $G^0\subset G_+$ of dimension $r$ with the pairing
$$
                          R'\times G^0\to\mathbf F_3,
                 \qquad(e,g)\longmapsto\Gamma(e)(g)               \tag{8}
$$
perfect. By elementary wedges of private positive middle readings of rotation zero set the common alternating matrix on $G_+$ to have radical exactly $G^0$. This is possible by $g\equiv r$ modulo two, and keeps every negative entry and every marked positive entry. In particular
$$
            \operatorname{rad}\mathcal C_{A_2}=G^0 .
$$
Any positive class on $J_3$ with $Z_3$ coordinate $e\in R'$ has the **same** pairing against $G^0$ as (7), because subtracting its middle component makes no change there.

## 5. Finite consequence and compatibility

In the notation of fano-grid-finite write $s:B_2\to A_3$ for the map to the third neighbor and $\bar s:A_3\to B_2$ for its reverse. In the finite groups we claim that
$$
                       eZ\notin 3B_2
                            \quad(0\ne e\in R').                    \tag{9}
$$
In particular these images are independent and none is Kummer. Indeed suppose $eZ=-3b_0$. Lift $b_0$ to a three-layer Selmer cocycle with first projection literally $eZ$ as in fano-grid-finite §3, since $\lambda^3 b_0=0$. The argument there uses only the cut on the ordinary-coefficient $H_3$ line and the formula of the neighboring matrix. It gives a positive first-kernel cocycle on $J_3$ of $Z_3$ coordinate $e$ and finite image $sb_0$. The ordinary-coefficient $H_3$ line cut holds by the inert cuts and invertible scalar preparation. Gauge normalization on $J_3$ uses only the $H_3$ torsion Kummer, since $e$ is zero on gauge inertia and the first digit on $H_3$ is scalar there. Its $Z_3$ coordinate is unchanged.

For each $g\in G^0$ we have $\bar s g=0$ since the map on first layers kills the middle. Thus
$$
               \mathcal C_{A_3}(sb_0,g)
                      =\pm\langle b_0,\bar s g\rangle=0.
$$
This contradicts (8). This argument strengthens the $\lambda^3$-divisibility obstruction to $\lambda^2$ by using the fact that the witnesses in (8) are pure middle classes.

Put $L=A_2\oplus B_2$ and $L_n=\ker\lambda\cap\lambda^{n-1}L$ as there. We have $\dim L_2^{A_2}\le r$, $\dim L_2^{B_2}\le r+1$. By (9) the $B_2$ dimension in $L_2/L_3$ is at least $r$. The perfect opposite-grade pairing on this quotient forces both dimensions there to be precisely $r$. The remaining $L_3$ has dimension at most one, entirely in the negative grade. It vanishes: the perfect alternating pairing at odd levels and perfect opposite-grade pairing at even levels rule out any such nonzero last quotient. Thus $3B_2=3A_2=0$ already. By fano-grid-finite §4, $3B_1=0$.

For the actual two-layer lift $X$ on $J_1^\chi$ we must still impose the secondary conditions of fano-grid-finite §2. That classification works with (6), since the only pure $H$ direction in (6) is $dH$. Every remaining positive test of zero $u$ coordinate is $j+ev$ with $j\in G_+$. In the cubic extraction the term from $j$ is the tensor $\beta_E(Na\wedge j)$ in the positive-character exterior square, injective on $G_+$ by private readings, while the negative-character exterior square term $d\wedge e$ leaves only the prescribed exception $e=d$. The negative private readings can kill all positive middle readings by sign projection, as in fano-grid-shared §4. The other secondary controls and the fixed exceptional calculation of fano-pointed-middle apply as there.

For $\delta\ne0$ use fano-omitted-axis §11. Here is the relevant extra check for (6)–(8). Change gauge to the retained axial inertia $\tau_j$ of that note. Each $e\in R'$ is now normalized by a multiple of $c$ on the corresponding scalar coordinate. This is possible on $B_2$ and $A_3$ using the same correction on $Z$ and $Z_3$ because $k=0$.

All normalized scalar characters of negative sign, including $e$, vanish on the three chosen Frobenii. All common positive middle readings are prescribed zero there jointly, as justified by the retained axes in that section. Consequently every third-neighbor candidate with $Z_3$ projection in this normalized $R'$ has zero reading on these Frobenii, as does $G_+$. The triangular first-digit inverse and projection to the scalar graph give no new candidates. Their entries against $G_+$ are unchanged by the summed primitive. The $B_2$ and $A_2$ ordinary matrices persist, including their entire radicals, by the same zero readings. After the operation return to the original gauge with the **new** scalar coefficient. This transports each member of $R'$ in the same way on the two lattices, so (8)–(9) persist. As in that section the mobile growth system on $J_1$ is unchanged in zero-$u$ classes.

All later higher variations preserve these normalized systems and ordinary entries as in fano-grid-shared §4. In particular they retain (9) by the same argument. This proves orthogonality of $X$ to $B_1[3]$, which here is all of $B_1$. The resulting Kummer assertion gives the return to the original lattice by fano-omitted-axis §9.

**Remaining limitation.** For $t=0$ with inner derivative, (5)–(6) still give the primary rank calculation. In particular if $r=0$ the direct proof works with no growth at all. For $r>0$ the separating map (7) has not been established in this case. For nonzero $t$ and inner derivative the remaining case after §2 is the forced $dZ$.
