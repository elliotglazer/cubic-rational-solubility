# Simultaneous rough detections after a single prime

This is an application of [fulllevel.md](fulllevel.md) (9) to C08 [maynard.md](../C08/maynard.md) §§1–4 and the proposed elliptic variation of the H labels. It gives an analytic statement under those inputs. The elliptic construction, the identifications of the class group data at the fixed tests, and the lower rank or spin conditions are separate.

## 1. Setup and assertion

Let P be one irreducible binary cubic subject to the prime and fixed-patch hypotheses of oneprime.md over k, Y=X^n. Let G_i, 1≤i≤h, be a fixed family of pairwise nonproportional irreducible binary forms of degree three on the same input lattice, also nonproportional to P. Assume all denominator, bad resultant and small primes and the required local conditions have been treated compatibly at fixed places. On the remaining primes write E_{iv} for the zero test of G_i modulo v, including the origin. Use local probabilities g_i(v) under additive measure **conditioned on P being a unit**. Thus if there are ρ_i(v) projective roots and Q=Nv,

    g_i(v)=ρ_i(v)(Q−1)/(Q² u_P(v)),      g_i(v)=ρ_i(v)/Q+O(Q^{-2}),

where u_P is the intrinsic plane unit probability. Tests of different i are now disjoint at v. These facts are sufficient for the independent-model argument of C08 §§2–3. All local correlations there still have O(1/Q²) cost. Define the Maynard polynomial L by C08 (3) using these g_i(v), level R=Y^α and the function of C08 (8). Use the rough cutoff z=Y^β with α h^{-1/2}<β. Let N_I count true rough successes among an index set I, i.e. absence of E_{iv} at all good v with Q≤z. Normalize expectations on the original plane by the prime indicator of P times L² and the smooth input weight. Denote this probability by Prob_*.

Fix once and for all the tolerance in fulllevel (9) small enough for two-sided bounds, say factors 1/2 and 2. Let θ>0 be the resulting level. Take

    2α+C sβ < θ                                                        (1)

for a sufficiently large absolute C and a sufficiently large integer s. The size of h may be increased arbitrarily with all parameters still fixed before X tends to infinity. If |I|/h tends to a fixed positive constant, put

    μ_I = e^{−γ_E} (α/β) (|I|/h) (log h)/4.

Then

    Prob_*(N_I=0) ≤ O(exp(−c s log s)) + o_h(1)                       (2)

in the successive limits X large after the fixed places have been taken sufficiently large in terms of h, and h large at fixed α,β,s and fixed group fraction. The exponent and implicit constant in the first term are absolute. One can use (2) for any fixed number of groups simultaneously by a union bound. In particular, if β=b/s for a sufficiently small fixed b>0, then any number of groups bounded by exp(O(s)) is permissible for all sufficiently large s. Make all groups of comparable sizes after fixing their number, and take h sufficiently large afterwards. The exponent b is independent of the number of groups, the field degree and s under the progression input of fulllevel §4. The conclusion is positive mass of inputs with at least one successful G_i in each group and P prime in its prescribed product class. It allows imposing at least any fixed number of successes per group by the same estimate or subdividing groups.

## 2. The nonnegative polynomial

Write L_i,L_{ij} for the Maynard polynomials in which the indicated local E tests are replaced by zero at their coordinates. On actual survival of i, or of i,j respectively, these coincide with L because α h^{-1/2}<β. For each i use the lower rough sieve V_i from C08 §3. For each pair of distinct indices use the joint upper rough sieve U_{ij} there. Their levels are ≤z^{C s}. Let R_i be the exact indicator of survival. Thus

    V_i≤R_i,         U_{ij}≥R_i R_j.

For μ=μ_I>1/2 the following polynomial is nonnegative **pointwise**:

    D_I = μ² L² + (1−2μ) Σ_{i∈I} L_i² V_i
                  + 2 Σ_{i<j, i,j∈I} L_{ij}² U_{ij}
          ≥ L² (N_I−μ)² ≥ 0.                                        (3)

This follows by expanding the square of the true count, using R_i²=R_i. In particular the diagonal needs no squared sieve approximation. Every monomial of D_I is a test of type fulllevel (1), with level ≤Y^θ by (1). Intersections of different lines at one prime are origin tests. For completeness, after expanding the factors (g_i(v)−E_{iv})/(1−g_i(v)), a prime not attached to an actual test in a monomial costs O(1/Q), and summing such choices costs a fixed log power. For the primes attached to tests the number of assignments costs a fixed divisor power depending on h. The exceptional block in a lower polynomial can likewise be included with at most a log-power loss. Thus the coefficient conditions hold for L² and D_I. No growth estimate for the coefficient exponents as h increases is required.

Let M be the conditional independent-prime expectation of fulllevel (9). The computations of C08 §§2–4 give, uniformly in all indices of the fixed list, with E_s=O(exp(−c s log s))+o_h(1) after enlarging the fixed small-prime threshold,

    M(L_i² V_i)/M(L²) = (1+O(E_s)) μ_I/|I|,
    M(L_{ij}² U_{ij})/M(L²) = (1+O(E_s)) (μ_I/|I|)².

Indeed conditioning on off-P units simply changes all local probabilities by O(1/Q²) and the distinct events at v now have empty intersection. The model still has constants c_i satisfying the corresponding Mertens formula, canceled by the one-factor normalization in C08 (6). The relative errors from the independent blocks are bounded independently of the total number h because only one or two detected coordinates enter each block. To make this last assertion independent of a growing list of fields, first fix the list and include all primes up to a threshold beyond the Mertens estimates for each cubic root field. All later logarithmic halving blocks have bounded sums and survival products bounded below, uniformly in the detected pair. The other errors in C08 (5)–(8) may depend on h before taking that threshold sufficiently large. Substituting in (3) gives

    M(D_I)/M(L²) ≪ μ_I + E_s μ_I².                                    (4)

Now apply fulllevel (9) directly to D_I for an upper bound and to L² for a lower bound. The denominator M(L²) is asymptotic to a positive constant times (log Y)^h for each fixed list and patches, so the additive errors are negligible. By (3) and (4),

    Prob_*(N_I=0) ≤ Prob_*(|N_I−μ_I|≥μ_I)
                    ≪ 1/μ_I + E_s + o_X(1),

proving (2). A threshold N_I≤μ_I/2 costs just a factor four. The relative tolerance of (9) applies to the **whole** polynomial D_I. Using its estimate on the individual moments before subtracting them would lose the required accuracy.

## 3. Conditions for the elliptic application

For H_x(t_i) in a fixed cube class and G_i(v)=G(t_i v) as suggested by C07, one must obtain enough distinct projective ratios t_i. If t_i are on a smooth genus-one curve H(t)=λ_x Z³ with a rational point of infinite order and fixed local neighborhoods attained by a rational point, one can choose arbitrarily many such ratios while preserving these neighborhoods. Indeed translate this point by multiples of the infinite-order point in the elliptic group structure. The product of the finitely many local groups, including archimedean groups, is compact. A sequence of nonzero multiples approaches the identity by taking differences of convergent subsequences, and infinitely many distinct multiples are obtained. Each projective t has at most three preimages on the model, and finitely many zero or bad algebraic directions may also be removed. Repetitions with a proportional transformed G are finite per previously chosen form, since any projectivity preserving the three geometric roots acts faithfully by permutation on them. The action of K^×/k^× by multiplication on a quadratic plane is faithful, so only finitely many ratios are forbidden at each step.

This observation applies to each fixed group of indices and each finite set of local neighborhoods permitting the construction. It does not automatically guarantee a compatible simultaneous P-patch at every newly forced prime. In particular one must account for the fixed primes of the t_i, any denominators or content of G_i, and the simultaneous avoidance of unwanted roots. At sufficiently large primes where each integral primitive form reduces nontrivially, at most 3(h+1) projective directions are excluded by the list and P, so the new common patch exists by direct counting. At smaller primes one needs the prescribed local choices before increasing the list, for instance by clustering the t_i at a permitted value in each group. The unconditional assertion about the elliptic curve here is only the elementary repetition at admissible neighborhoods.
