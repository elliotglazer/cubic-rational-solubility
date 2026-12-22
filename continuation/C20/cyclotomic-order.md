# C20. The cyclotomic ordering with ramified crossed movement

This treats the remaining quadratic ordering at three for a crossed pair of depth at least six with ramified first character. There is a local obstruction even when the first two letters admit comparisons. Conversely one of two coefficients passes the third test. The key to this converse is a calculation on two successive unramified cubic extensions.

## 1. Statement and normalization

Use the cyclic quartic model of descent.md and nonsplit-cube.md §1, with its actual graph and marking. In particular x−y, y(x−1), x(1−y) are cubes. At a split place of the quadratic label base above three suppose

    K=Q₃(ζ),   λ=ζ−ζ²,   v(λ)=1,    x, Z=1−y conjugate over Q₃ in K,
    v(x)=v(Z)=n≥6,      h=[x]=−[Z] ramified.

Then n is divisible by three and h belongs to the negative cube eigenspace

    W=⟨z=[ζ], N⟩

where N is the unramified line or a generator. Write h=a z+m N, a=±1. We claim

    X(Q₃) ≠ ∅    if and only if    m=0.                       (1)

When m=0 a common coefficient C=h+tN works over K for **exactly one** t=±1. There is no ordinariness or finiteness assumption for (1). The necessary direction also works with the signed ordering of C29/wild.md whenever its local graph, scalar and tangent-direction hypotheses hold, after relabelling the two pairs to the present order and retaining the actual sign of the scalar.

Use the axes g,i,j,u,e of valuation-pair.md §1:

    g=(1,−1,1,−1),    i=(1,0,−1,0),    j=(0,1,0,−1),
    u=i−j,    e=i+j,      in order x,y,0,1.

The orthogonal plane is g,u and the middle is e. Since all other differences are cubes, movement is on u with character proportional to h. Scale the marking to top gh. The line image over K factors through W. Indeed after killing h it is central, and in the last formula before §1 of wild-short.md the three V arguments have depths at least two, making the center unramified. Since K(∛x)/K is totally ramified, the further unramified extension is supplied by N. The middle δ is additive, and can be taken in ⟨N⟩ using a constant top coboundary. The g component of the marked bottom, expressed by the plane identification of crossed-central.md (6), is a character in W. In fact the action from a middle element goes only into u, and the normalized second g,g digit is zero by unitarity. A general bottom coordinate, even when not additive, vanishes on the subgroup killing W.

## 2. Two-letter tests and the possible coefficients

A point gives a local comparison by the direction construction of paper/basejoint.tex, over a quadratic étale algebra over Q₃. Choose one factor L. The common coefficient C of the scalar curve w³=cT(T−1) and the Picard equation lies in the image of L over H=LK. Indeed both twists use the same direction value, y(x−1) is a cube and the scalar elliptic model is that of paper/scalarplane.tex. All tests may be made over H.

For any unramified extension B of K, write S_C(B) for the scalar first image and N_B for the unramified line. For every unit coefficient used below the mixed first image is

    g S_{−C}(B) ⊕ i S_{C−h}(B) ⊕ j S_{C+h}(B).            (2)

The same formula holds on H also for nonunit coefficients. To see this take integral parameters on the two internal scalar curves and substitute them in the corresponding pair disks. Any pole can be inverted, changing the coefficient sign convention on T(T−1) only by a cube since (1/T)(1/T−1)=−T(T−1)/T³. The external factors are constant modulo cubes. In each internal disk the two first readings of a difference are opposite, and the coefficient shift is the square of its gap class. For the outer column take a scalar parameter T at inverse coefficient. If both factors are units, or one has positive depth d<3, replacing the respective duplicates by the nearby factors only changes cube classes trivially, since n−d>3. The mixed ordinate before this change is T(T−1)/w. The g component of the duplicated row is a nonzero multiple of [T]−[T−1]. For unit coefficient all first readings have unit representatives, also for the mixed curve by wild-short.md §1, so every pure N_B column is available by self-duality. Parameters with small factor of depth at least three contribute only C,N_B. The g coefficient class is available by the g/λ torsion Kummer. For a nonunit coefficient choose an equivalent representative of its inverse of valuation 1 or 2. The scalar dimension is exhausted by the coefficient and the leading residue directions from the small roots with ordinates of depth one, as in nonsplit-cube.md §2. These small factors have depth 2 or 1. In all cases one may take differences from an infinity reference on the mixed curve, with zero sum-zero readings. The internal and external columns exhaust the dimension by the split square relation.

A necessary condition is h∈S_C(H)∩S_{−C}(H). Here are the complete possibilities. Write I²=−1, and Aᵢ for the class of (1+Iλ)·4² over K(I).

| L | C |
|---|---|
| K | 0 and all ±z+tN, t∈F₃ |
| Q₃, Q₃(I) | 0 |
| Q₃(√3) | 0, ±Aᵢ |

The first-space certificate is in cyclotomic_order_check.py, using the exact residue procedure of ramified-order.md §1. For instance over K every coefficient with nonzero first digit and no positive component has S_C=W by the coefficient and last line. For C=±N the two spaces S_C,S_{−C} are distinct, each intersects W in ⟨N⟩, and their sum is the full unit subspace. Over K(I) the additional allowed coefficients ±Aᵢ have the spaces of ramified-order.md (1). Each enumerated basis has the full required dimension using explicit scalar parameters and torsion, so testing it gives an exclusion as well as an inclusion.

At any shared pure g input X∈S_C∩S_{−C}, take actual two-letter Kummers on the mixed and scalar factors with first gX. Apply the inverse of the actual gluing B to the scalar pair, so that the same plane coordinates are used on both sides. This is an integral invertible change since the scalar pair consists of identical Eisenstein copies. Write Δ_g(X) for their mixed minus scalar second difference on g. It is a character since g has zero row and column in the first digit after removing the scalar. Define

    Ω_C(X,Y)=inv( Δ_g(X) ∪ Y ),     X,Y∈S_C∩S_{−C}.           (3)

The ambiguity of the second difference is in S_C+S_{−C}, the exact annihilator of the intersection. Thus Ω_C is well defined. It is alternating by two-letter Kummer isotropy, as in ramified-order.md §3. Equivalently subtract the two Weil isotropy relations in orthogonal coordinates with the same g metric. The action on g through this precision agrees, so only the two transposed second differences remain. The g/λ torsion pair has matching second g component by unitarity. Thus the scalar first digit τ proportional to C, when nonzero, belongs to the radical.

For C=0 the restriction of (3) to W is nondegenerate. Indeed over K the outer duplication at −ζ,−ζ² doubles the scalar second reading on z. The scalar reading has nonzero valuation by ramified-order.md §4 or C29/wild.md §1. The resulting difference is detected against N. The same pair of inputs over K(I) works by restriction, since the degree is two. For C=±Aᵢ the very same valuation test of ramified-order.md §§4–5 gives Ω_C(z,N)≠0. Only the outer calculation there is used: take T of class z on the scalar curve with coefficient −C, duplicate on the mixed curve, and correct the first g class by a multiple of the coefficient using the torsion pair. All individual factors and edges here are killed over K(I)(∛ζ,∛N,∛Aᵢ), since h lies in W. The internal ordered terms have inverse argument of depth at least two. Thus the mixed g second is −Y_{−C} and its difference from the ordinary scalar second has valuation that of −Y₀ by the identity V(t)V(−t)=1/V(t²) in that proof. This does not use the internal scalar coefficients of (2).

The comparison requires zero discrepancy through the second g letter. These tests exclude C=0,±Aᵢ. Hence it suffices to consider H=K with a ramified coefficient C∈W. Then S_C=S_{−C}=W and Ω_C is identically zero since its radical contains the nonzero τ and its domain has dimension two.

## 3. Reference digits

Use signed orthogonal lifts as in crossed-central.md §5. Over K the scalar action at the trivial coefficient and the mixed action with scalar removed are denoted q₀ and R respectively. Thus the actions at C are q_C and q_C R. Write

    q₀=1+λ² a₀+λ³ b mod λ⁴,
    Rg=g+λ² Z₂+λ³ Ψ mod λ⁴.                                (4)

Here the first row and column on g in R−1 vanish modulo λ², and the first normalized digit exchanges u,e up to the common character. The vector Z₂ is additive, its g component zero by unitarity. The reference point g/λ² is rational, with first Kummer a₀g+Z₂. By (2) at C=0 all entries are in W. Under the local involution σ the label permutation interchanges x,y and 0,1, negating g and u and fixing e. For any precision here one can choose an involution in the finite image above σ by taking the odd part of the order out, and lift the basis by averaging and orthogonalization. The power λ² is even. Thus the e component of Z₂ has negative additive sign, hence positive cube sign, so vanishes. We obtain

    Z₂=u Z_u,       Z_u∈W.

Both Ψ_g and Ψ_u are characters, since the normalized first digit applied to Z₂ lands in the middle. The scalar a₀ spans z by the cyclotomic multiplier on the ninth roots. We will use

    Ψ_g=b mod W,       v(b)≠0 mod 3,    inv(z∪b)=0,
    v(Ψ_u)=0 mod 3 when m=0.                                (5)

The valuation of a character means that of any Kummer representative. For the first three assertions use the reference torsion Kummers (q₀R−1)g/λ² and (q₀−1)/λ². Their respective second g readings are b+Ψ_g and b. The outer duplicated second on a₀ is twice b modulo W, as in C29/wild.md §§2,4. The g second on each internal generator lies in W. To recall the check, work on the subgroup killing W. Take internal parameters approaching either endpoint for the effective coefficient ±h, giving the coefficient direction, and small parameters at ordinate depths one and three giving N. All factor and edge characters are killed. Terms from the chosen pair to the other pair have V argument of depth at least two, so V has depth at least three relative to one. At equality its last-line trace vanishes over the unramified cubic already adjoined, since the leading residues are in the original residue field. The reverse terms vanish on differences by the two-label identity in wild-short.md §2, and the terms within the external pair are constant by the inverse-argument bound. The two internal terms have zero sum on differences. This proves the g assertion. For the outer input use the duplication at −ζ and −ζ² as above. This proves Ψ_g=b modulo W. The nonzero valuation of the scalar second was proved in ramified-order.md §4. The cup with z is zero by two-letter isotropy of the scalar pair (a₀,b) with itself.

For the last assertion of (5) suppose m=0 and pass to F/K unramified cubic. The first vector of the reference mixed Kummer restricts to a₀g plus a multiple of uh. On the outer duplicated lift the internal second components vanish on the subgroup of G_F killing h,N_F, by the same bounds and equality of the crossed terms for the two labels within each pair. For the two internal h lifts use parameters arbitrarily close to the two endpoints on the effective ±h scalar curves. The internal V values now approach 1 and −ζ respectively, both cubes on this subgroup since h spans z. Every other contribution vanishes as above. Hence the second u coordinate of the reference point on this subgroup differs from zero only by restrictions of first Kummers over F, all unit classes by (2). The characters killed by this subgroup are units as well. This proves the last assertion since unramified restriction preserves valuation.

## 4. The third pairing and necessity in (1)

Suppose two actual triples have the prescribed top gh, second middle δ and matching second planes, with no bottom requirement yet. Denote their mixed minus scalar third g discrepancy by D_g. It is a character by the first g row and vanishing second g,g entry of R−1. Compare each triple by local Kummer isotropy against the corresponding torsion triple

    (q_C R−1)g/λ,      (q_C−1)g/λ.

Here and below the gluing has been pulled back on the scalar pair. These torsion triples have common top gτ, second difference uZ_u and third g difference Ψ_g. Subtract the two isotropy equations. After dividing by the common g norm one obtains

    inv(h∪Ψ_g)+inv(D_g∪τ)=0.                               (6)

In detail take the trace of the Hermitian cup using the metric on g,u also for the scalar pair. This is legitimate since the scalar coordinates can be changed by any invertible integral Eisenstein matrix, and the two scalar summands can be paired separately with arbitrary integral scalar weights. For the λ³ pairing on representatives X,Y modulo λ³ the Weil formula is the trace of the Hermitian pairing modulo 9, up to a common unit and sign. Indeed view X/λ³=λX/9 and lift the other element to Y/9 under multiplication by 9/λ̄³ up to sign. The inverse different λ⁻¹ in the alternating Tate form cancels the displayed λ. The lower coefficients of the two cups agree identically before taking trace. Their order-two difference gives the two terms of (6), and the negative product of the common u second of the input with Z_u times a norm ratio. This last cup is zero: that second is a scalar first above zero, hence in W, and Z_u∈W. There is no e second of the torsion triple. The extra first-digit action on u goes into e, annihilated by the first g, and the normalized second action on g has zero g entry. Finally Tr(λ²)=−6 gives a nonzero multiple of the inclusion μ₃→μ₉, injective on local degree-two cohomology by the Brauer invariant. This proves (6) including the precision of the test.

For an actual marked comparison D_g lies in W by §1. Thus (6) and (5) force inv(h∪b)=0, or m=0, since the unramified line detects valuation. Conversely, if m=0, equation (6) proves that D_g pairs trivially with τ for **any** such lower match. To obtain D_g∈W it then suffices to kill the valuation, because τ,N span W.

## 5. Two unramified cubics and an intersection

Assume m=0. Let F/K and F′/F be successive unramified cubic extensions. The residue fields have sizes 27 and 19683. In both fields the coefficient C=h+tN restricts to h. We need the first-digit projection of

    I_B = S_h(B) ∩ S_{−h}(B),         B=F,F′.

It is the same two-dimensional F₃-space in both fields. Its kernel in I_B is the corresponding N_B. The line of h is the fixed first-digit line for the residue Frobenius of K.

Here are details including the second-digit restriction. For a unit remove the Teichmüller residue, and write the first two digits as X,Y if its representative agrees with

    1+λX+λ²(Y+X²/2)    mod λ³

using unramified lifts. These are additive modulo cubes. Their common kernel among units is N_B. Write α,β for the coefficient digits of h, so α=±1. For each residue r other than 0,1,−1 solve c T(T−1) equal to the Teichmüller lift of r(r−1) with T reducing to r. The derivative is a unit. Put

    d=(r−1)/(2r−1),    v=r/(r−1).

The first digit of T is X=−dα. Its second digit is

    Y=−dβ + (d−d^{1/3}+α²(d−d³))/2.                         (7)

Indeed for a³=r the Teichmüller lifts satisfy
    [r]−1=[r−1]+3[a]([a]−1) mod 9
by cubing [a]−1, where brackets here denote Teichmüller lifts only. Hence the logarithmic second digit of T−1 is

    vY−a/(a−1)²+v(1−v)X²/2.

The two digit equations in the scalar product give (7). The values of d have cardinality |k_B|−3>|k_B|/3. Thus the first projections span the full residue field. Formula (7) is additive in d and gives every second digit of the scalar space, since the space has dimension [B:K]+1 and already contains N_B.

For the inverse coefficient replace (α,β,d) by (−α,−β,−d) at the same X. Equality in (7) is equivalent to

    d−d^{1/3} ∈ F₃,

because α²=1 and the expression in parentheses is the difference of this element and its cube. All nine solutions belong to the field of size 27: putting w=d^{1/3} gives w³−w∈F₃, so cubing three times fixes w. The assertions about I_B follow.

The alternating form Ω_h of (3) on I_F has radical **exactly** the line of h. The torsion pair gives this line in the radical. If N_F were in the radical, a scalar and a mixed lift above gN_F could be made to agree on the second g coordinate, since the ambiguity there is I_F^⊥. Restrict to F′, where their first entries vanish, and divide by λ. This gives actual first Kummers whose common g entry Y′ belongs to I_{F′} by (2). But the original second g cochain Y satisfies

    dY=−τ_F ∪ N_F

with τ_F proportional to the nonzero h. For f a lift of Frobenius over F the character Y′ on restriction therefore satisfies

    Y′(f γ f⁻¹)−Y′(γ) = −N_F(f) τ_F(γ),       γ∈G_{F′}.

This follows by evaluating the cochain equation twice. The first digit of the right side is nonzero, whereas every first digit in I_{F′} is fixed by that Frobenius. This contradiction proves the assertion, since an alternating form on a three-dimensional space with a nontrivial radical is either zero or has rank two. In particular

    X ↦ Ω_h(X,N_F)

is nonzero and its kernel is exactly ⟨h,N_F⟩ in I_F.

## 6. A lower match with controlled inner coordinates

For C=h+tN over K put τ=ℓ C for the scalar first digit, ℓ∈F₃× fixed by the deck convention. Start with 1/ℓ times the two g/λ torsion triples of §4. Their common first is gC and the second difference is uZ_u/ℓ. Add triples above −t gN on both sides. We describe a choice on the mixed side whose two **internal** second entries lie in ⟨N⟩, not just W.

Use the infinity chart

    b=1/T=c w³ ∏(1−t_i b),          w=λ, λ³.

The small roots have depths three and nine, and the difference of the two first vectors is a nonzero multiple of gN. This follows directly by taking the four classes of 1−t_i b and projecting off constants. Over F those classes vanish, so the individual factors T−t_i all have class −C at each point. We check that the second coordinates of the two labels within each pair agree there. In the notation of paper/scalarkummer.tex choose the cube roots w_i of T−t_i with ratios within each pair one to depth at least seven, since the original ratios have depth at least nine relative to one. Take the compatible ordinate of the point. Choose roots of each cross edge near its limiting sign, to depth at least four.

For two ordered terms starting in one pair and ending at the same outside label, the two ξ's agree relatively to depth at least four, and the same holds for their accompanying b's in the cochain formula (unrelated to the infinity parameter). Here ξ has negative depth, so the ratios of the U factors are one to depth at least four and the ratio of the two V values is one to depth greater than three. The latter has a cube root one to depth greater than one. In the defining formula for D the two exponents agree, because the two initial factor and edge characters coincide. Thus the difference of the D values is zero: the quotient of the two powers of ζ is one to depth greater than one. For the two opposite internal terms the arguments have inverse depth at least three and b/ξ is −1 to depth at least seven. Both V values agree with the same constant at infinity to depth at least four, and the corresponding U values agree with their same limits to depth at least three. The identical argument proves equality of the two internal D values. All other terms of scalarkummer:coord agree within the pair as well. The first difference vanishes on G_F, so passing to adapted Tate coordinates leaves these second equalities unchanged. Since the first mixed vector over K is on g alone, its two inner seconds are characters. They are therefore multiples of N, as asserted.

The resulting g second can be matched exactly by scalar changes because Ω_C is zero by §2. The mixed e second and the desired δ are in ⟨N⟩. Correct the e second by a multiple of jN, added in order λ. This also changes the u second by a multiple of N. The mixed u second now lies in W, and can be matched by a scalar first Kummer in order λ. All lower conditions have been met, and after subtracting the torsion pair and restricting to F, the second letters have only the common g coordinate. In particular no divided first input on the untwisted inner axis is required.

## 7. The two bottom valuations

Subtract the scaled torsion pair used in §6, restrict to F and divide by λ. Division here is legitimate for actual Kummers whose first is zero: their underlying points become λ-divisible, and the chosen divisions give the indicated lower cocycles. We obtain a pair of actual two-letter Kummers with pure first gY_F, where Y_F∈I_F. Before restricting, the first g difference from the scaled torsion was −tN. Thus its second cochain on K satisfies

    dY=t τ∪N.

For a lift f of Frobenius over K this gives

    Y_F(f γ f⁻¹)−Y_F(γ)=t N(f) τ_F(γ),         γ∈G_F.

Consequently Y_F modulo ⟨h,N_F⟩ is t times one fixed nonzero vector modulo that plane. Indeed the induced first-digit difference is t times a fixed nonzero digit for t≠0, and the kernel of this difference on I_F is just that plane by §5. The identification of the restricted coefficient with h is by a common cube scaling on both factors. Its choice changes neither first digits nor (3). The valuation of the g discrepancy of this divided pair is a fixed nonzero multiple of Ω_h(Y_F,N_F), since N_F detects valuation. Thus over K

    v(D_g)=ℓ⁻¹ v(Ψ_g)+k t      mod 3,       k≠0.               (8)

The multipliers in this formula are independent of t. To see that the valuation does not depend on the initial lower match, take the difference of any two matches with the same first vector and divide by λ over K. The common g first is in W. Its contribution to the g second difference is a unit by Ω_C=0. Any additional mixed inner first rows contribute only units on g: pair them by two-letter isotropy against the pure gN lift of §6. The inner seconds of that test are multiples of N, and the inner first entries are units by (2). The first action on g is scalar, so there is no other term. This proves the claimed independence and hence uniqueness among t=±1.

For the u coordinate, the mixed second on an arbitrary pure gY_F lift is a character and is a unit. To check it, pair this lift by two-letter isotropy against uN_F. A lift of the latter has second g coordinate in ⟨h,N_F⟩. Indeed take the two internal small-root differences with ordinates of depths one and three, at their respective effective coefficients from (2), prescribing a nonzero final trace by the leading residue. On the subgroup killing h,N_F all individual factor and edge characters vanish. The external ordered terms vanish on differences as in §3, including at n=6 since their leading residues are in the original residue field of F. The sum of the two internal terms vanishes on differences as well. Thus the claimed g second vanishes on this subgroup. The pairing from it is zero because Y_F,h,N_F all belong to S_h(F). The other pairing reads the desired u valuation. In this calculation the normalized first action connects u only with e, contributing nothing. The divided scalar u second is also a unit, since it is above zero. The torsion pair contributes Ψ_u/ℓ in the original third u discrepancy, a unit by (5), since Z₂ has only u component and the product τZ_u restricts to zero on the subgroup killing h. More explicitly restrict the third differences to that subgroup first, where the product term vanishes. The kernel of restricting additive characters there is a line of units. This verifies the valuation assertion even though the original u discrepancy by itself need not be a character. The actual residual bottom after subtracting the marking is a character, and the marking is zero on the same subgroup of G_F.

Choose the unique t=±1 killing (8), possible by (5). Equation (6) then gives D_g∈W as desired. The residual u bottom is a unit and can be removed by the entire u projection S_{tN}+W of (2). The g bottom can be removed by the embedded scalar first condition W. These corrections are by order λ² and do not affect the lower match. Formula (6) of crossed-central.md now gives an actual graph Kummer for the marking. The local equivalence with a point on the cubic over K, and quadratic descent to Q₃, prove (1).

## 8. Global consequence when m=0

Use the arithmetic hypotheses of two-sign-criterion.md, including the manuscript finiteness and normprimes:product inputs, proposed C23/nu.md arithmetic and every tame local solubility test of tame.md. In the setting of §1 the result under these hypotheses is

    X(Q) ≠ ∅   if and only if   m=0.

In particular the positive direction does not use the additional ordinary Schinzel input. Here are the changes to the earlier schedules.

Use the totally imaginary working degree sixteen over the quadratic label base k₁, with disjointness, ordinary and sign class-group provisions, split tame prescriptions and arbitrarily many direct private places as in two-sign-criterion.md §4. At one place above three prescribe

    D₀=Q₃(ζ₉+ζ₉⁻¹),       D′=D₀ times the unramified cubic,
    K, K,

where D′ denotes the compositum field of degree nine. At the other use eight K factors. On each K use the successful coefficient and actual comparison of §7 with the appropriate conjugate orientation. Here D_v=W and

    L_v=g W ⊕ i S_{tN} ⊕ j W,         E₀=⟨N⟩,   G=W,   T=units.

Indeed each inner coefficient is read in (2), and S_{tN}∩W=⟨N⟩. Here E₀,G,T denote the pure middle, the middle with scalar plane, and the full middle projection respectively. The pure and projected plane conditions are Ξ=gW+u⟨N⟩ and Π=gW+u(units). The cost of a matrix M on movement r is proportional to uᵗMu. In the original plane frame the two orientations are perpendicular. Thus these sites alone force j=2, with τ not pure, and allow the symmetric line diag(1,−1). The tame conditions impose no other cost. The old sums vanish locally by middlestart:unram: the square primitive works by scalar Kummer isotropy, and the possible extra additive primitive through the lines belongs to W by §1, annihilated by τ∈W. No proportionality of h and τ is needed.

On D₀ the coefficient is one. Over H₀=D₀K all gaps are cubes and the line image is central unramified. Take the comparison of wild-short.md. Formula (2) with three copies of S₀ still holds here, by the same duplication and internal arguments: depths are measured in λ units, and any small factor of depth at least three contributes at most the last line. Select negative cube classes on the scalar and mixed plane and positive cube classes on the middle, as in nonsplit-cube.md §3 for κ=χ. Put l=dim S₀(H₀)^−. Then 1≤l≤4 since N is present and negative, and the first image dimensions are l and 4+l. The respective kernel invariant dimensions are 1 and 2. The old sums vanish since r and τ are zero.

On D′ all lines split over H′=D′K. Use the zero comparison and a coefficient in D′ of integral valuation two in H′. For example take the square of π=ζ₉−ζ₉⁻¹, which is negated by the involution before squaring and has integral valuation one there. On H′ the scalar space S_C has the valuation direction and the three-dimensional residue directions at each of grades 1,4,7. Indeed small roots with ordinates of integral depths 1,2,3 give those exact leading digits in [1−T], up to sign, and the resulting dimension ten exhausts the first space. The inverse space has grades 2,5,8 instead, with the same valuation direction. Thus their negative parts X₀,Y₀ have dimensions six and three and are disjoint: the involution is trivial on residue and negates π, and the indicated negative grades are distinct. By the same internal construction and outer duplication the full mixed condition is the direct sum g S_{−C} ⊕ i S_C ⊕ j S_C. Even at n=6 the small factors used here have λ-depth at most 8/3 so the duplicate errors are cubes. Downstairs

    D_v=X₀,      Π=Ξ=u X₀ ⊕ g Y₀,      E₀=G=T=S_C^+.

The first dimensions are 6,13 with invariant dimensions 1,2. In particular the old sums vanish and the only missing axis is g.

Including archimedean and global kernel terms the baseline is

    (0,−1)+(l−1,l+2)+(5,11)−(6,18)=(l−2,l−6).

Take three good + primes and l−1 good − primes as in two-sign-criterion.md §4. The result is (d_E,d_P)=(2,4).

## 9. First graph and terminal verification

Use the notation U,V,D,E₀,G,T,Π,Ξ of cube-pair.md §3 with e₀=dim E₀, g₀=dim G/E₀, p=dim(Π+D²)/D² and m₀=dim V. The new exceptional site has six missing and three extra directions, so

    dim L=e₀+2 dim D+p−6,           dim T=e₀+g₀+p−3.

Select Hν=R plus local complements to D as in that section, but on D′ take a complement containing the graph of an injection Y₀→X₀, using Y₀ itself as the complementary coordinate before tilting. Thus Hν projects onto U/D, and intersects D in R. At D′, where R vanishes, a plane in the two copies of Hν and in Π has zero g component since the tilted Y₀ must meet Y₀ trivially. Its u component also vanishes by the complement condition. This proves that a mixed first row whose middle is in G has plane in D² everywhere, using Ξ⊂D² away from D′. Three independent linear forms γ_a on X₀ annihilating the tilted image from Y₀, extended by zero on the original local complement and everywhere else, are in Hν^⊥. Hence the three pure opposite rows (0,g γ_a) belong to A_P, just as in cube-pair.md §3.

Keep the α coordinate parallel to u and β parallel to g at D′, using the diagonal similitude of that note. For the ordinary graph take a lift Ĝ of G/E₀ containing τ, seven separate fresh pure B₀ coordinates, and four private additive μ_i in T^⊥ on disjoint pairs. Set

    Hχ=Ĝ+B₀+(a complement of T in the common kernel of all four μ_i).

This has dimension

    g₀+7+m₀−(e₀+g₀+p−3)−4=m₀−e₀−p+6,

as required by the indices and dim L. Every mixed first row therefore has middle in G and a matrix plane. Every matrix plane occurs since movement is zero at D′. We have dim B_P=11 (torsion, mark, one pure symmetric, eight complementary middle rows) and dim A_P=7, exhausted by the three pure plane rows and four μ_i. All new pure rows have the same private or direct continuations as in cube-pair.md §§3–4. Realize Hν first, then Hχ, using C23/nu.md §1 with one scalar.

Use the 3 by 4 opposite primary block [I₃ 0], the zero μ block and a nonsingular complementary alternating block of size eight as in cube-pair.md §4. At D′ the full scalar u direction is available, so all pure third tests are settled by the ordered α division there, since J e_β spans u. Elsewhere the plane inclusions supply the same tests directly. For a remaining middle test, its functional on Π annihilates Π∩D² because its middle kills G. The scalar-dual plane partner therefore exists by extending that functional from Π+D². This also handles the tilted site, without assuming Ξ⊂D² there.

For the symmetric line at K the middle correction after subtracting the signed marked trial is a multiple of δ∈⟨N⟩. It is available purely on e by (2), and the plane after subtraction has zero first scalar so is scalar-dual at the second letter. Thus the symmetric trial has exactly the correction of two-sign-criterion.md §6. At D₀,D′ movement is zero and at tame places use the same cited corrections. In the diagonal frame S e_β is nonzero, so the single remaining μ_i and S use the secondary and fourth controls of C23/nu.md §8. The complementary middle rows are independent modulo τ, and the private tests each have their separate supports. The finite-group argument and the single normprimes:product application of cube-pair.md §§4–5 now give the conditional consequence. All choices before this terminal step use only the local comparisons established above.

## 10. Examples and a direct arithmetic test

In nonsplit-cube.md §4 suppose k is odd, k≥3, d/3ᵏ≡1 mod 3, ℓ=(3k+1)/2. With θ²=−d and θ=3^((k−1)/2) λ η, the unit η belongs to Q₃. We have

    x=θ³δ,     δ−δ⁻¹=(1+s³)/θ³,      δ≡1 mod λ.

Here θ³λ=3^ℓ η³ and η³≡±1 mod 9. The simple-root equation shows that δ agrees with ζ or ζ² modulo λ⁴ exactly when

    (1+s³)/3^ℓ ≡ ±1 mod 9.

Indeed ζ−ζ²=λ and the right side of the simple-root equation has depth one. Among units one modulo λ the cubes are precisely those one modulo λ⁴, by the residue field of size three. This proves that the displayed congruence is equivalent to m=0 in (1).

Use k=5 and the notation of deep-pair.md §8 with d₀=29407, w=4/d₀, R²=8476779960709 and

    s=(58810+R)/2910897 · (B+JR)/(B−JR).

The following table gives three examples, all with n=15, where t₀ specifies s≡−1+3⁷ t₀ mod 3¹¹ at R≡1 mod 3.

| t₀ | J | B | local point at three |
|---:|---:|---:|---|
| 1 | 32114709110 | 225478724598000001 | yes |
| 4 | 9845205446 | 225478799757574867 | no |
| 7 | 62735276648 | 225478724598000001 | no |

The real, tame and geometric simplicity tests are those of the cited example. All pass. The first row has a rational point conditionally by §8. The other two are obstructed unconditionally. See [cyclotomic_order_check.py](cyclotomic_order_check.py) and [its log](cyclotomic_order_check.txt) for the exact local and arithmetic congruences, including the 97 certificate. The additional t₀=3 in that log has unramified h and is outside the present hypothesis.
