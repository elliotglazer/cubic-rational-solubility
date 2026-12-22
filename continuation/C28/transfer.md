# C28. The global second digit on a six-label cover

This supplements [result.md §19](result.md) and [six-rank.md](six-rank.md). The main geometric assertion is the explicit matrix (1) below for the difference between the actions on the sextic and ordinary Picard models. It has no local small-disk assumption. In the scalar H₃ case with both norms negative and (2,4) elementary λ-lengths, the rational opposition twist F_{−d} of [minus-rank.md](minus-rank.md) consequently gains **at least four ranks over the short cyclic cubic field** even in the presence of odd inert valuations. The long-direction calculation and ten-rank growth are given separately in [partition.md](partition.md).

## 1. The matrix

Use k=Q(ζ), λ=ζ−ζ² and cube classes in additive notation. Work first on the ordered configuration of four distinct nonzero tᵢ. Compare the polarized Jacobians of

    C₄:  w³=T∏(T−tᵢ),        C₃:  w³=∏(T−tᵢ).

Use the deck action on w, and normalize both Tate representations by the common elliptic scalar from E given by w³=T(T−1). Thus R₄,R₃ are unitary, and both reduce to 1 modulo λ. Use the first-kernel coordinates of [C13, sextic.md §§1–2](../C13/sextic.md). In five finite coordinates the residual space is the sum-zero subspace, with the ordinary four-label subspace given by last coordinate zero. The complement is the line (1,1,1,1,−1). We will choose lifts identifying the rank-four Hermitian lattice with the orthogonal sum of the rank-three one and the elliptic line.

On the cover tᵢ=Aᵢ³ the action R₄ is R₃⊕1 modulo λ², by the first-digit Laplacian. Hence the difference divided by λ², reduced modulo λ, is a matrix of additive characters, written here as cube classes. Put cᵢ equal to the ith finite coordinate vector minus the fifth, and put

    rᵢⱼ=[(1−ζ Aⱼ/Aᵢ)/(1−ζ² Aⱼ/Aᵢ)]−[ζ].

Thus rⱼᵢ=−rᵢⱼ. With the lifts chosen below there is a single nonzero constant η∈F₃ such that

    (R₄−(R₃⊕1))/λ² mod λ
       = η Σ_{i<j} rᵢⱼ (cᵢ cⱼᵗ−cⱼ cᵢᵗ).                          (1)

The sign of η will not be needed.

**Proof.** Base the comparison at tᵢ=1+z bᵢ, the bᵢ independent indeterminates, with the Aᵢ the cube roots near one. Pass to z=w₀³. The two Jacobians have a common rank-three summand on specialization, and the remaining elliptic summand of the first is E. Indeed on putting T=1+zX and dividing the vertical coordinate by w₀⁴ the equation on the inner component is exactly the limit v³=∏(X−bᵢ) in both cases. On the outer component of C₄, dividing the vertical coordinate by T−1 gives the limit E. The two components meet in one node, since the branch count inside is four. More explicitly at this node the base chart has parameters T−1 and 1/X with product w₀³, and the cover adjoins a cube root of T−1 up to a unit, étale locally a cube. The normalization has node parameters with product w₀. The branch sections on the two smooth parts and the model away from the node are smooth after normalization. Thus the limit has compact type, and specialization identifies all finite three-power torsion with that of the product. One may see this directly with multidegree-zero line bundles on the two components as in result.md §9. The deck and polarizations are preserved. The pair differences of the first four branch sections give exactly the stated identification on reduction. Choose the lifts by this comparison. In particular the matrix difference vanishes over k(b₁,…,b₄)((w₀)).

The entries on the left of (1) are unramified on the open A-configuration. This is an affine factorial open of four-space with complement the hyperplanes Aᵢ=0 and Aᵢ=ζʲ Aⱼ. By Kummer theory the entries are therefore linear combinations of their defining linear forms in cube classes and constants from k. At Aᵢ=0 the residues vanish. The only collision is of tᵢ with zero on C₄, with multiplicity three. Its order-three rotation is killed by this base change, exactly the two-label calculation in result.md §9. The residues at Aᵢ=Aⱼ vanish as well. Indeed the above specialization sends Aᵢ−Aⱼ to the class of (bᵢ−bⱼ)/3 and all other remaining forms to constants. The differences bᵢ−bⱼ are independent modulo constants by their valuations.

For the other residues conjugate the meridian over Aᵢ=Aⱼ by a loop moving Aᵢ by ζ and the remaining roots trivially. In the first digits the meridian is the same on both sides, a common nonzero multiple of Dᵢⱼ=(cᵢ−cⱼ)(cᵢ−cⱼ)ᵗ. The difference between the two first digits on the conjugating loop is a common nonzero multiple of cᵢ cᵢᵗ by the first Laplacian. In the second digit conjugation adds their commutator, and

    [cᵢ cᵢᵗ,Dᵢⱼ]=−cᵢ cⱼᵗ+cⱼ cᵢᵗ.

The inverse loop gives the negative. Here cᵢᵗ(cᵢ−cⱼ)=1, and the same loop convention is used for all pairs. Thus the residues over Aᵢ=ζʲ Aⱼ for j=±1 are exactly those on the right of (1) with some common unit η. The difference is now constant and vanishes in the specialization, since each rᵢⱼ specializes to zero. This proves (1).

## 2. A short-field consequence with both norms negative

Work with the full H₃ case over Q of result.md §19 with b=2 and a nontrivial auxiliary fourfold. Thus e=(1,1,−1,−1), f=(1,−1,−1,1), g=(1,−1,1,−1) in the four entries. As in that section normalize t₃=1 and send t₁,t₂,t₃,t₄ affinely to x,y,0,1. Write d=[y], α=[x]−d. Then d≠0 is invariant, α and the long movement β are independent anti-invariant classes, and

    [t₄−t₃]=d,    [x−y]=0,    [x−1]=d,    [y−1]=d−α.

Put S=⟨d,α⟩. All first-digit characters are in S, so the second digit of either action is unambiguous modulo S whenever evaluated in the column of g. Indeed the first digit kills g, and changing lifts amounts to a commutator with the first digit. The first digit also kills the elliptic axis, and we may choose the Aᵢ so that the row sums of r vanish by C13, sextic.md §9. Alternatively (1) gives these sums zero modulo S by testing on that axis, since it actually has scalar action and each cᵢ pairs with the elliptic axis by the same nonzero number.

The e+f,g matrix entry of the correction in (1) is a nonzero multiple of r₁₃ modulo S. For example write r₁₂=A, r₁₃=B, r₂₃=C. The row sums give r₁₄=−A−B, r₂₄=A−C, r₃₄=B+C. The e,g and f,g dot products of the sum in (1) are 2A+B+C and A+B+2C respectively, adding to −B.

The C₃ equation in normalized coordinates has scalar class 4d=−2d. Thus [result.md §9](result.md) applies to that action before imposing (VII). In particular for r³=(x−1)/y, s³=x−y its normalized e+f,g entry is proportional modulo S to

    β₀=[ζ]−J(r)−J(s)+J(rs),

by adding the two formulas (VIII). This calculation uses no vanishing of V_f or Θ on C₃. The exceptional value x−1=y cannot occur here. It would give 1−1/y² a cube, so (X,Y)=((1/y²−1)^{1/3},1/y) is on Y²=X³+1 over k. By [rank.md §2](rank.md), Y is then 0,±1 or ±3. The first three values are excluded by the nonzero distinct labels, and the last two make α invariant, a contradiction. All other open conditions needed for the J formulas follow from the distinctness of x,y,0,1.

On C₄ the same entry is a nonzero multiple of β modulo S, since the actual adapted column has e movement β up to a unit and zero f movement. Combining the statements,

    β ∈ ⟨d,α,β₀,r₁₃⟩.                                            (2)

In particular one of β₀,r₁₃ is outside S.

Now put ℓ=−d+α=[t₁−t₃]. On the elliptic twist E_ℓ the explicit pairs of [minus-rank.md §2](minus-rank.md) give Δ-values d and β₀−ℓ. That calculation uses only the definitions of r,s and the first classes for this version of β₀. The Fermat point from A₁³−A₃³=t₁−t₃ on the same twist gives the remaining Δ-value r₁₃ by [six-rank.md §3](six-rank.md). Thus d and one more value are independent modulo ℓ. The trace and independence argument of minus-rank.md §2 now gives four independent new ranks on F_{−d} over K_α. The base rank is already positive by rank.md §6 with the auxiliary fourfold. In particular

    rank F_{−d}(K_α) ≥ rank F_{−d}(Q)+4 ≥ 5.

This is a necessary arithmetic restriction. The diagonal third digit is treated separately in [partition.md](partition.md).
