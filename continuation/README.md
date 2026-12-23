# Cubic rational solubility — continuing investigation

22 December 2026 · Working notes for review

Start with [the problem](../README.md), [open cases](../OPEN.md) and [source index](../INDEX.md). The label `8983a79` in these notes identifies the December 22 research snapshot. Its mathematical sources are in [paper](../paper) and [notes](../notes). The [manifest](../SHA256SUMS) verifies file integrity only.

The target is an algorithm for the existence of a rational zero of **one arbitrary polynomial of total degree at most three over the rationals**, in any finite number of variables. The general problem remains open here. The papers and these notes are provisional. In particular a packet construction must put all its conclusions on the same twist. Local solvability, finite descent data or failure to find a point cannot by themselves give the decision.

## Cubic surface cases

**23 December 2026.** The [full case ledger](C30/result.md) records the hypotheses for each argument. Green means we have a draft covering the stated case. The arithmetic arguments still need independent verification.

The [decomposition](../paper/partition.tex) splits the associated abelian fivefold into two factors. The first number gives the dimension of the factor containing the distinguished one-dimensional tangent eigenspace. This is why $3+2$ and $2+3$ are different cases. Read geometrically cyclic surfaces in the last row.

| Case | Status |
| --- | --- |
| **5** — irreducible | 🟢 Conditional proof drafted |
| **4+1** | 🟢 Conditional proof drafted |
| **3+2** — distinct, separately preserved elliptic factors | 🟢 Conditional proof drafted |
| **3+2** — exchanged or repeated factors | 🔴 Partially resolved |
| **2+3** | 🟡 Many subcases resolved conditionally |
| **1+4** — noncyclic | 🟢 Geometric argument drafted |
| **Geometrically cyclic surfaces** | 🔴 Partially resolved |

Three obstacles remain.

1. **Repeated and exchanged factors.** The required classes must come from rational points on the same twist. The [rank-one example](../notes/alderliefste-mixed-example.md) shows why the first pairing tests in §102 can miss this obstruction.
2. **Exceptional low-degree configurations.** The [level-nine cases](C30/result.md#4-minority-surface) and some local conditions at 3 still need arithmetic arguments.
3. **Cyclic surfaces.** The available constructions leave some [dependent-character cases](C30/result.md#5-geometrically-cyclic) open.

A [separate conditional argument](#conditional-coverage-for-surfaces-with-symmetry) covers smooth geometrically noncyclic cubic surfaces over $\mathbf Q$ with a nontrivial geometric automorphism. It assumes finiteness of the 3-primary Tate–Shafarevich groups of elliptic curves over $\mathbf Q$ and a restricted form of Schinzel’s hypothesis on simultaneous prime values.

## 22 December 2026 · The two-dimensional radical in §102

**The first pairing tests can pass while both requested additive classes fail.** The [rank-one example](../notes/alderliefste-mixed-example.md) realizes the ambiguity in the earlier [C14](C14/scalar-audit.md) and [C15](C15/scalar-audit.md) audits. At $D=1783\cdot31^2$ both first Selmer groups have dimension two and both forms vanish. Torsion and one rational point exhaust the multiplicative side. A certified rank of one leaves zero rational additive dimensions. This verifies a failure in the scalar inference at [lines 1053–1059](../paper/aone.tex#L1053-L1059). The example makes no claim about insolubility of a cubic surface.

[The comparison with Alderliefste](../notes/alderliefste-first-pairings.md) gives two further pairs of twists and a conditional way to force one prescribed line. [The ordered-case investigation](../notes/alderliefste-ordered-a.md) gives conditional reductions for the alternative with a single residual direction. They still require compatible first spaces and local lifts on one twist. For the original mixed configuration one additional nonzero additive Kummer class would suffice under the stated finiteness assumptions. We do not have a general way to supply it.

Run the [mixed rank certificate](../notes/alderliefste-mixed-check.py), [comparison examples](../notes/alderliefste-rank-check.py) and [18 local checks](../notes/alderliefste-local-check.py) from the repository root. The [six-file manifest](review/alderliefste.sha256) supplements the original snapshot manifest.

```sh
python -I -B notes/alderliefste-mixed-check.py
python -I -B notes/alderliefste-rank-check.py
python -I -B notes/alderliefste-local-check.py
sha256sum -c continuation/review/alderliefste.sha256
```

## Restart notes, 22 December 2026, 16:35 UTC

These last leads were interrupted before verification. Treat them as questions. No general decision procedure is claimed.

* C21 proposed a smaller degree bound. First put the adjusted point over degree eight by tangent interpolation with one additional simple pole at each endpoint. Move the chosen parameter to infinity and vary the translate in \(z=\lambda+D/X^3\). The ten labels \(x_c^3=c-\lambda\) suggest a complete intersection with an all-ones point at infinity. A pencil through that point would have degree \(3^{10}-1=59048\), hence a candidate bound of 472384. Check the pencil, the field of definition and independence under the commutator before using this.
* C15 proposed testing the degree-seven pencil at \(a=-45/14\) with pairs \((A_0,\infty),(A_1,-1),(A_2,1)\) and opposite exponent vectors \((-5,1,1),(5,-1,-1)\). Check whether local separation at 3 and nonsplit sign exclude the mark for every irreducible specialization.
* C27 and C07 still have two ordinary classes to handle over the quadratic local base obtained by adjoining a square root of 3 in the reversed case with \(d=-2\). Vanishing of a first pairing alone does not give lifts in the presence of possible order-nine classes. See also [the local restriction](C09/third-local.md) and [the iteration argument](C12/iteration.md). The latter needs a prescribed seed lift and a second review.

## Addendum to the 16:31 UTC checkpoint

[The deck-invariant case](C08/signed-six-deck.md) now has a proposed exclusion independent of the height bound, including a [standalone computation](C08/signed6deck.py) and [calculation output](C08/signed6deck.txt). The noninvariant case remains. Further work in progress includes [exceptional tests](C17/exceptions.tex), [higher lifts](C12/iteration.md), [Gale norms](C22/gale-norms.md), [a local comparison](C16/far-universal.md) and [the translated family](C30/moving-zeta.md). These are research drafts. The latest additions have not all had a second read or independent build.

## Review checkpoint, 22 December, 16:31 UTC

The general decision problem is open. The following are provisional research results. Later headings record earlier versions.

* [Moving elliptic family](C21/moving.tex) gives degree 1,416,668, or two in the [three local cases](C21/local.tex). [Projective label counting](C30/moving-diagonal.md) proposes 1,397,380. The general argument still uses simultaneous prime values and elliptic three-primary finiteness. For norm–trace surfaces see [the three profiles](C17/primeprofiles.tex), [a tame prime](C17/tameprime.tex) and [the minority calculation](C17/rotationdigit.tex).
* [Additive Hesse family](C09/ADDITIVE.md) includes the proposed [all odd primes reduction](C24/allodd.tex). The [shortest route under finiteness](C24/sha-additive.md) uses the additive paper and its appendix directly. The [external number-field result](C19/shaav.md), if accepted, supplies the finiteness inputs, leaving the individual descent and prime-value arguments to verify. See [a specialization exclusion](C15/one-slope.tex) with [a lower density above 99.74 percent](C15/one_slope_check.txt) for failure of a particular mark, which does not imply insolubility.
* [Signed degree six](C11/six_twelve.md) has a second twelve-branch argument. In the six-branch case [the next bound](C08/signed-six-next.md) gives $k\ge7$. Fresh runs of [the inert tests](C11/verify_six_twelve.txt) and [all 63 height-six cases](C08/signed6next.txt) passed. The geometric reductions are under review.
* For new approaches to the common twist see [linear forms](C07/power.md), [local indices](C06/power.md), [local patches](C27/power.md), [the ordered construction](C10/ordered.md), [mixed pairing](C26/orderedmixed.md) and [section limits](C19/section-torelli.md). Rank and higher lifting over a single twist remain unresolved. See also [the fourth comparison](C12/selfcup.md), [tritangent norms](C14/tritangent.md), [crossed gaps](C20/cyclotomic-order.md), [sign cases](C28/cases.md) and [the compact calculation at three](C29/compact-three.md).

The split norm and unramified cyclotomic calculations in this checkpoint were run by research agents. The review of the two-primary character comparison is still in progress.

## Direct work on the conic and the degree-six quotient

* For the specific [moving elliptic family](C21/moving.tex), [working on the conic](C30/moving-conic.md) and taking triple contact give a proposed degree **3,772,808** in place of 23,399,788. The [coefficient test](C21/tangent_certificate.txt) verifies the local identities and the count. The argument uses elliptic three-primary finiteness and a simultaneous prime-values conjecture for four or five polynomials. It does not settle the reduction to this family. See [the assumptions and earlier versions](C21/result.md).
* The [degree-six proof](C11/six_finish.md) and [recompiled tests](C11/verify_six_trigonal.txt) exclude the trigonal quotient in the geometrically ramified signed setting, subject to the geometric and specialization arguments. The [remaining case](C08/signed-six-one.md) has six branches and $k\ge6$. See [the stages and replay instructions](C11/result.md).
* In the additive family [the tangent test](C09/actual-mark.tex) now applies to an infinite set of specializations for each non-elementary parameter of valuation two. Genuine points in the construction can coexist with failure of the prescribed line mark. [The real extension](C24/real.tex) and [simple factors](C24/simple.tex) refine the conditional parity criterion. See [the guide](C09/ADDITIVE.md).
* [Three plane sections](C17/reflection.tex) produce rank gains of at least 18 over infinitely many disjoint Weyl splitting fields relative to the sign field. The corresponding two-primary Selmer corank gains are at least four over a degree-54 field and 24 over the splitting field. The second pair of bounds holds at three for a rational three-isogeny. To deduce the strengthened rank bounds it suffices to assume the corresponding finiteness over one degree-54 field. See [the review](C25/reflection-audit.md), [projected parity](C17/projected.tex) and [the quotient calculation](C25/quotient.md).
* The [local Brauer obstruction](C22/universal-brauer.md) applies to classes of any order subject to its listed tests. The [rank caveat](C26/rankeight.md) explains the remaining higher obstruction on a separate denominator branch. New calculations include [the permutation action](C23/permutation.md), [cyclotomic comparison](C13/cyclo.md), [tritangent coordinates](C22/gale.md), [paired planes](C18/paired-plane.tex) and [the sign cases](C28/cases.md). None of these yet supplies a general decision procedure.

The later entries on this page record earlier stages. Use the most recent statement above where they differ.

## Moving sections, local obstructions and signed degree six, 22 December

* **A smaller field in one conditional theorem.** For the specific one-parameter equation in [moving sections](C21/moving.tex), the new §5 gives a working field of degree $4(11\cdot3^{12}+2^{12})=23\,399\,788$. See the [previous construction](C21/moving-intermediate.tex) for comparison. The hypotheses are finiteness of the elliptic three-primary Tate–Shafarevich groups over the working field and simultaneous prime values of four or five polynomials. When $v_3(h)=1$ the degree is two. [A local limitation](C30/moving-local.md) explains why the same argument at three stops at higher valuations.
* **The additive pencil.** [The consolidated parity reduction](C24/bounded.tex) uses degree 3,750 or 5,625 and two elliptic curves. [A quantitative version](C24/exceptions.tex) allows an exceptional set of fields. [The tangent counterexample](C09/actual-mark.tex) shows that the alternative construction can fail at the actual mark on a soluble surface. See [the proof map](C09/ADDITIVE.md). On a separate local surface [a pair of test points](C22/brauer-obstruction.md) has different target readings and equal evaluations even for [all Brauer classes killed by nine](C22/brauer-nine.md). This is a local obstruction to a universal identity.
* **Signed curves.** [The independent degree-five review](C08/signed-five-review.md) includes a new discriminant calculation. In degree six, for the geometrically branched case with a degree-two map to the trigonal quotient, [the first exclusion](C11/six_two.md) and [the second](C11/six_three.md) leave $4\le\deg_G t\le7$. Both use finite tests with [a fresh run at 23](C11/verify_six_two.txt) and [one at 11](C11/verify_six_three.txt). See also [preserving sign points](C11/six_integral.md). [The twelve-branch argument](C08/signed-six-twelve.md) forces this quotient in that case, with [2,563 finite tests](C08/signed6inv.txt). This leaves the six-branch case separate.
* **Other cases.** The [unequal-length table](C28/cases.md) separates the local types at three. Read it with [unramified comparisons](C13/unram.md), [an audit](C23/local-audit.md), [the added sign](C23/packet-nu.md), [a crossed pair](C20/unramified-order.md), [the comparison identity](C07/localbalance.md), [limits on branch arrangements](C19/arrangements.md), [the plane-degree argument](C18/plane-degree.md) and [the third action digit](C12/third.md). These do not yet give one global twist in all cases.
* **Rank consequences.** Under the local tests, [three smaller fields](C17/smallfields.tex) of degrees 27, 36 and 40 over the even base give an even sum of three-primary Selmer corank gains. See [the independent review](C25/smallfields-audit.md). Deducing the corresponding rank gains requires three-primary finiteness over these fields.

Current statements above supersede any older degree bounds below. The [general case map](C30/result.md) distinguishes the proposed arithmetic constructions from purely geometric reductions.

## Degree five in the signed chart and smaller parity fields, 22 December

* **Proposed exclusion in degree five.** On the stated signed chart, a nonzero character for a curve of genus at most one with a rational point now requires $\deg s\ge6$. The [branched calculation](C11/five_finish.md) does not require a rational point. [The summary](C11/result.md) separates the unramified and constant cases. [An end-to-end replay](C11/verify_signed5.txt) starting without generated files verified the finite tests, including the final 538 profiles. The geometric and local arguments still need review. This is a restriction on a proposed parametrization, with no general conclusion on rational solubility.
* **Two-curve criterion.** The [new degree calculations](C09/ADDITIVE.md) reduce the sufficient ordinary rank parity assumption to fields of degree 3,750 or 5,625 with the specified signatures. The [mixed test](C09/mixed-obstruction.tex) supplies a second successful example and [further restrictions](C16/tangent-rank.md) in the obstructed case. The [moving sections paper](C21/moving.tex) corrects §3.3. At a root of $A_u$ one has $Y^3=-\theta g^2$. The remainder has nonzero linear coefficient $3\theta g^2(g+1)$. Irreducibility of the cubic is used here. The previous quadratic coefficient was incorrect. The conditional conclusion is unchanged. For $v_3(h)=1$, §9 now needs only a quadratic working field, with elliptic three-primary finiteness there and simultaneous prime values in degree lists $(12,12,12,12)$ or $(12,12,12,6,6)$. See the [1,020 coordinate checks](C21/moving_local.txt).
* **Other branches.** [Updated coverage](C30/result.md) includes the [obstruction at determinant 15](C30/d15obstruction.md), the [denominator calculation](C26/odd.md), [second pairings](C12/secondary.md) and a [collision argument](C25/collision.md). [The pencil exception](C18/cubic-pencils.md) and [its checks](C18/check_cubic_pencils.txt) concern the scalar of two cubic pencils. See also [the fourth obstruction](C14/linking.md) and [2,229 local tests](C14/verify_link.txt).

## Real cube roots, local obstructions and bounded fields, 22 December

* **Real cube roots.** The [two-involution paper](C17/towerparity.tex), with [its local calculations](C17/cubetower.tex), gives simultaneous three-primary Selmer corank growth for all rational quadratic twists of every elliptic curve in a fixed dyadic open set, including congruent number curves. The [extension to arbitrary rational cube classes](C17/tower-increments.md) gives an exact congruence modulo four for the increments on the negative part. Over the fixed real base of degree 16 one can start with a cube root of 2 and then take cube roots of any distinct odd primes. After $n\ge1$ steps the corank gain is at least $2\cdot 3^{n-1}$. The rank conclusion requires three-primary Tate–Shafarevich finiteness over the top field. See the [review of the pairing argument](C25/tower-audit.md). Separately [an odd local contribution at three](C17/triadic.tex) explains a restriction in the earlier Weyl-field argument.
* **Additive Hesse surfaces.** The [new proof map](C09/ADDITIVE.md) includes an exact [norm test for local points](C16/additive-index.md), two different limitations of the tangent specialization, and [a reduction by a factor of 49](C24/five.tex) in the sufficient degree for the two-curve ordinary rank parity assumption. The two main options are now degree 100,842 totally imaginary or degree 151,263 with three or nine real places. The ordinary rank parity assumption remains open.
* **The nonradical family.** The [construction by moving sections](C21/moving.tex) starts from the displayed one-parameter equation. The [smaller working field](C21/moving-bound.md) has degree $n=624\cdot6^{12}+4=1\,358\,312\,177\,668$. The two hypotheses are elliptic three-primary finiteness over the working field and simultaneous prime values for four or five polynomials as in §1. See [scope and geometry](C21/result.md#a-moving-elliptic-construction-for-the-nonradical-69-family).
* **Signed systems and simultaneous descent.** In signed degree five [the test at seven](C11/five_seven.md) removes 295 of the 833 remaining branched profiles. Its [fresh replay](C11/verify_seven.txt) leaves 538 profiles for the next test. [The exponent restriction](C18/all-exponents.md) uses nine geometric branch places and two independent constant Kummer characters. [The two-stage argument](C06/twostage.md), [local blocks](C06/cycliclocal.md), [direct adjustment](C07/direct.md), [finite calculations](C08/acgraph.md) and [scalar cuts](C27/freeM.md) concern the reflected family. A simultaneous lower lift still needs justification. For other families see the [crossed pair criterion](C20/deep-pair.md), [finite bottom test on one scalar](C19/bottom.md) and [Fano reading](C30/grid-map.md).

## Correction to the parameter conic and a local obstruction, 22 December

* The norm identity for the [moving-section construction](C21/moving-descent.md) gives $2H$ as a norm. It leaves the class of $H$ undetermined. Use a disjoint quadratic field to split the parameter conic before choosing the working field, now of degree $4m$ over the rationals. Read the [corrected scope](C21/result.md#a-moving-elliptic-construction-for-the-nonradical-69-family) with the prime and elliptic finiteness assumptions.
* [Two tangent families](C09/tangent.tex) construct points on individual factors. [A local obstruction](C15/tangent-obstruction.md) rules out completing the last step using the two elliptic curves alone for some surfaces that even have rational points. The [exact examples](C15/tangent_obstruction_check.txt) use $a=24$ at 67 and $a=9/10$ at 103. Allowing a divisor on the genus-two curve changes the test. Its global existence with the required readings on a single twist is unresolved.

## Fixed degrees, rank growth and branch exclusions, 22 December

* **A uniform degree in the parity hypothesis.** For the additive Hesse family and the same two elliptic curves as below, [the new argument](C24/uniform.tex) proposes that it suffices to know ordinary rank parity over totally imaginary fields of degree $6\cdot7^7$. Another option has degree $9\cdot7^7$ with three or nine real places. Both require only solvable normal closures of derived length at most five and exponent dividing 252. The degree is independent of the bad primes. The [proof map](C09/ADDITIVE.md) distinguishes this conditional result from [the tangent test](C09/tangent.md), whose [last two readings](C16/tangent-audit.md) still need a common specialization.
* **Rank versus corank.** For a fixed full-Weyl-group surface over a number field, [the new section argument](C17/weylrank.tex) gives rank gain at least six over the field splitting the 27 lines. The bound of twelve is for three-primary Selmer corank and requires the stated local conditions. See [the dyadic example](C21/semidihedral-audit.md). Varying the surface, [three sections](C17/threeplanes.tex) give any elliptic curve infinitely many disjoint extensions with rank gain at least 18 and corank gain at least 24. [Four sections](C17/fourplanes.tex) give rank gain at least 24 under an additional sum-of-squares condition. See [inputs and checks](C17/current.md).
* **Signed degree five.** For the geometrically branched character, [the initial count](C11/five_branch.md), [the low cases](C11/five_b7.md) and [fourteen systems at eight](C11/five_b8.md) leave 833 numerical possibilities with $k\ge9$. The [branch replay](C11/verify_branch.txt) and [unramified replay](C11/verify_five.txt) used the staged sources and freshly built executables. This does not settle the remaining profiles.
* **Additional work.** [Moving sections](C21/moving-descent.md) require elliptic finiteness and simultaneous prime values. The [extended rotation argument](C12/extended.md) retains its prime, finiteness and seed assumptions. [Local norms for determinant fifteen](C30/d15local.md), [a bounded integral search](C29/integral.md) and [the coverage ledger](C30/result.md) record scope and limitations. [The three-primary transfer](C19/ternary.md) and [projection tests](C26/projected.md) distinguish the neighboring lattice from the original one.

## Two elliptic curves, simultaneous sections and signed systems, 22 December

* **Additive Hesse surfaces.** The [new parity reduction](C09/inverse.tex) after [the rational-curve step](C09/rational.tex) uses two fixed elliptic curves over $\mathbf Q$ with rational three-torsion, one of them of invariant $j=0$. They depend on the surface and are chosen before the terminal primes. **Ordinary rank parity after base change is an assumption.** It suffices to take fields disjoint from the line and sign field whose degrees are divisible by three but by neither four nor nine. A separate option uses odd degrees divisible by nine but not by 27. The [reading order](C09/ADDITIVE.md) gives the earlier inputs, including the analytic argument. The [replay tool](C09/verify-family.py) checked [all seven sources and 15 tests](C09/family-checks.txt), with 142 pages in an isolated rebuild. The [branch restriction](C09/branch-obstruction.md) concerns replacing the rank step by a geometric construction.
* **Rank and Selmer growth.** The [three-plane construction](C17/threeplanes.tex), including [the zero-invariant case](C17/zeroplanes.tex), proposes that every elliptic curve over a number field gains at least 18 in rank over each of infinitely many mutually linearly disjoint $W(E_6)$-extensions and at least three over each degree-27 line field. For two smooth plane cubics with the same Jacobian and isomorphic reduced three-point line sections, the corresponding construction gives points on both over each line field and rank gain at least 12 over the splitting field. On a **fixed** locally soluble surface over the rationals with full group, the [normalizer argument](C17/normalizer.tex) gives a lower bound for three-Selmer dimension with no condition on rational points of the section. See [the five inputs and checks](C17/current.md). These are proposed unconditional results, under mathematical review.
* **Signed chart in degree five.** For a genus-one source with a rational point and geometrically connected unramified character, read [the 21 tests](C11/five.md), [small cases](C11/five_small.md) and [wild calculation](C11/five_wild.md) in order. The [finite verification](C11/verify_five.py) was [replayed](C11/verify_five.txt) after compiling the two C++ programs from source. The proof of exclusion also needs the geometric and valuation arguments. This leaves the branched case open.
* **Further reductions.** [Hecke transport](C30/hecke.md), [nonradical descent](C16/nonradical-descent.md), [discriminant fifteen](C16/d15.md), [split nodal sextic](C21/moving-split.md), [cyclic quartic criterion](C20/two-sign-criterion.md) with a [threshold example](C20/threshold_check.txt), and a [surface for the paired norm](C18/real-norm.md). The [five simultaneous outputs](C26/five.md) concern separated factors. Lifting to the original fivefold is still needed. A [family of functions](C19/sections.md) distinguishes slowly growing support from bounded support on a cofinal sequence. The [coverage ledger](C30/result.md) records the remaining gaps.

## Rank parity and the level-nine denominator, 22 December

* **Additive Hesse.** The [rank calculation](C09/rank-input.tex) gives a proposed criterion using ordinary rank parity only for elliptic curves with a point of order three over fields of degree divisible by neither four nor nine. The [alternative finiteness input](C09/elliptic-input.tex) uses at most three kernels of corestriction for two rational elliptic curves. On the same terminal twist the second elliptic has $3^\infty$-Selmer rank one, and the Selmer rank of a fixed curve rises by one over the cubic extension. Where the first factor is needed it has Selmer rank two and an explicit point of infinite order. The Selmer values use the previous arithmetic arguments, including their prime theorem. Ordinary rank parity remains an assumption. See the [proof map](C09/ADDITIVE.md), [algebraic review](C16/degree-audit.md), [analytic review](C25/c09-audit.md), [2,048 norm tests](C09/rank_checks.txt) and [quotient checks](C09/elliptic_checks.txt).
* **A necessary split pole.** For a primitive solution of $A^3+C^3=9d^3$ with $3\mid d$, [the denominator argument](C19/no-active.md) forces an odd valuation at a prime $p\equiv2\pmod3$. This rules out the case of no active prime in the denominator branch of [the level-nine proposition](../paper/cmaxesnine.tex#L212). It needs no conjecture on prime values or on ranks. The [TeX insert](C19/no-active.tex) also covers the noncube numerator case. See [independent check](C10/noactivecheck.md) and [chord and sign tests](C19/no_active.txt). The conclusion gives no prescribed congruence modulo nine.
* **What the split pole buys.** The [denominator construction](C10/denomstop.md), [numerator construction](C26/mixedzero.md), [local comparison](C10/euler.md) and [combined argument](C10/result.md#12-conditional-conclusion-on-the-residual-order-108-branch) use the indicated additional assumptions including prime values of a single polynomial. A [bounded-factor variant](C26/bounded.md) leaves a possible Selmer excess. Separate developments concern [one active place](C14/fifth.md), the [last correction](C15/fifth-payment.md), and [unequal lengths](C28/packet.md) with a [rank test](C23/packet.md). These are conditional or partial.
* **Geometry.** The [new contact tests](C30/signs.md) precede the [construction of axes](C30/axes.md), with [600 exact checks](C30/check_forms.txt). The [moving conic](C21/moving-arithmetic.md) has a separate [residue certificate](C21/extra_certificate.py) and [geometry](C21/moving-geometry.md). The [updated fixed-curve example](C17/fixedcurve.tex) goes with [hyperplanes](C17/hyperplanes.tex) and [lattices](C17/lattice.tex).

## New results and tests at 14:08 UTC, 22 December

* **Additive Hesse surfaces.** The [proof map for all rational valuations](C09/ADDITIVE.md) distinguishes the cases. A [further reduction](C09/degrees.tex) would suffice with three-primary finiteness of Tate–Shafarevich groups of principally polarized abelian fourfolds over fields of degree prime to six. At valuation one the field on which the twist is constructed has even degree. Restriction of scalars for the individual factors brings the finiteness assumption back to the odd-degree base. See [independent review](C16/degree-audit.md), [first space audit](C23/additive-audit.md) and [local tests](C09/degree_checks.txt). This variant uses the geometric and arithmetic inputs of the integrated drafts below.
* **Hyperplane sections.** [Main text](C17/hyperplanes.tex), [lattices](C17/lattice.tex), [fixed curve](C17/fixedcurve.tex), [status](C17/current.md) and [computations](C17/hyperplane_checks.txt). The proposed rank and Selmer bounds need no finiteness assumption. The last section varies the surface while retaining a specified genus-one section. It still needs a separate mathematical review.
* **Finite precision.** The [induction](C26/induction.md) with [companion](C10/companion.md) constructs data for each prescribed finite depth under the indicated inputs. Both field and twist can vary with the depth. Other routes use [one prime value](C26/oneprime.md) or [ordered points for a cyclic quartic](C23/c4.md) with [rank switches](C20/positive-c4.md). The [new analytic proposal](C27/oneprime.md) depends on [Type II estimates](C07/typeii.md) and concerns one binary cubic. It leaves simultaneous prime values open.
* **Additional tests.** The [second contact pencil](C30/nine.md) gives points over another cubic field under its independence assumptions. See [600 exact substitutions](C30/degree-nine.txt). The [even](C28/height-split.md) and [odd](C28/odd.md) auxiliary height exclusions are for a specified sign and square class only. Both C++ enumerations, all three cutoffs for the odd search and the independent helper tests have been replayed. [Slowly growing support](C19/slow.md) and a [fixed-support converse](C19/cm.md) isolate a distinction between compatible finite tests and global points.

## Conditional coverage for surfaces with symmetry

The [new geometric reduction](C21/pencil.tex#L2332) and the [reducible companion](C17/reducible.tex#L144) together propose a decision criterion for **every smooth geometrically noncyclic cubic surface over the rationals with a nontrivial geometric automorphism**. This requires both of the following.

1. Every elliptic curve over the rationals has finite three-primary Tate–Shafarevich group.
2. For up to four pairwise nonproportional irreducible integral polynomials of positive degree, positive leading coefficient, individual degree at most nine and total degree at most eighteen, with no fixed prime divisor of their product, arbitrarily large positive integer inputs make all the values prime.

Under these hypotheses the drafts identify rational solubility in this class with nonemptiness of the Brauer–Manin set. The proof uses a twist in the six-Eckardt case. The [geometric audit](C30/auto.md), [cocycle checks](C30/auto.txt) and [independent computation](C21/automorphism_checks.txt) cover that reduction. The arithmetic sufficiency implication still depends on both long manuscripts below. Some cyclic cases also reduce, including geometric Fermat forms with a noncoordinate trihedral line over an extension of degree prime to three. The argument leaves cases with trivial geometric automorphism group and cyclic cases lacking the requisite line.

## Conditional manuscripts

* The [C09 valuation-two proof](C09/wild.tex#L83) and [all-valuation supplement](C09/additive.tex#L100) treat the [additive Hesse family](C09/additive.tex#L76) for all nonzero rational $a$, with the specified projective equivalence over $\mathbf Q(\zeta_3)$. The proposed theorem gives a rational point on each smooth everywhere locally soluble member assuming [three-primary finiteness](C09/additive.tex#L89) for twists of the Fano fivefold over the indicated cyclotomic extensions. The working fields now include even degrees prime to three. The [appendix](C09/additive.tex#L4588) supplies the prime-ideal assertion. See the [analytic review](C25/c09-audit.md), [signed comparison](C22/supplement-review.md), [all-negative review](C18/audit-additive.md), [earlier geometry](C22/geometry.md) and [build history](review/wild-builds.md). These checks concern specific sections. The extension is a research draft.
* [C21, the norm–trace pencil](C21/pencil.tex#L126), 38 pages, treats irreducible $H,G,J$. It identifies a finite test with nonemptiness of the Brauer–Manin set. The implication to a rational point uses **both** three-primary Tate–Shafarevich finiteness for elliptic curves over $\mathbf Q$ and simultaneous prime values for pairs of degree-nine polynomials. See the [proof map and tests](C21/result.md), [earlier reading](C17/pencil-audit.md) and [Picard computation](C21/picard_checks.txt). The prime supplement for the Hesse family does not discharge this simultaneous-prime assumption.
* [C17, the reducible companion](C17/reducible.tex#L144), 38 pages, treats separable reducible $H$ with $G,J$ irreducible. It adds explicit Brauer evaluations and uses the same elliptic finiteness with a **stronger** prime-values hypothesis for up to four polynomials of individual degree at most nine and total degree at most eighteen. The companion uses [the six-line argument](C21/line-plane.tex) for §8 of the pencil. Read [the calculation](C17/brauer.md) and [examples](C17/reducible.md) alongside it.

The [extension to number fields](C21/pencil.tex#L2489) of degree $n$ uses finiteness for all elliptic curves over that field and simultaneous prime values over the rational integers with degree bounds $9n$ individually and $18n$ in total. Keep the [tritangent calculation](C17/tritangent.tex), [local cone section](C17/cone.tex), [classification](C17/classification.tex), [positive examples](C17/positive.tex), [approximation](C17/approximation.tex), [rank gain](C17/rank.tex) and [field argument](C17/fields.tex) with the reducible companion when compiling. The [last case](C17/fields.tex#L104) includes fields containing a primitive cube root of unity. See [the reading guide](C17/current.md) for the current sources.

Two supplementary results have different hypotheses.

* In the [tritangent family](C17/tritangent.tex#L4), take a positive integer $d$ prime to six, $D=\mathbf Q[v]/(v^3-v+d)$ and $H(s)=(27d/4)(s^3-s)$. The draft gives points everywhere locally and a Brauer obstruction to a rational point, detected at three alone. This argument does not require a finiteness or simultaneous-prime conjecture. The [finite checks](C17/reducible_checks.txt) cover the plane substitution and local contents.
* The [plane pencil criterion](C21/section-criterion.tex#L28) characterizes geometric three-torsion in the generic Jacobian when the axis meets the surface in three distinct points. A three-isogeny alone leaves a constant-$j$ case with six cusps. See the [quartic identities](C21/quartic_checks.txt) and the [separate local examples](C30/local_parameter.md).

The [case ledger](C30/result.md) distinguishes conditional decisions, finite reductions, and open cases. These research drafts do not give a decision for arbitrary cubics.

## A one-parameter family and finite descent

For a nonzero rational $d=a/b$ in lowest terms with $b>0$ and $v^3-v+d$ irreducible, put $D=\mathbf Q(v)$. Consider
$$
              4N_{D/\mathbf Q}(u)=27dS(S-T)(S+T),
              \qquad T=\operatorname{Tr}(u)/3 .
$$
The [classification draft](C17/classification.tex#L7) gives the following tests.

| Condition | Conclusion | Assumptions |
| --- | --- | --- |
| $v_3(d)=-1$ | No point over $\mathbf Q_3$ | Unconditional |
| $v_3(d)=0$ and $b$ is a cube | Points everywhere locally, no rational point by Brauer–Manin | Unconditional |
| All other cases | The Brauer–Manin set is nonempty | Unconditional |
| All other cases | A rational point exists | Both elliptic finiteness and simultaneous prime values as above |

Among positive integer parameters the second row has [asymptotic proportion two thirds](C17/classification.tex#L262). The [constructive argument](C17/positive.tex#L6) gives infinitely many soluble parameters in every progression containing multiples of three without either conjecture. See the [independent reading](C21/classification-audit.md), [local tests](C17/classification_checks.txt), [second checks](C21/classification_checks.txt) and [explicit substitutions](C17/positive_checks.txt).

On an arbitrary smooth cubic surface the [twenty-prime argument](C19/twenty.md) concerns the complement of the 27 lines. Its [proposed strengthening](C19/finite-brauer.md) matches local data for a fixed exponent and permits all commutative torsors killed by that exponent. The support is measured outside a prescribed set of places. Both the auxiliary primes and the torus point may depend on the exponent. The [unit equations](C19/unit-equations.md) remain to obtain a rational point of the surface. See the [line computations](C19/twenty.txt) and [integral minor](C19/geometric_brauer.txt).

The [level-nine primary construction](C10/primary.md), [attempt at the next lift](C26/higher.md), [all-negative equal-index approach](C22/inactive-negative.md), [twisted comparison](C24/twisted.md), [active case](C09/active-wild.md) and [signed calculations](C16/equal.md) are working notes. The remaining global descent and the review of the full additive extension are separate issues.

The [approximation argument](C17/approximation.tex#L8) gives lower bounds after removing thin sets and imposing compatible local conditions on the parameter. The [elliptic section](C17/rank.tex#L12) gives a proposed unconditional rank gain of at least two over $D$ for each obstructed parameter, independently of the conditional sufficiency criterion. See the [substitution checks](C17/rank_checks.txt). The [compatible abelian descent construction](C19/compatible.md) is different. It concerns a tuple on a proper surface satisfying conditions at every finite order and gives no rational point on that surface.

## Paired and single-twist tests

The [paired matching argument](C15/paired-matching.tex) and [two-point transfer](C18/paired-family.tex) treat rank two or three with one active exceptional place under explicit local and geometric hypotheses. The second uses a prime-values conjecture for one polynomial. Making the scalar match genuine also uses three-primary finiteness. See [state and correction checks](C15/paired_check.txt) and a [different approach at one active place](C14/single-active.md).

The [compressed contact calculation](C30/compressed.md) is a conditional proposal for a nonradical family. Its [finite checks](C30/check_compressed.txt) and [second computation](C21/compressed_audit.txt) include the normalization needed to account for the higher cyclotomic action. The [higher interpolation test](C10/cross.md) and [active case](C26/test.md) address finite levels. Changing the field or twist with the level cannot on its own produce one twist with the required points.

## New reductions and limits, 22 December

These are separate arguments for review. No simultaneous global choice has yet been proved across the remaining cases.

* On an arbitrary smooth cubic surface, [the six-prime construction](C19/sharp-six.md) proposes an equivalence at the first finite descent. A prescribed family passing the three-primary Brauer–Manin tests can be matched by a single class with six new line residues, one at each new prime. This bounds the number of primes only. It gives neither a bound for their sizes nor a rational point on the cover. Compare the [odd moduli](C19/odd.md), [general moduli](C19/all-moduli.md) and [equations on the unit torus](C19/unit-equations.md).
* In the exchanged frame, start with the [case overview](C06/overview.md). The [fixed case](C06/fixed.md), [ramification analysis](C06/ramified.md), [marked points](C07/marked.md), [rotations](C08/rotations.md) and [local lower bound](C27/donor_bound.md) use particular signs and local models. In particular the ramified case in the overview remains open.
* At level nine, [matching](C26/matching.md) and [annihilation of lower tests](C10/lower.md) address different parts of the same specialization. Check the [two signs](C10/twosign.md), [genuine marking](C10/marking.md) and [denominator](C26/denom.md) before using the optional degree reduction in matching §5. The remaining tests must all hold on that same specialization.
* On the signed model, the proposed exclusion in [degree twelve](C11/degree12.md) assumes the stated low genus and a geometrically constant nontrivial cubic character. Read [four residual pairs](C11/twelve_pair.md), [the zero class](C11/twelve_zero.md), then [the split and repeated cases](C11/twelve_split.md). The [certificate driver](C11/verify12.py) regenerates the inputs and intermediate files in a working copy of C11 using Python 3 and a C++17 compiler. Keep assertions enabled. The [recorded run](C11/verify12.txt) checks the finite calculations only.
* The [cyclotomic exceptions](C12/exceptions.md), [local criterion](C12/local.md), [second test](C25/descent.md) and [commutator calculation](C25/commutator.md) constrain individual cases. The [compact branch](C13/compact.md), [six labels](C28/six-rank.md) and [second digit](C28/transfer.md) require the geometric identifications stated there.
* For coupled tests, compare [the first spaces](C14/paired-graph.md), [terminal calculation](C15/paired.md), [two ordered points](C18/two-points.md), [ramified tower](C18/tower.md), [third entry](C23/phi.md) and [reciprocity](C29/reciprocal.md). There are alternative constructions here. Using one requires verifying its own hypotheses. See also the [isolated quartic](C20/assembly.md) and [examples](C20/patterns.md).

**Equal indices.** The [necessary local reading](C16/equal.md) rules out the suggested all-positive approach with zero additive primary radical at an active place. Compare [the equal-index analysis](C09/equal-index.md) and [positive copies](C24/positive.md). Keep this issue separate from the specific valuation-two theorem. The [scalar warning](C15/scalar-audit.md) below remains in force.

## Corrections affecting the remaining cases

[The two-site reciprocity check](review/two-site.md) identifies a gap in the continuation at C16. Use the [replacement proof](C16/c16move.tex) and [review](C23/wild-audit.md) in place of the superseded argument. The combined branch proof remains under review.

[The dyadic calculation](review/dyadic-check.md) in the level-nine case gives $v_2(X)=0$ and two integral elliptic invariants. The multiplicative-reduction argument in the earlier draft fails there. Retain the odd numerator and odd denominator cases until a separate argument treats them.

[The scalar audit](C15/scalar-audit.md) gives a finite alternating-group example exposing a second gap. In [the index-zero argument](../paper/aone.tex#L1053-L1059), the opposite first kernel vanishes, which still allows a two-dimensional radical on the additive side. The corresponding scalar points must be supplied separately. The argument with one remaining direction at [lines 350–356](../paper/aone.tex#L350-L356) survives by parity.

For an overview, [the case ledger](C30/result.md) separates deductions conditional on cited inputs from reductions, finite lists and open cases. The two corrections to the original snapshot are reflected there. The continuation review above takes priority for the later wild argument.

## First results for review

* [Starting the twist](C01/result.md) specifies the fields to fix before varying precision, including the two class group conditions needed for the commutator argument at grade one. [Finite checks](C01/checks.py) cover the bracket identity and the 27 line columns.
* [The tower and finite stopping](C02/result.md) gives a proposed simultaneous budget for the initial data and later packets. The [fixed-twist lemma](C02/fixed-twist.tex) is separable from this construction. If the combined residual dimension modulo torsion is odd and the image at a finite stage lies on the marked line, the rank plus the corank of the three-primary Tate–Shafarevich group equals one. The marked class then maps into the divisible subgroup. Discharging the latter obstruction still requires an input such as finiteness on this final twist. [Matrix checks](C02/checks.py) cover finite models of the construction.
* In the fourfold plus elliptic case, compare [lattice and precision choices](C03/result.md) with [the parity argument](C04/result.md). Both calculations retain the divisible groups at the parity stage. Producing the two residual lines on a single twist still uses the marked interpolation, local computations and the packet argument.
* [The partition and cyclic cases](C05/result.md) propose that the minority elliptic case on a geometrically cyclic surface restricts the branch Jacobian to three possible j-invariants, 0, 54000 and −12288000. This leaves the twists to analyze. See the [exact tests](C05/check.py) and [output](C05/checks.txt) for the two quotient equations, Hesse parameters and subgroup census.

The scripts use ordinary Python 3 with assertions enabled. Run each one from its containing directory. Their successful finite checks leave the arithmetic implications to be reviewed. In these notes references to paper and notes directories are relative to the [project](../).

## The finiteness input and variants of the final twist

The [local comparison](C19/shaav.md) checks that the number-field statement used in [the compilation](../paper/extended.tex) applies with its local convention. It distinguishes the proof supplied to the comparator, the independent report on the exports and the translation into classical torsors. We did not repeat the kernel checks. The [cubic tower argument](C19/amplification.md) investigates what a single successful finite Selmer construction would imply for an entire family of twists. It retains the initial certificate as a hypothesis.

## Remaining families and independent tests

The documents below are dated research notes. A positive entry in this table is a claim to check with the indicated inputs. Some files preserve unsuccessful strategies because they identify constraints that a replacement argument must satisfy.

| Family | Next reading | What remains |
| --- | --- | --- |
| Cyclic and reversed pencil | [Zero and dependent characters](C06/result.md), [conductor-three pencil](C07/result.md), [two-norm parametrization](C08/result.md) and [first-axis radical](C08/branch.md) | Control the high-index cases and the opposite pairing simultaneously. The example defeating a split-output restriction already has a point. |
| Wild place at three | [Current proof](C09/wild.tex), [arithmetic guide](C09/ROADMAP.md), [two-prime supplement](C09/norm-supplement.tex) | Review [the other valuations](C09/additive.tex), particularly the globalization with a single scalar and the hypotheses propagated to the final field. |
| Level nine | [Arithmetic parameter and the cyclic norm equation](C10/result.md) | Determine whether surviving specializations are soluble. The norm test alone is a necessary restriction. |
| Exchanged axes, high divisibility | [Signed elliptic restrictions](C11/result.md) | Complete the remaining low-genus curves and their arithmetic. |
| Exchanged axes, valuation one | [The two elliptic points](C12/result.md), [support on one extension](C12/support.md), [gluing](C12/gluing.md) | The proposed support calculation gives a single working field. The mixed threefold and scalar lower spaces still have to satisfy the tests in (13) or (14). |
| Repeated factors | [Principalization over the cyclotomic field](C13/result.md) | Address other lattice lengths and discriminants. |
| One projected character | [When a middle coordinate is possible](C14/result.md), [pure plane rows](C15/result.md), [index zero](C15/index-zero.md), [correction sites](C18/c14.md) | The index-zero version needs genuine scalar points in addition to the first spaces, local trials and choice of one compatible global twist. |
| Geometric exceptional classes | [Affine decision and a norm equation](C17/result.md) | A finite list of geometric types can still carry infinitely many arithmetic forms. |
| Generic sections | [Single-point obstruction](C20/result.md) and [divisors over a larger constant field](C20/multisection.md) | Descend the geometric construction to number fields with a suitable degree. |

## Geometric and computational foundations

[The Fano argument](C18/result.md) separates forming the degree-20 cycle from descending a prime-to-three point. It also identifies the 243 affine labels with the 27 lines and 216 skew pairs. The [finite residue calculation](C18/residues.md) and [higher-level argument](C18/universal.md) examine how far tests on line sections extend. [Recognizing the fivefold](C19/effective.md) uses the difference divisor to identify the Albanese variety and describes a procedure for testing an individual twist. Infinitely many possible twists remain.

Examples of reproducible checks are the [dependent-case matrices](C06/finite_check.py), [sparse specialization checks](C10/certify.py), [two-factor identities](C12/check.py), [graph calculations](C14/check.py), [spectral and line checks](C17/checks.py), and [affine labels](C18/check_affine.py) with their [residues](C18/check_residues.py). The files accompanying each script must be kept together.

## Explicit level-nine tests

[The local classification draft](C10/result.md) §9 gives three tests on the numerator, the denominator at three and the split primes in $B^3-3A^3$. Sections 10–11 address the limitations of generic norm witnesses and parity. [The examples](C26/result.md) include four smooth surfaces of parameter height at most 250 and two with odd numerator and denominator. Their local certificates and the proposed computation of the geometric line action are separate from any argument about global points. The [second enumeration](C26/recheck.py) tests both signs of the numerator, including when the denominator is a multiple of three.

A [bounded search](box/README.md) covers these six and the additional positive parameter $8/279$. It found no nonzero solution of max norm at most 254 in the displayed reduced coordinates. This is a finite check only.

## Further investigations

The following are independent research notes. The case ledger takes precedence when a note proposes a stronger conclusion than the arguments currently justify.

| Question | Working notes | What remains |
|---|---|---|
| Which twists and extensions need to be considered? | [Bounded extra support](C19/result.md), [local approximation](C19/local-points.md), [one-field interpolation](C21/result.md) | Bounding the number of extra primes does not bound their sizes. The extension may add Selmer classes. |
| Which comparisons survive the terminal switch? | [Marked interpolation](C22/result.md), [simultaneous factors](C23/result.md), [wild primary ranks](C24/result.md), [odd norm switch](C09/terminal.md) | Verify the rank and higher lifting requirements on the very same twist. |
| How restrictive are the exchanged-axis and repeated cases? | [Cyclic quartic realizations](C20/descent.md), [exchanged axes](C25/probes.md), [unequal lengths](C28/result.md), [tame and wild trials](C29/result.md), [Hesse case](C30/hesse.md) | These give constructions, necessary equations and local tests. Each surviving case still needs a global point or a complete decision procedure. |
| When can individual subfamilies be handled? | [Two norm inputs](C08/spin.md), [relative comparisons](C12/relative.md), [exceptional signs](C21/exceptional.md), [reversed cyclic family](C27/result.md), [wild diagonal curve](C30/wild.md) | Some conclusions assume finiteness, prime hypotheses or nondegenerate pairings. Varying a coefficient to produce soluble surfaces does not solve the fixed equation. |

The finite computations in [C19](C19/checks.py), [C21](C21/checks.py), [C22](C22/mixed.py), [C25](C25/check.py), [C27](C27/matrix.py), [C28](C28/third.py) and [C30](C30/check_wild.py) have been rerun. They test specific identities and finite models. The geometric and arithmetic arguments require separate review.

## Second review, 11:43 UTC

**Still open.** The proposed [one-radical argument](C15/positive.md) uses a positive index and explicit local hypotheses. It avoids the failed inference at index zero. For changes at three, compare [C14](C14/wild-change.md), [the isolated case](C14/isolated.md), [C15](C15/wild.md), [C18](C18/scalar.md) and [C29](C29/reciprocity.md). A global simultaneous construction is required before these calculations can remove a row of the case ledger.

* [C26’s level-nine family](C26/result.md) gives a proposed rational parametrization with points at every completion and infinitely many specializations having trivial Brauer quotient. The generic index calculation concerns the function field. It does not decide a single rational specialization. [The rank calculation](C26/rm.md) passes to an auxiliary quadratic extension and assumes finiteness.
* [The signed degree-five reduction](C11/inert.md) gives two possible residual degree pairs, subject to the reduction hypotheses. The [constant-character](C11/constant.md) and [split-prime](C11/split.md) arguments treat different degenerations.
* [An explicit Picard model](C17/picard.md), [its first digit](C12/firstdigit.md) and [a projected pairing](C25/projected.md) concern the neighboring threefold. A separate [arithmetic descent](C20/descent.md), [wild calculation](C20/wild.md) and [quartic comparison](C13/quartic.md) concern the scalar case.
* [C21’s section construction](C21/primary.md) and [refined switch](C21/commutator.md) retain the elliptic finiteness and prime-producing hypotheses specified there. [C30’s Brauer calculation](C30/brauer.md) addresses the initial obstruction only. [C19](C19/sextic-rank.md) investigates a necessary consequence of a rational point involving growth of ranks over sextic fields.
* [Terminal witnesses](C16/terminal.md), [joint first dimensions](C24/grassmann.md), [odd tests](C23/result.md) and [four proposed inserts](C22/result.md) are parts of a proposed argument. The choice of an actual global lift compatible with all local requirements remains under review.

The [replay list](review/replays.md) records 32 checks run for this update. The [broader field statement](C21/pencil.tex#L2022) changes the elliptic finiteness and the degrees of the required prime values. For the reducible companion keep [the local cone section](C17/cone.tex) and [the field extension](C17/fields.tex) in the same folder when compiling. The latter treats fields without a primitive cube root of unity. For the current versions see [the pencil](C21/pencil.tex) and [the reducible companion](C17/reducible.tex).

The [case ledger](C30/result.md) remains deliberately conservative pending integration.

## Two-site repair and scalar comparisons, 11:58 UTC

* Begin with the [conditional statement and dependency order](C16/README.md). The new [pivot proof](C16/c16move.tex), [dimension choice](C24/c24dim.tex), [primary ranks](C16/c16row.tex) and [terminal argument](C16/c16end.tex) are individual sections for a combined manuscript. Cross-references between sections resolve in the combined version. The [terminal variation](C22/terminal.md) has its own stronger hypotheses. The [original warning](review/two-site.md) still applies to the older proof.
* The [local calculation at three](C15/donor.md) and [analytic argument over odd residue degrees](C18/unit.md) give a candidate correction for [the positive-index construction](C15/ordered-alpha.md). Read [the exceptional-place audit](C29/exceptional.md) §4 on the remaining second-letter discrepancy together with [the ordered graphs](C14/ordered-graphs.md) and [independent costs](C29/independence.md). The [one missing coordinate argument](C15/g-defect.md) orders the odd point instead. It requires corrected ordinary trials and an additional vanishing. None of these local repairs on its own resolves the original index-zero gap.
* The [reversed cyclic calculation](C08/donor.md) has a remaining ramified case. Compare [the quartic](C13/quartic.md) and [sextic](C13/sextic.md) tests of the repeated factors. The checks in C13 and C29 use arithmetic definitions from the preserved project file [scalar-plane.py](../checks/scalar-plane.py).
