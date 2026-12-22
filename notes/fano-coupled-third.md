# A third-digit test in the full Sylow case

Argument for audit. 21 December 2026. I use [fano-coupled.md](fano-coupled.md), [fano-coupled-signs.md](fano-coupled-signs.md), and their geometric, arithmetic, finiteness and interpolation hypotheses. I change the **digit** assumptions. The key is to allow a bounded supply of new bottom classes to remain in each primary radical. A third digit makes them detectable by the opposite grade's middle classes at the next layer. This does not require a uniform bound on the exponent of a Tate–Shafarevich group.

## 1. Hypotheses and claim

Use the full Sylow $P$ with any of the four signs in fano-coupled-signs, the same letter $s$ for the negative involution, the outer characters $\alpha,\gamma=\alpha\chi$, the base field $k$, and the line and sign field $L$. Write $M_+=M$, $M_-=M\chi$. The middle factors are $E_\pm$. Write $Z_i$ for the bottom line of $M_i$, and
$$
              R_i=M_i/Z_i,\qquad L_i=Z_i^\perp\subset M_i .
$$
This use of $R_i$ always means the quotient coefficient module. For the partial bottom kernels called $R_A,R_B$ in fano-coupled I will write $K_A,K_B$.

Keep the first-digit gauge and full middle algebra of that note. Instead of its third assumption suppose the following.

1. There is an integral lift of $z$ spanning a line preserved **modulo $\lambda^3$** by the whole semilinear action. Here $T=\chi T_3(J)$ and $\lambda^2=-3$. Write $z$ for the lift, using a basis completing it in $T$. Hyperbolicity of the lift is not required. Modulo $\lambda^2$ take the constant lift of the residual pairing as in the earlier notes. A basis with this pairing modulo $\lambda^2$ is possible with the specified lift of $z$ since its norm, zero residually, belongs to $3\mathbf Z_3$.
2. For $g\in G_L$, write
   $$
      R(g)=1+\lambda f_g+\lambda^2 j_g\pmod{\lambda^3},\qquad
      \nu(g)= (j_g)_{zz}-(j_g)_{hh}.
   $$
   Use ordinary integer representatives for $f_g$. Assume $\nu$ is not identically zero on $G_L$.
3. Define $w(g)$ by reducing the component of $R(g)z$ in the chosen complement to the integral line, divided by $\lambda^3$, modulo $\lambda$, for $g\in G_L$. Thus $w(g)\in R_+$. Assume either its top component is not identically zero or its values are middle-valued and
   $$
       w(g)\ne(a(g)I-f_E(g))v\quad\text{as functions on }G_L
              \quad\text{for every }v\in\mathrm{Hom}_\Gamma(\alpha,E_+).
                                                                 \tag{1}
   $$
   Here $a(g)$ denotes the common first digit on the outside factors.

The two maps $\nu,w$ are additive on $G_L$. For $\nu$ use that every first digit there is triangular with identical outer scalar. For $w$ use the preserved line modulo $\lambda^3$. Conjugation acts trivially on $\nu$ and by $\chi\alpha R_+$ on $w$. Indeed the ratio of the outside diagonal entries of the action on the line and the top quotient modulo $\lambda^3$ has leading discrepancy $\lambda^2\nu$ on $G_L$. The top quotient used here is by the perpendicular of the lifted line, which is preserved modulo $\lambda^3$ by the similitude. In the chosen basis its defining functional agrees with the old top functional modulo $\lambda^2$, so the ratio on $G_L$ gives the same difference of diagonal entries. For $w$ use the coefficient of the first projective discrepancy of the line, carrying the extra sign of $\lambda^3$. Scalar twisting does not change the two maps. They vanish on a scalar inertia. The assumptions are preserved by the disjoint prime-to-three changes in the initial preparation.

**Conditional claim.** Under these conditions the same rational-point conclusion as in fano-coupled holds. Neither the three-digit stable line nor either nonvanishing condition is claimed to be automatic.

## 2. Two local formulas

Use the ordinary notation $A,B$ for the two primary Selmers, with alternating pairings $C_A,C_B$. All twists in this argument after the initial preparation are at fresh good places split in $L$. Call the initial protected places old. Write $S_i$ for the primary grade under discussion. Use $\mathcal Q_i$ for the Selmer group on $R_i$ with the projected local Kummer conditions. It includes the projection of $S_i$, but can be bigger. Use $\mathcal L_i$ for the Selmer group on $L_i$ with pulled-back local Kummer conditions. Its image in $S_i$ is precisely the subspace killed on passing to the top.

### Outer symmetry

Take $N(m)=\beta(m,z)z$. Suppose $b,c\in S_i$ have zero old local values and their images by $N$ belong to $S_i$. At each new split place $q$ write $r_b(q)$ for the top coordinate of the normalized inertia reading on $b$ and similarly for $c$. Then
$$
 C_i(Nb,c)+C_i(Nc,b)
       =d_0\sum_q \nu(\operatorname{Fr}_q)r_b(q)r_c(q),\qquad d_0\ne0 .
                                                               \tag{2}
$$
Here and below the constants are fixed conventions for the pairing, uniform across split primes. As in fano-coupled §6 use the self-adjoint equivariant lift of $N$ through $\lambda^2$. Subtract the formulas on $(Nb,c)$ and $(b,Nc)$. Their global terms agree, so only local lift discrepancies remain. At a split site a representative of the local torsion with inertia $m$ gives a lift with coefficients obtained from the differential of $m/\lambda^3$ in lattice notation. Comparing the lift for $Nm$ with the $N$ image of the one for $m$ leaves the unramified first layer with Frobenius value
$$
                   (j_gN-Nj_g)m=\nu(g)\,\beta(m,z)z
$$
for the Frobenius $g$, up to the normalization unit. Here both the line and its perpendicular are stable through the second digit and the top functional may be read in the constant basis on $G_L$. Scalar factors, including local units of the twist, contribute nothing to this commutator. The graph normalization is possible since the fresh scalar valuation is one. Cupping with the other residue gives (2). At untouched good places the comparison is unramified. At old places it contributes zero.

### A projected primary test

For $y\in\mathcal L_i$ with zero old local classes and $b\in\mathcal Q_i$, there is a relative primary entry
$$
                         \Psi_i(b,y).
$$
Use the usual primary cochain formula with the projected length-two module, i.e. divide the two-layer module with projection $M_i$ by the two-layer lifted line. The kernel is $R_{-i}$. Pair it with $L_i$. Locally on $b$ use the projection of a two-layer Kummer lift of a first Kummer preimage. This is well-defined: at old places the possible difference pairs to zero since $y$ is locally zero. At a new split place all ambiguity is in the projected first Kummer condition. Indeed, if the preimages differ by a bottom first Kummer, choose its local lift by dividing the bottom torsion as above. Its projection to the two-layer quotient is zero, by the three-digit stability. The rest of the ambiguity is just a projection from the kernel. There is no issue of noninjectivity on the bottom there since the residual action is trivial locally. Elsewhere at good places use unramified lifts and the vanishing of the unramified cup. The usual differential and primitive calculation therefore gives a bilinear entry independent of choices. In particular
$$
       \Psi_i(\bar b,y)= C_i(b,\operatorname{im}(y))
           \quad(b\in S_i,\ \bar b=b\bmod Z_i).                   \tag{3}
$$
One can take the actual two-layer lifts and project them to verify this. The pairing of the quotient coefficient with $L_i$ is literally the old one.

The change of $\Psi_i$ under the last neutral switches used below has the same cup-primitive formula as the change of the ordinary primary pairing, with $b,y$ in their quotient and submodule respectively. Indeed use the projected module in the proof of formula (8) of fano-interpolation. The change of its action on the two-layer quotient is the same scalar twist. The first-layer representatives in this use are unchanged and vanish at the new sites. Elsewhere local identifications and lifts commute with projecting to the quotient. In particular, the commutator entries still use the residual pairing $R_i\times L_i\to\mathbf F_3$.

### Secondary cross entry

Let $x\in S_{-i}$ be a bottom class represented by a scalar times $z$ with zero old scalar local classes. Suppose $x$ is in the primary radical and let $X$ be a two-layer Selmer lift. Its projected residual cocycle can be made literally the given $x$. Modulo the lifted line the remaining layer is a cocycle $\bar X$ in $R_i$. It belongs to $\mathcal Q_i$. At old places use the trivial bottom scalar class to correct in the lifted line, leaving a first-layer Kummer in the other grade. At new split sites use the bottom division just given; project away the remaining kernel as in the definition of $\Psi_i$. Unramified places are immediate. For $y$ as above whose image is in the primary radical, the secondary pairing with the image of $y$ is
$$
 C_2(x,y)=\Psi_i(\bar X,y)+d_1\sum_q
      \beta\bigl(w(\operatorname{Fr}_q),m_y(q)\bigr)m_x(q),
                                   \qquad d_1\ne0 .               \tag{4}
$$
Here $m_x$ is the bottom scalar residue and $m_y$ the full $L_i$ residue. The sign convention on $C_2$ uses the lift on the first argument. Permuting the two arguments gives the same or the negative entry by adjunction. Any such common nonzero normalization is immaterial.

To check (4) use the cochain obstruction for lifting $X$ to a third layer. In this three-layer module the integral line spans a stable three-layer submodule. Modulo it a lift of $X$ is a two-layer lift of $\bar X$ since the residual projection of $X$ is bottom. Thus the global differential and primitive used against $y$ are exactly the ones for $\Psi_i$ after projection. At a new split site divide the point with numerator $m_x z$ three times, giving the differential of $m_x z/\lambda^4$. Its projection modulo the lifted line is solely in the last layer, an unramified character with Frobenius $w(g)m_x$. The rest of the local Kummer lift, obtained after subtracting this scalar lift, projects to an allowed local lift for $\Psi_i$. This follows by lifting the remaining first-layer Kummer in the opposite grade and using the preimage property of Kummer conditions for a subkernel of an isogeny. Thus the only discrepancy after cupping is the displayed local sum. The old local discrepancy pairs to zero and good unramified terms vanish. This proves (4) also for nonisotropic integral lifts of $z$ as specified in §1.

## 3. Simultaneous singular words

Use the simultaneous word algebra of fano-interpolation §§6,12. Generators for the first digit are labelled by their actual inputs and can be distinguished even when their ordinary first-digit values agree. The following records are made in addition to their ordinary evaluations.

* For $\nu$ take the triangular extension from the scalar $\alpha$ to the scalar $\gamma$, with zero extension on the group generators and $\nu(g)$ on each digit generator. Include the analogue in the reverse direction.
* For $w$ take the triangular extension from $\alpha$ to $R_+$, with zero extension on the group generators and $w(g)$ on each digit generator. Include the sign twist and the Tate dual extensions with the transposed digit generators as in the word involution.

For example in the first $w$ extension the residual action is the direct sum, and the digit generator is
$$
             \begin{pmatrix} f_g\bmod Z & w(g)\\0&a(g)\end{pmatrix}.
$$
These records have the correct equivariance for physical interpolation: all digit generators transform by conjugation with the extra $\chi$, by §1. Every matrix on a scalar inertia of first digit one is identity. Both extension blocks are unchanged by adding the local twist scalar. The $\nu$ extensions are their own Tate duals with the natural identification. Separate prescription of a block and of its transpose on a **literal dual over the involution** is not intended. We prescribe evaluations of a word before applying the involution.

The ordinary image on $M_+,M_-$ consists of independent lower triangular matrices with full middle block and equal outer scalars on each grade, as in fano-coupled §4. The two $\nu$ blocks, with distinct ordered source and target, can be prescribed separately on the ordinary kernel. Indeed they constitute nonsplit two-factor modules by the nonvanishing in §1, whereas the ordinary image is a product of algebras on two disjoint sets of simples. The off-diagonal maps are isolated by the left and right projectors of the arrow.

We also require four independent middle entries on that kernel: the $w$ blocks to $E_+,E_-$, with zero arrow to the respective top, and the two dual blocks. We verify them. In the proof write $D$ for the ordinary image, and $I$ for the kernel of evaluation there in the algebra of words. The image of $I$ on one additional extension has only the new off-diagonal block, so its values are stable under left multiplication on the target and right multiplication on the source by $D$.

If $w$ is middle-valued, focus on the submodule consisting of this middle target plus the new source. If $I$ acted trivially, the module would factor through $D$. On the ordered pair $\alpha\to E_+$ the radical of $D$ modulo its square has just one copy of the indicated full matrix block, that of the ordinary arrow from the top to the middle. Every extension between these two simples factoring through $D$ therefore has this extension class up to scalar. Explicitly the block idempotents split the underlying space into the two simple spaces, and the off-diagonal ideal acts by a scalar multiple of its given matrix by the full matrix actions. But the ordinary extension on the rotations is nonsplit: the addition of an $E$-vector to the top basis cannot remove the term $-v$ of $r_v$. The new extension has split residual group action, so the multiple would have to be zero. Its splitting would contradict (1). Consequently $I$ supplies this middle arrow, and likewise the three others.

If the top component of $w$ is nonzero, first use the two-factor quotient in which the added scalar and the top scalar are copies of the same simple. The extension is nonsplit by this component. It cannot factor through $D$ as the outer-to-outer strict block of $D$ belongs to the square of the radical. Hence $I$ has an entry nonzero to the top. Multiplication on the left by the rotation difference on $R_+$ carries this to a nonzero middle-valued arrow. The analogous argument works in each of the other three positions.

For both cases the four ordered pairs are
$$
             \alpha\to E_+,\quad \gamma\to E_-,\quad
             E_-\to\gamma,\quad E_+\to\alpha .
$$
Sandwich elements of $I$ by lifts of the **ordinary block-diagonal idempotents** on the indicated targets and sources. On the additional modules any extra off-diagonal part of a lift has zero product with the inserted off-diagonal entry, so only the ordinary diagonal actions on $R_i$ and on scalars matter. This isolates each pair separately, including from the two $\nu$ entries. Multiplication by the middle matrices gives the entire required row or column. This also allows removal of unwanted middle components on a lift of an ordinary block. We will only use the middle component paired with a middle effective vector, so an unprescribed top component on such a lift does not enter.

## 4. A growth block, including the actual local sums

Use a word $D$ in the singular construction
$$
                          \begin{pmatrix}0&D^*\\D&0\end{pmatrix}     \tag{5}
$$
with zero effective input and output. On **both** ordinary grades its action is diagonal with both outer entries zero and middle $K=\operatorname{diag}(0,1,1)$ in the orthogonal coordinates. Give its $\nu$ entries nonzero values in both directions. Give all four $w$ entries from §3 nonzero first components in their respective column or row.

In each ordinary grade this adds two bottom parameters, two top parameters and two middle parameters. Refer to the two independent kernel positions of (5) as right and left. The first is the kernel of $D$, the second that of $D^*$. One may use the corresponding literal basis values in both positions. Each is an actual homogeneous global class with zero old local classes. Each bottom value is achieved on scalar cohomology and each middle value by a class with coefficients in $L_i$. This follows by solving the physical construction on the submodules, where all auxiliary inversions restrict, and then mapping to the full systems. For a top class its image under $N$ is the corresponding bottom class by commutation. The new solutions on $\mathcal Q_i$ are precisely the projections of the new solutions on the actual grades: just apply the same calculation to $R_i$.

The two local sums of §2 have the following values on these effective classes.

1. In either grade the symmetric form (2) on the two new top coordinates is nonsingular, with zero diagonal.
2. The weighted local sum of (4), **without** any supposition yet on the radical or on $\Psi$, pairs the two new bottom coordinates with the two opposite new middle coordinates by a nonsingular matrix. Both pairings are orthogonal across separate copies of (5).

Here are details for the inference from words to local sums. This is the single-insertion calculation of fano-derivative §4. For the first assertion the column is the top scalar for the indicated grade, and the testing scalar in the same grade is the Tate partner of the opposite scalar. For the second assertion the column is the bottom scalar and the testing vector is in $L_{-i}$, the Tate partner of $R_i$. In the latter calculation **all components** of the testing vector are transported through the adjoint word. In particular if $w$ has a top component it can be paired against actual bottom terms of that vector even though its effective vector is pure middle. This is why one uses the entire $R_i$ extension.

At the physical sites use the same scalar evaluations for all the extra digit generators as for the first digits, including the linear identities for translated columns. Each duplication before padding doubles the product since the two diagonal readings agree. In the antidiagonal elimination of fano-interpolation §6 a pair has types $a_j\pm h_j$, with the same diagonal contribution zero here by the homogeneous input. Thus the two product contributions coincide apart from the evaluated digit. Their sum inserts twice the value on $a_j$, and all unused antidiagonals are zero. The total multiplier from the two duplications is four, nonzero. A scalar congruence carries the inserted blocks by the same congruence. For the word linearization $D=D_0+V H^{-1}Q$ with constant endpoints and upper unitriangular $H$, the added column and row are $H^{-1}Qx$ and $-y^t V H^{-1}$ in the respective evaluations. Inserting the off-diagonal digit therefore gives $-y^t V H^{-1}(\partial H)H^{-1}Qx$, precisely the off-diagonal block of $D$ between $x,y$. The ordinary group generators have zero inserted block. Applied to (5) the insertions are from right to left and the reverse, and there are no same-side entries. This proves the two assertions by §3. The argument is bilinear and valid on any number of simultaneous disjoint systems. Identity gauge types have zero inserted block.

Repeat to make $m$ new top and $m$ new bottom parameters $H_i^0,X_i$ in each grade, with $m$ arbitrarily large even, and $m$ new middle partners $Y_i^0$. Identify $H_i^0$ and $X_i$ by $N$ when taking scalar readings over $G_L$. All these restrictions are independent within their respective lists by the literal designated inertia values. Grow additional pure middle classes as necessary, with zero interaction with these blocks, including a possible single growth to ensure parity. Nothing in this paragraph requires an isomorphism of global cohomology with scalar cohomology. The claims are witnessed by new residues.

After this growth prepare all ordinary and projected markers of fano-coupled §7, using **three identical copies** of the complete preparation, so (2) and the second local sum of (4) on these vectors remain unchanged. More precisely the repeated copies are at the active word level in the same physical selection, with identical test types. The scalar readings on every physical type, including the additional digits, are fixed by the old data. The copies have identical solutions before the padding and duplication operations since the effective old output is zero. In padding take the same total number of copies per original system, with the unused antidiagonals zero. The discarded physical antidiagonals have zero response, independently of self colors. Thus all contributions from the new sites occur in identical triples in the local sums. The old sites are unchanged. At the last neutral switch the selected representatives at all actual new sites are zero, again preserving the two local sums.

The preparations can also be carried on the projected local systems, and on the lower submodule systems. The gauge argument of fano-coupled §7 applies to the projected Selmers because at the protected axes their inertia values are projections **of actual local Kummers**. In particular the gauge after the middle subtraction is zero there on the projected Selmers. One still has to check the full local spaces in the **last** neutral operation. See §5 for that check.

## 5. Controlling the projected primary tests

The two kinds of commutator and the terminal neutral switch of fano-coupled §8 are used on all four systems. We record details for $\mathcal Q_i$. On the full local ambient space of $R_i$ the gauge reading after preparation always has zero top. Indeed the normalized axis inertia used for its construction has values in $R_i^{r_{e_j}}=E_i$, and the middle subtraction has no top. This by itself need not give an invariant gauge, but the **dual** system is $L_{-i}$, a submodule of $M_{-i}$. Its gauge on the full local ambient space takes values in the invariant bottom by restriction of the ordinary calculation.

Use only the following first-type commutators in that operation.

* $[p_0,\delta]$ with a scalar marker difference, whose output is in $\langle h,z\rangle$ on the entire old local spaces.
* $[r_{e_j},\delta]$ with a middle marker difference, whose output is pure middle on those spaces.

These assertions about entire spaces follow by implementing the literal projectors on the full $M_i$ and then taking the submodule or quotient. In particular for the row $C$ of fano-higher §5 the image of $CP^{-1}R$ on the dual system's **entire** local space is in $Z$: $p_0$ fixes both outer coordinates and a rotation moves a middle vector by a bottom vector. Marker-marker commutators have zero row. In this paragraph $P$ denotes the preparation matrix and $R$ its input map, following that proof.

To verify the elimination there, write $B$ for the gauge row, now using subscripts $R,L$ for the coefficient quotient and its dual submodule. The identities from disjointness of blocks and the identical triples are unchanged. In particular
$$
 BP^{-1}B^\dagger=BP^{-1}C^\dagger=CP^{-1}B^\dagger=0
$$
with each adjoint on its proper dual system. In the equation for $m_R$ these imply $B_Rm_R=B_RP_R^{-1}R_R a'$. Applying the preparation output map times $P_R^{-1}$ to the same equation gives zero. In fact the term involving $B_L^\dagger C_Rm_R$ vanishes by the invariant dual gauge and the rotation or permutation differences in $C_R$. The term involving $C_L^\dagger B_Rm_R$ vanishes because $C_LP_L^{-1}R_L$ has image in $Z$, pairing to zero with the gauge in $E_i$. Thus $a'$ is the original old value. Finally $C_Rm_R$ is now determined by that old value and the known $B_R m_R$, whether or not $C_RP_R^{-1}C_L^\dagger$ vanishes. This determines $m_R$ uniquely and conversely solves the equations. In particular the usual literal continuation works for any member of $\mathcal Q_i$ on which both gauge and chosen commutator-product readings vanish. They do vanish: the gauge on the projected Selmer is zero by the protected axes, and the commutator product reads zero even on the full ambient input of the projected module. The latter uses $p_0$ fixing the outer coordinates and rotations acting trivially on the projected middle. The selected lower classes $y$ continue literally by the ordinary calculation, or by functoriality of the same solutions, and remain zero at the old places.

For $\mathcal Q_i$ the only restrictions invisible to arbitrary pure middle markers are the projected $\eta$ in the plus grade and zero in the minus grade. To see this repeat the axis gauge test on adjusted readings on that quotient. If all adjusted readings are zero, the actual gauge is bottom on any local preimages at the three axes; their common image in $R_i$ has to vanish by the three axis conditions. Thus the projected restriction to $G_L$ vanishes, and the inflation calculation of fano-coupled §2 applies also to classes satisfying the projected **local** conditions. Conversely the indicated class is invisible. The same operators yield arbitrary simultaneous middle measurements of all these projected classes, factoring on the subspace from the full grade exactly through its projection. In particular the middle-marker commutators give arbitrary alternating changes on
$$
         \mathcal Q_+/\langle\bar\eta\rangle,\qquad \mathcal Q_-,
                                                                 \tag{6}
$$
as measured on $\Psi$ against the lower classes. This follows by the nondegenerate middle pairing and the change formula in §2. In using these changes on $\Psi(b,y)$ the second argument is represented in (6) by its projected class. Against a projected $\eta$ use (3), so the required entries agree with the actual primary ones. Against the space of the chosen middle partners their prescribed zero rows are compatible with the alternating changes: the restriction to two partners is alternating by (3), and a projected actual vector has the required entry already given by the ordinary form. The pairing with any complement in (6) is completely free. Consequently whenever these partners are made ordinary radical vectors, we may at the same time impose
$$
                       \Psi_i(\mathcal Q_i,y)=0                  \tag{7}
$$
on each of them. This does not affect other ordinary entries. The partners are linearly independent in (6) by their new middle readings.

## 6. The primary matrix choices

In each grade use representatives modulo torsion as in fano-coupled §7. Write $K_i$ here for the kernel on the bottom against the lower subspace of pole zero, **after removing torsion**, and $H_i$ for the pole image. After growth and preparation
$$
                  \dim K_i=m+O(1),\qquad \dim H_i=m+O(1),
                  \qquad X_i\subset K_i .
$$
The pole counts follow from the projected parameters. The new bottom classes lie in $K_i$ by fano-coupled §3: in the partial system the extra arrow at split places is now zero. Equivalently their scalar first lifts have discrepancy modulo the line zero at all new places by three-digit stability and are locally zero at the old ones. Preparations have zero output and the same projected parameter counts. The upper bounds also follow just by counting the extra bottom parameters. The constants are independent of the number of pure middle additions. The restrictions to $G_L$ distinguish these scalar spaces except for the possible inflated bottom $\theta$ and top $p$ in the positive grade, exactly as in fano-coupled §7. We continue using the status $(*)$ of §6 there, which persists since all homogeneous parameters have old data zero and $N$ commutes with every first digit. We will take the parity from that note after adding the sizes of the two extra lists of radical vectors.

First zero the $\eta$ row, retaining a nonzero $\theta$ row if present and $(*)$ is false, by the first two operations of fano-coupled §8. These operations use exactly the first-type commutators allowed in §5. No partner from $Y_i^0$ pairs with any bottom throughout. Indeed all such partners have zero old values, the projected first-lift discrepancy of a bottom class vanishes at fresh sites by three-digit stability, and the scalar and middle variations do not change these entries. The discrepancy formula is the argument of fano-coupled §3 applied to an arbitrary bottom against that partner.

We next use scalar alternating changes on the sum of the restricted scalar spaces as in fano-coupled §8. Each is the restriction of an arbitrary alternating form on the sum. The following more precise choice is needed. Choose a single fixed large integer $d$ dominating all the absolute constant differences of the dimensions in this argument, before making $m$ sufficiently large. We shall arrange the left kernel of $K_i$ against $H_i$ to be
$$
               U_i\subset X_i,\quad \dim U_i=d,
$$
plus just the line of $\theta$ on the plus side in case $(*)$. The two $U_i$ need not be the same. Moreover on the minus side the right kernel must contain a vector of nonzero restricted scalar value **outside** $U_-$ under the identification by scalar readings.

Here is a direct construction. On the common $m$-space $X_i=H_i^0$, the symmetric part of the bottom versus top matrix has full rank by (2) and §4. The subsequent first-type adjustments cannot change that symmetric part: for the permutation commutator the input from a homogeneous pole and its bottom is the same scalar measurement and the variation is alternating there, or apply (2) after the switch. Indeed the homogeneous pole representatives remain literally unchanged and zero at the new sites, and the same is true of their images under $N$. This calculation may also be made on the old pairing before setting the $\eta$ row: the permutation commutator on two such representatives has increments alternating when the arguments are interchanged after applying $N$, since $N$ commutes with the scalar readings on them. To check the latter directly, the scalar readings of a top and its associated bottom agree, all their $R_0$ outer corrections on these readings are zero, and the middle adjustments have no bottom increments.

Choose a totally isotropic $d$-space $U$ for this symmetric part in the common space, contained in the kernel of the possible fixed $\theta$ row on top. Such a space exists for $m$ sufficiently large by ordinary quadratic linear algebra over $\mathbf F_3$. For instance impose the one linear condition, then successively split hyperbolic planes from the nonsingular quotient, as any nonsingular form of dimension at least three over $\mathbf F_3$ has a zero by diagonalization. In the positive grade omit the known zero permutation top direction $p$ on passing to restricted readings: a lift is $\eta$, whose entire row is already zero. The condition on $U$ says exactly that one can zero its rows against all restricted pole classes by extending the prescribed change to an alternating form. The opposite entries, from the common bottom space against the pole copy of $U$, now have rank $d$ by the nonsingular symmetric part. Thus **no nonzero pole from $U$ itself can lie in the right kernel**. Scalar changes here and below have zero increment on the fixed inflation rows.

For detail on completing this rectangular block, take $d$ pivot rows in the common bottom space pairing invertibly against these $U$ columns. Correct all remaining rows to vanish on the $U$ columns by those pivot rows. This does not change the indicated $\theta$ row because of the linear condition already imposed. The residual rows after the zero rows and the pivots are removed inject by scalar restriction modulo $U$, except for the possible fixed nonzero $\theta$ row. Discard that latter row temporarily, and use pole columns in its kernel. All now-allowed alternating changes on the restricted scalar sum modulo $U$ preserve the previously set entries in the $U$ rows and columns. The dimension of the remaining column space is at least $m-d-O(1)$, whereas the remaining row space has dimension at most $m-2d+O(1)$, strictly smaller by our choice of $d$. Thus a full-row-rank completion is possible even with the old entries. For two subspaces of an ambient space with the second strictly larger than the first, an alternating form restricting to full row rank exists: pair the common basis in disjoint pairs, using an extra column outside the intersection if the common dimension is odd, then assign distinct remaining columns to the rows outside the intersection. For a minor so obtained, the determinant polynomial after adding old entries has nonzero top homogeneous part and degree at most two per variable. Hence some assignment over $\mathbf F_3$ gives a nonzero determinant. The possible omitted nonzero $\theta$ row is independent by the kernel restriction. This proves the desired left-kernel statement. The opposite right kernel has dimension at least $d-O(1)>0$ and is disjoint from the scalar copy of $U_-$ by the pivots, proving also the right-kernel assertion.

For each $i$ choose $d$ partners $Y_{-i}\subset Y_{-i}^0$ paired nonsingularly by the second local sum of §4 with $U_i$. This is possible by its full rank. In case $(*)$ also choose a negative class $y_*$ over one of the opposite right-kernel poles just obtained which is orthogonal to the entire bottom. This is possible by correcting the lift by classes of pole zero as in fano-coupled §8. Its pole is independent on restriction to $G_L$ from all the bottom readings of $U_-$.

Finally use the middle changes (6) to arrange the following primary radicals modulo torsion:
$$
 \begin{array}{c|cc}
    & + & -\\ \hline
   (*)\text{ false}& \eta,\ U_+,\ Y_+  & U_-,\ Y_-\\
   (*)\text{ true} & \eta,\theta,\ U_+,\ Y_+ & y_*,\ U_-,\ Y_-
 \end{array}                                                       \tag{8}
$$
and impose (7) on $Y_\pm$. The precise matrix completion is as in fano-coupled §8. All chosen partner rows and the possible $y_*$ can be set to zero on the rest since they already vanish against the bottom, are independent modulo bottom and inflations, and the $\eta$ row was set to zero. Mod out by prescribed radical vectors, split off the nonsingular bottom block, match its residual radical to partners by the injectivity of its pairing against the quotient, and complete with an arbitrary alternating change away from the bottom on the remaining even-dimensional space. The parity required in (8) is the same as in fano-coupled because $2d$ is even. Equations (4),(7) give nonsingular secondary blocks
$$
                      U_+\times Y_-,\qquad Y_+\times U_- .       \tag{9}
$$
All selections through here are made by the single neutral commutator product after preparation.

## 7. Independently filling the remaining secondary entries

Use the argument of fano-coupled §9 with one change: enlarge the field in the **direction** construction to a finite Galois extension $L'/k$ over which every selected positive residual cocycle in (8) is zero. Use the common kernel within $G_L$ of its restrictions; the extension over $L$ is elementary abelian of exponent three. No opposite readings need be killed in this field. Every gauge marker inertia used to form $\delta_0$ lies in $G_{L'}$. At the corresponding prime the residual readings are zero on inertia, hence also on Frobenius by the transverse graph, since these places were split in $L$. Thus each such column is still an unramified local column at a split place upstairs. The first digit on the product is one, and all chosen representatives of both grades, including those outside (8), still vanish on it.

Now the affine and mixed-difference formulas of fano-secondary apply to **all** positives $x$ in (8) simultaneously. Nothing there uses that the finite group is faithful on $M$; over $L'$ each $x$ is literally zero as required. Use two-layer lifts $X$ with prescribed residual cocycles, choosing bottom-valued representatives on $U_+$ and lower representatives on $Y_+$. The opposite representatives stay fixed. For $g$ acting through $P$ and $h\in G_{L'}$ the accessible mixed coefficients on all entries have the common form
$$
                 -\beta\big((\rho(g)-1)w_x-x(g),y(h)\big),
                        \qquad w_x=(X/\lambda)(\delta_0).        \tag{10}
$$
Here $X/\lambda$ is read only where the residual value is zero. For $x\in U_+$ the vector $w_x$ belongs to $Z$. Indeed $\bar X$ of (4) belongs to the projected negative Selmer, whose gauge reading is zero by §5. It follows also that (10) has zero components on $U_+\times Y_-$ and $Y_+\times U_-$: the first uses this bottom assertion and the other uses that the top of $\rho(g)-1$ vanishes for $g$ in $P$.

We use the following readings on the right of (10). The opposite middle marker differences are zero on **all** positive representatives. Their products therefore belong to $G_{L'}$. They give arbitrary pure middle readings on $Y_-$ and, if present, on $y_*$, zero on $U_-$. Opposite scalar markers likewise belong to $G_{L'}$ and allow arbitrary independent bottom readings on $U_-$ and top reading on $y_*$ if present, because the corresponding restricted scalar spaces are disjoint by §6. The other bottom readings of such markers are not specified. These are actual products of inertia elements at the preparation primes, still unaltered after the last primary operation.

We can prescribe the following secondary entries, keeping (9):
$$
 \begin{gathered}
             C_2(\eta,\text{entire negative radical})=0,\qquad
             C_2(Y_+,Y_-)=0,\\
          (*)\text{ true}:\qquad C_2(\theta,y_*)=1,\qquad
                     C_2(U_+,y_*)=C_2(Y_+,y_*)=0.             \tag{11}
 \end{gathered}
$$
To see the needed span, use the following order, each time allowing unspecified values on later entries.

1. With $g$ over the permutation and the opposite scalar readings just described, the $\theta,y_*$ coefficient is the permutation character times the top reading of $y_*$. The entries of $\eta$ against $U_-$ are the permutation character times the independently available bottom readings. A difference $(\rho(g)-1)w$ has zero outside coordinates for this $g$, so it does not affect either assertion.
2. To set the $\eta$ row on the remaining opposite vectors, take the sum using $g$ over the first two axis rotations with the same chosen middle functional, outputting $e_1,-e_2$ respectively in the opposite grade. The terms from $w_\eta$ cancel since the two tested middle coefficients of the differences are both minus its top before the output signs. The two middle coefficients of $\eta$ are opposite nonzero units, so the sum after the output signs is nonzero. The $\theta$ entry against $y_*$ is unchanged by the same cancellation and the previously set bottom readings are unchanged.
3. Take $g\in G_L$, hence trivial on the residual representation and on both fixed inflations, but **not** necessarily in $G_{L'}$. The values $x(g)$ on $U_+$ exhaust the bottom scalar measurements by restriction, or by the positive marker differences. Paired with the top of $y_*$ these give every entry on $U_+\times y_*$. Any effects on $Y_+$ rows are allowed at this step.
4. Finally take $g\in G_L$ with prescribed middle readings on $Y_+$, possible by positive middle markers. Against the pure opposite middle readings these give all $Y_+\times Y_-$ and $Y_+\times y_*$ entries by nondegeneracy. They have no effect on any previously set entries.

For clarity about simultaneous extraction, the secondary outputs are polynomials of degree at most two on the binary directions since all opposite readings on $\delta_0$ vanish. The primary changes are linear on the fixed representatives as in fano-coupled. On any finite array of directions the full vector of mixed coefficients, including entries to be protected, can be made to have **every** off-diagonal coefficient in the span of (10), and any prescribed elements of that span on the designated cross-block pairs. Indeed in each later selection use a balancing group of Frobenius type $\delta_0$ as well as types multiplied by the chosen commutators. Their total multiplicity is zero modulo three, so the common evaluations at $\delta_0$ disappear. Each commutator using a private inertia of one earlier direction contributes (10) to precisely the mixed coefficient for that earlier direction. This is the primitive calculation of fano-secondary §5, with its regular module taken over $L'$. Thus every linear projection of the secondary changes killing the stated span is a **linear** function of the binary variables, and vanishes at the origin. Require all these projections and all primary changes to be zero. In particular the two blocks (9) are preserved. On a basis of the mixed span prescribe arbitrarily large disjoint identity cross arrays and zero other cross coefficients. The Fourier and binary-cube bound of fano-coupled §9 gives simultaneous attainment of the desired changes in the span with all those linear constraints. This argument accounts for the unrestricted one-direction terms; no assumption about them vanishing is needed.

## 8. Conclusion

The matrix of secondary entries now has the entire $\eta$ row zero and full rank equal to the dimension of the opposite radical modulo torsion. Indeed in the first case use the two invertible blocks (9) and the zero $Y_+\times Y_-$ block; in the second case first expand by the $y_*$ column in (11). Every nonzero column combination therefore has nonzero image in the opposite Tate–Shafarevich group. The image of the positive radical has dimension at least that rank and at most one more, by the fact that these entries factor through the images of the primary radicals. Its dimension has the same parity as the opposite one by fano-coupled §10. Consequently that image has dimension exactly the rank. Its kernel is precisely the line of $\eta$, proving the claimed Kummer condition.

The hypothesis on $\nu$ in this argument is a way to separate the residual opposite pole from its bottom partners. If $(*)$ fails there is no such marked separation to impose. If $(*)$ holds, the important restriction in this proof is the simultaneous prescription of $\theta$ against $y_*$ and of $\eta$ against the bottom. A forced equality of the scalar readings can tie those entries and the proof as given does not resolve that remaining case without the second-digit difference. The test (1) and the existence of the lifted line through $\lambda^3$ are also additional hypotheses here.
