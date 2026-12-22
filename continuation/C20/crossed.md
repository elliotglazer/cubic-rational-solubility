# C20. Crossed nested triples with a ramified central line at three

This extends [two-sign-criterion.md](two-sign-criterion.md) to a different class of wild places. Its geometric distinction is that the closest pair now crosses the named partition on the residual plane. The central character is always ramified at three. One nonsplit completion uses a ramified cubic killing this character. A second uses an actual comparison with the ramified center still present.

## 1. Statement and wild geometry

Retain the cyclic quartic notation, signs, independent movements, absolute simplicity and local tame solubility assumptions of two-sign-criterion.md §1. Replace its three-adic hypotheses by

    v₃(w)=0,       m=|v₃(s)|>0.

Then for m≥2 the stated two-sign comparison gives a rational point. For m=1 the index choice d_E=2 and d_P even is possible over some working field of degree prime to three above k₁ retaining the two independent signs and movements **if and only if** a tame auxiliary place as in two-sign-criterion.md §1 exists. Whenever possible we again obtain a rational point. The rational-point assertions use the manuscript's normprimes:product and three-primary finiteness inputs and the proposed [C23/nu.md](../C23/nu.md). No additional ordinary Schinzel hypothesis enters. The index obstruction is unconditional.

Here w³+3w z²=4 and k₁=Q(z). Since k₁ admits s of norm −1, the valuation of z² at three is even if k₁ splits or is inert, and cannot be odd since the residue of a norm in a ramified quadratic extension of Q₃ is a square for units. Thus w≡1 mod 3. It follows that w³≡1 mod 9 and z²≡1 mod 3, giving two split places. At the choice z≡1 take k=v₃(b)≥1. As in [wild-triple.md](wild-triple.md) §4 we may invert s by a cube affine normalization exchanging the pairs, preserving all eigenvalue counts and plane inclusions. Take v₃(s)=m. Then with λ²=−3 and depth v(λ)=1 the labels are rational over Q₃ with

    v(y)=6m,       v(x)=6(m+k),       v(x−y)=6m.

All pairwise differences are cubes. Indeed d=(s/c)³=y(x−1) and b³d=x(y−1) are cubes and x−1,y−1 differ from −1 in depth at least six. The Galois-conjugate place has the same data up to the allowed affine exchange. Thus both movement entries are zero at three and χ=ν there.

For precision the center is **nontrivial ramified** over K=Q₃(ζ). In [central.md](central.md) (1) take v(α)=2k, v(β−1)=6m−2, where α³=x/y, β³=(x−1)/(y−1). Replacing α by zero and β by one in that formula changes its value relatively by a member of 1+λ³O_K. For the first factor the α-linear coefficient after extracting −ζ² is divisible by λ. In the other two factors the joint numerator divided by its value at α=0 is (1−ζα)(1−ζ²α)², again with linear coefficient divisible by λ. The changes from β cost at most one depth. The resulting value at zero and one is

    −1/((ζ²−1)(ζ−1)²)=−ζ/λ³.

Thus the class is [ζ] plus a last-unit class. Its first unit grade is nonzero. The last unit line is unramified, so this character is ramified. It extends as an ordinary additive character over Q₃ since χ=ν acts trivially on the line center, as also seen by its anti-invariant cube class over K. Write D₂ for the cyclic cubic extension of Q₃ cutting it out. It is totally ramified.

## 2. The plane inclusions under the change of pairing

Use the three evaluations e,f₁,f₂ of nested-triple.md §1 in the named order x,y,0,1. To compute the mixed first condition reorder to x,0,y,1 and apply T↦(T−y)/(1−y). This affine slope is a cube. The normalized closest pair now has depths 6m and its gap has depth 6(m+k). Thus [nested-triple.md](nested-triple.md) §§2,7 apply in the new coordinates e′,f₁′,f₂′. Only the calculation of the first image uses this permutation. We keep the original graph and marking.

Over H containing K, write V for cube classes, N for the last line, C for the common coefficient class and S for its scalar first condition. For m≥2 set R=⟨C⟩. For m=1 use R=N at C=0 and R=⟨C⟩ at ramified C. Only these cases will be needed. Then R⊂S⊂R^⊥. For R=N this follows from the units and the infinity disk for the scalar with coefficient one. In the new evaluations the mixed first condition is precisely

    (e′,f₁′,f₂′)=(v+c₀,a,v),       a∈S, v∈R^⊥, c₀∈R.

Under the indicated transposition the original evaluations are

    e=f₁′+f₂′,      f₁=(e′+f₁′−f₂′)/2,       f₂=(e′−f₁′+f₂′)/2.

Consequently the actual first image in the original order is

    (a+v, (a+c₀)/2, (2v−a+c₀)/2).                          (1)

The projection to the plane contains S² by using v∈S and c₀=0. If the middle vanishes, v=−a belongs to S and both plane components belong to S. These are the two inclusions Ξ⊂S²⊂Π. They persist upon restriction to either sign part since the coordinates have identical local sign and the displayed change is defined over F₃. In particular the total mixed first dimension counts in the nested case are unchanged, though its pure named middle line need not be transported as a middle.

For m=1 the obstruction argument of two-sign-criterion.md §2 applies verbatim. In fact if the cyclotomic sign splits the three-adic difference is the local degree. Otherwise N is negative in cube notation, so every nontrivial C from the local base is ramified on the sign extension. At C=0 the difference is the degree, and at nonzero C it is degree plus two by (1). The global parity follows as there when none of the three tame auxiliary types occurs.

## 3. Two local completions and one global twist

Use total working degree sixteen over k₁ as in two-sign-criterion.md. At the first place above three prescribe the unramified cubic D₁/Q₃, the ramified cubic D₂ of §1 and five copies of K. At the other place prescribe eight copies of K. Use the following scalar choices.

* On K and D₁ take C represented by one. The actual marked comparison over K is exactly wild-triple.md §4, using the crossed pair. For D₁ this follows over D₁(ζ) by extension and descends by restriction and averaging. In these cases the old invariant vanishes since r=τ=0, even though the middle of the mark is ramified.
* On D₂ let π be a uniformizer and take C represented by π². The marking is zero over D₂(ζ) by construction, and hence over D₂ by restriction. The old invariant also vanishes.

On D_i(ζ), the involution σ over D_i selects the positive cube classes for the scalar A and mixed B coordinates. Their ambient one-coordinate positive space V⁺ has dimension four and is isotropic for the Hilbert pairing. For D₁ the scalar S⁺ has dimension two by nested-triple.md §3. For D₂ it has dimension three. Indeed take integral valuation on D₂(ζ), where λ has value three, π has value two and C has value four. The scalar first image contains C by torsion. For the small solution of u(u−1)=z³/C, take the three respective z-valuations 2,3,4. Then [u]+[C]=−[1−u] has exact principal-unit grade 2,5,8 respectively, each nonzero since none is divisible by three and all lie below nine. These directions together with C exhaust the dimension four of S. The three grades have signs +,−,+ since a uniformizer λ/π changes sign under σ. Thus exactly three scalar directions are positive including C.

With dimension-four V⁺, formula (1) now gives the following table. Local invariant kernels are zero for all the entries displayed.

| completion | scalar A | mixed B for m≥2 | mixed B for m=1 |
|---|---:|---:|---:|
| D₁, C=1 | 2 | 6 | 5 |
| D₂, C=π² | 3 | 8 | 8 |

The other split K places cancel their share of the archimedean terms. Subtracting (3,9) for these two cubic places gives adjusted contributions (2,5) and (2,4) respectively. Including global kernels (0,−1), the baselines are (2,4) for m≥2 and (2,3) for m=1.

Away from three take exactly the choices of two-sign-criterion.md §§3–4. In m≥2 take no auxiliary or fresh index changes. In m=1 use one auxiliary of any available type. Its adjustment is (0,1), (1,2), or (1,4) respectively. For the latter two choices also take one fresh good place of χ negative and ν positive with a uniformizer scalar, contributing (−1,−1). Thus the final pair is (2,4) or (2,6). Include the direct private places and disjointness, class-group and approximation choices there. This prescribes the local classes of just one scalar.

The graph and terminal proof of two-sign-criterion.md §§5–6 for T,U works with these same dimensions and the same cost matrices. In particular both plane inclusions hold at three by (1), and no wild place has movement. At r=0 the symmetric trials have middle Δ_S=0 and use w_v=−SY_v. The actual marked comparisons above supply the scalar-dual letters Y_v for those corrections. The prescribed bottom d_S may be zero there, and its product with the mark is zero because the symmetric trial has zero middle and both tops vanish. The remaining middle test with a scalar-dual partner uses the actual lower marked comparison as in C23/nu.md §6, allowing the ramified marked middle at C=1. No assumption of an unramified local line action is needed in the graph argument. This verifies the claimed conditional comparison.

## 4. A dense class with m=2

Take r₀=√85 and the point (48·85,36·85²) on the coefficient curve E₈₅ of patterns.md. With n=1 this gives

    w=1/4,   z=r₀/4,   b=(r₀−1)/(r₀+1),   c=8/(r₀+1),
    s=(2+r₀)/9 · (1+jr₀)/(1−jr₀),      j=15/184.

The norm of s is −1. Since 3 divides j, its valuations at three are ±2. Both real signs of Y² are positive as s is positive at the positive real embedding and the conjugate Y² equals Y²/s⁶. At 7 take r₀≡1. Then j≡4 and s≡1, excluding a noncentral collision there. The only other possible tame support of b is 2, inert in k₁ and hence of zero b-valuation by the norm identity. Thus all tame conditions hold. At 97 take r₀≡45,Y≡47. One has s≡5, x≡38, y≡10, d≡79 and x/y is a noncube. The mixed factor has Frobenius polynomial

    X⁶−12X⁵+84X⁴−173X³+8148X²−112908X+912673.

It is irreducible modulo 53, with no root-of-unity ratio by the finite test of descent.md §3. This proves absolute simplicity and the independent movement condition. See [crossed_check.py](crossed_check.py) and [crossed_check.txt](crossed_check.txt) for the exact checks.

The point on E₈₅ has respective orders 3,19,39 modulo 7,13,97. These preclude torsion by prime-to-residue-characteristic injectivity at 7 and 13. Vary n in an infinite progression through one keeping nP sufficiently close to P at 3 and 97. This is possible by the open subgroups of the local elliptic groups, and preserves the valuation and good reduction tests. At every other tame place of positive b-valuation (necessarily above a split rational prime) prescribe s≡1 there, as in patterns.md §3. These are finitely many odd primes for each n. Vary j by weak approximation with these conditions, retaining the conditions at 3 and 97 and choosing s positive and sufficiently large at one real embedding that Y² stays positive. At each n there are infinitely many such j. This proves density in the ordered parameter surface by the same finite-fibre argument as patterns.md. All these examples have a genuinely ramified central line at three.
