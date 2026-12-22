# C28. The split plane with short norm −1 and long norm +1

This supplements [result.md](result.md) §§14,19 and [C13, sextic.md](../C13/sextic.md) §§1,4,5,7,9,10. Retain full line group H₃ over Q, positive scalar action on the definite pair, intrinsic m=3 and elementary λ-lengths (2,2b), b≥2. Normalize the mixed lattice at three as in result.md §1 and suppose the short and long norm residues ε_f, ε_g are −1,+1 respectively. No global principalization of the threefold is assumed. The argument uses the auxiliary principally polarized fourfold recognition and Kummer identifications of C13, not a new arithmetic comparison theorem. No Sha assumption is used for the restrictions below.

**Conclusion.** At three the short character α vanishes. If b=2 the long character β vanishes too except possibly for one precisely described configuration. There the six branch labels split into triples at two very different valuation scales, the opposition vanishes at three and the labels satisfy the ninth-power condition (3) below. If the exception does not occur then at least two tame primes ramify and the central restriction (X) of result.md §18 applies if there are exactly two.

## 1. First classes and the auxiliary elliptic direction

The normalized definite determinant D₀ of result.md §14 is now −1 modulo three, by the determinant comparison in §19. The auxiliary fourfold of C13, sextic.md §7 thus contains a majority scalar E with polarization multiplier congruent to −1. Write the four finite nonzero labels as

    t₁=a,      t₂=c,      t₃=1,      t₄=d.

We reserve b for the long exponent, using c here for the label called b in C13. The other two labels are 0 and ∞. The four orthogonal residual axes in six coordinates modulo constants are

    E=(1,1,−1,−1,0,0),   e=(1,−1,1,−1,0,0),
    f=(1,−1,−1,1,0,0),   g=(0,0,0,0,1,−1).

Indeed, the only negative line in span(f,g) is f and the only positive one is g. The first-digit movement along g is zero since b≥2. Thus H of C13 §7 is zero, and all four tᵢ are cubes. In the common Fermat normalization write the equation

    w³=T∏(T−tᵢ).

Set lᵢⱼ=[tᵢ−tⱼ] in k*/k*³, k=Q(ζ), q=l₁₄. The first-digit equations there become

    l₁₂=q−α,     l₃₄=q+α,     l₁₃=l₂₄=−q,      l₁₄=l₂₃=q,      (1)

where we normalize α=l₁₂−l₃₄. The opposition q is invariant under conjugation in cube classes, whereas α and β are anti-invariant. By result.md §14 their local restrictions at three are multiples of Z=[ζ]. Hereafter work locally at k₃, with v(λ)=1. The unit cube test is congruence to ±1 modulo λ⁴. We use the standard filtration by depths in units. Invariant unit classes are multiples of [2], with nonzero such classes of exact grade two. The class Z has grade one, and the unramified line has grade three.

The true elliptic axis E forces a restriction whenever the six labels have a disk containing exactly three. They must consist of one label from each E pair 12,34,56. This is C13 §7's annulus test. On an intermediate annulus after a suitably ramified extension, the valuation of the scalar coefficient used to realize a chosen point can be made zero modulo three. All elliptic evaluations are then units modulo cubes. The sum of the three E weights on the inside must therefore be zero modulo three, which gives the assertion.

## 2. The short character

Suppose α≠0 at three. We prove a contradiction using only the first classes and one scalar Kummer test.

**Nonzero valuation of q modulo three.** Distinct valuations of tᵢ,tⱼ would give a difference with valuation a multiple of three because both labels are cubes. Opposite residue signs at equal valuation would do the same. Hence all four tᵢ are units congruent to 1 modulo λ⁴, since t₃=1. In each triangle there are two edges of valuation class v(q) and one of class −v(q). The minimum occurs at least twice, so the latter edge is strictly deeper. The four cross edges 12,14,23,34 therefore have the same valuation. Put

    A=a−1,      B=c−d,      Q=a−d.

Both A/Q and B/Q have positive valuation, exactly one by [1−A/Q]=α and [1−B/Q]=−α. Yet 1−(A+B)/Q=−(c−1)/Q is a cube, so (A+B)/Q has depth at least four or vanishes. Consequently

    (1−A/Q)(1−B/Q)=1−(A+B)/Q+AB/Q²

differs from 1 to exact depth two, contradicting that its class is zero.

**Zero valuation of q modulo three.** Labels in each of 12 and 34 have equal valuations and equal leading sign. Indeed otherwise their difference has an unramified class or is of class [2], whereas (1) has a nonzero grade-one term on each of these pairs. If the two pair valuations differed, a disk about zero containing the deeper pair and zero would contradict the E test in §1. If the signs of the two pairs differed, all four cross classes would be [2], impossible since two are q and two are −q. Thus all tᵢ are again units congruent to 1 modulo λ⁴.

The minimum r of their six difference valuations is divisible by three, so r≥6. Some pair ij is closer than r by the size of the residue field. For any external label k at distance of valuation r from that pair, lᵢₖ=lⱼₖ. Indeed their relative difference has depth at least three and the span of q and Z meets the unramified line trivially. In (1), a close pair 13 or 24 would force α=0, and 14 or 23 would force α to be a multiple of q, again impossible. Thus the close pair is 12 or 34, and q=0. If there were only one such close pair, say 12, then a−1 and a−d would be cubes of valuation r with opposite leading signs. Their difference would have class [2], impossible for l₃₄=α. The other case is symmetric. Both pairs are therefore close, and their excess valuations over r are at least six. In fact a relative change of depth three in cross differences would give a nonzero unramified class, whereas the cross differences here are all cubes.

We now have two tight pairs on the four-label disk and their partition is **the actual scalar elliptic direction E**. The following first-coordinate test was suggested by C13. Work directly over k₃ and take

    T=a+(a−1)λ,   C=−[T(T−a)(T−c)(T−1)(T−d)].

The coefficient class C realizes T on a scalar twist. Its valuation is 1 modulo three since T is a unit and the other factors have valuations r+1,r+1,r,r. The E evaluation [(T−a)(T−c)/((T−1)(T−d))] belongs to the first scalar Kummer space for C by C13, sextic.md §7. That space also contains C by the branch evaluations, so their sum

    [(T−1)(T−d)/T]

belongs to it. But this is a unit class of exact grade one. Indeed a−1 and T are cubes, and both (T−1)/(a−1) and (T−d)/(a−1) agree with 1+λ modulo depth six. No class of grade one can occur: in z³=C₀u(u−1) with [C₀]=C, a nonbranch point having unit evaluation [u] must have v(u)=0, as positive and negative valuations would have residues 2 and 1 respectively. Then v(u−1)≡2 modulo three, so the class has depth at least two. The branch evaluations are trivial or of nonzero valuation. This proves

    α|_{k₃}=0.                                                     (2)

## 3. Second digit on g and its diagonal

The construction of C13, sextic.md §9 applies to the long g direction since the four tᵢ are cubes. We specify the change because this g is no longer a true elliptic axis. Write aᵢ³=tᵢ and define

    V(X)=(1−ζX)/(1−ζ²X),     φ(X)=[V(X)],     Z=[ζ],
    Fᵢ(a)=Σ_{j≠i}φ(aⱼ/aᵢ),
    P(a)=Σ_{i<j}[aᵢ²+aᵢaⱼ+aⱼ²].

For appropriate simultaneous roots we have

    F(a)=β' (1,−1,1,−1),         P(a)=0.

Here β' is a nonzero constant times β for b=2 and zero for b>2. Indeed, the division class from the covering z³=T can be chosen on the adapted g lift in the original Tate lattice up to its own first-kernel line. This uses the phase-shift argument in C13 §9, which spans the quotient of the entire fourfold first kernel by g. Its [3]-Kummer projected top after removing the common scalar is the g column of (R−1)/3 modulo λ, hence exactly along e. The differences of its evaluations by T−tᵢ and T−tⱼ are the differences of the rows Fᵢ,Fⱼ by the same covering calculation. Both vectors have zero sum, so the assertion follows. For P the self-value in C13 §9 is unchanged. In an orthogonal Tate basis the g diagonal agrees with that of the Fermat elliptic modulo λ⁴ and the distinct e term pairs trivially with g. The norm of g is +1 modulo three, as required by the scalar self-value. This suffices for the self-pairing on [3]-division, since the Kummer difference is divided by 3 and paired with the generator on three-torsion. Any ambiguity along the bottom g line is a unit change of norm 1 modulo three. Thus C13's resultant formula gives P(a)=0 with no extra term from β'.

## 4. The only possible exception for β at b=2

Assume b=2. By (2) all first differences lᵢⱼ are invariant locally. Consequently the anti-invariant part of F is unchanged by arbitrary choices of the four root phases. We detail the possible valuations.

If v(q)≠0 modulo three, the first paragraph of §2 still applies to give units congruent to 1 modulo λ⁴ with the two closer pairs 13,24. Put r=min v(tᵢ−tⱼ). For r≥5 choose roots Aᵢ≡1 modulo λ². Since v(Aᵢ−Aⱼ)=v(tᵢ−tⱼ)−2 and V has relative derivative of valuation −1 near these units, all Fᵢ(A) are of depth ≥2. Thus β'=0.

For r=4 use P. Write aᵢ=ζ^{uᵢ}Aᵢ, e₀=(1,−1,1,−1), and let L be the weighted Laplacian on lᵢⱼ. Now L=q e₀e₀ᵗ by (1) and (2). The phase formulas of C13 §10 give

    F(a)=F(A)+Lu,       P(a)=P(A)+uᵗLu−uᵗF(A).

The valuation of F(A) is zero modulo three, since each V numerator and denominator has depth one on the chosen roots. Also β' has zero valuation. Therefore e₀ᵗu=0, and P(A)=P(a)=0. But

    P(A)=Σ_{i<j}[1+(Aᵢ−Aⱼ)²/(3AᵢAⱼ)].

Here the omitted product of the 3AᵢAⱼ is a cube. The four cross pairs have equal nonzero leading grade two and the other pairs have greater depth, a contradiction.

If v(q)=0 modulo three and q≠0 then all four labels are units since distinct valuations would give only an unramified difference. Choose cube roots Aᵢ congruent to their own signs modulo λ². A same-sign pair has difference valuation ≥6 in the tᵢ coordinates because it is ≥4 and divisible by three. Hence φ(Aⱼ/Aᵢ) equals Z up to depth ≥3. This is also true for opposite signs since V(−1)=ζ and its derivative has valuation +1 there. Thus β'=0.

It remains to take q=0 locally. Then all six differences are cubes. At each fixed valuation of the tᵢ the leading signs coincide, and after removing the common scale the differences have depth ≥6. Distinct valuations differ by at least six, since otherwise the ratio of the difference to the larger label would have exact unit depth three. Choose roots Aᵢ compatible with these signs and phases at each scale. For a group of n labels at the same valuation, with l labels at strictly smaller valuation, one obtains

    Fᵢ(A)=(n−1+2l) Z  modulo depth three.

Indeed equal-valuation pairs contribute Z, and a ratio of positive or negative valuation contributes respectively zero or 2Z to this precision, by V(0)=1 and V(∞)=ζ². Here phase changes have no effect at all on F. If β'≠0, the four entries must form a nonzero multiple of e₀. Among compositions of four into positive parts, only (2,2) has that property. A singleton at the beginning or end would give a zero entry, and a single group of four gives zero. The two groups must therefore be 13 and 24, in either order.

Write h and l for the larger and smaller valuations of the Aᵢ and let R=h−l≥2. In the product defining P(A), the two internal factors have valuations 2+2h,2+2l, and the four cross factors each have valuation 2l. Thus v(P(A)) as a class is 1−R modulo three. It is equal to v(P(a)), since the phase correction is a multiple of Z. Hence R≡1 modulo three and in particular R≥4. Dividing all four roots by one of smaller valuation does not alter P, since the total degree is twelve. The other small-valuation root is now 1 modulo λ⁴ and the two high-valuation roots agree relatively to the same depth. With T any one high root in this normalization, the class P(A) is [9T²]. Indeed the cross factors are cubes up to squares of the small roots, and the two internal factors are 3 times the product of their entries up to cubes. Since P(A) is a multiple of Z, it follows that [3T] is a multiple of Z. Cubing gives the necessary condition

    27 tᵢ/tⱼ ∈ k₃^{*9}     for each high label i and low label j.      (3)

Thus β nonzero requires q locally zero, scales differing by 3R with R≥4 and R≡1 modulo three, and (3). The deeper labels with zero form a triple, and the other two with infinity form its complementary triple. Each has one label from each E pair, so the first annulus test alone does not exclude this case. No existence is asserted.

In fact in this exceptional case the two labels at each scale agree relatively to depth at least nine. For the two low labels i,j, their F entries are equal. Terms involving high labels vanish since V differs from 1 to depth ≥R+1; for high labels the opposite terms each equal 2Z, again common. Thus for each internal ratio U=Aⱼ/Aᵢ one has φ(U)=φ(1/U)=Z. A relative difference of depth six in tⱼ/tᵢ would give v(U−1)=4 and a nonzero unit grade three in φ(U)−Z. This is impossible. The relative depth is a multiple of three, proving the claim.

## 5. A restriction with a single tame prime

Suppose b=2 and just one tame prime p ramifies in the line field N/Q. Then the exception of §4 is forced. In addition,

    p ≥ 919,    or p ≥ 9109 if X has a Q_p-point.

These bounds use the prime shape of result.md §14 and, in the latter case, the additional local result of C20, determinant.md. They concern this split plane, so D₀≡−1 and a factor of D₀ congruent to 2 modulo three is required.

Indeed, the two additive characters on the abelianization must now span the two independent cubic characters of conductors p and 9. This follows from Kronecker–Weber and the local vanishing for α. The cubic field K_p splits at three, and the conductor-nine field K₉ splits at p by the decomposition restriction there, so p≡1 modulo nine. At three the decomposition group need not a priori be cyclic. Use L₉ and the generator g_p and element ε_p defined in result.md §18. At any one embedding of K_p in Q₃ put

    A(p,9)=Σ_{i=0}² i L₉(σ_p^(−i) ε_p).

Then necessarily

    A(p,9)=0.                                                      (4)

For the proof, repeat the K_p reciprocity calculation of result.md §18, taking the second generator of the abelianization from K₉ with logarithm L₉. On units over three the central additive character of N/K_p at one place is a multiple of L₉. At its three conjugates the multiples differ by the same consecutive increments as in §18. Their common part cancels by L₉(p)=0. There is no contribution at p or elsewhere. This proves (4) without assuming anything about the central Frobenius at three.

Conversely, the rank of this decomposition group is read from the exchanged calculation. Let σ₉ come from 2 on the ninth roots of unity and put ε₉=2−ζ₉−ζ₉⁻¹ of norm three. Define A(9,p)=Σ i L_p(σ₉^(−i)ε₉) at a prime of K₉ over p. Then

    the decomposition group at three is cyclic  ⇔  A(9,p)=0.         (5)

Here the tame inertia over three is trivial, and any character on Q₃ units of exponent three is a multiple of the character from K₉. The local image in the abelian subgroup with first coordinate zero has inertia of order three and order at most nine in total. Over the completion of K₉ it is unramified and central. Its Frobenius is read by the central character on the local uniformizer ε₉. Applying reciprocity to that element gives (5), since the other contribution is the weighted sum over p up to sign. The initial multiple there cancels by L_p(3)=0.

To check the bounds, under 4p=u²+3⁵w² the first possibilities with p≡1 modulo nine and w divisible by some factor congruent to 2 modulo three are 307 and 919. The values A(p,9) are 1 and 0. For the improved shape with 3⁷ the first possibilities are 2251,2287,2971,9109, with values 2,2,2,0. The first survivors 919 and 9109 both have A(9,p)=2 for the indicated generators. The integer enumeration and checks are in [wild_central.py](wild_central.py). A separate ordinary convolution of coefficient lists in [wild_check.py](wild_check.py) verifies the period products for each of these six primes. See [wild-central.txt](wild-central.txt) and [wild-check.txt](wild-check.txt). In the period algebra modulo nine form W=(σ_p⁻¹ ε_p)(σ_p⁻² ε_p)². At every split copy over three the logarithm L₉(W) is the same, hence W² is constant modulo nine and A(p,9)=(W²−1)/3 modulo three. This avoids needing to choose three-adic embeddings. No sufficiency is claimed for these tests.

## 6. The central character in the exceptional three-adic configuration

There is a geometric test for the local rank in (5) which does not require the single-prime hypothesis. Assume the exception of §4 with β≠0 and write

    d₁₃=v(t₁/t₃−1),     d₂₄=v(t₂/t₄−1).

Both depths are multiples of three at least nine. Then

    the decomposition group on the lines at three is noncyclic
      ⇔ d₁₃=9 ⇔ d₂₄=9.                                           (6)

Thus the two relative depths are either both nine or both at least twelve. In particular at the first candidate primes 919 and 9109 of §5, the single-prime case would require both depths exactly nine.

### What the mixed pairing measures

The decomposition image over k₃ is the full image over Q₃ since the extension degree is two and the image is a three-group. Its projection to the abelianization is the line with α=0 and β≠0. By §4 we have locally q=0, so the scalar-normalized action R on the auxiliary fourfold is 1 modulo λ². The Fermat scalar itself is also 1 modulo λ². The entire geometric three-torsion of the fourfold is therefore rational at this place.

Assume the low-valuation pair is 13. Otherwise interchange the two pairs by the permutation (12)(34) and rescale by a cube to retain t₃=1. Write δ=t₁−1, n=v(δ)≥9. Let D_g be the [3]-torsion lift of g from C13 §9, using the convenient roots Aᵢ, and D_L the analogous lift for the pair-difference line L=(1,0,−1,0,0,0)=(E+f)/2. Signs of these two lifts will not matter. Write κ_g for the function with divisor 3D_g constructed there. The regularized evaluation κ_g(D_L), modulo cubes and the line generated by ζ, detects exactly whether the decomposition group is noncyclic.

Here is the justification. Use the coordinate U=(T−t₁)/(T−1) for D_L. On clearing the denominator of degree six the scalar is a cube, since it is the product of powers of label differences and all these are cubes. Its four nonzero finite labels are 1 and

    1+δ/(1−t)    for t=0,t₂,t₄.

Take the roots nearest one. They agree with one to depth at least n−2. Thus the four φ sums in §3 are zero, so the normalized first Kummer top for D_L off the L line vanishes. It also vanishes along L by unitarity: (R−1)/λ² is skew-adjoint modulo λ and L is nonisotropic. For D_g the normalized first Kummer top is β'e by §3, independent of the phases since all first digits vanish.

Restrict now to the kernel of the character [ζ]. On this subgroup both tops are zero, including the scalar part τ. Changing a lift by any bottom vector does not affect the resulting projected pairing. Indeed the first Kummer top of the added bottom is zero, and its bottom pairs with the other top direction by the transpose of the level-two matrix, which kills that direction on this subgroup. The scalar action itself pairs to zero between the two orthogonal directions. The usual Kummer evaluation identity of C13 §9 therefore computes, up to a nonzero factor, the gf entry of (R−1)/λ³ here. More explicitly, pair the [3]-Kummer of D_L with the rational three-torsion D_g. In the adapted orthogonal Tate coordinates the bottom g entry is obtained by dividing the action difference on f by 3λ and reducing modulo λ. The actual elliptic summand E has no g entry. This is exactly the evaluation by κ_g modulo cubes (up to the convention of inversion), by the divisor description of the Weil pairing.

The indicated entry detects the center of the line action on this subgroup. In fact the normalized mixed lattice K has basis e,λf,λ²g. The differences acting on the dual basis e,λ⁻¹f,λ⁻²g, in the K basis, are obtained by dividing the ij entry by λ^(dᵢ+dⱼ) for d=(0,1,2). The ambient lattice projects onto this dual, and K is primitive. The only entries possibly nonzero after reduction are fg and gf. Indeed the e movements vanish, and the two diagonal entries on f,g vanish to the next order by the unitary relation, since the other entries on the columns have respective valuations at least two and three. The fg and gf entries after division vanish together by the same relation. Thus the original residual action, on which the lines act faithfully, is trivial precisely if this entry is zero. The first-kernel line image of the kernel of [ζ] lies in the center as β is a nonzero multiple of [ζ]. The entire local image is cyclic precisely if this central restriction is trivial. This proves the stated detection property.

### Computing the mixed pairing

In the low-pair cover for D_L write N(U) for the polynomial of C13 §9. Its coefficients come from

    A(z)=∏(z−rᵢ)=z⁴+d z³+c₂ z²+b₀ z+a₀,
    X=a₀+d U,       Y=U+b₀,
    N=3(−λ X³+(1−ζ)U Y³+3ζ c₂ U X Y),

where the rᵢ are the four nearest roots in the preceding paragraph. The image divisor of D_L on the U-line is the zero divisor of N minus the four finite nonzero labels. This follows even with repeated roots by taking the norm of the function κ_L: its product under the three deck translates is (N/∏(U−rᵢ³))³ by the formula for H in C13 §9. No generic simplicity assumption is needed.

Write N(1+w)=Σ nᵢ wⁱ. Then

    (v(n₀),v(n₁),v(n₂),v(n₃),v(n₄)) = (12,9,6,3,3).

For verification replace A by (z−1)⁴, so X=−3−4w, Y=−3+w and c₂=6. Direct expansion gives the five valuations; in particular n₀=729ζ and n₁=3(108λ+324ζ). The changes in all coefficients of A have valuation at least seven. In N all changes therefore have valuation ≥10, and for n₀ they have valuation ≥14 using v(X(1)),v(Y(1))≥2. This proves the same pattern. Every root w of N(1+w) thus has valuation at most three, since a larger valuation would make the constant term strictly smallest. Moreover

    Σ_w 1/w = −n₁/n₀

has valuation exactly −3, counting multiplicities. The corresponding T=1−δ/w is one to depth at least n−3≥6, so admits a cube root z nearest one, in the same local field as T.

For evaluation of κ_g at any such point the class is therefore just that of

    ∏_j V(Aⱼ/z).

Indeed the remaining factor is a cube by the formula κ=F H³ in C13 §9. This is valid with regularization if needed, since there is a rational lift on the unramified cover and the factor F has neither zero nor pole there. The pole terms of D_L above T=0,∞,t₂,t₄ likewise contribute only multiples of [ζ]. At zero and infinity evaluate F directly. At either high label use z=Aⱼ for that label. The other high root agrees with it relatively to depth ≥7. The low ratios have valuation at most −4, so each V agrees with its limiting value at infinity to depth ≥5. The values at the two high ratios are equal to V(1) up to cubes. These evaluations also work above a common pole, since the order of H contributes a cube after removing a local parameter.

At a zero of D_L the high-root terms instead agree with V(0)=1 to depth ≥5. For each low root Aⱼ we have Aⱼ≡1 modulo depth n−2, and

    V(Aⱼ/z)/V(1) ≡ 1+δ/(3λw)   modulo depth four.

To check the precision, z−1 has depth ≥n−5≥4, with leading term −δ/(3w). The relative derivative of V at 1 is 1/λ and the second-order error in the displayed expansion has depth at least six. The change from Aⱼ−1 also has depth at least six after division by λ. Thus the product over the two low labels and all four roots, including the field norms, is represented modulo cubes and [ζ] by

    1−(2δ/(3λ))(n₁/n₀).

This has exact unit depth n−6 when n=9 and is a cube when n≥12. In the former case it gives a nonzero unramified character, independent of [ζ]. This proves (6) for the low pair. The same proof after T↦1/T, with cube rescaling, applies to the high pair. The two infinite and zero labels interchange and g changes sign, which leaves the detection criterion unchanged.
