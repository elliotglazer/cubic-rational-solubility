# C28. Four cubic directions in the plus case

Use [result.md §§2–5](result.md) with its principalized Picard model over k=Q(ζ). Put

    h=[x(y−1)],      α=[X(X−1)]−[Y(Y−1)],     β'=[XY/((X−1)(Y−1))].

Thus h is nonzero invariant, α is the short movement up to scale, and β' is the long movement up to scale if b=2, zero if b≥3. In particular α,β' are independent anti-invariant classes when b=2. Use F_h and K_α as in [rank.md](rank.md).

**Result.** Both F_h and F_{−h} have positive rational rank. When b=2 the elliptic curve F_h over Q gains at least eight ranks over K_α K_{β'}, two in each cyclic cubic subfield. Its rank there is therefore at least nine. This only uses the three cube tests over k, without descent of the principal model to Q. For b≥3 the gain of at least two over K_α remains valid, with no conclusion from this argument on the independent long movement.

## 1. Explicit points

Put A=X(Y−1), B=Y(X−1) and M(t)=(t−1)/t. The cube tests give

    h=−[AB],     [X−Y]=0,     [A]=[B+1],    [B]=[A+1].

Indeed [R³−1]=[X(X−1)] and [S³−1]=[Y(Y−1)]. The product of these two classes in multiplicative notation equals the class of R³−S³ by the first-level cube test, and its reciprocal is h by y=(1−S³)/(R³−S³).

For i=0,1,2 put Xᵢ=Mⁱ X and Yᵢ=M^(−i)Y. Each Xᵢ−Yᵢ is a cube. Both h and α are unchanged by this simultaneous shift. The new β' value is β'−iα, by substituting M and its inverse. Consequently

    [XᵢYᵢ] = h−β'+iα,
    [(Xᵢ−1)(Yᵢ−1)] = h+β'−iα.

Take the pairs (Xᵢ,Yᵢ) and (Xᵢ−1,Yᵢ−1) in rank.md §5. The displayed classes are precisely [uv(u−v)]. At b=2 the three lines spanned by β'−iα thus all give two additional ranks over the corresponding cyclic cubic fields. Further, (X,X−1) and (Y,Y−1) give −2h±α=h±α, supplying the remaining cubic direction. The ordinary four-label test of rank.md §§2,6 already proves positivity of both rational ranks in this case. The tests with the shifted pairs are the additional input for the long directions.

Here is a second pencil on F_h. Put U=R³−1,V=S³−1 and

    B_i=(R−ζ^i)(S−ζ^(−i))(R−ζ^(−i) S).

As in [minus-rank.md §2](minus-rank.md), both (U,V) and (B₀,−ζ⁻¹ B₁) have the same product uv(u−v), of class h. The Δ-values of their Weierstrass points are

    −α,     −[B].

For the second value use (R−ζ)/(R−1)=ζ²(X−1), (S−ζ²)/(S−1)=−ζ Y and (R−ζ²S)/(R−S)=−ζ(A+1)/(Y−X). The constants from these three ratios cancel the factor ζ⁻¹ and the remaining value is [B]+[A+1]=−[B]. In particular if [B] is outside the span of h and α, the base rational rank of F_h is at least two. Indeed the two points over k are independent over Z[ζ] modulo torsion by the reduction argument of minus-rank.md §2. Rank over k is twice the rational rank: after tensoring with Q the invariant and anti-invariant parts are interchanged by the invertible operation ζ−ζ².

The script pencils_plus.py checks these substitutions over eleven split finite fields. It verified 3,150 phase shifts in 1,050 passing configurations out of 28,458 examined. See pencils-plus.txt.

## 2. Exact ranks in the three-cube function field

Work with independent X,Y over C, adjoining the three cube roots of f_i=MⁱX−M^(−i)Y, and no higher digits. For each nonzero ℓ in the span of h,α,β' the exact generic rank of E_ℓ is as follows.

|ℓ|rank|
|---|---:|
|h|4|
|−h|8|
|h+uα+vβ', (u,v)≠(0,0)|2 each|
|remaining nonzero classes in this span|0|

For the upper bound use the calculation of minus-rank.md §3. Label the three vertical coordinates, and similarly the horizontal ones, by P_i=Mⁱ∞, so P₀=∞, P₁=1, P₂=0. Write V_i,H_i for these lines, C_i for the graph Y=MⁱX. The class of f_i has divisor C_{−i}−V_{−i}−H_i. Also h has residue −1 on all six coordinate lines, α has residues +1 on verticals and −1 on horizontals, and β' has residues −i on the corresponding lines of either type. These six classes are independent by comparing first the graphs, then the lines.

With ℓ=d h+uα+vβ', set k=−d,m=−u,n=−v, adding exponents A_i for the three f_i. The weights for the structure sheaf calculation are

    V_i=−k+m−ni−A_{−i},    H_i=−k−m−ni−A_i,    C_i=A_{−i}.

Blow up the nine grid points with incident lines V_i,H_j,C_{j−i}, and the two fixed points (−ζ,−ζ),(−ζ²,−ζ²) common to the three graphs. The maximal elementary cubic normalization is smooth by the same independence of local meridians as in the minus case. All weights are reduced to {0,1,2}. Thus the evaluation conditions in the cohomology formula occur just at triple points whose three weights are two. The exact ranks in dimension.py, dimension.txt give complex dimensions two, four, one and zero in the four rows of the table.

For the lower bounds the six shifted pairs and the two unshifted coordinate pairs of §1 give nonconstant elliptic pencils on the eight nontrivial movement twists. For h the two pencils in R,S are independent by the same derivative calculation as in minus-rank.md §3, since R,S are independent parameters. For −h take the pairs

    (Xᵢ(Yᵢ−1),Yᵢ(Xᵢ−1)),       i=0,1,2,        and (R³,S³).

Their products uv(u−v) have the common class −h in the three-cube field. Over the original rational parameter field their classes differ from −h by f_i and by the product of all three f_i respectively, in multiplicative notation. The first assertion follows from the invariance of [Xᵢ(Xᵢ−1)Yᵢ(Yᵢ−1)] and Yᵢ−Xᵢ=−f_i. For the last one, [R³−S³]=[f₀]+[A+1]+[B+1] and [f₁ f₂]=[A+1]+[B+1]−[AB]. Thus the resulting nonconstant elliptic periods lie in four distinct character spaces of the larger cover. They and their ζ multiples supply eight independent rational directions, proving equality. These function-field dimensions are not pointwise rank upper bounds after specialization.
