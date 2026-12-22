# C20. Crossed pairs with nonunit movement at three

This is a local result for both signs of the common scalar, including a ramified center. The current global consequence uses [rotation-general.md](rotation-general.md), hence **ordinary Schinzel** and the three-primary finiteness input there. Sections 4–5 isolate one remaining symbol if one tries to use only the prime input of [two-sign-criterion.md](two-sign-criterion.md).

## 1. The local setting

Use the cyclic quartic hypotheses and ordered graph of [deep-pair.md](deep-pair.md) §1. Write K=Q₃(ζ), λ=ζ−ζ² and v(λ)=1. The labels x,y belong to Q₃ and

    v(x),v(1−y)≥4,       [x]=−[1−y],        v(x)≠0 mod 3.

For example take v₃(w)=0 and s≡−1 at the split place where k=v₃(b)>0, and put ℓ=v₃(1+s³). If 2ℓ<3k and ℓ is prime to three then the two valuations in v are 2ℓ and 6k−2ℓ. Indeed x,1−y have sum 1+s³ and product −(bs/c_original)³. The two distinct slopes give roots over Q₃. The hypotheses force the larger depth to be at least eight. Let A be the choice of ±[x] with valuation one modulo three and write σ for ordinary conjugation. Write

    V⁺=⟨A,[2]⟩,       V⁻=⟨[ζ],N⟩

for the two eigenspaces in K×/K×³, with N the unramified line. Recall the branch directions in the order x,y,0,1,

    g=(1,−1,1,−1),        i=(1,0,−1,0),       j=(0,1,0,−1).

The middle e=i+j and the plane ⟨g,u⟩ with u=i−j are the named ones. By the two products and [x−1]=[y]=0 the movement is a nonzero multiple of uA and the marked top a nonzero multiple of gA.

Use the same coefficient class C on both the scalar and mixed equations, and write S_C for the scalar first Kummer of z³=c T(T−1), C=[c]. For C=0,±A the first mixed condition over K is

    L=g S_{−C} ⊕ i S_{C−[x]} ⊕ j S_{C+[x]}.                 (1)

Moreover, for a line Y⊂V⁻ we have

    S_0=V⁻,       S_A=V⁺,         S_{−A}=⟨A⟩⊕Y,
    Y=V⁻∩A^⊥,                                              (2)

where the perpendicular uses the Hilbert pairing. For (2) use the untwisted small root at z=λ for N and T=−ζ for [ζ]. The coefficient gives one direction in each nontrivial twist by branch torsion. With coefficient of valuation one or two the small root at z=λ has depth two or one respectively. Its class [1−T] gives the second direction since [T]+[1−T]=−C. This proves the dimension assertions by the scalar dimension two. In the last case the first-grade direction is negative under σ, and scalar isotropy gives Y. The pairing is perfect between positive and negative parts since it is reversed by σ.

For (1) the two internal disks give the internal columns as in deep-pair.md §2. In each one the parameter may be taken integral, since the displayed generators in the proof of (2) are integral or branch limits. The two external factors have constant cube classes. To obtain the outer column use the scalar equation with inverse coefficient and a parameter T with small factor, if any, at the deeper of the two pairs. The substitution T↦1−T permits this choice for every entry above, using the coefficient as a difference or a branch limit. More explicitly, for a nontrivial coefficient, take small roots with z=λ and z=−λ. The two leading terms in [1−T] are opposite in the first nonzero grade. If the depth is one, terms in grade two could also occur. But [1−T] has valuation zero and lies in the two-dimensional space spanned by the coefficient and either such unit, so the two unit classes are opposite in that space. Their readings [T]−[1−T] therefore generate both the coefficient and the unit. The small-factor depths in all cases are at most three. The pairs of factors T,T−x and T−1,T−y duplicate up to cubes, since even at the small factor the relative depth is at least 8−3>3. If z³=c⁻¹ T(T−1), the mixed ordinate is T(T−1)/z up to the resulting cube-root correction. This gives pure g and exhausts that column. The dimensions exhaust the full first Kummer by the split local square relation.

## 2. The normalized second digit

Write R for the action on the ordinary mixed Tate lattice divided by the untwisted scalar action q₀. Use adapted coordinates as in [crossed-central.md](crossed-central.md) §5. Thus the lifts are negated by σ with semilinear coefficient action, and

    q₀=1+λ² a₀+O(λ³),         Rg=g+λ²Z+O(λ³).

The second equality through the first digit follows from g perpendicular to movement and the zero opposition. Thus Z is additive. Unitarity gives no g entry, by comparing the norms of Rg and g in the coefficient of λ². The components on i,j are σ-negative in cube notation, since the power of λ is even. The reference point g/λ² is rational over K and has first Kummer a₀g+Z. Applying (1) with C=0 and (2), one of the two internal components is zero, and the other belongs to Y.

Let δ be the middle of the marked cocycle. This is a character since the local top is perpendicular to movement. We may choose it in Y. Indeed on the kernel of A the line group is central and its action is read by the alternating compressed plane part of the normalized second digit, as in [central.md](central.md) §1. An alternating two by two matrix is determined by its value on g. Thus the central reading on this subgroup is a fixed multiple of the u entry of Z, hence a restriction from Y. On the center the marked middle is a fixed multiple of this reading. The remaining discrepancy on K is a multiple of A, adjustable by a top coboundary.

More precisely the center on K′=K(∛x) vanishes when both depths are at least eight, and is ramified nontrivial when the smaller depth is four. In [wild-short.md](wild-short.md) before §1 the center there is the product of V(α),V(γ),V(αγ) with

    α³=x/y,      γ³=(y−1)/(x−1),        V(t)=(1−ζt)/(1−ζ²t).

The argument apart from the shallowest has depth at least 8/3. Its V term is one to depth greater than three, and the product argument has the same property. At depth four the shallowest argument gives a class of exact integral depth seven in K′ because v_{K′}(λ)=3. This grade is below nine and prime to three, and so cannot be a cube or unramified. This proves the assertion and shows why the possible Y correction should be kept.

## 3. Actual comparison and a coupled place

For C=A or −A, take the first-kernel points g/λ and Bg/λ on the mixed and scalar sides as in crossed-central.md §6, where B is the actual plane gluing. Write q_C for the scalar action. Their three-letter Kummers are

    P₃=(q_C R−1)g/λ,       E₃=(q_C−1)Bg/λ.

Thus the top is the correct nonzero multiple of gA. Scale the marking accordingly. Through the second letter the only discrepancy from the common scalar action is λZ. The scalar component on g has no named middle. We must make the second mixed middle equal δ and the second planes match under B.

For C=A the two internal conditions in (1) are V⁻ and ⟨A⟩⊕Y. Add λ times a mixed first Kummer equal to δe−Z since both internal axes contain Y. For C=−A the two internal conditions are V⁻ and V⁺. Use the V⁻ axis to attain any required Y change in the middle, since it has nonzero middle projection. The remaining second plane discrepancy lies in Y on each coordinate through B. Correct it by λ times scalar first Kummers since Y⊂S_{−A}. All these are actual local divisions.

By (5)–(6) of crossed-central.md §6 this gives the graph Kummer with the required top and middle. The residual bottom after subtraction is a pair of characters. Project by σ to the descended part, which selects V⁺ in cube notation on the bottom. For C=A these characters are supplied by the two embedded scalar Kummers. For C=−A the mixed plane projection of (1) is the whole positive plane on that part, since g and one of the internal axes have V⁺. Thus adding λ² times mixed first Kummers supplies both bottom characters, by the same formula (6). Such changes leave the previous two letters fixed. This proves the actual comparison over K and by sign descent over Q₃ on each coefficient. In particular X(Q₃) is nonempty.

For either C the pure middle in (1) is the intersection of the two internal conditions, which contains no A. Therefore τ is not pure at this place. This proves the coupled hypothesis of [rotation-general.md](rotation-general.md). Under its global hypotheses and the local criterion of [tame.md](tame.md) at all noncentral tame collisions, its single-twist argument gives X(Q) nonempty. The use of Schinzel in this consequence is explicit.

## 4. Cubic filler retaining a ramified center

Write D′=Q₃(∛x), K′=D′(ζ). Take C=0 in these completions. The scalar first condition S_0(K′) is contained in the third unit step and contains the seventh step, using integral valuations on K′. This is exactly the proof in crossed-central.md §7, since the λ-depth of a uniformizer is 1/3. In particular the positive part of S_0 has dimension at most two. Indeed S_0 has dimension four and contains [ζ],N from K, both negative and still independent since the only killed line is A.

The mixed first condition is three direct copies of S_0. The two internal columns follow as before, now with all gaps cubes. For the outer column the duplication argument in §1 applies also over K′. Move the smaller scalar factor to the deeper pair by T↦1−T. For T nonintegral use 1/T first, a transformation preserving the equation up to a cube and the first class up to sign. For depth greater than three in the small disk the first class is zero. All remaining points have small-factor depth at most three, so the loss against the deeper gap is harmless. This proves the first-space assertion.

The only difficult comparison is at lower depth four. We give details to avoid assuming the unramified hypothesis in wild-short.md. Over K′ the marking can be taken with top and bottom zero and middle a multiple of the unramified or ramified central character d, by the central calculation of wild-short.md §1, whose cohomological part does not use unramifiedness. Here d has integral depth seven by §2, and by the proof there it comes from Y. Since Y⊂⟨[ζ],N⟩, we can use scalar first orders at C=0 supplied by T=−ζ and the small solutions of T(T−1)=z³ for z=λ and λ³. Use their differences to realize d. In detail, T=−ζ has the desired [ζ] reading up to sign, z=λ³ supplies a zero reference, and z=λ supplies a nonzero unramified reading. All individual factor classes lie in ⟨[ζ],N⟩. These classes belong to the seventh step over K′: d spans Y and is of depth seven, Y is independent of N by anti-duality against the valuation A, and N stays unramified.

Use the same scalar order in the two internal disks, with the signs so that the mixed first vector is e d. We claim that the second plane belongs to S_0(K′) on both coordinates. Put M=K′(∛Y,∛N) with the notation denoting adjoining roots of representatives. On G_M the individual factor and edge readings are zero. The second terms in the cochain formula are therefore the V terms of wild-short.md §2. Within the chosen pair the two-letter calculation is identical on the two disks with the same scalar parameter. Their common contribution is supported on e, by the two-label identity on differences of sections, and so drops out of the plane. Every ordered term from a member of that pair to an external label has argument of λ-depth at least 4/3. Its V value is one to λ-depth at least 7/3. The reverse order has the same bound on differences by the two-label identity. Between the two external labels the inverse argument has λ-depth at least 4/3, and the common constant at infinity cancels. Thus the second plane characters on G_M are represented by units one to at least λ-depth 7/3.

These characters already come from the seventh unit step on K′. Here is the restriction check. The extension M/K′ has ramification degree three, with last upper break two, by the depth-seven calculation and the unramified factor. Any class outside the seventh step over K′ has break at least four: the sixth grade vanishes by the cube map, and lower nonzero grades d₀ give 9−d₀ while nonunit classes have break nine. The latter follows by taking as uniformizer the cube root of a class representative of valuation one and computing its distance to its ζ translate. As in deep-pair.md §5 the lower break after restriction to M is at least 2+3(4−2)=8. But λ-depth at least 7/3 over M gives break at most 3·9−7·3=6, a contradiction. This proves the claim. The membership of e d and the second plane is unchanged in adapted Tate coordinates since changes add multiples of d. The graph lift with top zero, middle d and that second plane as bottom up to the gluing now gives the required comparison by the scalar embeddings, exactly as in crossed-central.md §7. It descends to D′. Thus no degree-nine local extension is required here.

## 5. One residual scalar test for the weaker prime hypothesis

The following is a reduction, with the last step open. Take working degree sixteen over k₁ and at each of its two places above three take one Q₃, one D′ and two K′ summands. Use C=A at the first Q₃, C=−A at the other, and C=0 elsewhere above three. Denote the first scalar condition downstairs by D. The two Q₃ places have respectively

    D=V⁺,  L=g⟨A⟩ ⊕ i₀⟨A⟩,      dim D=2, dim L=2,
    D=⟨A⟩, L=g V⁺ ⊕ i₁ V⁺,       dim D=1, dim L=4,

where i₀,i₁ are the internal directions with a nonzero positive component. The directions and labels at the two places are individually oriented, and the movement diagonals are perpendicular. Both internal surviving summands are coupled with the corresponding u direction. At both places τ is not pure. At the D′ places write l for the common positive dimension on the scalar. The anti-dual Y condition gives zero old contribution for the possible central term against τ on each Q₃, exactly as in crossed-central.md §8, now using (2). At D′ and K′ both r and τ are zero.

After the archimedean cancellations, the global kernels and the other split tame choices of two-sign-criterion.md, the indices are

    (0,−1)+(3,6)+(2l,6l)−(4,12)=(2l−1,6l−7).

Add 4−2l good primes of signs χ=ν negative and one prime of signs χ negative, ν positive, with the ramified scalar and pure involution data of that note. This gives (2,4).

For clarity, the mixed first group can still be selected even though the first Q₃ has a plane defect of dimension two. Write E₀,T,Π,Hν,Hχ,R as in two-sign-criterion.md §5. Let G be the middle projection with plane restricted to D². The only missing plane directions in D² are both copies of [2] at the first Q₃. Both copies at the second Q₃ project outside D². Choose Hν/R the graph of a map from the full scalar space modulo D to D/R, sending the [2] coordinate at the second Q₃ to the [2] coordinate at the first, and all others to zero, taking local splittings. Thus neither copy of the extra direction at the second Q₃ is possible in a first mixed group with plane in the two copies of Hν. There are no restrictions on matrix planes Mr. In particular the map is allowed even with the two distinct local orientations: the unavailable coordinate at the first site is missing on the **whole** plane.

Let G′ be G enlarged by the entire second Q₃ middle. In the notation e₀=dim E₀ and a=dim(Π+D²)/D² put g′=dim G′/E₀. Then dim T=e₀+g′+a−2. Indeed this is the usual equality at all the other sites, and the entire second Q₃ middle is in G′. The first Q₃ has a defect but no extra plane projection. The dimension of the mixed first local sum is e₀+2dim D+a−2. Choose Hχ as in two-sign-criterion.md §5 with the lift of G′/E₀ containing τ, one direct pure b₀ supported at a fresh site, and a complement to T annihilated by one private additive μ. The resulting dimension is

    g′+1+dim V−dim T−1 = dim V−e₀−a+2

as required by the indices. Here V denotes the ordinary local middle sum. The surviving planes are exactly the matrix planes, since the second Q₃ extras are already excluded and all other sites use the two projection inclusions. The middle costs of the matrices have rank two, supplied by the perpendicular diagonal movements. The first mixed groups are therefore of dimensions five and one, the latter generated by the pure μ. Every additional middle test annihilates G. For the diagonal symmetric row S the trial of two-sign-criterion.md §6 applies: at both Q₃ places δ lies in Y and the required Y middle is available with scalar-dual plane by (1)–(2), either pure or with a Y component. This is the same correction as in §3, over K before descent.

The obstruction is a **pure last-plane** test. In middlelocal:test its plane must kill Π and all matrix planes Mr. It need not annihilate the two copies of Hν. Thus both [2] readings at the first Q₃ still need to be settled. An ordered α as in C23/nu.md settles one of them through middleaxis:ordered. Choose β independent and locally zero at the first Q₃. Its third scalar discrepancy there has one remaining [2] coefficient. Nothing in this calculation proves that coefficient vanishes. This is why §3 invokes the two ordered points of rotation-general.md and the extra prime hypothesis.
