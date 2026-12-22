# C28. Ten ranks over the line abelianization in the minus case

Retain the hypotheses of [result.md §§7–10](result.md) with the three cube tests (VI) over k=Q(ζ). Write y=(s³−1)/(r³−1), x=y+s³, D=(r−1)³y and d=[D]=[y]. This d is nonzero and invariant under conjugation. Put

    α=[x]−[y],          β'=−J(r)−J(rs)+J(s/r)+[ζ],

where J(t)=[(t−ζ)/(t−ζ²)]. In particular α is normalized exactly as here, and β' is the value of V_e in (VIII). For b=2 the two are independent anti-invariant classes on k, and for b≥3 we have β'=0. Use F_h and K_γ as in [rank.md](rank.md), with cube classes in additive notation. The stated ranks are ordinary Mordell–Weil ranks. There is no Sha assumption or requirement that the principal model descend to Q.

**Arithmetic conclusions.**

* For b=2 the rational Fermat cubic F_{−d} gains at least ten ranks over the degree-nine abelianization K_α K_{β'} of the line field. Four come from K_α and two from each of the other three cubic subfields. The opposite twist F_d has positive rank over Q by rank.md §2, as [x(y−1)]=2d.
* For b≥3 both F_d and F_{−d} have positive rank over Q. The latter gains at least two ranks over K_α.

These are necessary restrictions. In particular this is not the full arithmetic comparison for the cubic surface. The last sections give exact ranks over the generic three-cube field, which can differ from specialized arithmetic ranks.

## 1. Shifted cubes

For v,i in F₃ put

    D_v=(r−ζ^v)³y,        G_{v,i}=(s−ζ^i)³−D_v.

The G_{0,i} are the three cubes of result.md (VI). The other six products satisfy the identities

    [D_v G_{v,i}]=−d−ivα+vβ',          v=±1.                       (1)

To prove them let V_j,H_j,C_j,L_j denote the classes of r−ζ^j, s−ζ^j, rs−ζ^j, s−ζ^j r respectively. Write A=Σ A_j and A*=Σ j A_j for each family. Then d=H−V, α=C−H and

    H_j+C_j+L_j+[3]−V+V₀=0,      β'=[ζ]−V*−H*+C*.

The latter follows by eliminating L* using the first equations. Replacing r by ζ^(−v)r in (VI) gives

    [G_{v,i}]=[3]+v[ζ]+H_i+C_{i+v}+L_{i−v}−V+V_v.

Subtract the preceding zero with j=i−v. The elementary identity A_j−A_l=−(j−l)(A*+(j+l)A) in F₃ now gives [G_{v,i}]=d−ivα+vβ', proving (1). All factors are nonzero by the open conditions in §9 of result.md.

For b=2 apply rank.md §5 with U=(s−ζ^i)³ and V=D_v. The class of UV(U−V) is exactly the right-hand side of (1), a sum of the invariant −d and the nonzero additive −ivα+vβ'. The two conjugate orientations for each i supply the rank growth over the three different cubic fields in addition to K_α.

If b≥3 take i=0. Then G_{v,0}=D_v z_v³ for some z_v in k. We obtain nonzero affine points on the rational twist F_{−d} over k, in the equation of coefficient 1/y, by taking

    U=(r−ζ^v)/(s−1),       V=−z_v U.

If both were torsion, §1 of rank.md would require z_v³=1 for both v. Then D₁=D₂, forcing (r−ζ)/(r−ζ²) a cube root of unity, impossible for finite r≠0,−1. Thus the rational rank is positive.

## 2. Two pencils in the short direction

Set t=1/s and

    B_i=(r−ζ^i)(t−ζ^(−i))(r−ζ^(−i)t)
       = r²t+t²+r − ζ^(−i)(rt²+r²+t).

Then Σ ζ^(−i)B_i=0 and

    ∏ B_i=(r³−1)(t³−1)(r³−t³).

Consequently the two pairs

    (U,V)=(r³−1,t³−1),        (B₀,−ζ⁻¹ B₁)

give the **same** product UV(U−V). Its class is ℓ=−d+α. The corresponding points of rank.md §5 on E_ℓ have Δ-values

    d,       β'−ℓ.                                                    (2)

Indeed the first is [t³−1]−[r³−1]. The second is [ζ]+V₁−V₀+H₁−H₀+C₂−C₀ by substituting t=1/s. Subtracting β' gives −(V+H+C)=−ℓ. These computations are independent of a representative for ℓ because changing that representative by a cube scales the two coordinates by a square and a cube.

When b=2 the three classes d,β',ℓ are independent over F₃. The points are therefore independent over Z[ζ] modulo torsion. To justify this, Δ kills (1−ζ)E_ℓ since it reads only the second coordinate in the Weierstrass model. All torsion contributes multiples of ℓ by rank.md §5. In a putative linear dependence modulo torsion one may divide out common factors of 1−ζ, since a point taken to torsion by this isogeny is torsion. Applying Δ to the remaining relation contradicts (2).

Passing to kK_α untwists both points to the same rational E_{−d}, in the same ζ eigenspace of a generator of Gal(kK_α/k). Their conjugates lie in the opposite ζ² eigenspace. Thus the two trace combinations of rank.md §5 from each point give **four** independent rational directions over K_α. Indeed projecting a rational relation to the ζ eigenspace gives a relation over Q(ζ) on the two original points, which implies every rational coefficient is zero. All these new points have trace zero over Q. This proves the claimed total gain 4+2+2+2. For b≥3 the first point alone gives the indicated two directions.

The check pencils_minus.py verifies (1), both pencils and (2) on 804 finite-field pairs passing the three cube tests out of 27,108 examined. See pencils-minus.txt. It checks algebraic constants and signs only, not the arithmetic realizability of any configuration.

## 3. Exact generic ranks

This section concerns independent variables r,s over C with **only** the three cube roots Z_i³=G_{0,i} adjoined, giving the field F. Write d,α,β' for the same classes as above in F*/F*³. They are independent, as also follows from the divisor arrays below. For a nonzero class in their span, the generic ranks on E_ℓ over F are

|ℓ|rank|
|---|---:|
|d|8|
|−d+α, −d−α|4 each|
|−d+uα+vβ', u∈F₃, v=±1|2 each|
|every other nonzero class in this span|0|

Here the actual rank at a number-field point need not equal the displayed function-field rank. In the general parameter family, the arithmetic gain of §2 is therefore consistent with the exact pencil dimensions.

### Lower bounds

For d there are three points on the cubic U³−V³=D with U=s−ζ^i and V=Z_i. There is one more. Choose w with w³=x(y−1)/y² by taking a rational factor times Z₀Z₁Z₂. Such a factor exists since the product of the three G_{0,i} is

    27 (s³−1)((rs)³−1)(s³−r³)/(r²+r+1)³,

which differs from x(y−1)/y² by a cube. Then

    U=r y(r−1)/s,       V=w y(r−1)/s

gives another such point, since r³−w³=s³/y². On dividing coordinates by ∛D the maps to U³−V³=1 are nonconstant. For example the first three U³/D vary with r, and for the fourth U³/D=r³y²/s³ is nonconstant. Their elliptic differentials transform under the independent rotations of the Z_i by the three coordinate characters and their sum respectively, so the four maps and their ζ multiples are independent.

For −d+α use §2. The two pencils are independent even on the level of differentials, since the ratios (r³−1)/(t³−1) and B₀/B₁ are algebraically independent. At r=0 and generic t the first has zero r derivative and nonzero t derivative, and the second has nonzero r derivative, using the second expression for B_i. The first Weierstrass coordinate cubed after untwisting is −27UV/(U−V)², a nonconstant function of the ratio for each pencil. The substitution r↦1/r leaves every G_{0,i} and D invariant and sends α to −α modulo the three cubes by their product relation, giving the opposite case. Finally the six pencils of §1 with v=±1 all give nonconstant maps, since D_v/(s−ζ^i)³ varies with r.

### Upper bounds

We describe the finite cohomology calculation to make the upper bounds reproducible. On P¹×P¹ take the twelve boundary curves V_j,H_j,C_j,L_j from §1 (now denoting divisors). Take the maximal elementary cubic cover unramified off them, using all linear combinations of these divisors whose bidegrees vanish modulo three. This construction works because the Picard group of P¹×P¹ is the free group on the two rulings. Blow up the nine grid points (ζ^i,ζ^j) and the four corners in {0,∞}². The reduced boundary then has only simple crossings. The normalization in the indicated maximal cover is smooth. Indeed the only relations among its inertia vectors are the two bidegree relations, and a nonzero combination of those has support of size at least six. Thus every collection of at most four initial inertia vectors is independent. Each new exceptional has the sum of the incident vectors, independent of each individual one. At every crossing the two independent roots give local coordinates by taking cube roots of the two parameters.

For an active character let m_i be its values, in {0,1,2}, on the twelve original meridians. Let (3a,3b) be the bidegree of the weighted sum of the twelve divisors. On the blown-up base the eigensheaf in the direct image of the structure sheaf is

    O(−a,−b)(Σ c_P E_P),         c_P=floor(Σ_{i through P} m_i /3).

In fact an eigenfunction is a rational function of the base times the chosen cubic radical. At a divisor with valuation n in the radicand one may allow a pole of order floor(n/3) in that rational function. Applying this on each original and exceptional divisor gives the formula, with pullback understood for the two ruling degrees. Each c_P is at most two. Thus the first cohomology dimension is

    h¹(O(−a,−b)) + |S| − rank(ev_S on O(a−2,b−2)),

where S consists of points with c_P=2. For example, this follows by the exact sequences of the exceptional divisors: a coefficient one changes no Euler characteristic and a coefficient two subtracts one. Global sections do not increase. By Serre duality the second cohomology is the space of forms of bidegree (a−2,b−2) through S. The initial h¹ is zero except when a or b vanishes, in which case it is max(0,a+b−1).

An elliptic map of a twist ℓ over F becomes a map to the constant E_1 on this maximal cover. Pullback of its holomorphic differential transforms under the subgroup fixing F by ℓ, exactly as in generic.md §3. By complex conjugation and Hodge decomposition, the available complex dimension is the sum of h¹ of the structure sheaf in the **opposite** characters extending −ℓ. This gives an upper bound twice that dimension for the rational rank by the period argument of generic.md. In particular this calculation is about allowable periods, not all rational cohomology of the surface.

For the exact enumeration take ℓ=d₀ d+uα+vβ'. Set k=−d₀,m=−u,n=−v, and vary a triple A_i in {0,1,2}³ for the three added radicals. The four rows of meridian values are

    V_i = −k−1_{i≠0} ΣA_j−ni,     H_i=A_i+k−m,
    C_i = A_i+m−ni,               L_i=A_i+ni,

with each value taken modulo three in {0,1,2}. Independence of the six characters follows immediately by setting the rows to zero and comparing C_i with L_i, then H_i. Grid incident weights are V_i+H_j+C_{i+j}+L_{j−i}. The two off-diagonal corners have all three C weights, and the other two have all three L weights. Remaining crossings do not require blowup. The script dimension.py forms the evaluation matrices directly over Z[ζ] and uses fraction-free elimination. For d the sum of h¹ is four, for −d±α it is two each, and for the six other entries of the table it is one each. All other sums vanish. See dimension.txt. This proves the claimed generic ranks.
