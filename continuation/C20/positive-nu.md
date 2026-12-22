# C20. A two-sign comparison for the isolated positive quartic

This is a separate, stronger route for the examples of [positive-pair.md](positive-pair.md) §6, suggested by C23. It uses the proposed [C23/nu.md](../C23/nu.md) §§1–6, with the manuscript's cubic norm-prime assertion normprimes:product and the finiteness of the three-primary Tate–Shafarevich groups of the elliptic curves and threefolds used over number fields. It does **not** use the ordinary Schinzel assumption of positive-pair.md. We give the local arithmetic, index and graph arguments here. The terminal input is identified explicitly, and the conclusion is conditional on that input.

## 1. Scope

Let X be a cubic from [descent.md](descent.md) §§1,3 with the parameter notation of [wild-isolated.md](wild-isolated.md), the same Galois hypotheses, geometric simplicity and independent movements. Put k₁=Q(z), the real quadratic label field, and F=k₁(Y,ζ) the ordering field. Suppose

* 3 splits in k₁, v₃(w)=2h−1>0 and |v₃(s)|=h. At the place v₃(s)=h assume d=(s/c)³≡1 modulo three.
* The local criterion in [tame.md](tame.md) holds at every ordered tame collision with ramified movement.
* Some rational prime p≡−1 modulo three splits in the cyclic quartic Q(z,Y) and has noncentral tame inertia in the ordered field.

Then the comparison gives X(Q) nonempty under the cited inputs. These hypotheses occur on a Zariski-dense set of the ordered parameters already for h=2 and p=17 by positive-pair.md §6. The local criterion at p itself is automatic because the scalar Fermat Frobenius over the quadratic residue field is real. We allow additional soluble tame collisions.

The point of retaining two signs is that a **single original** p-adic completion contributes (+1,+2) to the scalar and mixed dimension formulas. Retaining only the Sylow base loses this option by the exact equality of [positive-index.md](positive-index.md).

## 2. The signs and normalizations

Write χ for cyclotomic sign, κ for the quadratic character of k₁(Y)/k₁ and ν=χκ. Over k₁ the nonidentity label action is γ²=(12)(34), with ε=δ=1 and R=R′=−I in descent.md. The graded modules of the first fivefold kernel in bottom, middle, top order are therefore ν²,1,ν², with exponents denoting numbers of copies. The joint image with χ is

    (H₃ ⋊ ⟨s₀⟩) × ⟨χ⟩,

where s₀ negates the two movement coordinates and fixes the center, detected by ν. Indeed over F the full H₃ occurs, the image on the graded pieces has order two, and a lift of its nontrivial element can be made an involution by taking its odd part. Its action on the center is the determinant on the quotient. The two signs are independent over k₁. In particular the movement r=(α,β)ᵗ has two independent entries with coefficient ν. Take a complement so these crossed homomorphisms vanish on s₀.

Use the common graph conventions of scalarassembly.tex. The two elliptic first kernels in grades A,B have characters ν,χν and the mixed kernels in grades B,A are χ⊕ν², 1⊕(χν)². Indeed multiplication by λ on the graph projections sends the mixed middle to λ times the old middle, while preserving the plane signs. The factors over F have the original positive digits of multisection.md, with zero opposition because d and x(y−1) are cubes. The new sign multiplies both planes by the same scalar, preserving the compressed block. The ordinary middle kernel supplies the sole global mixed B torsion row. In the ordered basis the plane metric is a common scalar and the marked matrix J is skew invertible. The marked plane is Jr. Choosing a compatible origin on the involution by averaging gives the signed cocycle and the middle primitive as in C23/nu.md.

The normalized Fermat coefficient descends to k₁ as a reference for common twists: on the mixed equation the leading d² is a cube in F, and all descent phases are deck phases up to the fixed sign. On the definite pair the descent is the indicated scalar quadratic twist by descent.md. In particular the positive representation of the reference scalar is the Fermat one. In the first-division model of C23/nu.md this corresponds to D₀ in the square class −3d_ν (equivalently the κ class), since the geometric kernel generator has character χν. A change of common scalar runs through every cube class over k₁ and every enlarged working field. Thus the local coefficients C below can be used on both equations. On a sign extension a cube class over the base has a unique restriction, detected there by norm because the extension degree divides four.

## 3. Three-adic comparisons on split signs

At the two completions of k₁ use the respective orientations of x,y and the isolated axis of wild-isolated.md. The sign-splitting extension is H=Q₃(λ,i), with λ²=−3 and i²=−1. Use both signs split at **every** chosen place over three. We require only the following two types.

1. For h≥2 take H with C=λ, represented by 9. For h=1 take its unramified cubic extension H' with the same C. This gives a coupled direction along the axis supporting r. The scalar condition S is the full σ-invariant space in cube classes where σ negates λ and fixes the entire unramified subfield. We have FD⊂Π, Ξ⊂FD in the notation of middlegraph, and the cost of Sr on the middle modulo the pure middle is nonzero precisely when uᵗSu≠0 for the selected coordinate direction u. Here D=S in split coordinates.
2. Take H with C=4. The local mixed condition is precisely three scalar copies.

For h≥2 these assertions and the actual marking are proved in positive-pair.md §2. We detail the checks at h=1 to avoid any use of an assumed central vanishing. The lowest relative depth n−3 in the computation there is now three, with n=6h, so the leading term can be unramified nontrivial.

For type 1 over H', the proof of positive-pair.md §2.1 has the same formulas over the residue field of degree f=6. The invariant cube classes have dimension f+1 and are spanned by the valuation and grade two. The small scalar solutions supply all f grade-two directions. In the mixed pair the two limiting rows and the f small rows are still independent. The f rows from infinity have independent first-grade images on either coordinate since 1−2ā≠0. Thus the full dimension 2+2f is obtained. The pure generator on the coupled plane axis still has nonzero valuation, so q=[x/(x−1)] is not pure. The middle projection with scalar plane is S. The component on the isolated axis is exactly S by positive-index.md §1 on every extension. The costs and inclusions follow as stated.

For the actual comparisons take scalar points for the top q already over H, as in positive-pair.md §2.3, with individual factor classes in the span of q and [C]. In the type 1 argument both the ratios in central.md (1) and the possible first discrepancies at depth three in the external-to-internal evaluation lie in the unramified cube line over H: the relevant near-one roots already lie in H. Indeed all the points used for these valuations lie in H, and each near-one root is taken on the branch congruent to one to depth at least four. Thus these classes die over H'. The external-to-external variation has depth ≥4 even before the unramified extension. The same proof on the kernel of q and [C] over H' applies. Averaging with σ alone again gives the required bottom entries because the σ-invariant cube classes are precisely S. The line image on H' is cyclic.

For type 2 on H write n₀ for the unramified character. The same calculations apply on the kernel of q,[C],n₀. Consequently the second-plane discrepancies lie in their span, entirely in S₄=U₂. The lift by f in wild-movement.md §2 therefore exists. After subtraction, the residual middle belongs modulo q to the span of [C],n₀. As in positive-pair.md §2.3 averaging eliminates [C]. Correct any remaining n₀ middle using the first pure n₀ row of the mixed factor, present by §2.2 there. More explicitly take a point D₁ giving that row and lift λ(D₁,0) through f. The first top is zero and the middle equals n₀ modulo q,[C], by the graph projection and the first-digit coboundaries. Averaging retains n₀ and kills [C], since n₀ in additive coordinates is invariant under both σ and κ. The q ambiguity is a coboundary modulo the bottom. The final bottom again uses just q after the two sign projections. This proves the comparison.

For the old sum middlestart:sum, at the type 2 sites when h=1 the restriction of the line group is contained in a cyclic movement with a possible additional unramified center, by wild-isolated.md §1. Equivalently it is killed by q,n₀. The cyclic proof of middlestart:unram applies with an extra multiple of n₀ in the primitive z_ab. Its invariant against τ vanishes since [4] is a unit. All other wild sites have the noncentral cyclic calculation of that lemma. In particular every wild contribution vanishes individually.

## 4. The nonsplit tame calculation

Distinguish one place of k₁ over p. Its completion is Q_p, with χ=ν the unramified quadratic character. The sign-splitting field K is the unramified quadratic. Both Y and the four labels are already over Q_p. Over K we have the cyclic movement of tame.md §2, with order-three inertia and scalar Frobenius −p. Indeed over the prime field the Fermat elliptic has trace zero by bijectivity of the cube map, and squaring Frobenius gives −p. All units of Q_p are cubes as p≡−1 mod 3, including at p=2. A Frobenius lift over K fixing a cube root of p therefore fixes the two radicals of the colliding factors. Use the tame comparison of that lemma with C=p or p⁻¹, scalar inertia nontrivial and adjusted Frobenius digit zero. The obstruction Δ is zero. The actual first marking descends by restriction and corestriction to Q_p since the common coefficient descends. Thus there is a local comparison to any needed precision over the original completion.

Here is the first-space calculation over Q_p. Over K, in unramified and ramified coordinates respectively, the scalar condition is the ramified line and the mixed B condition is

    (ker A ⊕ 0) + (0 ⊕ im A),

where A is the twisted inertia first digit of middledirections:coupled. The normalized inertia has three distinct eigenvalues 1,ζ,ζ² by the two-tail description in tame.md. Thus rank A=2 and im A is the graph of a middle functional over the two plane coordinates. For u the noncentral inertia direction (one of the two diagonals) the cost on Sr is proportional to uᵗSu, with a nonzero constant.

All three B coordinates and the scalar A coordinate have the same quadratic character on Q_p. Restriction of degree-one classes selects exactly the ramified line on each coordinate. In fact over K the nontrivial quadratic element fixes the unramified reading and negates the inertia reading by the tame relation. In these coordinates a Frobenius for K can be taken to be the square of a Frobenius of Q_p fixing the radical of p, so there is no mixed change of the two readings. The coefficient sign reverses these eigenvalues. Consequently the two descended first images have dimensions one and two. Both first kernel invariant dimensions are zero. We have obtained

    d_v(E)=+1,       d_v(P)=+2,        FD=Π,      Ξ⊂FD

and the indicated diagonal cost. Orthogonality and Kummer descent here may equally be checked after restriction and averaging over the quadratic sign group.

As the other summand of a total degree-four local algebra over this place take Q_p(∛p). The normalized mixed factor has good reduction because all nontrivial inertia on its rational Tate space was killed, as seen over the unramified sign extension. The movement dies there, since the two radicals are present over the sign extension. With C=1 the local indices vanish, both first conditions are unramified direct sums, and the comparison is the good unramified one. For both summands the old invariant sum vanishes after restriction to K by the noncentral cyclic or unramified calculation. Restriction detects the invariant over the base.

## 5. Field, indices and first scalar

Take a totally imaginary working field k of degree four over k₁ for h≥2 and degree sixteen over k₁ for h=1. Require disjointness from the joint Galois data by imposing total ramification at a further unramified place, and use approximation on polynomial coefficients as in tamebalance:indices. The degree over Q is prime to three. Arrange these completions.

* At each place over three take H with C=λ for h≥2, and H' with C=λ together with H with C=4 for h=1.
* At the distinguished place over p take the degree-four algebra of §4, and in degree sixteen fill the remaining degree by copies of the quadratic K with the split comparison of tame.md §2.
* At all other old places away from three take the full sign algebra F over k₁, repeated four times in degree sixteen. This includes the other place over p. On all these split completions with noncentral tame inertia use the ramified scalar and adjusted Frobenius of tame.md §2. The local criterion gives the actual comparisons. At all remaining split completions use C=1, with unramified comparisons by tame.md §4. The real embeddings of k₁ use only complex extensions.

The other place above p has the perpendicular direction because γ rotates the two axes, and the place in §4 gives its original direction. Thus along with either wild coupled copy there are three distinct directions for the costs. At a split tame toric cluster the argument of positive-pair.md §3 gives FD⊂Π and Ξ⊂FD even if the first condition differs from the full unramified sum. At all split tame places the numerical local indices are zero. All old Brauer contributions vanish individually by §§3–4, by unramifiedness or by middlestart:unram. At toric places the potentially central contribution is zero since r=τ=0.

Compute the two differences in the order A_E minus B_E, and B_P minus A_P. Their constant terms are 0,−1 respectively by the global invariant kernels in §2. The split places above three cancel the complex contributions, coordinate by coordinate. At this point only §4 contributes otherwise. Thus the initial differences are

    (0,−1) + (1,2) = (1,1).

Add one fresh good place with χ=ν=− and line image a pure involution, using uniformizer scalar. Chebotarev applies by the group of §2. The marking can be taken zero on this order-two decomposition image. Over its unramified quadratic sign extension the first conditions are direct ramified lines by division of the first-kernel points, with no movement or opposition. All these lines survive descent as in §4, contributing (+1,+3). We now have

    d_E=2,         d_P=4.

The finitely many good class-group auxiliaries for both signs and their compositum may be included with good unramified conditions. Enlarge the old set for all original bad data first, with the above local choices, and make the stated fresh choices on the resulting field. Realize one global scalar with these local classes, permitting a further fresh ramified scalar at a good place splitting both signs and lines. As in middlestart the tests for its χ-coefficient are the unrestricted ordinary additive characters away from the old set. The joint line and sign group has no quotient of order three, since the two movements are negated by s₀ and the center is a commutator. Hence every ordinary additive functional can be read on the common kernel and the extra prime pays it by Chebotarev. Its local conditions are direct sums. These additions do not affect either difference or any old invariant sum.

## 6. Independent first-space graphs

Denote by U the recorded local ν group and by V the recorded local χ group. Write Hν⊂U and Hχ⊂V for the two relaxed global images, with dual images Hν^⊥,Hχ^⊥. On the scalar side use D⊂U for the additive-grade local conditions. On the mixed B side write

    L ⊂ V⊕(F₂⊗U),     E₀=L∩V,      T=π_V L,
    Π=π_plane L,        Ξ=L∩(F₂⊗U),     G=π_V(L∩(V⊕F₂D)),

where F₂ denotes the two-dimensional plane over the field of three elements and F₂D its tensor product with D. All old places satisfy

    Ξ ⊂ F₂D ⊂ Π.

This follows from §§3–5. At the additional good unramified places it is just the direct sum of the unramified conditions, even when local signs do not split. In particular τ∈G by middle kernel division. Write R=span(α,β)⊂D, and set e=dim E₀, g=dim G/E₀, a=dim Π/F₂D. Projection induces an isomorphism

    Π/F₂D → T/G

by the inclusions. We have dim T=e+g+a and dim L=e+2 dim D+a.

Local duality and the scalar index d_E=2 give

    dim Hν = dim U−dim D+2.

Choose Hν=R⊕W with W any complement to D in U. Then Hν∩D=R and Hν^⊥∩D^⊥=0. The mixed dimension formula is

    4 = dim L + dim Hχ + 2 dim Hν − dim V − 2 dim U.

It follows that dim Hχ=dim V−e−a. Choose Hχ to be the sum of a complement of T in V and a lift of the full G/E₀ in G. Take the lift to contain τ, possible since τ has a nonzero image there by the tame or wild costs. These two graphs are attained simultaneously by C23/nu.md §1 keeping R and τ. There is no nonzero opposition character to retain. The hypotheses for that selection hold by the independent signs, the class-group enlargement and the joint line action of §2. All auxiliary sites used in choosing the graphs have direct conditions and are eliminated before recording the displayed images.

A mixed B first row has its middle in Hχ∩T, hence in G. Its plane therefore lies in F₂D, so in F₂R. Conversely every plane Sr with S a two-by-two matrix is attainable, by the chosen lift of G/E₀. Its middle is unique since Hχ∩E₀=0. The kernel of the middle cost on matrices is exactly the skew line. Indeed the two perpendicular diagonals impose the two equations S₁₁+S₂₂=0 and S₁₂+S₂₁=0. Either coupled wild axis imposes the vanishing of its diagonal entry. Conversely the skew row is locally pure by the actual marking. Thus the scalar and mixed first groups are precisely

    A_E=R,       B_E=0,
    A_P=0,       B_P=⟨t_e, (0,Jr), R₁, R₂⟩.

Here t_e is the torsion row, and R₁,R₂ are any two complementary matrix rows. Their middle components are independent modulo τ by the cost calculation. The A_P assertion follows from d_P=4. This is configuration (5) of C23/nu.md.

## 7. Terminal hypotheses and conclusion

The third-letter tests of middlelocal:test have middle μ in Hχ^⊥∩E₀^⊥. On the recorded coordinates this equals Hχ^⊥∩G^⊥ by construction since Hχ surjects onto G/E₀. At eliminated direct places the condition on μ is the corresponding middle annihilator. Thus every test is a sum of one with zero middle and one with scalar-dual plane entries, by the annihilator argument of middlelocal.tex:141–146. The former tests vanish since F₂D⊂Π and the third scalar differences over fixed second letters are scalar Kummers. This statement requires no exceptional ordering. The latter tests are exactly the zero-row type of C23/nu.md §6.

For clarity, there is one additional sign check at the distinguished p-adic completion. In the first equation of C23/nu.md (7), the coefficient of μ∪r is ν, which here equals the local cyclotomic sign. One cannot assume degree two vanishes. In this example G is the entire local χ group by §4, so μ is zero there. The same holds at the fresh negative increment. At all original split places the usual dual torsion calculation of middlelocal:kernel applies. The class-group enlargement and all auxiliary direct places with nonsplit ν have zero movement after restriction to the sign field or unramified local conditions. Thus there is no local obstruction in this first equation. The correction of its solutions in the second equation uses B_E=0 as in C23/nu.md. The global zero-row controls apply regardless of the dimension a of the extra local plane projection.

Apply C23/nu.md §§2–6 on the field k with both signs retained, including the preliminary adjustment, the nonnormal trace-zero plane, the two terminal primes and the additional middle tests. The zero old sums were checked in §§3–5 using the actual local comparisons. The two complementary middle readings are independent modulo τ. Thus the primary entry between R₁,R₂ is free by §5 of that note. The class on the marked plane has the prescribed local lower data and the third tests of the preceding paragraph. The commutator controls in §6 fix these tests on the same quotient before the single application of normprimes:product. The resulting scalar gives both genuine first classes, and the matched three-letter lift is genuine up to a final B_P row by the stated finiteness and alternating argument in §5. Every such row has matrix plane Sr, so its final plane shift is a genuine scalar shift.

Finally the two genuine Tate lifts satisfy the same graph congruences as in scalarassembly.tex. The matrix J remains equivariant on the planes since the extra sign is scalar on both. Inverting the graph projection gives the integral Kummer of the marking by the same torsion-free quotient argument, then a point over k by the Fano criterion. Its degree over Q is prime to three, giving a rational point by the manuscript's degree descent.

**Scope of the reduction.** The new part is the odd index change at an unextended nonsplit tame collision, and the first-space calculation for the cyclic quartic. Nothing here proves the manuscript's analytic input, the proposed arithmetic supplement of C23 or the finiteness conjecture. The calculation does not yet cover the same isolated residue with no such tame prime.
