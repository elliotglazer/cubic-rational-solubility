# C20. Extension at three to arbitrary ramification

This extends the local sufficient condition in [wild.md](wild.md) to arbitrary finite extensions of Q₃(ζ) with the same type of pair separation. The proof uses all the valuation depths, including those strictly between integral λ-depths. It is independent of the quartic parameter identities.

**Proposition.** Let K be any finite extension of Q₃(ζ), v its normalized discrete valuation, e=v(λ) and k its residue field of degree f over F₃. Use an ordered arithmetic graph as in multisection.md and its H₃ marking. Suppose all nonzero differences among x,y,0,1 are cubes, v(x−y)=0 and

    v(x)=v(y)=−n,        n≥3e.

Then the underlying cubic surface X has a K-point. In fact its normalized untwisted graph already has Kummer marking. This conclusion requires all the cube hypotheses over K. It does not concern every wild completion of an arbitrary scalar surface.

## 1. The center and the choice of test

Use (1) of central.md. The two cubic ratios A,B there are both one in depth n, with A−B in depth 2n. If n>3e take their roots α,β closest to one. They differ in depth 2n−2e and all the factors in the central formula are one beyond depth 3e. Thus the action on lines is trivial. If n=3e choose the roots so their difference has depth 4e. In fact the quotient A/B has a cube root that close to one by Hensel or logarithms. All three distances of each root from 1,ζ,ζ² have depth e, since their product has depth 3e and these three centers are equidistant in depth e. Formula (1) of central.md then shows that the central character belongs to U_{3e}, the last unit line, hence is unramified. Indeed on 1+λ³t the cube test is solvability of z³−z=t in k, by the substitution 1+λz and Hensel. The residue degree f is at least two in the case n=3e, as x/y is a cube and (x/y−1)/λ³ has nonzero residue of trace zero.

We may assume n=3e. The sufficient condition of wild.md §1, the division functions of §2 there and their local duality proof are unchanged. We must show that m vanishes for every P(K)-point with zero first middle coordinate. Here P is the mixed Picard Jacobian. We write S for the scalar Kummer image from u(u−1)=w³, evaluated by u on points less infinity. All these classes are units and S has dimension 1+ef over F₃ by the formal-group index calculation. As the curve is elliptic with rational infinity, single points give the full group. Branch points contribute zero. The allowed operations u ↦ 1/u and u ↦ 1−u preserve the scalar equation up to a cube and act on the evaluated class by a sign. Thus it suffices to use u with v(u)>0 or with u,u−1 both units.

## 2. Producing the required three copies of S

Use G₁,G₂ and the two regions of wild.md §3. In each region we realize scalar rows up to the last unit line, in the f₂-axis or the middle respectively. The other coordinates will lie on the last line.

For units u,u−1 with residue ū outside F₃, solve G_i at a point congruent to u in depth 3e, keeping the scalar ordinate or its square as appropriate. The unit derivative permits this because G_i differs from L(u)^i by terms in depth 3e, L(u)=u(u−1). If ū=−1 keep u itself. All correction factors are cubes: they are of the form 1+a u₀ with v(a)≥3e, 1+a a cube, and the residue of u₀ in F₃. This follows directly by dividing G_i by L^i, since 1−1/x, 1−1/y and y/x are cubes. Such a correction has class linear in the residue of u₀. Thus the first equations on these points are unobstructed also at the critical residue.

If v(u)>0 take t=u in the first region and t=x/u in the middle. The first-region factors correcting L are now one beyond depth 3e; in the middle the ratio G₂(1/u)/L(1/u)² is

    (1−u/x)(1+(x−y)u/(x(1−u))),

again a cube. The main coordinates modulo U_{3e} in the three calculations are nonzero scalar multiples of [u], by the formulas for e(t),f₁(t),f₂(t) in wild.md. The first-region e is in U_{3e} and f₁ is zero, since the external factors differ only beyond depth 3e after constant cubes are removed. Both plane coordinates in the middle region are in U_{3e}. If v(u)≥3e the class [u]=−[1−u] already belongs to the last line, so this last subset of scalar points can be omitted.

At residues a outside F₃ the variation of the ordinate by 1+λw, as in wild.md §4, realizes a pure last line in each region. Explicitly, for a chosen residue a such points exist by choosing the ordinate with cube reducing to L(a)^i and applying Hensel. The coefficient of the change in [u] in depth 3e is

    (a−1)/(i(2a−1)) · (w³−w).

All other coordinates already in U_{3e} remain unchanged as the variation in their correcting factors has depth at least 6e. Taking trace shows that the displayed expression can be nonzero in the last line because the multiplier is outside F₃. This uses f≥2. In particular the middle has a pure last line realized by differences of noncritical points.

Interchanging the two pairs by the affine normalization of wild.md §4 gives the other plane axis. The dimension of P(K)/λ is 3(1+ef). We have exhibited a subspace of the first Kummer image of that dimension, by first taking the three pure last lines and then the three copies of S modulo the last line. In particular every first coordinate is a unit, m kills λP(K), and changes of the chosen division by first-kernel torsion do not affect m. By subtracting multiples of the pure middle last line from the first-region rows and their pair transposes we obtain all pure plane rows. The sufficient test reduces to showing m zero on the noncritical points giving that middle adjustment and on the first-region points just used.

## 3. Valuations

Use R,α,β,H,U,f from wild.md §2 for each cross function separately; α,β here are the roots used in (1) of wild.md, different from the center roots of §1 above. All valuations in what follows extend v. The noncritical calculations in wild.md §3 multiply the stated valuations by e. In particular on these points m is zero, including the noncritical middle adjustments.

Suppose next that 0<k₀=v(u)<3e. Then k₀ is a multiple of three by the scalar equation. On the first cross function R has valuation −e−k₀/3, smaller than the valuations of 1,α,β. Thus v(H−1)=e, v(U³−1)≥2e and v(f)=e by the same calculation (the logarithmic derivative reduces to 2). The polynomial product in (1) of wild.md has valuation 9v(R), divisible by three. In the opposite cross calculation t′=1−u put Z=R/β. Then v(Z³−1)=k₀, so v(Z−1)=k₀/3<e. All three distances to the translates of 1 have that valuation. In H the factor involving R−β now dominates, giving v(H−1)=e−k₀/3. In U³ the two first-order contributions cancel, giving v(U³−1)≥2(e−k₀/3). Hence v(f)=e−k₀/3. Here the polynomial product has valuation −9e+k₀. All contributions to m vanish modulo three.

It remains to handle units with u≡−1. Write d=v(u+1)>0, allowing infinity. The opposite calculation uses 1−u, for which (1−u)+1=3−(u+1). This has the same depth if d<2e, and depth at least 2e otherwise. In each calculation Z=R/β satisfies

    Z³=(1−u/x)/((1−1/x)u).

As in wild.md, H differs by a term of valuation ≥2e from ζ(ζZ−1)/(Z−1), and U³ differs by a term of valuation ≥3e from (Z³−1)/(Z−1)³. Consequently v(U−1)=2e/3 since Z reduces to −1. The polynomial product in each calculation has valuation −9e. The following cases give the valuations of f.

* When d<e, we have v(Z+1)=d/3, so v(H−1)=e+d/3<4e/3. It follows that v(f)=e+d/3. Here 3 divides d, since u(u−1)+1 has depth 2d<3e and u(u−1) is a cube. Thus both contributions vanish.
* When d>e, v(Z+1)>e/3, so v(H−1)>4e/3. Then v(f)=4e/3. The scalar cube u(u−1) differs from −1 in depth exactly 2e, forcing 3 to divide e, so the contributions again vanish.
* When d=e write u=−1+λδ. If the residue of δ is not ±1, the scalar cube test again forces 3 to divide e. The expansion below gives v(f)=4e/3 on both sides in this case.

For the final case take ρ³=λ, Z=−1+ρa and U=1+ρ²b₀. Write ord for the valuation scaled so ord(ρ)=1. The proof of wild.md gives, without any requirement on the value group,

    a³=−δ+O(ρ³),   b₀³−1=ρ²(b₀−a²)+O(ρ³),
    f=ρ⁴(b₀²−a)+O(ρ⁵),       b₀≡1.

This justifies the preceding assertion for δ not reducing to ±1. If its residue is ε=±1, put h=v(δ−ε). The opposite calculation has −δ−λ in place of δ (since 3=−λ²), hence the opposite sign and the same h when h<e.

When h<e one has ord(a+ε)=h/e, and ord(b₀−1)>h/e. Indeed if ord(b₀−1)=d′≤h/e<1, the second expansion gives 3d′≥2+d′, impossible. Thus the two f factors have valuations 4e/3 and (4e+h)/3. Their combined contribution to m is 8e+h. It is zero modulo three, since u(u−1)+1=λ²(δ²−1+λδ) has depth 2e+h<3e and is the difference of two cubes.

When h≥e the calculation of wild.md §3 applies with the lifted signs: a=−ε+O(ρ) and b₀=1+O(ρ). One f factor has valuation 4e/3, and the other can be made to have valuation 5e/3 by multiplying the ordinate by a cube root of unity. The combined contribution is 9e. This exhausts the cases.

The valuation argument uses only the elementary fact that if a cube differs from −1 by depth strictly between zero and 3e then that depth is a multiple of three. Indeed if its root is −1+z, then v(z)<e and the cubic term uniquely dominates. We have proved m zero on all required generators, proving the proposition.
