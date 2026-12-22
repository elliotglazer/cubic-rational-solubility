# Rank exclusions in the weighted one-prime search

This is a proposed combination of C06 [asymmetric.md](../C06/asymmetric.md) with [concentration.md](concentration.md) and C07 [quadric.md](../C07/quadric.md). It uses the latter's quadratic count for large sign supports. It admits a common large prime P and a fixed list of small multipliers t_i as in C07 [affine.md](../C07/affine.md) §1. The word “fixed” includes arbitrarily large height depending on the finite list, without any prescribed relation to the eventual large search scale.

## 1. Setting and result

Use the assumptions of concentration.md. Write G_i(v)=G(t_i v), 1≤i≤h, with nonzero t_i in the fixed quadratic algebra, and X the large v scale, Y=X^n. Assume all G_i are pairwise nonproportional and coprime to P. All sites where t_i is a nonunit or a coefficient or resultant is bad are treated among original or fixed additional local conditions F. At these assume the exact prescribed P-v conditions and, for each row i, the corresponding exact local s_i=t_i v densities needed by C07 §3 and C06 §2. In particular the sign-marker conditions of C07 are required where sign probes are used. We spell out normalizations at these sites in §4. For a convenient sufficient version assume each t_i is primitive outside the original exceptions, s_i primitive there, the initial lattice changes supported on the original exceptions, and the v-patch at F a finite union of exact balls of additive density d_F. At original exceptions take all archimedean sizes and local orders in fixed bounded ranges as discussed below.

Let R_i denote the true roughness condition on G_i at good primes through Y^β. Exclude repeated primes, higher absolute degrees, and coincident underlying rational primes of G_i as in oneprime §3. For each i impose any fixed finite number of the following rank exclusions.

* Ordinary evaluations of the fresh G_i-primes in d independent characters, for a combination with coefficients not all equal.
* Sign evaluations of the fresh split G_i-primes in d independent sign characters, for a nonzero combination in arbitrary orientations.

In each case exclude membership of any such combination in a prescribed subset of size ≤ε·3^d. The set can depend arbitrarily on i, on the old or marked data, and on any *fixed* norm-prime readings. Total ordinary vectors must be specified up to bounded ambiguity as in C06 AB. Thus, for the single P-prime, ordinary readings prescribed by its product law are allowed in the targets. The assertion does not treat a target depending in some additional way on the large input v.

Fix β>0 small as in concentration.md, and 0<ω<1/20. The Maynard exponent α can be taken arbitrarily small after β,ω, then h sufficiently large, including α/√h<β. Write L,L_i for the Maynard weight and the weight with coordinate i detected, M for the independent local expectation conditional on P units, and Prob_* for the normalized L²-weighted prime search. Thus the denominator is bounded below by a constant times

    A₀ · 𝔖 C_S · M(L²)/(3 log Y),                                      (1)

with all fixed local data included as in oneprime. In particular the additive d_F and the inverse P-unit probabilities at F occur in the first three factors. We claim

    Prob_*(R_i and some rank exclusion for row i)
       ≤ [C_β ω + C_{β,ω} ε + o(1)] · (α/β)(log h)/h.                  (2)

The constants may depend on the original fields, original patches and the fixed number of rank exclusions per row. They are independent of h, the growing list of probes and the size of the additional fixed support, under the normalization assumptions. In particular the first constant is independent of ω. The estimates are in the usual successive limits, with X last. A threshold may depend on every fixed datum. The rank bounds of C06 are used with fixed t_i, hence exponent zero for the small multiplier there.

For any group I in concentration.md, sum (2) and use Markov's inequality at μ_I/2. Together with the centered variance bound there, the probability of having no successful row of this group, after all rank exclusions, is at most

    C exp(−c s log s) + C_β' ω + C_{β,ω}' ε + o_h(1)+o_X(1).         (3)

The term o_h(1) is at fixed group count, β,α,ω and fixed field data. Thus one can obtain simultaneous success for exp(O(s)) distinct groups at β=b/s and fixed b as follows. Take s sufficiently large for the first term, then ω sufficiently small for the second term and α small enough to pay for all new modulus levels. Choose the probe dimension and resulting ε to beat the third term. Increase h as needed so that every group has the required mean and the finite-list errors are harmless, then enlarge the fixed small-prime set and take X sufficiently large. The order of choosing h and probe dimension can be reversed if the local preparations so require, provided the constants in (2) are uniform as indicated. The construction of compatible old data for all choices in this order is a separate problem. There is no requirement that β or the field degree decrease with ω.

## 2. The rank upper bound on a linear lattice

For an actual surviving row i one has L=L_i, by α/√h<β. Thus the upper bound can use the nonnegative weight L_i². For the support D in C06 AB, the congruence lattice has index ND and ND≤Y^{2−ω} in its short range. Every prime dividing D has norm ≥Y^β and is away from the additional tests. The primitive skew-lattice total remains negligible with L_i² inserted. Indeed each factor of an expanded Maynard monomial at an untested prime costs O(1/Q); their sums are fixed log powers. All primes at which the corresponding test holds divide a nonzero product of the finitely many forms in the row list. Its norm is at most Y^{O_h(1)}, so the remaining divisor costs are Y^{o(1)}. This argument is valid with the fixed multipliers by irreducibility, and only on actual v in the skew estimate. It also discards the exceptional-factor deletions of §1 using the power savings in oneprime §3.

On the other D lattices C06 AB3 permits further congruence modules of norm ≤Y^{c(ω)} for a positive c(ω). Choose an upper block polynomial for simultaneous P and G_i units at all retained primes up to Y^b', with 0<b'<β and a fixed sufficiently large **absolute** order. Choose b' depending on β,ω sufficiently small. Require 2α plus its power level to be smaller than c(ω), and then α/√h<b'. The resulting polynomial times L_i² has the required modulus bound. Its coefficient and absolute local density costs are fixed log powers, by the same expansion as in concentration.md §2. Counting the congruences gives the independent additive local expectation times the volume d_F Y²/ND, up to a fixed geometric constant and a power error. Use the support of a smooth majorant with nonzero volume bounded relative to the initial patch. No lower polynomial for the rank estimate is needed.

The local expectation is bounded by an absolute constant times

    M(L_i²) · ∏_{Q≤Y^{b'}} u_P(p) · V_i(Y^{b'}),                       (4)

where the products omit the original and additional fixed primes, and V_i is C08's conditional probability product for G_i given P a unit. We give the local proof in §3. By C08/maynard (5),(8),

    M(L_i²)/M(L²) ≪ c_i α (log Y) (log h)/h,
    V_i(Y^{b'}) ∼ e^{−γ_E}/(c_i b' log Y).                           (5)

Both factors use the **same c_i**, even if many additional primes were omitted. The intrinsic product in (4) is asymptotic to e^{−γ_E} 𝔖 C_S/(b' log Y) with original finite factors treated as in (1). Since α/√h<b', conditioning through the tested cutoff includes every prime in L_i. One may define M(L_i²) with the further G_i conditioning on that support, or with P conditioning alone. The difference uses only O(1/Q²) local changes for every undetected coordinate, summably negligible after taking the fixed small-prime threshold large. Thus after division by (1) the upper bound per lattice is

    ≪_{β,ω} (α/β) ((log h)/h) / ND.                                  (6)

The constants in this step may include fixed powers of 1/b'. For the boundary estimate of C06 the lattice instead has ND≤Y^{3/2} and one uses the argument with a fixed exponent gap, for instance 1/3. The cutoff b' in that use depends only on β, and α is taken below both allowed bounds. Thus the boundary constants are independent of ω.

Sum (6) exactly as C06 AB3. In an interior reading test use Chebotarev on a single prime with nonzero coefficient after the others are fixed, giving a factor O_β(ε)+o(1). The remaining reciprocal sums are bounded in terms of β, since every fresh norm exponent is ≥β and the total is ≤3+o(1) for fixed multipliers. The narrow boundary uses a complementary product with exponent in an interval of width O(ω) about 1, hence the factor O_β(ω)+o(1) by Mertens. For ordinary combinations subtract a common trit first, translating the target by the known total. These arguments prove (2) for the ordinary test and for the short and boundary sign supports.

## 3. Independent local expectation with a detected index

We record the details permitting both additive residues and the quadratic count below. At a good p let ν_p be the normalized local model on the underlying variable. Write A_p for survival of the two tests P,G_i and β_p for its failure probability. We need the following properties:

1. β_p=O(1/Q). Conditional on A_p the v residue is uniform among its surviving values.
2. For any undetected extraneous form G_j the probability of its zero is g_j(p)+O(Q^{-2}), with g_j defined by conditioning the additive model on P units only. Its intersection with A_p failure, or with a distinct G_{j'} zero event, costs O(Q^{-2}).

These are immediate on the additive model, since distinct projective root sets meet only at the origin. The probability product for ν_p conditioned on joint survival gives the same leading Maynard moment as conditioning only on P units. For an explicit check with the positive upper block polynomial, expand L_i² into the local centered factors of C08 (3). Denote a monomial's local product by Z_p, with Z_p=1 at an unused prime. Each factor for index i is the deterministic h_i(p). A single undetected factor has expectation O(Q^{-2}), two different undetected factors have product expectation O(Q^{-2}), and two on the same coordinate have expectation h_j(p)+O(Q^{-2}). At a used prime the difference

    E_{ν_p}(Z_p 1_{A_p failure}) − β_p E_{ν_p}Z_p

has size O(Q^{-2}). This follows from the two properties and the factor bound. It vanishes at unused primes. Apply the multilinear block formula of C08/maynard §3: the constant part is at most the product of survival probabilities times a fixed constant, and every term involving a nonempty derivative has one extra O(Q^{-2}) for each differentiated prime relative to the corresponding unused coordinates. More explicitly the derivative of each upper polynomial at the β_p has absolute value at most ∏(1+β_p)=O(1) on its block, and its block survival is bounded below by a positive constant. The resulting relative cost per differentiated prime is bounded by an absolute constant. The simultaneous upper orders can be fixed to control the product of block errors by the convergent factorial series. To guarantee these block constants uniformly, take the fixed small-prime threshold beyond the individual Mertens thresholds before sending X to infinity, as in concentration.md. The sums of 1/Q on each later halving interval are then bounded absolutely.

For the full expansion, exceptional terms (including a collision in an undetected index) total at most

    O_{h,F_M}(Σ_{retained p}Q^{-2})
          (log R)^{h+1} c_i² ∏_{j≠i} c_j

times the model's survival product. Here F_M denotes the chosen Maynard test function. Indeed discard its simplex restriction for a bound, use the two matching centered factors at an undetected slot or the two independent deterministic factors at a detected slot, and majorize the exceptional Euler factors by 1+O_h(Q^{-2}) as in C08 (5). The leading moment is (log R)^{h+1} c_i² (∏_{j≠i}c_j) J_i(F_M). Its integral is positive for each fixed h. The relative exceptional cost can be made less than, say, one tenth by taking the fixed small-prime threshold sufficiently large **after** h. There is no accumulated factor growing with the list of omitted good primes. This proves (4) and the analogous bound with the actual probability product ∏ν_p(A_p) in the quadratic model.

## 4. Large sign supports and the fixed multipliers

For the sign support ND>Y^{2+ω} use the quadratic argument of C06 AB §2 and C07/quadric §3.2. To prevent size-dependent constants assume the t_i directions have been kept in a common compact archimedean patch where the two quadratic-field components are balanced and the G_i linear factors at the v patch stay away from zero after scaling. This is possible for repeated representatives obtained by approximation about permitted archimedean values. Unit balancing over k then gives scale T_i with

    |N_{K/ℚ} t_i| ≍ T_i^{2n},     ‖s_i‖ ≍ T_i X

componentwise, with the same comparison constants for all i. Clearing the coefficient ideals of t_i by k-scalars can put their contents in a fixed class list, supported at the original exceptions and with bounded orders there. Such changes preserve the projective conditions and alter the cubic outputs only by cubes. If other fixed orders at original places are required one needs the stated bounded patches there. No a priori bound on the resulting T_i is needed as X increases after the t_i have been chosen.

Write L_G for the cyclic cubic field of G, E=L_G K. As in C07 use the representation ℓ(s_i)=b z' bar z' on the trace plane. At ordinary good primes used for the sieve one has t_i and b units. The latter follows by the lower bound Y^β on all fresh primes, since b contains only fixed factors and the fresh complement. The unrestricted density κ_p of the six-variable quadric is 1+O(Q^{-2}). On residues giving G_i a unit, the pushforward to v of the normalized local density is the uniform additive residue density times

    κ_p^{-1} ∏_{λ|p in L_G} (1−χ_{E/L_G}(λ)/Nλ).                    (7)

This is the same fixed fiber computation as C07. On nonunit residues its size on **each** v residue is O(Q^{-2}). For a verification, the norm-fiber cardinality above a point of the cubic algebra modulo p is O(Q³). Each component with residue field size q has at most 2q preimages under the split product or unramified quadratic norm map, including the zero target. Each nonsingular z' residue has normalized density O(Q^{-5}), and the zero solution contributes O(Q^{-4}) by scaling the six variables, as in C07/quadric §2. Thus any pair of coprime projective line tests has joint probability O(Q^{-2}). In particular an undetected G_j exclusion has probability g_j+O(Q^{-2}): off the origin its line is disjoint from the G_i roots, and (7) differs from 1 by O(1/Q). The origin contributes only O(Q^{-2}). The two properties of §3 are proved.

Use the upper product sieve in the underlying z' variables with the same L_i² inserted as a polynomial in the v residues. Every good prime test now depends on z' modulo p only. Take a cutoff exponent b' small in terms of β,ω and the quadratic counting power level, then α sufficiently small. The total level of L_i² and these blocks is Y^{2α+C b'}, and can be taken below any preassigned power threshold by these choices. Each modulus of norm D' costs at most (D')^6 residue sets and each array of tests has at most fixed divisor and log-power coefficient costs. In the quadratic lemma (2) of C07 take these exponents small enough that counting all residue sets and summing over the level still leaves a power saving in the averaged error. This is possible because the fresh complementary bound Y^{1−ω+o(1)} gives a fixed power gap in its hypothesis M≤Λ^{1−σ}. The fixed local moduli are permitted by taking X sufficiently large; any dependence in their power-saving errors is immaterial. The L_i² expansion is used **after** bounding actual survival by the upper blocks times the nonnegative L_i², so the signs of its monomials do not lead to a reversed inequality.

The main-term calculation of §3 applies. Combined with the unrestricted κ_p, the local survival product is exactly the one in (4) times the quadratic fiber factors of (7) without κ_p^{-1}. At a fixed good p in F the same fiber factors apply, after specifying the exact local orders. More explicitly, the chosen z' ideal is supported on the fresh sign support up to fixed class representatives, so z' is a generator at these good places. In the expression ℓ(s_i)=b z' bar z', b already carries the full orders of the components of ℓ(s_i). If their sum with residue degrees is h_p, dividing out the components of b in the local norm fibers multiplies the additive s_i measure by Q^{h_p}, retaining exactly the factor in (7) before normalization. This holds for unit conditions as well, including every fixed small-prime omission. At a split marker where sign constraints are imposed one also uses the unit scaling of the two z' components in C07, which fixes s_i and therefore every test on v. It gives the required ε gain under the independent marker hypotheses there. The factor Q^{h_p} cancels the corresponding ideal norm in the reciprocal b sum. All these fiber factors on retained and omitted good primes together have bounded product by the two Mertens products for E,L_G, independently of F. It is important here to include the omitted-prime fiber factors too.

Multiplication by t_i transports any fixed v ball to an s_i ball with exact additive Jacobian |N_{K/k}t_i|_p, also when t_i has a nonunit component. Thus over the finite places the total v-patch density becomes d_F/|N_{K/ℚ}t_i| up to the fixed original factors. This cancels the T_i^{2n} in the quadratic archimedean volume. The trace count and norm restrictions can use a fixed balanced majorant for s_i/(T_i X), so its implicit constant is independent of the normalized t_i direction. At good primes where t_i is not a unit the required divisibility in s_i has already been imposed with its own Jacobian. Under the hypotheses of §1 there is no reciprocal loss attached to the number of these primes. At any old primes with several component orders one can use the same cancellation provided the uniform residue-fiber calculation just given applies, or include finitely many bounded exceptional orders in the fixed constants.

Finally sum over the complementary ideals of b as in C07. The number of fresh factors is bounded in terms of β. They all have norm ≥Y^β, so the reciprocal sum is bounded in terms of β alone at fixed fields, including the empty complement. The scale T_i is fixed before X, so it only changes the total exponent by o(1). The result relative to (1) is at most

    C_{β,ω} ε · (α/β) (log h)/h + o_X(1),

by the same cancellation in (5). This proves the last part of (2).

## 5. Limitations

The conclusion provides at least one surviving representative in each required label group for the **same large input v**. The rank estimates concern the moving G_i primes row by row. They do not require independence between different rows. They allow different prescribed forbidden subsets for different rows. They do require the old local conditions, including congruences on v, to be jointly realizable before the analytic step. Likewise the total ordinary relation and any nonabelian cochains which depend on the terminal prime of P must be resolved separately. This calculation does not prescribe the reductions of multiples of an elliptic point at arbitrary markers.
