# A common positive middle class separates the two marks

Proof draft. Read with fano-grid-reciprocity, fano-grid-third, fano-grid-finite, fano-pointed-middle and, where indicated, fano-omitted-axis. This concerns the full rotation group with independent sign, full middle algebra and $B=\theta=b'=0$ in the first neighbor. Assume the first digit on the plane of the second neighbor is scalar, $\theta_2=0$, and that
$$
        k=C_0 a,\qquad
        \delta=J_{u,u}-J_{v,v}=r^t a
$$
in the notation of fano-grid-reciprocity, with $J$ denoting the second digit on the first neighbor. Thus $r$ has the opposite convention to the corresponding vector in fano-omitted-axis. The initial representative of the mark must satisfy
$$
                   C_0 N\notin\mathbf F_3 N .                        \tag{1}
$$
For nonscalar $C_0$ one can always choose this initial representative. Indeed two columns suffice to witness failure of scalarity. Pick the two nonzero diagonal entries of $N$ on those columns. In the nonsymmetric case choose a pair witnessing $C_{0,ij}\ne C_{0,ji}$ as required for fano-pointed-middle §6, which also suffices. For $\delta\ne0$ the temporary change of gauge in fano-omitted-axis §11 permits this choice independently of which axis is needed for the later secondary switch.

Write $J_1,J_2,J_3$ for the first, second and third neighboring lattices. The last is legitimate since $\theta_2=0$. Its outside basis is $H_3=\lambda H,\ Z_3=\lambda^{-1}Z$ where $H=\lambda u,\ Z=\lambda^{-1}v$ on the second. In particular
$$
        M_3=J_3[\lambda]=\chi H_3\oplus E\oplus\chi Z_3 .
$$

The first-digit parts in $E$ on the two outside vectors are $0,C_0 a$ by rescaling. Its second digit on $H_3$ has zero $E$ part as well. On the line-and-sign field all three lattices have the same first digit on $E$, with zero mixed blocks from or to $E$, although the first digit on the outside plane of the third one need not be scalar. All claimed conclusions here are conditional on the common geometric, initial twist, interpolation, Cassels–Tate formula and finiteness inputs of the cited notes.

## 1. A test on the original old places

Use the old local assignments and fully pointed lift $X$ of $x=(Na,d u)$ from fano-pointed-middle, with $X$ valued in $J_1^\chi[3]$. At the moment only consider the ordinary preparation before any higher variations. Let $D$ be the negative first Selmer on $J_2$ with zero gauge residue, and $C$ the analogous space on $J_1$, as in fano-grid-reciprocity. The ordinary relative marked-row controls put $dH$ in the radical on $D$.

The extra question whether
$$
                    dZ\in D\ \text{and}\ dZ\in\operatorname{rad}D    \tag{2}
$$
has an answer determined by the **original old data** alone. This works both without and with the one free middle pair of §2.

Write $P_{12}:J_1^\chi[3]\to J_2[3]$ for the two-layer map retaining the $u$ coordinate and putting it in $Z$. It is equivariant: the $u$ row on the first lattice and $Z$ column on the second have scalar first digit $c$, and the signs agree on both layers. Use the semilinear coordinates compatible with a negative involution. The following is a global lift of $dZ$ through $\lambda^2$:
$$
        W=P_{12}X-\lambda\big(C_0Na-(r^tNa)Z\big).                    \tag{3}
$$
The correction is an ordinary character with values in $M_2$.

This lift is locally Kummer off the initial old places. At an inert scalar support use the local sign field, which suffices by restriction of degree prime to three. The two-layer Kummer $X$ is represented by the differential of a point $m/\lambda^3$ in the torsion torus. Its numerator has residual $u$ coordinate $l$ given by the ratio of $d$ to the scalar inertia. At an axial site on $i$ we have $l=-N_i$. Compare the projection $P_{12}X$ with the differential of the point of numerator $m_u Z$. In the kernel layer the discrepancy is exactly
$$
                      \lambda\, l(\delta Z-C_0 a).
$$
Indeed the first-digit rows agree, the second coefficient of the $Z$ column into $H$ vanishes by isotropy, and the second coefficient from $E$ or $v$ to $u$ on the first lattice is zero by orthogonality and our initial assumptions. Corrections to the local representative by coboundaries project to coboundaries. Substituting $l=-N_i$ gives precisely the subtracted term in (3). At inert sites with trivial line Frobenius both are zero. At the split line-trivial scalar sites the same calculation applies with both characters zero. At unused good places all terms are unramified.

At each initial old place this condition on $W$ depends only on the pointed lift, with deck ambiguity allowed. Over the sign field that ambiguity changes (3) by a multiple of $\lambda dZ$. If $dZ$ is not locally Kummer, no lift can be Kummer. If it is, $\lambda dZ$ is a kernel-layer Kummer here, by the local sign identification and the first Kummer condition. Equivalently use the deck action on $W$ itself. Thus one may use the initially chosen lifts before any of the fresh choices are made.

Finally, if (2) holds, the finite pairing criterion supplies a global Selmer lift of $dZ$. Its difference from (3) comes from $H^1(k,M_2)$ and satisfies the ordinary $J_2$ positive local conditions away from the original places by the kernel-layer preimage property. We impose on this **relaxed** ordinary system that it be zero or generated by the free positive middle class, already Selmer. This is ensured by §2. Consequently (3) itself is locally Kummer at the original places. The converse is immediate. This proves the announced test. In particular no choice of parity is being based on a row that may change under the later inert and ordinary preparations.

## 2. The common growth pair and the primary controls

If the test fails, use no growth, and if it passes use exactly one free pair. Call the positive free class $g$ in the latter case.

Start with the cuts of fano-pointed-middle, including the negative relative system and the positive test group for lifting $x$. Also cut **every ordinary scalar character** unramified off the originally protected places and gauge by enough inert identity-line and axial inverse pairs. This uses multiplicative sign independence as in fano-grid-height §3. A trivial-coefficient character is unramified at a fresh inert site away from three, so no new ordinary characters arise at these sites. The positive $J_2$ condition is zero at each retained inert support. Therefore the positive $J_2$ system, even relaxed at all originally protected places, is zero. In all uses of the cuts keep the ray and character corrections for the marked lift.

Impose the repeated-axis families of fano-grid-reciprocity so that **every** plane line in $D$ has unbounded fixed rank against its pure middle. This is possible by (1): for each $(b,c)\ne(0,0)$ some column of $-b I+c C_0$ is nonzero. Choose the parity of $C$ even and of $D$ odd in the no-growth case, even in the growth case, **after allowing for** the increase of each dimension by one in the growth case. The identity and axis parity switches of fano-grid-reciprocity §2 do this independently.

For growth use fano-interpolation §13 on the common positive middle only, with all test types zero and identity on all other factors of $D_+$ there and on $D_-$. The effective right and left kernels have independent recorded readings in the positive and negative middle. This works simultaneously on the three lattices: at every physical split site their residual, first-digit and scalar-source systems have identical middle parts and zero mixed blocks. The remaining plane has invertible auxiliary matrices, including on the third lattice by triangularity. In choosing the literal joint middle projector, first use the sign and full middle algebra on the semisimple factors, then square the lifted projector to kill the possible strictly triangular part. Thus a common positive pure-middle class $g$, with exactly zero old localizations and private middle readings, is added. It also spans the entire positive $J_2$ system relaxed at the originally protected places, since the homogeneous kernel calculation has zero effective old correction on the whole old space. These assertions persist under the invertible triangular observations below.

In addition to the ordinary and relaxed systems record the **positive middle-only** system with the initial old places unrestricted, zero at the inert identity sites, and unramified at the inert axial sites. Its prior classes are cut to rotation inflations if one retains the zero condition at the inert identity sites. With growth, this means the only possible new noninflated middle projection is a multiple of $g$. Indeed at the fresh split sites all equations on the middle are separate, including when the relative positive system additionally allows pure $u$ differences there. 
The same system bounds the positive middle projection of $J_3$. It also kills pure $H_3$ characters in the **negative** $J_3$ system by applying instead the ordinary scalar cuts and the invertibility on that plane. Indeed a pure $H_3$ member of the negative grade must vanish locally at an inert site: it is unramified there, while the new Kummer graph intersects the unramified space trivially. On split sites the $H_3$ system is just the scalar graph. At all steps use zero effective corrections for this scalar system as well.

Use the joint private observations of fano-grid-reciprocity §4, including the relaxed negative system for the exceptional test, and use partial pointing at the new split sites as in fano-pointed-middle §5. If necessary prescribe the same auxiliary ordinary character vanishings throughout. Growth with zero types introduces no obstruction to those prescriptions. For the **positive** private readings of $g$ one can simply take its original recorded inertias: they are unramified on all fixed earlier characters and have arbitrary middle readings. They are zero on all positive scalar characters from the old values $d$ and the ordinary pure $v$ system by the simultaneous invertible scalar calculation (or use recorded observations to ensure this). They can be taken with positive sign projection over the sign field, so they vanish on every negative-sign character. Ordinary rotation readings can similarly be taken with zero $g$ reading by using these private elements to correct them.

The relative positive tests on $J_1$ now have the form
$$
                     (T a+jg,\ p u+e v)
$$
with $T$ diagonal and no $g$ term in the no-growth case. Handle the terms with $j=0$ as in fano-pointed-middle §§1,5: those with $e$ a multiple of $d$ are the fixed Brauer comparisons, and the remaining marked entries can be adjusted using sign-negative readings. With growth the extra dimension contributed to the relative system is exactly the ordinary free class $g$, since it is itself pure middle. Use a commutator of a rotation reading and a private positive reading of $g$. These readings may both be taken on the positive-character part, so they kill $d$ and every other negative-sign character. The entry against $g$ changes by the arbitrary evaluation of a linear functional on $N$, since the available increments are
$$
                  \pm\beta_E(N a(\gamma),g(\tau)).
$$
They are zero against all old relative entries with $j=0$. This includes the extra old constraints used to change the local targets in fano-pointed-middle §6 when $C_0$ is nonsymmetric: these designated changes and their compensating rotation commutators can be performed first.

The ordinary controls now give
$$
    \operatorname{rad}C=0,\qquad
    \operatorname{rad}D=
    \begin{cases}
       \langle dH\rangle&\text{without growth},\\
       \langle dH,dZ\rangle&\text{with growth}.
    \end{cases}                                                   \tag{4}
$$
To spell out the one change in fano-grid-reciprocity §5, every plane line now has the fixed rank growth in (3) there. The argument for ranks two and one modulo $d$ works verbatim. At rank zero the only potential extra direction is $dZ$, and its radical membership is already decided by §1. The quotient completed by the common negative middle form is therefore even in both cases. Growth adds no plane projection and has zero old correction even for the pure-plane subsystems.

The fixed-rank witnesses against $Y$ in that proof still apply: their old middle assignments are retained, and the added split sites with $a=0$ have zero second mixed columns. The final middle-only negative adjustments annihilate $g$ by their sign, and change no positive marked entry. As in that proof, the two nonsingularity choices each have marginal probability at least $5/8$, so can be simultaneous without independent middle adjustments.

## 3. The exclusion on the third lattice

Assume growth. A positive first-layer class on $J_3$ with $Z_3$ coefficient $d$ has middle component
$$
                            - C_0 N a+j g.                          \tag{5}
$$
Indeed the old identity test and common interpolation restrict it to $T a+jg$ for some $T$. At an inert axial site on $i$, its middle Frobenius reading equals the mixed first digit on $Z_3$ times the normalized $Z_3$ residue, since the $H_3$ mixed digit is zero. This is $-N_i C_0 a(\mathrm{Fr})$. The old reading of $g$ is zero. All three axes occur, proving (5).

The ordinary alternating entry against $g$ is the same for **all** such classes. Subtracting a multiple of $g$, their difference is pure $H_3$. Its pairing with $g$ is zero: the $H_3$ line is stable through the first digit, so a global lift supported there has differential pairing identically to zero with a middle class. At the initial and inert places the class $g$ is zero, and the local correction at all active split places has zero middle component by the vanishing of the second $H_3$-to-middle digit. This is exactly the local computation in fano-fixed-block §§1,2, now with the $H_3$ line as input.

In the commutators of the rotation readings with the private $g$ readings in §2, use the **same** linear functional on $C_0 N$, up to a common nonzero factor. By (1) the two values can be prescribed independently. Thus besides the indicated marked entry on $J_1$ we can require the entry of (5) against $g$ to be nonzero if any such class exists. The sign-negative scalar variations which are used subsequently have no effect on this entry: the $g$ reading vanishes at both ends. These terminal calculations are made on the old gauge complements. The ordinary commutator switch preserves those complements literally on all three lattices, since the first digits and all residual cocycles are additive over $K$ and the chosen terminal type is the scalar gauge inertia times a commutator. Any class as in (5) can be normalized by subtracting the $H_3$-torsion Kummer without altering (5) or the $Z_3$ coordinate. We have therefore arranged
$$
       \text{no primary radical class on }J_3\text{ with }
                           Z_3\text{ coordinate }d .                 \tag{6}
$$

## 4. Higher variation and finite implication

Without growth, (4) is sufficient by fano-grid-third and the exceptional calculation of fano-pointed-middle. With growth use the finite argument of fano-grid-finite. The necessary variation extends as follows.

Every negative three-torsion class on $J_1$ has first projection into the positive primary radical. Multiplication by $\lambda:J_1\to J_2^\chi$ sends this projection into $\operatorname{rad}D$, reading only its $u$ coordinate. Thus the latter coordinate is a multiple of $d$ on the gauge complement. After subtracting the corresponding multiple of $x$, the only possibilities are
$$
                                jg+e v.                             \tag{7}
$$
This uses the three retained inert axes, as in §2, to make the diagonal inflation zero when the $u$ coordinate vanishes.

Include precisely the gauge-normalized positive primary radical tests of shape (7), with linear choices of their two-layer lifts, as well as the negative first-layer tests. The cubic extraction of fano-grid-third §5 applies to these residual cocycles without any change in its proof. Formula (7) there is replaced by the contraction of
$$
                       d\wedge e\quad\text{and}\quad
                       j\,\beta_E(Na\wedge g)
$$
up to the coefficient units on the corresponding blocks. They occupy the exterior squares of the two distinct sign spaces. The second tensor is nonzero by the private middle readings, independent of $a$; for instance use a rotation reading and a zero-rotation private element. The only possible surviving direction is still $e=d,\ j=0$. The negative private observations kill the larger splitting field for these tests as well: in addition to the old scalar conditions they kill $g$ by the opposite sign or by their recorded zero positive-middle block. In particular the quadratic readings against the negative tests still work. The exceptional calculation of fano-pointed-middle applies using the pointed targets in §2.

Retain the entire ordinary residual and primary data on all three lattices, including $g$ and its pairings, during these higher variations. As in fano-grid-third §4, the normalized gauge is zero on every ordinary complement. The private sites have first digit identity and the balanced repetition gives no effective correction. Since their Frobenii agree with gauge inertia on the chosen ordinary primitives, the primary entries are unchanged. The auxiliary linear systems used above with ordinary positive or pure negative scalar tests are likewise retained. Thus the selected higher test values give orthogonality of $X$ against every negative three-torsion class of the first neighbor. By (4), (6), the dimension at most one of the positive second-neighbor group and the finite argument in fano-grid-finite, $X$ is globally Kummer. This gives the required original Kummer conclusion.

**Scope.** For $\delta\ne0$ use fano-omitted-axis §11 before the higher tests in this section. Its change of gauge and return preserve the growth pairing (6), the normalization of the ordinary scalar cut, and the indicated primary matrices. In particular the growth class can be made zero on the omitted-axis Frobenii by the retained inert axes, and the original $\lambda^2$ transfer to the bottom of the initial lattice is kept. This extends the stated argument to all $r$ under the hypotheses of that note. The scalar $C_0$ case uses the separate arguments of fano-grid-scalar and fano-grid-derivative, with their specified limitations. No conclusion here dispenses with the external arithmetic or geometric inputs.
