# C28. A fourfold with an isotropic elliptic line

Use the full scalar H₃ setup over Q of [result.md §1](result.md), with elementary λ-lengths (2,2b), b≥2. Keep both true scalar elliptic factors of the definite pair. **Include the long scalar inside a partially separated fourfold.** This returns the precision required to recover the marked graph to three coefficients, independently of b. The fourfold is self-dual at three. For negative short norm it even admits an auxiliary six-label Jacobian over k=Q(ζ), with a true elliptic axis reducing to a triple. This is a reduction of the matching problem, not a proof that the global matching exists.

## 1. The lattices

Use the sign-twisted Tate convention of paper/scalarassembly.tex, writing K=Oe⊕Oλf⊕Oλᵇg with orthogonal e,f,g of norms u_e,u_f,u_g in Z₃*, u_e≡−1, O=Z₃[ζ]. The negative involution has signs +,−,(−1)ᵇ respectively. Write K'=Oe⊕Of⊕Og. On the positive subgroup, after removing the common scalar, the mixed action satisfies

    (R−1)ᵢⱼ ∈ λ^(dᵢ+dⱼ)O,      d=(0,1,b),       R≡1 modulo λ.

The integral fivefold lattice is, for arbitrary m,p_f,p_g,d_f,d_g in O,

    (m e+λ⁻¹p_f f+λ^(−b)p_g g,
       (λ⁻¹p_f+λd_f) F + (λ^(−b)p_g+λᵇd_g) G).                (1)

Here F,G are orthogonal normalized scalar axes in the rational definite Tate space, of exact norms −u_f,−u_g, with signs −,(−1)ᵇ. To verify the simultaneous choice, lift the glued image of λ^(−b)g in the definite dual, averaging to make it fixed by the involution. Its norm is −3^(−b)u_g up to a Z₃ correction. Multiply by a unit 1 modulo 3ᵇ to remove the correction, using an ordinary square root. Lift λ⁻¹f similarly, orthogonalize against the first lift by a coefficient in 3ᵇZ₃ since their inner product is integral and rational, and normalize by a unit 1 modulo three. Neither correction changes the gluing. These two vectors generate the definite dual, by equality of the discriminants. They are λ^(−b)G and λ⁻¹F.

Set

    U=λ^(1−b)(g+G),        V=λ^(b−1)G,
    M=Oe ⊕ Of ⊕ OU ⊕ OV.

The UV block has zero first diagonal, unit off-diagonal (−1)ᵇu_g and second diagonal −3^(b−1)u_g. The signs on e,f,U,V are +,−,−,−. The normalized positive action in that order is

    R_ee              R_ef              λ^(1−b)R_eg             0
    R_fe              R_ff              λ^(1−b)R_fg             0
    λ^(b−1)R_ge       λ^(b−1)R_gf       R_gg                    0
    −λ^(1−b)R_ge      −λ^(1−b)R_gf      λ^(2−2b)(1−R_gg)         1 .

Thus M is stable and self-dual at three with trivial positive residual action. The positive first digit has scalar plane block on f,U,V, and the top movement on the plane has entries α,β,0 up to signs and nonzero factors, with α short and β long. We will permit replacing β by a nonzero multiple plus a multiple of α.

There is a genuine elliptic inclusion on V and an elliptic projection

    ι(x)=V x,         π(m,y,z,w)=z+λ^(2b−2)w.                   (2)

In particular πι is zero modulo λ². Up to a unit π is the adjoint of ι. All three plane coordinates are in the same sign as V, and the two maps in (2) are integral on these Tate lattices.

For the geometric meaning one may take an actual common scalar elliptic curve over Q with the required sign, as in paper/scalarassembly.tex. The scalar representation on the definite factor is a sum of two copies with this semilinear descent, since a basis fixed after the common sign can be obtained by averaging. A chosen Z₃ basis change on the multiplicities can be realized in the completed homomorphism groups. Equivalently use an abstract scalar copy in place of G with polarization multiplier congruent to −u_g modulo three and identify its Tate axis by rescaling by a Z₃* square root. The lattice M changes only the three-primary realization on the product of the principalized-at-three P with this scalar. It is obtained by an isogeny, clearing powers of three on the lattices as in scalarassembly.tex. In particular the elliptic subvariety has induced multiplier 3^(b−1) times the original elliptic multiplier. Nothing here requires the rational Tate axes F,G individually to be rational vectors of a global Hom basis. Maps normalized using Z₃-linear combinations of actual homomorphisms act on completed Kummer groups. Stability over Q uses the displayed signs.

## 2. Returning to the fivefold

Scale the two projections to M and the scalar F by λ, shifting the corresponding signs as in scalarassembly.tex. In the coordinates (1) the resulting map is

    ψ(m,p_f,p_g,d_f,d_g)
       = ((λm,p_f,p_g,λ²d_g), p_f+λ²d_f).                       (3)

Its image is characterized by divisibility of the middle coordinate by λ, of the V coordinate by λ², and of the difference between the scalar and f by λ². In particular 3ψ⁻¹ is integral. On the first two matched coefficients the U projection agrees with π automatically. The quotient signs and Galois actions in (3) include the single common cubic twist when one is made.

Consequently it is enough to produce genuine completed Kummer cocycles on M and the scalar whose reductions have

    M          (λδ_J+λ²*, p_f−λ²η_f, p_g+λ*, λ²η_g),
    scalar     p_f,                                             (4)

through λ³. Here p_f denotes a scalar continuation of the f projection of the mark, p_g its residual g projection, δ_J the marked middle entry, and η_f,η_g the two original bottom entries with the raw normalization of (1). As in scalarassembly.tex the top pair is proportional to (β,−α) after dual normalization. Formula (3) proves (4) by taking the inverse on cocycles. The resulting multiple by three is Kummer via the integral map, after which the torsion-free Tate quotient of cohomology gives the original Kummer class. No higher matching on g occurs. This argument is on the genuine Tate cocycles, not just finite Selmer representatives.

## 3. The six labels for negative short norm

Assume u_f≡−1. Then −u_g≡D₀ modulo three by the discriminant formula in result.md §19. Choose the initial extra elliptic multiplier D₀. Over k the cyclic discriminants can be glued away from three as in [auxiliary.md](auxiliary.md); for D₀=1 nothing is required there. Use M at three. The resulting principally polarized fourfold contains E with induced multiplier 3^(b−1)D₀>1. This follows directly from the intersection with the true rational elliptic line at three, which is OV, together with primitivity away from three. The same deck-simplicity argument as [C13, sextic.md §1](../C13/sextic.md) gives geometric indecomposability. The six-label recognition and the ordered positive labels apply: the positive action is trivial projectively on M modulo λ. All prime-to-three modifications preserve local completed Kummers over k and over extensions, with sign on the given lattice over Q even if the auxiliary principalization exists only over k.

Use six ordered labels x,y,0,u,v,∞ in the equation

    w³=T(T−x)(T−y)(T−u)(T−v).

This is after the auxiliary common twist to Fermat scalar and a coordinate scaling. The scaling changes the coefficient by a fifth power, so can make it a cube. As in C13, the first-kernel metric on the sum-zero space of F₃⁶ modulo constants is minus dot product. Up to choices of residual generators take

    V=(1,1,1,0,0,0),       U=(0,0,1,1,1,0),
    e=(1,−1,0,1,−1,0),     f=(1,−1,0,−1,1,0).

Indeed V is isotropic and so a triple. A negative e perpendicular to it is a partition whose weights 1,−1,0 occur once each in both triples. The displayed f differs from the previous one at most by a unit and a V correction, with the corresponding adjustment in U. Such a change permits a multiple of α in β. In finite coordinates the first digit after common scalar normalization is

    ρeeᵗ + α(efᵗ+feᵗ) + β(eVᵗ+Veᵗ).

All vectors here have sixth coordinate zero. Thus by the Laplacian formula of C13, sextic.md §2, we have the exact edge classes

    [x]=[u]=β,      [y]=[v]=−β,
    [x−u]=ρ+β,      [y−v]=ρ−β,
    [x−v]=−ρ−β,     [y−u]=−ρ+β,
    [x−y]=−ρ+α,     [u−v]=−ρ−α.                              (5)

Here ρ is invariant under conjugation and nonzero, and α,β anti-invariant and independent. In a twist of coefficient C, the elliptic projection of the first Kummer condition is read, up to a unit and with a reference point, by

    [T(T−x)(T−y)].

This follows by pairing the five finite evaluation characters with V and using (2). Its image belongs to the ordinary first scalar condition for C. The reference at infinity has trivial class: the monic degree-three function has leading unit one after removal of the cube of T. Thus for **every** local T off the labels, choosing the coefficient inverse to the quintic value puts this class into the corresponding scalar condition. The assertion persists over every extension of a positive local place. In particular any proper three-label disk must consist of one whole V triple, by the annulus argument of C13, sextic.md §7.

## 4. Local conditions away from three for negative short norm

Keep u_f≡−1. Use the signs of scalarassembly.tex after multiplying the graph by λ. Thus the B grade on M uses the odd middle character and the additive plane characters f,U,V. The scalar D is the additive first condition, and Π,Ξ the projected and pure B planes. Write h,z₀,p,e₀ in the sense of middlegraph.tex for the dimensions of the pure plane image modulo FD, the cokernel in FD of Π∩FD, the projected plane image modulo FD and the pure middle, respectively. Here F denotes the three-dimensional plane, distinct from the scalar axis named F in (1).

In the split case, after the original local tangent and sign base changes of [C13, split.md §1](../C13/split.md), one can preserve the true marked comparisons and their local invariants with

    ramified r=(α,β):   (h,z₀,p,e₀)=(0,0,1,0),
    unramified r:       (h,z₀,p,e₀)=(0,0,0,1).                 (6)

In the first case the extra projected axis modulo FD is the f,V direction dual to (α,β,0) on inertia under the plane form. The two-dimensional space of these directions is spanned whenever two independent tame movements occur. The proof uses only the actual packet M, not a choice of the principal model away from three.

### Inertia on M

Pass to the positive completion and divide out the common scalar. Use I for normalized inertia and let τ be the scalar first character for the chosen twist. As in [result.md §§7,14](result.md), α is ramified whenever the line image is ramified, including after base changes that retain inertia. Then I has distinct eigenvalues 1,ζ,ζ² on the mixed threefold and a further eigenvalue 1 on the added scalar. On M the projectors are integral by applying them to (I−1)/λ, whose three eigenvalues differ by units. On reduction the elementary digit has two nontrivial eigenspaces in the span of e and the direction in (6), with opposite nonzero eigenvalues. The opposition vanishes on inertia.

If r is unramified, the normalized action on the mixed threefold has eigenvalues 1,1,1 or 1,1,ξ with ξ a primitive cubic root, as follows from its first digit with only middle entry ρ(I). Here we use the normalized ordinary K' digit, and the quasi-unipotence argument in result.md §7. In the second case the primitive eigenline splits off integrally on M and reduces to e. It also splits off integrally on the original graph T: on K' a generator with e component one has f,g components divisible by λ, λᵇ respectively, using R_fe,R_ge of orders at least 2,b+1 because the movements vanish on inertia. To see this, the block on f,g after subtracting ξ and dividing by λ is invertible with off-diagonal entries divisible by λᵇ. This gives the stated divisibilities, and the resulting vector lies on T with unit norm. Frobenius preserves this summand over the positive completion. Its first digit commutes with the normalized inertia digit by the tame relation, so r is zero also on Frobenius in this case.

On the remaining part, or on the whole space in the unipotent case, the normalized inertia is 1 or 1+N with N²=0, of Eisenstein rank one when nonzero, by semistable monodromy on the mixed threefold. On M we have N divisible by λ³. Indeed divisibility by λ² follows from the first digit. The second digit would be skew-adjoint and of rank at most one on a nonsingular space in odd characteristic, hence zero. Call the case N≠0 toric. For a primitive generator w in M of the saturated rational image of N,

    w mod λ lies on V.                                          (7)

In fact w is isotropic and perpendicular to the true scalar V. The quotient V^⊥/V is anisotropic since e,f have both norm −1. The fixed subspace for the unipotent part is w^⊥. The rational period quotient by this hyperplane has finite Frobenius action, from the period lattice in semistable uniformization. Its scalar-twisted eigenvalue θ on the positive completion lies in μ₆, since the period lattice has Eisenstein rank one. The quotient modulo λ is read by the U coordinate in (7). Its Frobenius first digit is therefore τ, since row U of the matrix in §1 has no first digit after scalar normalization.

### Split completions

If r is ramified, D contains its two local entries by composing the genuine marked lift with the scalar projections. Thus τ is ramified and D is its line, which is also the line of α. On M exactly one rotation line becomes unramified after twisting. Write w₀ for its primitive reduced generator. Division of kernel points and the integral projectors give the first local condition

    w₀^⊥ D + w₀·(unramified line).

Indeed take a Frobenius adjusted to kill α and τ, also killing β, since all are proportional locally. The remaining normalized first digit with only middle component commutes with the nonzero movement, so it too vanishes. Division by λ of first-kernel points therefore supplies the indicated ramified classes. The unramified summand has its ordinary unramified condition, and the total dimension is four. Both e and plane projections of w₀ are nonzero, and the plane projection has nonzero norm. This gives (6).

If r is unramified but τ ramified, then r=0 since its entries belong to D. Division of the three plane kernel points gives the full pure FD. Orthogonality on the split completion then forces Π=FD. Retain this original comparison. If r,τ are unramified and ρ is ramified, the line image is central and unramified. It must be trivial. Indeed otherwise the marked middle entry is a nonzero unramified character, by middlestart:unram. The projection on the integral primitive eigenline of T just constructed is exactly that entry up to a unit, since the marked top vanishes. This contradicts its ramified first Kummer condition. We may now choose τ unramified nonzero with comparison from a fixed line. Plane division again supplies the full pure FD.

Finally suppose r,τ,ρ all unramified. For a good packet the mark lifts by unramified Kummer. In the toric case choose a nonzero unramified τ. Then θ−1 has valuation one by (7). For a local torsion representative x on M, integrality of (Frob−1)x bounds its denominator on the period quotient by λ. Hence Nx is divisible by λ². The first two Kummer levels on M are entirely unramified and exhaust the unramified conditions by the local cardinality argument of middlemore:away.

This change in τ is only needed when the original scalar digit was zero. In that case θ=1, since its first digit is zero and it is a sixth root congruent to 1. The given local marked lift on T, represented by a local torsion point, thus has Frobenius value reducing from the inertia-fixed lattice: Frobenius minus one has zero image on the period quotient. The primitive toric vector on T reduces to the bottom d_g direction. Indeed by (3) the vector λ²ψ⁻¹(w,0) is integral with unit d_g entry and all other entries zero modulo λ, by (7). The T fixed lattice is the perpendicular of this vector. In particular the marked p_g=−α vanishes locally in this situation. To preserve the comparison on changing τ, lift the same unramified marked Frobenius value to y in the fixed lattice. As in C13, split.md §1 solve (Frob−1)x=y on the rational fixed space for the new twist, using finiteness of local rational three-primary torsion. This gives the required true comparison. All changes of unramified τ preserve the local invariants of middlestart:Brauer by the unramified and central formulas there.

### Nonsplit completions

Let the sign field be the unramified quadratic extension, so the additive line is unramified and the odd line ramified. There is no ramification of the line action. The following table records the first B conditions, retaining an existing marked lift or taking a line-trivial auxiliary site. Let t be 1 in the toric case and 0 otherwise.

|Scalar digit|dim D|Π|h|z₀|p|e₀|
|---|---:|---|---:|---:|---:|---:|
|ramified|0|0|0|0|0|1 if τ+ρ ramifies, else 0|
|unramified|1|FD if t=0, ⟨f,V⟩D if t=1|0|t|0|1 if ρ ramifies, else 0|

For ramified τ the movement vanishes by D=0. On the positive field all pure plane rows are ramified by division. A ramified middle digit supplies the odd middle, and otherwise the middle belongs to the unramified primitive eigenline after cancellation of the ramification.

For unramified τ the first scalar digit is zero by sign. In the toric case θ=1 as above. Thus unramified Kummers on the unipotent part reduce precisely from the fixed hyperplane w^⊥: any integral value there lifts by inversion of Frobenius minus one on the rational fixed space, and no torsion representative can give a value outside it because θ=1. The inertia component of any Kummer on this part lies on w, so is in the opposite grade on V. The primitive ramified eigenline, when present, contributes only a pure odd middle. This proves the table. For t=1 the same argument on T as above forces α=0 in the full inertia-unipotent case, and in the mixed finite and unipotent case both movements vanish by commutation. Thus among the global projections F⟨α,β⟩ at these sites, only Uβ can be missing.

At three the local vanishing of α in [result.md §§10,19](result.md) and [split.md §2](split.md) gives the same final restriction. Indeed Vβ is present by the true elliptic inclusion, and fβ on projection by the mark. Thus in the notation z₀−z of middlegraph.tex we have **z₀−z≤1** after the split choices above, including the indicated negative-short cases with arbitrary determinant. This is an upper bound on the first graph loss. The choices of the wild local data, the global graph, and the higher matching remain separate.

## 5. Wild vanishing for every b≥3 with negative short norm

Assume the hypotheses of §3. Then **β vanishes at three if b≥3**, for either long norm and every allowed determinant. In fact, any potentially toric reduction at three forces b=2, u_g≡+1, and β≠0 locally. This uses the scalar-normalized Fermat twist solely to study the local representation. The potential toric rank is independent of that choice.

### The forced configuration if β≠0

Work at k₃, with v(λ)=1. By [result.md §§10,14,19](result.md) and [split.md §2](split.md), α vanishes and β is a multiple of Z=[ζ]. Suppose β≠0. We record the classification from C13's local analysis of (5). A unit cube is ±1 modulo λ⁴. A class of a unit with leading term 1 of exact depth three is nonzero unramified. All four valuations in (5) are divisible by three.

First suppose ρ≠0. If any two valuations differ, their difference as field elements has class ±β up to an unramified class, since the ratio of the smaller element to the larger has valuation at least three. This contradicts (5): the anti-invariant span of Z and the unramified class has zero intersection with the invariant line of ρ. Thus we may scale by a cube to make the four entries units. For a pair with unlike β classes, opposite residues would give a cube difference, by ζ+ζ²=−1 and the unit cube test. This is impossible by (5). All four residues therefore agree. The gaps x−u,y−v have depth at least four whereas x−y,x−v have depth one. The latter two differ by a relative error of depth at least three, yet their classes differ by β of grade one. Hence ρ=0.

Now [x−y]=[u−v]=0 forces equal valuation and opposite leading residues within each pair. Indeed differing valuations give a nonzero class modulo the unramified line, and equal leading residues give a difference of valuation one after unit normalization. The two pairs cannot have the same valuation, by [x−v]=−β and the test on unlike classes. This same equation forces x,y to have higher valuation than u,v. The gap k is at least six since a gap of three would give an additional nonzero unramified class. Normalize v(u)=v(v)=0 by cube scaling. Thus

    v(x)=v(y)=k≥6,       v(x+y)≥k+1,       v(u+v)≥1,        [uv]=0.    (8)

### The toric line

In (8) the fourfold has potential toric rank two. For completeness, apply the skeleton and uniformization argument of [C13, split.md §7.1](../C13/split.md) as follows. On 2<v(T)<k−2 the two factors

    (1−x/T)(1−y/T),          (1−T/u)(1−T/v)

are cubes analytically, since each differs from one by terms of depth strictly greater than three by (8). The other factor is uv T³. Thus the annulus has three disjoint lifts. At the endpoint Gauss points of depths zero and k the residue functions up to constants and scaling are X³(X−1)(X+1) and X(X−1)(X+1). Neither is a cube, so the preimage of each endpoint consists of one point. In compatible skeleta marked by the labels, harmonicity extends lifts of an interior edge by paths to both endpoint fibres. The three lifts therefore give cycles. The elliptic factor is potentially good and the threefold deck action has no fixed vector, so the threefold has even positive toric rank, necessarily two.

More generally suppose the threefold has any potential toric reduction. On the rational λ-adic Tate space there is a canonical isotropic toric line by semistable uniformization and the polarization. The cocharacter lattice over a splitting field is free of Eisenstein rank one, and descent over k₃ acts through sixth roots of unity. In the Fermat twist the actual action on the line is κσ for the ordinary cyclotomic character κ and some such finite character σ. These statements are the rational-space assertions of C13, split.md §7.1. In particular no prime-to-three separation of the torus from the extra elliptic axis is needed. Take a primitive vector w of this line in K′. Since e,f form an anisotropic pair on reduction, w_g is a unit. Write π_E for the Fermat scalar Tate character, so π_E≡1 modulo λ² and π_E barπ_E=κ. The g row of §1 gives

    Rw=σ barπ_E w,        σ barπ_E≡1 modulo λᵇ.

It follows that σ=1. The character barπ_E−1 has exact depth two on some element, since otherwise κ would be 1 modulo λ³ and thus modulo nine on all of G_{k₃}. The extension by ninth roots has degree three over k₃. Hence b=2, and in the g row only the e entry can contribute in degree two. This forces w_e a unit and β nonzero locally. The β vanishing in [result.md §§10,19](result.md) for both negative signs at b=2 now forces u_g≡+1. Isotropy gives w_f≡0.

Combining the two arguments proves the claim. In particular for every b≥3 there are at least two distinct directions of tame ramification, since any linear combination of α,β vanishing on all tame inertia would be everywhere unramified over Q. At exactly two such primes the mutual residue and central restrictions of [result.md §§17–18](result.md) apply. For b=2 with β nonzero locally, the conditions from the other auxiliary model in [split.md §§4–6](split.md) hold simultaneously with (8). The two models have different labels, so their numerical gaps should not be identified.

## 6. The symmetric comparison away from three

Use the actual M and the local choices in §4, and the ordered local scalar comparisons of [C23, packet.md §§4–5](../C23/packet.md). The upper first movement row is −(rᵗ,0) as in middlefour.tex. For every symmetric two by two matrix S with (Sr,0_V) in Ξ the trial

    (λδ_S, S(r+λY), 0_V),            δ_S=−rᵗSr/2

has zero discrepancy on L∩(*⊕FD) away from three. Thus these places satisfy (9) of that note with all additive corrections zero. Here Y denotes the scalar second letters on the two additive characters, taken from actual scalar lifts, as in that note. Work over the positive completion and descend by averaging.

If r=0 the trial is λ times a scalar Kummer in each of the two plane coordinates. Hence the pairing after division by λ against rows with plane in FD is zero by ordinary scalar isotropy. This applies even when the scalar digit or the opposition ramifies.

If r is ramified write r=u a for a generator a of D, by §4. By the split computation there, the plane of a pure first row with entries in D is perpendicular to the plane projection of the exceptional rotation line. This imposes uᵗSu=0. Hence Su=kJu for a scalar k. Subtract k times the marked lift truncated through two letters. The difference divided by λ has plane ((S−kJ)Y,0_V) in FD, since the corresponding first scalar combinations are zero. Its middle δ_S−kδ_J belongs to D by cyclicity of the local line action from inertiadefinite:pair. The middle of each test in L∩(*⊕FD) is in D also: a nonzero unramified component could only come from the rotation line and has nonzero plane projection. Scalar isotropy proves the assertion.

If r is unramified nonzero, the scalar and opposition are unramified by §4. All trial letters are unramified, since the scalar Kummer is unramified at both levels. At a split place this suffices by the choice of τ and the unramified two-letter calculation of §4. At a nonsplit place the projected plane FD and the odd middle in the good case give the same conclusion by unramified Kummer. In the toric case the middle of a test row is zero, and its plane unramified. Moreover the first trial letter belongs to the fixed hyperplane on reduction by the table in §4. Any such unramified first letter has an unramified Kummer lift through two letters: lift the Frobenius value to the fixed lattice, invert Frobenius minus one on the rational fixed space, and use the torsion representative there. The discrepancy is unramified, so pairs trivially against the test. This last proof requires no assertion about exhaustion of all unramified second letters when θ=1.

The sign of the normalized bottom in [C23, packet.md (11)](../C23/packet.md) is consistent with (1)–(3). On pairing a bottom vector with a top vector, the two coefficients before division by the middle norm are u_f and (−1)^(b+1)u_g by conjugation of the λ-powers. Thus with g₀=u_f/u_e and c=(−1)ᵇu_g/u_e reduced modulo λ the normalized dual bottom is (g₀d_f,−c d_g).

## 7. A genuine marked comparison on the toric branch at three

Suppose β is nonzero at three. By §5 we have b=2, u_f≡−1, u_g≡1, α=ρ=0 locally, and potential toric rank two. **Use the Fermat twist C=0 at Q₃.** The local marked comparison exists on this twist, including in (8) at gap six. The argument works on the genuine factors. It requires no upper bound on the internal depths in the other auxiliary model.

Write H=k₃. Over H, write S=H¹(H,F₃) in cube-class coordinates and D=S⁻ for its anti-invariant part. The first scalar Kummer image at C=0 is D by scalarcluster.tex, with basis Z and the unramified line. It is the full additive character space of Q₃. The odd scalar condition over Q₃ is zero.

### 7.1. Uniformization and the abelian quotient

Use the local Raynaud uniformization of M after a finite Galois extension for split semistable reduction. Write R for the torus in this section, G for the uniformizing semiabelian variety and B for its abelian quotient. We use the exact sequences and uniqueness in [Baker–Rabinoff, §§4.1–4.3](https://arxiv.org/pdf/1308.3864#page=8) as in [C13, split.md §7.1](../C13/split.md). The universal cover based at the identity gives functorial lifts of homomorphisms. The maximal torus and the quotient are preserved. In particular descent gives the Galois actions on the point sequences, and on B is algebraic by proper analytic GAGA. This suffices to use the local B and its Hom groups over H. The torus over H is split by §5. In particular a point of B over H lifts to an invariant point of G by Hilbert 90 and hence gives an actual point of M. To see this directly, take a lift over the splitting field and kill its descent cocycle in the split torus. One can use compatible divisions of the lift in G to obtain Kummer cocycles on M lifting those on B, since the map to M has free discrete kernel.

The toric line is in the original mixed threefold. Since g=λU−λ⁻¹V at b=2, §5 gives a generator in M of the precise form

    w=V+λh e+λ²a f−λ²U,       h a unit,  a∈O,     πw=0.          (9)

Indeed take the primitive generator in K′ with g entry −1 and multiply by λ. The toric lattice is saturated, as is the Tate lattice of G in M, by the free period lattice. The latter lattice is w^⊥, and the Tate lattice of B is w^⊥/Ow. For an elementary verification of the perpendicular assertion use the polarization pairing with w. Its target is trivial over H because w has character κ. It vanishes on the torus, whose character is infinite. On the residual abelian quotient it must then vanish as well: this quotient is isogenous over H to the product of the original scalar elliptic and the elliptic abelian quotient of the mixed threefold, by functoriality of uniformization for the isogeny and its quasi-inverse. Both are elliptic with Eisenstein action, so neither has a trivial rational Tate quotient. Indeed their Tate lines are one-dimensional over the Eisenstein fraction field and local rational torsion is finite. Rank and saturation give the assertion.

Both elliptic factors of B have the same deck type. On Lie algebras the analytic uniformization is a local isomorphism, and the torus takes one of each eigenvalue, since its cocharacter module has Eisenstein rank one. The remaining two have the majority type of the original scalar. Thus the second elliptic factor is geometrically isomorphic to the scalar by a deck-compatible isomorphism, as every characteristic-zero elliptic curve with such a deck action has j=0. The relative character over H is a sixth root of unity. On w^⊥/Ow the action modulo λ² is trivial. In fact the scalar is trivial through this precision and the normalized first digit maps V^⊥ into V by α=ρ=0. This is the reduction of w^⊥ into the reduction of Ow. Hence the relative character is trivial. In particular B is isogenous over H, compatibly with the deck, to two copies of the Fermat scalar.

Any integral vector of the Tate lattice of B can now be used as a scalar inclusion on completed Kummers over H. Indeed the above isogeny identifies the rational space of such maps from the scalar, completed at three, with the full space of vectors over the Eisenstein fraction field. Integrality on the Tate lattice suffices: a multiple by a power of three represented by an integral map and killing the corresponding scalar torsion factors through multiplication by that power. The same argument after approximation applies in completed Hom groups. For finite comparisons one can simply approximate to higher precision and lift a point through the split torus as above.

### 7.2. First and second letters

There is a vector f₀=f+λd e in w^⊥, since in (9) the e coefficient has valuation one and the f coefficient valuation at least two. It lies also in the kernel of π. Its image in B is a primitive scalar vector. Given any scalar Kummer c, lift f₀ c from B to a genuine Kummer on M as in §7.1. We can arrange its two-letter truncation to be

    f₀ c  modulo λ².                                             (10)

Indeed the difference is toric at these levels, after lifting a coboundary on the quotient if needed. It is a torus cocycle because f₀ itself is fixed modulo λ²: its reduction is f and the first digit kills f. Every torus cocycle at this level is Kummer by Hilbert 90, so subtract it. This proof uses actual point lifts, not only cohomological isotropy.

There is a second useful construction. For each scalar Kummer c with first letter a₀, take a torus Kummer b₀ agreeing with c through two letters, using the generator w. This is possible since the two actions π_E,κ are trivial modulo λ² and the split torus Kummer at this level is surjective. Then

    y=(w b₀−ιc)/λ,        y mod λ=h e a₀,        πy=−λc.         (11)

This integral cocycle is Kummer by saturation of the completed Kummer image in Tate cohomology. Explicitly the quotient embeds in the Tate module of the local first cohomology of the variety, which is torsion-free. Equation (11) uses πι=λ² exactly.

The first M condition over H is therefore

    V S ⊕ e D ⊕ f D.                                            (12)

Indeed the first summand is supplied by the split torus, and the others by (11) and (10). The dimension is 4+2+2=8, half of 16 by local self-duality. Thus over Q₃ the B grade has Π=Ξ=⟨f,V⟩D, e₀=p=h_graph=0, z₀=2. The A grade has the pure middle eD and pure V in the odd character space. In particular for a pure A middle e a₀ the second scalar projection of a lift is

    ϕ(a₀)=−h⁻¹a₀,                                                (13)

where h in the right side denotes the residue of (9). This is well-defined by π(12)=0. The constructions in (10)–(13) descend to the indicated grades by sign averaging, using the original lattice over Q₃.

### 7.3. Recovering the marked lift

Choose the scalar Kummer c with the f entry β of the local mark, up to the prescribed unit. The U entry of the mark is zero since α=0. By (10) the lift on M and c satisfy the inverse image conditions of (3). Their inverse is an integral Tate cocycle on the fivefold and Kummer by §2. It has the correct top. Average in the desired sign. The difference from the marked residual cocycle has zero top and thus an additive middle character on Q₃, belonging to D. Correct this by applying the same inverse to (λy,0) with y as in (11), since its two plane entries f,V vanish on reduction. The remaining discrepancy is additive in both bottom entries and lies in D on each. Correct these independently by the scalar λ² multiples in the F factor and in the true V inclusion of M. This gives the exact marked Kummer and hence the actual local lifts for ordering.

For the symmetric test of §6, (12) implies Sr=kJr locally, since the U coordinate must vanish and r=(0,β). Subtract k times the marked two-letter lift. The remaining middle after division by λ is in D, since δ_S=0 here and δ_J is additive at this place. The two plane discrepancies are odd scalar Kummers over zero, thus zero. Equation (12) proves that this is locally Kummer, so the test has zero correction even against extra prescribed odd rows.

The proof establishes this local choice at three. The original invariant sum and the global schedule are separate requirements. All constructions above use a single local scalar twist, and have no additional global finiteness hypothesis.

## 8. A second local choice via the unramified cubic

Keep the nonzero β hypothesis of §7. For D₀ here denoting either Q₃ or its unramified cubic extension, put H=D₀(ζ), n=[D₀:Q₃], and take scalar coefficient C=[3]. This use of D₀ as a local field is confined to §8. Continue to write S for H*/H*³ and D for the additive scalar condition. If 𝒟 denotes the full scalar condition over H, we have

    𝒟=D⊕⟨C⟩,         D=S⁻∩C^⊥,        dim D=n,       Z=[ζ]∈D.       (14)

Here the perpendicular in S uses the cubic Hilbert pairing. Indeed scalarcluster:main supplies precisely n independent units of grade one plus the valuation class C, by solving near zero on z³=3u(u−1). The first grade is anti-invariant. Equality with the displayed annihilator follows by dimension and duality. Also Z annihilates C by the Steinberg relation, or base change from H=k₃. In particular β∈D.

### 8.1. Torus corrections and the period obstruction

Twist the entire Raynaud diagram of §7 by the same cubic character σ. The torus R now has Tate character κσ, the scalar has character π_Eσ. Write T=(σ−1)/λ modulo λ, a nonzero multiple of C in Kummer coordinates. The first toric condition over H is C^⊥. Every scalar Kummer c through two letters is toric Kummer under the identification of the two representations modulo λ². To prove both facts use the criterion of [C13, split.md §7.2](../C13/split.md) at precisions one and two. Namely the toric test is cup product with

    q_R=(σ⁻¹−1)/λ

in the cyclotomic Tate dual. Genuine Kummers pass this test by the integral cup product and torsion-freeness of the local invariant. Its last-letter test is nonzero by local duality and injectivity on H² of the last cyclotomic digit. The torus has cocharacter module the augmentation ideal of the order-three splitting group, since the free Eisenstein module has the faithful order-three action. Thus H¹(H,R) has order three by the cyclic norm index, and the test suffices. At two letters compare with the dual scalar Kummer of the kernel point,

    q_E=(σ⁻¹ barπ_E−1)/λ.

The difference from q_R is λ times a multiple of Z. Indeed (barπ_E−1)/λ² modulo λ is a multiple of the cyclotomic cubic character by π_E barπ_E=κ. By (14) the scalar first letters annihilate Z. Hence the scalar test, zero by ordinary Kummer duality, equals the toric test. In particular construction (11) and formula (13) persist on this twist for a₀ in 𝒟.

The period lattice Y of M on this twist has action σ. Indeed before twisting the torus was split and the period lattice identifies rationally with its character lattice via the polarization, using Raynaud duality. The deck makes Y a free Eisenstein module of rank one. The map from the Tate lattice of M to the completed period lattice, reduced modulo λ, reads the U coordinate up to a unit, by w^⊥ in §7.1 and (9). **Any local Kummer with U first component zero lifts from G.** In detail the obstruction of a point to lifting to G lies in H¹(H,Y), and its image in H¹(H,Y/λY) is the U first Kummer projection up to a unit. This is seen by lifting the point to the analytic uniformization and dividing the lift by λ, so the period of the difference of its conjugates after multiplication by λ is the original descent cocycle. Since the action on Y factors through the cubic group, H¹(H,Y) is computed on that group by continuity and torsion-freeness. It is Y/(σ−1)Y≅F₃ and killed by λ. The reduction map on H¹ is therefore injective. This proves the assertion for local points, sufficient also for all finite Kummer classes.

### 8.2. The full first conditions

The first M condition over H is

    V C^⊥ ⊕ e 𝒟 ⊕ f 𝒟 ⊕ U⟨C⟩.                                 (15)

The V and e summands are present by §8.1 and (11). The first division of the U kernel point supplies U T plus a multiple of eβ, so U⟨C⟩ is present. Orthogonality with these rows implies that every first Kummer has U in ⟨C⟩, e in 𝒟 and V in C^⊥. Subtract the U summand. By §8.1 this row lifts to G. Its f component then belongs to 𝒟 as well: in w^⊥ the three vectors w, f₀ and e₀=(V−w)/λ form a basis, since they are independent modulo λ. Their images f₀,e₀ in B give an integral scalar basis by §7.1, also after simultaneous twisting. Only f₀ has nonzero f component on reduction. Hence every row lies in the right side of (15). Its dimension is

    (2n+1)+(n+1)+(n+1)+1=4(n+1),

the required half dimension by local self-duality. Thus equality holds. Over D₀ in the B grade we obtain

    L_B=e⟨C⟩ ⊕ ⟨f,V⟩ D,      Π=Ξ=⟨f,V⟩ D,       z₀=n.

In the A grade all V odd characters and eD occur, and the second projection on eD is (13). These are the local hypotheses (13)–(14) of [C23, packet.md §8](../C23/packet.md).

### 8.3. The actual mark after the unramified cubic

Start over Q₃ with C=[3]. Lift the pure fβ by (15) to a genuine Kummer whose point lifts to G, and take a cocycle in w^⊥ as above. Its f component agrees with a scalar Kummer through two letters. Indeed in the basis w,f₀,e₀ the first and last coefficients vanish modulo λ since the first row is fβ. Their f entries are divisible by λ² and λ respectively. The f₀ coefficient is a genuine scalar Kummer on B. The V entry vanishes modulo λ and its second letter is additive on the positive subgroup: the first digit on f has no V component. Average to the appropriate signs. This second V letter is then odd, hence in C^⊥ by sign, and removable by λ times a torus Kummer. Applying the inverse of (3) now gives a genuine fivefold Kummer with the required top, as in §7.3.

The remaining middle discrepancy over Q₃ is additive. Correct its β component by (11) and the inverse of (3), as in §7.3. It remains a multiple of the unramified cubic character u. Restrict to the unramified cubic D₀ of Q₃. The middle is now zero, and both remaining bottom coordinates are characters in D. To see the last assertion, each original bottom cochain a over Q₃ satisfies

    d a = b∪u

for some additive character b, by middlefour:cochains since the top discrepancy is zero. Its restriction to ker u is a character with zero corestriction. Indeed for s with u(s)=1, conjugation by s changes this restriction by a multiple of b, so summing the three conjugates gives zero. The corestriction evaluated at s is a(s³)=0 by the same equation. By projection against C the restricted character therefore annihilates C, hence belongs to D by (14). The two scalar bottom corrections now finish the actual marked lift over D₀.

At this cubic site the line action is cyclic. In fact the abelianization image at Q₃ is the β line, so the whole decomposition image lies in an elementary abelian group of rank two and exponent three. The additive characters at Q₃ are spanned by β and u. Killing u leaves just the β image. Thus δ_J is a multiple of β at this site. For every admissible symmetric S the discrepancy test after subtracting k times the mark is zero as in §7.3: the remaining plane entries are scalar second letters above zero in ⟨C⟩, and the middle is a multiple of β annihilating C. This verifies (9) of C23 at this place with zero correction.

### 8.4. The old invariant at three

The following test is due to C13. It applies to both original tangent directions after any local base change, even with noncyclic line decomposition. Write τ for the original scalar digit. In K′ the toric eigenvector of §5 has e and g units and f divisible by λ. The f row of its eigenvalue equation implies R_fe≡0 modulo λ³, since R_fg is divisible by λ³, R_ff−1 by λ² and the normalized eigenvalue is 1 modulo λ². Thus on M the actual two-letter Kummer of the middle kernel point has first τe plus a multiple of βV, and f second zero. Pair it over the positive completion with the original actual marked lift of (4). Its first is fβ up to a unit, and second in the e,U,V coordinates is (δ_J,Y_U,0), where Y_U is scalar Kummer above zero by π. The first digit of the action sends f to a scalar multiple of f. The degree-one coefficient of the local pairing therefore has just the two terms, up to nonzero factors,

    τ∪δ_J,       β∪Y_U.

The second is zero by scalar duality, using the true scalar projection of the f companion. Local Kummer orthogonality forces the first to be zero too. The diagonal invariant of middlestart:Brauer vanishes by the scalar alternating calculation in middlestart:unram. The other primitives, after subtracting the diagonal multiple, restrict to additive combinations of β and δ_J, since these span the restrictions on the elementary abelian subgroup with α=0. The scalar second letter on α is a scalar Kummer over zero. This proves vanishing of all old invariants. The replacement invariants likewise vanish, by τ=0 at the untwisted site and by cyclicity at the unramified cubic site.

## 9. Degree-four schedule for β nonzero at three

Retain all scalar H₃, Brauer–Manin, geometric, analytic and three-primary finiteness hypotheses of scalarassembly.tex and of [C23, packet.md §§1–8](../C23/packet.md), replacing the equal-length principalization by the unequal negative-short hypotheses here. On the β nonzero branch we can now meet the local and index requirements of that matching argument. This is conditional on the global arithmetic argument there, which needs its own verification.

Take a totally imaginary field of degree four over Q. At each original finite place away from three take the algebra of the two tangent directions times the sign algebra, of total degree four, with the changes of §4. At three use Q₃ with C=0 and the unramified cubic with C=[3]. Use approximation on a defining polynomial and an additional totally ramified place unramified in all prescribed Galois data as in tamebalance:indices. At the original places away from three the sign is split, so no nonsplit corrections from §4 arise. At three §8.4 permits replacing the original choices without changing the old invariant sum. The old tangent and sign contributions away from three therefore give middlestart:sum exactly as in that argument. These are local prescriptions before selecting the single global scalar.

In the notation of tamebalance:indices the additive scalar index is initially

    d_E=1−2+(2−1)+(3−1)=2.

The packet index in B minus A order, with three invariant kernel coordinates on B and one on A, is

    d_M=2−8+(4−3)+(7−3)=−1.

Indeed at the two complex places the indices of a scalar and a fourfold are −1 and −4, the original split tame places contribute zero, and the displayed finite terms come from (12) and (15). Add one good negative prime with trivial lines and scalar valuation one. The additive scalar first condition is zero and the B condition a single pure middle by kernel division. Hence the two indices decrease by one and two respectively. We obtain

    d_E=1,             d_M=−3.

Use the remaining good, split and private places and scalar realization of middlestart.tex. The direct split places used to separate τ from ρ preserve both indices. The line group and opposition remain independent as required since the extension can be taken disjoint from their Galois data.

The entire first defect at these local choices is at the two places over three. There α=ρ=0, Π=Ξ=⟨f,V⟩D, the pure middle is ⟨τ⟩, and δ_J annihilates τ. The scalar projection map (13) is invertible at both, with the same coefficient. Thus (13)–(14) of C23, packet.md §8 hold, including when the old center was independent. The numbers are

    h_graph=0,      z₀=5,       j=1,      z=t=4.

All other places have FD⊂Π and Ξ⊂FD. In particular fD⊂Π everywhere, as required for the ordering by α. The symmetric correction in (9) of C23 can be chosen zero by §§6–8. For the third-letter comparisons retain the genuine lifts furnished above, including their actual scalar projections, before the simultaneous scalar choice.

Consequently if the arithmetic matching result in C23, packet.md §8 holds with its cited inputs, it gives a genuine lift of the marked class in the present branch. The point and degree-prime-to-three return arguments are those of scalarassembly.tex. The packet is isogenous to an elliptic curve times the original mixed threefold, so this introduces no new dimension in the global finiteness hypothesis. The argument of §§7–9 is confined to the toric branch at three, equivalently the negative-short branch with β nonzero there by §5.
