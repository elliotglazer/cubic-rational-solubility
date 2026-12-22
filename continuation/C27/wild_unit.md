# The pure sign space over the two wild cubic completions

Use C07/affine.md §1 and C07/wild3.py. Let F=ℚ₃(λ), λ³=3(1+bλ) with b=−1 or 1, E=F(ζ), j=√−3 and ϖ=j/λ. Normalize the valuations to v_F(λ)=v_E(ϖ)=1, so v_E(j)=3. At c=γ=0 the following local spaces hold:

    X_e=U₄(F),      dim X_e=1,        P_X=U₁(F),   dim P_X=3,
    P_Y=Y_e,        dim Y_e=3,        T_Y=P_X^⊥ the unramified line.

Here U_r denotes the image of the units congruent to one through depth r−1 in the group modulo cubes. No assertion is made about the local scalar groups at the shifted labels without their own tests.

Indeed every class in X_e is a unit by the equation H(1+H)=−Z³. If H has positive or negative valuation, invert if necessary and use that v(H) is then a positive multiple of three. The relation [H]=−[1+H] gives depth ≥4 since grade three is removable by a cube. The same applies for H near −1. Otherwise H≡1 modulo λ, say H=1+l, and the right side must be a cube with residue −1. If v(l)=1 the term l² of H(1+H)=2+3l+l² has grade two, impossible for a cube of that residue. If v(l)≥2 the cube root is −1+λ modulo λ² by the comparison through grade three. Its cube through grade four is

    (−1+λ)³ = 2+3(1+b)λ−3λ².

Hence for v(l)=2 one would need (l/λ²)²≡1+b modulo λ. This has no nonzero solution at either b. Thus all values have depth ≥4. Grade four occurs by taking V=−1+λ in donor_bound (4) with label 1, which gives v(s)=4 in H=V³(1+s) by the unit derivative. The depth-four sign unit quotient has dimension one, and sign ambient dimension four. Local duality gives dim Y_e=3.

At the rational completion X_e=0 and the mixed tangent test of donor_bound §1 gives [4] in P_X. Evenness of the excess rank gives P_X(ℚ₃) the full two-dimensional sign space. Restriction therefore puts [3]=−[1+bλ] of grade one in P_X(F). The high-unit mixed test of donor_bound §1 with m=3, k=1 and d=2 gives another sign class of F grade two. Together with X_e of grade four this gives all units. The local alternating graph form of C08/branch.md implies dim(P_X/X_e) is even, so P_X has dimension three and equals the units. The same parity for P_Y/Y_e forces P_Y=Y_e. The dual of all units is exactly the ordinary unramified line by local reciprocity.

For the chosen local affine profiles set h=−μ/(2(1+bλ)) with μ=1 for b=−1 and μ=1−λ⁴ for b=1. Thus [−2h/3]=[μ]. For every ramified w=[ζ^i β^r], i=±1, r∈ℤ/3, C07's two small representatives satisfy

    [a+jh]=[a′+jh]=w,   v_F(a),v_F(a′)≥3,   v_F(a−a′)=3.

The finite check [wild_unit.py](wild_unit.py), using C07's local arithmetic, gives [these windows](wild_unit.txt). The only properties needed for the next step are the displayed valuation conditions and equality of classes. Take the two normalizations A=a+jh and A′=−a′+jh on the large and small forms in C07/affine §1. Then M=[a−a′] is a unit class. The first paired ratio is −(a′−jh)/(a−jh), so a cube-root convention in its inverse slope uses q³=(a′−jh)/(a−jh). Since v_E(a−jh)=3, one gets v_E(q³−1)=3, hence v_E(q−1)=1. Thus q−ζ and ζq−1 both have valuation one. Their ratio is a unit. The conjugate ratio is likewise a unit, hence the paired second sum k_* from the inverse slopes belongs to P_X. Changing the roots by ζ powers only contributes multiples of the unit labels M,w and has no effect on this conclusion. In the sign descent one can equivalently take the norm of either inverse slope with the reciprocal placement for the conjugate. This check concerns the local lower equality before the global comparison.
