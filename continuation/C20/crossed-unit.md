# C20. A crossed isolated pair with unit s and s≡1 mod 9

This is the m=0 counterpart to [crossed.md](crossed.md), with a residue condition specified below. The local comparison is unconditional. The global argument uses [two-sign-criterion.md](two-sign-criterion.md) and the same manuscript finiteness, normprimes:product and proposed [C23/nu.md](../C23/nu.md) inputs, without an extra Schinzel assumption.

## 1. Statement and center

Retain the cyclic quartic hypotheses, signs, geometric simplicity and independence conditions in crossed.md §1. Suppose v₃(w)=0. As there, three splits in k₁ and we use the embedding with v₃(b)=k≥1. Assume

    s≡1 mod 9.

Then X(Q₃) is nonempty and, subject to the cited inputs and the tame criterion of tame.md at every noncentral tame collision, X(Q) is nonempty.

For §§1–2 more generally suppose s≡1 mod 3. Put K=Q₃(ζ), v(λ)=1 where λ=ζ−ζ², and a=s³. Since

    Y²=(1+a)²+4b³(s/c)³,

both x,y are rational over Q₃. Choose x small, so v(x)=6k and y=x−a. We have v(y+1)≥4, increased to at least six if s≡1 mod 9. Write A=[2] for the cube class. The product equations give [x]=−A, [y]=[x−1]=0 and [y−1]=A. Thus the movement entries p=[x/y],q=[x/(x−1)] are both −A and the movement in the signed plane coordinates of two-sign-criterion.md is along u=(1,−1)ᵗ. The marked top is along v₀=(1,1)ᵗ, by multisection.md §§2,4.

Over K′=K(∛2), an extension of degree three and totally ramified by the equation of ∛2+1, all label differences are cubes. We claim that the remaining line action is unramified, and is trivial **exactly** for s≡1 mod 9. We prove this directly from [central.md](central.md) (1). Put α³=x/y, β³=(x−1)/(y−1)=B. Choose β close to β₀=1/h with h=∛2. Thus v(α)=2k, β reduces to −1 and v(β−β₀)≥2. Indeed

    B−1/2=(x+a−1)/(2(x−1−a)),

of depth at least four, and taking the near-one cube root of 2B loses two depths. When s=1+3j one has B−1/2≡−λ⁴j/4 to depth strictly greater than four. Thus β−β₀≡λ² j/4 to depth strictly greater than two.

Removing α from the central expression changes it by a cube. In fact the quotient is

    (1−ζα/β)/(1−ζ²α/β) · (1−ζα)(1−ζ²α)².

Its α-linear coefficient is −λ/β+1−ζ², of depth strictly greater than one since β reduces to −1. All higher terms have depth at least four. At α=0 the expression is −1/((ζ²−β)(ζ−β)²), equivalent to (1−β)/(ζ−β) since 1−β³ is a cube. At β₀ this is already a cube by the identity

    (h−1)/(ζh−1) = −(1+ζ²(h²−h))³/λ³,

verified by h³=2 and ζ²+ζ+1=0. The change from β₀ to β multiplies the class by a representative

    1 + (1−ζ)(β−β₀)/((1−β₀)(ζ−β))
       ≡ 1+λ³j                         to depth strictly greater than three.

Here (1−ζ)/λ reduces to one and 16 reduces to one. The residue field of K′ is F₃, so the last class is unramified and is nonzero precisely when j is a unit, by the last-line cube test. This proves the claim. In particular for s≡1 mod 9 the whole line action over K factors through the one character A. The nonidentity sign over Q₃ is ordinary conjugation, with χ=ν negative. The data at the other split place of k₁ are the Galois conjugates, with movement along the perpendicular diagonal.

## 2. Exact first spaces

Write C for a common coefficient class on the mixed and scalar equations and S_C for the scalar first condition of Z³=C u(u−1), over any finite extension H of K. Write e,f₁,f₂ for the named evaluations as in crossed.md §2 and e′,f₁′,f₂′ for their analogues in the order x,0,y,1. Thus

    e′ = (T−x)T/((T−y)(T−1)),    f₁′=(T−x)/T,    f₂′=(T−y)/(T−1)

as functions. In the primed evaluations the mixed first image is exactly

    L = S_C ⊕ S_{C+A} ⊕ S_{A−C}.                             (1)

For the isolated pair, T=xu with integral scalar parameter u gives the pure f₁′ summand. The two external factors have fixed unit cube classes, and the coefficient from x² is A. As in nested-triple.md §2, arbitrary integral u and branch torsion suffice, since a nonintegral u can be inverted. Orthogonality against that pure summand puts the full f₁′ projection inside S_{C+A}.

For e′,f₂′ it suffices to show the inclusion in the two claimed spaces, by dimensions. On a nonbranch point over any finite extension with v(T)≤3, the two readings agree modulo cubes with those on

    W³=C t²(t²−1),     e′=t²/(t²−1),      f₂′=(t+1)/(t−1).

For 0<v(T)≤3 take t=T−x/2, so that the relative error in the product of the internal factors has depth at least six. The external factors differ from their reference values relatively to depth at least four. For v(T)≤0 use t=T unless T is near y, when t=T−y−1 preserves that small factor exactly. At v(T)>3 the external factors are cubes, so e′ has class −C and f₂′ vanishes.

On the displayed limit equation take u=t². This puts e′ in S_C, since both [u] and [C] belong to it. Also put z=W/t and r=(t−1)/(t+1), so z³=4C r/(1−r²). The quantities

    U=(z³r+4C)/(4C)=z³/(4C r),       Z=z²

satisfy Z³=16C² U(U−1). Thus [1/r]=[U]+[4C] belongs to S_{A−C}, since [16C²]=A−C and [4C]=−(A−C). The inclusions pass to divisor norms, giving (1).

Use C=9 as a representative from now on until §5. Its class is [λ] since 9=λ⁴. On H=K write V⁺ for the positive cube classes under σ, the conjugation over Q₃. Then

    S_C=S_{C+A}=V⁺=⟨C,A⟩,
    S_{A−C}∩V⁺=⟨A−C⟩.

Indeed the two coefficients of valuation one modulo three give the coefficient by torsion and the depth-two direction by small solutions u of valuation two. For the coefficient of valuation two the small solutions give depth one instead. Together with torsion these give the entire dimension two. The positive classes have dimension two, from valuation and grade two.

In the named evaluations put (d,a₁,a₂)=(e′,f₁′,f₂′) additively. Then

    e=a₁+a₂,     f₁=(d+a₁−a₂)/2,     f₂=(d−a₁+a₂)/2.       (2)

It follows that the projected plane contains S_C² by using a₂=0, and the pure plane lies in S_C² since a₂=−a₁ on it. The pure middle is precisely ⟨A−C⟩, and the middle with scalar plane is S_C. Thus τ, proportional to C, has nonzero cost modulo the pure middle. The middle cost on a matrix plane Sr is nonzero exactly when uᵗSu≠0 for the local diagonal u. All these assertions remain valid on taking σ-positive parts, which give the scalar A and mixed B first conditions over Q₃. Their dimensions over Q₃ are two and five respectively.

## 3. A reflected lift through the second letter

Assume s≡1 mod 9 throughout the rest. Use λ as the representative of the class C, changing the ordinate by a constant. The small roots u₊,u₋ of

    λ u(u−1)=z³,        z=λ,−λ respectively,

have depth two. Their classes differ by a nonzero multiple of A: [u]=−C−[1−u], and the two leading grades of 1−u are opposite nonzero residues in grade two. Each u is rational over Q₃, so its class is in ⟨A,C⟩. Let H/K be the unramified quadratic so that T=√u is available for both choices of u. On the mixed curve take points at T and T′=x−T for each u. All four points exist over H. In fact T(T−x) agrees with u relatively to depth at least five and (T−y)(T−1) agrees with u−1 relatively to depth at least six. The same bounds hold at T′, the first product being unchanged and the two external factors exchanged up to signs and relative errors of depth at least six.

Take the sum of the two points for u₊ less the sum for u₋. Its first mixed Kummer is supported on e′ and equals **twice** the first evaluation [u]−[u−1] of the scalar difference there. Indeed the internal factors exchange up to a sign and the external ones do likewise modulo cubes. In particular its named top is the required nonzero multiple of A v₀. We next show that, on

    G_* = G_{H(∛2,∛λ)},

the second primed evaluations have exactly the same rule: zero on f₁′,f₂′, and twice the scalar second difference on e′. This statement is made with the cochain coordinates of paper/scalarkummer.tex, Lemma scalarkummer:cochains, with evaluations of the second row B by the same linear combinations as on the first. Every total first evaluation vanishes on G_*, so changing to adapted Tate coordinates preserves this comparison. In particular the scale of each second coordinate relative to the corresponding first one is the same on both curves by the deck action in that lemma.

Here are the details. Use I={x,0} and J={y,1} for the internal and external sets of indices. For the reflection permutation exchanging the two indices in each set, choose the roots of all label differences so that reflected roots are negatives of the originals up to relative depth at least four. This is exact on the internal pair and the external pair, and possible on the cross pairs since the change before taking roots has relative depth at least six. For i∈I choose the cross roots of t_j−t_i near −1,1 for j=y,1 respectively. Choose cube roots of the four T−t_i at a section and at its reflected section by the same rule, with exact negation on matched internal factors. The ordinate may be taken to give the required product. Thus the characters a_i at reflected sections agree with those at the corresponding original indices. The edge characters l_ij and the coefficient character are zero on G_*.

In the formula for D_ij let ξ³=(T−t_i)/(t_j−t_i) and b₀³=1−ξ³ be the chosen normalized roots. For the reflected terms these two roots agree with the original ones relatively to depth at least four, or exactly on the internal pair. In the other terms each 1−ζ^l ξ has depth at most 1/3. In fact for an external index followed by an internal one the product 1−ξ³ has depth one and the three factors all have depth 1/3. For an internal index followed by an external one ξ has depth 1/3, and for two external indices ξ and 1−ξ³ are units. The ratios of the U terms of scalarkummer:cochains are therefore one to depth strictly greater than one. The quotient of the two values of

    V(ξ)=(1−ζξ)/(1−ζ²ξ)

is one to depth at least 1+4−2/3>3 by the determinant. Choose its cube root one to depth greater than one. The quotient of the two powers of ζ defining D is then one to depth greater than one, hence is one. This proves equality of the reflected cochains and in particular gives zero on f₁′,f₂′ in the sum, including their B terms.

For the e′ comparison, on G_* the two internal a_i vanish since [T]=[u]/2 there and the correction to T−x is a cube. The sum of the external a_i also vanishes. Over all four points with their indicated multiplicities each individual a_i sums to zero by reflection. Use the two-label identity from wild-short.md §2. Namely for two normalized linear-factor characters a,b the cochain D_ij+D_ji+ab is a character, with ab the pointwise product. Its geometric part on the affine line punctured at 0 and 1 is a linear combination of a,b by Kummer theory. After summing the four sections the linear terms and constants drop out. Thus the sum of the two internal B coordinates is minus the total of D_ij for i internal and j external. The sum of the two external B coordinates is the opposite. Indeed the quadratic terms on each set combine with its internal ordered pair to give half the square of its total first coordinate, zero here. Reversing the cross pairs changes sign since a_i a_j=0 when i is internal.

For a fixed internal index at a point with coordinate T, the two external D terms on G_* are characters of the two V values, because a_i−l_ij=0. Their arguments agree with −ξ₀,ξ₀ for ξ₀³=T up to relative depth at least three, choosing the internal roots accordingly. Since v(ξ₀)=1/3, the error in V is beyond depth three by the determinant. Now

    V(−ξ₀)V(ξ₀)=1/V(ξ₀²).

The latter ξ₀² is a cube root of u, giving the scalar D term with first index 0. All its choices give the same character on G_*, since both scalar factor characters vanish there. The same formula works at T′ using −ξ₀ for the reference root. Consequently the e′ sum is −2 times the total of the four cross terms per section, that is 8 times the scalar D difference after adding both sections for each u. On the scalar difference itself the second evaluation B₀−B₁ is −2 times this D difference by the same two-label identity. Their ratio 8/(−2) equals two modulo three, as asserted.

## 4. The complete local marking

Take the trace to K of the mixed construction, divided by two in the Kummer quotient, using the scalar difference over K. The chosen extensions of ∛2,∛λ are totally ramified jointly over K. Indeed no nonzero class in ⟨A,C⟩ is unramified. Thus the matching over G_* of §3 implies the same matching over K(∛2,∛λ) by restriction and trace. More explicitly use the scalar vector whose first evaluation equals the named plane through the graph gluing, adjusting by the same constant factor in the identification of paired second evaluations. In the adapted Tate coordinates this follows since the identification of the second letters when the first vanish is induced by multiplication by the same λ. Scalar first and second letters are taken on two copies of the same elliptic curve. The induced map v↦Bv on the first plane is invertible and constant in these coordinates, and any first-order gluing correction is zero on this subgroup.

The second-plane discrepancies and second middle are characters on the whole local group, because the first mixed row has zero middle, is perpendicular to the movement, and the two plane first digits agree. Hence all three discrepancies are in ⟨A,C⟩, which is S_C. Remove the two plane discrepancies by λ times scalar points. The three-Kummer of the resulting point on P×E² lies in ker q of the graph quotient. By wild-movement.md §2 this gives a graph Kummer with the marked top after a common nonzero scaling. Its middle on the subgroup killing A,C vanishes, since the full first digits are zero there. The mark vanishes there by §1. After subtraction the residual middle is therefore in ⟨A,C⟩ modulo the usual A coboundary.

Average for σ. This is allowed since 9 represents the twist over Q₃ and the marking and Kummer subgroup have the signed descent of positive-nu.md §2. The middle has positive additive sign, requiring negative cube classes, whereas A,C are both positive cube classes. Thus the middle disappears. The remaining bottom characters may again be averaged. Both have negative additive sign, so in cube classes they belong to V⁺=S_C. They are supplied by the scalar embeddings exactly as in wild-isolated.md §4. This proves the marked Kummer criterion on the single twist C=9, and hence X(K) and X(Q₃) are nonempty. It also gives actual ordered comparisons after sign descent to Q₃.

## 5. Index choice and comparison

Use degree sixteen over k₁ as in two-sign-criterion.md. At one place above three take one Q₃ with C=9 and one D=Q₃(∛2) with C=1 as a multiplicative representative. Fill the remaining degree with K and C=9. At the other place take only K copies with C=9. All copies over K and Q₃ use §4 with the corresponding orientation of the labels. The lines are trivial over D(ζ) by §1, so the comparison at D is zero. The old invariant sums vanish by the noncentral cyclic argument of middlestart:unram and vanishing of the mark over the sign extension at D.

At D the class A becomes zero. By (1) the first mixed image there is three scalar copies. Put l=dim S_1⁺ on D(ζ), taking the positive cube classes for the involution over D. The total scalar first dimension before taking signs is four. It contains [ζ] and the last unramified line, both negative, since the corresponding scalar rows over K extend by restriction. They stay independent since the only kernel of cube classes under restriction is ⟨A⟩. Thus 0≤l≤2. The contributions at D are (l,3l), and at Q₃ they are (2,5) by §2. Both local invariant kernels vanish in the two modules. Subtracting (2,6) for the archimedean terms and including the global kernels (0,−1) gives

    (l,3l−2).

Use 2−l fresh good primes of signs χ=ν negative with pure involution on the lines and a uniformizer scalar. These give (2,4). Use the other split prescriptions at every original tame place of two-sign-criterion.md §4, including the permitted choices for all noncentral soluble collisions. The direct private places and one global scalar are obtained as in that section.

The two projection inclusions hold at the nonsplit cubic by direct sum, and at all other wild places by §2. The two perpendicular diagonal costs occur over three, so the graph is exactly the j=2, t=1, d_P=4 case of two-sign-criterion.md §§5–6. The only additional symmetric generator is S=diag(1,−1). At every wild place with movement we have Sr=±Jr and Δ_S=0. Over the signs subtract this multiple of the actual marked trial. The remaining second middle is a multiple of A by the cyclic line action of §1. It is supplied together with a scalar plane by (2), taking a₁ equal to this multiple and a₂=0. The residual second plane discrepancies are in the scalar-dual local space, as in the diagonal trial in two-sign-criterion.md §6. Averaging descends the same coset of corrections to the nonsplit completion. At D the movement is zero. Thus the primary, secondary and fourth arguments of that section apply, giving the conditional conclusion.

## 6. An example and density

With the coefficient n=1 on E₈₅ as in crossed.md §4 take instead

    s=−(9+√85)/2 · (1+j√85)/(1−j√85),      j=63/967.

At the place with √85≡1 mod 3 one has √85≡7 mod 9, so s≡1 mod 9. The norm is −1. At the positive real embedding the value of s is negative with absolute value larger than 9. Here c=8/(√85+1)>1/2, so (1−s³)²+4s³/c³ is positive. At 7 with √85≡1 we have s≡2 and 1+s³≠0, excluding a noncentral tame collision. At 97 with √85≡45 we have s≡5, giving exactly the irreducibility and independence certificate of crossed.md. See [crossed_unit_check.py](crossed_unit_check.py) and its [log](crossed_unit_check.txt), which also check the central cube identity in the exact quotient ring. The density argument of crossed.md §4 applies verbatim, retaining the new congruence at three.
