# C20. Noncentral unramified movement over Q₃

This local theorem uses the graph of [multisection.md](multisection.md) and the two-pair lift of paper/scalarkummer.tex. A second family of arithmetic examples follows. It was suggested by C13 §12 of [quartic.md](../C13/quartic.md).

## 1. Setup and assertion

Let D=Q₃, K=D(ζ), λ=ζ−ζ² and v(λ)=1. Take an ordered graph over K as in multisection.md and a cubic X over D giving that graph over K after an allowed scalar twist. Assume that the line action over D is unramified with noncentral image of order three in the named H₃. In particular the three graded pieces of the first kernel of the graph are trivial G_D-modules, even though the two extension steps are nontrivial. Assume the named pairs, after an affine change and possible reordering within or between pairs, are

    0, b, 1, 1+b′,      v(b),v(b′)≥3 multiples of three.

Assume all finite label differences and the Picard coefficient in these coordinates are cubes over the maximal unramified extension of K, with the normalized scalar curve E₁ given by z³=u(u−1). Then **X(D) is nonempty**. More precisely the unramified marking over K belongs to the first Kummer image of the normalized graph.

The condition on D is important in the argument: it gives a full two-dimensional space of additive characters from one scalar first Kummer image. This proof makes no such assertion over arbitrary larger base fields. No assumption on Sha is used.

## 2. The additive characters and the graph filtration

Write A for the graph, P for the Picard Jacobian, S=P×E₁², and q:S→A and f:A→S for the isogenies of multisection.md, with fq=[−3]=[λ²]. Write M=A[λ] with its three layers, bottom U, middle H and top V of dimensions 2,1,2. Use the letter H also for the one-dimensional quotient in the picture

    0 ⊂ U ⊂ M₁ ⊂ M,      M₁/U=H,     M/M₁=V.

Let l be a nonzero unramified character to F₃. The extension from the top to the middle is a nonzero linear form on V times l. Thus in M/U every middle cocycle which is a multiple of l is a coboundary. These assertions follow from multisection.md §4 since the movement is nonzero.

Over K the scalar E₁ first Kummer image contains **all** the restriction of H¹(D,F₃) to H¹(K,F₃). In cube classes these are exactly the anti-invariants for conjugation, since the identification μ₃≅F₃ changes sign. They are spanned by [ζ] and the unramified line. To see this, the valuation quotient for K is invariant, unit residues are cubes, the first two successive principal-unit grades have dimensions one and signs −,+, and the third has dimension one with sign −; the fourth vanishes by logarithms. The classes [ζ] and an unramified generator in the third grade are obtained on z³=u(u−1) respectively from u=−ζ and from a small root at z=λ, using the evaluation u and subtracting infinity. The first value has u(u−1)=−1. The second has [u]=−[1−u] and v(u)=3. These give the scalar assertion, and equality also follows by the local index. The scalar model is the reference Fermat curve with its given deck, as in the project.

We record the graph maps on cocycles. Use the lattice identification of multisection.md §2, so f on Tate modules is

    (w,m,v₀) ↦ (λm e+v₀, Bv₀+λ²w)

for the middle lift e and gluing B. Here B may include a permitted phase. Over K, E₁[3] is rational and P[3] is unramified by the hypotheses and Lemma scalarkummer:cochains. The image of the displayed map modulo λ² is ker q⊂S[3], exactly the pairs with first Picard letter in the plane, the elliptic first letter matching through B, and the second plane letters matching through B. The middle of the second letter is unrestricted. We use the convention that λ identifies first with second. These statements are in Tate coordinates; in particular the matching includes the effect of the first-order part of B on the tops.

If (D₁,D₂)∈S(K) has a three-Kummer cocycle with values in this subgroup it lifts to A(K) under f. Indeed a λ²-division point of the pair then maps by q to a K-rational point. Conversely for any x∈A(K) the λ²-Kummer of f(x) is computed by applying f to a λ²-Kummer of x. Its top on P equals the V-coordinate of the first Kummer of x. If this top is zero and the pair of λ²-cocycles was obtained by taking (D₁,D₂)=λ(D₀,D₀′), its second middle entry is the middle first entry of D₀, modulo multiples of l. Indeed the two possible representatives differ by a coboundary on S[3], and all such coboundaries are unramified with zero top. Equivalently these identities follow by taking a λ²-division of x and applying the displayed lattice formula modulo λ².

## 3. Lifting the top

Every top character of the form l·v for v∈V occurs on a first Kummer of A over K.

For the Picard point D₁ take a sum of the two pair-difference lifts in paper/scalarkummer.tex, Lemma scalarkummer:twin (1), with top l·v. Its second coordinate on inertia is the same scalar second character on both pair axes times the vector v, with zero middle. For the two scalar factors take the corresponding lifts with top l·Bv, using the reduction of B. The second coordinates then match on inertia. This usage of the lemma is invariant under the change from its sum-zero evaluation coordinates to Tate coordinates. In fact on inertia the top vanishes and the bottom identification is induced by the same λ operator, so the same matrix acts on the top and on the bottom individually. A term added to the bottom as a linear function of the top vanishes on inertia. The two actual pairs are the named ones here.

On all of G_K the plane discrepancies of the second coordinates are characters. The differential of the second coordinate is the first digit applied to the top, in cochain form, and the plane block of the first digit is zero on the Picard plane by the graph condition. It vanishes also on E₁. The first letters match by construction. Thus the discrepancies are unramified characters. Each can be removed by adding λ times a scalar point to D₂, since l is scalar Kummer. The complete pair now has its λ²-Kummer in ker q and the preceding lifting statement proves the claim.

One can also obtain the test lifts of Lemma scalarkummer:twin directly as in [wild-short.md](wild-short.md) §2: use T=a+(d−a)u on the chosen pair, with u of depth three and nine in the scalar equation with coefficient C′ equal to the product of the gap squared, the Picard coefficient and the two external differences at a, after a cube change. Here C′ is unramified and may be taken one to depth three. Solve at the same prescribed ordinate with coefficient C′. The two resulting u values compared with coefficient one differ relatively in depth at least three. Over the unramified extension the curves identify by scaling the ordinate by a unit one to depth one. The corresponding points differ in formal depth two, hence are divisible by three there as in the cited lemma.

## 4. Middle and bottom corrections

To obtain a middle correction, choose the normalized coefficient c one to depth three. Set T=−1+λδ. The equation

    c T(T−b)(T−1)(T−1−b′)=1

after subtraction and division by λ² has simple residue roots δ=±1. Indeed T(T−1)=−1+λ²(δ²−1+λδ), and the left side equals (T(T−1))² modulo λ³ as a polynomial in δ. This gives an actual Picard point. For its difference D₀ from infinity the two plane entries are unramified since each pair ratio differs from one to depth ≥3. The middle entry has a nonzero first unit grade: it is the class of (T/(T−1))² up to third-grade errors. It therefore has a nonzero component in the anti-invariant quotient modulo the unramified line.

Take D₀′ on the two scalar curves with first letters matching the two plane entries of D₀ through B. These exist by §2. Then λ(D₀,D₀′) has λ²-Kummer in ker q. Its lift to A(K) gives a first Kummer with zero top and the desired nonzero depth-one middle component, modulo unramified characters.

Here is the sign bookkeeping completing the argument. Let Γ=Gal(K/D), acting on H¹(K,M) via the cubic. The first Kummer image is Γ-stable since the deck difference λ changes only by sign, and replacing the geometric identification by a common deck twist has no effect on M. Take the Γ-invariant part by averaging; this preserves top unramified classes and projects middle characters to the anti-invariant cube classes. The argument applies when the normalized twist is defined over D, or more generally whenever this Kummer image is Γ-stable. In the stated graph setting the normalization does descend as a twist: the scalar character on the positive group, measured against the Fermat factor, is a cubic character acted on by inversion under conjugation because the negative action on the definite Hom module is semilinear. Thus its class is invariant in K×/K×³ and comes from D×/D×³ by restriction and norm. Equivalently for the family below one can use the two signed factors in descent.md §2 directly.

Restrict the marking to K. Its top is l·v for some v and the class is Γ-invariant. Subtract the averaged first Kummer of §3 having that top. The remainder belongs to the image of H¹(K,M₁), and we can take a Γ-invariant preimage by averaging. Its middle therefore belongs to the span of [ζ] and the unramified line. Subtract a multiple of the averaged middle correction just constructed. The remaining middle is a multiple of l. Modulo U this is a coboundary in M/U by §2. Consequently the residual class in H¹(K,M) comes from H¹(K,U), again with Γ-invariant preimage. But all such bottom characters are Kummer via the two copies of E₁ embedded by q. Indeed their first kernels identify with U, and §2 supplies all additive characters on each. This proves the Kummer assertion. The Fano criterion gives X(K) nonempty, then X(D) nonempty by the quadratic point theorem.

## 5. A split quadratic label family

Take the rational parameter w=3/4 and put

    r=√229,   z=r/12,    b=(r−9)/(r+9),     c=24/(r+9),
    s=−(15+r)/2 · (1+jr)/(1−jr),       a=s³,
    Y²=(1−a)²+4a/c³,         x=(1+a+Y)/2,    y=(1−a+Y)/2.

Here b,c are global parameters, unrelated to the local gap notation. We take rational j sufficiently near zero in R and satisfying

    j≡0 mod 3·37,       j≡1 mod 43.

These conditions allow infinitely many values by weak approximation. The identities b³+c³=1 and N(s)=−1 are immediate. As in [descent.md](descent.md) §3, the quantity Y²/s³ is anti-invariant under r↦−r, with nonzero norm away from finitely many parameters. The sign of Y² in both embeddings is positive for the stated real restriction since it is positive at j=0 for r>0, and the conjugate is Y²/s⁶. Thus Q(r,Y) is totally real cyclic quartic with generator γ:r↦−r,Y↦Y/s³. Its compositum F with Q(ζ) has group C₄×C₂, ordinary conjugation denoted σ. We have x−y=s³, d=y(x−1)=(s/c)³ and x(y−1)=b³d.

At 43 take r≡10, Y≡6. The reduction is

    s=32,   x=26,   y=24,   d=41

and x/y is a noncube. Since γp=−q, γq=p for p=[x/y],q=[x/(x−1)], the two characters are independent. The mixed Picard Jacobian at this place has Frobenius traces −6,66,114 and polynomial

    T⁶+6T⁵−15T⁴−200T³−645T²+11094T+79507.

It is irreducible modulo 71 and no quotient of the six reduced roots has order ≤1800 apart from equality. These exact finite computations are recorded in [ordering_split.py](ordering_split.py), with [log](ordering_split.txt). The proof of absolute simplicity from these checks is identical to descent.md §3. Consequently the graphs give smooth cubics X/Q of intrinsic m=3 with line group H₃⋊C₄ as there.

At 3 take the embedding r≡1 and retain λ=ζ−ζ². Then c/3≡−1, s≡1 and

    λ⁶Y²≡1.

Thus the completion of F is K=Q₃(ζ), with v(x)=v(y)=−3 and v(x−y)=0. The nonidentity local sign is γ²σ, fixing λY. On the graded pieces of the line action it is trivial by descent.md (1), so the local line image lies in H₃. The model A used in descent.md is defined over Q; its discrepancy from the cyclic Albanese is the indicated quadratic sign. Over K the sign restricts trivially, so its first Kummer image is stable under Gal(K/Q₃), as needed in §4.

The two ratios x/y and x/(x−1) differ from one to exact depth three, so p,q are both nonzero unramified. Since the two products d and x(y−1) are cubes, all individual differences are unramified classes. After the unramified cubic extension all are cubes. The central character there is unramified by [wild-general.md](wild-general.md) §1. Hence the whole line action over K is unramified already. The same holds over Q₃ since the image lies in H₃ and K/Q₃ has degree two. Normalizing by y gives the two actual pairs of the proposition and the coefficient remains an unramified class. Thus X(Q₃) is nonempty by §§1–4.

At tame places the only possible obstruction from [tame.md](tame.md) §4 occurs at primes dividing the numerator or denominator of b. The norm of r−9 is −148, and the prime 2 is inert in Q(r), with the same valuation on numerator and denominator. At 37 take r≡9. There s≡−12 and 1+s³≠0 modulo 37. Thus the two collision depths are zero and three by the quadratic relation, so p,q are unramified. The conjugate place follows by symmetry. The cubic has local points everywhere and trivial Brauer group modulo constants by tame.md §1. As in descent.md §3 these are infinitely many geometric classes, now with **nonzero unramified movement at three**. The argument gives no global point by itself.
