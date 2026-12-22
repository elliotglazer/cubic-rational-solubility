# The positive-short label configurations with a nonzero first digit at three

Use [result.md §1](result.md), full scalar H₃ over Q with lengths (2,2b), b≥2, and u_f≡+1. Let K=Q₃(ζ), λ=ζ−ζ², v(λ)=1, Z=[ζ] and 𝒩 the unramified line in S=K*/K*³. Assume **at least one of α and ρ is nonzero locally**. Use the ordinary Picard model when available and otherwise the auxiliary six-label model of [six-rank.md §1](six-rank.md). All assertions refer to local cube classes. In particular the first movement and opposition are respectively anti-invariant and invariant, and so is the second movement anti-invariant when b=2. A unit of K is a cube exactly when congruent to ±1 through depth four. Depth three units give 𝒩.

We prove that a positive pair with nonzero long projection is isolated by depth **at least six**. When its depth is exactly six, all finite label distances have valuation divisible by three in the indicated coordinates, there is no triple edge, and at least one of α and the second movement is a nonzero unramified character. The required projections and formula for the depth-six errors are in [positive-packet.md](positive-packet.md). The argument uses the positive-gap lemma of [triple.md](triple.md).

## 1. Ordinary principalization

Use x,y,0,1, with g on x,y. Set

    A=[x]=[y],     B=[x−1]=[y−1],      α=A−B,    ρ=A+B,

with the harmless normalizations of the movement and opposition. Thus B is the conjugate of A, and δ=x−y is a cube. We claim that

    v(x)=v(y)=v(x−1)=v(y−1)=−h ≤ 0,
    d = v(δ)+h ≥6.

If d=6 then h≥3 is divisible by three and α or the second movement is nonzero unramified. In particular f has gap h, possibly zero in the general case. In addition h=2 is impossible.

### 1.1. Heights

For z either x or y, v(z) and v(z−1) agree modulo three. If one has positive valuation, that valuation is three: a greater multiple would make the other factor a cube, hence both A,B zero. In this case ρ=0 and α is nonzero unramified. If both factors are units then z reduces to −1. If α is unramified or zero, then z/(z−1)≡−1 modulo λ³, so z≡1/2 modulo λ³. In particular the invariant ρ=[z(z−1)] is [2] in this case, by taking (2z−1)²−1. If v(z)<0, the class α is −[1−1/z]. Consequently its behavior at heights −v(z)=1,2,3,≥4 is respectively ramified of first grade, impossible by anti-invariance, nonzero unramified, zero.

A label near 0 or 1 can therefore only have its partner near 0 or 1 or at height three. Height three is impossible because δ then differs from the more distant label by a relative unit of depth six, forcing its class zero. The two near the same endpoint are prohibited by triple.md §3. For opposite endpoints take v(x)=v(y−1)=3. Since δ is a cube we have x≡y−1 modulo λ⁴. Take the adapted roots R³=x/y and S³=(x−1)/(y−1). Both R and 1/S have depth one with opposite leading residues after division by λ. Then

    φ(R)+φ(S)−2Z = φ(R)−φ(1/S),      φ(t)=[(1−ζt)/(1−ζ²t)],

has nonzero second grade, by the determinant of the fractional-linear expression. By [result.md §3](result.md) this expression is zero when b≥3 and proportional to the anti-invariant second movement when b=2. Both are impossible.

If just one label has negative valuation, its height is divisible by three, and its class is zero or unramified by the difference cube. Thus ρ=0. Its α is zero or unramified, so the other label with both factors units would give ρ=[2], impossible. If both have negative valuations and different heights then α=0 by the height rules, and the larger height exceeds the smaller by a multiple of three. Again the difference cube makes the more distant label unramified or a cube, contrary to A=B≠0 invariant. This proves the equal heights. Since x/y is a cube we have d=0 or d≥4, and d≡h modulo three.

### 1.2. Short gaps

Use (I),(III) of [result.md §§3–4](result.md) and the signed conclusion for (II) of §1.1. For roots R,S define T=S/R and

    Δ_R=φ(R)−Z,   Δ_S=φ(S)−Z,   Δ_T=φ(T)−Z.
    I=Δ_R−Δ_S−Δ_T,       J=Δ_R+Δ_S,
    H=[λ(R−S)/((R−1)(S−1))].

On replacing R,S by ζᵏR, ζˡS, the changes are

    I ↦ I−(k+l)α,
    J ↦ J+kA+lB,
    H ↦ H−(l−k)Δ_T+kΔ_R+lΔ_S+(k+l)(lA+kB).                 (1)

Indeed [1−ζʲR]=[1−R]−j φ(R)+j² A, and the corresponding classes for S,T use B,A+B. In particular the depth of H modulo three cannot change if k+l=0 and the three Δ terms are unit classes. These formulas permit testing arbitrary nearest roots before using the adapted phases.

If d=0 both labels have negative valuation of height h divisible by three and opposite leading residues. Height three would make −[1−1/z] different for the two labels, and h=0 cannot give opposite residues since both labels would reduce to −1. Therefore h≥6, A=B is invariant. Choose R,S nearest −1. Their deviations from −1 have depth ≥2, so Δ_R,Δ_S have depth ≥3. The root T is nearest one and v(T−1)=h−2 since v(T³−1)=h. Thus Δ_T also has depth ≥3. The required anti-invariance of J forces k+l=0 since A=B≠0. But the valuation of H is 1+h−2≡2 modulo three, impossible by (1).

Assume d≥4. Choose R=1+r,S=1+s nearest one, so

    v(r)=v(s)=d−2,             v(T−1)=d+h−2.

The depths of the unit expressions for Δ_R,Δ_S,Δ_T are d−3,d−3,d+h−3 respectively, by the determinant of V(t)=(1−ζt)/(1−ζ²t). For d=4 or 5 the heights are nonzero modulo three. Since J must have zero valuation modulo three, (1) gives k+l=0. Thus the class of H is unaltered: for h≥4, Δ_T=0 and Δ_R=Δ_S by the determinant. For h=1, necessarily d=4, and this case is impossible already from I. Indeed Δ_T has exact depth two, and Δ_S−Δ_R=Δ_T modulo depth three by the product identity of [positive-packet.md §2](positive-packet.md), since R,T are one to depth at least two. This proves the impossibility with k+l=0. Height two was excluded.

For h≥4 and d=5, J=2Δ_R has nonzero second grade while the phase change vanishes since A=B. For h≥4 and d=4 put F(r)=1+r+r²/3 and F(r,s)=1+r+s+(r²+rs+s²)/3. Then

    H=[F(r)F(s)/F(r,s)]

since the omitted factor is −3λ/δ, a cube. Indeed R³−1=3rF(r), and similarly for S and R³−S³. The numerator differs from the denominator by

    2rs/3+rs(r+s)/3+r²s²/9,

of exact depth two. The denominator is a unit, so H cannot vanish.

Finally d=6 implies 3 divides h. If h=0 all three Δ are nonzero unramified, and Δ_S−Δ_R=Δ_T by the product identity. Hence I is nonzero unramified. Equation (1) requires k+l≠0 and α nonzero unramified. But then ρ=[2] by §1.1, so the change of J has nonzero invariant part, impossible. If h≥3, the depth assertions give Δ_R=Δ_S nonzero unramified. At h=3 the first movement is already nonzero unramified. At h≥6 we have A=B invariant nonzero, so (1) and anti-invariance force k+l=0 and the adapted J nonzero unramified. This proves the claim. At d=6 the two pairs are close on opposite sides at depths h and d, with the singleton infinity, so there is no finite triple separated from the other labels. All distances have valuation divisible by three.

## 2. Auxiliary six-label model

Use [six-rank.md §1](six-rank.md), with the positive line G in the g,E plane at 0,∞. The other line G′ there is the difference on 34, and f is the difference on 12. If u_g≡+1, take G=g and G′=E. If u_g≡−1 the two lines are the two combinations g±E up to nonzero residual factors. In this section h denotes the signed opposition **class**, not the positive height of §1. With t₃=1 all four tᵢ are cubes. Put lᵢⱼ=[tᵢ−tⱼ]. We have

    (l₁₂,l₁₃,l₁₄,l₂₃,l₂₄,l₃₄)=(−h,h−α,h−α,h+α,h+α,−h).        (2)

For adapted roots aᵢ³=tᵢ, (1) of six-rank.md gives

    Σ_{j≠i}(φ(aⱼ/aᵢ)−Z)=β' eᵢ,    e=(1,1,−1,−1),
    Σ_{i<j}[aᵢ−aⱼ]=Σ_{i<j}lᵢⱼ=−h.                             (3)

Here β' is proportional to the second movement if b=2, and zero otherwise. It is anti-invariant. These formulas apply also to the rotated axes.

### 2.1. All four labels occupy the same disk

The valuations of the labels are multiples of three. Unequal valuations give a difference class that is unramified, nonzero precisely when the gap is three, by dividing by the larger label in absolute value. Thus if the valuations are not all equal, (2) makes h zero by invariance. There is also a cross edge joining different valuations, forcing α to be nonzero unramified. Every cross edge of unequal valuations then has gap three; within either designated pair a positive gap in the valuations is at least six.

If each pair has constant valuation, the two members of 12 have equal leading residues by l₁₂=0, since opposite leading residues of unit cubes have difference class [2]. The two classes l₁₃ and l₂₃ would then agree by the valuation gap, impossible. If one pair has unequal valuations, both labels of the other pair must be within three of each of them. Hence the heights v(aᵢ) are q,q+1,q+1,q+2 for some integer q, with the middle pair a designated pair. The difference of these middle roots has valuation q+1 plus an integer congruent to one modulo three. Indeed the ratio of the original labels is a cube differing from one at positive depth m divisible by three, with m≥6 by equality of the designated difference class to zero. A root of this ratio differs from one at depth one or m−2. The other five differences of roots have exactly the smaller height of the two entries. Thus the sum of the six valuations is 6q+4 modulo three, contrary to (3). This proves equality of all four valuations, necessarily zero.

If any two residues are opposite, their difference has class [2]. If a cross edge has this property, h=[2] and α=0. No designated pair can then have opposite residues since its class is −h. Otherwise every cross edge has equal residues and all four are equal. In the remaining possible split 12 against 34 both designated gaps are positive multiples of three and ≥6. Both internal root differences have valuation congruent to one modulo three as above, whereas the four cross differences are units. This gives valuation two modulo three on the left of (3), impossible. Hence all four labels are one modulo λ⁴.

### 2.2. The minimum depth d is at least six

Put d=min v(tᵢ−tⱼ) over the six differences. This is precisely the isolation gap of G: use 1/(T−tᵢ) for an index i attaining the minimum with some other label. Then 0,∞ become two finite points separated by a unit, whereas all their distances to the other finite labels have valuations at most −d.

Suppose d is four or five. The edge valuations in (2) force **all** cross edges to be at depth d, both designated edges deeper. Indeed a designated edge at the minimum cannot form a triangle with the other two edges strictly deeper, whereas a cross edge at the minimum together with the strictly deeper designated edges forces all cross edges to the minimum. The two possible valuations differ modulo three since α has valuation zero and d is not a multiple of three.

We adapt [C13, sextic.md §10](../C13/sextic.md), now with a possibly nonzero right side β' e in the row equation. Choose nearest roots Aᵢ≡1 modulo λ², and let aᵢ=ζ^{uᵢ}Aᵢ. Write

    Fᵢⱼ=φ(Aⱼ/Aᵢ)−Z,     qᵢ=Σ_{j≠i} Fᵢⱼ,
    P(A)=Σ_{i<j}[Aᵢ²+Aᵢ Aⱼ+Aⱼ²].

Let L be the Laplacian with edges lᵢⱼ. The phase identities as in that section give

    q+Lu=β' e,                 P(A)+uᵗLu−uᵗq=0.                (4)

Indeed the change of Fᵢⱼ is (uᵢ−uⱼ)lᵢⱼ, and the change of each quadratic-factor class is (uᵢ+uⱼ)Z+(uᵢ−uⱼ)²lᵢⱼ−(uᵢ−uⱼ)Fᵢⱼ. The sum of the first terms vanishes. By (2) the operator L is a nonzero constant times h eeᵗ plus a nonzero constant times α(efᵗ+feᵗ), f=(1,−1,0,0). Since q and β' are units in the valuation sense, taking valuations in (4) forces u⊥e. Thus uᵗLu=uᵗq=0, and P(A)=0. If d=4, write this sum as the sum of [1+(Aᵢ−Aⱼ)²/(3AᵢAⱼ)] by cancellation of the other factors. Each of the four cross edges has the same nonzero second grade, and the remaining two contribute nothing at that grade. This contradicts P(A)=0. If d=5, the two cross terms in each row have the same nonzero second grade by the determinant of V and v(Aᵢ−Aⱼ)=d−2. The internal terms lie strictly higher. Yet β'e−Lu is anti-invariant because u⊥e, impossible at the second grade. Thus d≥6.

### 2.3. The boundary d=6

Write bᵢ for the residue of (tᵢ−1)/λ⁶. The vector q in (4) is a fixed nonzero unramified class times the projection of (bᵢ) along constants onto the sum-zero space. Indeed the first variation of V at one has depth −1, and the difference of the nearest roots starts with (tⱼ−tᵢ)/3 at depth at least four. The sum over j projects off the constants since four is one in the residue field. In particular q≠0. Equation (4) implies b₃=b₄.

In fact b₁=b₂. Otherwise the f component of q is nonzero unramified, so α is nonzero unramified and u is not perpendicular to e. The e component of (4) then forces h=0 by invariance. The common residue b₃=b₄ cannot equal either b₁ or b₂, since a triple comprising 34 and just one f label is forbidden by the sign test of [triple.md](triple.md): its vector is perpendicular to the g,E plane, isotropic in e,f and moved by the sign. Thus b₁,b₂,b₃ are distinct. Put W=(t₁−t₃)/(t₂−t₃). Then W reduces to −1 and [W] is unramified by (2), so W is −1 modulo λ³. Consequently [W−1] has nonzero invariant part [2], whereas (2) and h=0 give an unramified class. This proves the assertion.

Both designated pairs therefore lie in disks of depths at least nine, since all pair differences have valuation divisible by three. In particular α is zero or unramified by comparing the two cross differences to a given label. The e equation of (4) shows that β' is also zero or unramified, since the invariant contribution must vanish. If α=0 this equation forces β'≠0 by q≠0. There is no triple edge since the only three proper terminal disks of size at least two are the designated pairs and the outer pair 0,∞, viewed in the unrooted tree. This completes the claimed classification.

## 3. Both long pairs in the auxiliary model, and the short gap

The proof of §2 applies a second time with G and G′ interchanged. If the new G is the true E, (3) holds with zero right hand side in the first equation, by [C13, sextic.md §9](../C13/sextic.md). In the rotated case take the other combination in [six-rank.md §1](six-rank.md). The first equations (2) use the same signed classes up to relabelling signs; their invariance types are unchanged. The critical sign test excluded the triple containing G′ and one f label because its line is e±f, independent of the swap. Thus **both positive pairs in the long plane are isolated with gaps at least six**.

In particular the four cross distances between 12 and 34 have the same depth d. Indeed the two members of 34 are closer to one another than to either of 12. Unequal depths to the two members of 12 would give the prohibited triple 34 with just one f member. Thus the short gap k=v(t₁−t₂)−d is nonnegative, and v(t₃−t₄)−d is at least six. The ratio (t₁−t₃)/(t₂−t₃) has class α by (2). At positive k it differs from one to exact depth k, hence k=1,3 or ≥4 by anti-invariance. In the ordinary case the same list holds by §1 with k=h. In either model k=0 is allowed here.

After replacing the four labels in the auxiliary disk by normalized Picard labels using 12 as 0,1 and 34 as x,y, the heights in §1 are therefore equal to k. The first condition on the complement of G agrees with the normalized Picard first condition by the integral samples and pole argument of [C13, sextic.md §4](../C13/sextic.md), once the G coordinate separates. This separation follows from the isolated pair calculation for G. For the first condition on e,f only one may also remove G′, which separates by the same argument. In the rotated case the orthogonal splitting into g and the true E gives the same e,f summand.

No positivity or finiteness hypothesis on a Tate–Shafarevich group entered this classification.
