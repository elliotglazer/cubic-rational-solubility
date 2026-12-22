# Stopping on the remaining nonunimodular factor

Proof draft, 22 December 2026. This extends properprecision.tex and fano-cylinder-four.md. The point is that the recorded matrix can be taken invertible **between two different lattices** after division by its common recording power. A second set of high rows suffices. The low rows must continue to use genuine integral duality.

## 1. Hypotheses and use

Here is a precise version sufficient for cyclic four with an inverting negative element. A polarized isogeny decomposition has one summand $W$ of odd dimension on which the positive rational algebra is full, and another summand $C$ satisfying the packet, alternating form and parity statements of fano-cylinder-four. The two algebra slots can be prescribed independently over the rational field. The original signed lattice $T$ on the full variety $J$ admits the ordinary stopping presentation and has odd residual parity modulo torsion on the two signs together at the initial twist. The $C$ summand admits the self-dual, rotating presentation of that note, and odd parity in one sign. Use the same interpolation hypotheses and finiteness on the terminal twists as in those arguments. Require no stable unimodular lattice on $W$.

In this situation the same conclusion holds. For $W$ use the saturated intersection $L=T\cap W$, integral for the original Hermitian form $h$, and its dual $L^\#$ in $W$. These are lattices of the actual abelian subvariety and its dual under the polarization, with the same signed and deck conventions, so the residual duality and integral Kummer facts used on a self-dual factor now apply with these two lattices paired. One may equally use the two opposite off-diagonal pairings on their direct sum. In particular the integral inclusion
\[
                         i:L\longrightarrow L^\#
\]
preserves local and global Kummers at every length. The pairing restricted to $L$ also has local Kummer vanishing. It need not be perfect.

The application to odd minimum $a_0=2d+1$ in fano-cylinder-four uses on $C$ the Hermitian form obtained by applying the positive self-adjoint operator
\[
                 (3+\pi)/3^{d+1},\qquad \pi=\lambda I.
\]
Indeed both real values are positive and $3+\pi=\lambda(I-\lambda)$ is $\lambda$ times an integral automorphism. The two elementary lengths before this change are $a_0,a_0$, since reduction after dividing by $\lambda^{a_0}$ is nonzero alternating. Thus the modified form is integral perfect at three. One can take a prime-to-three multiple to clear other denominators. The polarization is defined over the ground field and remains $I$-invariant. The signed algebra uses $I$ on opposite signs and the adjoint rule on the changed $C$ summand is the original one, since $3+\pi$ commutes with all positive and negative operators. Thus the scalar ingredients and recording on $C$ work without change. The product polarization on the enlarged original lattice was only a means of producing the separately polarized factors. Here we use the isogeny between the product and $J$ directly, with its two maps scaled to act integrally. The degree of the original polarization remains prime to three on $J$.

As in properprecision:lattices, choose $r$ so the maps from $T$ to the sum of $L$ and the selected $C$ lattice and back, both given by $\lambda^r$ on the rational space with the appropriate sign, are integral. They preserve Kummers by the same Tate argument. Put $q=2r+1$, $R=q+4$. We must force each active projection through $q$ layers. The original lift height, extraction of a primitive column in each active summand, and the torsion subtractions are unchanged.

## 2. The packet pivots

Let $d_0$ bound the elementary lengths of $i$. Temporarily order coordinates on the two signs jointly as in finalpacket.tex. Choose the off-diagonal part of the hyperbolic recording matrix to act, after division by $\lambda^b$, by a map
\[
                     X:L^\#\longrightarrow L
\]
arbitrary invertible on reduction, separately in the two signs. This is possible for a sufficiently large fixed odd $b$. Indeed $X$ is just a rational endomorphism of $W$ and the half-sum and half-difference argument applies after clearing the fixed saturation loss. Its adjoint acts invertibly between the same two lattices, since they are dual. Equivalently the corresponding bilinear map on $L^\#$ is perfect. Include all invertibles in each residue slot and the old choices on $C$ in the list of tuples. Fix lifts in advance.

The recording precision $B$ can be substantially larger than $b$. Take $d_1\ge d_0+2r+2$ large enough to bound both denominator losses of all normalized operators and their inverses on the list, including on $T,L,L^\#$ and $C$. Set $u=10(d_1+R+1)$, choose $b>10u$ still odd and satisfying the algebra saturation, and take $B=b+5u$. The bounded-codimension assertion of packet:record is for every fixed $B$. Include all the residual fields and all the required action precisions. Use the common retained packet subspaces in the multiplicity coordinates and their duals as in properprecision:records. Choose fixed dot-dual lifted multiplicity bases on the two halves. Every packet below refers to these retained coordinates.

Use the raw matrices of finalpacket.tex on $L$ and $L^\#$, with dual testing rows. Their residual duality after unit removal is perfect. For precision about the matrices, write
\[
 \mathcal C_{A,B}(a)=\text{the varying Hermitian trace matrix of
 continued columns in }A\text{ against columns in }B
\]
for the relevant integral pairings of lattices, with test rows named first. Use the symmetrized trace of packet:hermitian after the same unit-column substitutions for a lattice wherever it occurs. Thus $\mathcal C_{A,B}=\mathcal C_{B,A}^\dagger$. In particular
$\mathcal C_{L^\#,L}$ gives the correct kernel on $L$, and $\mathcal C_{L,L^\#}$ on $L^\#$. To verify this use packet:reconstruction and the two orders of cup exactly as there, or apply its proof to the direct sum with off-diagonal perfect pairing. The symmetrized matrix $\mathcal C_{L,L}$ exists and annihilates every solution on $L$, without asserting the converse. In all these calculations choose the same scalar traces, selected equations and local Kummer projections whenever the lattice is the same. These conventions are important when comparing entries.

At zero take the $P_L,P_\#$ packet columns to be the evaluations of the actual recorded cochains at vectors of $L,L^\#$, respectively, through $B$. These have only the stated local failures at the recording places. This is compatible with unit-pivot removal: choose the complement to the residual image containing the recording inertia output coordinates. Those coordinates are independent modulo the image, as testing by the dual residual packets gives every reading on them by the Frobenius readings in packet:records. More explicitly, one may use all the recording inertia coordinates, since even unretained residual packets have those dual readings. Use the literal local inertia quotient projection at the recording places, where action and cyclotomic character are trivial through $B$. The unit correction of the stated columns then vanishes through $B$.

At zero the block
\[
  \mathcal C_{L^\#,L}(0)_{P_\#,P_L}
                \equiv \lambda^b A_P i_P\pmod{\lambda^{b+3u}}                 \tag{1}
\]
has $i_P$ the inclusion on all packet coefficient slots. Here $A_P$ is unimodular and skew-Hermitian to the indicated precision after division, with the ordinary fixed sign rule after division by the odd power. Indeed for the calculation on packet vectors of $L^\#$ on both sides the trace is just the recording inertia paired with the unramified reading. In the right-hand cup formula the global failure is zero and one pairs the unramified Kummer projection with the inertia. The normalized multiplier is the ordinary local pairing unit. In the other order use the transposed formula. Contributions involving two failures have order at least $2b-d_1$. The adjoint rule on the recording matrix gives exactly the usual hyperbolic skew leading block. The calculation on two $L^\#$ slots here can be performed over the fraction field, or by multiplying the form by a sufficiently large scalar power of three first and dividing back. It costs at most $2d_1$ layers, since the form on $L^\#$ has denominators bounded by $d_1$, and deck, scalar and sign operations preserve the lattices. It also follows by evaluating the cochain identity after multiplying one argument into $L$. Thus inserting $i_P$ in the second slot gives (1). In particular the inverse off-diagonal blocks of $A_P\bmod\lambda$ run through all invertibles in both signs, using the residual pairing of $L^\#$ with $L$ and the choice of $X$.

On the paired presentation remove the packet blocks first. Their Smith exponents are $b$ plus those of $i$. To see that this removal is integral, take a Smith basis on each side. On any column in $P_L$ of order $b+d_j$, its recording failure is divisible by $\lambda^{b+d_j}$ on $L$. On any testing row in $P_\#$ of the corresponding order the failure is divisible by that power on $L^\#$, since the adjoint operator in that direction is $i_P$ after the unimodular identification. Consequently every entry in that column or row has this divisibility. This holds even against columns with other failures, by using the cup identity in the order displaying the packet failure and using the duality of the two lattices. Concretely for a row use the formula with its global failure and local error against the unrestricted cochain, and for the transposed summand use the other formula. Thus ordinary block elimination clears the other entries in the packet columns and rows, without changing the packet columns themselves or their paired row cochains. All these statements are through precision larger than the largest pivot and hence give integral elimination to arbitrary working precision. Take all bases with signs, as one can do by the graded Smith algorithm, taking a least-order homogeneous entry and clearing its row and column. Remove the other pivots at zero on the two paired presentations by ordinary dual row and column operations, not necessarily a congruence on one lattice. Exact torsion columns can be kept and then omitted as in the paper.

At this point all but boundedly many residual directions on $L$ and $L^\#$ have been removed. This also holds for $T$ itself, whether or not we use it as an active factor. In fact the normalized recording matrices on $T$ are rational invertibles with inverse losses at most $d_1$. Their packet minor on the recorded cochains has inverse loss at most $b+d_1$ by the same recording calculation, using the perfect pairing on $T$. A solution through length $b+d_1+1$ with all nonpacket coordinates zero modulo $\lambda$ might involve higher nonpacket coordinates. The correct bound uses the Smith exponents of the whole matrix: the number at most $b+d_1$ is at least the size of this minor. To verify this, if fewer, the span of its column coordinates would contain a primitive linear combination in the submodule killing all those earlier Smith coordinates exactly. Its image would vanish through $b+d_1+1$, contradicting the bound on the inverse of the minor. Therefore the bounded-complement argument applies as stated, independently of multiplicities.

## 3. A common gap and its parity

Use a common gap on $T$, the $C$ lattice, $L$ and $L^\#$. For example choose one of sufficiently many disjoint intervals
$[\ell-4u,\ell+4u]$ with $\ell=2p-b$, $p>b+20u$. Take the original marked height sufficiently far beyond all of them, as in properprecision:gap. The number needed is bounded by the sum of the nonpacket bounds just proved. At the chosen origin let $H_L,H_\#$ denote the signed high spaces on $L,L^\#$ after torsion, packet and low pivots are removed. Likewise put $H_T,H_C$ for the original and the rotating factor.

We have
\[
                      \dim H_T=\dim H_L+\dim H_C.                    \tag{2}
\]
For a lattice $N$ here consider the projection of length-$\ell$ signed Selmer lifts modulo torsion to length $u$, likewise modulo torsion. This image is free over $\mathcal O/\lambda^u$ of rank $\dim H_N$, by the raw presentation and the gap. Indeed the low coordinates vanish already to length $4u$, and the high ones are free on this projection. There are no extra coboundary relations in this assertion. If a solution column represents zero modulo torsion, subtract the compatible torsion column and a coboundary. At the first layer the non-torsion residual basis is independent modulo those classes. At each later division a coboundary whose numerator is invariant modulo $\lambda$ contributes only the torsion division cocycle of that invariant and a new coboundary. These are precisely the discarded torsion directions because of the scalar reference. This proves the assertion by induction on $u$.

The two isogeny maps preserve these image modules and their compositions are $\lambda^{2r}$ with the understood signs. The ranks must agree since $u>2r$: otherwise the map out of the larger free module would have a primitive kernel element by Smith form, a contradiction. This proves (2). On $T$ the high dimension is odd by the original congruence argument. On $C$ it is even by rotation. Thus $H_L$ has odd dimension. Exactly the same parity difference holds for **genuine ranks at the terminal twist**, since the total rank is odd by the two-sign parity, finite Tate–Shafarevich and the pairing on $J$, the rotating part contributes even rank, and the ranks are additive under the isogenies. We use this latter assertion only on the terminal twist. These comparisons do not assume self-duality of the $L$ condition.

In the selected coordinates write the column decomposition at zero on $L$ as
\[
              P_L,\quad L_{\rm lo},\quad H_L ,
\]
and use the corresponding three dual row blocks for $\mathcal C_{L^\#,L}$. In addition use the high rows of $\mathcal C_{L,L}$ on these same columns. At zero these extra rows vanish through $\ell+4u$ by the actual high lifts and the cup identity displaying their failures. For each active projection choose the indicated distinguished primitive column inside the high space by the comparison of properprecision:gap. Use the weights $w=0,1$ and the actual first corrections exactly as in that argument.

## 4. Switching without changing the packet inclusion

Take the same arities $2(p+j)+1$ for $0\le j<R$ and apply the extraction of properprecision:comparison. Use the separating readings on the active lattice $L$, with the last probe on packet columns of $L^\#$ using the perfect duality. The calculation of packet:symbol is a residual pairing calculation and requires no identification of these two residual modules with one another. As in that proof, kill the reverse term by requiring the probe to kill all high columns in their assigned weights and the low ones in weight zero. There are only boundedly many such conditions. Include the usual comparison for the original and projected marks.

Use the actual varying trace matrices here. Their changes through $\ell+R$ are additive in the parameters. Indeed raw matrices and row identifications have support bound $2j+1$ in grade $j$, so the changes start at order $p$ and extraction gives additivity to the indicated precision. The same bound applies to the row identification for the integral pairing of $L$ with itself, using packet:reconstruction on the output lattice and testing by cochains on $L$. This bound uses no perfection. Since $\ell+R<2p$, all products arising from unit substitution or from forming the varying trace matrices use only the constant and linear terms of the changes. Impose the direct constraints of properprecision:direct on all nonpacket blocks in use, including the extra high rows on nonpacket columns, separately per arity. This costs bounded index. On $P_\#\times H_L$ write
\[
              \mathcal C_{L^\#,L}(a)_{P_\#,H_L}
              =\lambda^p U D_w\pmod{\lambda^{p+R}},                 \tag{3}
\]
where $D_w$ is the diagonal weight matrix. The same formula and first digits as properprecision:U apply with $\beta$ the pairing between the two residual lattices. The varying row identification makes no difference since the high columns at zero have actual lifts. As in that formula we compute the entries to one more layer if needed for extracting $U$ modulo $\lambda^R$ on a column of weight one.

Here is the additional use of the lower-output comparison, which prevents a denominator error at the opposite cross entry. For the switched packet columns require
\[
           iY_{P,L}(a)=Y_{P,\#}(a)i_P\pmod{\lambda^u}               \tag{4}
\]
as cochains. This is automatic after adding a finite list of lower outputs **before** word extraction. At zero it is literal through this precision by the common evaluations, since $u<b-d_1$. On both sides the packet outputs and unit substitutions stay unchanged through that length. Thus they are actual Selmer cocycles through that length. For each basis vector use the comparison of properprecision:comparison on these two cochains. Namely retain their evaluations at lifts of finitely many old group elements distinguishing all the unrestricted old residual cocycles on $L^\#$ in both signs, including coboundaries. Choose lifts annihilating the residual new regular sources. The support through length $u$ is less than the least arity, so every assignment retains the evaluations. The first nonzero digit of a difference in (4) would then be a residual cocycle with zero evaluations satisfying the fresh graphs. Subtracting the new regular sources leaves an old cocycle with those zero evaluations, hence the zero cocycle. The fresh graphs with zero old input have unique zero solution. This proves (4). The number of these tests can grow with the packet multiplicities, fixed before the binary path-copy counts. They do not impose restrictions on the resulting additive parameters.

The switched high columns have outputs of order at least $p$, so their actual failures $Q,L_v$ in packet:reconstruction have order at least $p$. By (4) and the two cup formulas,
\[
          \mathcal C_{L,L}(a)_{H_L,P_L}
           \equiv \big(\lambda^p U D_w\big)^\dagger i_P
                                     \pmod{\lambda^{p+R+d_1}}.        \tag{5}
\]
Here use (3) as an identity for its actual left side to the displayed precision, taking any corresponding longer lift of $U$. Only $U$ modulo $\lambda^R$ will be used. To justify (5), the trace formula with the high failures as the first variable uses only the unrestricted cochain of the second variable. For its transposed summand the formula with those same failures as second variable uses the Kummer projection of the first. Both comparisons cost only (4). Indeed both packet cochains are genuine local Kummer cocycles through $u$, so that their Kummer projections agree with the cochains themselves to that precision, including at fresh places where the prescribed two readings give the same Kummer cocycle. Alternatively one can use the same lifts of their common local cocycles to this precision. The extra factor $i_P$ in (5) is essential.

## 5. Computation of the effective matrix

Take an arbitrary true solution through $\ell+R$, represented by the three column blocks $y_P,y_{\rm lo},y_H$ on $L$, omitting torsion. Work first with the perfect-duality presentation $\mathcal C_{L^\#,L}$. The inverse of its packet block costs at most $b+d_1$. Its change starts at order $p$. The off-diagonal changes start at $p$ and the nonpacket block is kept fixed. It follows first that
\[
     y_P=O(\lambda^{p-b-d_1}),\qquad
     y_{\rm lo}=O(\lambda^{4u-d_1}).
\]
For the latter assertion the right hand side of the low equations has order at least $2p-b-d_1=\ell-d_1$ and the low inverse costs at most $\ell-4u$. Now (1) and (3) in the packet equations give
\[
             i_P y_P\equiv-\lambda^{p-b}A_P^{-1} U D_w y_H
                                      \pmod{\lambda^{p-b+R}}.        \tag{6}
\]
Indeed the error in (1) costs at least $b+3u$ before multiplication by $y_P$. The same is true of the switched change since $p>b+20u$. The low contribution costs at least $p+4u-d_1$ before division by $\lambda^b$.

Use now the additional high rows paired on $L$ against itself. Their nonpacket entries vanish through $\ell+R$ by the direct constraints. Substituting (6) into (5) shows that
\[
        \lambda^\ell D_w^\dagger F_H D_w y_H\equiv 0
                 \pmod{\lambda^{\ell+R}},
        \qquad F_H=(-1)^{p+1}U^\dagger A_P^{-1} U
                 \pmod{\lambda^R}.                                \tag{7}
\]
The error in (5) costs at least $p+R+d_1+p-b-d_1=\ell+R$. Thus no denominator loss remains in (7). The claimed estimate uses (5) with the lift given by the actual entries. Equivalently, whenever $U$ is changed modulo $\lambda^R$ in (5), its error has a right factor $i_P$, acting on (6) rather than on the unscaled packet coordinates.

This is the ordinary skew-Hermitian target on $H_L$ with the effective sign rule. All its digits are attainable jointly with those on $C$ by properprecision:attain and fano-cylinder-four §5. In fact $A_P$ is the invertible matrix on the **dual packet coefficient slots**, and the vectors in (3) are perfect linear readings on those slots. Thus the leading digit of every mixed probe is an ordinary product of two readings on $L$, with arbitrary intervening invertible matrix. No symmetry condition is lost. Prescribe the same one-radical target as in properprecision, and the two rotated radicals on $C$. On $L$, (7) implies the same through-$q$ concentration of every long true solution on its distinguished column. The surviving genuine Kummer required in this argument exists by the odd terminal rank established in §3. For clarity, a nontorsion generator primitive modulo torsion in the completed signed Mordell–Weil module has nonzero first Kummer image modulo torsion. This follows from the first-kernel exact sequence in the opposite sign. Hence the concentration makes its coefficient a unit, and its entire through-$q$ image is Kummer up to the already discarded torsion. The rest of the bottom-inclusion argument is unchanged.

This proves the asserted extension. Its additional costs are bounded recording height, a wider gap, additional unweighted direct rows of bounded dimension, and the lower-output identities (4). The number of latter identities costs path copies but no codimension in the terminal additive argument.
