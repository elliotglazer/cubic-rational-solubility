# Local failures when the two summands split to higher precision

Proof for audit, 22 December 2026. This continues **fano-high-derivative.md** (HD) and **fano-odd-derivative.md** (OD). We use the full elementary rotations, independent sign, the full middle algebra over the line field, the nonzero scalar $B=pI$, $\theta=0$, and the same arithmetic, finiteness, growth and jet hypotheses as there. In particular this is one case of an argument, not a general theorem on surfaces.

## 1. Statement

Use $w=pu+v$, $l=pu-v$, $W=E\oplus\langle l\rangle$, $P$ orthogonal projection onto the first line $w$, and $x=s+\mu$, where
$$
                   s=\frac{d}{2p} w,\qquad
                   \mu=Na+\frac{d}{2p}l .
$$
Here $s$ is $s_0$ in OD and $d=d_*$. Use the disjoint quadratic extension of HD §2 making the originally protected places contain $\mu_3$, and retain the choices of tangent directions, with the same identifications of the two signs at those places. We may make two further quadratic extensions, split there and disjoint from all fixed data, so each such place has at least four copies whenever needed. The initial simultaneous corrections then apply with the original sums multiplied by four.

Suppose $h\ge2$ and put
$$
                    e=2\lceil h/2\rceil .
$$
Assume the two summands split as Galois modules, orthogonally and compatibly with the sign, through length $e+2$, and the originally protected Kummer conditions split through length $h-1$ in both signs. Suppose at least one such local Kummer condition **does not split** in length $h$. Then the neighbor method gives the point. This includes failures invisible to both projections of the marker. For the last comparison one may allow the first module failure at order $e+2$ itself. Include its constant residue character in the HD §6 correction. In fact equivariance modulo $\lambda^{e+2}$ is what the stated assumption means. Good places introduced by scalar ramification have local splitting through $e+1$ by torsion division.

The proof uses two devices. First prescribe localizations of the second digit of the marked class, and insist on the full third-layer lifting obstruction vanishing on this precise choice. This fixes the same second digit in all surviving higher calculations. Second, a nonzero mixed pairing on extra classes can give an intermediate radical containing a sum of two mobile directions besides the two pure marked ones. The next even pairing on that sum against the projections is then controllable on both sides.

At each original place denote the length-$h$ off-diagonal discrepancies by
$$
            \delta_w(z)\in H^1(W)/\mathcal L_W,\qquad
            \delta_W(Y)\in H^1(w)/\mathcal L_w .
$$
Take a local Kummer lift of a pure $w$ residual class $z$ through $h-1$ in its summand and lift again as a local Kummer through $h$. The $W$ component in its final digit gives the first map, and the other is analogous. Signs are those of the digit. These are well-defined by HD §4, and adjoint up to the polarization sign. Indeed pair the two actual lifts by the length-$h$ pairing. All terms are zero except the two final digit pairings, since the lower parts are pure and orthogonal. Thus a failure of either projection is detected by some
$$
                         \Omega_v(\delta_w(z),Y)\ne0.             \tag{1}
$$
Conversely if both maps are zero, then the actual local Kummer lifts split. This follows by subtracting the allowed final digits and using splitting one level lower. We henceforth use copies of a place of (1).

## 2. Fixing the second digit

This section applies when
$$
                 \delta_w(s)=0,\qquad\delta_W(\mu)=0             \tag{2}
$$
at all the original places. Use it only in those cases. The geometric local Kummer cocycles $U$ are those of HD §6, given by the differential of the division on the covering variety. We shall impose a globally Selmer lift $X_2$ of $x$ through the second digit that agrees there with $U_2$ on $G_K$ up to deck scalars. These scalars commute with $P$.

Use the relative primary argument of **fano-pointed-middle.md** §1. At each original place prescribe the chosen $U_2$ allowing a change by $\lambda j x$ with $j\in\mathbf F_3$. This is exactly the stated deck freedom. The old conditions elsewhere are the usual local Kummers. Thus the relative tests are positive classes with
$$
                    \beta(x\cup y)=0
$$
in local cohomology at the original places, with ordinary Kummer conditions elsewhere. The formula of **fano-middle-brauer.md** §§3–7 for the relative obstruction of
$$
                         y=(X a,r u+q d v)
$$
with diagonal $X$ and scalar $q$ holds unchanged. Indeed $D=X+qB^tN$ is diagonal, and the only effect of the prescribed local lifts on the proof is to use the original trivializations in formula (6) there. No local Kummer condition on $y$ was needed in that computation. Thus the relative obstruction is zero on these tests.

Here are the details allowing the intervening growth. Before growth use the ordinary inert identity and axial cuts also for the relative tests, which originally form a finite space. They cut the middle projections down to diagonal inflations since no new middle ramification is possible at inert sites. Normalize away torsion at the gauge as usual. On adding a new inert axis an inflation remains an inflation; a positive test with middle inflation retains its diagonal form. After all growth use observations with zero effective output as in **fano-interpolation.md** §§12–13, on the enlarged positive group and ordinary negative group together. Their equations work on arbitrary old global inputs, so require no new duality statement for an enlarged group. Thus we have private middle readings for every positive test modulo the tests with diagonal inflation, and all ordinary negative members. The annihilator argument for the positive readings on the line field is unchanged: restricting to types killing the protecting characters can only miss a middle coordinate equal to a combination of those characters and rotations. Its values on the initial detecting triples remove the additional characters by the inert Kummer condition. Extend an ordinary mobile basis modulo ordinary hidden members to the relative one, since an ordinary member with inflated middle there is already ordinary hidden.

The joint terminal variation on all relative tests consists of the changes
$$
                        \operatorname{Alt}\beta(x,y)
$$
as in the relative argument of the cited §1, evaluated on pairs of readings on $G_K$. It gives the prescribed row on the mobile complement by private middle readings and a nonzero $Na$ reading. On the diagonal hidden space it tests $d\wedge y_v$, where $y_v$ denotes the $v$ coefficient. The annihilator is exactly the case $y_v=q d$ just treated. Thus we can arrange the relative lift while retaining all later scalar freedoms modulo $d$, and all other positive middle freedoms subject to keeping the prescribed row. In particular:
* Changes of the scalar form modulo $d$ affect none of these relative equations.
* For other hidden-to-mobile entries use rotation readings and private middle readings, keeping the prescribed contraction with $Na$ zero on the **whole** relative complement. On the ordinary positive $W$ space this leaves just the usual exclusion of $\mu$ among independent nonzero middle matrices. The remaining mobile-to-mobile changes are made with the private readings. Negative entries use the negative private readings, killing the enlarged positive projections. The relative group itself persists under the terminal action by the same zero-output equations, with transported torsion.

We shall always arrange zero ordinary negative primary radical when using this section. After this primary choice use **fano-jet.md** at $n=2$, on the chosen $X_2$. Require that its entire obstruction to the third layer vanish on the whole negative gauge complement, not only on the negative primary radical. The coordinates are independent by the private middle readings and a nonzero $Na$ reading, exactly as in HD §7. Preserve the primary pairings and the specified local values of $X_2$. These local values are permitted lower tests in the extraction of **fano-jet.md** §§4,8: on restriction to $G_K$ at each original place, the second digit of the corrected cochain (5) of that note involves at most two binary variables per summand, strictly below the leading three. Require the old values on a fixed finite collection of Galois elements detecting the residual local characters. Such equalities suffice because when the lower solution equations hold the difference of the two second digits is an additive character there. The equalities hold at the origin. Use at all subsequent steps the same preservation of a solution through layer three with the given local second digit, as lower conditions. The third-layer errors use at most three variables per summand, less than the leading weight of any such step. If desired, also fix the previous second-digit evaluations at the auxiliary gauge by the same rule.

Consequently whenever $x$ lifts globally through any layer $r\ge3$, its global lift can be taken with this same second digit on the old completions. Indeed subtract the two lifts through length three. The difference is $\lambda$ times a negative Selmer lift of length two by the Kummer preimage property. Its residual class belongs to the negative primary radical before quotienting torsion. Therefore this difference in the second digit is a torsion Kummer. Subtract a global torsion Kummer lift in the kernel part through any needed length; this makes the cochains agree on $G_K$, where residual coboundaries vanish. This adjustment does not change $x$. The comparisons below use actual cochains over $K$. The prescribed old second digits then agree after the local deck scalings, over which all geometric comparisons are invariant.

## 3. Two pure projections and one mixed vector

We record the end of the proof when (2) holds and additionally
$$
                      P U_e\ \text{is locally Kummer}             \tag{3}
$$
at all original places. If $h=e$ this follows already from (2) and lower splitting. If $h=e-1$ we test this additional condition in §7. It then holds at all fresh and unused places by splitting there.

Suppose the positive survivors after $d_e$ are
$$
                        \langle s,\mu,z+Y\rangle ,                \tag{4}
$$
with zero negative survivors, where $z$ is a positive pure $w$ member with scalar character independent of $d$, and $Y$ is positive mobile $W$ with private middle readings. The vector $z+Y$ must survive; the two summands individually need not survive. At $e+1$ there is no negative test. At $e+2$ we claim
$$
                             d_{e+2}(x,s)=0.                      \tag{5}
$$
Compute by the Weil cup of HD §6 with $h$ there replaced by $e+2$. More explicitly the sum of local invariants of
$$
                        \tfrac12\mathcal E(U,P U)                \tag{6}
$$
on length-$e+2$ local Kummer lifts agreeing through $e+1$ with a chosen global Selmer lift of $x$ gives (5) up to a common unit. This follows by the symmetrized global cochain computation of OD §6, now with $Z=0$ and commuting $P$ at this precision. The local corrections for the two orders agree by cup commutativity on compact supports. No assertion that the projected lift is itself Selmer through $e+1$ is necessary.

At an original place choose the global lift as in §2. The local lift in (6) differs from the geometric one, after deck scaling, by $\lambda^2 T$ with $T$ Kummer through length $e$. The linear term in this change vanishes by pairing $T$ with (3). The quadratic term vanishes by the local splitting through $e-2\le h-1$, and for $e=2$ it is identically zero by degree. At the other places, one digit of agreement suffices: the difference is $\lambda T'$ with $T'$ Kummer through length $e+1$, and the same two terms vanish using splitting through length $e+1$. Consequently the total can be computed geometrically. The residue calculation of HD §6 gives zero total by the initial simultaneous corrections. Include the character there at the outset. This proves (5).

Now vary $d_{e+2}(s,z+Y)$ and $d_{e+2}(\mu,z+Y)$ independently by the higher jet variation. For the first use the two independent scalar characters since $w$ is nonisotropic. For the second use a private middle reading on $Y$ and a rotation with nonzero $Na$. That second variation has zero first entry. Keep the lower conditions including §2 throughout. Prescribe opposite nonzero entries. The radical is precisely $x$, proving the point.

Here is a convenient way to obtain (4). Arrange that the primary preparation uses the positive space
$$
                 \langle s,z_1,z_2,\mu,Y_1,Y_2,Y_3\rangle         \tag{7}
$$
and no negative space as radical if $e>2$. When $e=2$ this list denotes the active part of the primary matrix, not its radical. The $z_i$ have independent scalar characters together with $s$ and the $Y_j$ are private mobile $W$ members. We address the extra primary entries at $e=2$ separately in §4. The $w$ dimension is odd and the $W$ dimensions even. Keep (7) through all pairings below $e$; any odd indices have zero negative tests. The procedure at even indices below $h$ uses all alternating forms on each of the two blocks as in OD §10; the cross entries are zero by splitting. If $h=e-1$ the possible extra index $h$ is odd.

For $e>2$, suppose the mixed entries at $e$ involving $s$ or $\mu$ are zero, and the two rows on $z_1,z_2$ against the three $Y_i$ are
$$
                              (1,0,0),\qquad(0,1,0).
$$
Use the same four and three private/scalar directions as at the lower indices to make the two diagonal blocks zero except for $d_e(Y_1,Y_3)=1$. This gives rank four on (7) and precisely the radical (4) with $z=z_1$, $Y=Y_3$. These diagonal choices are compatible with §2: the higher variation on any current coordinate keeps the earlier actual lifting equations and second-digit restrictions as lower conditions, and (3) and all mixed-entry calculations used below apply whenever those conditions hold.

## 4. Even local failure

Take $h=e$. If (2) fails, apply HD §13. Suppose (2) holds. For $h\ge4$ use the two replicated detectors of (1) independently at two places. More precisely use HD §§9,13 for $z_1,z_2$ and for positive $W$ members with the two local data $Y$ separately. Choose $Y_3$ with zero original data. As in HD §13 include axial markers for each $z_i$ and spare axes, so their two scalar characters and $d$ are independent modulo the pure $l$ characters. The primary growth and completion is that of HD §13, imposing also §2 and retaining the three $Y_i$ in place of one, by adding combinations of the $Y'_j$ if necessary. Those corrections have zero original data. The mixed entries at $h$ are exactly (1) summed over the original places by HD §4. Rescale to the two required rows and apply §3.

For $h=e=2$ the primary mixed matrix may have additional entries on members outside (7), so use the following direct construction. Write $F(z,Y)=d_2(z,Y)$ on pure $w$ and pure $W$ members. This is a fixed bilinear form given by (1), supported at the original places. It annihilates $s$ and $\mu$ by (2). Use an inert axial inverse pair to give a distinguished positive $w$ member $z$ with zero data at all original places, independent of $s$ even modulo the bounded pure $l$ space $Z_l$. In particular $F(z,-)=0$. Include a detector $z'$ of (1) and a positive mobile member $Y$ with $F(z',Y)\ne0$. Use odd positive $w$ dimension and even $W$ dimensions. Make the marked row vanish by §2.

Write $A$ for the alternating primary block on $Z_w/\langle s\rangle$. Prescribe the row
$$
                         A(z,t)=F(t,Y)
                     \qquad\text{for all }t\in Z_w .
$$
This row is nonzero and has zero diagonal. It ensures the desired cancellation against every pure $w$ argument for $z+Y$. The remaining choices of the scalar form modulo $d,z$ give a probability bounded below for $A$ to be nonsingular: equivalently make the form on $\ker F(-,Y)/\langle s,z\rangle$ nonsingular. At the same time the pure $l$ rows are independent on the many $Y'_j$ by the same estimate as in HD §13, since the one extra imposed row costs at most one of the independent columns there.

Eliminate the nonsingular block $A$. The resulting alternating block on $W$ differs by a fixed Schur term, zero on the row of $\mu$ and all rows of the $Y'_j$ because $F$ vanishes there. The Schur term also vanishes on $Y$, since its mixed column corresponds precisely to $z$ and $F(z,-)=0$. Add a combination of the $Y'_j$ to $Y$ to make its entries against $Z_l$ zero. Neither the imposed row nor the Schur computation changes. The ordinary private completion gives precisely $\langle\mu,Y\rangle$ as radical on the resulting $W$ block, and zero negative radical, as the prescribed marked row is kept and private readings change none of the mixed entries. Before elimination the radical is therefore exactly (4). Apply §3, including the third-layer choice of §2.

## 5. Odd local failure and its next mixed entries

Now $h=e-1\ge3$ is odd. If (1) holds for any pure middle tester use OD §10. Otherwise for every positive pure $w$ class $z$ the local discrepancies admit representatives $b_{z,v}l$ with scalar coefficients. This is the elementary annihilator assertion of OD §3 with $B_0=D_0=0$, applied locally, since every such discrepancy annihilates the pure middle negative Kummers. We shall use this for finitely many $z$ constructed before the final growth. The scalars can be chosen globally as a single character $b_z$ of sign $\chi$, with zero at the gauge, extending by inert identity pairs. Indeed the rotation moments follow by pairing with the negative torsion classes $(A r,-(a^t r)l)$ as in OD (6). Here the discrepancy of those torsion lifts towards $w$ is zero identically because the module splits through $h+1$. The only possible additional ramification of $b_z$ is then inserted with trivial rotation, with arbitrary $b_z$ residues and scalar twist valuation one, and zero $d$ residues. Use inverse pairs for the ray equations. Thus $b_z$ is zero at the nonzero inert axes and the class $b_z l$ is locally Kummer everywhere except possibly the original places. A pure $w$ member $z$ made before these insertions remains Selmer since the new inert identity localizations of its unramified scalar character are automatically zero. At the subsequent split growth, continue $b_z$ by the upper/lower block method of OD (7) with $\rho=0$, preserving its original data. The same applies simultaneously for finitely many such characters.

We use $Y'_j$ with zero original data and $l$-coefficients $\kappa_j$. The latter are independent by their separate axial residues. Before the higher choices we have a prospective value for
$$
                               d_e(z,Y'_j)
$$
which, under the terminal scalar commutators, varies by
$$
                             c_1\,\omega(\kappa_j,b_z),          \tag{8}
$$
with $c_1$ a common nonzero scalar. To see this, apply OD §§6–7 to $x'=z+Y'_j$, $s'=z$, $Z=b_z l$. The correction towards $w$ is zero since $Y'_j$ has zero original data. Equation (14) there holds for all local lifts through $h$ by the choice of $b_z$. The sole required primitive of degree one has differential $\beta(x'\cup Z)$, locally zero by the same argument as there. Thus (15) gives a value before the lower choices, and (18) gives (8) after fixing the order of the alternating entry. One may take all these prospective values jointly and linearly in $Y'_j$. Explicitly in the total formula the term from the square of the $Y'_j$ lift is zero: away from the original sites the summands split through $e$, and at the original sites use the zero lift. The constant term from $z$ alone is also zero. At the original sites take a local lift of $z$ pure through $h-1$. Its $W$ discrepancy at $h$ is $b_z l$ modulo the local Kummers. The self-cup of the $P$ projection then vanishes since its difference from the Kummer self-cup uses the self-cup of the $W$ part, in order $2h-2\ge e$. The correction cup with $\lambda^{h-1}b_z l$ and its global primitive vanish as well by orthogonality, since $f$ preserves the two summands. The same calculation works elsewhere by splitting. Alternatively the variation on any linear combination follows directly from the formula in OD §6.

Here is the rank conclusion needed below. For scalar $z_i$ with discrepancies at separate copies of (1), the $b_{z_i}$ are independent modulo $Z_l$: the original old local classes of $b_{z_i}l$ modulo Kummers detect them separately. Ensure also that the characters $z_i$ and $d$ are independent modulo $Z_l$ and these $b_{z_i}$ by the extra nonzero axial assignments of HD §13. If we require $s,z_i$ to be radical in the primary positive $w$ block, impose the corresponding rows, then vary $\omega$ modulo $d,z_i$. On the $Y'_j$ the rows (8) and the primary $Z_l$ rows together have full rank with probability tending to one as the number $n$ of the separate axial pairs grows. Indeed each nontrivial combination tests an alternating form against a fixed nonzero character modulo the removed directions on $n-O(1)$ independent arguments, so costs at least $n-O(1)$ scalar equations. There are boundedly many such combinations by HD §3. The noiseless entries here can be arbitrary. The ordinary nonsingularity requirement on the quotient of the primary $w$ block has probability bounded below as before. Thus we can make the required rank choice and find combinations of the $Y'_j$ with prescribed entries in (8) while annihilating $Z_l$. These combinations can be chosen linearly independent whenever a fixed finite number are requested.

Further terminal positive or negative middle choices in the ordinary completion can be made without changing those rows. Indeed the relevant variation is solely on the scalar coordinates in (8); choose private middle readings killing them. To see this also for the extra $b_z$, these are pure $l$ data with zero effective scalar output in the preparations, so the differences of inertia readings for the selected **middle-only** observation blocks kill their scalar responses. Higher choices then use the gauge Frobenii on the earlier comparison fields, as in OD §7. All of these prospective entries are therefore the true $d_e$ entries for the indicated arguments if they survive to that layer.

## 6. Odd failure on a marked projection

If $\delta_w(s)$ is nonzero at some original place, use §5 with $z=s$. It gives a mobile $Y$ in the span of the $Y'_j$ with $d_e(s,Y)\ne0$, annihilating $Z_l$ in the primary. Here and in this section make
$$
                                d_e(s,\mu)=0                      \tag{9}
$$
by OD §§6–8 with $D=0$, $C=\rho=0$, and no derivative test. In detail use $Z=b_s l-\gamma w$ where $\gamma$ represents $\delta_W(\mu)$ by the negative $w$ cut and Poitou–Tate. If the $v$ character of $Z$ is outside the hidden span, the extra scalar change of OD §7 sets (9) and retains the freedom modulo $d$ used in §5. Otherwise use (19)–(20) there and the protected residue characters to obtain (9). This argument did not require OD (2). No pointing of the second digit is used in this section.

Use the positive primary radical $s,\mu,Y$ and zero negative radical. Keep these to $e$; splitting gives the cross conditions below $h$, the odd index $h$ has zero negative tests, and the private middle reading supplies the even entries on $\mu,Y$. Now $d_e(\mu,Y)$ can be made the negative of $d_e(s,Y)$, so the point follows.

Suppose instead $\delta_w(s)=0$ at every original place and $\delta_W(\mu)\ne0$ somewhere. Use $b_s=0$ and let $\gamma$ be the preceding correction of $\mu$ towards $w$. Then $\gamma\notin Z_w$ as its original data fail to be pure $w$ Kummers. Use two replicated $z_1,z_2$ as in §5. The total defining $d_e(z_i,\mu)$ uses correction $b_{z_i}l-\gamma w$ and its terminal scalar variation, up to the common signs, includes the entries
$$
                     \omega(z_i,\gamma),\qquad\omega(d,b_{z_i}).
$$ Here and below $z_i$ in a scalar form denotes its character. This again follows from OD (18). When (9) is obtained using a hidden subtraction, keep the **original** $\gamma$ for these two formulas; the subtraction is only for the marked comparison itself. After fixing the $d$ row and the primary rows of $z_i$ on $Z_w$, the two coefficients on $\gamma$ are still free. Thus make the column against $\mu$ equal to $(1,0)^t$, retaining all variations modulo $d,z_1,z_2$ used in §5. Use that section to give a mobile $Y$ on which the column is $(0,1)^t$, with zero primary entries against $Z_l$. Its mixed entry against $s$ vanishes automatically by the argument for (8) with $b_s=0$.

Keep positive radical $s,z_1,z_2,\mu,Y$ and zero negative radical through the lower steps. Use the same lower freedoms as in §3. At $e$ choose the two diagonal blocks so that $s+\mu$ is radical and $d_e(\mu,Y)=0$. This is possible since the three scalar characters are independent and $Y$ has private middle readings. The complementary matrix on $z_1,z_2,\mu,Y$ has invertible mixed block and zero bottom right block. Thus there is exactly one remaining radical direction, as required.

## 7. Odd failure invisible on the marked projections

We are left with (2). Use the second-digit prescription of §2. Put
$$
   \Delta_v=P U_e-\text{a local Kummer lift of }P U_{e-1}
            \qquad\bmod\mathcal L(v)                             \tag{10}
$$
in the last digit, taking the geometric $U$ at the original places and fixed-line or unramified lifts elsewhere. This is defined because $P U_{e-1}=P U_h$ is locally Kummer by (2). The ambiguity of a local lift is a residual Kummer, so (10) is well-defined. It is zero off the original places. Write its projections as $\Delta_w,\Delta_W$. It is independent of deck scalings since these are identity on the last digit.

For surviving pure positive $w,W$ members $z,Y$ we have, up to fixed units,
$$
          d_e(s,Y)=\sum_v\Omega_v(\Delta_W,Y),\qquad
          d_e(\mu,z)=-\sum_v\Omega_v(\Delta_w,z).                \tag{11}
$$
Indeed take a global Selmer lift $X_h$ of $x$ as in §2. Then $P X_h$ is locally Kummer: at an original place its difference from the projected geometric lift is $\lambda^2$ times a projected Kummer through $h-2$, hence Kummer by lower splitting. Off those places use ordinary splitting. Thus $P X_h$ is a global Selmer lift of $s$. Use it to compute the entry against $Y$. The projected global defect is entirely in $w$, hence does not contribute. If the lift of $X_h$ through $e$ is taken locally Kummer then its projection has the very discrepancy (10), since the difference from the geometric lift is $\lambda^2$ times a lift through $h-1$ and its projection is Kummer. The correction in the $W$ coordinate therefore gives the first formula, and the complementary projection gives the second. In particular, the two-column formula does **not** fix either of the diagonal blocks.

The marked entry $d_e(s,\mu)$ is zero. One may use HD §6 directly: the total projected self-cup on geometric $U_e$ calculates twice the first entry in (11) with $Y=\mu$ by the identities there, since $P U_{e-1}$ is locally Kummer. The total is zero by the same branch computation, as $P$ commutes even in length $e+1$.

If $\Delta_W$ is nonzero somewhere, use HD §9 to take a mobile $Y$ detecting it, with the prescribed value just at that original place. The correction by $Y'_j$ to annihilate $Z_l$ leaves (11) unchanged. Use the three positive survivors of the first case of §6, with the second-digit condition of §2, and finish as there.

If $\Delta_W$ is zero but $\Delta_w$ is nonzero, choose $z_1$ on which the second entry of (11) is nonzero, and $z_2$ with $\delta_w(z_2)$ nonzero modulo the local condition but zero in (11). For the latter use two further copies of a place of (1), with opposite $z$ values. The two copies have identical geometric assignments, so the contributions to (11) cancel. Use the separate axial markers for both characters. The rank argument of §5 with $b_{z_2}$ alone gives a mobile $Y$ with $d_e(z_2,Y)\ne0$ and zero primary entries against $Z_l$. Thus the mixed block on $z_1,z_2$ against $\mu,Y$ is invertible. Apply the second completion of §6, retaining §2 throughout.

If both vanish, (3) holds. Use two copies of (1) for the $z_i$, with separate axial markers. Section 5 gives the three mobile members of (7) with their required two mixed rows. In this case $e\ge4$. Use §3 to finish. This completes the proof of §1 under its assumptions.

All rank arguments here use a bounded number of designated scalar directions before the large list of axial pairs. One first fixes the finitely many additional residue characters for the end comparison, and takes the simultaneous corrections and detecting triples. Local tests (2), (10) use geometric data unchanged at the original places. New inertia assignments for extra members are made in inverse pairs, with the given equal marked ratios on each pair. The ordinary singular preparations of HD §9 are used before the large axial list, and all extra diagnostics after these preparations. Terminal changes and higher steps then use only fresh sites on which the protected residual classes have zero readings, and the earlier Brauer comparisons are maintained. No changes of the original local tangent data are required.

## 8. First module failure at the even index $e$

In this and the next section we relax the module hypothesis of §1. We still suppose $h\ge2$ and $h$ is the first old local failure, and that the module splits through length $h$. If its off-diagonal block already appears at $h$, use HD and OD for that index, subject to the lift convention explained at the end. Here take $h$ odd, $e=h+1$, and suppose the module splits through $e$ but
$$
                       D=\lambda^{-e}\operatorname{pr}_W R w
                                  \bmod\lambda
$$
is not zero. As in HD §11 one may adjust the lifted line in order $e-1=h$ without changing any of the $h$-layer data. If this adjustment kills all of $D$, use §9 or §§1–7. Otherwise take the alternatives of HD §§4,8,11 for $D$ at index $e$.

The odd arguments through §6 still work with the following small adjustment. Formula (8) only concerns terminal changes of a prospective total, for which OD §6 uses commutativity through $e$ and local splitting through $h-1$. Linear dependence on $Y'_j$ continues to hold. The square of a pure $Y'_j$ lift in the projected cup at fresh sites is zero: the projection starts in the **last** digit since the lower part can be lifted purely through $e-1$, and the last digit pairs with itself to zero. For a pure $z$ the same argument applied to its $W$ part, and the earlier original-place argument, give zero constant term. The marked comparison (9) uses the full residue correction in OD §8. Where §6 uses $b_s=0$, the row against the $Y'_j$ of $s$ may now be nonzero, but it is fixed under the scalar choices by (8). Impose its kernel on the span of the $Y'_j$ before the rank estimate, at a cost of at most one more dimension. The same procedure gives the required column there. Thus we can assume (2).

Use the second-digit prescription of §2. Formula (11) continues to hold, now with fresh-place terms from (10). At any fresh place splitting holds through $e-1$, so at that place the formula is independent of all lifts. In particular the marked mixed functional on positive $W$ is fixed before the primary choices, and HD §6, including the residue $D_l$, makes it vanish on $\mu$. More precisely use (10) at original places, which is fixed before these choices, and the actual torsion formula elsewhere. On the arc of twists where the lower solutions have been imposed this computes exactly (11), including after any terminal or higher changes.

If $D_E$ has non-inner restriction over the line field, use HD §4 at this index. Its pure middle $Y$ is zero locally on the old input, so the only contributions to (11) are those of its derivative sites, as computed there. If $D_l$ is independent of rotations and the middle derivative is inner, first choose the adapted lift with $D_E=0$, then use the triple in HD §8. In either case a mobile $Y$ has nonzero mixed value, and after correction against $Z_l$ one can retain a nonzero value by the random rank assertion of HD §3. Its fixed functional may be arbitrary there. The three positive survivors $s,\mu,Y$ and zero negative survivors through $e-1$ give the point as in §6. The lower even indices are strictly below $h$.

There remains $D_E=0$, $D_l=q^ta$ for $q\ne0$. At any inert axial support the discrepancy (10) towards $W$ equals, up to the projection sign, the localization of
$$
                       R=-\frac{q^t N a}{2p}\,l .
$$
We take the sign convention that adding $R$ corrects the projection, as in HD §11 with the normalized $s$. At the other fresh supports the same correction works trivially. At an axial site the analogous correction towards $w$ is a constant multiple of $(q^tNa)w$ by the adjoint block and the fact that the only nonzero residues of $x$ are proportional to $u$. Denote this latter correction by $R'$. Thus (11) can be computed by adding $R+R'$ to $\Delta$ and using only the original places by global reciprocity. If either corrected term is nonzero at an original place, use the corresponding case of §7. In the second case use for the special $z_2$ opposite values as there; all new readings of the correction already sum away by reciprocity.

If both corrected terms vanish use the negative derivative test $\eta$ of the last part of HD §11. We give the modifications necessitated by the earlier local failure. Use positive primary survivors $s,\mu$ and negative survivor $\eta$, whose old data are zero. Apply §2 to obtain a third-layer lift of $x$ preserving the second digit at the original places; the prescription on all negative tests still uses only the private middle readings. For later lifts of $x$ the ambiguity in the second digit beyond torsion is now a multiple of $\eta$, so still zero at the original places. Keep the three members to step $e$ as follows. At odd indices below $h$ use private middle variations on $\mu,\eta$, with automatic zero on $s,\eta$; at three the prescribed lift of $x$ suffices. At $h$ the mixed entry of $s$ against $\eta$ is zero since $\eta$ has zero original data and the module commutes through $h+1$. The same prescription on $\mu,\eta$ works, or at $h=3$ use the lift of $x$. At the even indices below $e$ the cross terms are zero by splitting. At $e$ apply (11) with the corrected discrepancies. Thus all survive through $e$.

For the next calculation project a global lift $X_e$ of $x$ and add $\lambda^{e-1}(R+R')$. This is globally Selmer through $e$: (10) gives precisely the needed correction, because at the original places the comparison is fixed up to $\lambda^2$ and the remaining projected length is $e-2=h-1$. The top $w$ addition does not enter the middle obstruction at the next digit because $fw=cw$. Hence the middle obstruction against $\eta$ and the derivative calculation are exactly those of HD §11, scaled by $1/(2p)$. The primitive can be fixed initially by using the same local projected lift and the corrected discrepancies at the original places; on inert axial and all remaining fresh places use actual torsion as there. The fresh derivative computation is unchanged, since on those local groups $D=0$ and the inserted last digits vanish. Thus $d_{e+1}(s,\eta)\ne0$. The stated private variation on $\mu,\eta$ retaining the earlier lower tests finishes as in HD.

## 9. First module failure at the odd index $m=e+1$

Assume now module splitting through $m=e+1$, with no hypothesis on the order-$m$ block. This includes both $h=e$ and $h=e-1$. The arguments that finish at or before $e$ are unchanged: they used local splitting at fresh sites only through $e$, and the geometric comparison at $e$ needs no further order. Thus assume (2) and (3), but do not yet prepare the extra survivors in (4). Use §2 at the original places throughout this case.

Define the two discrepancies for the marker in order $m$ by taking local lifts of $P U_e$ and $(1-P)U_e$ respectively, then recording their off-diagonal last digits exactly as in OD §2. Their definitions now use these particular lower classes rather than arbitrary lifts. Denote them $\delta^m_w(s)$, $\delta^m_W(\mu)$. Equivalently their two signed components correct $P U_m$ towards the local Kummer condition, once $P U_e$ is locally Kummer. There is no choice of an earlier global lift in this test. At fresh places the usual torsion formulas are unchanged, and the off-diagonal contribution there depends only on the residual data. Write $D^m=\lambda^{-m}\operatorname{pr}_W Rw\bmod\lambda$.

If $D^m_E$ is nonzero on the line field, take the negative pure middle derivative tester $\eta$ of HD §4 at index $m$. If $D^m_E=C a$, use the test of OD §2 with $\delta^m_w(s)$ instead of its discrepancy there. When either test succeeds use the primary radicals $s,\mu$ and $\eta$. For $h=2$ first eliminate the nonsingular scalar block modulo $s$ as in §4 but without its prescribed $z$ row. Its Schur correction still vanishes on $\mu$ and the $Y'_j$, so the smaller asserted radicals are possible. Impose the third-layer lift of $x$ through the specified second digit on **all** tests as in §2. At indices below $m$ arrange all three survive, using the private control of $\mu,\eta$ at odd steps after three. At three the lift of $x$ suffices once the mixed entry on $s,\eta$ vanishes. If three is $m$, this is instead the final choice, making the two nonzero entries opposite. When $h=e-1$ the possibly preceding odd mixed entry at $h$ vanishes also for the original-place tester, because the nonzero pure middle case of OD §10 was already removed. The even marker entry at $e$ vanishes by §4 or (11).

Here and at $m$ the only extra check in this calculation concerns the possible ambiguity of our prescribed second digit by a multiple of $\eta$. We give details for $\eta$ with nonzero original data. At each original place the discrepancy between a higher local Kummer lift and the assigned geometric one, after deck scaling and global torsion adjustment, is $\lambda Y$ with $Y$ locally Kummer and residual a multiple of the pure middle $\eta$. If $h=e$ the projection $P Y$ is locally Kummer through $e-1$. In length $e$ its only possible obstruction is in the $w$ part, since its residual $w$ coordinate is zero. In particular this obstruction pairs trivially with $\eta$. If $h=e-1$ then $P Y$ is locally Kummer even through $h$, since $\delta_W(\eta)=0$ by the pure middle assumption. This verifies the needed independence in (11) also in this case. At length $e=h+1$, the obstruction of $P Y$ towards $W$ pairs trivially against $\eta$ as well. To see this, $P Y$ through $h$ is a Kummer with zero residual. Divide by $\lambda$ in its $w$ summand to get a pure local Kummer through $h-1$. The additional $W$ entry needed to lift one further is of the form $\delta_w(z)$ for a scalar residual argument $z$, hence annihilates $\eta$. Any remaining discrepancy on the $w$ side pairs to zero as well. This argument may be performed on cocycles over $K$ by the Kummer preimage property. It follows that $P X_e$ is locally Kummer for the chosen global lift of $x$ and the mixed entry against $\eta$ at $m$ is exactly the sum given by $\delta^m_w(s)$, up to a common unit. This also proves the derivative test with $\eta$ zero at original places, where there was no ambiguity after the torsion adjustment. Thus in either detecting case (the derivative or the old pure middle test) the argument finishes at $m$.

We are left with $D^m_E=C a$ and no detecting negative test. Use OD §§3,6–8 at index $m$, with the two discrepancies just defined. No condition that $C$ be nonscalar or that the other block be nonzero is needed. Obtain the correction $R_*=Ba+b l$ as in (5) of OD and $\gamma w$ by duality. For the rotation moments the torsion test in OD (6) is pure through $m-1$ by module splitting through $m$, so its only off-diagonal term is still a constant global final digit. The lower $w$ class used there is now the particular projected Kummer $P U_e$. Its pairing with that torsion calculation is exactly the same because it reduces to $s$. Thus all moments and continuations remain valid. At the original places the corrected expression OD (14) is required initially only for the geometric lift $U_m$, where it holds by construction.

Prepare the positive and negative radicals of §§3–5 leading to (4). When $h=e-1$ the prospective mixed rows against $Y'_j$ are computed by (8), as before. We explain why the additional comparison at $m+1$ can be imposed together with all the earlier controls.

* Use §2 with its **relative** diagonal hidden space instead of the ordinary one for OD §7. Formula (18) there is imposed before the scalar changes modulo $d$. For nonsymmetric $C$ the two positive rotation readings kill all relative mobile members by their private readings and have zero scalar signs, so the indicated variation preserves the full relative obstruction. For symmetric $C$ take a scalar variation annihilating the $v$ characters of the relative hidden space if the $v$ character of $Z$ is outside that span. Any change to the relative mobile entries can be restored by positive private readings as in §2 without changing OD (18). Negative mobile entries are restored by private pairs on which $x$ vanishes on both arguments. These changes can also keep (8) by §5. In particular the scalar identities continue through the upper/lower preparations of OD §3. The correction towards $w$ need only be chosen after those preparations. No reading on it is required for restoring negative mobile entries since both readings there kill $x$.
* If the $v$ character belongs to the relative span, subtract a **relative** hidden member of that span and the usual genuine torsion as in OD (19). Its localizations at the original places need not be ordinary Kummer. The resulting $Z$ is used in the geometric formulas OD (19)–(20), where these original-place Kummer conditions are unnecessary. The replacement still gives a local correction off those places. The marked row required to persist is the relative row of §2.
* At $e+2$ the full negative primary radical is zero. The chosen global lift through $m$ therefore has the original second digits by §2. In comparing OD (15) to its geometric expression at an original place the difference of lifts is $\lambda^2 T$ as in §3. The term involving the global $Z$ vanishes in the change, since $Z$ is inserted in order $m-1$ and $m-1+2=m+1$. The two terms from the projected square vanish exactly as in §3 by (3) and splitting through $e-2$. Thus even the subtraction of the relative hidden member causes no problem at these places. At other places OD (14) holds as usual through $m$, and the quadratic change needs only splitting through $m-1$ there.
* Consequently (5) holds by OD §§6–8 with the indicated relative choices; the final two variations on (4) remain those of §3. All required constant residue characters for this case are again included before the initial corrections. We have used no higher derivative calculation from OD since the extra positive mixed vector supplies the needed partner.

These arguments cover every finite first failure of the two splittings with locally split **residual** Kummer conditions. For precision on the lift convention, at any finite stage work with a sign-compatible orthogonal lifted line. If the order-$r$ obstruction to commuting can be removed by adjusting this line in order $r-1$, make that adjustment **before** declaring the module failure. Such a change preserves all local splittings through $r-1$. If it kills the block but introduces a first local failure at $r$ one uses the local argument instead. For the classifications above the possible adjustments in that digit are exactly the middle correction in HD §11 at even $r$ and the $l$ correction in OD §1 at odd $r$. Thus at a first old local failure of index $h$, either the irreducible obstruction occurs already at $h$ and HD or OD applies, it occurs at one of the next indices described here, or the initial hypothesis of §1 is met.

This leaves, in the nonzero scalar setting, the residual local nonsplitting case **when both projections of the marker are locally Kummer**, and the case of splitting at every finite precision. No assertion about either of them is made in §§1–9.

## 10. Residual nonsplitting and the primary matrix

We now treat $h=1$, namely a nonsplit residual local Kummer at an originally protected place. Keep the basic nonzero scalar setting. The module always splits through length two. If $s$ is not locally Kummer we already have HD §12. Assume $s$ and thus $\mu=x-s$ are locally Kummer at every original place. At good sites added by scalar ramification this is automatic. At an original place write $\mathcal L$ for the positive residual local Kummer. The two signs identify, so it is Lagrangian. The symplectic reduction
$$
       \operatorname{pr}_w\mathcal L/(\mathcal L\cap V_w),
       \qquad V_w=H^1(w)
$$
is nonzero by nonsplitting. Use enough independent disjoint quadratic extensions, split at all the original places, to make at least ten copies of such a place with identical local assignments. We can again take the second-digit prescription of §2. Indeed its primary argument used no ordinary residual splitting, only the relative obstruction, the terminal controls and the first digit.

Let $F$ be the positive pure plane space in the gauge complement, and $Z_w$ its pure $w$ subspace. Write $r_w,r_l$ for the scalar characters on the two plane coordinates modulo $d$. On $F$ the kernel of $r_l$ is exactly $Z_w$: a pure plane class has zero $l$ residue at the inert axes, whereas $d$ is nonzero on some. The map $r_w$ on $Z_w$ has kernel $\langle s\rangle$. Put $A=Z_w/\langle s\rangle$ and $a_0=\dim A$. The dimension $b_0$ of $F/Z_w$ is bounded independently of the later number $n$ of inert axial inverse pairs, by **fano-derivative.md** §6 with the finitely many original conditions relaxed. Use the $Y'_j$ there.

Use the arbitrary positive local realization of HD §§9,12 for ten mobile members $Y^0_i$, giving each a local value with $w$ projection outside $\mathcal L\cap V_w$ at its own copy and zero on all other original places. Their characters $r_w(Y^0_i)$ are independent modulo $r_w(Z_w)$ by these restrictions. They retain private middle readings. Use the ordinary negative cuts, special corrections needed below and sufficient growth. During positive realization extend both scalar coordinates as in HD §12. If the required auxiliary scalar corrections of §12 below are in force, continue them through these stages by that section. The original local restrictions remain fixed.

Let $B_2$ denote the primary alternating form. The relative prescription of §2 sets the marked row zero, including on the relative tests. On the ordinary plane rows and their pairings with positive mobile classes we retain additions of a fixed unit times
$$
               \omega(r_w(-),r_w(-))-\omega(r_l(-),r_l(-))      \tag{12}
$$
with arbitrary alternating $\omega$ modulo $d$. The row of $s$ is unchanged by these additions. Suppose we have either a positive test $Y_s$ with $B_2(s,Y_s)\ne0$, or vanishing of $B_2(s,-)$ on all the ordinary positives. In the latter case we will also use an extra mixed survivor if needed. These alternatives will be decided using §11 **before** the parity and final growth choices. In particular we can make the positive and negative dimensions have opposite parity, and then both required parities, as in **fano-derivative.md** §6. This argument only uses the new inert identity Euler contribution and ordinary growth in both grades, not the Euler difference of two separate Selmers.

Choose $\omega$ uniformly. The probability that some member of $F\setminus Z_w$ annihilates
$$
                         T=Z_w+\langle Y'_j\rangle
$$
is $o(1)$ as $n$ grows. In fact for each such vector the entries against $Y'_j$ receive at least $n-1$ independent variations. If $r_w$ is a multiple of $r_l$, there are at most $3^{b_0+2}$ such vectors. Otherwise its entries against $Z_w$ receive at least $a_0-1$ independent variations and the two lists overlap in at most one dimension by the exterior product argument of HD §10. There are at most $3^{a_0+b_0+1}$ vectors. This proves the estimate even in the presence of arbitrary predetermined mixed terms in the primary.

For a member of $Z_w$ not in $\langle s\rangle$, the list of variations against $Z_w,Y^0_1,\dots,Y^0_{10}$ has dimension $a_0+9$, by their independence modulo $r_w(Z_w)$. Thus the probability any such member annihilates this list is at most $3^{-8}$. These estimates suffice for the first alternative, as $Y_s$ detects $s$ itself. No plane row then lies in the radical and the ordinary private completion with positive dimension odd and negative even leaves precisely $x$ in the positive radical, as in HD §12.

Suppose henceforth $B_2(s,-)=0$. In addition to the preceding rank requirements take the alternating form on $A$ to have maximum rank, a simultaneous choice since this last event has probability at least $\prod_{j\ge1}(1-3^{1-2j})>1/2$. For odd $a_0$ one can impose nonsingularity on a fixed codimension-one subspace. Now $F/\langle s\rangle$ pairs injectively against the whole positive space. We can therefore complete with positive radical precisely $\langle s,\mu\rangle$ and negative radical a single designated mobile member, using even positive and odd negative dimensions, if desired.

Alternatively there exists a mobile class $Y_*$ annihilating $F$ with $r_w(Y_*)\ne0$. First take a nonzero combination of the ten $Y^0_i$ that can be adjusted by $Z_w$ to annihilate $Z_w$. This costs at most one equation on the ten coefficients by the rank on $A$. Then add an element of $T$ annihilating $Z_w$ to correct all other entries on $F$. Indeed the annihilator inside $F$ of $\ker(T\to Z_w^\vee)$ consists exactly of $Z_w$, by the first rank requirement. This addition cannot remove the independence of the $w$ character, since $Y'_j$ have zero $w$ coordinate. Nor can it remove the private middle readings modulo the diagonal hidden members. The private completion can keep $Y_*$ radical: any missing hidden rows modulo $F+\langle x\rangle$ are paired against other mobile members, leaving the prescribed row and the $Y_*$ column zero, and the last mobile block is set by ordinary private pairs. The rank on $F/\langle s\rangle$ is unchanged since the member to omit already annihilates $F$. Use odd positive and even negative dimensions to get
$$
                 \langle s,\mu,Y_*\rangle,\qquad 0               \tag{13}
$$
as primary radicals. The two independent final controls of §3 apply to $s,\mu$ against $Y_*$ even though its $w$ and $W$ components need not themselves be ordinary Selmer classes. Indeed they use only $r_w(Y_*)\ne0$ and the private middle readings. At the private reading one kills the scalar readings of $s,\mu$; both evaluations of $s$ then vanish in the rotation/private change by sign. The other change uses the scalar characters $d,r_w(Y_*)$.

## 11. Deciding between the two primary alternatives

At every original place take
$$
              \Delta_v=P U_2-\text{a Kummer lift of }s
                                      \pmod{\mathcal L^-}        \tag{14}
$$
as a last-digit discrepancy. Unlike (10), we work here in the **whole** quotient by the negative Kummer condition. At fresh places use the analogous fixed-line calculation. Because the second-digit prescription gives an actual global cocycle $P X_2$, we have on every ordinary positive member $Y$
$$
                    B_2(s,Y)=c_2\sum_v\Omega_v(\Delta_v,Y)       \tag{15}
$$
for a fixed unit $c_2$. This is the ordinary primary obstruction against the local trivializations of the globally lifted $s$, using zero global defect.

As in HD §11 adjust the order-one lift of the line to remove the inner part of the order-two discrepancy if possible. This changes neither the residual splitting test nor the sign-adapted coordinates used for the primary calculation. A non-inner middle discrepancy is already covered by **fano-derivative.md** §§3–6, which use no residual local splitting. We may thus assume the middle block vanishes. If $D_l$ at order two is independent of rotations, use the detecting triple and character $\kappa l$ of HD §8, with the initial protecting list there. It gives a nonzero value in (15) by the local torsion calculation at the triple. Indeed all other places where the test is nonzero after split growth have $D=0$ or are unused unramified sites. The test is zero at the original places. Thus the first alternative of §10 applies.

It remains to consider $D_l=q^ta$, including $q=0$. Use the normalized global correction $R+R'$ of §8. At fresh sites $P U_2+\lambda(R+R')$ is locally Kummer by torsion division. This can also be seen by computing both off-diagonal entries of $[R_g,P]u$ in degree two at the nonzero axial places, as the other new places see zero. Hence use $\Delta+R+R'$ in (15) by reciprocity. If this is nonzero modulo the local Kummers anywhere at an original place, choose a detecting positive tuple at that single place by duality and realize it by HD §§9,12. Its value is unchanged throughout all growth and primary operations by (15). This gives the first alternative of §10.

Otherwise $P X_2+\lambda(R+R')$ is locally Kummer everywhere, and $s$ is in the primary radical. If $q\ne0$ use the negative pure middle derivative test of HD §11 as sole negative survivor, with positive survivors $s,\mu$. The top correction towards $w$ has no effect on the middle obstruction and the one towards $W$ is precisely $R$. Thus the calculation of that note gives a nonzero $d_3(s,\eta)$ with the same normalization as §8. Use the third-layer prescription of §2 on $x$ to make $d_3(x,\eta)=0$ while preserving the second digit and primary forms. This finishes the case $q\ne0$.

## 12. The residual case with vanishing second discrepancy on the marker

We can now suppose the module splits through length three and $P U_2$ is locally Kummer at all original places. The case of a module splitting through length four would follow immediately from (13), (5)–(6) with $e=2$, and the last controls in §10. We detail how to allow an arbitrary order-three discrepancy as well.

Define
$$
                      \Theta_v=V_3-P U_3
                                  \pmod{\mathcal L^+},           \tag{16}
$$
where $V_3$ is a local Kummer lift of $P U_2$ and the whole quotient by the positive Kummer condition is in the last digit. This is the sign for **adding** the correction. Off the original places the lower local conditions split through length two, so the discrepancy is independent of the chosen lifts and is given at fresh ramified places by the two order-three off-diagonal torsion entries. The mixed entry of $s$ against a negative test, when they survive, is the sum of its pairings with (16) up to a fixed unit: use $P X_2$ as the global lower cocycle with zero obstruction outside its own summand before making the last correction. More precisely any global cochain lifting $X_2$ contributes its projected defect entirely in $w$, hence zero against a pure middle test. At the original places $X_2$ agrees with the specified second digits, so for a pure middle test the stated formula follows. Only pure middle negative tests will be used here.

Let $D^3$ denote the block at order three. If $D_E^3$ is nonzero on the line field, HD §4 again gives the negative derivative test. Its old local data are zero; at the new places (16) on the middle is exactly the torsion calculation there. If $D_E^3=C a$, set $B_0=-CN/(2p)$ as in OD. If a negative pure middle tuple satisfying the three diagonal moments detects $\Theta-B_0a$ at the original places, use OD §2. That realization does not require local splitting at those places: the tuple is locally Kummer in the full space and all continuation calculations are either in the middle system or at fresh places. At the detecting inert and split places outside the tuple, (16) has middle term $B_0 a$ modulo local Kummers. In either detecting case use the first completion with $s$ radical in §10 and the third-layer prescription as in §11.

Otherwise the same annihilator calculation as OD §3 now gives
$$
             B a+b_v l+\gamma_v w\equiv\Theta_v
                                  \pmod{\mathcal L^+},
                  \qquad B=B_0+D_0,\quad D_0\ \text{diagonal}.    \tag{17}
$$
Indeed the annihilator of the negative pure middle Kummer subspace is the sum of the actual positive condition and the unrestricted plane. This is true even without a direct-sum decomposition of that condition. The three moment equations give the diagonal change.

The scalars can be globalized. Pair (16) with the negative torsion test $f r$, $r\in E$, lifting it as an actual torsion Kummer through length three. The local pairing of the two Kummer lifts is zero. The projection of the torsion lift to the $w$ line is concentrated in the last digit, a constant global character by the module splitting through length three. Thus its total pairing with $U_3$ is zero by reciprocity. This proves the total zero against $\Theta$, and the $w$ addition in (17) does not enter the residual test. Hence the $b_v$ satisfy precisely the rotation moments of OD §3. Realize $b$ using inert identity pairs as there, prescribing the already used axial values of (5) there and zero at the gauge. The $w$ scalar $\gamma$ has arbitrary permissible valuation on a newly inserted inert support: the local graph there has no middle entry from $w$, and its unramified scalar character space is zero. Thus complete $\gamma$ using further inert identity or axial inverse pairs, with zero at the gauge. Extend $b$ on the axial pairs by the matching multiples of their pair characters, retaining the earlier local data. These new pairs have full ray span for the $\gamma$ condition.

At split growth sites continue both scalar corrections as in OD (7). Indeed on the line field the order-three block sends $w$ towards $\rho l$, with adjoint block sending $l$ towards $-\rho w$. Thus $[R_g,P]u$ in this degree is $\rho_g u$, and both the $w,l$ coefficients need the same inhomogeneous correction $\rho(F_i)d(\tau_i)/(2p)$. Equivalently continue $b$ by OD (7) and $\gamma-b$ by the ordinary scalar system. The unrestricted upper/lower matrix calculation has zero effective output in both of these systems. This permits the stated continuations also through the growth for the extra ordinary mobile members of §10. Inert tests added subsequently require only the matching axial increments on $b$ and no new condition on $\gamma$ beyond its continued local character.

With $Z=B a+b l+\gamma w$, equation OD (14) holds at the original places for the specified $U_3$ by (17). The sign of $\gamma$ here is already incorporated in (16). There is a global primitive of $\beta(x\cup Z)$ by the same argument as OD §6: the symmetric coefficient pairing at length three vanishes on the cup of $U_3$ with its projection by idempotence and alternation, and $P U_3+\lambda^2 Z$ and $U_3$ are both local Kummers. This proves local vanishing at every place. Now apply OD §§6–8 with the relative modifications in §9 above. Precisely as there, the global $Z$ can be used for the terminal variation, or a relative hidden member can be subtracted in the symmetric alternative. The comparison at the original places needs only that $P U_2$ be locally Kummer because the agreeing lifts differ by $\lambda^2$ and the product of two such differences is zero in length four. The relative subtraction thus causes no problem.

Use (13), the third-layer prescription on all negative tests, and the two controls of §10 at the fourth layer. They preserve the comparison just proved. Thus (5) with $e=2$ holds, and opposite nonzero entries against $Y_*$ leave only $x$ in the radical. This completes the residual nonsplitting case. In this conditional argument the outstanding alternative is now a compatible integral splitting of the module and all initially specified local Kummer conditions; a compatible choice follows by finite branching if the stepwise choices never stop. As throughout, one needs the other hypotheses in HD, including the primary arithmetic and higher jet variations.
