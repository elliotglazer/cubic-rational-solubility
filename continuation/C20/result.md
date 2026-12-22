# C20. Moving Picard twists, cubic realization and arithmetic descent

## Results and reading guide

1. The geometric obstruction below rules out single points with the infinity baseline on every prime-to-three multisection. [multisection.md](multisection.md) proves that a **general divisor** suffices over a quadratic or smaller geometric extension, via the period realization of a cubic threefold.
2. [descent.md](descent.md) computes the ordering signs and constructs actual smooth cubic surfaces over Q with cyclic quartic label action. [tame.md](tame.md) proves a local obstruction at 19 to descending the generic cubic point to an arithmetic prime-to-three extension, the general ordered tame test and vanishing of the Brauer obstruction for normal H₃. [determinant.md](determinant.md) treats arbitrary lengths (2,2b) in the original scalar H₃ setting.
3. [central.md](central.md) computes the central character. For local points at three see [wild-short.md](wild-short.md) for paired clusters, [wild-movement.md](wild-movement.md) for noncentral unramified action, [wild-isolated.md](wild-isolated.md) for isolated pairs, and [wild-triple.md](wild-triple.md) for the stated triple clusters. [density.md](density.md) and [patterns.md](patterns.md) give Zariski-dense arithmetic examples, including arbitrary finite sets of tame ramification from two positive-density prime sets with opposite local outcomes.
4. [assembly.md](assembly.md) gives a **conditional** comparison through a single global twist for the isolated cyclic quartic case m=h with d≡−1. It uses [private.md](private.md) §§5–7,9, [critical.md](critical.md) and the manuscript’s global inputs including the stated finiteness assumptions. Section 8 gives a dense class and an explicit specialization. The overlapping case of two distant pairs is treated separately in [C13/quartic.md](../C13/quartic.md). The conditions on local signs and clusters are essential to the present proofs. A comparison covering every ordering or every scalar H₃ surface is open.
5. For the other isolated residue d≡+1, [positive-index.md](positive-index.md) proves an exact obstruction to the previous index strategy. [positive-nu.md](positive-nu.md) gives a **conditional** comparison for h≥1 with a noncentral tame collision at a prime p≡−1 splitting the real quartic. This works over the quadratic label base with the proposed [C23/nu.md](../C23/nu.md) §§1–6 and the manuscript's norm-prime and finiteness inputs. [positive-pair.md](positive-pair.md) gives a separate argument for h≥2 under the stronger ordinary Schinzel input of [C23/additive.md](../C23/additive.md), requiring both tame diagonal directions but no nonsplit tame collision. Its §6 gives a Zariski-dense set with h=2,p=17 covered by both methods. The finite checks are in [positive_check.py](positive_check.py) and [positive_check.txt](positive_check.txt).

6. [positive-triple.md](positive-triple.md) extends the two-sign method to a prime p≡−1 with a suitable triple collision, even without ramified tame movement. [positive-c4.md](positive-c4.md) §§6–9 and [C23/c4.md](../C23/c4.md) give a **conditional** comparison for all isolated d≡+1, h≥1, in the cyclic quartic family of §1 there with arbitrary tame collisions satisfying the local criterion. The working degree is chosen after counting the tame conditions. This uses ordinary Schinzel for a single irreducible polynomial, and the manuscript's stated finiteness inputs. The extra scalar dimensions play no role in the final comparison. [positive-all.md](positive-all.md) records a failed scalar argument and the precise finite-group counterexample.

7. [rotation-general.md](rotation-general.md) proves the same conditional comparison, with arbitrary wild profile, from one local comparison with nonzero middle cost. In particular a single noncentral tame inertia suffices. It requires ordinary Schinzel and only one terminal mixed-factor finiteness assumption, as sharpened in [positive-c4.md §10](positive-c4.md). The fresh ramified order-four signs are treated by a conic on the residual norm surface.
8. [nested-triple.md](nested-triple.md) uses the two-sign method of C23/nu instead. It gives a conditional conclusion **without extra Schinzel** for m≥h+2, unramified tame movement, and for m=h+1 with a suitable additional tame triple. The exact threshold in the first-space formula accounts for the difference in hypotheses.

9. [ramified-sign.md](ramified-sign.md) instead supplies the required odd local adjustment at a tame place where the cyclotomic sign is negative and the quadratic ordering character ramifies. This covers both the isolated positive residue and the threshold m=h+1 without extra Schinzel. Its examples at 11 satisfy neither of the earlier auxiliary tame hypotheses. Checks are in [ramified_sign.txt](ramified_sign.txt).

10. [positive-parity.md](positive-parity.md) proves the two-sign three-adic parity formula for **all** local extensions and common coefficients in the isolated positive family. It gives a global obstruction to the two-sign index selection for n=j=1 on E₂₂₉. The point is still covered by the stronger conditional comparison of item 6. The auxiliary checks of grades, critical residues and trace spans are in [positive_parity.py](positive_parity.py) and [positive_parity.txt](positive_parity.txt).

11. [two-sign-criterion.md](two-sign-criterion.md) is the consolidated statement for the isolated positive and nested cases. It gives an **if and only if** for the index choice in the first and threshold cases, and extends the deeper nested comparison to arbitrary soluble tame movement. This arithmetic application uses the manuscript assumptions and C23/nu, without any extra Schinzel assumption.

12. [crossed.md](crossed.md) handles v₃(w)=0, m>0. Here the closest pair crosses the named partition and the center at three is **always ramified**. A ramified cubic completion killing it and an unramified one retaining it give the two-sign comparison for m≥2, and for m=1 exactly when a tame auxiliary exists. Section 4 gives a dense class over the quadratic label field of discriminant 85, checked in [crossed_check.txt](crossed_check.txt). The arithmetic hypotheses are those of item 11.

13. [crossed-unit.md](crossed-unit.md) handles v₃(w)=0, s≡1 mod 9 at the zero of b. The center after adjoining ∛2 is computed for every s≡1 mod 3, as are the first local spaces. A reflected pair of points gives matching second letters when s≡1 mod 9. This supplies a conditional two-sign comparison with a dense class of examples over the same quadratic label field as item 12, checked in [crossed_unit_check.txt](crossed_unit_check.txt).

14. [crossed-central.md](crossed-central.md) extends item 13 to every s≡1 mod 3, including nonzero unramified center over the ramified radical at three. A reference divided torsion point identifies the third discrepancy on a test subgroup with a multiple of a single character having nonzero commutator. Since this discrepancy is additive the multiple vanishes. The resulting conditional comparison uses C=−2, with examples at s≡4,7 mod 9 in [crossed_unit_check.txt](crossed_unit_check.txt).

15. [deep-pair.md](deep-pair.md) treats two crossed pairs with rational noncube unit gap classes [x]=−[1−y]=±[2] over Q₃ and depths v₃(x),v₃(1−y)≥3. The opposite-deck outer direction uses conjugate scalar orders at a coefficient over the unramified quadratic. A restriction and break argument proves the last mismatch is a unit, including the boundary. This gives the same conditional two-sign comparison as item 11. Section 8 gives a new rational parametrization for deep b and two examples in [deep_pair_check.txt](deep_pair_check.txt).

16. [valuation-pair.md](valuation-pair.md) proves local solubility and a coupled witness at three for rational gaps with nonunit classes of valuation prime to three. It includes a ramified center at v₃-gap two. The global comparison uses the stronger ordinary Schinzel assumption of item 7. Without that additional assumption §5 reduces the method to a single unproved elliptic third-letter test.

17. [cube-pair.md](cube-pair.md) treats rational cube gaps with v₃-depth at least three, under the weaker hypotheses of item 11. An unramified cubic completion with nonunit coefficient supplies the needed parity at the cost of three missing plane inputs in one direction. The opposite plane rows are paired off by private middle characters. The six examples for items 16–17, with all valuation pairs (ℓ,15−ℓ) for 2≤ℓ≤7, are in [valuation_pair_check.txt](valuation_pair_check.txt).

18. [nonsplit-cube.md](nonsplit-cube.md) extends item 17 to all three quadratic ordering fields at three, including gaps of λ-depth three, provided every finite label difference is a cube over the sign field. The local sign choices change both the coefficient and the index. One example for each local quadratic extension is checked in [nonsplit_cube_check.txt](nonsplit_cube_check.txt).

19. [unramified-order.md](unramified-order.md) handles nonzero crossed movement for the unramified quadratic ordering, with gaps of depth at least six. The vanishing of the scalar second obstruction on a one-dimensional sign part and a critical fourth-grade class on a cubic extension give the comparison under the hypotheses of item 11. The two depth-six examples of [unramified_order_check.txt](unramified_order_check.txt) have respectively zero and nonzero center after killing movement.

20. [ramified-order.md](ramified-order.md) handles nonzero crossed movement over Q₃(√3), including λ-depth three. The two-letter difference form on the shared planes has nonzero diagonal valuation readings of opposite signs. This supplies all four bottom adjustments, giving the conditional comparison of item 11. Three examples at depths three, six and nine are checked in [ramified_order_check.txt](ramified_order_check.txt).

21. [cyclotomic-order.md](cyclotomic-order.md) treats the cyclotomic quadratic ordering with nonzero first unit digit in the crossed gap h, at λ-depth at least six. A point over Q₃ exists **exactly when** h spans [ζ]. This uses the three-letter isotropy against the first torsion pair and an opposite scalar intersection on two successive unramified cubics. The positive case gives the conditional comparison of item 11. Three examples, one soluble at three and two obstructed, are checked in [cyclotomic_order_check.txt](cyclotomic_order_check.txt).

22. [cyclotomic-unramified.md](cyclotomic-unramified.md) treats unramified crossed gap classes A for the cyclotomic quadratic ordering in all λ-depths n≥3. Solubility over Q₃ is equivalent to A=0. At depth three the positive case still has noncentral unramified movement. The coefficient four and separate torsion tests give the same conditional global consequence as item 11. Two examples are in [cyclotomic_unramified_check.txt](cyclotomic_unramified_check.txt).

23. [cyclotomic-full.md](cyclotomic-full.md) treats both independent local characters at λ-depth three for the cyclotomic ordering. Assuming X(Q₃) nonempty, the possible coefficients reduce to at most one up to conjugation. Two copies of the degree-27 local line field and a twelve-dimensional change of the scalar complement then give the conditional global implication of item 11. An explicit local sufficiency congruence in the parameters is still open for this case.

## Geometric degree obstruction

This note refers to the cubic project snapshot 8983a79. This note concerns the geometric function field of `notes/fano-scalar-monodromy.md` §§2–5 and `notes/fano-scalar-onepoint.md`. It does not presume a rational point or a Brauer–Manin family on any particular number-field surface. No Sha hypothesis enters.

## New result

Let k be the algebraic closure of C(h) with h transcendental. Write B for the smooth genus-two curve

    s³=(1−h)u/((u−1)(u−h)),      L=k(B).

Use brackets for classes modulo cubes. Put Uᵢ=[u−i] for i=0,1,h, so U₀=U₁+Uₕ. They are unramified on B. Put

    p=U₁−Uₕ,     q=−U₀,       x=h/(h−u),     y=1/(1−u).

The classes p,q are independent by Kummer theory on k(u) and the displayed defining relation. They remain independent over every finite extension of L of degree prime to 3 by restriction and norm.

**Proposition.** Let L′/L be *any* finite extension of degree prime to 3. Allow any c in (L′)×, including coefficients which do not descend to L. On

    C_c:   W₀³=c t(t−1)(t−x)(t−y)

no nonbranch L′-point R gives a divisor R−P∞ with zero middle coordinate and last two first Kummer coordinates

    ε(q,p) + d(−p,q),      ε=±1,    d in F₃.

Here P∞ is the unique point at infinity and the convention for the evaluation ratios is that in `fano-scalar-monodromy.md` §5. This rules out a single point with this baseline in *every* prime-to-three multisection, even with both twist and section allowed to move. It is stronger in degree than the corresponding one-point argument at that baseline in the prior notes. Arbitrary branch corrections and general divisor classes are different questions.

For a coefficient whose class already descends, projection to L by trace would suffice whenever the existing obstruction concerns the entire Jacobian. Indeed trace of a realizing Jacobian point multiplies the specified class by [L′:L], invertible modulo three. Such a trace argument does not apply to a moving twist or to an obstruction only for point representatives.

## 1. Pass from a point to a correspondence

In z-coordinates t=z/(z−u), direct substitution gives

    middle = [(z−1)(z−h)/((1−h)z)],
    last pair = (p−p_z, q−q_z),
    p_z=[(z−1)/(z−h)],      q_z=−[z].

No c occurs here. Zero middle means z lifts to a point of B. If z is constant, the pair is (p,q), already impossible. Otherwise let Y be the smooth complete curve of L′ and write f,g:Y→B for the maps with first coordinates u,z respectively. Let n=deg f. The hypotheses read

    g* p = (1+d) f* p − ε f* q,
    g* q = −ε f* p + (1−d) f* q.                        (1)

The classes being pulled back are unramified. Equivalently they are in Jac(B)[3] via [a] ↦ div(a)/3, since k is algebraically closed. The degree relations f_*f*=[n] and compatibility of pullback and norm therefore give an actual endomorphism f_*g* of Jac(B) acting by n times the displayed matrix on V=span(p,q).

## 2. The integral endomorphism restriction

Write σ for the rotation of s. Since the quotient curve is rational, 1+σ+σ²=0 on the Jacobian. The identity (1−σ)(1−σ²)=[3] gives a kernel of order nine for 1−σ, since both factors have the same degree. The invariant classes p,q show this kernel is V. The map u↦(u−h)/(u−1) pulls the radical defining B to its inverse times a constant. It lifts to a reflection τ with τστ=σ⁻¹, τ²=1, and a direct calculation gives τ*p=q, τ*q=p.

We justify that the order generated by 1,σ,τ,στ is full **at 3**. The elliptic quotient calculation in `paper/scalarzero.tex` (paragraph “The elliptic quotients”) gives Jac(B) isogenous to E_h × E_{1/h}, with

    E_t: v²=w³+(a−3w)²,      a=4t/(1−t).

Indeed the two maps there come from the two involutions differing by hyperelliptic inversion, so the sum of their pull-pushes is [2]. Here c₄=1296+288a and Δ=−432a³(a+4), so j has poles at t=0 and ∞ only, and is nonconstant. Each geometric endomorphism algebra of these elliptics is Q. For a direct reason, spread any putative extra endomorphism over a finite parameter cover and work over a small complex disk with marked homology. A nonscalar fixed rational matrix would confine the varying Hodge line to its finite set of eigenlines, forcing j constant. The same argument can be made after choosing a finitely generated field of definition for the alleged maps and embedding those constants into C. Thus the endomorphism algebra of Jac(B) has dimension at most four over Q.

The four indicated maps are independent even modulo 3 as operators on Jac(B)[3]. Restriction to V first forces either coefficient pair to sum to zero, since identity and interchange are independent there. The remaining map has form (1−σ)(a+bτ). On the 3-torsion, 1−σ has image V, and (1−σ)τ=−τ(1−σ) there. Thus a−bτ must vanish on V, forcing a=b=0. This proves independence, and rules out any rational combination defining an endomorphism with a 3-divisible denominator after cancellation: multiplying by the least common denominator would give a nontrivial relation on the 3-torsion. Hence all endomorphisms preserve V and act there in the span of identity and interchange.

In (1) equality of diagonal entries is now mandatory, since n is prime to 3. This excludes d≠0. The remaining matrix has rank one, and ruling it out requires an additional argument.

## 3. The étale cubic that rules out rank one

At d=0, put Zᵢ=[z−i] for i=0,1,h. We have Z₀=Z₁+Zₕ. Equation (1) implies

    ε=+1:   Zₕ=0,    Z₀=Z₁=−f*U₁,
    ε=−1:   Z₁=0,    Z₀=Zₕ=−f*Uₕ.                    (2)

In particular g lifts to G:Y→D where π:D→B adjoins a cube root of the function z−j, j=h or 1 respectively. This cover is connected and étale of degree three by the independent unramified classes, and D has genus four.

**Claim.** Every homomorphism Jac(B)→Jac(D) has image in A=π*Jac(B).

To verify the claim, view D→P¹_z as the elementary abelian cover given by the radical of B and z−j. The two other nontrivial cyclic quotients, apart from B and the rational quotient adjoining just the second radical, correspond to product and ratio of the radicals. Multiplication gives a rational quotient. The ratio gives a genus-two quotient B′ with positive exponents at 0,j and negative ones at the remaining two labels. On sending 0,j and the remaining finite label to 0,∞,1, this is B with parameter 1−h when j=h and (h−1)/h when j=1. Pullbacks from B and B′ span Jac(D) up to isogeny: the subspaces on differentials have disjoint nontrivial characters and dimensions adding to four. At h=1 both elliptic constituents of Jac(B′) have poles of j, whereas both constituents of Jac(B) have finite j. Thus there are no nonzero homomorphisms between the two genus-two Jacobians. Indeed an elliptic isogeny of fixed degree cannot change bounded j into unbounded j at a puncture. One may take period bases in a compact portion of the upper half-plane for curves of bounded j, then use the finitely many sublattices of that index to get bounded target j as well. This argument survives any finite base change. The claim follows.

Write P:Jac(B)→A for π* with restricted codomain. Its kernel is generated by the class [z−j] in V. This follows from π_*O_D being the sum of the three powers of the corresponding order-three line bundle. A degree-zero line bundle whose pullback is trivial must have a nonzero section after twisting by one of these powers. Consequently 1−σ=R P for some homomorphism R:A→Jac(B). As π_* P=[3], surjectivity of P gives the integral formula

    π_*|A = (1−σ²) R.

By the claim, G_* f* has image in A. Hence g_* f* factors on the left through 1−σ². Taking polarized adjoints shows **f_*g* vanishes on V**, since the adjoint of 1−σ² is 1−σ. This contradicts (1) at d=0. The proposition follows.

More generally the same proof shows that if g*V lies in f*V, the associated matrix is either zero or one of ±identity, ±interchange. Indeed the only nonzero singular matrices in their span are the rank-one matrices excluded by the two cubic lifts of (2), up to an overall sign.

## 4. Scope

The result is in characteristic zero for the generic geometric parameter, and does not conclude anything about individual number-field parameters. It imposes no bound on the degree, genus or ramification of Y except the degree being prime to three. It uses only the three functions on a point and so remains valid whether or not an auxiliary elliptic twist simultaneously realizes p and q. It gives no obstruction to higher-divisor Kummer lifts, to changing the baseline by arbitrary branch torsion, or to a point with nonzero middle coordinate.

The companion [multisection.md](multisection.md) proves that a general Picard divisor **does** suffice simultaneously with the scalar tests over an extension of degree at most two of the same geometric field, by a different construction.

The arithmetic [descent.md](descent.md) proves that the cyclic-quartic ordering configurations of notes/fano-scalar-ordering.md give infinitely many distinct smooth cubic surfaces over Q and computes the line group and residual signs. The exact test and its output are in ordering.py and ordering.txt. Rational points are not inferred.

The local continuation is [tame.md](tame.md), [central.md](central.md), [wild.md](wild.md). It proves a genuine obstruction to arithmetic descent of the generic cubic at 19, an exact tame criterion on this ordered family, the central character at three, and a wild local solution. In particular infinitely many of the realized geometric classes have Brauer–Manin families. These statements do not supply global rational points.

The further [determinant.md](determinant.md) treats the original scalar H₃/Q case with lengths (2,2b). It gives a tame local test, including the repeated and unramified cases, and a restriction on rank at three when all noncentral tame roots are distinct.

Finally [density.md](density.md) gives Zariski density in the ordered two-dimensional parameter space both for arithmetic realizations with Brauer–Manin families and for those lacking points over Q₁₉. The independent local extension [wild-general.md](wild-general.md) treats arbitrary ramification and distant pairs with cube differences.
