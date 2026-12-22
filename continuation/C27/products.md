# Preserving the third-cubic bounds at comparable scales

This supplements C07 [quadric.md](../C07/quadric.md) §3. It allows both divided variables in C08 [selectors.md](../C08/selectors.md) to have genuinely comparable **exponents**. They can be taken in any fixed interior range of logarithmic scales, averaged over a positive proportion of dyadic scale pairs with common product. The proof uses the individual congruences, even if their moduli are large constants. It proves a marginal estimate on the third cubic and does not itself prove any mixed bound with norm-prime readings.

## 1. Statement

Write n=[k:ℚ], K=k(ζ) quadratic and d=2n. Let X tend to infinity, and take scales R,T with RT=X, X^{2/5}≤R,T≤X^{3/5}, R a power of 2. Use fixed balanced boxes of these respective sizes for ρ,τ in O_K. One can also use fixed fractional ideals by clearing denominators at the original exceptional set. All embedding moduli are bounded above and below by fixed positive multiples of the corresponding scale. Impose prescribed unit residues for ρ and τ modulo a fixed ideal q of K outside the original exceptions, allowing arbitrary unions of pairs of residues. More generally use any fixed set of local balls at the original exceptional places. Denote the joint additive density of these conditions by d₀.

Take s=Aρτ with A∈O_K a common balanced multiplier of height X^{o(1)}, supported at the fixed marked split primes as in C08. Its valuations may vary with X. At each such prime A vanishes on one component only, and ρ,τ have to be units on the opposite component. This last condition can be included using just the corresponding prime of K in q. Write V_G(X) for the retained sieve product in C07 §3. Use the roughness, primitivity, fixed marker orders and balanced trace-plane patches of that section for s, with a fixed positive power of X as roughness threshold. The multiplier does not affect the choice of the exponent. All three conditions on balanced boxes, fixed old places and fixed prime supports are uniform in the scale pairs.

Consider the reading exceptions in C07 (7), with target size fraction ε₀. The target and bounded ordinary totals may vary with the fixed residue choices, but must be independent of any remaining information on ρ,τ. For small fixed ω>0 the number of exceptional pairs, summed over the scales, is

    ≪ d₀ X^{2n} log X · V_G(X) · [C_δ ω + C_{δ,ω} ε₀ + o(1)].       (1)

Here and throughout one retains the local normalizations for omitted primes in C07 §3. The leading constants may depend on the original fixed fields and boxes and on the stated exponent parameters. They are uniform in the number, size and precision of the later good-prime prescriptions under the hypotheses there. The error and the starting height may depend arbitrarily on all fixed data. The same bound holds over a subcollection of the indicated scales. A positive proportion of them is needed for comparing to the corresponding lower bound.

The points of the proof are a short divisor majorant of mean order log X and a compact ray group detecting the individual factors of the product. C07 suggested using typical equidistribution of divisor classes on that group and bounding exceptions directly in the original pair variables.

## 2. The one-factor bound with a short divisor prescribed

Put x=ρτ. For each of the following two cases there is a fixed e>0, as small as desired depending on the indicated gap, such that for an integral ideal D of K prime to q and to the original exceptional places, ND≤X^e, the one-factor upper bound on x restricted by D|(x) is

    ≪ d_x X^{2n} V_G(X) · C(D)/ND · E,                            (2)
    C(D)=∏_{p|N_{K/k}D}(1+C/Np).

Here d_x is the prescribed density for x alone, E=C_δ ω for the short logarithmic boundary range of C07 §3.1, and E=C_{δ,ω} ε₀ for all the other cases. As usual an o(1) is allowed in E. Crucially, e for the first case depends only on the **fixed** short-complement gap of §3.1, independently of ω.

Indeed, select a generator a_D of D times one of finitely many inverse-class ideals and balance it by units. Enlarge the original exceptional set once to include those representatives. Write x=a_D t, in the corresponding fixed fractional lattice. The new scale is Y≍X/(ND)^{1/(2n)}, and s=A a_D t. Apply C07 §3 with this small multiplier. At a prime of D the primitive-product assumption and nonvanishing of G on the axes give the good unit condition on G. If D has both components or an inert prime, primitivity makes the count zero. At marked primes already in the support of A use the same unit condition on the opposite component. Additional congruences on t at q are just the corresponding unit residues since a_D is a unit there. The allowed upper bound on e follows from the gap parameters in (8) and the large-support quadratic estimate of that note. The extra factor C(D) is exactly the harmless varying factor in §3.3. One may replace X there by X times the balanced size of A, since this changes logarithms by a factor 1+o(1). Fixed intervals and gaps can be enlarged slightly before applying the bound. In particular the boundary term uses only products of norm X^{n+O(ω)}, never the narrowing gap at 2n. This proves (2) subject to the cited one-factor estimates.

## 3. A short divisor majorant

Take a fixed A₀>d with |N_{K/ℚ}x|≤X^{A₀}. Write τ(I) for the number of integral ideal divisors of I and P⁺(D) for the largest absolute norm of a prime divisor of D, with P⁺(1)=1. Put

    w(D)=1 + 1_{ND≥X^{e/4}} min(X^{e/16}, 2^{A₀ log X/log P⁺(D)}),

where the second summand is omitted for D=1. For every NI≤X^{A₀} one has

    τ(I) ≪_{A₀,e} Σ_{D|I, ND≤X^e} w(D).                            (3)

Sort the prime factors of I with multiplicity by increasing norm. Let J be the longest initial product with NJ≤X^e and B=I/J. If B=1 or its least prime norm p is at least X^{e/2}, then τ(B)≪_{A₀,e}1. All divisors of J are counted in (3). Otherwise NJ>X^{e/2} and at least half the divisors D of J have ND≥X^{e/4}, by pairing D with J/D. For each such divisor P⁺(D)≤p and τ(B)≤2^{A₀ log X/log p}. Also τ(B)≪_{A₀,e}X^{e/16} by the elementary divisor bound. Since τ(I)≤τ(J)τ(B), this proves (3).

For a fixed later modulus q write φ_K(q) for the number of generating residue classes, θ(q)=φ_K(q)/Nq. The reciprocal sum with D prime to q satisfies

    Σ_{ND≤X^e,(D,q)=1} C(D)w(D)/ND ≪_{K,A₀,e,C} θ(q) log X.        (4)

The leading constant here is independent of q for X large enough after q. The term 1 follows by the ideal Mertens product. One may bound C(D) by the product over prime ideals l|D of 1+C/Np for p below l. The additional Euler terms are summable, since Nl≥Np and there are at most two l over p.

For the other term group by dyadic j≤log X/log P⁺(D)<2j, allowing the first interval to begin at 1/e. With y=exp(log X/j) use the Rankin exponent t=C₁/log y for C₁ sufficiently large in terms of A₀,e. When y≥exp(2C₁), the reciprocal sum in this block is at most

    2^{2A₀j} X^{−et/4}
      ∏_{Nl≤y,l∤q} (1+(1+C/Np)Σ_{h≥1} (Nl)^{−h(1−t)})
      ≪_{C₁,K,C}  2^{2A₀j} exp(−eC₁j/4) · θ(q) log y

provided y exceeds all prime factors of q. The last inequality uses Mertens and
Σ_{Nl≤y}((Nl)^t−1)/Nl≪_{C₁,K}1, by t∑(log Nl)/Nl≪_{C₁,K}1. Higher Euler terms are uniformly summable since (Nl)^t≤exp(C₁) and t≤1/2. The excluded factors save at least θ(q). The blocks sum on taking eC₁/4>2A₀ log 2. All remaining D have P⁺(D) below a fixed bound depending on q,C₁. Use the cap X^{e/16} and t=1/2 for their entire sum, obtaining O_q(X^{−e/16}). This proves (4).

At the original exceptional set allow fixed valuations on x. One may discard its divisor choices at those places at a fixed constant cost. The factor θ(q) in (4) will cancel a ray-class factor, so one need not assume the later **unit** congruences have bounded reciprocal-prime sum.

## 4. Restoring the two individual unit prescriptions

Let H be the real hyperplane of logarithmic absolute values of archimedean components with weighted sum zero. Write λ(u) for the vector of logarithms after division by |N_{K/ℚ}u|^{1/d}. Use the compact logarithmic ray group

    C_q = (I^q × H)/{((u),−λ(u)) : u≡1 mod q},

where I^q denotes fractional ideals prime to q. Here the congruence for a fractional element means a unit of the indicated residue at every prime of q. The identity component is H/λ(U_q) for the congruence subgroup U_q of the units U. The component group is the finite ray class group of cardinality h_K φ_K(q)/[U:U_q]. The covolume of λ(U_q) is comparable, up to factors from the fixed roots of unity, to [U:U_q]. All these assertions follow from the unit lattice and the elementary exact sequence for ray classes. We use no archimedean signs since K is totally imaginary.

For d' a divisor of I=(x) let [d'] denote its image [(d',0)] in C_q. Suppose d'=(ρ) with ρ≡r modulo q and ρ in one of the prescribed balanced boxes. Lift the unit residue r to an element u_r of K. Then [d'] lies in the translate by [((u_r),−λ(u_r))] of the image of a **fixed** bounded box in H containing every λ(ρ). This follows by using ρ/u_r≡1. Its Haar probability is O_K(1/φ_K(q)). A continuous nonnegative majorant with that integral bound is obtained by periodizing a fixed continuous compactly supported majorant of the logarithmic box on the identity component, zero on other components, and then translating.

For any fixed q there is a finite set of nontrivial continuous characters χ of C_q and a fixed tolerance η_q>0 such that

    |Σ_{d'|I} χ([d'])| ≤ η_q τ(I)       for every listed χ             (5)

implies that at most O_K(τ(I)/φ_K(q)) divisors are in any of these translates. Indeed approximate the initial continuous majorant uniformly to 1/φ_K(q) by a trigonometric polynomial on this compact abelian group and add the uniform error. Such approximation follows from ordinary torus Fourier approximation on the identity component and finite character orthogonality on the component group. Each character of the component torus extends to the whole group by successively adjoining coset generators and taking the requisite roots. The coefficient absolute values do not change under translation, so (5) with η_q small enough suffices for all the residues. The leading constant stays independent of q.

For a given d' only O_K(1) generators ρ occur over **all** the scale pairs, by discreteness of the unit lattice on that fixed logarithmic box. Their absolute norms fix the scale up to a bounded number of dyadic choices. Then τ=x/ρ is forced. Thus after excluding the failures of (5), the number of factorizations of a fixed x with prescribed residues of ρ and τ is at most

    O_K(τ((x))/φ_K(q)),                                                 (6)

and vanishes unless x has their prescribed product residue. This restores the full residue normalization in (1).

## 5. Negligibility of the exceptional products

The following elementary observation avoids any need for a uniform prime theorem in q. For a nontrivial character χ on C_q put χ(l)=χ([l]) at primes l of K outside q. Then

    Σ_l (1−Re χ(l))/Nl = ∞.                                            (7)

For completeness, the sum of χ([I]) over integral ideals I prime to q of norm ≤Y is O_{K,q,χ}(Y^{1−1/d}+1). To see this choose an integral ideal J prime to q representing each ray class. In that class write I=(u)J, with u∈J^{-1} congruent to one at q, and restrict λ(u) to a fixed half-open parallelepiped for λ(U_q). This counts each ideal with the same torsion multiplicity. The weight is χ([J]) times its character on λ(u). On any dyadic norm range, the region for u after scaling is a fixed bounded region away from coordinate zero, with piecewise smooth boundary and smooth weight. The lattice coset has covolume proportional to Nq/NJ. Ordinary boundary-box counting gives error O_{J,q,χ}((Y/NJ)^{1−1/d}+1) per such shell. The main volume after logarithmic polar coordinates has constant density on the parallelepiped in λ, with the norm providing the radial differential. Hence the main term vanishes if the character is nonconstant on the torus. Otherwise the main volume divided by covolume is identical in all ray classes, since the norm cutoff is Y/NJ, so the sum vanishes by finite character orthogonality. Summing the shell errors proves the bound, stopping once no nonzero lattice point can occur.

By partial summation the ideal series with coefficients χ([I]) stays bounded as its real exponent decreases to 1 from above. The logarithm of the absolute value of its Euler product for exponents >1 is the sum of the real prime terms up to a bounded error. Since the prime reciprocal sum diverges, this implies (7). The terms over primes of relative degree two in K/k are summable. We may therefore take only primes l above good split base primes p, selecting one of the two components per p with maximal summand and discarding any fixed finite set.

Use fixed, sufficiently large finite collections of these split primes for each character in (5), disjoint if convenient. For l∥I the absolute value of the normalized local divisor sum is

    |1+χ(l)|/2 ≤ 1−(1−Re χ(l))/4.

All other local factors have normalized absolute value ≤1. Given x=ρτ in the original pair boxes, l∥I occurs whenever precisely one of the two factors has valuation one and the other is a unit there. The further requirement that both factors be units at the opposite component gives a subevent of additive density ≫1/Np, on which G(Ax) is automatically a unit modulo p. Indeed the product has only one component vanishing and the cubic has no roots on the axes. This remains a lower bound up to a fixed factor in the independent local measure conditional on G(Ax) a unit.

Consequently the expected product of the displayed upper factors in that measure can be made arbitrarily small by (7), using only fixed finitely many additional primes. The joint upper sieve on pairs for G(Aρτ), with any prescribed conditions at these fixed primes, bounds the corresponding counts by a fixed constant times the additive pair volume, d₀, the product V_G(X), and the finite conditional probabilities. This uses the upper blocks on the remaining primes exactly as in C07 [marked.md](../C07/marked.md) §5. The local zero probability at a good prime of norm Q is ρ_{G,p}/Q+O(Q^{-2}), since multiplication by a unit is invertible and double opposite nonunits cost O(Q^{-2}). Thus the constant does not grow with the added finite collections of exceptional tests. The fixed congruence errors may grow arbitrarily before X increases. In particular one can sum the finite polynomial in local indicators bounding each normalized absolute character sum. Markov's inequality and a union bound over (5) prove that the failed products, counted in the **original pair measure**, cost

    o(d₀ X^{2n} log X · V_G(X)).

The limit is taken for fixed q, with no required uniform rate. This step uses no reading condition, no norm-prime condition and no divisor estimate on the exceptional products.

## 6. Completion of the count

First fix individual unit residues of ρ and τ. Apart from the original fixed conditions their density is (Nq)^{-2}, whereas their product condition has density (Nq)^{-1}. By (6), (3), (2) and then (4), the count of the remaining bad pairs is at most a constant times

    X^{2n} V_G(X) · E · (Nq)^{-1} · φ_K(q)^{-1} · θ(q) log X
       = X^{2n} V_G(X) · E · (Nq)^{-2} log X.

Apply the bound separately to the two cases in §2 so that the coefficient of ω stays independent of the small gap ω. Fixed exceptional densities cost a fixed factor. Sum over any allowed pairs of residue classes, even when their product residues coincide. This proves (1).

The use for selector searches is to discard reading exceptions on the G edge, using a marginal in the two divided variables. For the triangular construction let Z be the actual normalized G indicator and x,y upper majorants of the two other edges. Cauchy bounds the exceptional mass by (E Z·1_bad)^{1/2} (E Z·(E_b x_{ab} y_{bc})²)^{1/2}. The second factor is bounded by the five-edge majorant of C08 [selectors.md](../C08/selectors.md) §6. The first uses (1), also after averaging over scales. This application requires the exception to be independent of the b vertex. One cannot simply use the product count to infer joint Frobenius independence. The estimate is also silent about relations involving the individual norm-prime columns.

## 7. Scale of roughness

In the independent two-input character estimate of C08 [rough.md](../C08/rough.md) §§3–4, taking the smaller of the two scales gives a level up to X^{c n} for an absolute small c>0 throughout the indicated dyadic range. For example the nontrivial-conductor term after dividing by the pair volume is bounded by log powers times

    Z^{−1+η} + D^{3+η}/min(R,T)^{2n},

which gives a fixed power saving in the second term at D=X^{n/10}. The multipliers of height X^{o(1)} cause no change. The large-prime truncation orders can be absolute if the two weighted small-prime polynomial masses have bounded ratio by an absolute constant. For fixed k one may take all primes below a sufficiently large field-dependent threshold as prescribed initial places. On every remaining block the sums of the local root densities are then bounded by an absolute constant by Mertens for the cubic field, and the block factorial errors give the requisite fixed ratio on choosing the truncation orders. Initial small-test comparison parameters and the starting height may still depend on the fields. Under these hypotheses the roughness threshold is X^{c' n} for an absolute c'>0. Then G(s) has at most ⌈4/c'⌉ fresh prime factors, by its norm O(X^{3n+o(1)}), independently of n. This observation concerns the angular estimate and the normalization of its small-test input, independent of whether any further arithmetic conditions are compatible.
