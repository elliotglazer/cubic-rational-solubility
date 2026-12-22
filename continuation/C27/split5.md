# The split degree-ten completion with exact scalar sum

This local construction is for the reversed frame d=−2, U=−9, v₃(u)=2 mod three and w₃ ramified. It improves the sign projection in §14. The two different scalar conditions have a **sum equal to the pure first branch projection**, in both signs. This is compatible with every character w₃ as above, every unit part of u, the paired and omitted points, and the local lower correction. The global paragraph at the end is conditional on the inputs in C07 and C08 and isolates the issue with actual points. All notation for the CM model and triple difference follows `donor7.md`, `local-branches.md` and C07 §§2,4.

## 1. Local choices

Let F=Q₃(θ), θ¹⁰=−3, π=θ⁵, ζ=(π−1)/2, β=(1+3π)/(1−3π). Use the split quadratic algebra over F with the chosen first component. We have u=[9·4ʲ], U=[9], w=[W] where W=ζᵇβʳ, j,r arbitrary mod three and b=±1. Put

    ℓ=−θ¹¹·4ʲ,      C=1−ℓ,      c=[C],
    B_λ=W(1+λθ²)³,      H=(ℓ²−1)/(1+ℓ B_λ),
    H′=(ℓ²−1)/(1+ℓ/B_λ),                       λ=0,1,2.

The invertibility and norm-one requirement on (B_λ,B_λ⁻¹) of reverseconic:inverse hold, and its class is w. The quotient (−H)/C=(1+ℓ)/(1+ℓB_λ) is one modulo grade 16 since B_λ−1 has valuation five. The same holds for −H′. Thus [H]=[H′]=c in the conventions before negating the second point. By reverseconic:H,

    γ=0,    M=c+[ℓ]=c+u,    T=c,    M₀=c+u+U=[Cℓ/θ¹⁰].

The companion therefore uses a torsion point. For the omitted class take zero. The input classes [x],[y] are −c,c since x=1+ℓ and y=−1+ℓ and [ℓ²−1]=0. Their w-symbols vanish by depth 11+5>15. In the norm ray γ−c is sign, its w-pairing vanishes by the same inequality, and its sign pairings cancel between the two components. The quadratic character is trivial at F. The constant D=2 is handled by global reciprocity as in C07 §4.3.

## 2. Both scalar conditions and the full pure first projection

Use W₊,W₋ for the two scalar Kummer images at C,C⁻¹, X₀ for the omitted image and L=W₊+W₋. At this split place the sign and ordinary images are identified via ζ. Let V_i be the filtration of cube classes by unit depth at least i. Write e_i=[1+θ^i]. The scalar images in F×/F×³ have dimension six and are

    W₊=V₁₁ + ⟨e₅+e₁₀, e₇−e₈⟩,
    W₋=V₁₁ + ⟨e₅, e₇+e₈⟩,            L=V₅.

Indeed the scalar generators in `split5.py` use the root near ζ of H(1+H)+R=0 for R=C or C⁻¹, and the roots near P³ of H(1+H)=RP³(1+P)³ for P=1+θ and P=−1+θ^j with j=1,3,4,5. Hensel applies by v(1−R)=11>10 at the first root and the bound v(2P³+1)≤3 for the others. Their pivot grades are 5,7,11,13,14,15. The last four are exactly V₁₁. The log gives the coordinates against the ordered basis of valuation and all unit grades prime to three through 15, including 15. The coordinate operation gives the negative of the value expressed, which does not change any of these spans. The two scalar groups and their sum have dimensions 6,6,8 respectively, in agreement with the index and with L=V₅. One may use C=1+θ¹¹ for every j since multiplying ℓ by 4ʲ changes it only from grade 21.

The pure first branch projection P is exactly L. Use the mixed middle map in `donor7.md` §2, with D=F(α), α³=C. The four relations on the twelve generators give the common scalar intersection W₊∩W₋=V₁₁. All four restricted products of tangent values f_R are in res_D(L). Thus all of this intersection occurs in the second projection, giving P=L by duality. The computation in `tamelist.py` uses D-uniformizer θ⁴/(α−1), with cube elimination up to D-grade 45. It is called by `split5.py` at m=5,δ=11. The restricted L has dimension seven by the kernel ⟨c⟩ and adjoining the four tangent evaluations modulo it gives no new pivots. The tangent denominator is 1+H as in `uniform.md` §4, and its numerator is 1+ζ²(1+H)−πZ with Z scaled by α or α⁻¹ on the two twists. No condition on the representatives of the last coordinates of the paired points enters this calculation.

The class w is in neither W₊ nor W₋. In both reductions of [ζ] the first remaining grade is ten, and β belongs to V₁₁. But w∈L. Consequently the branch top (−w,0) belongs to the local condition. Two simultaneous complements to keep in mind are the sign and ordinary copies of the plane

    A=⟨w,e₈⟩.

This plane meets each W trivially. For example [ζ] lies in the span of e₅,e₁₀ modulo V₁₁ by its formula, and its discrepancy on each W has solely the grade-ten term after the leading e₅. Since the e₇ coefficient of A is zero, the directions e₇±e₈ in the two W cannot intervene. The plane is isotropic since w(e₈)=0. One proof of this last assertion avoiding the depth sum is to use the norm to Q₃. The fifth powers of θ² give −3 and the degree of F over Q₃(θ²) is two, so the norm of 1+θ⁸ is (1+3⁴)², a cube. It follows that both sign generators annihilate w.

## 3. The paired lower correction

The omitted space X₀ has pivots 0,1,4,7,10,13. Indeed use its torsion and the near-origin roots H=−1+x with x(1−x)=(Cℓ/θ¹⁰)θ^(3j), j=0,…,4. The quotient by L+X₀ has dimension one, detected by grade two. Choose w=w₋−w₊ on the two scalar groups. As in `donor7.md` §3 there are local branch lifts with q′=0, b_v=−(w₋+w₊) and with p adjustable by L. In the quotient L/V₁₁ one has b_v in ⟨e₁₀⟩ mod the grade-five term and the e₇,e₈ coefficients vanish, by the displayed W descriptions and the absence of e₇,e₈ terms in w. In particular b_v evaluates trivially on e₈ by depth or its norm calculation. It evaluates nontrivially on w. Indeed the components w₋,w₊ are not in the intersection, their classes reduce to nonzero multiples of e₅ and e₅+e₁₀ respectively, and e₅,e₁₀ pair perfectly in their one-dimensional complementary grades. Equivalently use local Hilbert duality on the depth filtration, or evaluate e₁₀=[−2] against the ramified character w by its norm (−2)¹⁰ to Q₃. For this argument in the span e₅,e₁₀, w has nonzero e₅ coefficient by ramification.

Let g_λ,g′_λ be the deep cube roots of (−H)/C,(−H′)/C. In the valuation of F they are 1 modulo grade six. Choose the actual first roots consistently as in §4 of `donor7.md` with q=αg_λ, q′=αg′_λ, using the inverse root on the negated second point. The paired second entry k_* restricts modulo cubes on D to

    a(q)/a(q′),           a(q)=(q−ζ)/(ζq−1).

Root offsets can be fixed across the three choices. In passing between distinct λ the leading change of B has grade six, so Δg has grade 11+6−10=7 and Δg′ has the opposite leading digit. Both q−1,q′−1 have valuation 11/3 with leading term α−1. Thus the change in the displayed ratio has D-grade

    3·(5+7−22/3)=14

with nonzero leading digit by the exact difference formula of `donor7.md` §4. Fixed ζ offsets have higher order. The leading restriction grades for valuation, grade one and grade two are respectively 8,11,14 by the cube elimination in the log or equation (4) in `uniform.md`. Hence the three k_* values are pairwise distinct in the single missing quotient by L+X₀. One choice gives the lower identity with actual local lifts, q′=0, and b_v as above. This again assumes consistent comparisons of initial roots. It is a local calculation, with no global statement about offsets imposed.

All precision and verification rules are as in §5 of `donor7.md`, with cutoffs 15,45 and base ring mod 3¹⁸, or 180 θ-grades. Run `python3 split5.py` in this directory. The log includes all j and the changes for every b,r at j=0. The valuation argument gives those changes for arbitrary j.

## 4. Global indices and what stays open

Suppose u,U independent and use the global preparatory hypotheses of §14. Use one split degree-ten completion above and **two** cubic completions of C08 `donor.md`, at total degree 16. Retain the paired non-three choices and insert one old inert site of C07 §4.3 with m=π_v². The split place contributes 6−1−5=0 to every scalar sign index, including the subtraction of the local μ₃ invariants. The cubic sites give +1/2 each for the two branch scalar indices and −1/2 for the companion and omitted ones. Thus the preterminal indices become

    I_e=0,         I_T=I₀=−1,         I(P_X)=2.

In particular q_s can be inert and the ordinary companion dimension is two. The sign plane A may be globalized as in §14, choosing distinct additional cubic localizations in X(0) outside X₀. The same private type x sites and the scalar cuts of that note keep both vectors in the pure projection and neither in either scalar group. The additional cubic localizations keep all nonzero combinations out of the omitted scalar sign group. Both sign generators annihilate w everywhere. These are scalar and index claims under the stated cuts, and do not assume a conclusion about higher pairings.

If the scalar cuts give minimal ranks, the global sign pure first space is exactly ⟨c,ξ₁,ξ₂⟩ with ξ₁,ξ₂ the global copies of the plane A. The second projection is contained in ⟨c⟩. Hence the sign branch group has dimension four, including the second torsion column. The ordinary scalar sum has dimension three, and the pure ordinary group gains four more dimensions from the two cubic donors. The ordinary second projection is precisely ⟨γ⟩. The ordinary branch group therefore has dimension eight. These dimension counts use the global duals of the scalar sums and pure projections, which are contained in each of the corresponding minimal dual scalar groups and contain the indicated actual top or torsion class.

The pure first sign Cassels–Tate pairing is zero by the radical identity of C08 `branch.md`, since the local pure sign projections are the scalar sums everywhere. This does not show those classes are Kummer. In the notation of C07 §2, the remaining issue includes forcing a+b+w to be trivial modulo the ordinary scalar intersection, rather than merely in the ordinary sum. There are also the actual lower comparisons after that step. The construction has thus removed both additional directions from the middle obstruction of §14, but it has **not** proved the existence of a rational point.
