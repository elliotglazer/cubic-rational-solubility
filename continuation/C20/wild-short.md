# C20. Short proof of the point at three for central unramified lines

This replaces the local point calculation in [wild.md](wild.md) and [wild-general.md](wild-general.md), which remain as independent checks. It uses the cochain formula of paper/scalarkummer.tex. The idea is to realize a length-two Kummer lift of **one unramified row**, instead of testing the second evaluation separately on generators of all the other rows. The requisite lift is a specialization of Lemma scalarkummer:twin. We include the argument for arbitrary absolute ramification and either ordering of the pairs.

## Proposition

Take an ordered graph as in [multisection.md](multisection.md) with its H₃ marking, over a finite extension K of Q₃(ζ). Suppose all finite label differences are cubes in K and the line action over K is unramified. The latter action is necessarily central or trivial since all the movement characters vanish. Suppose also the labels can be written, after an affine coordinate change and **any** reordering, as

    0, b, 1, 1+b′,       v(b),v(b′) ≥ 3e,      e=v(λ).

Here v is the integral valuation and λ=ζ−ζ². Then the untwisted graph already has Kummer marking and X(K) is nonempty. The affine change has cube slope because the distance between the two chosen reference labels was a cube. Hence the Picard coefficient can be taken as one.

In particular for the configuration v(x−y)=0, v(x)=v(y)=−n with n≥3e and all differences cubes, the central unramified hypothesis is automatic by [wild-general.md](wild-general.md) §1. The proof there also works with v(x−y)>0, in which case the center is trivial. Indeed A−B then has depth 2n+v(x−y), so the two roots in [central.md](central.md) (1) can be chosen congruent to depth 2n+v(x−y)−2e, and all three ratios in that formula are one beyond depth 3e. For crossed pairs x near zero and y near one the hypothesis is automatic at v(x),v(y−1)≥6e. To see this put a=α, c=1/β in the same formula. Its representative simplifies modulo cubes to

    (1−ζac)/(1−ζ²ac) · (1−ζa)/(1−ζ²a) · (1−ζc)/(1−ζ²c).

Each is one in depth at least 3e. Interchanging the two labels within one named pair does not change the graph test.

## 1. Reduction to one lift

Let P be the mixed Picard Jacobian, A the graph, and q:P×E₁²→A the quotient. Use the literal branch basis of the named graph before reordering. The named middle is the residual vector h=(1,1,−1,−1). Over K, P[3] is constant. In the two-coordinate description of paper/scalarkummer.tex, Lemma scalarkummer:cochains, the bottom copy is P[λ] and λ identifies the top quotient with the bottom up to a fixed nonzero common factor. In these coordinates the bottom paired with the top via the Weil pairing is a nonzero multiple of the dot product. This follows from the first-kernel calculation in multisection.md §2, or directly from the branch evaluations.

Suppose the line action is nontrivial, as otherwise the conclusion follows at once. For some nonzero unramified cubic character l, the marking is cohomologous to q applied to (l·Q_h,0), where Q_h∈P[3](K) has top h. This is the central cocycle calculation in wild.md §1: q(Q_h,0) has nonzero middle and zero top in the graph, and the image of the central difference in A[λ] is the entire bottom. For (D,D′)∈q^†A(K), the three-Kummer of D has top perpendicular to h, since the pair cocycle takes values in ker q as there.

Every first Kummer component of P is a unit class. Indeed the four differences T−t_i at a nonbranch point over any finite extension have valuations divisible by three. For negative depth they are equal. In a pair disk the two positive depths are either equal, or the smaller is the pair depth, divisible by three. In each case use that their total sum is divisible by three. Norms and divisor moving give the assertion for P(K), using the rational infinity.

We will produce a three-Kummer class on P with top l h and with bottom on inertia supported on h. Subtract it from l·Q_h. The resulting class has zero top and its bottom is a character times h plus an unramified vector. Consequently it pairs trivially with the three-Kummer of D above: the h term by perpendicularity and the unramified term because all the top entries are units. The subtracted class itself pairs trivially by Kummer isotropy. Thus l·Q_h annihilates q^†A(K), and local duality and functoriality, exactly as in wild.md §1, prove the proposition.

## 2. Constructing the lift

Use the notation of Lemma scalarkummer:cochains. On inertia I all label characters vanish. At each point below the four linear-factor characters are also unramified, so on I the ordered-pair cochain D_ij is simply the class of

    V(ξ)=(1−ζξ)/(1−ζ²ξ),       ξ³=(T−t_i)/(t_j−t_i)

over the maximal unramified extension. Its class is independent of the chosen root since the companion root of 1−ξ³ also belongs there. Explicitly V(ζξ)/V(ξ) is a cube by the product of the three translates of 1−ξ. The bottom is minus the sum over j for each i, projected off constants. A unit one in depth 3e is a cube over that extension, by the separable residue equation from (1+λz)³. Over K the quotient at this depth is the unramified line, detected by the residue trace.

First suppose h is the actual pair partition, up to sign. Take u=1/T and use the Picard chart

    u=z³ ∏(1−t_i u).

Choose z of depth e and a reference z_* of depth 3e. The simple root at zero gives u of depths 3e and 9e respectively. We can prescribe any nonzero class [1−u] on the unramified line by varying the leading residue of z, since cubing is bijective in the residue field. In the linear-factor readings [T−t_i]=[1−t_i u]−[u], we have [u]=2[1−u]. The first difference is therefore a nonzero unramified multiple of h. Within a pair, ξ⁻¹ has depth at least 2e, so V(ξ) differs from its limiting value at infinity by a cube over the unramified extension. Between pairs ξ⁻¹ has depth at least e. Changing the first label within its pair changes ξ³ relatively by depth at least 3e, so roots can be chosen agreeing relatively to depth at least e. Since the determinant of V has depth e, the V classes then agree over the unramified extension. Thus the two bottom entries on each pair agree on I, giving precisely the required support.

Suppose instead h crosses the actual pairs. It is then a signed sum of their two difference vectors. We construct one lift on each with common first and common second coefficient. Use labels a,d of the chosen pair, put T=a+(d−a)u and solve

    u(u−1)=z³

near zero with the **same** z,z_* on both pairs, again of depths e and 3e. These values give Picard points since the two external factors agree with their values at a to relative depth at least 6e, and all label differences are cubes. The first difference is [1−u] times the pair vector up to the common choice of orientation. On I the only noncancelling D terms are those internal to this pair, as follows.

* From a to an external label, ξ has depth ≥2e, so V is one in depth ≥3e. From d to an external label, ξ has depth ≥e and changes relatively to depth ≥e, so the two V values agree relatively to depth ≥3e.
* From an external label to the chosen pair, ξ³ is one to depth ≥3e and changes to depth ≥6e. Take roots one in depth e and agreeing to depth ≥4e. The two denominators 1−ζξ and 1−ζ²ξ may both be made of depth e: at exact cubic depth 3e all three linear factors have that depth e and at greater depth use the root closest to one. The two V values then agree relatively to depth ≥3e by the determinant formula.
* Between external labels ξ has negative depth, changing relatively to depth ≥4e, so the same conclusion follows again by the determinant.

The internal terms are identical for the two pairs since ξ³ is u or 1−u respectively. Their sum in the difference vanishes on I. Indeed on the affine line punctured at 0,1 the cochain D₁₂+D₂₁+a₁a₂ is a character by its differential. Its geometric part is a combination of the two linear-factor characters by Kummer theory, and these vanish on I at both points. This proves the vanishing after subtracting the sections. Thus the bottom on I is the same character times the pair vector in each construction. Taking the indicated signed sum gives support on h. Rescaling by a nonzero element of F₃ gives the desired l exactly.

This proves the lift and the local result. The only inputs from the two-pair computation are the cochain formula and the unramified test rows of scalarkummer:twin. There is no requirement that the residue degree exceed one or that the two depths coincide. No assertion is made here for noncentral unramified line action.
