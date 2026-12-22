# C07. Direct lift at γ=0 for the remaining conductor-three case

## 1. Scope

Use the hypotheses and conventions of [result.md](result.md) §§2,4, including the geometric implication of reversebridge, the local CM calculations, isogeny duality, 3-primary Sha finiteness and the prime estimates of the draft. Use also the simultaneous estimate of notes/reverse-twonorm.md §§1–3 with the fixed fields specified below. This argument makes **no additional Schinzel assumption**. The analytic inputs of that note and its references are taken as hypotheses here.

Let d=−2, U=−9, h=0, u and U independent over Q, w≠0, in the reversed frame. Assume local solubility. Suppose

* v₃(u)=2 mod 3 and w₃ is ramified;
* at **every** q≠3 ramifying w one has u=w or u=−w in one local split component.

Then the following construction gives a rational point. The last condition excludes the other possibility u=−U from result.md §4.3, including the possibility u=U=0 there. No hypothesis on the unramified primes of w is required.

The idea is to use the local γ=0 option globally and to solve the lower equation on **one CM elliptic factor** before mapping to the branch. This avoids a need for all the sign classes of the branch to be Kummer. A fixed ratio of two relative linear factors records the changing first-division offsets. The auxiliary correction to that ratio exists by alternation on w. The construction uses [C08/result.md](../C08/result.md) §1 and the local scaling and prime prescriptions of [C06/fixed.md](../C06/fixed.md), in a different orientation.

Take k imaginary quadratic with sole completion Q₃(ζ) above three, split at the ramified primes of w off three, and with all other originally small bad completions containing ζ. This is possible by weak approximation for the quadratic square class, retaining k≠Q(ζ) by one additional local condition. Thus K=k(ζ) remains quadratic, with j²=−3 and ζ=(−1+j)/2. Write L/k for the cyclic field of w. All the required character independences persist by restriction. Constants of prime-to-three degree descent and the implication back to Q are as in the cited draft.

## 2. The two norms and the branch lift

Choose D∈K of norm one and class w, possible by taking a quotient by its conjugate and using that the class is anti-invariant. Use DD̄=1. For s,d′∈K put

    B=s³,     A=D(d′)³,     H=Im A,     R=Im(B Ā),
    G_i=Im(ζ^i s),      G=Im B=−12G₀G₁G₂,
    M=[GHR],    T=M−u,    M₀=M+U,    c=[H/R],    γ=0.

Here Im extracts the j coefficient. The parametrization of C08 gives the paired points before negation with ratios

    h₊=BH/R,      h̄₊,       1+h₊=AG/R.

Their classes are both c and their CM labels are M±w. Use the negative conjugate for the second point. In particular the ordered tangent ratios have classes c,−c. We can take the actual first point on the literal model DGHR with coordinates (h₊,1,−1−h₊;−s d′/R), and the second by the prescribed conjugation and negation.

For the analytic step write s=v d′. Then ignoring a cube N(d′)³ in R the two independent norm forms are H(d′) and Im(D̄ v³), both with root field L. The three G_i are scalar linear forms in v d′. Thus notes/reverse-twonorm.md applies with the second input conjugated. Work with the displayed actual forms when fixing the local points and their first roots. Scaling d′ or s by a k-scalar changes H,R,G only by cubes and preserves the ratios.

On the paired points take the first roots

    s C,       1/(s̄ C),       C³=H/R.

Their product is s/s̄. One may choose the lift of the involution to K(C) fixing C, so that the conjugate of the first root is the inverse of the second. Write k_* for the sum of the two actual second entries in reversebridge:axiscochains with these choices. Then dk_*=w∪c. Use the convention of reverselower:offsets in which multiplying the first root by ζ adds the kernel generator to the first division. Put

    b=−[G₁/G₂],          p⁰=−k_*−wc−b,         dp⁰=c∪w,          (1)

where wc denotes pointwise multiplication. Use b₀=b+e and p=p⁰−e for a global sign character e to be found.

Write X_e,Y_e for the sign and ordinary scalar Selmer spaces for E(−c) and its sign twist (the subscript e stands for the elliptic curve and is unrelated to the correction). Write X₀,Y₀ for the omitted model with label M₀ and X,Y for the companion pair at T. All these symbols will also denote local spaces with subscripts v. In the CM normalization of result.md §2, the displacement

    w R₀ + p T_E           on E(−c)^χ[3]                          (2)

is a cocycle because of (1). Its image by the first summand of h_D^χ there is precisely −w L₁+p e₁. Thus an **actual** ternary boundary in (2), an actual sign first boundary b₀ on the omitted model and an actual companion Kummer class c give all the required compatibility. Indeed the branch top is z=(−w,0), the other lower entry is zero, the omitted top is zero and b₀+p+k_*+wc=0. The normalization can also be read from the formula in result.md §2 by taking γ=η=0, a=−w, b there zero, p₊=p and p₋=0.

Whenever w∈Y_{e,v}, the p giving local ternary boundaries (2) form an affine coset of X_{e,v}, in the sense of cochain differences modulo coboundaries. This is the usual isogeny Kummer sequence with fixed first cocycle. The problem at v is to choose e_v with

    p⁰−e_v in that coset,          b+e_v ∈ X_{0,v}.               (3)

These constraints are independent of the local choice of C in (1). Indeed a shift by ζ^i changes the two first roots by i,−i and changes k_* by −iw as in reverselower:offsets. The change in the CM coordinates of (2) is p↦p+iw, since the twist −c uses C⁻¹ and ρ=1−λ modulo λ². Equivalently one may use the branch reindexing in reverselower:obstruction, restricted to the first isogeny summand. A common change of the model identification does not change k_* since γ=0. Thus the coset for e_v is unchanged. All local prescriptions persist in sufficiently small neighborhoods by continuity of the finite division data.

## 3. A useful calculation at good places

Use a fixed exceptional set containing all small primes, 2 and 3, the supports and bad primes of all constants, norm forms and fields, and the prescribed completions of §1. At a good place where w=0 the coefficient D can be absorbed by a norm-one cube root in d′. For split places use S=s₁/s₂ and V=(D^{1/3}d′)₁/(D^{1/3}d′)₂. In the following simple zeros the remaining factors are units.

* At H, V is near 1, S avoids μ₃, c=M and both paired ratios before negation approach zero. At R, S/V is near 1, V avoids μ₃, c=−M and both ratios approach infinity. These statements on classes follow from R≡AG at H with A a scalar cube, or from B/A a scalar cube at R. When w=0, the two twists agree. The two points before negation approach the same flex modulo three. More precisely on a ramified twist this follows by good reduction after adjoining the twisting cube root and divisibility of the formal group away from three. Therefore k_* is on the line of M regardless of first-division offsets. When M is ramified the sign line X_e is also the line of M. For u=0 locally this gives (3) whenever b+e is zero, or lies on the common line of T=c up to sign and M₀ when U=0.
* At a zero of G_i one has S close to ζ^i. Here B is a scalar cube modulo the prime, R≡−BH, c=0 and both paired ratios approach −1. Their points are locally zero modulo three, using the same formal group argument at the origin. The first roots adapted to zero lower entries are the roots near −1. The two selected first roots in (1) therefore have offsets with sum i since their product is s/s̄. Their contributions to k_* sum to iM modulo unramified classes, even if w is nonzero unramified, since the CM labels are M+w and M−w. This uses exactly the root change rule of reverselower:offsets. For G_i of arbitrary order this means the ramification of k_* is i times that of G_i. Thus (1) makes p⁰ unramified. At G₀ one has b=0 since G₁/G₂≡−1 there. At inert G₁,G₂ with a simple zero, X₀ is the full sign group, and the scalar sign condition X_e is unramified. In all three cases an unramified e, zero at a split G₀, suffices in (3).
* With all factors units, all entries can be taken unramified. The same applies for a single order-three zero at an inert good place with w=0, since all three labels are then unramified and the scalar sign groups are unramified.

For the second calculation an inert place can first be extended by K and the calculation then descended by transfer. The product s/s̄ detects the offset with the same sign in the two components under the sign conventions of reversebridge. The choice of adapted roots at −1 is normalized at the identity, as in C06/fixed.md §5. Taking different roots for C only changes the multiple of the unramified w. If w≠0 at a good prime, normalize s,d′ separately to be primitive over the base field. Since H and R are constant multiples of norms from L, their valuations are multiples of three. If a G_i vanishes then s is a unit on both components, H is a unit by irreducibility modulo this prime, and R is a unit too. Consequently the second calculation applies literally. If no G_i vanishes, all scalar twists are unramified and the paired points have unramified division data. In particular **w is always in Y_e there and p⁰ gives a local ternary boundary**. This last assertion uses X_e unramified and the fact that unramified p differences suffice at good reduction. It holds even for preliminary global parameters with no prime-value restrictions.

Here are two pieces of local freedom used below at large split primes with w=0.

* At H the three unit classes [G_i] can be set arbitrarily before prescribing a simple zero of any given ramified class c. Indeed the three linear forms in s have sum zero and identify the two-dimensional input with this plane. For specified residue classes the resulting diagonal cubic has a point away from all the finitely many forbidden directions by the Hasse bound. Fix s first and then vary d′ transversely. The same argument applies to R when required.
* At G_i take S very near ζ^i. First H can have any specified unit class by varying d′, using the residue difference of two cubes and the Hasse bound. Then tune G_i transversely to prescribe any ramified T. At G₀ the class [G₀] for fixed T can thus be varied freely. Indeed [R]=[H], [G]=[G₀]+[−12]+2[G₁], and M=[G]−[H]. At G₁ one can similarly impose [G₁/G₂]=M₀. In this case [G]−[G₁/G₂]=[−12], using G₀≡−G₂, so it suffices to set [H]=[−12]+U.

## 4. Choosing the fixed correction η by alternation

At the sole place over three take c=0, and choose M rational of valuation two modulo three so T=M−u is a nonzero rational unit class. Then M₀=M+U has valuation one. In the split completion Q₃(ζ) the CM spaces are

    X_e=Y_e=anti-invariant plane over Q₃,
    X₀=Y₀=rational plane over Q₃,
    X=Y=span of the rational unit line and the unramified ordinary line.

Indeed this follows from the two eigenspaces and the Q₃ table of result.md §4.1, by restriction and transfer. In particular X_e and X₀ are complementary. The class w is in Y_e and is excluded from both Y₀ and Y by ramification. Take the two ratios before negation arbitrarily near −1 with [1+h]=M±w. They have class zero. These points are attainable by C08 §1. In that inverse parametrization, since B is a cube, we may choose s/s̄ near 1. Thus b=0. Conditions (3) have a solution η_v at this place by complementarity.

At split q≠3 ramifying w take M=0, T=−u, M₀=U and c=w in one component using a ratio near zero and the other near infinity, both of class c before negation. They have labels w,−w and are attainable by the same inverse. Now c and T generate the same ramified line by hypothesis. Thus w is in Y_e, c in X, and X_e is the ramified line of c while X₀ is the unramified line. Again choose η_v by (3). At every other initially prescribed place use M=c=0 and ratios near −1, with [1+h]=±w and s/s̄ sufficiently near 1 to have b=0. The paired curves, branch scalar and omitted axis have unramified labels. Thus w∈Y_e, c∈X and (3) holds with η_v=0. This also works at primes dividing u. All the choices can be made off the finitely many vanishing loci, keeping the same labels and points modulo three. At split old places there is no requirement to choose a particular point in a given flex neighborhood since (3) is solved after the choices. At nonsplit old places away from three use unramifiedness or restriction and transfer.

There is one compatibility needed for globalizing these η_v, namely

    Σ_{v old} inv_v(w_v∪η_v)=0.                                  (4)

To prove it first choose arbitrary global s,d′ close to these data by weak approximation. One can ensure c≠0 by using a further good simple H-zero splitting K and L, where w vanishes. No prime-value input is used for this preliminary comparison. The ordinary class w satisfies its scalar E(−c) Kummer condition everywhere. At new places with w_v nonzero this follows from §3. Thus the cocycle (2) with p=p⁰ is a global ternary lift of w. Pair it with itself by the Weil pairing and sum local invariants. At each place subtract a local ternary boundary with the same first cocycle. The Kummer terms pair to zero by isotropy, and the differences pair to zero among themselves since they are on the same kernel line. The cross terms agree, giving twice the pairing of w with the difference, up to a common nonzero factor. The new terms vanish by §3 or w_v=0. At old places the differences may be taken to be η_v by (3). This proves (4). The argument applies equally to the selected local root choices, by the independence verified after (3).

Choose a global sign class η with these old localizations, supported elsewhere at a single new large split prime t, ramified there, with u,U,w zero at t. To see this, use a principal generator with the required local classes and unit outside the old set and t by the ordinary ray-prime construction of reverseupper. The ray fixes the reading of w at t to zero by (4), since its coefficient there has valuation one. It fixes the quadratic sign to split as well. All places where the prescriptions might contribute a nontrivial value are split in K, and k has no real places. The inverted sign extension for u,U has abelianization just the quadratic sign, by independence and the inversion action. Therefore both additional readings may be set to zero. This also follows from Chebotarev on the compositum with the ray field.

Use type H at t with c=T=M₀=η, G₁/G₂ locally a cube. Then (3) holds. At a further split type H prime take u=U=w=0, η nonzero unramified and [G₁/G₂]=η, so b+η=0. This excludes η from the three scalar sign conditions at that site. The prime is possible by the private ramification of η. Include two more split type G₀ sites with η=w=0 and independent rows on u,U. They exclude every nonzero combination of u,U from X and X₀. Include a split type H site with η=w=u=0 and U nonzero, so X_e excludes U there. At this site use [G₁/G₂]=0, as at all subsequent H sites. Since u has nonzero valuation at three and X_e there is the anti-invariant plane, the entire constant span of u,U is now excluded from X_e. These choices preserve (3) with e=η.

## 5. The fixed scalar spaces

At subsequent private and cutting sites always take w=u=η=0 unless otherwise specified. For every new generator require zero localizations at the earlier sites. For every new supporting place require all earlier protected generators zero. The available ramified line is prescribed after the generator is known. Since the places in use are large and split, the choices in §3 apply throughout.

Use four private common sign generators δ₁,…,δ₄ at type H with U=0, as in reverseupper:probes. At the first three primes take also single-prime ordinary characters ψ₁,ψ₂,ψ₃ ramified there alone with zero earlier restrictions. Their ramified lines coincide with the corresponding sign lines by reciprocity. Take c=T=M₀ on this common line. Write Δ for the span of the four δ's and P for that of the three ψ's. Choose [G₁/G₂]=0 locally and [G] pairing nontrivially with ψ₁ at the first of these sites. This is possible because the three G_i classes can be set arbitrarily at H. Here and below include the finite support of −12 among the old exceptions.

Add sign generators δ₀,δ_T, each at a type G₀ with U nonzero. Take M₀=δ₀ at the first and T=δ_T at the second. Thus each belongs to just the indicated sign condition. The choices of U are possible since it is independent of u and all previous private supports.

Use four further ordinary characters. Each is ramified on a fresh pair of places, where U is nonzero, the other protected classes vanish and u=w=η=0. One can take two primes with the same nonzero reading of U and identical readings on the relaxed sign classes of the earlier set, then use opposite inertia in the localization theorem of reverseupper. This supplies a character zero at all earlier places. Its unramified parts at the new places need not be prescribed. In the following instructions all G₀ sites have b=0 and all H sites have [G₁/G₂]=0.

* ψ₀₁ is supported on H and G₀ with M₀=ψ₀₁. At H use c=T=ψ₀₁−U. Its old sum of pairings with c is nonzero by this single H site.
* ψ₀₂ is supported at two G₀ sites with M₀=ψ₀₂. Set the old pairing sum with G₀ to be nonzero by the freedom of §3.
* ψ_T₁ is supported at G₁ and G₀ with T=ψ_T₁. At G₁ put [G₁/G₂]=M₀ by the choice of H in §3. Thus b=−M₀ and (3) holds since p⁰ is unramified. Its old pairing sum with G₁/G₂ is nonzero by the single contribution of U at this site.
* ψ_T₂ is supported at two G₀ sites with T=ψ_T₂. Set the old pairing sum with G₀ to be nonzero as for ψ₀₂.

Each ordinary class is admitted only in the indicated pair, distinguished by ramification at G and the nonzero U. All these prescriptions preserve the paired upper conditions, w∈Y_e, c∈X and (3) with e=η. At a private site of Δ one may even take e=η+δ with any δ∈Δ. Indeed the change is along the common ramified line.

The desired spaces just before the terminal primes are

    X_e = Δ,                    Y_e = P + ⟨w⟩,
    X₀  = Δ + ⟨δ₀⟩,             Y₀  = P + ⟨ψ₀₁,ψ₀₂⟩,
    X   = Δ + ⟨δ_T⟩,            Y   = P + ⟨ψ_T₁,ψ_T₂⟩.             (5)

Their indices are all zero. Indeed the global and complex terms sum to −2, the sole place over three contributes 2 to every sign index, and the other prescribed changes use ramified lines at split places only. Each pair meets the span of the protected lists on each side in precisely its target, by the private tests, the three-adic exclusions of w, and the exclusions of η,u,U above. More explicitly the last three sign constants are first separated by the added tests of §4, where all later generators vanish, and each remaining unwanted private generator is excluded independently at its own site.

Reduce e first by fresh type H sites with all protected readings zero, including u,U,η,w. Set [G₁/G₂]=0. At an oversized pair each side admits a nonzero reading on the joint kernel of the protected list. Choose them simultaneously by the sign separation over K. The transverse-line switch of reverseupper then reduces both dimensions by one with no regrowth. Next reduce the other two pairs simultaneously using type G₀, keeping e unramified. On either side avoid at most two proper subspaces of readings. When one pair has reached target, its zero readings leave at most one forbidden ramified slope to prevent regrowth. The available slope of T=M₀ is arbitrary here. All the new sites preserve (3) with e=η+δ for every δ∈Δ. This proves (5).

## 6. Simultaneous terminal ranks

Use the terminal order

    H₁,H₂, R₁,R₂, G₀,G₁,G₂.

The first four are the two primes of each of the two norm forms, with no relation between their numbering and the three G_i. Require the first five split in K and the last two inert. All norm primes split L. To arrange the five quadratic products separately use one good large inert site with w=0 for each desired correction, requiring a zero of order three of that factor and the other factors units. At such sites the H and R cubics split after absorbing a cube root in their respective independent inputs, and each G_i is linear. One can arrange a single simple residue zero and vary it to order three by avoiding finitely many other directions. The other labels and all fixed comparisons are unramified there, since all units are cubes and the ramification orders are multiples of three. Such places can be added to the congruence set with no changes to (5). In particular there is no character requirement on the G_i for w.

On the first four primes prescribe an invertible 4 by 4 matrix of evaluations on Δ and zero readings on u,U,η,δ₀,δ_T. At G₀ prescribe zero on η,Δ and nonzero readings on both δ₀ and δ_T. Thus the old sign evaluation ranks are 4,5,5 on the three pairs respectively. These prescriptions are compatible with the norm products and the scalar rays. The independent sign extensions over K have inversion action and abelianization just the quadratic sign, also after adjoining L. They are disjoint over the signs from the ordinary abelian cubic extensions used for the opposite readings. Thus the checked quadratic products suffice on this side.

For a fixed old ordinary class ψ write h,r,g_i for its four-column pair sums and its three linear readings, meaning h=ψ(H₁)+ψ(H₂), r=ψ(R₁)+ψ(R₂), and g_i=ψ(G_i) at the corresponding prime. Each total is fixed by the negative old pairing against H,R,G_i respectively, by reciprocity in the same normalization (ignoring the cube in R). The following relations hold.

* On P one has h=r by the old local conditions on c. Denote this common functional by b_P. It is nonzero by the private H prescription for ψ₁, since R and G have the same class there. Also g₁=g₂ on P by the prescribed local cubes G₁/G₂. Set the readings on H₁,R₁ independent modulo b_P on P. Then P has rank three already on the first four columns.
* For ψ₀₁ one has h−r nonzero by its H site. For ψ_T₁ one has g₁−g₂ nonzero by its G₁ site. These give fourth independent rows for the indicated pairs.
* For ψ₀₂ and ψ_T₂ ensure h=r=0 and g₀ nonzero with g₁=g₂. More explicitly, at the two private G₀ sites for each of these characters choose H by §3 so that [G] lies on its prescribed ramified line, for instance equals the class of the character under the split identification. This is possible since [G]=M+[H] and H is free in the units. Then [H] and [R] have zero total pairings with that character, from the identity M=[G]−[H] there, the choice T or M₀ on the ramified line, and reciprocity with the fixed u,U. Keeping this choice, scale s by a unit at one site to make g₀ nonzero. Indeed this scales the three linear outputs by that unit and G by its cube. Choose the two individual H₁,R₁ readings on these two characters to be zero. Their first four entries are all zero. Thus ψ₀₂ gives the fifth row for Y₀. For Y, the ψ_T₂ row is independent of P by its vanishing on the first four entries and g₀ nonzero. The ψ_T₁ row is independent of all four by g₁−g₂.

Here the use of an old local class in a residue prescription means its fixed local restriction. These prescriptions are made when choosing those old sites, before the terminal search. The group of ordinary prescriptions modulo w is independent by private ramification. Over the common norm field L one can therefore take the first lift for each pair with all the stated individual ordinary readings, and take the second lift completing the prescribed full abelian product over L. The stated sums are exactly the compatibility on the restricted characters. The remaining ray data are taken as furnished by these lifts, as in C06/fixed.md §4. The sign requirements add no further abelian constraints. At the scalar linear outputs the ordinary values are simply those determined by their fixed rays. This uses a single application of the simultaneous two-norm estimate with fixed fields. New coordinates at any additional bad places may be taken of good unramified type.

The terminal numbers of sign and ordinary slots and the corresponding ranks are therefore

    pair       slots       ranks
    e          4,4         4,3
    0          5,7         5,5
    T          5,7         5,5.

Indeed c is ramified at the four norm primes and locally zero at the linear primes. T,M₀ ramify at all seven, and w and c continue to satisfy Y_e and X respectively. At a fresh linear prime the two components of s are units by disjointness of the linear outputs (and the same holds in the nonsplit algebra). At a fresh R-prime one may have e′=v(Nd′)>0. Then the actual R has order 1+3e′, and the two ratios have orders −1 and −1−3e′, so the common specialization at infinity still applies. At H the simple norm zero and the other unit outputs give the common specialization at zero. The split changes are switches to transverse ramified lines. At the inert linear changes the full sign group and zero ordinary group replace zero sign and unramified ordinary. Here a sign slot counts the old unramified sign reading which can cut a class or forbid new opposite ramification, and conversely for an ordinary slot. The usual reciprocity bound gives

    dim X_f ≤ dim X_pre − sign rank + ordinary slots − ordinary rank,

with the analogous bound interchanging the sides. It follows that

    X_e=⟨c⟩,    Y_e=⟨w⟩,    dim X₀≤2,    Y₀=0,    X=⟨T,c⟩,    Y=0.   (6)

Here c and T are independent by their fresh valuations. The retained lines on the e pair are forced by the displayed Kummer conditions and torsion.

## 7. The actual lower lifts

After choosing the parameter, take

    b₀=−[G₁/G₂]+η+δ,       p=p⁰−η−δ

where δ∈Δ is uniquely chosen to make b₀ zero at all four norm primes. This can be done since the three terms are unramified there and the sign matrix on Δ is invertible. At those primes k_* lies on the line of M as in §3, w is zero and c=±M. Thus (3) holds. At G₀ all three terms vanish. At the two inert G_i the omitted sign condition is full and the chosen ratio has cancelled the paired ramification in p⁰. At the old sites the choices were made to satisfy (3) for every δ∈Δ. All other sites have unramified conditions and data. Consequently (2) is a global ternary Selmer class, and b₀ belongs to X₀. The two classes M₀,b₀ in X₀ are independent by their valuations at the norm primes and at G₁.

For each of the three scalar pairs in (6) one sign line is torsion Kummer. Its two Sha kernels have dimensions of the same parity, by the square-order argument in result.md §1. In each pair one kernel is zero and the other has dimension at most one. Thus **both** kernels vanish in each pair. The full 3-primary Sha groups of the two e curves vanish, since the two isogenies compose to multiplication by three up to sign. Hence (2) is an actual global ternary boundary. Likewise b₀ and c are actual Kummer classes on the omitted axis and companion. Applying §2 gives the required simultaneous actual lower lifts, with no assertion that the other branch sign classes are Kummer. The geometric implication and degree-two descent yield a point over Q.

This argument uses the local second-division root convention of reverselower, the positivity and fixed-ray inputs of reverse-twonorm, and ordinary duality. In particular it does not require a distribution estimate for a cubic spin. The remaining obstruction to this specific construction is at the primes off three ramifying w where u=−U, since there γ=0 fails even the paired upper conditions.
