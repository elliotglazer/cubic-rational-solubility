# C20. Bypassing equal indices with two actual additive orders

This gives a separate conditional comparison for some cyclic quartics in [positive-index.md](positive-index.md). In addition to the manuscript's finite three-primary Tate–Shafarevich groups of the elliptic and threefold factors and their companions, the proof uses **ordinary Schinzel** for the irreducible polynomial of [C23/additive.md](../C23/additive.md), and the simultaneous ordering and one-prime comparison there and in [C18/one-prime.md](../C18/one-prime.md) §1. This extra prime input is not part of the earlier comparison in [assembly.md](assembly.md). We give all the local and graph hypotheses used here.

## 1. Scope

Suppose the cyclic quartic realization of [descent.md](descent.md), with its independent additive movements over the Sylow base k₀, and the isolated pair of [positive-index.md](positive-index.md). Impose

* h≥2, hence the close gap has λ-depth 6h≥12;
* exactly two places of k₀ with noncentral tame movement, both split for the sign, with perpendicular diagonal directions in the two named plane axes;
* the tame local condition of [tame.md](tame.md).

In the last two assumptions a sufficient example is a single rational prime p≡−1 modulo three splitting in the quadratic label field and the real quartic ordering field and giving the two opposite nonzero collision depths. Its two places in k₀ have residue degree two. The Eisenstein scalar Frobenius over this residue extension is real, so the obstruction at p vanishes. We give explicit families below.

Under the inputs above we obtain a rational point. The index difference on **both** factors is zero. The scalar first groups have dimensions 2,2 with the two additive directions supplied by simultaneous ordered points. The mixed first groups also have dimensions 2,2, one consisting only of torsion and the other spanned by torsion and the mark. Thus finiteness suffices with no secondary or fourth Frobenius prescriptions. The nonzero odd-row tests at length three are paid directly by the two genuine additive points.

## 2. Three local choices at each place over three

Write H=Q₃(λ,i), i²=−1, with v(λ)=1. Let D₀ be fixed by simultaneous negation of λ,i, so H/D₀ is the nonsplit unramified sign extension and D₀ has degree two over Q₃. Let σ negate λ alone and κ negate i alone. They both occur on the ordered global data by the cyclic quartic action; κ realizes γ². In particular x,y lie in the unramified quadratic Q₃(i). Use the orientation where the close pair is x,y, on axis f₁. Then r is supported on f₂ with entry proportional to q=[x/(x−1)], a unit class of depth two with nonzero trace-zero leading coefficient, by wild-isolated.md. The other place interchanges the axes. Write U_j for the image of principal units of depth j and n for the unramified line U₃. Write S_C for the first scalar image over H. As before C is the common coefficient in the cubic equations, with C=(2t)⁻¹ in cube classes for the elliptic parameter t.

We need these three local choices:

| completion | C | adjusted elliptic index | p | z₀ | h_defect |
|---|---|---:|---:|---:|---:|
| H (split sign) | λ | 0 | 2 | 0 | 0 |
| D₀ | 1 | +1 | 0 | 1 | 0 |
| D₀ | 4 | 0 | 0 | 0 | 0 |

The symbols p,z₀,h_defect denote the contributions in middlegraph. The adjusted index is d_D(E)−[D:Q₃]/2. We check both the first conditions and the actual local markings.

### 2.1. Calculation on H for C=λ

The σ-invariant cube classes are spanned by [λ] and the two unit directions from Q₃(i) in depth two. Indeed the valuation contributes one invariant, the grades one and three have sign −, and grade two has sign +. These three classes are exactly S_λ. The coefficient class is torsion. At u near zero solve u(u−1)=λ² w³ for units w in the unramified subfield; the leading depth-two coefficients of [1−u] run through all residues. These together have the full split dimension three.

Use the decomposition of positive-index.md. On the two coordinates e,f₂ the mixed first image is spanned as follows. Write a=(x+y)/2 and A=[a], so [a−1]=−A and q=−A. In calculations modulo cubes for the main component we may use T(T−1)(T−a)² in place of the four factors as in positive-index.md. Points approaching 0 and 1 give, by linear combination, the two rows

    ([C],A),       (A,−[C]).

For example, evaluating e gives [C]+[T−a], and at 0 the f₂ expression is −[C]+A while at 1 it is [C]+A. For points near zero solve T(T−1)(T−a)²=λ²w³ with w in the unramified field. Their difference from the limiting first row has entries [1−T/a] and [1−T/a]+[1−T]. Thus the two depth-two entries range through

    (d,(1+ā)d),             d∈F₉,

with ā the residue of a. Both entries here are unramified-field units in the sense that the representatives lie in Q₃(i), not necessarily unramified *characters*. These rows with the preceding two give four independent rows in S_λ², by their valuation components and first depth-two coordinates.

Finally use T=1/u with u=Cw³(1−u)(1−a u)² for units w, solving with u small. Modulo the first unit grade the evaluations are read from (1−a u)²/(1−u) and 1/(1−u). The leading coefficients run through

    ((1−2ā)d,d),             d∈F₉.

They give two further independent rows and exhaust the dimension six. The projection to either of e,f₂ has dimension five. Their pure subspaces therefore have dimension one, each inside S_λ and with nonzero valuation on a generator. For instance setting the first coordinate of the four low rows to zero eliminates the [C] coefficient there, and cancelling A in it leaves a nonzero [C] coefficient on f₂. In particular f₂ q is **not** pure. The middle projection with scalar plane in F S_λ is the whole S_λ.

In the notation of middlegraph this is a coupled place of contribution p=2, with plane deviation modulo FD restricted to the axis of r. We have G_mid=K₀ locally, E₀ of codimension two in K₀ and Ξ⊂FD⊂Π. For any matrix R the middle cost of Rr modulo E₀ is the corresponding diagonal coefficient times a fixed nonzero vector in K₀/E₀. The torsion row has cost τ there. The notation K₀ denotes the annihilator of the scalar additive condition, and is distinct from the field k₀.

### 2.2. Calculation on H for C=1 and C=4, and descent

For C=1 the scalar first condition is ⟨[ζ],q,n⟩ by wild-isolated.md. For C=4 it is U₂. Here are explicit checks which also establish the mixed image. Choose i with a≡5−i mod 9. For a unit in the unramified subfield write

    B(z)=(z⁸−1)/3  mod 3.

This is additive on units under multiplication and gives their exact cube-class coordinates in F₉: B=0 means a cube, by lifting the residue unit and cubing principal units of 3-adic depth one. The entries below give evaluations in these coordinates. A listed T with B(C G(T))=0 lifts to an actual point with the same residues, using G=T(T−1)(T−a)², since replacing its last factor by the two distinct factors is a cube change. The first row on the elliptic uses G=T(T−1) and [T].

| equation | C | T | B(e) | B(f₂) |
|---|---:|---|---|---|
| scalar | 4 | 3+i | i | |
| mixed | 1 | 6+4i | 2i | 1+2i |
| mixed | 1 | 5+6i | 1 | i |
| mixed | 4 | 3+i | 2 | 2+2i |
| mixed | 4 | 7+i | 2 | 1+2i |
| mixed | 4 | 5 | 2 | 0 |
| mixed | 4 | 5+7i | 2 | i |

These values use only reduction modulo 9; in particular B(a)=2i and B(4)=2. Along with [C] on the scalar and the two torsion rows ([C],A),(A,−[C]) on the mixed pair, they give the full two and four dimensions in grade two as claimed. All evaluations are units modulo cubes over every extension by the valuation argument of wild-isolated.md §4, so n belongs independently to every axis by local duality. We obtain on H

    L = f₁ S_C ⊕ (e⊕f₂) U₂         for C=1,4.

On D₀ take invariants for the middle, anti-invariants on the plane and on the additive scalar. The anti-invariants in U₂ are q,n and the invariant part is [2]. The three directions of S₁ are all anti-invariant. Thus for C=4 the plane is exactly two scalar copies and the middle is exactly K₀. For C=1 the full additive local space is scalar, with K₀=0. The mixed middle is one-dimensional and the transverse f₂ projection omits the direction [ζ]. In particular the missing plane functional and the extra middle functional on the corresponding additive space are the **same** up to a unit: both have kernel ⟨q,n⟩. This proves the remaining defect and index assertions in the table. In every case Δ=0 by positive-index.md.

### 2.3. Actual local markings, including the nonunit twist

The coefficient 1 is covered in wild-isolated.md. We give a uniform argument over H for C=λ and C=4 when h≥2. The class of λ is rational, since 9=λ⁴. Both coefficient choices give stable local Kummer images for σ and κ by descent.md. The line action over H factors through q: over the radical of q all differences are cubes, and in central.md (1) the numerator-root differences from one are of depth ≥6h−2, making each ratio a cube already. This last assertion uses h≥2.

Represent q by differences of scalar points in the integral disk, avoiding 0,1. For C=λ the small solutions of §2.1, subtracting sufficiently close references, suffice. For C=4 use the scalar calculation in §2.2 and the coefficient row itself if needed. The latter can be obtained on approaching 0 and 1. In each case all scalar factor classes on these points lie in the span of q and [C]. For C=4 this follows also from the unramified-field representatives and the small reference chosen with u(u−1) a cube divided by C, with u arbitrarily small. On the mixed curve take T=y+(x−y)u. The two external factors are constant modulo cubes and their product is a cube, so the prescribed scalar evaluations produce actual mixed points. Their first difference is supported on f₁ and realizes the required top multiple of q.

On the subgroup ker q ∩ ker [C] all the individual label characters and edge characters at these points vanish. The two-letter computation of wild-isolated.md §3 works on this full subgroup. In detail, for an external index first and an internal one second, the argument of V has cube one to depth ≥6h, so its root is one to depth ≥6h−2 and the ratio of V to V(1) is one to depth ≥6h−3>3. Thus it is a cube already over this subgroup. Reversal gives zero differences by the same two-label identity, and for two external indices the relative change of the argument has depth ≥6h−2 with unit denominators. Internal indices give exactly the paired scalar second evaluation. Therefore on this subgroup the middle second entry vanishes and both plane entries agree with the matched scalar lift. The discrepancies are characters on the entire group since the first middle is zero, the top is perpendicular to r and the scalar digits match.

All second-plane differences consequently lie in the span of q,[C], contained in S_C. Adjust by λ times scalar points and use the isogeny f of wild-movement.md §2. This gives a first fivefold Kummer with the required top and with zero middle on the displayed subgroup. The latter follows because the full first digits of both projected lattices vanish there. Subtract from the mark. Modulo the bottom the residual middle character is in the span of q,[C], with the usual possible ambiguity by q. Averaging with respect to σ eliminates it, since the graded middle is positive whereas these two cube classes are σ-invariant, giving negative characters in additive notation. Any remaining bottom character can again be averaged. The bottom has sign − under both σ and κ by descent.md (1). For C=λ use just σ, so the remaining cube classes are σ-invariant and all in S_λ by §2.1. For C=4 use both involutions: the classes must be σ-invariant and κ-anti-invariant, precisely the direction q, again contained in S₄. These bottom classes are supplied by the two scalar embeddings. Averaging and lifting here take place in cohomology, with equivariant preimages obtained by the order-prime-to-three projectors.

This proves the first marking Kummer on H on the selected twists. Where the comparison is on D₀, the sign-invariant coefficient descends and the Kummer assertion descends by restriction and corestriction of the obstruction class. Equivalently average the actual lifts over the sign extension. A further division tower gives the actual local comparisons of middlelocal:prescribed. The cubic twist identification is the same on the scalar and mixed factors throughout.

## 3. The field, the local scalar and the initial sum

We actually allow any number of ramified tame places provided both diagonal directions occur. At a fixed large finite set of original places away from three use one original copy as follows.

* At a place with noncentral tame inertia, take the ramified scalar choice of tame.md §2. The arithmetic Frobenius there can be taken trivial on the lines. The local criterion gives an actual comparison already at that place. The first-digit computation of middledirections:coupled gives a plane containing FD, with projection modulo FD a single direction parallel to the local column r. Here D is the additive scalar line. We have G_mid=K₀, E₀=0 and Ξ⊂FD. The middle cost of Sr is a nonzero fixed vector times uᵗSu, where u is the local diagonal direction of r. Each contributes one to p.
* At all other places take C=1, so τ=0 locally in cohomology. The actual comparison is unramified as in tame.md §4, with descent to the sign base by restriction and corestriction at nonsplit places. At good reduction the condition is the unramified direct sum. At the nonsplit places the normalized mixed representation is unramified by positive-index.md §4. This also covers unramified noncentral movement, since the only possible nontrivial unipotent inertia of the ordered reduction occurs for a triple cluster, where r=0.
* At a split triple cluster with nonzero unipotent inertia the first condition may give one additional direction in p. Indeed let w generate the saturated image of inertia minus one on the mixed lattice. Its reduction is isotropic, so its middle and plane parts are both nonzero. The inertia invariants reduce to wᵖᵉʳᵖ and give unramified Kummers on that plane by inverting Frobenius minus one on the rational invariant space. Every ramified Kummer value lies on the line of w, by the local torsion argument of middledirections:coupled. If the full space is unramified there is no change. Otherwise its part with plane in FD is exactly the two-dimensional unramified part already given. Consequently Π contains FD, G_mid=K₀, E₀=0, Ξ⊂FD, and the image modulo FD is one-dimensional in the direction of the plane part of w. This uses that wᵖᵉʳᵖ projects bijectively to the plane and nontrivially to the middle. No cost on Sr arises here since r=0.

Keep one place of each of the two ramified diagonal types as the main diagonal copies. Let l count all extra contributions to p in this list, including repeated diagonal copies. For each extra direction u choose a coordinate j with u_j≠0.

Take a common extension degree n=4+6m over k₀ with m sufficiently large. At each of the two places over three take the split H of §2.1 and the nonsplit D₀ with C=1 of §2.2, using opposite orientations at the two places. For each of the l extra directions add a nonsplit D₀ with C=1 whose missing plane axis is the chosen j. Fill the remaining degree over each place by D₀ with C=4. There is at least one C=4 filler available by increasing m. At each of the old places away from three the remaining degree n−1 is a multiple of three. At split places with ramified movement use copies of the ramified cubic killing inertia as in tame.md §2. It splits all lines since the adjusted Frobenius is trivial on them. At all other split places take the unramified cubic, splitting the unramified lines. On these split fillers use a ramified scalar. The first mixed condition is a direct sum of the scalar lines by division of the first-kernel points, since the normalized first-digit action vanishes there. The local comparison is zero using the split lines. At nonsplit places take copies of the unramified cubic with C=1. The same unramified calculation as above applies. These choices give a number field k of degree n over k₀ by approximation on the coefficients of a monic polynomial. Imposing total ramification at a further prime unramified in the fixed data ensures disjointness. In particular the Heisenberg line action, independent sign and the prime-to-three degree over Q are preserved.

The Sylow field k₀ is totally imaginary in this construction. The cyclic quartic is totally real, and the subgroup fixing k₀ in the ordering field is generated by γ² times complex conjugation, so complex conjugation restricts nontrivially. By tamebalance:indices the initial scalar dimension surplus before any other adjustments would be

    1+(2+l).

Indeed the sum of the half-degrees at three cancels the archimedean terms, the 2+l copies of D₀ with C=1 each add one, and all other prescribed local contributions are zero. Use 3+l fresh good negative places splitting all lines with uniformizer scalar to lower this to zero, reserving one of them as the removable place r₋ of C18/one-prime.md §1. At each such place the comparison is zero and the mixed condition a direct sum. Include any further good places needed for the class-group condition of grassmann:formula. Use the extra split prime in middlestart after (middlestart:sum) to realize a global scalar. The only constraint on this last choice is orthogonality against R, which holds by the local scalar Kummer memberships. These good and line-split additions give direct sums. By positive-index.md the two dimension differences are now

    d_E=d_B=0.

The old invariant sum (middlestart:sum) is zero term by term. At each noncentral cyclic site, including the places over three, use middlestart:unram for the actual comparison. At three the cyclicity follows from §2.3 and the line character q. At a split toric place with r=0 the possibly central value pairs with τ=0. Elsewhere use unramifiedness or triviality on the lines. This calculation does not require a varying tangent family.

## 4. An explicit first-space graph

Let U be the direct sum of the old local additive groups, of dimension N, with scalar conditions D of total dimension d. Write K₀=D^⊥ and W=U/D. Identify the middle odd conditions with subspaces of U* by the Tate pairing, and use an orthonormal plane basis up to common scalar. Denote the mixed local B conditions collectively by L, with plane projection Π and pure plane Ξ. Write E₀ for the pure middle, G for the middle projection of L with plane in FD. Sections 2–3 give

    Ξ⊂FD,     FR⊂Π,     p=6+l,      z=z₀=2+l,      h_defect=0.

Here p is the dimension of the image of Π in FW. The z missing plane functionals come precisely from the 2+l nonsplit copies with C=1. In D take Z the span of the additive [ζ] coordinates at these copies. Write Z* for the corresponding dual space in U*, with the local copies normalized to pair to one, vanishing on the other local directions. In particular Z* kills R, since q is present on every such copy. Choose a local splitting W→U. Then G=K₀⊕Z*. We may split W=W_c⊕W₀ so that

    E₀=W₀*⊕Z*,      G/E₀=W_c*,     dim W_c=6+l.

Indeed W_c is the annihilator of E₀∩K₀ in W. At the two wild split sites it has the two unit-grade directions modulo S_λ on which the projected plane differs from FD. To verify this identification without choosing representatives, the first condition is self-dual at a split place. Every projected plane departure is paired with a middle departure, and for the wild component the interchange (1) of positive-index.md identifies the plane and middle projections on the coupled pair. Thus the projection modulo S_λ is the annihilator of the pure middle. At the one-dimensional tame sites the assertion follows directly from §3. We have

    W_c = W₁ ⊕ W₂ ⊕ W₊ ⊕ W₋ ⊕ ⨁ W_i',
    dim      2     2     1     1        l   (total extra).

The directions in F of the plane deviations on these summands are respectively e₁,e₂,(1,1),(1,−1) and the selected extra directions u_i. No other plane deviations occur.

For each two-by-two matrix S let c(S)∈W_c* be the middle cost of the plane Sr. Normalize by the torsion row, whose plane is proportional to r and whose middle is τ up to a unit. At a coupled site of direction u the cost equals its torsion value times (uᵗ S u)/(uᵗu), using §2.1 and middledirections:coupled. On the extra toric directions it is zero. The denominator is nonzero by anisotropy. Use bases on the four main summands such that the restriction of τ to W_c is

    t=(1,0; 1,0; 1; 1; t_extra).

Here t_extra has entries one on extra diagonal copies and zero at toric ones. With an overall normalization of the plane matrix, the cost image C₀ has dimension three and its kernel on matrices is the skew line J. The main coordinates of C₀ are exactly

    (a,0; b,0; c; d),        a+b=c+d,

and its extra coordinates are determined by these. Indeed c,d are the two diagonal-direction values of a quadratic form divided by two. In particular t belongs to C₀.

In W_c* take the rows

    s  =(0,1; 0,1; 0; 0; 0),
    a₁ =(1,0; 0,0; 0; 0; 0),
    a₂ =(0,1; 1,0; 0; 0; 0),

and a further coordinate row a_i' for each extra direction. The span L_c of t,s,a₁,a₂ and the extra rows has dimension 4+l and meets C₀ exactly in the line of t. In fact vanishing of both second entries kills the coefficients of s,a₂ and the equation a+b=c+d kills the coefficient of a₁. The extra coordinates in C₀ leave no additional freedom.

Let y∈K₀ be the functional s extended by zero on W₀. Use the rows a₁,a₂,a_i' as the components of a map A:W_c→Z. Assign a₁,a₂ to the sites with missing axes e₁,e₂ respectively and each additional row to its assigned missing axis in §3. Define

    H=R + { w+A(w_c) : w∈W,  τ(w)=y(w)=0 }    ⊂ U

using the fixed splitting. Then

    dim H=N−d,      H∩D=R,       H^⊥∩K₀=⟨τ,y⟩.
    H^⊥∩G → W_c* is injective, with image L_c.

For the last equality, an element of G is a pair (k,z*) in K₀⊕Z*. Its vanishing on H means k+z*A belongs to the span of τ,y. Projection to W_c* therefore gives exactly L_c, with no kernel by independence of the displayed rows. In particular H^⊥∩E₀=0. Realize H by grassmann:formula retaining R and no old odd classes beyond the automatic τ. The dimension agrees with the initial relaxed dimension by d_E=0. The evaluation hypothesis follows from the positive line kernel as in middlestart, since the two additive line characters comprise R and the odd character space has no further relation. Each new auxiliary site is a split direct sum. On imposing its local conditions the remaining relaxed images on the old coordinates are exactly H and H^⊥, with injective restriction.

We compute the mixed B first group. A plane in FH∩Π projects modulo FD into the sum of the indicated directional spaces u_i W_i. Both components of this projection must annihilate τ,y. At each missing axis the selected coordinate of A applied to the corresponding component must vanish, since R is killed by the missing functional. The extra rows thus kill their own projected components since the chosen axis reads u_i nontrivially. The two readings of s kill the second entries on W₁,W₂. Next a₁ on axis e₁ and a₂ on axis e₂ kill the remaining first entries there. The two readings of t kill the remaining diagonal components since their directions are independent. Hence the plane belongs to FR, i.e. it is Sr. The cost c(S) must lie in L_c, and this leaves only the span of the scalar matrix and J. These are realized by torsion and the mark, and no pure middle is available. Thus, with A,B denoting the two grades in the manuscript,

    A_E=R,       B_E=⟨τ,y⟩,
    B_P=⟨torsion,mark⟩,       A_P=⟨the two torsion rows⟩.

For the last equality use d_B=0 and the two independent torsion rows, whose middle components span R. Both independence statements use the actual line group.

## 5. One terminal twist and the remaining middle tests

For the old set including the graph switches, choose p as in C18/one-prime.md §1, killing the full old additive group and the lines but detecting τ. These prescriptions are compatible since τ is odd and its nonzero restriction to the positive subgroup is independent of the additive characters. The only possible remaining line component is central, adjustable by a commutator dual to α,β. At p use the ramified scalar ratio there and a zero comparison, and at r₋ restore the good scalar and use a zero comparison. At all other recorded places use the actual comparisons of §§2–3, with the zero comparisons at the earlier split graph switches. A finite enlargement to include fixed coordinate data and full rational fibres is harmless since the new recorded good places retain their unramified conditions.

Now apply [C23/additive.md](../C23/additive.md) §§1–4 with both additive coordinates of r in the named basis. This orders the two actual scalar first divisions on a **single** scalar, using ordinary Schinzel for the one irreducible polynomial there. Outside the controls there is just one new negative place q₋. The transfer of C18/one-prime.md §1 sends α,β to themselves with zero restriction at q₋ by their vanishing at r₋. The old sum of §3 is unchanged. At added good places use unramified representatives and at the extra adjustable good negative site with split lines the terms vanish. Therefore the reciprocity calculation of C23/additive.md §4 with the actual ordered α point shows that the center also vanishes at q₋. All three changed sites now have the direct local conditions required for the scalar and mixed transfers, the two middle and scalar switches using the same τ because opposition is zero.

To detail the effect on the graph, the sites p,q₋,r₋ replace the single old local condition at r₋; at the latter the old additive condition was zero and the odd one was full. Eliminate all these conditions before recording the remaining coordinates. The additive classes are literally unchanged, with zero restrictions at these sites, and the odd rows correspond bijectively with unchanged restrictions at all other sites by C18/one-prime.md (1). The preceding graph switch sites are also direct sums. Thus §4 gives the first spaces at the terminal twist, replacing the odd rows by their continuations. At p,q₋,r₋ the mark and torsion identify with the corresponding rows since r=0 and the lines split locally. At r₋ the local group after the switch is unramified. The changes do not constrain a threefold primary pairing.

Under the stated finiteness assumptions all first classes on both signs and both factors are genuine. For the scalar this follows from the two actual ordered points and torsion. For the mixed factor one first group consists entirely of torsion and the other is torsion plus at most one additional row. In either argument the first kernel on one finite obstruction group is zero, and on the companion group it has dimension at most one. The latter kernel is the whole three-torsion by composition. Its dimension is even by the perfect alternating pairing, hence zero. The zero first kernels then imply both three-primary groups vanish. In particular every finite Selmer lift on these factors is genuine.

Use the global scalar orders to choose the two scalar Kummer cochains through the third letter, denoted (r,Y,Z₃). The proof of middleaxis:ordered on each of the two coordinates shows that the second letters agree with the local actual comparisons and the next letters differ, on restriction to a sign field, by individual multiples of τ. All scalar changes of frame here are common to the scalar pair and threefold. At a split place arbitrary such plane shifts have compatible middle shifts by division of the plane kernel points on the threefold. At a nonsplit place the shifts vanish after sign projection, since in constant coordinates τ is anti-invariant and the last plane is additive. The cohomological assertion descends by averaging, including the choice of local lower representatives, or equivalently by correcting the local lifts by coboundaries before taking invariants. The same argument applies at the controlled p,r₋. At q₋ the prescribed first classes are zero. Their second letters restrict to scalar torsion lines, since the local scalar is ramified, and the additive last Kummer over zero is zero. The threefold division of the corresponding plane kernel points gives the same prescribed translation through the next digit by triviality on the lines, exactly as in C18/one-prime.md §3. Equivalently use that the plane action agrees through two digits with the scalar on this line-split group. Thus the target of middlelocal:prescribed

    (λδ_J+λ²m,  Jr+λJY+λ²(JZ₃+U_mark))

is locally Kummer for some middle letter at each site, including those where FD is missing. Here U_mark is the negative bottom contribution of the fixed marking, and Z₃ denotes the scalar third letters, distinct from the subspace Z used in §4. Matching the **two** orders is used in this assertion. The plane equation follows from the graph identity in scalarassembly.tex, and the middle equation admits a global solution by degree-two injection and the local solutions.

After fixing the plane, Poitou–Tate for the middle changes gives exactly the remaining tests μ in H∩E₀^⊥. In eliminating the direct sum sites as above, these have the additive scalar local conditions there, so the same transfer applies. Their description on the old graph is particularly simple. Write an element of H as r₀+w+A(w_c) with r₀∈R. Vanishing on E₀ is exactly w₀=0 and A(w_c)=0. Consequently

    (H∩E₀^⊥)/R ≅ L_c^⊥ ⊂ W_c,       dim L_c^⊥=2,
    H∩G^⊥=R.

The tests in R vanish by the torsion argument of middlelocal.tex following middlelocal:criterion. Indeed the dual mixed torsion row has middle μ, its plane pairs trivially with any scalar Kummer change, and the obstruction against a genuine torsion row vanishes. This uses no dimension assumption on the opposite scalar group.

Change the last plane by Sr for any matrix S. This is a genuine scalar change at the last letter because J is invertible and both scalar classes are genuine. At each place Sr belongs to Π, so a compatible local middle change exists, unique modulo E₀. Its value in G/E₀ is the cost c(S) of §4. At the eliminated direct sites r=0. Therefore the changes on the displayed quotient of tests are, up to a fixed unit, the pairings of C₀ with L_c^⊥. They are surjective since C₀ has dimension three and meets L_c in dimension one. This pays both remaining tests, and Poitou–Tate now gives the desired global middle correction. No separate Frobenius prescription at q₋ has entered.

All resulting Selmer classes are genuine by the zero obstruction groups above. The final lattice argument of scalarassembly.tex, subsection “Returning to the original Jacobian”, applies directly. Lift coboundaries to match actual representatives, take the inverse of the common projection map on the two genuine Tate cocycles, and use integrality and the torsion-free quotient of the Tate Kummer sequence to get the first Kummer of the mark. This gives a point over k by fano:residual and fano:point. The degree [k:Q]=4(4+6m) is prime to three, so the same degree descent gives a rational point over Q.

## 6. Examples

Take D=229 and the coefficient parametrization of [patterns.md](patterns.md). Write r₀=√229 here and start with the coefficient point 3P₂₂₉. This gives

    w=591408/3036637,     z/r₀=−349357585/2022400242.

At three the valuation of w is three, giving h=2. At 17 use r₀≡5, obtaining w=z=1 and v₁₇(b)>0. Take s arbitrarily close to −1+17 there. At 61 use r₀≡30 and j≡0 in the formula for s in patterns.md. Then c≡44, s≡8 and choosing Y≡24 gives x≡55,y≡31,d≡27. The two labels in [ordering.txt](ordering.txt) are interchanged, with coefficient ratio a cube, so the absolute simplicity certificate in descent.md applies unchanged. Also x/y is a noncube and the quartic action gives independence. At three take the embedding r₀≡1 and s/c≡1 modulo three. At all other primes dividing the numerator or denominator of b, choose the embedding with positive b-valuation and take s≡1. Keep s sufficiently large at the real embedding to ensure the totally real cyclic quartic. These are simultaneous open conditions on the rational parameter j, as in patterns.md.

At 17 the valuations of x,1−y are 1 and 3v₁₇(b)−1 in some order, and the label discriminant is a square over Q₁₇. Thus the real cyclic quartic splits there, and the sign extension at the ordering level is the unramified quadratic. Its Frobenius on the scalar equals −17: the trace over F₁₇ is zero by bijectivity of the cube map, and one squares that Frobenius. The local criterion of tame.md §2 is therefore satisfied. In k₀ there are two places over 17 of degree two, each with split sign, and the directions are perpendicular under γ. No other noncentral tame inertia occurs by patterns.md §3.

One may vary the coefficient point in a sufficiently small neighborhood of 3P₂₂₉ at 3,17,61 among integer multiples of P₂₂₉. There are infinitely many by the infinite order in patterns.md and compactness of the product of these local elliptic groups. This keeps all named local properties, after rechoosing j at the varying finite set of other divisors of b. The density argument of density.md then gives Zariski density in the ordered parameter space. The rational-point conclusion here remains conditional on the extra prime input of §5 as well as finiteness.
