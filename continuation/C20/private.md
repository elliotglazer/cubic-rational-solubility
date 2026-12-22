# C20. A scalar third character as a possible private test at an isolated pair

This is a local construction for the arithmetic comparison of [C13/quartic.md](../C13/quartic.md). The statement about the local Kummer subspaces is unconditional. The enlarged scalar group suggested in §§4,8 is superseded by [critical.md](critical.md) and [assembly.md](assembly.md). Those use §§5–7,9 while keeping just the original scalar characters.

## 1. A split auxiliary place

Let H be a finite unramified extension of Q₃(ζ₉), with ζ₉³=ζ, π=1−ζ₉, integral valuation v(π)=1 and residue field k. Thus v(λ)=3, λ=ζ−ζ², and 3/π⁶ reduces to −1. Consider four labels

    x=a+g,     y=a−g,      0, 1,       δ=2a−1,
    v(g)≥18,    δ≡d π³ mod π⁶,      d=±1.

Suppose all differences and both a,a−1 are cubes. Use the same coefficient C on the scalar z³=C u(u−1) and the mixed W³=C T(T−1)(T−x)(T−y). Denote the first Kummer images by S and L respectively, with L written in the order e,f₁,f₂ of the middle and the two pair-difference evaluations of [multisection.md](multisection.md). Denote by Π₂ the projection of L on f₂.

**Proposition.** There is a unit coefficient C and a class γ such that

    γ ∈ S,       γ e ∈ L,         γ ∉ Π₂.

One may take C=1+cπ where c is any unit satisfying Tr_{k/F₃}(1/c)≠0. In particular γ lies in the scalar and pure middle conditions but **cannot occur on the second plane coordinate, even with arbitrary companions**. On the first plane coordinate the isolated pair carries S by paper/scalarplane.tex, Proposition scalarplane:one.

The conditions can be arranged for the m=h, d_original≡−1 case of [wild-isolated.md](wild-isolated.md), where d_original=(s/c_original)³. Indeed Y²≡−3 modulo 9, so the present δ=Y is ±λ modulo λ³. Also λ≡π³ mod π⁶ by expanding ζ=(1−π)³. The center a is close to −ζ or −ζ² in depth ≥9, and the required unit cubes follow after unramified extension of degree divisible by three. The same holds for a−1 and the nearby labels. The lines become trivial after a further unramified extension if needed, by the central formula and the depth bound in wild-isolated.md §1. The residue degree may be divisible by three in this construction.

## 2. Four rows near the boundary

Write U_j for the image of the j-th unit subgroup in H×/H×³. Then U₁₀=0 and U₉ is the last line, identified by the trace of the leading residue using the separable residue equation after cubing 1+λt. The coefficient of π⁹ differs from that of λ³ only by a scalar in F₃×. All first Kummer entries on both curves are unit classes. Indeed away from the isolated pair use that the sum of valuations of the linear factors is divisible by three, and in that pair the smaller unequal depth is the gap depth, a multiple of three. These observations hold over every finite extension, and taking norms gives the assertion for divisor classes. By self-duality U₉ is in S and U₉ occurs independently on all three axes of L. We may therefore calculate modulo U₉. By branch torsion [C] also occurs on every axis since all finite label differences are cubes.

Use the polynomial E(v)=1+v+v²/2 for v of depth at least three. It is multiplicative for addition up to depth nine, since the first neglected terms involve three factors and there is no denominator divisible by three. For a unit t and j=1,2 write z_j=π^{3j}t³, and denote

    K_j(t)=[E(z_j/C)],        J_j(t)=[E(C z_j)]        modulo U₉.

Both K_j occur on the scalar curve: solve −u(1−u)=z_j/C near zero, then [1−u]=K_j since 1−u=1+z_j/C−(z_j/C)² modulo terms of depth nine and −1≡1/2 mod 3. The sign and multiple of the first evaluation can be chosen, and [C] removed by torsion.

For the mixed rows we use points outside the isolated pair. The two close factors may be replaced by (T−a)² both in the cube condition and the evaluations, since at all test points v(T−a)≤0. In particular f₁ is zero. We claim the e,f₂ rows include

    (K₁(t), −d K₂(t)),      (K₂(t),0),
    (−d J₂(t), J₁(t)),      (0,J₂(t)).                         (1)

First set T=a r and solve

    −r(1−a r)(1−r)²=z_j/C

near zero. This gives an actual point as the removed constant is a³. Relative to the scalar root u above, r−u has depth at least nine. Indeed the deviation of the right multiplicative factor (1−a r)(1−r) from one has depth at least six because v(a+1)=3. After removal of coefficient classes the two entries are

    [1−r],      [(1−a r)(1−r)].

Use also the reflected calculation T↦1−T, a↦1−a, which negates the f₂ entry and retains e. Average these two rows, dividing by two in F₃. The e entry is K_j(t). In f₂ the two quadratic terms differ only in depth nine, so the average is represented by

    1−δu/2 ≡ 1+δz_j/(2C)       mod π⁹.

For j=1 this gives −d K₂(t), since 1/2≡−1 modulo 3. For j=2 the class vanishes. This proves the first two rows.

Next put T=a+1/u and solve at zero

    u=C z_j B(u),        B(u)=1+δu+a(a−1)u².

This gives C T(T−1)(T−a)² a cube. We have u≡C z_j modulo π⁹. The two evaluations are

    [1/B(u)],       [(1+a u)/(1+(a−1)u)].

Take half the difference between t and −t. The odd parts modulo π⁹ are [1−δ C z_j] and [E(C z_j)]. These statements follow by expansion to order two, taking the square root of the quotient near one for the half. This proves the other two rows of (1).

## 3. Making both rows pure and testing their pairing

Set C=1+cπ and choose t=1/c, with any fixed lift of a residue having the required nonzero trace of 1/c. For arbitrary t the class K₂(t)+J₂(t) is represented, on dividing by (1−π²t)³, by a unit

    1+π⁸(c²t³−t) modulo π⁹.

Indeed C+C⁻¹≡2+c²π² mod π³ and 3/π⁶≡−1 modulo π. Thus for our t the sum is zero modulo U₉. Adding multiples of the two high rows of (1) to the two low rows gives

    (K₁(t),0),      (0,J₁(t)),

with the f₁ entries zero. This calculation gives actual rows since every required U₉ adjustment is available independently.

Set γ=K₁(t), β=J₁(t) with any lifts from the scalar and mixed calculations. After dividing their representatives by (1+πt)³ the respective leading expansions are

    γ : 1−π⁴c t³ +π⁵c²t³  mod π⁶,
    β : 1+π⁴c t³           mod π⁶.

Their Hilbert pairing equals that of γ with γ+β. It is nonzero since Tr(−c³t⁶)=−Tr(1/c) is nonzero. To verify the leading-coefficient criterion directly write the two representatives as 1+A,1+B of exact depths four and five. The Steinberg relation applied to −A(1+B) and then to −A gives

    (1+A,1+B) = (−A(1+B), 1+AB/(1+A))

for the additive Hilbert symbol. The right second entry has nonzero trace in depth nine and is therefore unramified nontrivial. The first has valuation four prime to three. This proves the pairing assertion. The possible U₉ changes do not affect a pairing with unit entries.

The pure row β f₂ now rules out any row whose f₂ entry is γ by self-duality, since the axes are orthogonal. This proves the proposition.

## 4. Proposed use and exact limitation (superseded)

At two conjugate completions above three of the Sylow base the C₄ generator interchanges f₁ and f₂. Use the proposition at a split extension of each. A global additional scalar class restricting to the displayed γ on each and to zero elsewhere supplies a pure middle row of the opposite threefold condition, while **no nonzero plane vector times this class** can belong to the projected threefold condition simultaneously at both places. Different proposed classes can have disjoint pairs of supports. Such a class can only be used by enlarging the scalar first group: it belongs locally to the scalar condition at every place.

In a graph with first scalar group enlarged by g such classes, the enlarged span costs two dimensions per class upon projecting the plane quotient Z₀ to Z. Negative excess from each of the two orientations of the nonsplit donors in paper/scalardonors.tex must compensate this loss for the injection of X. This is why the local calculation alone does not give a global proof. Further issues are the primary radical on the original movement characters, the ordered third comparisons if both exceptional axes remain present, and the final simultaneous continuation.

## 5. A nonsplit auxiliary place of exact defect one

Here is a stronger result in the same isolated case. We give the dimensions since they are relevant independently of the subsequent graph choices. Let H be as in §1 with **odd** residue degree l, possibly divisible by three, and D₀ the index-two subfield fixed by the extension of conjugation ζ₉↦ζ₉⁻¹ acting trivially on the residue field. Use the m=h, d_original≡−1 configuration of §1, killing the line and difference characters as there. On replacing ζ by its inverse as needed,

    a≡−ζ mod π⁹,     C=1−(π π̄)² ≡ 1−π⁴+π⁵ mod π⁶.

Here π̄=−π/(1−π), so the coefficient indeed belongs to D₀. In the normalized scalar and mixed models take this particular common twist. Superscripts + and − now denote the two actions on ordinary cube classes over H, with the additive characters over D₀ corresponding to −. On a positive grade j prime to three these signs are (−1)^j, and the last line U₉ has sign −.

**Proposition.** Over H the scalar condition S contains U₇ and consists, modulo U₇, of the classes

    [1+A(π⁴−π⁵)],       A in the unramified integers.

The mixed condition splits as

    L = e S ⊕ f₁ S ⊕ f₂ S′,

where S′ is obtained by replacing one negative direction of S at grade seven by one positive direction at grade two. Precisely,

    (S′)⁻ = {u in S⁻ : Tr(grade₇ u)=0},     (S′)⁺ ⊃ S⁺,    dim((S′)⁺/S⁺)=1.

Consequently over D₀ we have in the notation of paper/scalardonors.tex

    d(E)=l,    d(P)=4l−1,    Δ=−1,     h=0,    z₀=1.

Every class γ∈S⁻ of nonzero trace in grade seven yields a pure middle A row excluded on the B plane coordinate f₂. In particular this is a defect of **one**, independent of residue degree.

### High rows

The argument of §2 applies without change. Here K₂=J₂ modulo U₉ and thus all K_j occur purely on e and all J_j purely on f₂. The grade-eight coefficients of K₂(t) and J₂(t) are both t modulo π by division by (1+π²t)³. The grade-seven coefficients of K₁(t) and J₁(t) are respectively

    t+t³,       t−t³.

Indeed divide by (1+πt)³ and then by (1−π²t²)³ to remove the term of depth six. We have 3/π⁶≡−1 modulo π and the coefficient of π⁴ in C is −1, giving the two formulas. Since l is odd, t+t³ fills the residue field, and t−t³ fills the trace-zero hyperplane. This proves the required high inclusions. On the f₁ axis we use the full elliptic S as in §1.

### Middle grades

For the scalar take u reducing to r in the residue field away from 0,1,−1. Fix z to be an unramified lift of the residue cube root of r(r−1), and solve C u(u−1)=z³ near r by the unit derivative. Relative to an unramified lift of r the class of u modulo U₇ is represented by

    1 + ((r−1)/(2r−1))(π⁴−π⁵)

using any unramified lift of the coefficient. Indeed through degree five one calculates in characteristic three, and all unramified constants are cubes modulo U₇. Terms of depth six can be removed by cubes without disturbing grades below seven. For l>1 the coefficients span the residue field, since the fractional linear function is injective on its domain of size 3^l−3. At l=1 use [C] itself. These classes and the high rows have dimension 3l+1, the full scalar dimension, proving the assertion for S.

For the mixed condition take T with the same restriction on r. Write G(T)=T(T−1)(T−a)². As in §2 the outside correction is a cube. Fix the right side of C G(T)=z³ using an unramified lift of its residue cube root. The derivative is a unit because the remaining possible critical residues solve r²−r−1=0, absent since l is odd. The change from the unramified representative of r starts at degree three, from the degree-three term of a. Modulo π⁶ the orders four and five of the relative adjustment are due to C alone: all cross terms have depth at least six. The degree-three terms in both Kummer evaluations can be removed by cubes without affecting degrees four and five. Thus the two entries modulo U₇ are of the same type as in the scalar case, with vector of coefficients

    (1,−r−1)/(r²−r−1).

Indeed divide the logarithmic derivatives of the two evaluations at a=−1 by that of G there. After multiplication by r(r−1)(r+1) the resulting numerator entries are 1,−r−1 and the denominator is r²−r−1 in characteristic three. Replacing r by 1−r keeps the first entry and negates the second. Each entry separately takes at least (3^l−3)/2 values, greater than 3^l/3 for l≥3. Thus the two sets span independently. For l=1 use [C] on both axes.

### The missing positive row

Pass to the unramified quadratic H(i) with i²=−1. In this field take

    T₀ = 2+i+π²+2π³+2π⁵,       z = −1−iπ+π².

Then C G(T₀)≡z³ mod π⁸. For example both sides equal

    2+iπ³+2π⁶+iπ⁷ mod π⁸,

by ζ=(1−π)³ and 3≡−π⁶ mod π⁸. The derivative has depth two since modulo π³ one can use a=−1, with T₀ shifted by π² from the simple critical residue 2+i. Hence there is a root T≡T₀ mod π⁶ of C G(T)=z³ by Hensel. Taking norms of the two evaluations gives an actual row over H. Modulo π⁶ the three relevant norms of T−a,T,T−1 are respectively

    1+π⁴−π⁵,     −1+π²−π³+π⁴,      −1−π²+π³+π⁴−π⁵.

Their last two product is one to this precision. The e entry is thus [C] modulo U₇ and can be removed entirely by the e high rows and torsion. The f₂ entry β has leading term 1+π². By the signed involution projection we may retain just the positive part of β, keeping this leading term. This gives a pure positive f₂ row.

### Exhaustion and descent

The pairing with β of a class in U₇ equals a fixed nonzero multiple of the trace of its grade-seven residue by the same Steinberg identity as §3, using first depth two. In particular every mixed row with f₂ entry in U₇ has that entry in the trace-zero high space already obtained purely on f₂. The independent middle-grade rows can therefore be made pure: for e simply remove their high f₂ entries, and for f₂ remove the high e entries. All of e S is now present. Taking the positive eigenspace on the pure f₂ rows gives all S⁺ there, since the entire positive grade-eight group is already present. The remaining grade-two row β supplies one additional positive class and the negative high space has codimension one in S⁻. This gives 3l+1 independent classes also on f₂. The three full spaces exhaust the mixed dimension.

We have dim S⁺=2l and dim S⁻=l+1. The signed invariant B dimension on the mixed curve is therefore 2l+(l+1)+l=4l+1. Subtract the two invariant kernel dimensions, and on the scalar subtract one, giving the two indices. Subtract [D₀:Q₃]=3l additionally for Δ. In the plane the first axis has the full scalar additive condition and the second a hyperplane of it, giving exactly the stated defects. The pure middle A condition is the additive annihilator of S⁺, which equals S⁻. This proves the proposition.

## 6. An exact positive companion

In the same configuration there are nonsplit auxiliary places with **both** plane defects zero, Δ=0 and arbitrarily large positive adjusted elliptic index. We give a direct proof; the exact defect assertion improves the inequality from tamegraph:tame for this use.

Let D₀ be an odd-degree extension of Q₃ of absolute ramification index e≡3 modulo 4 and odd residue degree l, H=D₀(ζ). Now v_H(λ)=e, v_H(3)=2e. Enlarge D₀ so all lines split there, and 2, the four finite label differences (all nonzero differences understood), a and a−1 are cubes over H. Require also that over H(i) the two simple residual critical points away from the branch locus for G(T)=T(T−1)(T−a)² lift to critical points whose coordinates and critical values are cubes. The residual quadratic r²−r−1 splits over the residue field of H(i), and both lifts already lie in Q₃(ζ,i). These requirements are simultaneous: start over Q₃(ζ,i), take all cubic radicals and their conjugates, also splitting the line group of odd order over the Sylow base. A Sylow two-subgroup fixes an odd degree D₀ with D₀(ζ,i) equal to the whole field. Cubes needed in H itself descend from the quadratic extension by norm. Additional odd ramification can secure the congruence on e and unramified odd extensions can make l as large as desired.

Use C=1 in cube classes, thus the elliptic parameter t=1 is available. Then

    S=U_{(3e+1)/2},       L=(e_axis ⊕ f₁ ⊕ f₂) S.            (2)

Here e_axis denotes the middle basis vector, distinct from e the index.

### A local depth observation

Work first over H(i) or any finite extension, keeping the extended valuation. Consider a polynomial F with integral coefficients that are cubes modulo 3, and a point satisfying F(T)=z³ with T integral. If F′(T) is a unit then T is a cube modulo 3. Indeed form the polynomial with coefficients chosen cube roots modulo 3. At the residue cube root of T it has value the residue of z and nonzero derivative, so it can be solved with right side z there. The cube of this solution has F-value congruent to F(T) modulo 3 and agrees with T modulo 3 by the unit derivative. Thus any factor T−b with b a cube modulo 3 and T−b a unit is itself a cube modulo 3.

Suppose instead F has a critical point r in the residue disk with

    F(r+u)=z_r³+u²B(u),     B(0) a unit,

where r and all coefficients of B are cubes modulo 3. Then u, hence also T, agrees with a cube to **absolute** depth at least 3e/2. If n=v(u)≥3e/2 this is immediate. Otherwise z−z_r has valuation 2n/3: it is positive and must be less than e, so the cubic term dominates in z³−z_r³. Therefore

    u²B(u) = (z−z_r)³ (1+error),       v(error)≥2e−4n/3.

Write B(0) congruent to b³ modulo 3 with b a unit and put W=u√(B(u)/B(0)), with the square root one at zero. We have W² relatively equal to ((z−z_r)/b)³ to the indicated depth. In particular (z−z_r)/b has square class trivial, since its cube is a square times a principal unit. Choosing a sign of its square root gives W congruent to a cube to absolute depth at least 2e−n/3≥3e/2. The power series expressing u in terms of W has integral coefficients that are cubes modulo 3: the same is true after taking the indicated square root by recursion and after inverting a series with linear term one. Substitution preserves congruence to a cube to any absolute depth ≤2e, by the Frobenius identity modulo 3 and convergence on the positive-depth disk. This proves the claim. The argument includes z_r=0.

### Application

For the scalar polynomial T(T−1) the only finite critical point is 1/2 with critical value −1/4, and the constant requirements hold. At simple zeros the other unit factor suffices, since the product is a cube. At poles use the integral coordinate 1/T, multiplying the equation by (1/T)³. This proves that each scalar evaluation is a unit class of depth at least 3e/2.

For the middle and f₂ coordinates of the mixed curve one can use G away from the close pair. Indeed v(g)≥6e. If v(T−a)≤3e, then replacing the two close factors by (T−a)² changes their product by a cube. If v(T−a)>3e, both T and T−1 are cubes and the two desired entries are trivial by the original equation. In G the two nonbranch critical points mentioned above are simple, as is the critical point a at the double root. All the hypotheses of the observation hold. At a root of any one of the three linear factors, the other two factors are units and suffice, since the exponent of the remaining one is prime to three. At infinity put U=1/T and multiply by U⁶, obtaining U²(1−U)(1−aU)² and applying the double-root case at zero. Thus both projected entries have depth at least 3e/2.

The conclusions apply to divisors by taking norms of point evaluations, whose unit representatives retain the depth by taking the product of conjugates. Norming down from H(i) also suffices for H since two is invertible modulo three. One may move divisors off the finite exceptional points. The scalar dimension is 1+el, precisely that of U_{(3e+1)/2}: there are e grades prime to three from that depth up to 3e−1, and the final trace line. This proves the scalar equality. The first pair contributes f₁ S by the isolated disk calculation, so its projection lies in S by self-duality. All three axes are now bounded by S and dimension gives (2).

For e≡3 modulo four exactly (e+1)/2 of these e grades are odd, and the trace line is odd as well. Hence d(E)=(e+1)l/2, and the adjusted value is l/2. From (2) both defects vanish. The invariant mixed dimension is dim S⁺+2 dim S⁻=1+el+dim S⁻, giving Δ=0 as claimed.

## 7. Full discrepancy at the original split places

We can use the ground K=Q₃(ζ), with the coefficient C=1 and the comparison of [wild-isolated.md](wild-isolated.md), for the m=h, d_original≡−1 case. The sign has been split here, but all the initial local data still come by restriction from Q₃. Normalize λ-depth on K to one. Write q=[x/(x−1)] and let n denote a nonzero unramified character. Then

    S = ⟨q,n⟩,             L = (e_axis ⊕ f₁ ⊕ f₂) S.

Indeed S is the full additive space from Q₃ by wild-isolated.md §2. The pure f₁ S is given by the isolated disk. Both remaining q entries are pure by division of the opposite kernel points: the first matrix has only the off-diagonal e_axis,f₂ entries proportional to q since the common scalar vanishes, p=0 and the opposition is zero. The unramified entries are pure on all axes since all evaluations are unit classes as in wild-isolated.md §4. This proves equality by dimension.

**Claim.** For every symmetric S₀ the two-letter trial of paper/middlemore.tex (middlemore:trial) is locally Kummer. In particular its discrepancy vanishes on all of L; no single-axis ordering hypothesis is needed for this assertion. The scalar second letters can be taken to be the indicated restrictions of any scalar Kummer lifts or varied by local second Kummer classes.

### The unramified row on the second axis

We first compare one particular local unramified pure f₂ row with the corresponding elliptic row. Write a=(x+y)/2, g=(x−y)/2. Choose ζ or its inverse so that a≡−ζ modulo λ³. Use z=λ and solve near zero

    u=z³(1+(2a−1)u+a(a−1)u²),        T=a+1/u.

Then T(T−1)(T−a)² is a cube, and replacing the last square by the two close factors preserves that property. The middle entry and first axis vanish and the second axis is [(1+a u)/(1+(a−1)u)], the nonzero depth-three line. Subtract a reference point of the same type with z=λ². On the elliptic z_E³=T_E(T_E−1) use T_E=1/u_E with u_E(1−u_E)=z³ and the same reference rule. The ratio entry [T_E/(T_E−1)] is identical to the mixed one, including orientation.

Use Lemma scalarkummer:cochains and restrict both differences to

    I₀ = Gal(K̄ / K^nr(ζ₉)),     π=1−ζ₉,     ζ₉³=ζ.

This group equals inertia intersected with ker q, as x and x−1 are congruent to −ζ and ζ² modulo λ³, and q generates that radical modulo unramified characters. Every linear label character and every edge character at our points vanishes on I₀. Thus the second entry on any label i is minus the sum over j≠i of the Kummer characters of V(ξ) as in that lemma. Work throughout the next calculation with v(π)=1. For h_ij³=t_j−t_i and ξ³=(T−t_i)/(t_j−t_i), we have

    ξ⁻¹ = z h_ij(1+O(π³)),
    V(ξ)/V(∞) = (1−ζ² ξ⁻¹)/(1−ζ ξ⁻¹)
              ≡ 1+λ z h_ij mod π⁹.

The bound on the first ratio follows by taking the cube root of a unit which differs from one in depth at least nine. Any change of cube root has depth at least three in the relative error. The same formulas hold on the elliptic. In depth nine every unit is a cube on I₀ because the residue field is algebraically closed. The reference terms vanish to this precision.

For the f₂ component the terms between 0 and 1 agree with the elliptic calculation. The product of the remaining ratios, taking label 0 minus label 1, is

    1−2λ²(ζ₉+ζ₉²) mod π⁹.

Indeed h_{0,x}, h_{0,y} agree with −ζ₉ modulo π³ and h_{1,x}, h_{1,y} agree with ζ₉² to the same precision. Now λ²=−3≡π⁶ mod π⁹ and ζ₉+ζ₉²≡−1+π² mod π³. The product is congruent to (1−π²)³ mod π⁹. The cancellation of both the sixth and eighth grades is important. For f₁ the two terms h_{x,y},h_{y,x} have depth at least six, and the h terms from the external labels cancel modulo π³ between x and y. Thus the second plane entries on I₀ match the scalar answer and zero, respectively. This comparison is unchanged by adapted basis changes, since all first entries vanish there, and the common identification of the first rows induces the second by the same deck difference.

On the whole local group over K the plane second entries are characters, as the first middle entry is zero and the plane diagonal is zero. Consequently each plane discrepancy belongs to ⟨q,n⟩=S. We have proved the asserted matching modulo S of the f₂ n lift on the plane. There is no assertion about this lift's second middle entry.

### Pairing argument for a general symmetric trial

The only first rows to consider are f₁ q and f₂ q, because r is supported on f₂. The former already matches its scalar lift on the plane modulo S by wild-isolated.md §3. For the latter use the trial with its required quadratic second middle letter and with the scalar lift of q as the second letter on f₂. Over the split field the second equations are satisfied. One can take the first row and trial defined over Q₃: the scalar lift can be descended by averaging, the quadratic middle primitive is in the additive character convention, and the graded sign is χ on the first middle and trivial on the first plane. A change of scalar lift over K adds only a scalar Kummer character in the second plane, hence a local Kummer by the formula for L.

Subtract a Kummer lift of the same first letter and divide by λ. The middle discrepancy is in S by sign: average the local lift first, so the middle entry at the second letter is additive over Q₃. Any ambiguity from a coboundary over K is proportional to q by the first matrix. The discrepancy on f₁ pairs trivially with S by Proposition scalarkummer:isolated, or by pairing with the pure f₁ lifts there. We check both remaining f₂ pairings.

On the three-torsion the alternating polarization pairing gives a symmetric local cup pairing, perfect up to the fixed nonzero factor in the coordinate convention. Both first and second coordinate systems may be chosen to have vanishing first-first block of the alternating form: adjust a lift of the first graded space by half its residual alternating block under the perfect cross pairing. Alternatively any contribution of an alternating first-first block below is zero because the two first rows are on the same axis. The second-second block is zero and the cross pairing is the residual symmetric metric. These facts follow by adjointness of λ and its square zero on the three-torsion. Dividing a second-only discrepancy by λ therefore pairs with a first row by ordinary cup contraction up to a fixed unit.

Pair the f₂ q trial with itself. Since the only first coordinate is on f₂, the middle second coordinate does not contribute. This is the elliptic self-pairing up to a unit, zero by local duality for the scalar Kummer lift. The Kummer lift subtracted from the trial has self-pairing zero and the discrepancy has self-pairing zero. By symmetry and invertibility of two, the discrepancy pairs to zero against f₂ q. Next pair the trial with the f₂ n Kummer lift constructed above. The same comparison with the elliptic pairing gives zero, since the extra second plane entries pair S with S, also zero. Subtracting the local Kummer lift of f₂ q does not change this conclusion. This proves the pairing against f₂ n as well. Thus the discrepancy annihilates all of L and belongs to the requisite Kummer space. The proof for the f₁ q trial uses the same sign observation for its middle letter. Linear combination proves the claim.

## 8. A compatible schedule (superseded after its initial local data)

Take the cyclic quartic Sylow base k₀ of [descent.md](descent.md), with full H₃ and independent sign, and the case of §§5–7. Assume the local points at the tame places, and use the initial comparison conventions of paper/middlestart.tex. The following is a numerical schedule. It does not construct the enlarged scalar group nor solve the terminal norm problem.

**Original comparisons.** As three splits in the quadratic parameter field and Y²≡−3 mod 9, the completion of the ordering field at three is K=Q₃(ζ), with local involution γ²σ. Thus all four completions of k₀ are Q₃. The order-four label action interchanges the two pair axes and preserves their unordered pair, so both orientations in §§5–7 occur twice.

Keep two copies of the sign algebra at each original finite place. At the four places over three use §7 with scalar-normalized C=1. At all tame places with unramified movement use the ordered comparisons in [tame.md](tame.md) §4 with the same zero scalar character, including the triple cluster case. At places with ramified tame movement the criterion there and local solubility give the comparison of §2 of that note; the adjusted Frobenius on lines is trivial there. In fact it acts by π I plus (π̄−π) times the main-component projector, whose denominators on the graph are at most λ² by the two lattice denominators in the graph and integrality of the projector on the mixed first lattice. Thus it is identity modulo λ. The tame image is cyclic. We can take the comparisons for the two copies identically.

These choices respect the initial scalar reciprocity test of middlestart:sum without a tangent direction prescription. Indeed at a tame ramified site use the noncentral cyclic clause of middlestart:unram. At every other original site the scalar first digit τ vanishes and r has rank at most one locally. Thus the local value of Θ_ab there is zero by the same diagonal identity of that lemma: write a=i x, b=j x for a local additive character x, and use that a change of its second lift is an odd scalar Kummer. The term involving the primitive z_ab vanishes because τ=0, even if the center is nonzero. In particular this argument applies at the original wild sites. The local comparisons through higher letters are obtained from the Kummer marking itself: a λ-division representing the first class may be further divided, with a compatible choice of the first coboundary. Their scalar projections are actual local points in the sense needed for the norm-plane argument. This is the local Kummer alternative of paper/middlelocal.tex. No new assertion about the distribution of norm-plane values is being used.

**Additional places.** Fix an odd positive integer g. Use one of each orientation above three for g copies per place of the negative auxiliary §5. Use the other two places for one copy per place of §6, with arbitrarily large odd residue degree. For the remaining even degrees at each of the four places use sign-split extensions from §6. Their full spaces satisfy (2), so all such fillers have h=z₀=0, Δ=0 and zero adjusted scalar index. These fillers also work at the negative place: first fix their odd base degree d_i, then choose the odd residue degree in §5 divisible by d_i as well as any required odd unramified splitting degree. The absolute degree of a negative copy is then an odd multiple of d_i. The positive copy can likewise be an odd multiple of its fixed filler base degree.

Use [k:k₀]=4+M with M a large odd common multiple of three, the four d_i and the odd filler degrees at the other prescribed finite primes. At each place over three the total odd donor degree is an odd multiple of the corresponding d_i; the remainder therefore consists of integral copies of the degree-2d_i split field. At other finite places take the odd torsion and line-splitting fields up to sign and the uniformizer twists of tamebalance:indices. When sign is nonsplit use one odd such field and the rest in sign-split even copies. When sign is split all copies are neutral. Any further desired tame coupled places can be reserved in even multiples of the filler degree as in scalardonors:schedule. Over each real place leave one real completion, using complex completions otherwise. Approximation with one additional totally ramified prime disjoint from the prescribed data produces a single field of this degree, hence prime to three. All added sites have vanishing initial scalar obstruction by line splitting or the cyclic calculation.

At the two negative places take the odd residue degrees fixed first, and at the other two then make the positive residue degrees so large that the adjusted scalar sum, after the bounded tame and archimedean costs, exceeds g. Each negative copy contributes adjusted index −l/2, each positive copy +l/2. The excess sum is exactly −2g. As in tamebalance:indices use equal decrements by fresh nonsplit line-trivial primes to obtain

    d_E=1+g,        d_B=1−g.

The ray correction can be made at a further split line-trivial prime by the same proof: the two movement characters lie in all the prescribed scalar conditions and are the abelianized line characters. Both indices have the intended parity, and the common scalar parameter is still a single global choice.

**Resulting plane data.** By §7, (2), §5 and scalaraway:all, we have h=0, z₀=2g. Each negative copy contributes a single scalar quotient on its transverse axis. For i=1,…,g prescribe a scalar localization vector γ_i with nonzero trace in the seventh grade at the i-th negative copy of each orientation and zero elsewhere. These vectors belong to the local sum D and give pure middle rows of the A condition, annihilating the B middle projection T. Their images in Z₀ under plane multiplication supply all 2g coordinates independently, whereas the original two movements contribute nothing by the full inclusion of their matrix rows in Π. Therefore

    Z = FD / ((Π∩FD) + F⟨α,β,γ₁,…,γ_g⟩) = 0.

In a proposed graph with precisely that scalar additive group, the permitted matrix changes at the third letter must include all γ_i, and this requires actual scalar points on the final twist. No assertion about their global realization follows from the local support alone.

## 9. A nonzero alternating difference on the **middle** first row

The original K sites supply the following complementary phenomenon. Use exactly the coefficient and labels of §7. Compare the scalar and mixed lifts of an additive pure middle first row e_axis z, z in S. Take the difference of the **middle** second letter and its scalar counterpart. This is a character, since the middle diagonal and scalar digits agree and the first plane is zero. Its class modulo S is well-defined: the two choices of lifts differ by first Kummers at the bottom, whose middle projections are S, and the possible coboundaries from the off-diagonal first matrix have entries proportional to q. Denote this class by D(z). Then

    ⟨D(n),q⟩ ≠ 0,

where ⟨ , ⟩ is the local Hilbert pairing and n spans the unramified line. This makes the difference of the two alternating primary pairings nonzero in the pure middle coordinates. This computation is independent of the plane comparison in §7.

### Proof

Use the two points T=a r on the mixed curve given by the small solutions

    −r(1−a r)(1−r)²=z³,      z=λ, λ²

respectively; as before replacing (T−a)² by the two actual factors preserves solubility. Use the difference with the second as reference. The mixed first row is purely middle since the f₂ difference is given by [(1−a r)(1−r)], of depth ≥4 for the λ-normalization as a≡−1. The middle difference is [1−r] relative to the reference value and generates the last unramified line. For the scalar take u(u−1)=z³ near zero. The entry [u/(u−1)] is [1−u] and agrees with the mixed first row, since r≡u≡−z³ modulo λ⁶.

Use again I₀ and the π-normalization of §7. All individual label characters on I₀ vanish, so the second letter at label i is minus the sum of D_ij restricted to I₀. Upon taking differences of points each reversed pair contributes the negative of the original pair by the two-label reversal identity used in wild-isolated.md §3. Thus the middle second entry, taking labels x,y positively and 0,1 negatively, is

    2 Σ_{k=x,y} (D_{0,k}+D_{1,k})

in difference notation. The corresponding elliptic entry is −2D_{0,1}. Each D_{0,k} agrees with the elliptic D_{0,1}: the arguments have cubes T/k and u, respectively, the ratio being one to λ-depth at least three, and both cube roots of λ-depth one. Hence the arguments can differ only in λ-depth at least two and the V values relatively in λ-depth at least three. Since 4=−2 in F₃, only the terms D_{1,k} remain.

Write ξ³=(1−T)/(1−k) and ξ_* for the reference value. Then ξ_*≡−ζ₉ mod π³. Indeed (1−k)⁻¹ agrees with −ζ modulo λ³. Further

    ξ/ξ_* = 1+λ t+O(λ²),       t³−t≡−1 mod λ,

with t a lift in the maximal unramified extension of Q₃. This follows by comparing the two cubes: (1−T)/(1−T_*)≡1+aλ³ mod λ⁶ and the residual polynomial has derivative −1. Using the determinant of the fractional linear function V gives

    V(ξ)/V(ξ_*) ≡ 1+ λ² t ζ₉/(1+ζ₉)²
                 ≡ 1+ π⁶ t−π⁸t                  mod π⁹.

Indeed ζ₉/(1+ζ₉)²=(2+ζ₉+ζ₉⁻¹)⁻¹ ≡ 1−π² mod π³. On dividing by the cube (1+π²t₀)³ with t₀ an unramified lift of the residue cube root of t, the result has grade-eight coefficient t₀−t≠0 in F₃. Both k give the same coefficient, independent of the choice of residual solution t, so the sum above retains that nonzero grade.

Finally, on I₀ the two classes [λ] and [2] from K have grades four and eight, respectively. For the first divide λ/π³ by (1−π)³, using λ=3−6π+6π²−2π³ to get grade-four coefficient 2. For the second divide −2=1−3 by (1+π²)³. These two classes together with q,n span the cube classes of K. Since q,n vanish on I₀, the calculation shows that D(n) modulo S is a nonzero multiple of [2]. It pairs nontrivially with q by the grade-one, grade-two Steinberg calculation over K, the analogue of §3 with last grade three. This proves the assertion.

For clarity, the alternating interpretation uses the same residual scaling on the middle and scalar Kummer coordinates after dividing by the corresponding nonzero symmetric metric coefficient. In the comparison of two pure middle first rows the second plane entry never contributes to the obstruction pairing. The diagonal first digits are the same, and hence any difference of the two local corrections to a common second middle letter pairs exactly by D. Alternation of this difference also follows by pairing actual two-letter Kummer lifts of the two rows as at the end of §7. Terms due to choosing lifts of the first graded spaces are first classes in S and pair to zero.
