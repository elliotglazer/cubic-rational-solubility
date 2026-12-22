# Testing the second short coordinate on a lifted long pair

Assume the positive-short branch over Q of [positive-packet.md §4](positive-packet.md), b=2 and at least one of α,ρ nonzero locally at three. This note computes a different reading from the one in [C23, long.md](../C23/long.md). Use the original tangent and sign fields H, hence K=Q₃(ζ) or its unramified quadratic extension. Work on the positive field and use v(λ)=1. The coefficient C is the actual local scalar coefficient. It need not be invariant. The first scalar space is 𝒟=𝒟(C).

The aim is the smaller ordered test of [C23, packet.md §10](../C23/packet.md). We retain the actual local marked lift, and use the initial scalar letters Y supplied by the true projection and the short companion. Use the pure middle tests at every original place over three in the space Q of C23 §3. Thus for a symmetric matrix in the primary radical its local functional vanishes on the pure middle at each such place; the other components of these tests are at the direct places, with zero discrepancy. We verify the remaining local vanishing with **zero** middle correction. The statement is conditional on the common global matching inputs in that note.

## 1. A cyclic cover along f

Use the common coordinates of positive-packet.md §4.1. The inner scalar parameter is t and the coordinate on the branch line is T=y+(x−y)t. The finite labels are x,y,0,1, and in the auxiliary case an additional z_* with v(z_*)≤−k−6. The branch at infinity is retained. Here k is the short gap, x,y and their differences from 1 have valuation −k, and d=v(x−y)+k≥6. The quantity x−y is a cube, hence d≡k modulo three. The two ratios x/(x−1) and y/(y−1) have the same class, proportional to α. Work first over the extension killing α. On the unramified cover

    X³=T/(T−1)

put r³=x/(x−1), s³=y/(y−1), with r/s the root nearest one. In the auxiliary case also put r_*³=z_* /(z_*−1), with r_* nearest one. Up to a coefficient the cover has labels ζⁱR_p where the R_p and their weights m_p are

    r,s,1        with weights 1,1,−1     in the ordinary case,
    r,s,1,r_*    with weights 1,1,1,1    in the auxiliary case.

Indeed T=X³/(X³−1); remove a cube in the transformed right hand side. This leaves respectively the inverse or the first power of X³−1. The covering group sends (X,v) to (ζX,ζ²v). The contraction

    w_{ip}=i m_p                                                    (1)

gives a first geometric character on the cover. In fact it is a normalized first coordinate of λ⁻¹ times the f projection of pushforward on the Tate lattice, up to the pullback of first coordinates on the base. To check this use the pullback divisor construction of [result.md §2](result.md) or [C13, sextic.md §9](../C13/sextic.md) with the f pair as the endpoints of the cover. The divisor of weights (1) represents the pullback of a λ-preimage of the f pair difference. The pushforward functional divided by λ is integral since the f character is killed on the cover. By adjointness its first coordinate is precisely the pairing with the pullback of such a preimage, up to a unit. Different preimages give pullbacks of first characters, as in C23, long.md §3. This argument works on the geometric Tate lattices before fixing any arithmetic paths.

Use the sections from C23, long.md, with integral t and reference t₀ sufficiently near zero. Choose the lift

    X=s · ((T/y)/((T−1)/(y−1)))^(1/3)

with the close root. This uses exactly the same ratio of exterior roots as in the lower comparison of positive-packet.md §2. When k≥4 choose s nearest one. We may first choose the paths on the base using those roots and then lift them to this cover, retaining the section values. Put

    D_* = v(r−s)=d+k−2.

Indeed the ratio r³/s³ differs from one to depth d+k. At integral t we have v(X−s)≥D_* and likewise for r. More precisely

    (X−s)/(r−s) = t times a cube,
    (X−r)/(s−r) = (1−t) times a cube.

In the first identity the correction from cubing is (x−1)/(T−1) times (r²+rs+s²)/(X²+Xs+s²). The first factor is one to depth at least d and the second differs from one to depth at least D_*: expand (u²+us+s²)/(3s²)=1+(u/s−1)+(u/s−1)²/3. The second identity follows in exactly the same way. These depths are greater than three.

For any exterior label j of the cover, meaning any of its labels except r,s, put Lⱼ=v(s−j). Then

    m=minⱼ (D_*−Lⱼ) ≥ 6,

except possibly k=1,d=7, where m≥5. In fact the two other clusters of r,s have distance of depth one from s. For the roots of 1 the maximum depth is zero at k=0, one third at k=1, one at k=3, and k−2 for k≥4, by the product of the three linear factors of s³−1. The same holds for r_* since v(r_*−1)≥k+4. These bounds and d≡k modulo three prove the assertion, using d≥9 if k=0.

The character (1) has zero weight on both r and s. All its section differences are therefore zero at the first letter: each other linear factor changes by a unit one to depth at least m. On the base, the first row of the sections is a nonzero multiple of the long pair times the scalar first character a. The normalized second f coefficient divided from the lifted cover consequently has the form

    z_f/λ ≡ k_f a mod λ,                                          (2)

where k_f is a fixed geometric constant. Indeed the only extra term in the first character of the divided pushforward is a combination of the first rows of the base; arithmetic characters with the same geometric restriction differ by a constant character, which disappears on section differences. The statement here can first be tested over the extension killing α. The f second coefficient is already an additive character on H since its threefold first row lies on the long pair. To see (2) literally on H one can instead use the lower comparison (F) in positive-packet.md. It identifies the same coefficient by varying the scalar and sections over any extension killing α with a nonzero a. In particular subtracting k_f times the true long projection now removes the **geometric** ambiguity along the long pair in the first cover character. The coefficient is independent of the scalar because both (1) and the base Tate projections are fixed geometrically. In the rotated case take the normalization on the base pair G first, and only afterwards divide by its unit g coefficient on projection to P. The other base first directions may still occur in the geometric ambiguity.

## 2. Second coordinates on the f-cover

Pass for the calculation to

    L=H(∛α,∛C,∛a),

where the notation means adjoining cube roots of class representatives. The base first coordinates of the points on both sections are constant on taking differences. On the cover all first coordinates also agree at the two sections: the two interior factors just computed have this property since [t] is in ⟨a,C⟩ and [t−1]=−[t]−C, and all exterior factors agree through depth m. Constants of the model need not have become cubes.

Use the weighted cochains of C23, long.md §4 in the form

    B_j=m_j u_j²/2 + Σ_{i≠j} m_i(−D_{ji}+u_i l_{ji}−l_{ji}²/2),

where u_j=[X−j] and l_{ji}=[i−j]. Here D_{ji} is the cochain of paper/scalarkummer.tex. On differences of sections with the same first entries the weighted contraction of B computes the second reading of (1) up to the common normalization. For this comparison no assertion that the individual B_j are additive on the arithmetic group is needed. For a fixed Galois element compare the two section lifts by writing one as the other left-multiplied by a geometric element γ. All u_j(γ) are zero. The differential of B therefore gives exactly B(γ) on the difference. The Tate cocycle calculation on the cover has the same property. On geometric elements the second character with given first character is determined up to first characters by the deck action (C23, long.md §2), and these extra terms vanish on γ. The same reasoning applies to any remaining **base** first characters in the divided pushforward by taking their base second readings. In particular (2) removes precisely the coefficient of the second long-pair reading, which need not vanish over L. The other base second differences are zero or unramified over L: on e and f this is (B) of positive-packet.md, and in the auxiliary case the extra perpendicular pair reading also satisfies that same exterior estimate. It follows that modulo unramified characters the contracted B difference computes the second f′ reading of the shortened M row. Indeed the f′ coordinate of the shortened row is z_f/λ−k_f z_g, before the second coefficient is taken. The corresponding statement on the rotated G pair follows by replacing the G reading with g plus a perpendicular reading, whose second difference is zero or unramified after restriction. The V correction and the true scalar companion do not change the f′ coordinate.

Here are the estimates on that contraction. Terms in the u_j are constant on the differences and rows j=r,s have zero weight. For j exterior and i=r,s take the cube root

    ξ³=(X−j)/(i−j)

nearest one. It is one to depth at least D_*−Lⱼ−2. The choices can be made simultaneously by fixing the denominator roots first and taking them compatibly for i=r and i=s, whose ratio cubed is one to depth at least m. Thus D_{ji} is the character of V(ξ). Its variation has depth at least m−3 by the determinant formula. More precisely if both parameters t,t₀ have depth ≥a₀≥0, then the variation has depth ≥m−3+a₀ since X−X₀ has depth ≥D_*+a₀. At depth at least three the resulting class is at most unramified.

For exterior j,i set P=v(i−j), L₁=Lⱼ and L₂=Lᵢ. The normalized roots ξ³=(X−j)/(i−j) and b³=(X−i)/(j−i) change relatively through depths at least D_*−L₁−2 and D_*−L₂−2, respectively. We verify that the D_{ji} values coincide. Write Δ for the change in ξ. The determinant formula gives relative variation of V of depth at least

    1+v(Δ)−v(1−ζξ)−v(1−ζ²ξ).

Here the two denominators at corresponding sections have the same depths by the same bounds below. If v(ξ)≤0 and L₁=L₂, then v(ξ)=(L₁−P)/3≤0 and the displayed depth is at least D_*−L₁−1. For valuation zero both denominators are units because 1−ξ³ is a unit. If L₁>L₂ then P=L₂ and ξ has positive depth, again giving at least D_*−L₁−1. If L₂>L₁ then P=L₁, ξ is a unit and the three depths of 1−ζⁱξ are nonnegative with sum L₂−L₁. The lower bound is therefore at least D_*−L₂−1. In all cases it exceeds three, and each denominator changes relatively to depth at least m−2. The same holds for b. Consequently we can take the root of V relatively equal to depth strictly greater than one at the two sections. The U factors in scalarkummer:cochains also agree relatively to depth greater than one, and their indices agree because the u_j are constant. The defining root of unity must be identical. This proves the claimed equality for all exterior pairs.

We have proved the following test. For the shortened U′ a row of positive-packet.md, including its possible unramified e error, the second f′ coefficient restricted to L is at most unramified if

    m≥6  or  both t,t₀ have positive depth at least one.           (3)

The latter alternative only matters for k=1,d=7. We may subtract a true V Kummer to remove its first V correction, since C23, long.md has put that correction in the scalar space. This does not change the test. All section choices in (3) were made before taking cohomology classes: the exterior roots nearest one also occur in the comparison for the long projection. The lifted paths to the two cyclic covers may have different endpoints; they lift the same path on the base and each uses its specified root ratio.


## 3. The smaller test when α is nonzero

Use the order β'=β+k_f α, with unordered column U′. The inclusion U′𝒟 in the first condition is (E) of positive-packet.md §4. The local β' is zero for d≥7; at d=6 both movements are unramified. Thus the two local movements span the single line of α. The test of C23, packet.md §10 reduces at this place to pure U′𝒟, since the pure middle tests have already been included. The true V𝒟 always gives zero by the adjoint scalar projection. All scalar plane statements below use true local second-letter lifts. In particular any scalar second over zero first is in 𝒟 by shortening.

On the given symmetric trial subtract a suitable multiple of the actual marked lift so that its U′ top is zero (the mark has U′ top −α). Remove any V top by its genuine scalar inclusion. The remaining first plane is a multiple of f′α. If zero, all second plane entries are scalar above zero, and the result follows. Otherwise scale to f′α. Its V second entry can be taken zero: initially the f,U plane entries through two letters are scalar Kummers and V is zero; the same holds for the actual mark by the true companion and projection. A constant plane change only takes linear combinations of these scalar cochains, so after removing V top we may remove the remaining scalar V second entry too. The middle second entry is a multiple of α² as a pointwise product plus an additive unit character. Indeed subtracting the marked lift introduces δ_J with differential zero on this local line, and its restriction is additive from Q₃, hence an anti-invariant unit class over K. This holds before the original field extensions as well.

For an integral sample satisfying (3), write y for the actual shortened row with V first removed. Its first row is

    U′ a + e u,

where u=0 unless d=6, and otherwise u is unramified. Such a middle row is itself pure by positive-packet.md §4.2. Its inclusion does not change the discrepancy being tested, since the functional kills that row separately. Write b for the f′ second coefficient of y. Because the first row has vanishing f′ entry and the first action has scalar plane, its differential is a fixed multiple of α∪u. This has a primitive inflated from the unramified quotient when u≠0, since α is then unramified too. Subtracting this primitive gives an additive character b₀. By (3), its restriction to L is unramified. Hence

    b₀ ∈ ⟨α,C,a,unramified⟩.

Indeed its restriction to inertia vanishes on the subgroup cutting out the three indicated classes; subtract a linear combination of them and it is unramified over H. All of α,C,a belong to 𝒟; the unramified character pairs trivially with α since α is a unit. Therefore α∪b₀ has zero invariant.

For clarity the last statement is precisely the required discrepancy calculation. Compute the coefficient of λ of the Hermitian cup of the trial with the actual lift y through two letters. This agrees up to fixed sign with the discrepancy, by subtracting a true lift of its first coefficient and using Kummer isotropy. The f′ first entry pairs with b and the first action on the e u term. The second V entry of the trial is zero, so the U′ component of y contributes nothing, and its other plane components are zero. These assertions use a constant integral lift of the displayed basis change, whose Gram matrix modulo λ² is the residual matrix (the extra V diagonal is divisible by λ²). If u=0 we are done by α∪b₀. Otherwise the additional additive part of the middle second entry pairs with u and gives zero by unit valuation. All remaining terms, including the α² term, the first action contribution and the primitive subtracted from b, are inflated from the unramified quotient. Their sum is a cocycle since the full coefficient and the removed cup products are cocycles. Its invariant is zero since the unramified quotient has cohomological dimension one at three. This proves the test on every sample covered by (3).

### The one exception to the estimate

Suppose k=1,d=7. Then α has first unit grade and β'=0. For C of nonzero valuation modulo three, scalar first samples near zero and the coefficient class span 𝒟 by scalarcluster:main. The samples and reference have positive integral depths, as required by (3). The coefficient class is tested by t_{U′} whose first row is pure U′τ since β'=0. Its vanishing follows by the plane-division provision of §4 below.

For C a unit class, the unramified row a is supplied by taking t of depth three and t₀ still closer to zero, using the simple-root equation with freely specified leading coefficient. Indeed [1−t] then gives the chosen unramified trace, and the coefficient cancels in the first difference. This is a sample of (3). The row U′α is supplied by the actual mark (with an optional genuine V correction) because β'=0. Its f′ second entry is a scalar second over zero, so it gives zero against the trial by scalar isotropy. The U′τ row is again handled by plane division.

These rows suffice. Over K the scalar dimension is two, spanned by α and the unramified line. Over the unramified quadratic H/K the dimension is three, so only the case C in the span of these two classes requires comment. Then C descends to K. Identify its twist with that over K; changing the cube representative does not change these Kummer comparisons. The trivial part under H/K is covered by the two base rows by restriction and corestriction. For the remaining trace-zero part choose an anti-invariant Kummer lift of a pure U′ row by averaging. The f′ second reading b is additive since the first middle is zero. It is anti-invariant for H/K, while α is invariant and this extension fixes ζ. The local invariant of their cup therefore vanishes. This completes the exceptional case.

## 4. The other movements and the plane-division provisions

If α=0 and β≠0 at three, then d=6 by positive-packet.md §4. The short gap k is at least six: at this boundary the f gap is a positive multiple of three, and gap three would give nonzero α by the ratio test of positive-local.md. Thus f′𝒟 occurs purely over every original field and on the supplementary donor by the isolated-pair calculation. In detail both original coefficients on that pair agree with the scalar one since the normalized first digit kills f; on the auxiliary field all the constants are cubes. Use the original order α with unordered f in C23, packet.md. The same smaller test with f in place of U′ follows by the identical fourth-letter independence argument, since now the ordered α discrepancy vanishes in the U coordinate. Testing on f′ is equivalent to f by the genuine V inclusion.

Subtract the actual marked lift to remove the f′ first entry of the symmetric trial, since the marked top is a multiple of f′β modulo V. Remove V by the genuine inclusion as above. It remains to test a row with first a multiple of U′β and scalar f′ second entry. Again the zero case is immediate. For a nonzero multiple, β is unramified and C is a unit. Use the depth-three sample near zero of §3 with first a equal to β up to scale. In this sample there is no unramified e error, since both parameters reduce to zero and the depth-six errors depend only on the residual difference by positive-packet.md §4.1. The second f′ entry is a character whose restriction to L is unramified by (3). It therefore lies in ⟨C,β,unramified⟩⊂𝒟. Subtract this true lift of the U′β row. The remaining second f′ entry is in 𝒟, and the desired test on f′𝒟 follows by isotropy.

Where both movement entries vanish the full test already gives zero, since the first row and the quadratic primitive are zero and the second plane entries lie in the scalar spaces over zero. This includes the supplementary place. At all split places the two additional provisions of C23, packet.md §10 with zero correction hold by restriction from Q, exactly as in paper/scalarassembly.tex after the reference to middlemore:span. More explicitly the first equation of middlefour:cochains for d_S has additive degree-two obstruction defined over Q₃ and hence zero there by local duality (Q₃ has no nontrivial cube root of unity). The pointwise quadratic middle primitive and the original line matrix are all over Q₃, including after the constant change of basis. Restriction gives solubility on each of the original fields. This also gives vanishing against every plane-division row by the connecting-homomorphism calculation of middlemore:ordered. When r=0 the stated middle primitive is zero, so its product with δ_J is zero. The away-from-three tests were already the full tests in positive-packet.md §1.

Together with the original exact comparison, the designated pure middle tests and the genuine V projection, this proves the local discrepancy requirements of the smaller ordered calculation. No change of a prescribed scalar or of an original marked Kummer was used.
