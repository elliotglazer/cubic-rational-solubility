# C20. A triple cluster and a split sign over the Sylow base

Use K=Q₃(ζ), λ=ζ−ζ², v(λ)=1. This is another local solution for cyclic quartic data. The choice of **one twist** is useful in the proof.

## Proposition

Use an ordered normalized graph over K as in multisection.md. Suppose the underlying cubic descends to Q₃, with the remaining involution acting trivially on the ordered labels and with graded signs (−,+,−) on its first kernel M, in bottom, middle, top order. Assume as in descent.md that the normalized Kummer image is stable under this involution, including after scalar twists from Q₃. Assume the labels x,y,0,1 are integral in K, all their differences are cubes,

    x+y−1 ≢ 0 mod λ,

and that the line action over K is unramified. Then X(Q₃) is nonempty.

The argument applies in particular to the data of [wild-isolated.md](wild-isolated.md) §1 with |v₃(s)|=m>h. Indeed in the place with v₃(s)=m the element d=(s/c)³ has λ-depth 6(m−h)>0 and a=s³ has depth 6m. Thus Y²=(1−a)²+4d is square over Q₃; we may take x and y both reducing to zero. Then both have depth 6(m−h) and x/y is one in depth 6h. This follows from the equation y(y+a−1)=d, and choosing the small root. Both y−1 and x−1 are cubes, so d and the ratio show that all differences are cubes. In central.md (1), the roots α,β can be taken one in depth at least 6h−2, and all three ratios are one in depth at least 6h−3≥3, so the center is unramified. Ordinary conjugation σ fixes all labels since Y,z lie in Q₃. Its action and Kummer stability follow from descent.md §1. The sign over the Sylow base is split in this case. No global index argument is supplied.

## 1. The selected twist

The line action over K is central by the vanishing movement. If trivial, the marking vanishes there. Otherwise its marking over K has zero top and nonzero unramified middle l, by the same residual calculation as in wild-short.md §1. Write the filtration as U⊂M₁⊂M, with middle quotient M₁/U. Here M₁ is constant over K because the movement is zero.

Use the rational unit C=−2 and take the common twist for which the scalar and Picard curves are

    E_C: Z³=C T(T−1),       P_C from W³=C ∏(T−t_i).

The first notation also denotes the elliptic Jacobian with origin infinity. Write S=P_C×E_C² and use the graph quotient q:S→A of multisection.md on this twist. The scalar first Kummer contains the unramified line and [C]. The latter follows by evaluating the rational branch torsion, since the edge difference is 1 and the coefficient is C. For the former use T=1/u, so (Zu)³=C u(1−u). Prescribe Zu of depth one and a reference of depth three, solving for the small roots. Their first difference gives a nonzero multiple of the unramified line. Here and below a unit one in depth three has unramified class, nonzero at exact depth three for K whose residue field is F₃.

We produce a point D₀ of P_C with first middle l and first plane entries unramified. Take T=1/u in

    u=C z³ ∏(1−t_i u),    z=1/(Wu).

Again use depths one and three for z, and small roots of depths three and nine respectively. The differences of the linear-factor evaluations [1−t_i u]−[u] are unramified by the equation. On the named middle their leading depth-three residue is a nonzero multiple of x+y−1, which is nonzero on reduction by hypothesis. Thus the middle first difference is a generator of the unramified line. Taking the appropriate nonzero multiple gives l in the graph coordinates, allowing for the fixed common scalar in the identification of the middle. Choose scalar differences D₀′ on E_C² from the same near-infinity construction, with first entries matching the plane of D₀ through the gluing B modulo λ.

## 2. Reading the bottom on inertia

Take the λ²-Kummer cocycle of (D₀,D₀′) in S[3]. Applying q to this cocycle gives values in M, since the first plane letters match. It is a first Kummer: if Y is a λ²-division point, λq(Y) is rational and q(Y) is its λ-division. In graph coordinates the resulting cocycle has zero top, middle the first middle of D₀, and bottom the discrepancy of the second plane letters. More explicitly, writing q on Tate lattices as multiplication by λ into the graph, a point represented by (m e+v₀,v₀′)/λ² maps, when v₀′≡Bv₀ modulo λ, to the residual coordinates

    ((v₀′−Bv₀)/λ,   m,   0) modulo λ.

Here the third graph coordinate before reduction is λv₀. In particular changing a second lift of a fixed first pair changes only the bottom.

Write L=K(∛C), and I′ for inertia over L. On I′ the three-torsion of both factors is constant, and all individual linear-factor characters in our constructions vanish. Indeed the coefficients are cubes there, the differences are cubes in K, and the corrections to multiplicative constants in the small-u expressions are one in depth at least three, hence cubes over the maximal unramified extension. By paper/scalarkummer.tex, Lemma scalarkummer:cochains, each second component here is a sum of characters of

    V(ξ)=(1−ζξ)/(1−ζ²ξ),       ξ³=(T−t_i)/(t_j−t_i)

on that inertia group, taking differences of the two evaluations. We have v(ξ⁻¹)≥1, since the labels are integral and v(u)≥3. Thus V(ξ) differs relatively from its limiting value at infinity in depth ≥2, by the determinant of the fractional linear function. The limiting value cancels in each difference. Consequently the bottom restricted to I′ is represented in the maximal unramified extension of L by units one in depth at least two (still v(λ)=1). Changes from the cochain basis to the graph basis preserve this bound: on I′ every first letter vanishes.

Subtract this first Kummer from the marking over K. The remainder is a bottom character, since both have zero top and the same middle. The marking itself vanishes on I′ because it is unramified. The bottom character therefore has the depth-two bound on I′ just obtained.

## 3. Removing the remaining characters

Average the construction for the involution over Q₃. The Kummer image is stable, and the depth bound persists under averaging since C is rational. The bottom character may thus be taken invariant as a class with values in U. Since the graded sign on U is negative, its entries in cube classes over K are invariant under field conjugation. They are spanned by [C] and [3]. Indeed the principal-unit grades have signs −,+,− and the valuation gives the remaining direction. The class of −2=1−3 has exact depth two.

The depth bound on I′ excludes [3]. Here is a direct check keeping track of the ramification in this assertion. Take t=∛C−1 so

    t³=−3(1+t+t²),      v(t)=2/3.

The valuation follows by the cubic expansion, and L is totally ramified of degree three over K. Over the maximal unramified extension of L the class of 3 is −[1+t+t²]. In the integral valuation 3v the latter unit differs from one in exact depth two. It cannot be made one to any greater depth by a cube. Indeed the root of an adjusting cube would reduce to one and its cube would differ from one by depth at least three. Thus no nonzero multiple of [3] satisfies the depth bound ≥6 in that valuation. Since [C] vanishes over L, the invariant bottom entries are all multiples of [C]. Those are first Kummer through the two embedded scalar factors by §1. The marking is therefore Kummer on this single twist. By the Fano criterion X(K) is nonempty, and the quadratic extension gives X(Q₃) nonempty.

## 4. Crossed isolation and a possibly ramified center

There is a complementary untwisted argument when the closest pair crosses the named partition. In the same ordered graph let x,y be rational over Q₃ and suppose

    v(y)≥6,       v(x)≥v(y)+6,

with all finite label differences cubes. Assume as above the local sign preserves every label. Then **X(Q₃) is nonempty**. The central character is allowed to be ramified here.

Indeed the local line action on K is central. On M₁ the middle marking is an additive character l over Q₃ since the sign on the middle is positive, and the center acts trivially on M₁. Its class over K belongs to the anti-invariant space generated by [ζ] and the unramified line. If the center is nontrivial l is nonzero, and by the coboundary argument of wild-short.md §1 the mark is represented by l times the middle basis vector alone. Use the scalar and mixed coefficient one.

Realize a desired scalar multiple of l on z³=u(u−1) with two integral points off the branch locus, as in wild-isolated.md §§2–3. Lift to mixed points at T=xu. Indeed the factors T−y,T−1 agree with −y,−1 relatively in depth ≥6 and the gap x is a cube. In the first Kummer the new row is supported on the difference of x and 0, the actual isolated pair. This vector (1,0,−1,0) in named order has nonzero middle component by dot product with (1,1,−1,−1). Scale the trial to have exactly l in the middle. Pick simultaneous scalar differences on E₁² matching the first plane through the graph.

For these lifts the second entries of the mixed pair agree with the scalar ones on inertia intersected with ker l, with other entries zero on this subgroup. The two-label argument of wild-isolated.md §3 applies without change to all terms involving an internal label. For clarity, for an external label first the quantity ξ³ differs from one to depth ≥6 because T/y and x/y have depth ≥6. For the two external labels y,1 in that order, ξ³=(T−y)/(1−y) has positive depth and changes relatively in depth ≥6. The V change is a cube over the unramified extension by the determinant estimate. In the opposite order ξ³=(T−1)/(y−1) is one in depth ≥6 and again the same estimate applies. Every individual character on this subgroup vanishes and reversal handles the opposite terms as before. Thus any discrepancy in the second plane is in the span of l and the unramified line, both scalar Kummer.

Apply q directly to the λ²-Kummer of these differences as in §2. This gives a first Kummer with zero top and desired middle l. Its bottom is the discrepancy just computed, which can be removed through the embedded scalar factors. This proves the claim.

Here is its application to the quartic data with v₃(w)=0. Then w≡1 mod 3 and z is a unit at a split place of the quadratic field. Choose z≡1 there, so k=v₃(b)≥1 and c is a unit. Suppose m=|v₃(s)|>0. We may use s or 1/s to take positive valuation: the substitution replaces Y by Y/a and x,y by x/a,(x−1)/a, induced by the affine normalization T↦(x−T)/a. It preserves the partition up to exchange, uses a cube slope and leaves the ordered graph comparison unchanged. Now

    Y²=(1+a)²+4b³d,      d=(s/c)³.

This is square over Q₃. Choose the root making x small. Then x(1−y)=−b³d implies v(x)=6(m+k), while y=x−a has depth 6m. Both x−1 and y−1 are cubes, and the two product conditions give the remaining cube differences. The local involution fixes the labels, so the preceding result applies.
