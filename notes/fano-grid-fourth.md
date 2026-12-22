
# A fourth digit with a negative-only witness on the second grid lattice

Proof for audit, 22 December 2026. Read with fano-grid-scalar §§1–2, fano-grid-finite, fano-grid-derivative, fano-pointed-middle, fano-omitted-axis and fano-jet. Assume the simultaneous initial, arithmetic, geometric, interpolation, and finiteness hypotheses there. This is for full rotations and independent sign with full middle algebra. Retain their notation, including $K$ the sign field, $L$ the field of the lines over $K$, and $\lambda^2=-3$. We treat
$$
 C_0=tI,\qquad t\ne0,\qquad\theta_2=0,\qquad
 \delta=r^ta,\quad r\ne0
$$
when the old $dZ$ test (fano-grid-shared §1) passes and the split derivative of fano-grid-derivative is inner. As at the end of that note remove it, with the adjoint basis change. Use an involution-compatible basis. The terminal step of this argument only requires a Kummer conclusion on the residual $x$, not its particular second lift.

## 1. A fourth digit

Choose $j$ with $r_j\ne0$ and choose the marking matrix $N$ with $N_j=0$. The other entries are $1,-1$ in the given order up to a unit. Set
$$
 w=tH+Z,\qquad q=r^tNa,\qquad
    D_4(g)=\lambda^{-4}(R_{2,g}w)_E\bmod\lambda .
$$
Here $R_i$ means the Tate representation on the corresponding lattice. On $G_K$ the displayed quotient is integral by the preceding normalization. Indeed the mixed second columns are $-a,t a$, and rescaling the combined column by one digit gives exactly (1) of fano-grid-derivative. In the plane the $H,Z$ second-digit difference is $\delta$, and both off-diagonal second digits vanish. Hence, for $g,h\in G_K$,
$$
           D_4(gh)=D_4(g)+D_4(h)-t a_g\delta_h .
$$
In particular on $G_L$ it is an additive character and it is unaffected by scalar twists. It has positive sign and is nonzero on some commutator of lifts of rotations, on which all ordinary first digits vanish. This commutator belongs to $G_L$ and kills any protecting characters defined on the entire sign field. The word used below need not itself be invariant under changing signs or frames of a physical prime. As usual choose a distinguished place over each prime.

Let $X$ be the fully pointed actual two-layer lift of $x=(Na,d u)$ on the first neighbor. Let $W_H=pX$, as an actual two-layer lift on $J_2$, and use $W_Z$ from (3) of fano-grid-shared. In numerator coordinates over $\lambda^2$, through this precision,
$$
       W_w=t W_H+W_Z=
           d w+\lambda(X^{(1)}_u w + q Z),                 \tag{1}
$$
where $X^{(1)}_u$ denotes the next coefficient of $X$ on $u$. In particular **the entire two-layer numerator is on the plane**. Indeed $p$ carries the $u$ component unchanged to $H$, the middle to $\lambda$ times itself, and kills $v$ at this precision. The $\lambda tNa$ terms cancel.

## 2. A negative replacement with no positive growth

Use the repeated initial places, inert cuts, parity triples and large families of fano-grid-scalar, taking $\dim C,\dim D$ both odd before adding the split sites. Also take two retained inert line-identity sites $i_1,i_2$ of the same old ray, scalar valuation one and $d$ residue zero. A usual triple with unit valuation and these data works. There is a negative middle character supported in residues $e_1,-e_1$ there, zero at the original old places and at all other inert sites. Take the Kummer class of a ratio with these valuations by equality of rays, and multiply by $e_1$. It belongs to both $C,D$ since at the two sites the mixed first digits are zero. Write $h_*$ for the test type on $G_L$ of the difference of these inertia elements. Then $f_{h_*}=0$. It has nonzero $e_1$-reading against this common class, while every positive middle projection, even relaxed at the original places, gives zero. Indeed its characters have trivial sign and cannot ramify at these inert sites.

Work with the ordinary algebra of the first and second lattices and the auxiliary scalar systems. Evaluate an additional triangular module by
$$
                \begin{pmatrix} A_g&D_4(g)\\0&c_g\end{pmatrix},
$$
on the left middle $E_+$ and the right scalar of the negative second neighbor. Here constants act by the respective ordinary actions and have zero off-diagonal entry. As in fano-grid-derivative §§2–3 this is an extra evaluation of words. A commutator symbol of §1 and left multiplication by ordinary word matrices supply an expression $R$ with all ordinary evaluations zero and off-diagonal entry $e_1$.

Use the block
$$
 T=\begin{pmatrix}1&0\\ R'&S\end{pmatrix},\quad
 R'=(R,0,0,0)^t,\qquad
 \mathcal P=\begin{pmatrix}0&T^*\\T&0\end{pmatrix}.
$$
On four copies of $E_+$ let $S$ have right kernel spanned by $(0,0,0,e_1)$ and left kernel spanned by $b_0=(e_1,e_2,e_3,0)$, hence rank eleven. Carry the quotient by the right kernel isomorphically onto the annihilator of the left kernel. On every other ordinary factor prescribe identity. The test types are as follows.

* First lower position, of the leading $1$ block, an inert inertia $I$ reading $d(I)\ne0$.
* Last upper position, on the fourth copy in the $S$ block, $h_*$.
* All others zero.

On the scalar systems the test positions are disjoint so the effective output is zero. On the positive middle the only possible output is a multiple of $\widehat Z^+_{h_*}(e_1)$ from the free upper vector. It is ruled out by the preceding negative witness: this output has nonzero pairing with a global class annihilating the allowed local conditions at old places, even when relaxing the **original** places, whereas both the old global image and allowed image pair to zero. The other input terms vanish on the positive middle: no positive old character ramifies at the selected inert sites. Hence all old positive classes persist with their old localizations and there is no new positive class.

On the negative middle the only extra solvability condition in (9) of fano-interpolation is
$$
                         e_1^t R_{h_*}(z)=0.                       \tag{2}
$$
Indeed the output is identically zero. The upper coordinate at the position of $h_*$ is zero by the ordinary identity of $T_-$ and the zero input on its corresponding lower position. The lower coordinate at the position of $I$ is zero. The new free vector in the lower half is $(0,b_0)$, giving a common negative pure middle $Y$ on both lattices with old input zero. This replaces one class in both spaces by (2), preserving their dimensions. All these descriptions include the variants relaxed at the originally protected places. The positive relative tests for the marked row, where later sites are partially relaxed only in $u$, have the same middle-projection bound by fano-pointed-middle §5.

Add the direct sum of the ordinary, invertible, zero-output observations of fano-grid-reciprocity on the full old relaxed negative middle of both lattices. The surviving old coordinates retain all their private readings. The three lower kernel readings give independent access to the new $Y$ after subtracting any effects on the old coordinates. Every one of the first three $S$-block lower coordinate readings vanishes on all scalar systems, since the $h_*$ input can contribute there only at the fourth lower coordinate. The positive mark and every relative $v$ coordinate of fano-pointed-middle §5 therefore vanish on these readings.

In particular the entire positive second Selmer, even relaxed at original places, is zero in the gauge. The positive scalar cuts and negative $u$ cut also remain valid. For $u$ note that the first-neighbor negative characters on this coordinate are ordinary and read zero Frobenius at each retained inert site, by the first-digit graph; inert tests kill them separately. The earlier negative $E$ reading injectivity therefore still holds.

## 3. The regular lift of $Y$ and its old frames

Keep the scalar sources of fano-interpolation over $L$ itself. Then $Y$ is the projection of a cocycle $\widetilde Y$ in the induced module with constant fibers $E$, projecting by augmentation (with the sign built in). Over $K$ this is simply a regular module over the rotations. It is important that at every old place, including every retained inert prime, $\widetilde Y$ is **itself** locally exact. To see this use the scalar character upstairs equal to the sum of the individual sources times the physical residues $m_{Y,i}$, read at the distinguished lifts. Its prescribed old localization is
$$
                         \sum_i h_i\otimes m_{Y,i}=0                 \tag{3}
$$
already upstairs. This is a literal cancellation of columns, not just of their corestrictions. In the expanded word system the test types are zero except at the two specified positions, and $Y$ is zero at those two positions. Scalar congruences preserve the tensor sum. In the constant-removal step the $a_i+h_i,a_i-h_i$ responses are opposite because the old input is zero, leaving twice the sum with $h_i$. The gauge auxiliary entries are zero because $f_{h_i}$ times the corresponding $Y$ residue is zero. The padding and auxiliary solutions vanish and the last doubling multiplies the zero again. This proves (3); now use local Shapiro.

Write $\pi$ for augmentation after semilinear restriction and fix
$$
            \widetilde Y|_v=\partial b_v,\qquad b'_v=\pi b_v
$$
at each old place. The local $Y$ is zero on the sign field, where the projected coefficients are trivial. Nevertheless $b'_v$ need not be zero. We keep this frame in the prescription for the second lift. One may use the full induced representation over $k$ mapping to $E\chi$ for this purpose. In particular $b'_v$ at old places is fixed before all terminal procedures.

## 4. Preparing a pointed $Y$ row

At the originally protected places prescribe the lift of $Y$ through $\lambda^2$ on $J_2$ to be the **coboundary of any lift of $b'_v$**. Everywhere else impose ordinary Kummer conditions. This is an actual cochain prescription modulo kernel coboundaries as in fano-pointed-middle §1. These old places contain the sign field. The residual equations can be checked there literally.

Use relative Poitou–Tate with $Y$ on the negative grade of $J_2$. The test group is the full negative system relaxed at the original places. The functional on every pure plane test is zero. Indeed the global two-layer cochain can be taken on $E$ and its defect is on $E$. At the original places the prescribed coboundary is on $E$ through two layers. At inert places $Y$ is zero. At the split observation and replacement sites all mixed second columns vanish ($a=0$), so two-layer lifts of $Y$ may also be taken on $E$. Elsewhere use unramified data. These are now all the tests requiring an independent argument.

For the remaining tests use the negative middle variation of fano-grid-reciprocity §4 on the joint relaxed span. The primitive for this variation exists, since $\beta(Y\cup z)$ for a relaxed test $z$ vanishes locally by old zero and ordinary orthogonality elsewhere. The same integration by parts as in fano-pointed-middle §1 applies. In particular changing twist by a local cube at the original places preserves the prescribed kernel cochain over the sign field, since the first-layer reading of $Y$ there is zero. The functional factors through the middle projection, vanishes at $Y$ by the ordinary alternating identity, and is therefore killed by the variation on the $Y$-row. Torsion tests are automatic because the assigned coboundaries are ordinary Kummers.

The ordinary negative $Y$-row on the **first** neighbor is then zero too. Indeed if $z\in C$, its $u$ component is zero and $z_E$ belongs to the relaxed second negative system. At inert places this follows from the unrestricted negative second condition, and at all active split places from the common middle graph. Compare the ordinary obstruction on $z$ on the first lattice with the relative one on $z_E$ on the second, using the same chosen middle cochain and the same projections of local lifts. In the first lattice the global mixed defect is in $v$, hence orthogonal to $z$, and the middle defect is unchanged. At the original places one may use $\partial\widetilde b'_v$ on the first lattice too; any added $v$ contribution there is orthogonal. At the other earlier places $Y$ is zero, and at the split sites the same torsion division in the middle has the same middle term on both lattices. The $u$ component of its second discrepancy on the first lattice is zero since the second column from $v$ to $E$ vanishes, by orthogonality as in fano-grid-shared §1. This proves the equality, up to a common pairing unit.

The relative prescription provides $W_Y$ on $J_2[3]$ with first digit $Y$. It is pure middle through both digits. Indeed its plane correction is an ordinary character in the kernel layer. It is zero at the original places. Elsewhere it is a kernel-layer Kummer because of the separate middle lifts just used. Thus the scalar cuts force this correction to vanish (before split interpolation by inert cuts and afterwards by the separate invertible scalar equations).

Use all previous controls to obtain
$$
   \operatorname{rad} C=\langle Y\rangle,\qquad
   \operatorname{rad} D=\langle dH,dZ,Y\rangle.                  \tag{4}
$$
For details, impose the original marked row and the scalar-plane variations modulo $d$ before using the middle variations; they need not preserve the relative $Y$-row until it is set. The test of fano-grid-shared §1 still gives the forced $dZ$. For the rank argument in fano-grid-scalar §2 with $\delta\ne0$, (2) above costs at worst one dimension in the old pure middle and does not affect any pure plane. All growing cross ranks remain unbounded. The $Y$-row has no fixed contribution against the plane. After killing this row as just proved one retains arbitrary alternating variations on the common projected middle modulo $Y$. Each of the two middle ranges on the quotients in (4) is individually full, since the negative projections remain injective on $C$, and on $D$ after splitting off its pure plane. More explicitly, after pairing off the surviving independent rows of the plane in $D/\langle dH,dZ,Y\rangle$, the orthogonal reduction by those rows injects into the middle modulo $Y$. The same two marginal nonsingularity bounds $5/8$ as in that note therefore apply. Both dimensions in (4) have the indicated parity. All needed negative private observations, including those for fano-pointed-middle §5, were retained.

## 5. The mixed fourth entry

We claim
$$
                  \operatorname{CT}_{A_2}(W_w,W_Y)\ne0 .            \tag{5}
$$
Take the pairing over the sign field, multiplying all invariants downstairs by the same unit. A global lift $\widetilde W_w$ through four layers can be taken on the plane. Only its middle differential matters against $W_Y$ in the two-layer pairing; use the exact orthogonal decomposition of the CM lattice. One has by (1)
$$
       \lambda^{-2}\operatorname{pr}_E \partial\widetilde W_w
                  =\lambda\, t a\cup q \pmod{\lambda^2}.
$$
Consequently if $K_w=\lambda^{-2}\partial\widetilde W_w$, then its cup with $W_Y$ is, up to a fixed nonzero unit,
$$
               \langle (t a\cup q)\cup Y\rangle .
$$
Here $\langle-,-\rangle$ uses the ordinary middle pairing. This follows also directly from the adjoint rule for $\lambda$: pairing a kernel layer in $J_2[3]$ only reads the first layer in the other argument.

We do **not** assume $t a\cup q$ is globally exact. Pull it back in the dual coefficient module by $\pi$. This regular-valued two-cocycle has a primitive $P$ on the finite rotation quotient by Shapiro, since the inducing subgroup there is trivial (allow one copy per sign on restricting to $K$). Normalize it to vanish on the identity. Accordingly the primitive for the global cup can be taken to be
$$
                       \langle P\cup\widetilde Y\rangle .
$$
At the original old places it is congruent modulo coboundaries to the cup of $K_w$ against the lift of $b'_v$, with the pairing unit as above. This is exactly the value of the local lift comparison there: the local discrepancy $l_v$ has $\partial l_v=K_w$ and the second argument has been prescribed to be the coboundary of that lift. Indeed $l_v\cup\partial b \equiv K_w\cup b$ and $P\cup\partial b_v\equiv(\partial P)\cup b_v$ by the product rule. Thus the two terms cancel without requiring the projected local frames to vanish. At inert sites off the originally protected set, $W_Y$ is zero as a class in the kernel layer after choosing $Y=0$ over the sign field. Its potential difference from the prescribed coboundary has zero invariant against the discrepancy: equivalently, the coboundary of the lift of $b'_v$ is a kernel-layer Kummer; this kernel Kummer is zero as a class in the ordinary positive layer downstairs since the split-off inert positive condition on $J_2$ is zero.
More directly, on each local group over $k$ choose the lift of $b'_v$ first, with differential reducing to the actual $Y$, and subtract that differential. The resulting kernel-layer class is locally Kummer, and is zero by the asserted inert cut. Restricting to the sign field makes a kernel-layer coboundary literally zero. At unused places all terms are unramified, including the primitive away from its source support.

At each physical split site of the preparations the primitive vanishes since the site splits on $L$. Here $a=q=0$, $W_w$ lies on $w$, and the middle discrepancy is unramified with value
$$
                        \lambda D_4(F_i)\, d(I_i)                   \tag{6}
$$
up to the same nonzero local convention unit. To see this, take a local Kummer torsion representative and divide through four layers. Its numerator is taken with denominator $\lambda^5$ and leading coefficient $d(I_i)w$, since inertia acts by the normalized scalar. The inertia relation determines the next coefficient along $w$ as well, since the actual $W_w$ numerator in (1) lies there. All further coefficients may be put on $w$ or zero by choice of the higher lift. This procedure gives the specified two-layer cocycle literally: for a local coboundary discrepancy one can absorb it by changing the numerator, and the actual inertia value determines the numerator modulo $\lambda^2$ uniquely. Division by $\lambda$ of the Frobenius difference and then removal of the two kernel digits gives (6), by the order-four start in the middle. No middle inertia term occurs.

Thus the sum is, up to one nonzero unit,
$$
                     \sum_i m_{Y,i}^tD_4(F_i)\,d(I_i).
$$
The derivative calculation of fano-derivative §4 now applies with the signs interchanged. On the upper scalar coordinate the class $d$ has residue vector $(d(I),0,0,0,0)$ since $h_*$ reads zero on $d$; the lower middle row is $(0,b_0)^t$ transposed. Both have old gauge reading zero. On additional test positions derivatives of $h_i$ cancel between $a_i+h_i$ and $a_i-h_i$ since both responses there are opposite between the two sites. Gauge types have derivative zero. All padding terms are zero on $Y$. The Schur insertion therefore gives
$$
                   (0,b_0)^t(\partial T)(d(I),0,0,0,0)^t
                            = d(I)\ne0
$$
with the left factor evaluated on the positive middle by the adjoint rule. The two physical doublings contribute $4=1$. This proves (5) for the ordinary preparations.

## 6. Later supports

The terminal ordinary commutator choices themselves have zero readings of $Y$, and the preceding pairing is performed **after** them. At any additional line-split site with zero $Y$ and $d$, one may take a two-layer $W_w$ on $w$, since $q$ is zero there. Even if its top coefficient is nonzero the argument of (6) still applies and gives no contribution. This includes ordinary commutator sites and the later line-trivial gauge operations.

We check persistence under the omitted-axis operation, the subsequent secondary variations and the length-four gauge jet used below. In all these statements keep the relative $Y$-prescription at the original places. Only its solvability and (5) need to persist, not the actual higher lifts.

First, at the omitted-axis operation use the temporary gauge on the selected axial inertia $\tau_j$ as in fano-omitted-axis §11, even though $N_j=0$. All relaxed negative classes on $J_2$ still satisfy their full ordinary conditions away from the original places. Normalize them at this new gauge using their torsion Kummers. Their coefficients are negative-sign characters, so they vanish on the three specified Frobenii $g_s$ in that temporary gauge. This includes $Y$, already zero at $\tau_j$. The scalar inverse and first-digit invertibility therefore keep these spaces with these literal representatives.
The relative obstruction on each such test is unchanged: use the primary variation formula with a primitive of $\beta(Y\cup z)$ as in §4. On the subgroup killing both residual cocycles this primitive is additive. That subgroup contains $g,[g,\iota]$, so its readings sum to zero on the three types, each repeated equally. Thus a pointed $W_Y$ still exists with the same old cochain requirements. Its plane correction is an ordinary scalar character satisfying the same cut as before: at the new omitted-axis sites the residual class $Y$ itself is zero, so the kernel layer condition applies. In particular the lift is still pure middle. We have $d=a_jN_j=q=0$ at these sites in the sense $d=0,Na=0,q=0$ (the rotation $a$ is $e_j$). The explicit $W_Z$ remains locally Kummer there: the new $X$ is a local coboundary and its projection is equivariant; the correction vanishes. Hence $W_w$ still has (1). Its local discrepancy in the middle is zero. Indeed here as well its numerator is along $w$ through the two layers. The leading coefficient of the torsion representative is zero and the combined column from $w$ to $E$ begins at order four, so the two kernel-layer discrepancies are both zero. The regular primitive is unramified on these additional sites even when the rotations do not split.

For the later line-split secondary and jet operations protect also the relaxed negative second system, all five ordinary gauges on it, and its finitely many relative cup primitives. The normalized residual systems are identified literally and all such primitive contributions sum to zero. For fano-grid-third this is the ordinary zero-sum computation there; for fano-jet one may simply pad each active block with dummy primes to make its size divisible by three, keeping the old Frobenii and all mixed path symbols on dummy entries zero except the prescribed old gauge readings. Every fresh inertia commutator acts trivially on the fixed old data.
The same applies to both ordinary pairings. Here and below any extra primes in a jet block get the same binary switch as its other members. This leaves the disjoint-path top coefficient unchanged.

At the original physical sites of §5 the new scalar is locally a cube and the fourth derivative is unchanged under scalar twist. The local calculation there depends only on $d,Y,D_4$. Its global primitive $P\cup\widetilde Y$ is unchanged since it depends only on the regular $Y$ and the fixed rotation data. The test (5) persists. Even if a two-layer lift $X$ chosen after the jet no longer has its original old prescription, one may still use (1). Indeed the explicit formula for $W_Z$ is locally Kummer off the original places as in fano-grid-shared, including at the omitted-axis sites where the residual $X$ is zero and $q=Na=0$. For clarity at such a site an arbitrary lift with zero residual could have a kernel Kummer rather than a coboundary. Its $u$ projection has precisely the scalar graph there, since the $u$ row of the first digit has no other entries. Therefore the projection to $Z$ is locally Kummer on the second lattice. The global formula then passes the original local conditions by the relaxed positive second cut and persistence of the ordinary $dZ$ radical, exactly as in fano-grid-shared.

## 7. Finite conclusion and return

Apply the secondary tests of fano-grid-third, fano-pointed-middle and fano-omitted-axis. The classification in fano-grid-finite §2 still holds because every pure $H$ member of (4) is a multiple of $dH$. No positive middle freedom was added. The only additional negative class $Y$ is private and therefore included in the quadratic variations. Consequently
$$
       X\in 3 B_1,\qquad x=g_1X\in\lambda^3 B_1 .                  \tag{7}
$$
These assertions do not use any nonsingularity on $C$.

By the positive second cut $f_2$ is injective on the finite groups. Hence $f_2 A_2[3]$ is contained in the finite image of the second radical in (4). Thus $A_2[3]$ has dimension at most three, even by perfect alternating duality. By (5) it has dimension two and carries a nonsingular alternating pairing; hence $A_2=A_2[3]$ is spanned by $W_w,W_Y$. Indeed $3A_2$ is orthogonal to $A_2[3]$ and any nonzero finite three-group has nonzero three-torsion.

Let $\bar p:A_2\to B_1$ denote the reverse of $p$, given again by $\lambda$, and similarly $\bar r$. Then
$$
        9A_1\ \subset\ g_1(3B_1)\ \subset\ g_1\bar p A_2.
$$
But $g_1\bar p W_Y=\bar r f_2 W_Y=\bar r Y=0$ since the residual map kills the middle. Thus $9A_1$ has dimension at most one. It must be zero since each nonzero last multiple of a finite group with a perfect alternating pairing has even three-rank. This exponent bound uses (4) and (5) and survives the next operation.

By (7), $x$ admits an actual length-four Selmer lift: take the preimage for multiplication by $\lambda^3$, which is killed by $\lambda^4$, and correct its first projection by dividing a rational point and by lifting a coboundary. Use fano-jet at $n=4$. All outputs on the opposite gauge complement are mobile. Indeed with $h$ a private negative reading over $G_L$ killing $d$ and $g$ any rotation, the symbol is
$$
                       (Na_g)^t z_E(h).
$$
Such readings detect every nonzero negative test by the private controls, retained as in the omitted-axis argument. The fifth layer therefore can be achieved. On the last twist $x\in9A_1=0$.

Two last details give the return to the original fivefold.

1. Every final negative first Selmer class $z$ has $z_v$ inflated from the rotations, and $z_u=0$. Indeed before the omitted-axis operation the map $\lambda:J_1^\chi\to J$ sends such a class to $z_v z_0$ on the bottom line. The original scalar cut forces inflation. Normalize temporarily on $\tau_j$ as above. Subtracting the torsion Kummer of a middle point changes $z_v$ only by a rotation character. Now the inert graph at that axis, with zero normalized inertia residue, gives $z_v(\mathrm{Fr}_j)=0$. Thus its coefficient on the $j$-axis is zero. The entire normalized $z$ vanishes on each of the three omitted-axis Frobenii, not merely its middle projection. The normalized ordinary negatives therefore persist literally and there are no others modulo torsion. All subsequent gauge operations have the same property. The torsion Kummers still have inflated $v$ coefficient on each new twist. Hence every negative first Selmer class maps to zero in $H^1(k,J)$ since a rotation character times $z_0$ is a coboundary.

2. The special lift $X$ used in (7) maps to the original $\eta$ modulo coboundaries by fano-omitted-axis §9. After the jet we need one two-layer Selmer lift with exactly the same $v$ coefficient, regardless of the length-four solver. Here is a separate construction on the selected jet twist. Use $L_1$ splitting $x$, the sign and the lines, with gauge inertia trivial on it. In choosing the jet primes also prescribe their Frobenii on the old scalar characters over $L_1$ as the gauge inertia, enlarging the old sets first as usual. All the subsequent modifications by commutators containing fresh inertia keep these old data unchanged. One may use over $L_1$ its own enlarged scalar old set, and over $K$ the jet old set; ensure the necessary old data and ramification are included before jet prime selection.

   For each active physical prime choose the regular cocycle over $L_1$ from a scalar source at one distinguished lift, having old localization zero except the unramified column for gauge inertia at a single chosen lift of the gauge place. Existence is the scalar Poitou–Tate test, since this is precisely the Frobenius reading on old characters upstairs. The opposite place in the sign field is included by sign descent. Projecting by $\epsilon$ as in fano-grid-third §4 gives exactly the jet twisting character of this prime. Indeed their residues agree, the old localization agrees (conjugate subtraction kills the gauge column since the place is inert, the gauge column unramified), and the old scalar localization over $K$ is injective. This last assertion also follows because the difference is unramified everywhere, zero at all old places except possibly the gauge and of negative sign, hence zero at the gauge too.

   Write $b$ for the sum of these regular cocycles and $t_b=\epsilon b$. The expression
   $$
                     T_{t_b} X+\lambda p_x(b)
   $$
   of (5) in fano-grid-third is a cocycle leaving the $v$ coefficient unchanged. It satisfies the old local conditions except possibly the gauge place, by the same affine transport. At every selected prime $x$ is zero and the old $X$ is zero by the actual gauge normalization. The correction takes values in $\lambda(E+\langle u\rangle)$ there. It can be put on the local Kummer graph independently at all these sites: use the **ordinary scalar sources over $K$** of fano-jet §3 with all fresh Frobenius readings zero and independent inertia readings, adding the required kernel terms in $E,u$ with their conjugates. Specifically one adds the Frobenius-minus-inertia discrepancy at each chosen orientation times the corresponding source. These corrections do not affect the old conditions except at the gauge. The omitted gauge condition now follows automatically by fano-jet §2. This gives the required final two-layer Selmer lift with the prescribed $v$ coefficient.

The finite image of this lift lies in $\ker g_1$ because $x$ is Kummer. Every element of that kernel is represented by a negative first Selmer class. By item 1 its image under $\lambda:J_1^\chi\to J$ is zero. By item 2 and the two-layer formula (17) of fano-omitted-axis that image is also $\eta$ in the finite group of $J$, as required.

**Scope.** The argument uses a nonzero fourth derivative on a rotation commutator. For $t=0$ or $\delta=0$ this source of a derivative is absent. Further steps for these cases require additional input.