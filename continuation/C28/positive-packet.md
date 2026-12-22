# C28. The fourfold comparison for positive short norm

Use [packet.md §§1–2](packet.md) for the scalar H₃ branch of unequal lengths (2,2b), now with u_f≡+1. The signs, integral graph and genuine elliptic inclusion and projection are unchanged. We do not assume a polarized six-label realization for this packet. The distinction matters because the normalized residual determinant of M is now +1.

## 1. All local choices away from three

The profiles, availability of actual comparisons and zero symmetric discrepancy on L∩(*⊕FD) from [packet.md §§4,6](packet.md) hold with exactly the same tables. Here are the changes in the proof. The repeated-root and unramified lifting arguments are those of [C20, determinant.md §§5–6](../C20/determinant.md), which we detail to specify the scalar choices. No global principalization is used.

### 1.1. Noncentral ramification

Use a positive completion at a tame prime with ramified line image, including the indicated tangent and sign algebras. Its line image is cyclic of order three by inertiadefinite:pair, with generator I from inertia. Choose arithmetic Frobenius Φ trivial on lines. Write α₀=α(I), β₀=β(I), and use the normalized dual coordinates of [C23, packet.md §1](../C23/packet.md), with g=u_f/u_e=−1 and c=(−1)ᵇu_g/u_e modulo λ. Then α₀ is nonzero by the short-axis inertia argument of result.md §7, independent of the sign. The normalized first inertia digit on M is

    N = ( ρ(I)     −α₀     −β₀     0 )
        ( α₀         0       0     0 )
        ( 0          0       0     0 )
        ( −β₀/c      0       0     0 ).

The characteristic polynomial on the two moving directions is X²−ρ(I)X+α₀². The quasi-unipotence argument as in packet.md §4 puts its roots in F₃. They must coincide at some a≠0, with ρ(I)=2a. On the mixed threefold there is a fixed line and a repeated primitive eigenvalue ξ with (ξ−1)/λ≡a. The two-dimensional ξ-primary part has a nontrivial Jordan block: the restriction of the first digit is not scalar, as is seen on the span of e and N e−ρ(I)e. The primary projector is integral since the two eigenvalues of the divided difference differ by a unit.

In the Fermat normalization Φ acts by π_E on the whole rational fixed space of I in the original fivefold. Indeed it acts so on the definite pair. On K′ its first off-diagonal is zero since the lines are trivial on Φ. Its only possible first digit ρ(Φ) vanishes by commutation with N: reduce the tame relation ΦIΦ⁻¹=I^q modulo λ³ and use q≡1 modulo three. Thus the actual Φ is one modulo λ² on K′. The fixed mixed line is the elliptic abelian quotient in semistable uniformization, since after killing ξ the torus and period spaces each have Eisenstein rank one with eigenvalue ξ. This follows equally by taking the image and coimage of the nonzero square-zero monodromy operator. The elliptic quotient has majority type by the Lie calculation of packet.md §7.1, so its character over this positive local field is π_E times a sixth root of unity. Here π_E denotes the local Fermat character, unramified away from three. The sixth root must be one on Φ, since the actual Φ is trivial modulo λ² on a primitive generator of the fixed line in K′. This proves the assertion, including after the prescribed local base changes that retain ramification.

Let η be the fivefold mark. It has top proportional to Jr on the residual graph. The reduction of I−1 on this graph has rank two and square rank one, by the middlefour.tex formula. It kills η(I) after a possible coboundary: the square already kills it by skewness, and the intersection of the image with the kernel is the image of the square. The integral fixed lattice on the fivefold is saturated of rank three and hence reduces onto this kernel. Take a fixed lift x₀ of the adjusted η(I). For either nontrivial twist on I, with value ξ₀ and value one on Φ, use the torsion representative

    Y=x₀/(λ(ξ₀−1))   modulo the fivefold lattice.

Then (ξ₀ I−1)Y=x₀/λ, and (Φ−1)Y is integral by π_E≡1 modulo λ². Thus λY is a rational local torsion point with the desired marked Kummer. Taking the actual lift from this point supplies the higher comparisons. The invariant in middlestart:Brauer is zero before and after the change by cyclicity and scalar duality.

For the coupled choice take ξ₀=ξ⁻¹, so that the scalar first inertia digit t is −a. The first kernel division matrix on M is tI₄+N on inertia and zero on Φ. Its kernel is the isotropic line

    w₀=(1,α₀/a,0,−β₀/(ac)).

Its image is w₀^⊥ by self-adjointness. The actual inertia-fixed line of the twisted packet is the toric line in the Jordan summand and reduces to w₀. Hence the first Kummer image is

    w₀^⊥ D + w₀ (unramified line),

since division of first-kernel points gives the first summand and inversion of Φ−1 on the rational inertia-fixed line gives the second. Invertibility follows from finiteness of local three-primary torsion. The total dimension four exhausts the first space. In particular the middle and plane projections of w₀ are both nonzero, the plane projection has nonzero norm, and its direction is the dual of (α₀,β₀,0). All counts and the symmetric computation in packet.md §§4,6 follow exactly as written there. The other twist has invertible inertia division matrix, so gives full D on all four coordinates if needed.

### 1.2. Unramified lines

The primitive nontrivial inertia eigenline when ρ ramifies and the movement does not is handled as in packet.md §4. Its proof uses only the unit norm of e. For purely unipotent inertia the divisibility N_un∈λ³ on M remains valid by skew-adjointness of a possible second digit. Its primitive toric vector w is still perpendicular to V, since it lies on the mixed factor. At nonsplit places it reduces to V: the line is stable under the negative involution and e is anisotropic, so it reduces into the plane. The intersection of the plane with V^⊥ is ⟨f,V⟩, whose only isotropic line is V. Thus the nonsplit table of packet.md §4 is unchanged.

At split places with unipotent inertia, scalar unramified and nonzero monodromy the reduction of w need not be V. The unramified scalar first digit τ can be chosen nonzero with θ≠1 on the period quotient: there are two nonzero choices and at most one forbidden value. Then the unramified two-letter proof of packet.md §4 still applies. To see the original fivefold marked lift for this change, let n be the primitive toric generator on that fivefold. Its reduction belongs to the bottom because it is isotropic in the perpendicular of the definite bottom. The reduction of the marked value η(Φ) pairs trivially with n. Here is the verification from C20. For r(Φ)=0 this is immediate. Otherwise choose a maximal integer j with n≡v modulo λʲ for v in the integral definite pair. It is positive and finite because the pair is closed and its rational span does not contain n. Put x=(n−v)/λʲ. Then x is perpendicular to n, its reduction lies outside the bottom, and (Φ−π_E)x lies on the n line by scalarity on v. If x has nonzero top p on reduction, that top annihilates both n and r(Φ), the latter by reading the middle coordinate. Otherwise it has nonzero middle, and the reduced difference is a nonzero multiple of r(Φ). Either way n reduces to a multiple of r(Φ), as required by skewness of J.

Lift η(Φ) to the fixed lattice n^⊥ and invert the newly twisted Φ−1 on its rational span, using local finiteness as in §1.1. This gives the true unramified comparison. These changes preserve the local invariants by the central and cyclic formulas in middlestart:unram, and no new extension is needed. All remaining cases with unramified movement follow the proof of packet.md §4. This finishes the away-from-three comparison with positive short sign.

The wild calculation and simultaneous global selection are separate.

## 2. Isolated long pair in the principal model

Here use the Picard principal model over K=Q₃(ζ) of [result.md §§1–2](result.md), including its specified metric. Write v(λ)=1, δ=x−y, and

    d = v(δ)−max{v(y),v(y−1)}.

Take any finite H/K, extending v, and any common twist of coefficient class C over H. Write 𝒟=𝒟(C) for the full first scalar Kummer condition of z³=c t(t−1) over H, [c]=C. The claims in this section are over H before projection to any signs.

* If d≥4, the first condition on K′ contains g𝒟 and on projection to g equals 𝒟.
* If d≥5, for **each actual scalar Kummer cocycle** c₀ one can find an actual Kummer z on K′ such that

      z ≡ g a mod λ,            z_g ≡ c₀ mod λ²,               (A)

  where a is the first coefficient of c₀. With fixed residual coordinates, a representative can be chosen with

      (z_e,z_f)/λ ≡ (k_e,k_f) a + (u_e',u_f') mod λ,           (B)

  for constants k_e,k_f in F₃ and characters u_e',u_f' unramified at d=6 and zero at d≥7. At d=5 we make no claim about these two errors.
* Thus **when b=2** and d≥5 the full projected packet condition on U is exactly 𝒟. This equality holds in each sign when the local data have the sign action. At d≥7 one can simultaneously prescribe the first e,f components of a lift of U a by the fixed multiples in (B). In the nonsplit B grade averaging kills the e component then. It also kills the e component at d=6, since the unramified unit line has negative Kummer sign. This conclusion concerns e,f,U only. There can be a V correction outside 𝒟.

To prove the first two claims take T=y+δt. For integral t the exterior factors T/y and (T−1)/(y−1) are cubes, since they are one through depth greater than three. Since δ is a cube, the Picard model has the same point condition as the elliptic curve and its first differences are the corresponding pure g evaluations up to a fixed choice of sign on the elliptic generator. Integral points off the labels suffice. Indeed points near zero and near one give the coefficient class and the zero class on [t], inversion changes the sign of [t] and preserves the equation modulo cubes, and every elliptic divisor class is represented by a point minus infinity, as in paper/scalarplane.tex. This proves the inclusion. The projection equality follows by local self-duality and the nonzero norm of g.

For (A) use the cochains of paper/scalarkummer.tex, Lemma scalarkummer:cochains. In its sum for Bᵢ, for i=x,y the intra-pair terms agree literally with the elliptic terms since δ is a cube and the two normalized arguments use the same roots. The roots for points on the Picard curve are obtained by multiplying the two elliptic roots by a fixed cube root of δ, and taking the exterior roots compatibly with the point lift. In particular all choices of exterior roots below can be made first. In cross terms with j=0,1 the character aⱼ is lᵢⱼ, constant on all sections, and lₓⱼ=lᵧⱼ. Use

    Xⱼ(t)=(1+δt/(y−j))^(1/3),    bₓ=1, bᵧ=0,

with roots near one. Take roots of y−j once and for all and use them times Xⱼ(t) and Xⱼ(bᵢ) in the numerator and denominator respectively. Thus Dⱼᵢ is the character of V(Xⱼ(t)/Xⱼ(bᵢ)), where V(X)=(1−ζX)/(1−ζ²X).

For X,Y each one to depth m=d−2≥3 the unit

    V(XY)V(1)/(V(X)V(Y))

differs from one to depth at least 3m−3. Indeed the cross-multiplied difference in the numerator is up to sign (ζ−ζ²)(X−1)(Y−1)(XY−1), and the denominator has depth four. Consequently the variation of Dⱼᵢ between any two integral points is independent of the inner label i. The variation for the reversed pair is its negative up to a fixed linear combination of the first differences. In detail Dᵢⱼ+Dⱼᵢ+(aᵢ−lᵢⱼ)(aⱼ−lᵢⱼ) is a character on the arithmetic group of the base punctured at the two labels and infinity, by its differential. Its geometric part is a linear combination of aᵢ,aⱼ, hence it differs from such a combination by a constant character. The product term here vanishes on both sections. The two exterior contributions therefore disappear from the g reading on differences, up to a multiple of a.

For an exterior label j the first square is constant, as are all terms involving only exterior labels. The variation of the terms aᵢ lᵢⱼ summed over the two inner i is zero since lₓⱼ=lᵧⱼ and aₓ+aᵧ is fixed. The remaining Dⱼᵢ differences are characters of units one to depth at least m−1=d−3, by the determinant of V. This gives the error bounds of (B), since units of depth at least three give at most unramified classes in any H. The e and f readings use only the exterior components of the projected sum-zero vector, hence only these two errors and linear terms: on differences the sum of all four unprojected B coordinates is itself linear in the first differences. For this last assertion add the cochain formulas, pair the reversed terms as above, and use

    Σ aᵢ²/2 + Σ_{i<j} aᵢaⱼ = (Σ aᵢ)²/2,

which is constant. A change of lift of the residual basis on the Tate modules also adds only linear terms in a, since multiplication by λ identifies the two layers in both models. Cochain representatives can be chosen as specified by lifting any necessary coboundary.

Taking sums of section differences proves (A) first for some scalar lift of a up to a multiple of a in its second coordinate. This multiple is removable by adding λ times a Picard Kummer with first coordinate a g. For a specified scalar lift c₀ the difference from the chosen scalar lift is λ times a genuine Kummer by saturation, and its first coefficient after division lies in 𝒟. A further λ multiple of a pure-first g Kummer removes that difference modulo λ², without changing (B).

Finally if b=2 the element (z+c₀G)/λ in the rational Tate sum is integral on M, with respective coordinates

    (z_e/λ, z_f/λ, z_g, (c₀−z_g)/λ²).

It is Kummer by saturation, exactly as in [packet.md §2](packet.md), since multiplication by three clears the lattice denominator of the map. This proves all the assertions, using π for the reverse inclusion. The construction uses actual cocycles before the sign projections. For an additive a the retained middle must have the other sign, and an unramified character in cube-class coordinates has the same sign as a. This proves the assertions on averaging.


## 3. Separation at gap seven

Retain b=2, and assume at least one of α and ρ is nonzero over K. Suppose d≥7 in §2. Then there is a **single** change of coordinates

    U'=U+k f+l V,       f'=f+n V,      V'=V

preserving the residual form, valid at all finite extensions H/K and twists C, with the following properties.

* The long movement β'=β+kα vanishes over K, in the notation of [C23, packet.md §1](../C23/packet.md).
* Write S=H*/H*³. The full first Kummer condition on M over H is the orthogonal direct sum (for the coefficient axes) of a condition on e,f' and

      { U' a + V b : a∈𝒟,  b mod 𝒟 = T_C a }.                 (D)

  Here T_C:𝒟→S/𝒟 is linear, kills C and is symmetric under the identification S/𝒟=𝒟* by the Hilbert symbol. The e,f' condition is the e,f summand of the first Kummer condition on K′.
* At H=K or its unramified quadratic extension, if C is the restriction of an invariant class over K, then T_C=0. At a nonsplit auxiliary place killing the lines, (D) can have a nonzero defect, but it contributes **equal** dimensions to h and z₀, never a vertical kernel, and gives a bijection on its part of the fixed map −C of [C23, packet.md §2](../C23/packet.md).

Here are the details. The constants k_e,k_f of (B) can be fixed independently of H and C. In the cochain convention of paper/scalarkummer.tex they arise only from the geometric part of the two-factor reversal and from the identification of the geometric Tate layers. Both are fixed already over the algebraic closure of K. More explicitly the geometric quotient in the proof of scalarkummer:cochains uses the subgroup of the punctured base with sum of the geometric linear-factor characters zero, independent of the coefficient. Changing that coefficient scales only the ordinate, so we can transport the identification by the corresponding cube root; changing this root acts by the deck and changes the second layer by a common multiple of the first, with zero e,f components here. Roots of fixed label differences are held fixed, with the choices of §2. On the Tate side twisting all maps simultaneously gives the same lattices and the same geometric identifications. Thus for every H,C and a∈𝒟 we have a row on M of the form

    a (k_e e+k_f f+U)+V b(a).

Pair with the two actual kernel Kummers t_e and t_f of C23 over H=K, where τ=−C. Since τ∈𝒟, take a=τ and vary the coefficient arbitrarily. In C23's metric and movement convention the two equalities are

    τ ∪ (k_e ρ − k_f α − β) = 0,        τ ∪ k_e α = 0.

Nondegeneracy gives k_e=0 and β+k_f α=0, since the first character types ρ,α,β are respectively invariant, anti-invariant and anti-invariant and at least one of ρ,α is nonzero. Set k=k_f and choose the unique l,n making U' isotropic and f' perpendicular to it. Pairing against V𝒟 and the indicated rows already forces that the U',V projections of any local Kummer are as in (D). Indeed if the U' component is zero, the V component must annihilate 𝒟, so belongs to 𝒟. This also proves uniqueness of T_C and separation from e,f'. The orthogonality of two rows of (D) gives symmetry. The kernel division on U' gives U'τ by β'=0, proving T_C(C)=0.

To identify the e,f' summand, take any Kummer on K′ with pure e,f first coefficient. In M it has integral coordinates z_e,z_f,λ z_g,−z_g/λ since z_g is zero modulo λ. It is genuine by clearing three and saturation. Now remove its V component in the primed basis by (D). This proves the inclusion of the stated summand, and equality follows from dimension and §2.

For H=K the full 𝒟 has dimension two. If C is invariant the map T_C commutes with the sign on cube classes since U',V have identical signs. The symbol pairs only opposite signs and, if C≠0, T_C kills the line of C. Hence its symmetric evaluation vanishes on a sign eigenbasis. For C=0 the whole 𝒟 is anti-invariant: the scalar Kummer has the two independent classes of [ζ] and the unramified line, as in [C13, packet.md §4.3](../C13/packet.md). Thus T_C vanishes also then. At the unramified quadratic extension the invariant summand of 𝒟 under that extension has dimension two by restriction and corestriction, and the remaining summand has dimension one. The same argument applies separately to each, since they are mutually orthogonal for the symbol and preserved by the sign (the two involutions of the biquadratic field commute). On the first summand one can equally use the restriction of (D) over K.

At a nonsplit place write D for the additive part of 𝒟. In the B grade (D) has projected and pure image modulo FD equal to V im(T_C|D), with the missing part U'(D/ker(T_C|D)). If the line characters vanish locally, passage to the global quotient by FR does not change this latter part. The fixed map there takes V T_C a to −U'a modulo the available D rows, an isomorphism, for any choice of splittings. These observations alone do not prove (7) of C23 if there are defects on both the f' and U' axes. For the order using α, a sufficient further hypothesis is f'D⊂Π at all sites. For the order using β' one needs U'D⊂Π (or the corresponding weaker global condition).


## 4. Completing the first separation for b=2

Assume now α or ρ nonzero over K and use either model of [positive-local.md](positive-local.md). The original local fields H are K and its unramified quadratic extension, and C is the given scalar class, **not assumed invariant** here. The auxiliary H is the odd-field sign completion of [short-donor.md](short-donor.md) chosen sufficiently large, with v_H(C)≡2 modulo three. Include the unramified cubic extension of K there. Use the long third-letter comparison of [C23, long.md §§1–6](../C23/long.md).

For a common residual change U'=U+k_f f+lV, f'=f+nV on all these sites, the **whole** first Kummer space on M is

    Y(e,f') ⊕ U'𝒟(C) ⊕ V𝒟(C),                                 (E)

where Y is the e,f first space on K′. For d≥7 the long movement β'=β+k_f α vanishes over K. At d=6 it is unramified, and if α vanishes it is nonzero. The following details explain the lower comparisons and uses of the depth-six boundary.

### 4.1. Common coordinates for the two curves

Use the normalized inner coordinate t of §2. In the auxiliary case write R for the six-label parameter with G at 0,∞ and t₃=1, and put t=1/(1−R). Then 0,∞ give 1,0 and the other three finite labels are bᵢ=1/(1−tᵢ), i=1,2,4. The f pair is b₁,b₂. Its difference is a cube by (2) of positive-local.md. Set

    T=(t−b₁)/(b₂−b₁),      y=−b₁/(b₂−b₁),    x=(1−b₁)/(b₂−b₁),
    z_*=(b₄−b₁)/(b₂−b₁).

Thus T=y+(x−y)t and f is again the pair 0,1. We have v(y)=v(y−1)=−k for the short gap k, the long gap is still d, and v(z_*)≤−k−6 by the other long isolation in positive-local.md §3. The ratio y/(y−1) has class α up to sign by (2) there. The only extra finite label is z_*. The first normalized inner equation is the same scalar c t(t−1) up to cubes, and the extra exterior factor is one on the integral samples modulo cubes, as in C23, long.md §6.

Use the comparison of §2 on this G pair. There are now three exterior labels instead of two, and projection to the sum-zero space on five finite labels. The identical argument works since the sum of the B coordinates is still linear on differences. For the rotated case G is in the actual span of g and the extra scalar E. Normalize g by the unit coefficient of g in G, and use the linear removal of E in C23, long.md §6. It is important that this uses a genuine completed scalar Kummer and the normalized Hermitian functional on G, with a unit coefficient on the true g. After this removal the e,f entries are unchanged except for a fixed unit scale. The second scalar adjustment on G is a fixed multiple of the first a, by the specific section-level comparison of §2.

At d=6 in either model the unramified error in the f reading of (B) is zero. Here is a direct check. In the t coordinate write j for an exterior label, of valuation at most −6. The variation of the two Dⱼᵢ terms in the raw Bⱼ coordinate has its depth-three part proportional to the residue of

    (t−t_*)/(λ⁶ j)

with the same constant for the two inner i and for each exterior j. This follows by expanding (1−t/j)^(1/3) at one to its first nonzero term and using the determinant of V, of logarithmic derivative depth −1 at one. The two exterior f labels have the same leading reciprocal at depth six: in the ordinary model this follows from k≥3, and in the six-label model from b₁,b₂ having reciprocals equal modulo depth nine by positive-local.md §2.3. The subtraction giving f therefore has no unramified error. In particular

    z_f/λ ≡ k_f a mod λ                                           (F)

for the section differences before any changes of the Kummer representatives, with a fixed coefficient. This also follows independently from the cyclic f-cover in [short-lift.md](short-lift.md). The e reading can have an unramified error.

### 4.2. Removing the errors

For d=6 at every original completion C is a unit class. Indeed at least one of α,β is nonzero unramified and stays so after a degree-two extension. This class and C belong to the same scalar first condition by the original tangent comparisons, hence pair trivially. A nonzero unramified character pairs nontrivially with exactly the classes of valuation nonzero modulo three. Thus C is a unit.

The e,f rows of the unramified line belong purely to the K′ first condition there. More generally every first evaluation is a unit class. In the normalized coordinates all pairwise distances have valuations divisible by three, the total coefficient has valuation divisible by three, and there is no triple edge by positive-local.md. The same holds over any extension. In the evaluation at a nonbranch point, if one factor has valuation nonzero modulo three, the other factors of that valuation are exactly the nearest set: an even closer factor would give a pairwise distance of that same forbidden valuation. The factors outside the set have valuations equal to fixed pairwise distances. The product equation then requires the nearest set to have size divisible by three, so exactly three, which is excluded. This proves the assertion for point differences. It suffices also for all first evaluations by norms of closed points and continuity at the branches, since there is a rational reference point and the leading coefficient at infinity has valuation divisible by three. By self-duality the pure unramified rows follow, including on each orthogonal summand. They transfer to pure e,f rows on M by pairing as in C23, long.md §5.

At the auxiliary completion with d=6 and nonunit C, every integral scalar parameter t on the curve reduces to zero or one, by the valuation of c t(t−1). The possible depth-three corrections on such differences are restrictions of unramified classes from K by the same leading formula as in §4.1, hence zero since the unramified cubic is in H. This argument uses actual parameters, not the false assertion that all depth-three units over H are cubes.

For completeness the constant k_e in (B) is zero also at d=6, even before taking signs. Use the torsion calculation of §3 over K with a=τ ranging now over **unit** classes. Here α and β are unramified and ρ is an invariant unit (possibly zero), by the distance formulas. Thus the e error, being unramified, pairs trivially with all τ and ρ. If ρ≠0, pairing with t_e gives k_e τ∪ρ=0 for every unit τ, so k_e=0 since ρ is invariant and the unit radical is unramified. If ρ=0, α≠0 and pairing with t_f gives k_e α∪τ=0 now for arbitrary τ, since the f error itself is zero by (F). This forces k_e=0 as well. These torsion calculations only use the lower two-letter comparison and can vary the local coefficient regardless of the initial C. The long tilt β'=β+k_f α is therefore unramified at d=6. At d≥7 the same constants and conclusion of §3 apply directly in both models.

The third-letter assertion of C23, long.md gives a V component in 𝒟(C) on the shortened row. At d=6 the original e errors are removable as just proved; on the donor they vanish before removal. Thus U'𝒟 occurs purely. The genuine inclusion supplies V𝒟. By orthogonality and the same integral map from K′ as in §3 this proves (E).


## 5. Assembly for positive short norm, b=2 and a nonzero local first digit

Here is the conditional conclusion. Assume all arithmetic inputs of [C23, packet.md](../C23/packet.md), including the supplied analytic hypotheses and the required finiteness of the three-primary Tate–Shafarevich groups for elliptic curves and threefolds over the constructed number fields. Use the full H₃ scalar hypotheses of [result.md §1](result.md), over Q, u_f≡+1, b=2, and suppose α or ρ is nonzero over K=Q₃(ζ). Either use the ordinary Picard principalization or the actual auxiliary principalization of [six-rank.md §1](six-rank.md). Then the local conditions of that packet matching are supplied by the following chain of arguments.

1. [positive-local.md](positive-local.md) gives the isolated long pair in each model. The original split fields in the tangent and sign algebra above three are K or its unramified quadratic extension. Keep the actual original comparisons there. This preserves all old invariants with the specified multiplicity. The away-from-three comparisons are §1 above.
2. By §4 and [C23, long.md](../C23/long.md) the first condition at three is (E). On the original fields the defects are confined to f′. The projection Π on that coordinate and the pure space Ξ there are orthogonal complements by self-duality of Y. Since 𝒟 is Lagrangian, h=z₀ on each original field. Every f′ component of the line characters is in Π: if α≠0 use t_e and the fact that β is a local multiple of α by §4, removing its V contribution; if α=0 use the marked row. Hence FR⊂Π on these sites. The original conditions away from three have h=z₀=0 and FR⊂Π by §1 and [packet.md §4](packet.md). In particular the global j of C23 is zero.
3. Use the supplementary field and coefficient of [short-donor.md](short-donor.md), after killing the constants of §4 and C23, long.md. Its line action is trivial and one takes the actual zero marked comparison there. Thus h≤z₀ globally by the donor calculation. The f projection on X is injective and φ:D/R→Z is onto in C23 §2, since U′D and VD are in Π everywhere. The rank test there requires in addition enough independent f projections of the larger space Π̄₀ to cover z₀−h. This holds by repeating the split coupled copies. Indeed some additive inertia away from three is nonzero since the additive characters over Q unramified off three have dimension one. Every such inertia has nonzero α by §1. Its coupled direction therefore projects nontrivially to f, with support disjoint from X. The τ condition costs at most two dimensions in total by C23 §1. Repetition of the original tame and wild algebras changes the two original h and z₀ sums equally, while the required difference is fixed by the supplementary field. Choose the multiplicity sufficiently large and prime to three.
4. Use the smaller ordered test of C23 §10. If α is nonzero at three, order β'=β+k_f α. Otherwise order α when β≠0 locally, and β' when both vanish. In the exceptional ordering by α the short gap is ≥6 and f′D⊂Π also holds at all sites. [short-lift.md](short-lift.md) supplies the smaller discrepancy calculation, with pure middle tests at every original site over three and zero corrections. The extra V tests vanish by the true projection. The pointwise unordered inclusion needed in the third and fourth calculations thus holds in the chosen order, including after all the direct auxiliary additions.
5. The index bookkeeping is exactly C23 §9.2 with the two rows in [short-donor.md](short-donor.md). Explicitly put n=4M₀+el for the chosen multiplicity M₀, a single real place and the remaining places complex. Include the odd tame fillers of that section killing the original line data and opposition there, with a ramified scalar at negative fillers. Their count k₋ is bounded independently of l; take l odd sufficiently large before the final choice of M₀. The split wild copies contribute (2M₀,8M₀). The finite supplementary indices are (q−1,4q−2) for short gap k≥1 and (q−1,2el−2) for k=0, with q=(e+1)l/2. Subtracting the k₋ filler costs and the infinite indices gives initial scalar index (l−1)/2−k₋. After (l−3)/2−k₋ good negative decrements the two indices are

       d_E=1,        d_M=2+l  for k≥1,       d_M=2−l  for k=0.

   Both mixed indices are odd. The supplementary and filler comparisons are zero on the trivial line action. The original multiplicity is the same everywhere; no replacement of the original wild tangent comparisons or of their invariant sum is required.

Subject to the global matching proof in C23 and its cited inputs, the resulting genuine marked Kummer is returned to the original fivefold by [packet.md §2](packet.md), and the point and degree-prime-to-three return are as in scalarassembly. All prescriptions concern a single simultaneous scalar. The packet is isogenous to the product of the actual threefold and an elliptic curve. Thus the new local comparisons require no finiteness conjecture in dimension four.

The scope here is b=2 with α or ρ nonzero at three. For the separate compact α=ρ=0 branch see [C13, formal.md](../C13/formal.md), and for potentially toric reduction [C23, positive.md](../C23/positive.md) and [packet.md §§7–9](packet.md). At b≥3 the first separation (E) and the second short reading of short-lift.md cannot be inferred from the same number of original Kummer digits. The label bounds, away comparison and the short donor calculation on K′ continue to apply.

[positive-check.py](positive-check.py) tests the explicit phase and diagonal identities over residue fields, the reciprocal parameter change, the short-cover depth bounds, the index and grade counts, and the residual coordinate tilt. The output in [positive-check.txt](positive-check.txt) records only these algebraic consistency tests; it does not verify the arithmetic hypotheses or the analytic comparison of lifted paths.
