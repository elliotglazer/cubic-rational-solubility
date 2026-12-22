# C20. Parity with the two independent signs in the positive isolated case

This extends [positive-index.md](positive-index.md) beyond the Sylow base to every local extension over the quadratic label field. It also shows why the auxiliary tame hypotheses of positive-nu.md, positive-triple.md and ramified-sign.md cannot simply be removed from the two-sign index strategy. This is independent of finiteness or of the prime theorem.

## 1. Statement

Use the isolated d≡+1 hypotheses of positive-nu.md §1 at three. The quadratic field k₁ splits there. Let D/Q₃ be **any** finite extension and use any common scalar class descending to D. Take the scalar A versus B index and the mixed B versus A index of positive-nu.md. Then

    d_D(P) − d_D(E) ≡ 0   (mod 2).                              (1)

Equivalently the adjusted difference Δ_D=d_D(P)−d_D(E)−[D:Q₃] has the parity of [D:Q₃]. On extensions retaining both local signs the proof gives an explicit formula using all fractional depths. At places with dependent signs use §6 below.

In particular take the example n=j=1 at D₀=229 in patterns.md (here D₀ is a rational parameter, unrelated to the field D). On **every** number-field extension of k₁ retaining the global two signs and movement, for every common scalar, the global difference d_P−d_E is odd. Thus d_E=2 with even d_P as in C23/nu.md cannot be attained for this example by any auxiliary field and twist. This is a limitation of that method. Its comparison with the stronger prime hypothesis in positive-c4.md is unaffected.

## 2. Setup with independent signs

Put λ²=−3 and i²=−1. The two local signs χ and κ cut out λ and i. Their product is ν. If they remain independent over D, the absolute ramification index e and residue degree f of D are both odd. Indeed the unramified quadratic must remain nontrivial, and for even e the class of −3 would be trivial or the unramified quadratic. Conversely odd degree suffices. Write

    H=D(λ,i),        σ(λ)=−λ, σ(i)=i,       κ(i)=−i, κ(λ)=λ.

Use κ also for the indicated involution. The residue field k of H has order 3^(2f), its κ-fixed field k₀ has order 3^f and every element of k₀ is a square in k. Use a uniformizer π of H fixed by κ and negated by σ. For example divide λ by a D-element of D-valuation (e−1)/2. With the normalized valuation v of H we have v(λ)=e. Write

    a=overline(3/π^(2e)) ∈ k₀^×.

The nonzero unit grades of H×/H×³ below 3e are the grades j prime to three, each a copy of k. The last grade 3e is one-dimensional over F₃. To recall the proof, a cube of 1+x with 0<v(x)<e has first term x³, so all lower multiples of three can successively be cleared. At v(x)=e the image is the trace-zero subspace in depth 3e using x=λy. Higher depths are cubes by Hensel or logarithms. The σ sign at grade j is (−1)^j. The last grade is negative since e is odd. The valuation line is positive.

Over H use the decomposition in positive-index.md §§1–2. The isolated axis contributes exactly the scalar condition. The remaining pair has the first image L₂ of

    Z³=C G(T),       G(T)=T(T−1)(T−b)²,        b=(1+√5)/2,

in the two cube classes of

    h₁(T)=(T−b)²/(T(T−1)),         h₂(T)=T/(T−1).

Here b belongs to the unramified quadratic, and b mod 9 can be taken to be 5−i. The dimension of L₂ is 2+4ef by local duality. Its rotation (u,v)↦(v,−u) from positive-index.md §2 commutes with σ and anticommutes with the test (u,v)↦(κu,−κv). After taking σ invariants the κ test therefore selects exactly one half of the dimension. The isolated scalar axis cancels in the difference and neither graded kernel has invariants, so

    d_D(P)−d_D(E)=dim(L₂^σ)/2.                                 (2)

We prove that dim(L₂^σ) is divisible by four. Only the displayed genus-two calculation is needed.

### Nonunit coefficient

If v(C) is nonzero modulo three choose its representative with valuation 1 or 2. Near 0 solve for small T by setting Z=z, and near infinity set u=1/T, z=1/(Zu). The equations become

    T(1−T)(1−T/b)²=−z³/(C b²),       u=Cz³(1−u)(1−bu)².

In the first disk subtract a reference approaching 0. The evaluations then have the unit representatives 1−T/b and (1−T/b)(1−T). At infinity use (1−bu)²/(1−u) and 1/(1−u). Thus each grade 1≤j<3e prime to three gets a full k direction. Indeed the two disks give respectively the two residue classes j=3v(z)−v(C) and j=3v(z)+v(C), and the first coefficient runs over k. Approaching 0 and 1 also gives two independent valuation projections, since the two evaluation pairs there have coefficients (1,−1) and (1,1) on [C]. These dimensions exhaust L₂. Exactly e of the indicated j are even, so

    dim(L₂^σ)=2+2ef ≡0 mod 4.

## 3. Unit coefficients and the grades to be filled

For unit C the evaluation coordinates are always units modulo cubes, including norms from finite extensions. The labels 0,1,b are distinct on reduction. At most one coordinate T, T−1, T−b can have positive valuation, and the equation then makes that valuation divisible by three. At infinity both evaluations are units. Thus both pure last lines belong to L₂ by local self-duality.

Normalize the unit class from D to C=1 or C=1+c₀π^A with A=2u<3e, 3∤u, c=overline(c₀)∈k₀^×. In the trivial case put A=u=∞ and c=0. Such normalization is possible using D-cubes by clearing divisible grades, or using the invariants for both signs in the unit filtration. All subsequent arguments only use the leading residues. Consider the integers

    −min(⌊(e−1)/2⌋,⌊u/3⌋) ≤ j ≤ e−1,
    d(j)=min(2e+j, A+3j).

Ignore the second choices in the trivial case. Omit any j for which 3 divides d(j). There remain exactly e distinct increasing grades strictly between zero and 3e. For finite u, the lower bound is −⌊u/3⌋ and the split occurs at j=e−u. There are e−u+⌊u/3⌋+1 grades from A+3j through the tie, and u−1−⌊u/3⌋ admissible grades from 3e−u+1 through 3e−1. In the trivial case the grades are the nonmultiples of three from (3e+1)/2 to 3e−1.

**Claim.** Each remaining grade d(j) contributes the full k² to the associated graded of L₂. These e grades and the two last lines give precisely the dimension 4ef+2. Each even grade then contributes 4f to dim(L₂^σ), which proves (1).

Here and below a power series observation clears lower cubes. If H₀(X)∈1+X O_nr[[X]] has coefficients in the ring of integers of the unramified quadratic and linear coefficient h, use the coefficientwise inverse Frobenius root series H₀^*(X) obtained by unramified Frobenius inverse (not by cubing backwards in characteristic zero). Then

    H₀(z³)/H₀^*(z)³ = 1−3 h^* z + 3z² O_H               for v(z)>0.

Indeed the series agree modulo three and the quotient has the displayed linear term. We denote the cube root of a residue by a superscript 1/3.

### Positive j

Use the two small disks of §2 with z of depth j. For C=1 use the series observation on both evaluations as functions of z³. Their leading derivative columns, after harmless nonzero column scalings, are

    V = [ 1   t ],          t=1+b mod 3,       t²=−1.
        [ t   1 ]

This follows by differentiating the unit representatives above and the two small equations. For general C replace z³ by z³/C and C z³ in the respective series. Modulo cubes the first possible grades are 2e+j and A+3j. At the former the columns are −a times the componentwise cube roots of those derivative columns, with free residue parameters. At the latter they are −c and c times the original columns with cubed parameters. Higher terms in the perturbation have strictly larger depth. Both matrices separately have full rank.

At a tie absorb the cube roots of the two original nonzero column scalings in the inputs X∈k². The sum is

    −a V^(1/3) X + c V diag(−1,1) X^(3),

where powers on entries are componentwise. The matrix M=(V^(1/3))⁻¹V diag(−1,1) satisfies M M^(3)=−I by t³=−t. Since c/a is a square in k, a nonzero kernel vector would give a nonzero solution of X=M X^(3) by rescaling. Iterating twice gives X=−X^(9), impossible after f iterations since f is odd. Thus the sum also gives the full k².

### Negative j

Write j=−l with 0<l<e/2 and 6l<A. Use either of the two nonbranch critical points r of G. They lie in the unramified quadratic by their distinct residues. Let P=G(r), Q=G''(r)/2. Both are units, P is a cube in the unramified field, and Q/P has nonsquare residue in k. Here is the full residual check using the basis 1,i and b≡5−i mod 9:

| r mod 3 | P mod 3 | Q mod 3 | (h₁'/h₁,h₂'/h₂)(r) mod 3 |
|---|---|---|---|
| −i | −1+i | 1 | (1,−1−i) |
| 1−i | −1−i | 1 | (−1,−1+i) |

The two columns of logarithmic derivatives are independent. P⁸≡1 mod 9 at both residues by substitution, since the derivative vanishes modulo three. This is the unit cube criterion in the unramified quadratic. The nonsquare assertion persists in the odd residue extension of degree f.

Choose an integral local parameter q with q=(T−r)+O((T−r)²) and G(T)=P+Qq², by taking the square root of a series with constant term one. Use the point with

    Z=P^(1/3)(1+π^(2l)U),          U=(Q/P)y²

for any unit y. The leading square in q² is q₀² with q₀=(Q/P)π^(3l)y³. The other terms are strictly smaller, so take the close square root. In q−q₀ the two possible leading terms are

    q₀/2 · (3/(π^(4l)U²) − (C−1)/(π^(6l)U³)).

Their grades are 2e−l and A−3l, both greater than 3l. The remaining terms have greater depth than the minimum. The unit evaluations at q₀ divided by their values at q=0 are cubes modulo depth 2e+l by the series observation. Subtracting the constant evaluation at r is legitimate as a row even when C≠1: use instead differences between the constructed points for different y. The leading pair of the differences is the logarithmic derivative column at r times the difference of the scalar coefficients just computed.

At either strict minimum these scalar coefficients run through k^× as y varies. At equality the map on x=1/ȳ is

    x ↦ (a(P/Q)x−c(P/Q)²x³)/2

on the residues. Its kernel is zero since aQ/(cP) is nonsquare in k. Differences of the nonzero values span all of k. Thus the two critical points give k² as required.

## 4. The missing grade j=0

Suppose d=min(2e,A) is not divisible by three. Set a₀=a if d=2e and zero otherwise, and c₁=c if d=A and zero otherwise. We prove generation of both coordinates in grade d using norms from unramified extensions. This also covers d=2e=A.

Use a superscript * on a polynomial or rational function for inverse Frobenius on coefficients, and form the residue rational functions

    q(X)=(G(X³)−G^*(X)³)/3 mod 3,
    q_s(X)=(h_s(X³)/h_s^*(X)³−1)/3 mod 3       (s=1,2).

They are defined by divisibility in the ring with unit denominators. For x in any finite extension k'/k outside the branch and critical residues, lift to a unit X in the unramified extension. Solve the equation

    C G(T)=G^*(X)³

by Hensel with T reducing to x³. The first displacement T−X³ starts in grade d with coefficient

    −(a₀ q(x)+c₁ G(x³))/G'(x³).

Consequently after removing the two cubes h_s^*(X)³ the two evaluation units start in the same grade with coefficients

    R_s(x)=a₀ q_s(x)−(a₀ q(x)+c₁ G(x³)) (h_s'/h_s)(x³)/G'(x³).   (3)

Their norm to H gives the componentwise trace k'/k in that grade. If the traces failed to span k², there would be a nonzero pair d₁,d₂∈k such that R=d₁R₁+d₂R₂ has zero absolute trace at every such x over every finite extension.

Use one of the two critical residues r from the table and let u³=r in k. Write P,Q for the residues of the corresponding constants and

    w=Σ_s d_s(h_s'/h_s)(r).

At least one of the two choices has w≠0. Each q_s is regular at u. We have

    q(u)=q'(u)=0,       q''(u)/2=−P^(2/3) Q^(1/3).

For the first equality take a lift of u in the unramified quadratic. Its cube reduces to r, so the critical-point derivative gives G(X³)≡G(r) modulo 9, where r on the right denotes its actual critical lift. The latter is a cube, and its cube root has the same residue as G^*(X). For the derivative assertions differentiate before reduction to obtain

    q'(X)=X²G'(X³)−G^*(X)² (G^*)'(X).

Since the other rational functions in (3) are evaluated at x³, the sole negative Laurent powers of R at u are

    L₃ (x−u)^(−3) + L₁ (x−u)^(−1),

    L₃=−c₁ P w/(2Q),          L₁=a₀ P^(2/3) Q^(1/3) w/(2Q).

Subtracting the Artin–Schreier difference of L₃^(1/3)/(x−u) changes no absolute trace and leaves a simple pole with coefficient L₁+L₃^(1/3). It is nonzero. Indeed if exactly one of a₀,c₁ is nonzero the assertion is immediate. In the tie case a cancellation would imply

    w² = c₁ Q/(a₀³ P),

impossible because Q/P is nonsquare and c₁/a₀³ lies in k₀^×.

## 5. An elementary trace check

For completeness a rational function over k with a simple pole at a k-point u cannot have trace zero at every point outside a fixed finite exceptional set over all finite extensions. To prove this, take the exceptional set closed under Frobenius and add all poles. Choose a monic polynomial B over k of sufficiently large degree, equal to one at all finite exceptional points. At each other pole prescribe its derivatives through the pole order, for instance by requiring B congruent to one modulo a sufficiently high power of its irreducible polynomial. Independently prescribe B'(u) while keeping B(u)=1. Keep the leading coefficients through the degree of the polynomial part of the rational function fixed. All choices are possible by the Chinese remainder theorem, since the variable lower coefficients of B can have arbitrarily large dimension.

Sum the rational function over the roots of B with multiplicity. The polynomial part has fixed sum by the power-sum identities. The terms at other poles have fixed sums by the Laurent expansion of B'/B there, including for repeated roots, and the simple pole at u contributes minus its coefficient times B'(u). Thus the absolute trace of this sum to F₃ is variable. But each Frobenius orbit of roots contributes the absolute trace of a single value, repeated by multiplicity, which would be zero. This contradiction proves generation in grade d by (3).

This completes the proof of the graded claim of §3. In particular the result does not rely on the residue size of the original completion, nor on a finite list of extensions.

## 6. Dependent signs

If χ splits, λ is an endomorphism over D with square −3, and the local square relation gives d_D(P)−d_D(E)=[D:Q₃], an even integer. If χ=κ is nontrivial, ν is trivial and D contains the fixed field of simultaneous negation of λ,i. Then [positive-index.md](positive-index.md) §3 gives the same equality and the degree is again even. Finally if κ is trivial and χ nontrivial, the two remaining coordinates of L₂ use the same involution on the cube classes. This commutes with the rotation, so the descended two-coordinate part has even dimension over F₃, being stable under an operator of square −1. The f₁ and scalar contributions cancel, and both invariant kernel dimensions are zero. These cases prove (1) in general.

## 7. Global application with no auxiliary odd contribution

Take the cyclic quartic example in [ramified-sign.md](ramified-sign.md) §4 with j replaced by 1. At r₀≡−16 mod 27 we get s≡21,c≡12, so m=h=1 and d≡+1. At 37 the relevant residue of s is 15, with 1+s³≡9, ruling out noncentral tame movement. The simplicity and independence certificate at 43 still applies. Explicitly

    1−229=−2²·3·19,
    Y²/(s³√229)=996493801/2963088
                =1237·805573/(2⁴·3³·19³).

The two numerator factors are prime. The checks are in ramified_sign.py and ramified_sign.txt. Thus wherever χ is nontrivial away from three over k₁ the normalized ordered factors have good reduction and the quadratic ordering action is unramified. Indeed 2 is inert so χ splits there. Every other prime in the support of the coefficients, label differences, quadratic discriminants or displayed numerator is positive for χ. The assertion about differences follows from the two product cube identities and x−y=s³.

This persists under extension. At any place away from three above χ positive the difference of the two local indices is zero. At a negative place the remaining plane sign is either trivial or χ. An unramified scalar has both indices zero by good reduction. For a ramified scalar the two contributions are (−1,−1) or (+1,+3), respectively. To check this even in the presence of an unramified movement, restrict to the unramified sign extension. Inertia fixes precisely the λ-kernel in the three-primary torsion. Its divisions give the full first Kummer group with isomorphic inertia projection. Thus taking signs selects the inertia directions of coefficient χ, independently of their Frobenius components. Subtract the invariant first kernels to obtain the indicated numbers. All differences are even.

At real places both residual kernels have no invariants since the quartic is totally real and ν=χ, so the index difference is zero. Each complex place has difference −2. The remaining contribution above three is even by (1). Finally the two global kernel contributions are 0 and −1, respectively, by the independent signs. This proves the odd global difference for every common scalar and every working field retaining them, with no restriction on local choices.

## 8. Finite checks

The elementary script [positive_parity.py](positive_parity.py) uses [positive.py](positive.py) for unramified arithmetic. The [log](positive_parity.txt) checks 10,302 grade patterns through e=201, both critical residue computations, and all eight possible nonzero pairs of prime-field coefficients in (3). In the latter test the traces from F₈₁ to F₉ already span dimension four over F₃. The e=3 positive dimensions are 8 for A=2,4 and 4 for A=8,∞, in agreement with the explicit low-ramification search. The general proof above does not depend on these checks.
