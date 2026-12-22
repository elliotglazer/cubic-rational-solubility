# C20. An isolated pair with ramified movement at three

This extends [wild-movement.md](wild-movement.md) beyond unramified lines to the remaining nonsplit case m=h of [C13/quartic.md](../C13/quartic.md) §12. It proves a local point only. It does not supply the parity adjustment for the global comparison there.

## 1. Assertion and local configurations

Use the cyclic quartic data of [descent.md](descent.md), allowing

    z²=(4−w³)/(3w),  b=(z−w)/(z+w),  c=2/(z+w),   s∈Q(z),   N(s)=−1,
    a=s³,     d=(s/c)³,    Y²=(1−a)²+4d,       x,y=(1±a+Y)/2.

Assume the same ordering action, arithmetic graph and marking. Suppose three splits in Q(z), v₃(w)=2h−1>0 with h integral and |v₃(s)|=h. Then **X(Q₃) is nonempty**.

Choose the place where v₃(s)=h. Here z∈Q₃ has valuation −h and c has valuation h. Thus d is a unit cube and a has positive depth n=6h for v(λ)=1, λ=ζ−ζ². Write K=Q₃(ζ), H=K(Y) and D for the local fixed field of γ²σ, using the convention of descent.md. Locally γ² negates Y, and σ negates λ. There are two possibilities.

* If d≡−1 modulo 3 then Y²≡−3 modulo 9. Thus H=K and D=Q₃. Both x,y reduce to −1 and all of x,y,x−1,y−1 are units. The movement p=[x/y] is zero and q₀=[x/(x−1)] has exact unit depth one, since Y has depth one and x−1 is a unit.
* If d≡1 modulo 3 then Y²≡5 modulo 9. Thus H=K(i), with i²=−1, and D is ramified quadratic over Q₃ with H/D unramified quadratic. Again all four quantities are units and p=0. Now q₀ has exact unit depth two. In fact x²−x≡1 modulo 9, so x⁸≡3x+4 modulo 9. Its difference from one has exact 3-adic valuation one since x reduces outside F₃. We have [x]+[x−1]=0, as x−y=a is of depth n, so q₀=2[x]. This proves the depth assertion.

In each case the indicated sign is in the decomposition group: it acts nontrivially on both of Y,λ, either on the common ramified quadratic or on the two separate quadratic fields. The line action over D belongs to H₃ and has trivial action on the three graded pieces. The Kummer image of the normalized graph over H is stable under Γ=Gal(H/D), by the same signed descent as in wild-movement.md §5.

Over H the inertia on the lines **factors through q₀**. Indeed after adjoining its cubic radical all finite differences are cubes, by p=0 and the product conditions d,x(y−1) cubes. In [central.md](central.md) (1) both α,β can already be taken in H congruent to one in depth ≥n−2. All ratios there are one in depth ≥n−3≥3. Thus the center becomes unramified over that extension. In particular the mark restricted to inertia factors through q₀ as well.

## 2. The scalar image

Over H the first Kummer image of the scalar elliptic E₁:z³=u(u−1) contains the full additive space H¹(D,F₃) by restriction. For H=K this was proved in wild-movement.md §2. For H=K(i) the additive characters correspond to anti-invariant cube classes under the simultaneous conjugation λ↦−λ, i↦−i. Their dimension is three: one dimension on each of the unit grades 1,2,3. Indeed the action on the first two grades is respectively minus residue conjugation and residue conjugation, and on the third it is minus identity by trace. There is no valuation contribution. The scalar image contains [ζ] and the unramified line by the same calculations as for H=K.

For the additional depth-two direction choose a residue A outside F₃ and prescribe the ordinate to be the Teichmüller lift of the cube root of A(A−1). The simple-root test gives a solution reducing to A. Writing A=t³ in the residue field, the coefficient of the class [u] on grade two is

    t(t−1)/(2t³−1),

a nonzero trace-zero element, since twice this expression is Z−Z³ with Z=1/(t+1). The calculation is [wild.md](wild.md) §4 (2); it uses only the expansion of the Teichmüller lift of A minus one, cubing the lift of t minus one. Thus the leading depth-two term is anti-invariant, and the whole class is too since all of grade three is anti-invariant and conjugation has order two. This proves the assertion. The scalar image equals this additive space by the usual index, though the inclusion suffices.

In particular q₀ is scalar Kummer. Its character is additive over D from the graded action on the graph, or directly from x↦1−y, y↦1−x under the sign.

## 3. A lift matching the ramified top

Write the mixed curve as W³=T(T−1)(T−x)(T−y), since d is a cube. The mark has top a nonzero multiple of q₀ on the x,y pair-difference axis by multisection.md §4. We produce a mixed point with that top, whose second letter on the plane agrees with the corresponding scalar lift up to additive characters, and whose second middle entry is in the span of q₀ and the unramified line.

Take a scalar difference whose first coordinate is the required multiple of q₀. We can use scalar points with finite integral coordinate u, avoiding 0,1. Indeed a single elliptic point minus infinity suffices. Replacing u by 1/u preserves the equation up to a cube factor and negates [u]. One may subtract an integral reference point sufficiently close to 0 with both factor characters zero instead of infinity, choosing the sign of the multiple appropriately. The branch points have zero first class. For each point set

    T=y+(x−y)u.

The two external factors T,T−1 differ relatively from y,y−1 in depth ≥n. Their product is a cube since y(y−1) is a cube. The gap x−y is also a cube, so each point lifts to the mixed curve. The first mixed row of the difference is precisely the desired pair row and has zero middle. Each of the four individual factor characters at both points is a multiple of q₀: for the two internal factors this follows from [u−1]=−[u], and for the external ones from the label relations. The same is true of all edge characters.

Use the notation and conventions of paper/scalarkummer.tex, Lemma scalarkummer:cochains. We compare the two evaluations on the subgroup

    I₀=I_H∩ker(q₀).

All linear characters are zero on this subgroup, so on it each D_ij is the class of V(ξ)=(1−ζξ)/(1−ζ²ξ), with ξ³=(T−t_i)/(t_j−t_i). The internal two ordered pairs give exactly the scalar answer for the difference. Their sum vanishes on I₀ by the character argument of wild-short.md §2. Here all calculations are in the maximal unramified extension with the radical of q₀ adjoined.

* For an external index first and internal index second, ξ³ is one in depth ≥n. Choose ξ one in depth ≥n−2. Then V(ξ)/V(1) is one in depth ≥n−3≥3 and hence is a cube over the unramified extension. The difference on I₀ vanishes.
* Reversing the indices does not change this vanishing. In the affine coordinate with just these two labels at 0,1, the cochain D_ij+D_ji plus the pointwise product of the two normalized linear-factor characters is a character. Its geometric restriction is a linear combination of the linear-factor characters. Those vanish on I₀ at both points. Hence the sum cancels on the difference.
* For the two external indices, ξ³ and 1−ξ³ are units, and the former changes relatively in depth ≥n. Choose roots agreeing relatively in depth ≥n−2; the denominator and numerator of V are units. The V values agree relatively to depth ≥n−1, hence give the same class on I₀.

Independence of the ξ-roots on I₀ follows from the companion cube root of 1−ξ³ as in wild-short.md. This proves that on I₀ the second mixed entry agrees with the scalar one on the chosen pair and is zero elsewhere. It holds in the graph coordinates as well, since the first entries are zero on that subgroup and λ induces the same top-to-bottom identification.

The second-entry discrepancies are actual characters on G_H. The first Picard letter is killed by every first-digit matrix, since it lies on the x,y axis, the plane block is zero, and the outgoing middle entry there is proportional to p=0. The scalar first digit vanishes. Thus the differences, including the second middle entry, are characters and vanish on I₀. They lie in the span of q₀ and the unramified line, hence are scalar Kummer by §2. As in wild-movement.md §3, adding λ times scalar points removes both plane discrepancies and produces a lift under f:A→P×E₁². Its first Kummer over H has the required top. On I₀ it has zero middle because the second middle discrepancy vanishes there and P[3] is constant there. This last claim follows from the displayed map in wild-movement.md §2 by taking a λ²-division of the lift.

## 4. Remaining corrections

Subtract this first Kummer from the marking after averaging over Γ. On I₀ the marking is zero by §1, so the difference has zero top everywhere and zero middle on I₀. These statements persist on averaging, since I₀ is normal under the sign and, on the graded spaces, the action is trivial. As in wild-movement.md §4, the remainder comes from an invariant class on M₁, and its middle is a character in the span of q₀ and the unramified line. A q₀ middle is a coboundary modulo the bottom, by the extension from the top to the middle.

An unramified middle alone can be supplied as follows. All first Kummer evaluations on P are unit classes. Over every finite extension the valuations of T−t_i are all divisible by three: for v(T)<0 they are equal, and otherwise there is at most one pair of positive depths. If these two differ, the smaller is the pair depth, divisible by three. The integral valuation at an isolated label is divisible by three by the equation. Norms and divisor moving finish the argument. By local Kummer self-duality the pure middle times the unramified character therefore belongs to the first Kummer image of P: it annihilates all units in the Hilbert pairing, and the image is its own annihilator. Take a point D₀ giving this pure row. The pair λ(D₀,0) lifts under f by the graph formula. Its first Kummer over H has zero top and the required middle modulo q₀. Indeed P[3] coboundaries here have entries in the span of q₀ by the individual label classes. Averaging again preserves this correction modulo q₀.

After subtracting the corrections the difference is represented by bottom alone. As in wild-movement.md §4, averaging and §2 of this note show that it is Kummer via the two scalar embeddings. This proves the marking Kummer over H. Its degree over Q₃ is two or four, and descent of a point follows by successive quadratic extensions.
