# C07. An averaged quadratic count for large oriented divisors of a cyclic binary cubic

This note treats the hard side of the rank test in the same-product construction of C08. It is independent of the prime comparison in marked.md. The estimates below are proposed proofs. The arithmetic application is conditional on the named hypotheses and local tests and requires separate checks of the rank combinatorics. In particular no distribution of simultaneous roots of two unrelated binary cubics is inferred.

## 1. The quadratic counting lemma

Let k be a fixed number field of degree n, L/k cubic, K=k(j) quadratic with j²=g∈k, E=LK. Write τ for the involution of E/L. Fix c∈L×. Use fixed fractional ideal lattices, clearing fixed denominators in the formulas below. For balanced b∈L× with all embedding sizes ≍M≥1 consider

    Q_b(z) = Tr_{L/k}(c b z τz) = 0,         z∈E.                         (1)

Thus for z=x+j y, the quadratic polynomial on six k-coordinates is Tr(c b(x²−g y²)). Assume 1≤M≤Λ^{1−σ}, σ>0 fixed. The z box has size O(Λ). For the following main term use a fixed nonnegative smooth product weight w(x/Λ)w′(y/Λ) of compact support, allowed to majorize an arbitrary fixed box. Lattice changes of fixed finite index only alter constants and finite local factors. For clarity take x,y in fixed full integral lattices in L and Q_b integral on them; more general cases are finite unions or residue restrictions.

Let R_b be any restriction to residue classes on z modulo a k-ideal of norm ≤Λ^a, varying with b. At finitely many bad places use fixed integral coordinates and enlarge the fixed exceptional set S to include all of them. Assume the b in the summation have bounded valuations at S and outside S the ideals (b) are squarefree, supported at pairwise distinct base primes of relative residue degree one in L, all of norm ≥Λ^δ, for fixed δ>0. Then there are a,κ>0 such that the count summed over **any subset** of such b in the box is

    Σ_b  Λ^{4n} M^{−n} J(b/M) ∏_p σ_p(b,R_b)
                 + O(Λ^{4n−κ} M^{2n}).                                  (2)

Here restrict R_b to products of local conditions for the displayed Euler product, or sum the product over the chosen residue classes. The archimedean density J is bounded uniformly on the balanced compact set and may include the fixed lattice and discriminant constants. The local densities use the limit of (Np)^h times the probability of Q_b=0 mod p^h with R_b imposed. Constants can depend on the fixed data, σ and δ. A fixed number of additional congruences, even at very large but fixed primes, is permitted. In fact the proof bounds the sum of the absolute errors individually over b. This is needed for sifting.

### 1.1. The mean minor-arc bound

Normalize the additive character by trace to Q and write θ in a bounded fundamental domain of the archimedean additive dual of O_k. Integrate the quadratic sum against θ by orthogonality. First ignore residue restrictions or impose a single additive frequency on the coordinates. The estimates below are uniform in that frequency. Put Z=MΛ² and take major arcs around t∈k of denominator ideal norm ≤P=Λ^η, where η>0 is sufficiently small in terms of σ. Here the additive denominator is the annihilator ideal of t modulo the codifferent, so the finite character is primitive at that modulus. At every infinite place require |θ−t|_v≤P/Z, interpreting the arcs on the torus. These arcs are disjoint up to translations for small η by the norm bound for a nonzero difference of rationals. We can cover the fixed fundamental domain by its neighboring translates when estimating near the boundary.

By separation of x,y and 2|uv|≤|u|²+|v|² it suffices to bound the integral of the squared ternary sum in x. Differencing, then Fourier summation in x, bounds this by

    ≪ Λ^{3n} Σ_{h in a fixed L lattice, |h|_∞≪Λ}
                 1_{dist(θ c' b h, fixed L dual lattice)≤r}
                 + O(Λ^{−100n}),        r=Λ^{−1+ξ},                        (3)

with c′=2c or −2gc, uniformly in the imposed frequency. The implicit Fourier estimate follows by differentiating the smooth translated weight, uniformly since |h|_∞≪Λ. The additive frequency contributes only a unit-modulus constant after differencing. Here 0<ξ≪η and the norm is the maximum in any fixed archimedean coordinates. All fixed lattice and dual factors can be enlarged to a common scaled integral lattice.

The h=0 contribution, summed over b, is O(M^{3n}Λ^{3n}), a power saving. For h≠0 put v=c′ b h and use fixed coordinates on L as a three-dimensional k-space. After multiplying both v and the approximating vector y by a fixed denominator we need

    v,y ∈ O_k³,      0<‖v‖_∞≪MΛ,        ‖θv−y‖_∞≪r.                        (4)

A given nonzero v occurs with multiplicity Λ^{o(1)}. Indeed the ideals of b divide the fixed multiple of the nonzero field element v, and each ideal has boundedly many balanced generators. The elementary ideal-divisor bound suffices. We distinguish y proportional to v over k from all other pairs.

For a dyadic box on the v-lengths write V_l for the maximum length at each infinite place l and

    H = ∏ V_l^{d_l},       U_l=max(V_l,r),       H′=∏ U_l^{d_l},

where d_l∈{1,2}. We have 1≪H≤H′≪(MΛ)^n, by integrality. There are at most a fixed power of log Λ such boxes. For a given pair (v,y) the θ-volume in (4) is ≪ r^n/H′. If v,y are independent take a primitive representative z₀ of the k-direction of v×y, where primitive means that the content ideal is one of a fixed set of integral class representatives. Multiply by a unit to balance its archimedean lengths, of product H₀. Then

    1≪H₀≪H r^n,

since v×y=t₀ z₀ with t₀ in a fixed fractional ideal. There are O(H₀³) possible z₀ in a dyadic range. In the plane z₀^⊥ the number of v under consideration is ≪(H′)²/H₀. To verify this, the lattice of this plane has covolume ≍H₀ by NP:eq3, or by taking the quotient under the linear form z₀. Scale by U_l^{-1} at each embedding. The presence of the two independent vectors v,y of lengths O(U_l) ensures bounded covering radius, by multiplying each by a fixed integral basis. The scaled covolume is ≍H₀/(H′)².

For this fixed v let c(v) be its content ideal. The nonzero t₀ above lies in the ideal c(v) up to one of finitely many denominators. Its local sizes are ≪ V_l r/‖(z₀)_l‖. Hence there are ≪H r^n/(H₀ N c(v)) choices, by packing in that ideal. For a fixed t₀ the possible y differ by multiples of v, with multipliers in c(v)^{-1}. They give ≪ N c(v) H′/H choices in the box by the same packing. These estimates use the elementary fact that an ideal of norm D has O(1+volume/D) elements in a product of intervals or discs, by scaling and the field norm bound. For a nonzero element one can omit the 1. Combining the counts and the θ-volume gives a contribution bounded by

    ≪ H₀³ · (H′)²/H₀ · H′ r^n/H₀ · r^n/H′
       = H₀ (H′)² r^{2n}  ≪ (MΛ)^{3n} r^{3n}

per dyadic cell. Including (3) and the multiplicity, this gives O(Λ^{3n+3nξ+o(1)} M^{3n}), a power saving.

If y=t v with t∈k, the ordinary denominator ideal q of t divides c(v) and is a multiple of its additive denominator. The possible t in the range of (4) number ≪ Nq H′/H, by packing in q^{-1}, with θ-volume ≪r^n/H′ each. For q fixed the number of v in its dyadic cell divisible by q is ≪(H/Nq)^3. Thus the total contribution inside (3), before the prefactor Λ^{3n}, is bounded in that cell by

    ≪ Λ^{o(1)} H² r^n Σ_q (Nq)^{-2}.

For Nq>P this saves P^{-1} compared to the full estimate by the linear ideal count. For Nq≤P on the minor arcs, (4) forces some V_l≪ MΛ·Λ^ξ/P. Hence H≪(MΛ)^n Λ^ξ/P. In either case the bound after the prefactor saves a fixed power relative to M^{2n}Λ^{4n}, taking ξ sufficiently small relative to η and n. This proves the mean minor-arc estimate, including the claimed absolute values over b. A residue indicator is a sum of additive frequencies of total absolute coefficient ≤(N modulus)^6 by trivial finite Fourier inversion, so a sufficiently small a is allowed.

### 1.2. Major arcs

For θ=t+β on an arc, group by residues modulo the product of q and the prescribed modulus. The term from these residues is the finite additive average of the quadratic character at t, with the residue restriction, times

    Λ^{6n} I(b/M,Zβ)

where I is the weighted archimedean quadratic integral using Q_{b/M}. A Riemann sum in each residue class gives relative-to-volume error O(P² Λ^{a−1}) before summation over arcs. Indeed a fundamental region has diameter O(Nq·Λ^a), the scaled weight has first derivatives O(P), and summing the absolute residue volumes costs just the full volume. The number of arcs is O(P²) and their individual volumes are O((P/Z)^n). Taking η sufficiently small, then a smaller, gives a power saving relative to (2). The integral is bounded by

    ≪ ∏_l (1+‖Zβ_l‖)^{−3d_l}.

One can diagonalize the nondegenerate real forms at each place and use the one-variable Gaussian integral with the smooth Fourier transform of the weight. At a complex place the trace of a complex quadratic form gives an invertible real form in twice the dimension with both absolute eigenvalues for each coordinate comparable to the complex coefficient modulus. All comparison constants are uniform by balance of b. Consequently the integral can be extended to the whole archimedean space with a power-saving tail, giving J.

For the finite sum without restrictions, at a primitive additive character of denominator p^h the absolute normalized Gauss sum is

    ≪ (Np)^{−3h} · (Np)^{1_{p|N b}}

at a good prime, with constant one there. This follows by squaring and taking the kernel of the polar form modulo p^h. The trace form is perfect integrally outside S. At a divisor of b exactly two coordinates have elementary divisor p, since the L-factor has residue degree one. At S there is a bounded total extra factor because the valuations are bounded. For a linear frequency the same upper bound holds by differencing. Thus the expansion for a residue restriction costs at most Λ^{6a} times these absolute bounds. Summing over denominator ideals and primitive additive characters is absolutely convergent, even after inserting the weight (Nq)^{1/2}. Indeed at ordinary primes the extra terms have size O((Np)^{−3/2}), and at divisors of b they are O((Np)^{−1/2}); the latter primes number O_δ(1). This justifies extending the denominator sum past P with power-saving error for a small enough relative to η. Orthogonality on each finite quotient identifies the resulting series with the stated density product for local restrictions. This proves (2).

## 2. Sifting the quadratic count

Suppose at all good primes of norm up to Λ^{δ₁}, δ₁<δ, we require z to be a unit in every component of E. The density in (2) at an unrestricted good prime p of norm q not dividing b is 1+O(q^{-2}) by the Gauss bound. The density with z a nonunit equals

    (# of degree-one E-factors above p)/q + O(q^{-2}).                    (5)

Here and below degrees in such local counts are relative to k. At every nonzero residue of z on the quadric the gradient is nonzero, and its normalized density is q^{-5}. The origin contributes O(q^{-4}), by scaling. For a degree-one vanishing component the corresponding norm product in the L algebra loses a whole hyperbolic pair. The remaining form has rank four over the residue field and the unused member of that pair is free. Thus the point count on this hyperplane is q^4+O(q³) by the same finite Gauss estimate. Vanishing of two components, or of one component of higher degree, costs O(q³) points. Indeed on at most four remaining coordinates the restricted form is nonzero unless all three norm pairs have been removed, in which case at most three coordinates remain. This proves (5) by inclusion-exclusion. The argument can also be seen by passing to an algebraic closure, where the form is a sum of three independent products.

If one further restricts to fixed local sets at finitely many places and to specified congruences of total norm ≤Λ^{a′} with a′ small enough, the NP:eq6 upper blocks for the remaining unit tests and (2) give the bound

    ≪ Λ^{4n} M^{−n} (log Λ)^{-1} Σ_b ∏_{p prescribed} σ_p(b,R_b)
                   + O(Λ^{4n−κ′} M^{2n}).                              (6)

Here choose δ₁ small in terms of a,κ and the block orders, shrinking κ′ if necessary. The error permits summing the moduli in the upper polynomial. The constant uses Mertens for E and the bounded singular products outside prescribed primes. If the set of prescribed primes grows one must include the factor ∏_{p prescribed}(1+C/q) for the omitted small-prime sieving, unless the prescribed densities already include those unit constraints in the comparison. In particular a growing power of a fixed marked prime causes no extra such loss. The constants in the error may depend on all fixed congruences.

## 3. Third-factor reading theorem

The lemma suffices for the following **marginal** distributions. Here K=k(ζ) remains quadratic, L is the cyclic cubic of γ and G(s)=g₀ N_{L/k}l(s) is a binary irreducible cubic on K, with l a k-linear isomorphism onto Tr(c x)=0. Let s=a t, where a∈K× is fixed for the count and integral away from fixed denominators, t is in a fixed fractional lattice of K of scale Y, and the balanced component sizes satisfy

    |a|_∞ ≍ X/Y,            1 ≤ X/Y ≤ X^α.

All component sizes in this statement are comparable at each embedding. Take balanced s-boxes with each embedding of l(s) of size ≍X. Allow fixed congruences on t of joint density d, including the original bad places, a finite list of good places F and the following markings. We only count primitive s outside the fixed original bad places. At each p of F prescribe a primitive direction of G with a fixed exact valuation h, including h=0, and any further residue data of bounded precision there. For h>0 specify the root branch. These may equivalently be balls in t if multiplication by a is a unit there. In addition we may specify arbitrary powers of a fixed finite set of primes at which a has a vanishing component, restricting t by fixed unit conditions. The factor d uses the t measure. Take the supports of the varying powers in a disjoint from the marker coordinates below.

Off a fixed original set and F require every fresh prime of G(s) to have norm ≥X^δ, to occur once, and to have absolute degree one. At additional omitted good primes where a is nonunit assume s primitive and G(s) a unit, as is automatic in our applications. In particular the number of fresh primes is bounded in terms of δ and n alone. Write

    V_G(X) = ∏_{p retained, Np≤X^δ}(1−ρ_p/Np)

where ρ_p is the number of G roots, and retained primes omit only the original set and all prescribed good places, including the fixed support of the markings. For fixed data this is ≍1/log X. We keep the displayed product in the comparisons below.

Let δ₁,…,δ_m be sign classes, independent over K, with ramification outside the original set only at a list of good split markers in F. Suppose the matrix of their valuations on those markers has rank m. Let ψ₁,…,ψ_m be independent ordinary characters unramified off the same sets. Define the vectors

    A_p = (ev_p δ_i)_i     for fresh split p,
    B_p = (ev_p ψ_i)_i     for all fresh p.

Choose one of the two K orientations for each split p. Their effect is only multiplication of A_p by ±1. For the B_p assume that the total vector Σ B_p is fixed by the patches, or fixed up to a family of bounded cardinality. This is the usual reciprocity constraint and can be imposed separately in each instance.

Let W be any prescribed subset of F₃^m with |W|≤ε₀·3^m. For any fixed δ>0, take ω>0 sufficiently small first, then α>0 sufficiently small depending on ω and δ. Among the t in the boxes, the number of occurrences of either of the following events is at most

    d Y^{2n} V_G(X) [ C_δ ω + C_{δ,ω} ε₀ + o(1) ].                       (7)

* Some nonzero ternary combination of the A_p belongs to W.
* Some ternary combination of the B_p with coefficients **not all equal** belongs to W.

One can take W varying with any fixed congruences, but not otherwise depending on the fresh factors. Constants are for fixed fields k,K,L, original patches, fixed bounds on the possible total vector and fixed archimedean size ratios. In the leading constants the number of good markers may vary, provided Σ_{p∈F, h>0}1/Np is bounded, and all marker activity is normalized by the indicated local densities. The error and starting height can depend arbitrarily on all fixed markers and characters. If primes outside the original set receive arbitrary extra unit conditions, include their reciprocal survival factors as explained below. For the sparse selector constructions F is fixed before X increases. The congruences may require original exceptional primes of fixed bounded order. We do not assert uniformity for arbitrary old data over fields varying in degree.

### 3.1. Small supports, boundary and ordinary readings

The total fresh product has norm ≍X^{3n} for fixed old valuations, with a constant depending on those valuations. Whenever a properly colored nonempty subproduct D has norm ≤X^{2n−ω}, specify a root of G for each factor. Since a is a unit there this imposes one homogeneous linear congruence on t modulo each factor. The product of the resulting indices is ND. The lattice upper sieve in RP §4 gives an upper bound

    ≪_{δ,ω} d Y^{2n} V_G(X)/ND                                           (8)

outside a set negligible after summing over all such D and root choices. For detail, choose α<ω/(8n). Then Y≥X^{1−α} leaves a fixed power between ND and Y^{2n}. For lattices of last minimum ≤Y X^{−c} use the NP:eq6 upper blocks on G(a t) away from the excluded places up to X^{δ′}, with δ′ small depending on c,ω and ≤δ. The root densities are ρ_p/Np+O((Np)^{-2}). At primes dividing a where G(s) is a unit the missing local factors cost at most ∏_{p|Na}(1+C/Np). They can instead be retained by imposing the required unit survival on t there when a has a vanishing component. In that case the forbidden set is the opposite axis, of density 1/Np. We give the averaging convention for this harmless factor below. All fixed congruences cost their additive measures. Reducing the cutoff from X^δ to X^{δ′} costs only a fixed ratio independent of the excluded set for large X.

For skew lattices in a norm shell ND≍D₀ the short-vector count of RP §4 is ≪D₀² Y^{-2n} X^{2nc+o(1)}. Indeed the first n and last n minima are separately comparable by multiplication by a fixed integral basis. Every short nonzero vector t₀ determines at most X^{o(1)} possible D by divisibility of the nonzero integral multiple of G(a t₀), regardless of the new coefficient a of polynomial height. Each lattice has O(Y^{2n}/D₀+1) primitive points in the box. If it has two k-independent ones use the covering radius, and otherwise the ratios of candidates on a single line are boundedly many units up to the fixed contents. Taking c small gives the required power saving. Congruence factors that are fixed before X increases can be dropped in this error.

The number of colors, factors and root assignments per D is bounded solely in terms of δ and n. For a nonzero coefficient choose a prime factor p of D, fixing the others. Conditional on their readings, the required vector of ψ-readings at p lies in a translate of a subset of size ≤|W|. The ordinary extension has rank m by independence. For sign readings use the extension over K of rank m and the involution acting by inversion, allowing both orientations. Chebotarev and partial summation on the fixed fields therefore give

    Σ_{X^δ≤Np≤X^{4n}, required} 1/Np ≪_δ ε₀ + o(1)

uniformly over the finitely many translates for these fixed fields. All other reciprocal prime sums in (8) are bounded by Mertens. This proves the small-support bound. It is enough to apply Chebotarev to a single variable here; all other weights can be dropped by the upper sieve.

For a combination of B_p subtract the same coefficient on every p, adjusting W by the corresponding fixed total vector, so as to omit the heaviest coefficient class. The remaining support is nonempty and has norm ≪X^{2n}. If it is larger than X^{2n−ω}, one omitted color group has norm between X^{n−4ω} and X^{n+2ω} for large X. For a sign combination with X^{2n−ω}<ND≤X^{2n+ω}, the entire fresh complement similarly has norm between X^{n−2ω} and X^{n+2ω}. In either case apply (8) only to this short logarithmic interval of products, forgetting all reading restrictions. The gap parameter in (8) can now be fixed, say n/3, independently of ω. The reciprocal sum over the interval is O_δ(ω)+o(1) by fixing all but one factor and Mertens, as in RP §4. This proves the first error term of (7).

### 3.2. Large split supports

For a sign combination on a support with ND>X^{2n+ω}, use [C27/quadric.md](../C27/quadric.md) §§1–4 with the variables renamed. Put the oriented primes in an ideal of E=LK, using the degree-one L-prime singled out by the root of G and choosing the K orientation given by each sign. After inserting one fixed ideal from a class-representative list there is a generator z∈E. Write

    l(s)= b z τz,              b∈L×.

Thus (1) holds and b has the complementary prime factors, including the prescribed old ones. Outside the original exceptions and F it has at most one prime over each fresh complementary place, to order one. Balance z using units, obtaining the scales

    M³ⁿ ≍ |N_{L/ℚ} b| ≪ X^{n−ω},           MΛ² ≍ X.

The first expression means M^{3n}. Hence M≤Λ^{1−σ} for a fixed σ>0 depending on ω. The balanced s patches ensure b is balanced too, so each ideal allows only boundedly many choices. Fixed fractional lattices and denominators introduced by the class representatives require only fixed changes in (1) and (2).

Put d_z=N_{E/K}z. The anti-invariant cube class d_z/bar d_z descends to an ordinary character whose local inertias at the selected primes give their colors. It is unramified at all markers. Pairing it by reciprocity with the δ_i shows that the required reading vector constrains the values of this character at the markers by m independent linear conditions, up to ≤|W| times a fixed constant of possible right sides. The constant comes only from the original exceptional places. There is no growing unit-group term.

For clarity, at a split marker of norm q with prescribed G order h the L-algebra has one selected component of b of order h when h>0, all others units. The two K-components of z are unit triples there. Holding the complete s residue to precision r>h fixed, the normalized density for these z is

    q^h · d_s · (1−1/q)^3

where d_s is the s-residue density (for that order and any additional requirements). This follows by choosing one unit triple freely and then the second, with h digits of freedom on the marked coordinate. Multiplication of these triples by u,u^{-1} fixes every s constraint and changes d_z/bar d_z by the square of the residue norm of u. That norm is surjective. Thus the simultaneous reading conditions cost at most C ε₀ relative to these densities. At arbitrary additional good unit places the density is exactly d_s times the norm-fiber Euler factor of C27 §4,

    ∏_{λ|p}(1−χ_{E/L}(λ)/Nλ).                                 (9)

This also applies when a has a vanishing component, with the prescribed s-residue density incorporating divisibility by a. Indeed multiplication t↦a t changes additive density by |N_{K/ℚ}a|^{-1} over all such finite primes, up to fixed exceptions. Since s is primitive and G is a unit there, these are unit-norm fibers.

Use (6), or the same block upper sieve with the literal norm-fiber densities (9), imposing all these congruences. The factors due to a have total modulus norm ≤X^{C_n α} times fixed powers, admissible in (2) and (6) after choosing α sufficiently small. In particular the s measure becomes d/|N a| up to fixed original factors. The upper sieve imposes G(s) a unit at retained primes up to a small fixed power of Λ. Its original density is 1−ρ_p/Np+O((Np)^{-2}). The extra factors (9) have bounded product by the ratio of Mertens products over L and E, as in C27 §4. The factors from prescribed good units and marked zeros are included in this same product. At any prescribed nonunit a-primes outside the fixed set we can impose the unit condition simultaneously and omit the ordinary G-sieve factor there at a cost ∏_{p|Na}(1+C/Np). At the boundedly many fresh b-primes the singular density is 1+O(1/Np), and the product elsewhere beyond the cutoff is bounded absolutely by the unrestricted Gauss bound.

The hypotheses on b at the fixed primes of F in (2) can be relaxed to fixed orders there. One treats them as fixed denominator exceptions in the error proof, with the **exact** local densities just computed in the main term. Now

    Λ^{4n} M^{−n} ≍ X^{2n}/|N b|.

The factors q^h cancel the marked parts of |N b|, and the remaining reciprocal sum over all fresh complementary ideals of b is bounded by Mertens on L since their number is bounded and every factor has norm ≥X^δ. Include also the empty complement. Each ideal occurs in boundedly many dyadic M shells, with boundedly many balanced generators. The errors of (6) summed over O(log X) shells are power-saving compared with d Y^{2n}, since Λ^{4n}M^{2n}≍X^{2n}, and α was chosen after κ′. This proves the large-support term of (7).

### 3.3. The harmless varying local factor

If a has additional prime divisors beyond the fixed prescribed set, the pointwise upper bounds (7) and (8) above carry the extra factor

    C(a)=∏_{p|Na, p not prescribed}(1+C/Np).

In the common-product application a is a fixed balanced multiplier times a variable ρ at the smaller scale, with the multiplier supported on prescribed primes. Average (7) over ρ in its boxes. The mean of C(a) is bounded absolutely, also conditional on any fixed good unit congruences with their own additive normalization. For example majorize by the largest prime expansion: at p, a nonunit condition has probability O(1/Np) by packing in the at most two component ideals. The earlier factors contribute at most a fixed power of log Np by Mertens, giving a convergent sum. For fixed congruences impose them first in the packing up to a small power of the ρ scale. Larger prime factors contribute 1+o(1) uniformly. Thus (7) holds in the averaged form without C(a). The same argument works with a fixed number of additional nonzero homogeneous binary forms in ρ replacing Na, since each has boundedly many roots at every good primitive reduction.

### 3.4. What (7) supplies and does not supply

For fixed fields and any fixed small tolerance, choose ω, then α, then m sufficiently large. The vector bound applies for example to a subset of F₃^m on which one symbol occurs in more than 0.4m entries. Its uniform measure tends to zero exponentially by the binomial estimate. Thus outside the exceptional count, for every nontrivial sign combination and every nonconstant ordinary combination each symbol occurs in at most 0.4m entries, with room to vary the threshold. One can choose common independent columns greedily for two projected row systems: at each step avoid the zeros of one nonzero functional on each system, leaving at least 0.2m choices before deletion of the finitely many used entries. The all-equal ordinary relation is genuinely different and must be dealt with by its total vector.

These conclusions concern the fresh G-primes alone. They do not prove that their readings remain independent after addition of the four norm-prime columns. A combination involving those columns may depend on t through **other** arithmetic data and cannot be treated as a fixed target W. The upper bound (7) also needs a density-preserving comparison to the actual norm-success mass. A route to the latter is recorded separately. No argument here completes the higher lower-lift comparison.
