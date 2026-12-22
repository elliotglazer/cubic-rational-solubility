# C28. Six labels with at least one positive norm

Assume the scalar H₃ setting over Q of [result.md §1](result.md), with lengths (2,2b), b≥2, and at least one of the short and long norm residues positive. Work with a fourfold A obtained by appending one majority scalar elliptic direction E and principalizing away from three over k=Q(ζ), as in [C13, sextic.md](../C13/sextic.md). Assume the appending is nontrivial so that the principal fourfold is geometrically indecomposable. This applies when there are odd inert valuations of D₀ in result.md §14. With no such valuation the two signs coincide, hence ε_f=ε_g=+1 and the ordinary [plus-rank.md](plus-rank.md) applies instead.

**Conclusion.** Normalize the opposition sign h as in §1 below. For either short norm both twists F_h and F_{−h} of [rank.md](rank.md) have positive rational rank. If b=2, then

    rank F_h(K_α K_β) − rank F_h(Q) ≥ 8     for ε_f=+1,
    rank F_h(K_α K_β) − rank F_h(Q) ≥ 10    for ε_f=−1.

In particular the total ranks over the line abelianization are at least nine and eleven respectively. Every cyclic cubic subfield contributes at least two new ranks. For b≥3 the short movement alone still supplies at least two. Here we claim no rank growth from the long character for b≥3. These are necessary conditions only.

## 1. Normalizations and input equations

Use the six-label presentation of C13 §1. The middle line e has norm −1, hence is a partition into three pairs. Its perpendicular has the three pair differences as an orthonormal basis. Every positive line there is a pair difference. We can always choose a positive pair direction G in the plane spanned by the long direction g and the auxiliary E, with nonzero coefficient on g. Indeed if ε_g=+1 take G=g. If ε_g=−1 then ε_f=+1 by assumption, and E has negative norm by the determinant. Use the two orthogonal positive lines G=g+E and G′=g−E modulo λ. They are exactly the two pair differences in this plane. Choose an integral lift of G in the exact Tate span of g,E. In either case the normalized action has (R−1)G supported on P, with e entry of order ≥b and f,g entries of orders ≥b+1,2b respectively. In particular the diagonal pairing with G vanishes modulo λ⁴. No actual splitting of the rotated axes is needed.

Put the direction G at the pair 0,∞. Write the remaining labels t₁,t₂,t₃,t₄, scaled to t₃=1. The first digit on G is the common scalar. Thus C13 §2 applied to G gives [tᵢ]=0 for all i and, in the normalization with the reference Fermat scalar, coefficient one. This use of the extra pair on the equation only requires the stated first-digit equality, regardless of whether the pair comes from a full scalar summand.

Write lᵢⱼ=[tᵢ−tⱼ], 1≤i<j≤4, in the order 12,13,14,23,24,34. In this paragraph e is written in the first four entries.

* If ε_f=+1, put e=(1,1,−1,−1), f on 12 and the other positive line in the g,E plane on 34. The latter is E if ε_g=+1, and G′ if ε_g=−1. The four-label plane calculation of C13 §2 gives

      (lᵢⱼ)=(−h,h−α,h−α,h+α,h+α,−h).

  Indeed take the normalized labels x,y,0,1 of rank.md §6. The movement on 34 vanishes, so [x]=[x−1] and [y]=[y−1], with α=[x]−[y]. Here h=[x(y−1)]. For ε_g=−1 this convention gives h=−p in rank.md §3. Indeed with the labels a,c,1,d,0,∞ of that section the short movement is J, the other movement in the first digit is zero, and G,G′ are the differences on a,1 and c,d in some order. Use T↦(T−a)/(T−1), followed by a cube scaling. The images of c,d have difference of class [a−1]+[c−d]−[c−1]−[d−1]=p−3q=p. This is −h as required.
* If ε_f=−1, use the labels of [split.md §1](split.md), e=(1,−1,1,−1), f=(1,−1,−1,1), E=(1,1,−1,−1). The first equations are

      (lᵢⱼ)=(h−α,−h,h,h,−h,h+α).

  Here h=q in that note, equivalently h=−p in rank.md §3.

In both cases h is a nonzero invariant class. The ranks of both F_h and F_{−h} over Q follow from rank.md §§2,3,6,7. For the positive short norm the same four-label proof can be applied with G at infinity because it uses only the first equations. No principalization of P alone is assumed.

Choose the adapted roots Aᵢ³=tᵢ provided by the G division construction of C13 §9. Put

    Z=[ζ],   rᵢⱼ=φ(Aⱼ/Aᵢ)−Z,    φ(T)=[(1−ζT)/(1−ζ²T)].

Thus rⱼᵢ=−rᵢⱼ. Exactly as in split.md §3, the second and diagonal third digits give

    Σ_{j≠i} rᵢⱼ=β' eᵢ,        Σ_{i<j}[Aᵢ²+AᵢAⱼ+Aⱼ²]=0.              (1)

Here β' is a nonzero multiple of β when b=2 and zero when b≥3. For the first equality the normalized G column after division by λ² has no g, E or f entry modulo λ. The remaining e entry is read by the differences of the four evaluations of the C13 cover, with sum zero. For the second equality the e entry pairs trivially with G and the G norm is +1 modulo λ, so the scalar self-value used in C13 §9 is unchanged. This argument applies for both short signs, including the rotated choice of G.

## 2. Shifting the four roots

For arbitrary exponents kᵢ∈F₃ put Bᵢ=ζ^{kᵢ} Aᵢ. The twist class of the four-label pencil with these labels is

    ℓ(k)=Σ_{i<j}[Bᵢ−Bⱼ]
        =Σ_{i<j}lᵢⱼ + β' Σᵢ eᵢkᵢ − Σ_{i<j} lᵢⱼ(kᵢ−kⱼ)².            (2)

Indeed [Aᵢ−ζ^j Aⱼ]=[Aᵢ−Aⱼ]−j φ(Aⱼ/Aᵢ)−j² lᵢⱼ, by adding and subtracting the three individual classes. Thus the constant Z coefficient for the pair ij after substituting k is −kᵢ−kⱼ, contributing zero in total since each index occurs three times. The second equality in (1) gives the initial sum and the first gives the linear term. The pencil here is explicit: take U=(B₁−B₃)(B₂−B₄), V=(B₁−B₄)(B₂−B₃). Then U−V=(B₁−B₂)(B₃−B₄), so the product UV(U−V) has the asserted class.

Write u=Σ eᵢ kᵢ, and put v=k₁−k₂ in the positive short case and v=k₃−k₄−k₁+k₂ in the negative short case. For each of the two first-digit arrays,

    Σ lᵢⱼ=−h,       Σ lᵢⱼ(kᵢ−kⱼ)²=h u²+αuv.

For example in the negative case the α coefficient is the difference (k₃−k₄)²−(k₁−k₂)². The two variables u,v vary independently. Thus when u≠0 we get

    ℓ(k)=h+u(β'−vα).                                             (3)

By rank.md §5 this gives at least two ranks on F_h over each of the three fields K_{β'−vα} at b=2. The remaining field K_α occurs already in the first equations by rank.md §§6,7.

## 3. A second independent point in the short direction when ε_f=−1

Continue with the negative short sign, b=2. Use ℓ=h−α=l₁₂. The pair of labels t₁,t₂ gives the Fermat point (A₁,A₂) on the twist of coefficient D=t₁−t₂. On the corresponding E_D its Δ-value is r₁₂. Indeed the second coordinate in the convention of rank.md §4 is Y₀=9D(A₁+A₂)/(2(A₁−A₂)), so

    Y₀+λ³D/2=3D(1−ζ)(A₁−ζ²A₂)/(A₁−A₂).

Here [3(1−ζ)]=−Z. This gives precisely r₁₂ by the three-factor calculation of §2.

For any distinct i,j,k another pencil is obtained by putting

    C_l=(Aᵢ−ζ^l Aₖ)(Aⱼ−ζ^(−l) Aₖ)(Aᵢ−ζ^(−l) Aⱼ).

The homogeneous identity of minus-rank.md §2 gives Σ ζ^(−l)C_l=0. For U=C₀,V=−ζ⁻¹C₁ the product UV(U−V) is the product of the three t differences. Its class is ℓᵢⱼₖ=lᵢⱼ+lⱼₖ+lᵢₖ. Direct subtraction gives the Δ-value

    [V]−[U]=rᵢⱼ+rⱼₖ−rᵢₖ−ℓᵢⱼₖ.

Both triples 123 and 124 have class ℓ. Summing their displayed values modulo ℓ gives

    2r₁₂ + r₂₃+r₂₄ − r₁₃−r₁₄ = r₁₂+β',

by (1). Subtracting the pair point therefore supplies β' modulo ℓ. The original unshifted triangle 123 with U=t₁−t₂ and V=t₃−t₂ gives Δ-value l₂₃−l₁₂=α. Since α,β',ℓ are independent, this gives two points independent over Z[ζ] modulo torsion on E_ℓ. The elementary reduction and trace argument of minus-rank.md §2 turns them into four new ranks on F_h over K_α. This proves the bounds.

The script six_phase.py checks the quadratic identities exhaustively for the ternary coefficients, and the four-root shifts, pair and triangle formulas on finite-field examples. See six-phase.txt.
