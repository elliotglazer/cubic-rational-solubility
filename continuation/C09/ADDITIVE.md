# All rational valuations in the additive Hesse family

The [60-page supplement](additive.tex) extends the [valuation-two paper](wild.tex). See [source digests and normalization](../review/wild-builds.md). The [four-page field variant](degrees.tex) further reduces the proposed finiteness hypothesis. See the [field audit](../C16/degree-audit.md). The two integrated papers take precedence over the preliminary notes. Prefix V refers to the valuation-two paper. The project reference is revision 8983a79.

## New parity and local calculations

[The ordinary-prime proof](../C24/ordinary.tex), [its review](../C25/ordinary-audit.md) and [the all-odd-prime extension](../C24/allodd.tex) reduce the remaining finiteness input to a choice of one odd prime per curve and field. [The proposed extension at two](../C25/two-parity.md) is under review. [Local rigidity](local-rigidity.tex), [isogeny neighbors](neighbors.tex) and [the independent valuation-two obstruction](../C16/neighbor-obstruction.md) concern particular marked constructions. To reproduce [the neighbor test](neighbors_checks.txt) first run `tectonic --keep-logs neighbors.tex` in a fresh copy, then `python3 -B neighbors_checks.py`.

## Consolidated criterion and a limitation at $a=9/10$

The [17-page proof](../C24/bounded.tex) combines the successive degree reductions below. The [replay](../C24/bounded_check.txt) checks the finite calculations and identifies the seven earlier manuscripts. The two elliptic curves still need ordinary rank parity after base change to the specified fields.

[Counting the exceptional fields](../C24/exceptions.tex) weakens the parity requirement. On the stated inputs, a surface without a point forces the sum of the two failure counts up to discriminant $Z$ to be $\gg Z^{1/3}/\log^2 Z$ in class I and $\gg Z^{1/9}/\log^2 Z$ in each of classes II and III, for all sufficiently large $Z$. The requisite upper bounds are open.

A separate [nine-page proof](actual-mark.tex) and its [worked example](actual_checks.txt) rule out the actual line mark for every good specialization of the degree-seven tangent family over $\mathbf Q$ when $a=9/10$. This failure persists under the stated extensions. It concerns the chosen family. The surface itself has a rational point. Compare [the other local hypotheses](../C16/tangent-910.md), [the zero-entry test](../C16/tangent-deep.md) and [mixed covers](../C15/mixed-covers.md).

For each non-elementary rational parameter of valuation two, the [two slope conditions](actual-general.md) hold on infinitely many degree-seven specializations giving the three nontorsion points. The same proof excludes the actual mark there. See also [one slope at $a=-45/14$](../C15/one-slope.md). The [rotated families](rotation.tex) give further tests, with [their own restrictions](../C16/rotated-obstruction.md). For the [rotation check](rotation_checks.txt), copy the four files `rotation.tex`, `rotation.md`, `rotation_checks.py`, `rotation_checks.txt` to an empty directory, build with `tectonic --keep-logs rotation.tex`, then run `python3 -B rotation_checks.py`.

## Reduction to 3,750 or 5,625 and the mixed test

Follow [U](../C24/uniform.tex), [F5](../C24/five.tex), [F4](../C24/four.tex) and [the affine group over five elements](../C24/small.tex), in that order. This gives $N=625$ and reduces the sufficient degrees to $6N$ totally imaginary or $9N$ with three or nine real places. The second degree also permits $3N$ or $9N$ real places. The ordinary rank parity input on the same two rational elliptic curves after base change remains necessary for this argument. See the [degree-nine places and orbit counts](../C24/four_check.txt) and [seventeen final schedules](../C24/small_check.txt).

The [mixed test](mixed-obstruction.tex) now includes a quadratic divisor for $a=1/3$ and [exact norm checks](mixed_checks.txt). It still fails at $v_3(a)=2$. For this row the [additional necessary rank conditions and generic obstruction](../C16/tangent-rank.md) concern the actual mark. They leave isolated arithmetic specializations open. See also the [restriction on transformations from the plane section](../C15/mixed-section.md).

## A smaller degree and limits of the tangent construction

Use [the five-dimensional calculation](../C24/five.tex) after [the uniform degree argument](../C24/uniform.tex). It replaces $7^7$ by $7^5$ throughout the sufficient parity premise. The [17 schedules](../C24/five_check.txt) and local unit checks have been rerun. The [norm criterion](../C16/additive-index.md) gives an unconditional decision for **local** solubility of the displayed rational equation. It also gives an index obstruction over the generic field to a proposed construction by norms.

The [reciprocity obstruction](../C15/tangent-obstruction.tex) tests pure coordinates. At $a=24$ there is instead a successful [mixed divisor](mixed-obstruction.tex). At $v_3(a)=2$ the specific mixed incidence problem has index three, including for the soluble surface with $a=9/10$. See [the proof with degree-three section](mixed-obstruction.md) and [finite checks](mixed_checks.txt). At $3\mid v_3(a)$ with $v_3(a)\ge6$ and $D=2a(a^2+27)$ a noncube in $\mathbf Q_3$, an independent [local obstruction](../C16/tangent-local.md) extends to the [actual first line mark](../C16/tangent-mark.md) on these tangent scalars. These results limit this proposed replacement for the parity premise. They do not exclude rational points on the surfaces.

## Uniform degree and a separate geometric test

The [uniform degree argument](../C24/uniform.tex) refines the two-curve parity hypothesis below. It proposes two alternatives at a single degree independent of the surface. With $N=7^7$, use totally imaginary fields of degree $6N$, or fields of degree $9N$ with three or nine real places. See the theorem for a further signature option, disjointness and restrictions on the normal closures. The [earlier solvable-field version](../C24/solvable.tex) is also available. Ordinary rank parity is still required.

A separate [tangent construction](tangent.md) with [an independent sign and precision check](../C16/tangent-audit.md) would avoid parity given two final elliptic conditions at the same specialization. The [paper](tangent.tex) allows a class from the genus-two Jacobian. The more restrictive elliptic-only version fails for some soluble surfaces by [this obstruction](../C15/tangent-obstruction.md), with [finite checks](../C15/tangent_obstruction_check.txt). Existence with the extra class in general remains open.

## Strongest parity refinement

The [two-curve note](inverse.tex) sharpens the [rational-curve criterion](rational.tex). For each surface in the family it suffices to assume ordinary Mordell–Weil rank parity after base change of **two elliptic curves over $\mathbf Q$ with rational points of order three**. One curve has $j=0$. The other is $E_a$ from the genus-two quotient. Both are fixed before the final prime choices. The fields may be restricted in either of the following ways.

* Their degrees are divisible by three and by neither four nor nine.
* Their degrees are odd and divisible by nine but not by 27.

In either option only fields disjoint from the original line and sign field are used. The second option concerns the parity premise. The working field at valuation one still uses the quadratic step. The proof invokes ordinary rank parity, which remains an assumption. The identification of root numbers with the signs of the $3^\infty$-Selmer ranks is established by [Dokchitser and Dokchitser, Theorem 1.8](https://arxiv.org/pdf/0906.1815#page=4).

Read the refinements in the order [D](degrees.tex), [E](elliptic-input.tex), [R](rank-input.tex), [S](rational.tex), [two curves](inverse.tex). They retain the initial arguments in V and A, with explicit changes to the field and rank calculations. The last note imposes two simultaneous rank-zero auxiliary twists when needed. Its alternative degree reduction uses an identity of permutation characters. The [exact tests](inverse_checks.py) and [log](inverse_checks.txt) check both conditioning estimates, small matrices, all 36 elements of the degree-reduction group, the two reflection formulas and the compiled sources. The [local checks](../C24/shift_check.txt) cover the additional wild scalar choices.

For profile A11.3 with $r=1$, [the local enumeration](../C24/shift_check.txt) gives dimension **two** for the parameter $1/9$ over $\mathbf Q_3(\sqrt 3)$. Accordingly the second row in §3 of the two-curve note uses a single positive inert correction. The same replay checks the two other inverse parameters.

The [replay tool](verify-family.py) checks the seven repository sources and all 15 recorded tests. Use Python with assertions enabled. The optional build mode uses Tectonic with its local cache and an isolated output directory. See [the replay record](family-checks.txt). The two working-copy hashes reported by rank_checks.txt for V and A include one extra newline. The manifest here records the exact versions stored in this directory.

## Claim and outstanding hypothesis

Theorem 1.2 covers everywhere locally soluble smooth cubic surfaces over $\mathbf Q$ that are projectively equivalent over $\mathbf Q(\zeta_3)$ to equation (1) with any nonzero rational $a$. Its conclusion is rational solubility. Classification of other cubic surfaces and their reduction to this family lie outside its scope.

The outstanding hypothesis is three-primary finiteness for the Tate–Shafarevich group of the Fano Albanese $J_{t_0}$ over $k(\zeta_3)$. Hypothesis 1.1 quantifies over scalar classes and number fields $k/\mathbf Q$ of degree prime to three disjoint from the compositum of the line and sign fields. Only the one field and twist ultimately constructed need this input. The even degrees used away from valuation two are intentional. Restriction and corestriction cover both signs, and the isogenies transfer finiteness to the factors. The case $v_3(a)=2$ uses V1.1 and a field of degree prime to six. The elementary substitutions and contractions do not use finiteness.

The [field-degree refinement](degrees.tex) shows that an alternative sufficient input is three-primary finiteness for principally polarized abelian fourfolds over fields of degree prime to six. Away from valuation one the working field itself can have such a degree. At valuation one the proof works over a quadratic extension of a field of degree $7+6j$ and applies restriction of scalars to each factor separately. The [finite checks](degree_checks.py) and [results](degree_checks.txt) cover the new local rings and sample degree tables. The refinement leaves the two principal sources unchanged.

The [elliptic criterion](elliptic-input.tex) gives another sufficient assumption. It uses two elliptic curves over $\mathbf Q$ with rational three-torsion, after base change to fields whose degrees are divisible by three but by neither nine nor four. Only three kernels of corestriction on the three-primary Tate–Shafarevich groups enter. At valuation one the two curves can use a single cubic extension of the working field. The [checks](elliptic_checks.py) and [log](elliptic_checks.txt) cover the quotient formulas, branch points and trace identity on 606 finite-field models. Neither alternative establishes finiteness.

The [rank criterion](rank-input.tex) gives a parity premise. It suffices to assume ordinary rank parity for elliptic curves with a rational point of order three over number fields whose degrees are divisible by neither four nor nine. For the root-number interpretation see [Dokchitser and Dokchitser, Theorem 1.8](https://arxiv.org/pdf/0906.1815#page=4). This established result determines the parity of the $3^\infty$-Selmer ranks. The additional hypothesis concerns Mordell–Weil ranks.

In fact the Selmer ranks follow without any finiteness hypothesis in the terminal construction. With $M_2=k(\sqrt[3]{T/D})$ the second elliptic has Selmer rank one, and the Selmer rank of $E_a$ rises by one from $k$ to $M_2$. On the mixed and valuation-two profiles the first elliptic has Selmer rank two and the ordered norm provides an explicit point of infinite order. Thus parity rules out rank zero on each factor and rank one on that first elliptic. These conclusions use one final scalar and the same projections as the main sources. The [checks](rank_checks.py) and [results](rank_checks.txt) verify the norm identities, dimension constraints and compile logs.

The [review of the variants](../C16/degree-audit.md) covers both new reductions. See also the [analytic audit](../C25/c09-audit.md) of §5 and Appendix A. The source hashes printed by the rank test refer to the working copies. In this directory add one final blank line to each of the two integrated papers to reproduce the original working hashes. To repeat the mathematical part alone, import the script and call test_norm() and test_dimensions(). The final part of the script expects local TeX logs and PDFs of all five sources.

Appendix A proves the prime-product assertion of V10 via its trace specialization. The analytic input includes Kai's prime number theorem for number fields as cited there. The appendix makes no effective or uniform claim as earlier fields vary. V12 records the geometric and closed-point descent sources. Pre-existing elliptic points, a generic marking, and unproved prime distribution in the required plane are not additional hypotheses of this draft.

## How to read the proof

Read the conclusion in §17 for the order of the choices. The local symbols $d,\theta,L,\tau$ and the neighbors of $J$ are defined in §1. The two references use $\tau=\pm d$, with signs distinct from the two actions of the quadratic extension. After the elementary cases, the table lists the branch used for each $n=v_3(a)$.

| Condition | Where it is handled |
|---|---|
| $d=0$, $\theta=0$, or $L\in\langle d\rangle$ | §6 pure cubes or skew lines, contraction and descent |
| $n=0,3$ | §6 local reciprocity contradiction |
| $n=1$ with no opposite toric slope and no tame ramification of $\theta$ | §7.4 explicit point |
| $n=2$ | V1.1 and Appendix A |
| $n<0$, or $n\ge4$ with $d_3\ne0$, or $d_3=0$ with sign-inert tame ramification of $d$ | §§7, 9, 10 and 11.2, mixed choices |
| Remaining $d_3=0$ with a tame ramification of $d$ at which $\theta=0$ | §§8–10 and 11.3, zero projection and both scalar signs |
| Remaining $d_3=0$ with a nonzero cyclotomic digit at some tame ramification of $d$ | §§11.4, 12–14, negative reference and an additional odd class |
| Remaining $d_3=0$ with zero cyclotomic digit at all such places | §§11.5, 12–16, negative reference and a secondary comparison |

1. Choose the field, signature and local data from §§6–8 and 11. The graph dimensions count the same scalar on all factors. When all ramified places use the negative reference, make the adjustment of §13 before interpolation. Its local value is computed in §§12–14.
2. Use the cancellation of §2 and, for zero first projection, the refinement of §3. Apply §4 to reach the subspace in §11.6. Section 9 arranges the primary tests. In the last row of the table §15 uses one further change preserving the additive image. Only the recording set keeps the earlier readings of the changed class. Its new values are zero at the intervening graph sites.
3. Place all comparison data of §§9, 13 and 15 into the construction of §5 before selecting its primes. The commutator correction uses the lower exponent-three quotient over the positive cubic field. It preserves the old prescriptions. The actual elliptic point, scalar frames and projected entries are for a single terminal twist.
4. Section 10 constructs a global Selmer cocycle on the second neighbor using only the two detected coordinates. In the negative cases the one remaining finite class is handled by §13.6 or §16. The finite-group conclusions use Hypothesis 1.1. The final self-intersection gives degree 20 on the Fano surface and hence a closed point of degree prime to three on the cubic. V12 supplies the final descent.

## Verification and provenance

The [first review copy](review-272d1b.tex) preserves the earlier argument. The revision corrects the explanatory value $B'=(-\mu,0)$ in the negative local comparison, makes the positive-field descent of the tangent lines explicit, separates old and private Frobenius data, and treats the earlier graph sites in the last elliptic comparison. The primary surface comparison in §15 now uses only the primitive of $-\theta\cup\delta_t$ on the original line field.

The [review log](../review/wild-builds.md) links the numerical and finite tests. The checks cover the first and secondary comparisons, the twisted Weil cup, both wild slopes, the signed three-prime symbols, the local grades and the dimension counts. They test formal identities, finite ranges and selected samples. The proofs of global existence, local arithmetic, geometry and analytic estimates require mathematical review. Further notes include the [first-space and direct comparison check](../C23/additive-audit.md), [independent check of §§12–16](../C18/audit-additive.md), [negative comparison check](../C22/supplement-review.md), [ordered transport and analytic check](../C25/c09-audit.md) and [prime assertion check](../C23/norm-audit.md).

The integrated source compiles without sibling inputs. For example, from this directory run

    tectonic --untrusted --keep-logs additive.tex

A [separate shortcut at valuation two](valuation-two-bridge.md) shows how §§4, 5 and 10 also supply the movement and terminal argument starting from the V8–V9 inputs. This is an additional route, independent of the original V11 comparison. The reviewed sources retain V1.1 as the cited result there.

The exploratory [positive-profile calculations](secondary.tex) and [two-norm observation](twonorm-obstruction.md) are separate research notes. The proof uses the three-prime movement and the negative secondary test in §§4 and 15.
