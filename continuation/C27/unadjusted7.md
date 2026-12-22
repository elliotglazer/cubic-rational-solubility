# Three excess classes orthogonal to w

This continues `donor7.md`, using the same local notation and hypotheses, and assumes the scalar comparison and local duality of C07 §4.1 and C08 `branch.md`. The local calculation is unconditional. The last two sections explain how to accommodate this parameter in the existing global scalar cuts, **without** claiming that the actual branch correction has been arranged. In the global sections u,U are independent.

## The profile

Replace the conic parameter of `donor7.md` by the simpler

    ℓ=θ¹⁶·4ʲ,      C=1−ℓ.

Then [ℓ]=u, T=c, M₀=[Cℓ/θ¹⁴]. All equations and local ray tests of that note hold, except for the changed companion and sign of membership of w detailed below. In particular γ=0, the companion uses its torsion point, and the same norm-one B_λ variation supplies the three paired alternatives. Since [C]=[1−θ¹⁶] and [Cℓ/θ¹⁴] has valuation two, the point lists for C, its inverse, and M₀ in §2 of that note apply without any change. Write e_i=[1+θ^i] and v=[θ²]. Put L_X=X(c)+X(−c), L_Y=Y(c)+Y(−c).

The unramified ordinary line is in both Y groups. But w is in **neither** Y group, while belonging to L_Y. Explicitly the pivot lists from `unadjusted7.txt` in the two scalar groups are 7,8,11,16,17,19,20,21. In their sum one has also 10,13. Upon reducing [ζ] by either scalar basis, the first remaining grade is 13 with coefficient one. The sum absorbs it. This applies to every b,r, since b≠0. In terms of sign coordinates, elementary elimination gives

    X(c)    = ⟨e₈−e₁₄,      e₁₆,e₂₀⟩,
    X(−c)   = ⟨e₈+e₁₀−e₁₄, e₁₆,e₂₀⟩,
    P_X     = ⟨v,e₈,e₁₀,e₁₄,e₁₆,e₂₀⟩,           P_Y=L_Y.

For the last line the two obstruction pivots over E(∛C) are 10,52 as in `donor7.md`. The obstruction values in that computation actually give representatives of the added elements of P. Indeed if y has λ³ divisions with equal first coordinate on the two twists, the image under the gluing is a geometric division with term y on e₂ and middle term (r₊+r₋)L₁. Applying the triple difference gives the pure first Kummer value r₊+r₋ up to orientation. Its restriction is the product evaluated in §2 of that note. The combination of its sign components with L_X is therefore computed by expressing these products in the restriction basis of E, omitting grade 16 for the kernel. This calculation is in `extra7.py`. Equivalently, the pure first sign space has dimension six and annihilates two ordinary common classes, one of grade 17 in Y₀ and the other obtained as the kernel of the middle obstruction. In the basis calculation the sign-part operation is multiplication by the conjugate.

The omitted-axis sign group X₀ has grades 0,2,8,14,20. The sum L_X+X₀ still misses just grade four. The proofs in §§3–4 of `donor7.md` apply with w=w₋−w₊, w_±∈Y(±c), in place of w₊=−w. In particular the local lifts can be arranged with q′=0 and b_v=−(w₋+w₊). The λ variation attains all three values of the one missing quotient of the paired lower identity for compatible initial offsets, since the change of the root product has D-grade 22. Its valuation proof uses only v(ℓ)=16 and v(ΔB)=9. The offsets are still subject to the caveat in that note.

## The three sign vectors

The values of w on e₈,e₁₀ vanish. In fact the norms to Q₃ of their multiplicative representatives are respectively 1+3⁴ and 1−3⁵, cubes in Q₃. But e₁₄ is represented by −2 and its norm is (−2)⁷, a noncube unit in Q₃. Consequently w(e₁₄)≠0 by ramification. Define

    ξ₂=e₁₀,   ξ₁=e₈,   ξ₀=v−w(v)/w(e₁₄)·e₁₄.

These three are orthogonal to w and span a common complement of each X(±c) in P_X. The first one lies in L_X and spans its quotient by either scalar sign group. The other two span P_X/L_X. In particular every nonzero combination of the three fails each scalar sign test, including the companion.

The value of b_v on ξ₂ is nonzero. Indeed w₊ is not in Y(−c), so its evaluation on ξ₂ is nonzero by the displayed direct-sum descriptions and scalar duality. Since w₋−w₊ vanishes on ξ₂, the sum has nonzero evaluation. This is true for every decomposition of w. A global cancellation in the comparison of C08 `spin.md`, equation (2), would have to account for this term.

## Incorporation into the global probes

Use one copy of the degree-seven field and three of the degree-three field in C08 `donor.md`. At three this gives total degree 16, with the nonsplit quadratic character. At the cubic places 3 is a cube. The pairs of scalar sign and ordinary groups there both have dimension two and the sign pure first projection equals the sign group. The character w lies in the ordinary scalar group by restriction of the full ordinary group for the trivial label over Q₃, cf. C07 §4.1. The omitted and companion sign dimensions at these places are one. The old non-three assignments of C07 §§4.2–4.3 are made in eight pairs. Do not insert any old index-raising inert place. Quadratic sign repairs by good places of trivial labels are as in C07, to make q_s inert.

One can globalize each ξ_i with its degree-seven value above and an additional nonzero localization at its own cubic place, taken in the common sign scalar group there and outside X₀ there. This is possible by the dimensions. Use zero restrictions at the other old places and the earlier private places. All restrictions annihilate w. Give each ξ_i just one private supporting prime where it has valuation one with u=U=w=0 and the previous ξ_j and sign probes zero. Indeed the ray for this single prime has zero w reading by reciprocity. The quadratic reading can be set by varying representatives by cubes at a nonsplit place, which preserves all cubic data. The other prescribed sign readings are arbitrary over the splitting quadratic field since the inverted elementary extension has abelianization just the quadratic group. Use type x with T=c=ξ_i at that place. Then ξ_i belongs to both scalar sign groups at its own prime and the pure first group locally everywhere. Keep the three ξ_i zero at subsequent nontrivial auxiliary choices, taking them before the ordinary probes. The new localizations separate all combinations from X₀. They do not introduce a pairing with γ, which is zero at these added places. The private support gives independence from the other sign probes and constants.

The scalar cuts can therefore retain all three ξ_i in P_X while leaving neither scalar group larger. For clarity the sign constants u,U are excluded from either scalar group by the old type r and x sites, where the new ξ_i vanish. A private type s excludes a θ if present there. The degree-seven completion at three then excludes all remaining combinations of ξ_i from either scalar group. One can cut the two scalar pairs simultaneously. If both are oversized choose readings nonzero on both excesses in each sign, avoiding at most two proper subspaces on each side, and switch a split type x site. If only one is oversized there is at most one slope forbidden by the other. Every nonzero ordinary combination outside the protected P is detected by the same private exclusions as C07. For the omitted and companion cuts use type s as before. At the terminal x,y,D primes require the ξ_i readings zero as additional inverted-sign readings. At q_r they have zero L-value. At q_s they are unramified sign characters at an inert site, hence zero.

## Enlarging the ordinary companion

Under these choices the three preterminal sign-minus-ordinary indices in the notation of C07 are

    I_e=−1−1/2+3·(1/2)=0   on both scalar groups,
    I₀ =−1+3/2−3·(1/2)=−1,
    I_T=−1−1/2−3·(1/2)=−3.

The pure first sign index is 3. Its scalar orthogonal is contained in both ordinary scalar groups and contains γ by local solubility of z. Thus once the scalar cuts give their final groups ⟨c⟩ and ⟨γ⟩ as in C07, the final pure sign group is exactly ⟨c,ξ₀,ξ₁,ξ₂⟩ by dimension. The remaining sign branch projection is contained in the intersection of the sign scalar groups, so X_B is spanned by these four pure classes and (U,c).

The index I_T requires two additional ordinary companion probes. Use 3+ε copies of the ordinary probe η construction of reverseupper:probes in place of 1+ε, with no α_i sign probes. Each new one is supported on its own pairs of type s and x sites with the same exclusions, is zero at all preceding sites, and has zero readings at the five terminals. The indices then give preterminal X=Δ with also θ if present, Y=P+I with dim I=3+ε. The simultaneous scalar cuts still exclude at most two proper subspaces on each side. The five terminal ranks of C07 are unchanged, giving final X=⟨T,c⟩ and dim Y=4, with Y=I in A or Y=I+⟨γ⟩ in B.

Under the prime comparison and fixed-field hypotheses of C07 §§4.4–4.5, the full ordinary companion pairing can still be made nondegenerate while retaining the variations of reverselower:variation. In detail the ∧²I readings change independently by commutators in ker w with prescribed independent basis readings on I. These leave the ray fields abelian over L_w unchanged and span all alternating coordinates. In B also use the w∧I primitives for the γ row. A linear dependence against the lower prescriptions would give the forbidden test reverselower:extra for a nonzero combination of the η_i by linearity of both the primitive and the variation. Its own nonzero coefficient supplies a private type x site where all the other η_j vanish, giving exactly the same exclusion as that lemma. These ordinary extensions form a fixed finite 3-group as allowed in reverseprimes:main. Thus the four-dimensional alternating pairing may be prescribed, and by the same square-order argument as C07 the companion c is Kummer under the finiteness assumption.

These claims concern compatibility of the **scalar** probes and companion pairing with this local profile. They do not control the additional actual branch corrections on the three pure sign classes, nor assert a rational point by this method. The calculation uses `python3 unadjusted7.py` and `python3 extra7.py` with their saved logs and the precisions of `donor7.md`. The first script tests every j, and for the root differences tests all b,r at j=0. The second uses C=1−θ¹⁶ since this is an equivalent representative for every j.
