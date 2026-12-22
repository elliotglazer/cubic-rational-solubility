# C07. Recovering the sieve density in common-product rotations

This is a proposed analytic refinement of [C08/rough.md](../C08/rough.md) and [C08/rotations.md](../C08/rotations.md). It retains the assumptions on fixed-field prime weights and comparison in paper/normprimes.tex (NP), the marked Siegel–Walfisz argument of rotations §2, and the sparse large sieve and power-scale comparison of notes/reverse-primesieve.md (RP) §§2–3. What follows explains the extra uniformities and the removal of the small-prime losses. It makes **no distribution claim for the separate prime factors of the third cubic**.

## 1. Sifted counts

Use the setup of rotations. Write n for the degree of k, K/k for the quadratic algebra of the inputs, P,H,G for the three irreducible binary cubics, N for their common input scale, L=log N. The chosen finite patches, marked support W, norm fields and Frobenius data are fixed. The marked components of v and t vanish at the same primes above W as there. Write m for the marked base ideal on one input and M=Nm for its absolute norm. Assume M≤exp(O(L^θ)) for fixed θ<1/2. At the other input we write m′ and M′. Then one can require the two specified prime factors of each norm in the separated power ranges below. Take both inputs with the prescribed patches and marked conditions, and G(vt) rough to N^δ for sufficiently small fixed δ>0, with the simplicity, absolute degree and disjointness conclusions of rough.md. The number of different pairs is

    ≫ N^{4n}/(MM′L³).                                                (1)

The implied constants can depend on all fixed data. The exponents of the marked primes are allowed to vary within the stated range. In particular this replaces the larger log loss of rotations (2) by the upper sieve order. It only claims this for the fixed patches and fields. No uniformity as the number of auxiliary fields grows is implicit.

## 2. Sparse progressions with a prescribed marked part

Here is the change to RP §2. If the second prime weight is obtained by norm pushforward from a fixed field F as in NP:eq2, work first upstairs with F. Let q* be a fixed modulus times any ideal on the fixed marked support upstairs with norm ≤exp(O(L^θ)). In the definition of E(d) in RP §2 use the modulus q* times the extension of d to F. One still has

    Σ_{Nd≤B^a} τ(d)^C E(d)/Nd ≪_{C,A} L^{−A}.                       (2)

The ideal d may have additional powers at the marked primes. The bounded-product and bounded-power variants of RP hold as well. We always take log B comparable to L.

Indeed, after the multiplicative Fourier expansion for a generating class the relative residue error is bounded by the sum of absolute character errors, with no factor φ(q*) beyond the number of distinct characters in the sum. The compact angular completion in RP may be used here, choosing the same completion for each primitive finite part and each inflation, since the action of the finite part on global units is unchanged. Excluding prime divisors of the modulus costs nothing at these scales after taking a sufficiently small a. For a primitive conductor f put

    f₁=f/(f,q*).

Every occurrence forces f₁ to divide the extension of d. In particular the weight of this conductor in (2), after summing d, is ≪(Nf₁)^{−c} L^{C′} by the contraction and divisor count of RP. Explicitly, the contraction divides d and has norm at least (Nf₁)^{1/[F:k]}. Removing this divisor from d costs its reciprocal and a divisor power, which is absorbed by halving the exponent. For bounded products and powers use the same argument on their product, reducing the exponent once more. For Nf₁>L^J use the Vaughan estimate of RP over **all** primitive conductors of norm ≤B^{a₁}. This range contains the marked moduli for large B after decreasing a. That estimate bounds the sum of absolute prime sums over the whole family by the archimedean length times a fixed log power, so there is no remaining factor counting the marked characters. Choosing J sufficiently large gives the required saving.

For Nf₁≤L^J group by the ideal f₁ before applying the prime theorem. Each such conductor divides q* f₁. The marked progression estimate of rotations §2 in F applies to this modulus. Its error has arbitrary logarithmic saving **per residue relative to the marked additive density**, and the unmarked part is polylogarithmic. The same holds for any fixed extra log power in an archimedean mesh. Summing over the generating classes against one character would not alone suffice because there are many marked characters. Instead use the following grouped version. At each prime of the marked support the finite characters in this range for a fixed f₁ are all inflations from the corresponding component of q* f₁, or the difference between all such characters and the inflations from its immediate predecessor, when that prime divides f₁. At unmarked primes the same statement with the exponents from q* f₁ holds. Restrict to the common modulus with the original testing modulus by taking the componentwise minimum exponent. Character orthogonality, or inclusion-exclusion on these predecessor exponents, therefore expresses the **signed** low-part sum at the selected residue as a sum of normalized errors in progressions modulo divisors of q* f₁. There are at most τ(f₁) such terms. The main term is removed with the trivial character. At the fixed local balls one can take the initial fixed modulus deep enough once, or refine the finitely many terms there. This argument is applied to prime elements in a fixed box, before any angular expansion. Thus it costs no multiplicity for the marked characters. The total number of f₁ and the total reciprocal d weights cost only fixed log powers. The exceptional real character in the prime theorem has bounded primitive conductor at every marked prime and hence polylogarithmic conductor in this calculation, exactly as in rotations §2. This proves (2).

The same (2) holds for NP's image measure on a cubic norm field, even for a fixed nonabelian Frobenius prescription. In the pushforward description, each generating residue downstairs is the image of equally weighted generating residues upstairs by the local norm argument of NP. Summing the relative bounds times those probabilities gives the same relative bound. The inverse image of a scaled archimedean box is approximated by upper and lower unions of inverse-log mesh boxes. The extra errors are controlled by (2) with larger saving and by the relative main volumes of the boundary tubes, as in NP. One can alternatively restrict throughout to the abelian second-prime data of RP.

## 3. Marked planes at power separation

On a single norm plane use N=AB, T=B²/A and B^ε≤T≤B^{2ε}, with ε sufficiently small as in RP. Keep R=L^D very large compared to an arbitrary prescribed small-test cutoff Z=L^J. Here D is chosen last among fixed log exponents. We claim the marked version of NP:eq6,eq11 with mass N^{2n}/M and with the fixed-size-per-prime small tests of rough §2. In particular for each archimedean patch and **each such B** the weighted mass subject to the intrinsic norm-prime restrictions and marking is ≫N^{2n}/M. A joint upper or lower polynomial for further small tests has mass comparable to this scale times its product of independent local survival probabilities conditional on intrinsic survival, as in rough §2.

For the lower model use the good lattices and last minimum bound in rotations §2. Its effective spacing parameter T/M^{1/n} now exceeds a fixed power of B. Every block sieve modulus for the tests up to R or Z is polylogarithmic. Thus the same local density products and the same primality-content tail estimates apply with room to spare. For a small-test polynomial one uses the block comparison in rough §2. All the small-test polynomials have polylogarithmically many terms, so for the bilinear comparison it suffices to work termwise with arbitrary prescribed logarithmic saving.

Here are details of that comparison to make explicit the needed uniformity. Put x=b×b′, I=c(x), a=t x in the second moment of NP:eq11. The target bound for the moment is

    o(B^{6n} T^{−n} M^{−2} L^{−A})

for an arbitrarily prescribed fixed A. The proportional pairs cost O(B^{6n} T^{−2n} M^{−1} L²) as in rotations. For the independent pairs use the content cutoff D₁=B^{C₁ ε} of RP, with C₁ sufficiently large first, then ε sufficiently small. Its power-saving tails absorb M^{O(1)} and all the extra log powers even upon dropping the marked restrictions. In a retained archimedean shell of normalized cross lengths u_v and product u as in RP, a candidate content has the form

    I=m h,       Nh ≍ T^n u / M.

The divisibility by m is forced by the two marked line tests. There are boundedly many t per candidate in each shell. Impose exact content at W and use the Möbius factor j off W with N(Ij)≤D₁. The marked local computation (1) of rotations for each p in W gives the joint additive upper bound

    ≪ 1/(M³ (Nh Nj)²)                                                (3)

for the two marked unit-line tests and the cross congruences. Here h **includes** the excess powers over m at W. The testing modulus divides m² h j times fixed and polylogarithmic factors, since v_p(x) at W is v_p(m)+v_p(h) and one needs v_p(m) further digits to check the line. Auxiliary polylogarithmic tests are off W. On their intersection the same (3) holds. Conditioning on the local prime or rough measures costs at most a fixed log power. At W those measures coincide and, away from W, the difference in total variation on this event is bounded by (3) times a fixed log power times R^{−1/3}. This follows from NP:eq10 as in RP §3, since the testing modulus has O(log B) prime divisors and all primes where a local component may differ have norm >R^{1/3}. The marked calculation is independent of those primes.

For the rough measure at these moduli use RP's relative residue estimate, excluding primes of the test modulus first and applying the elementary rough sieve to the others with its Möbius cutoff a sufficiently small power of B. All moduli have norm ≤B^{C₂ ε+o(1)} before that cutoff, and the marked factor B^{o(1)} causes no change to the packing or to the relative lattice error. The comparison to prime residues uses (2) on the unprescribed part h j and auxiliary factors, with the prescribed part containing m². To verify the summation, the archimedean volume of a shell is O(u²). First sum (3) on Nh≍T^n u/M and on j. The result after multiplication by u² is ≪T^{−n} M^{−2} u. For u≤L^{−K} use this estimate with the elementary residue upper bounds and choose K large. Indeed the shortest retained normalized cross length is bounded below by a sufficiently small power of B^{-1}, hence much larger than the normalized residue cell diameter. For u>L^{−K} use the fine inverse-log mesh of RP. Remove one factor 1/Nh at cost O(M L^K/T^n). The remaining reciprocal h,j weights against the prime residue error are handled by (2), using any necessary saving and the bounded-product variant. The extra log costs from tests, shells and mesh are fixed. The finite model differences above are absorbed by choosing D sufficiently large. The estimates need no power loss for the number of marked residues, since they are weighted by their additive probabilities in (3). This proves the asserted comparison.

Choose ≫L dyadic B with a fixed gap in this range so that the norms of the smaller prime for each plane lie in disjoint intervals. The larger prime is always separated from them. The multiplicity of a given output is bounded by the fixed archimedean patches and the two prime ideals, just as in RP §3. Summing the weighted estimates and dividing by the weight bound O(L²) gives

    ≫ N^{2n}/(M L)

different marked norm-plane outputs. For two inputs one can take disjoint subintervals of the power ranges, separated by a fixed power difference, to ensure separation of all four prime norms.

## 4. Removing the small-unit losses

In rough §2 the factors (log L)^{−C} were harmless for that claim. For (1) we dispense with the separate tests asking that v and t be units in the quadratic algebra at every prime up to Z. Both are primitive in their two coordinates outside S∪W by the simple prime supports. At a good split p a nonunit primitive v is on exactly one of the two coordinate axes. Put q=Np. For fixed primitive v the small event G(vt)=0 modulo p cuts out ρ_p projective lines on t if v is a unit, and just the opposite axis if v is a nonunit. Here ρ_p is the number of projective roots of G off the axes. The fixed set contains the finitely many exceptions to G being nonzero on both axes. The corresponding homogeneous test includes the origin even when there are no lines. Thus this test fits §3. The product of its conditional survival densities on the intrinsic rough H plane is bounded below by

    ≫ (log Z)^{−1} exp(−C Σ_{p|N_{K/k}v, p∉S∪W, q≤Z} 1/q).           (4)

Indeed each conditional excluded fraction is at most ρ_p/q+O(q^{−2}) at unit primes, since coincident intrinsic lines only improve survival. At the other primes it is O(1/q). Mertens in the cubic field of G gives Σ_{q≤Z}ρ_p/q=log log Z+O(1). The same local block comparison as in rough §2 gives upper and lower small-polynomial masses of bounded ratio for each v.

We may restrict v to the subcollection on which the sum in (4) is bounded by a fixed C′ without losing more than half the count of §3. To see this, at each good p of norm ≤Z the number of the v from §3 with a vanishing component at p is

    ≪ N^{2n}/(M L q).

Use only that P(v) has no good prime factors of norm below a small fixed power of N. Impose the marked line conditions and this one axis at p, costing index Mq. Outside these primes and S, sieve away the roots of P up to that fixed power, using the upper blocks of NP:eq6 with a sufficiently small power level. The product density is O(1/L) by the same cubic-field count. Dropping the single prime p changes this bound by only a constant. The lattice error is negligible even for these marked conditions since Mq=N^{o(1)} and the lattice contains a multiple of the original lattice by the integer Mq. Summing with the weights 1/q proves the assertion by convergence of Σq^{−2}.

Take the v-array in rough §3 to be the indicator of this surviving subcollection, and the t-array to be the sum of the prime weights of §3 over its disjoint B ranges, omitting the extra G tests. Each t-weight is O(L²) by disjointness and bounded multiplicity. The small-polynomial masses then satisfy

    A_- ≫ N^{4n}/(MM′ log Z),                 A_+ ≪ A_- .

Indeed the t weighted scale is N^{2n} L/M′, the v count is ≫N^{2n}/(M L), and (4) now gives the displayed loss only.

For completeness in applying the large-sieve comparison (4) of rough §4, expand each small-modulus root indicator into its unit part and, at split primes, the two orientations of opposite vanishing axes. The alternatives are disjoint for primitive inputs. For a given product r of the opposite-axis primes, each orientation adds a factored restriction on v and on t separately. In the divided coordinates v=d_i ρ, t=e_i τ of rotations §3 these are single component conditions at each prime of r, with d_i,e_i units there. In the two respective boxes of sizes N₁,N₂ the squared coefficient bounds are reduced to

    ≪ N₁^{2n} L^4/Nr,               ≪ N₂^{2n} L^4/Nr

by packing in the component ideals of norm Nr. This uses Nr≤Z^{C₀}. Hence the Cauchy estimate (3) of rough for the remaining unit parts gains 1/Nr. Summing the orientations and moduli costs only

    Σ_r 2^{ω(r)}/Nr ≤ ∏_{q≤Z}(1+2/q) ≪ (log Z)^2

where r is squarefree on the small split primes. The same gain applies to the elementary coprimality error there. In particular it is legitimate to choose J large initially. All other large-prime steps are unchanged: the large tests only consider units, and a G-zero with nonunit product at a larger prime requires opposite components vanishing. The latter pairs are discarded by the packing tail in rough §5. All bounds are relative to the divided volumes N₁^{2n}N₂^{2n}=N^{4n}/(MM′); errors with power saving may absorb MM′ directly.

The product density above Z is ≍log Z/L by the same Mertens estimate for G. The weighted joint mass is therefore ≫N^{4n}/(MM′ L). Dividing by O(L²) for the t-weights gives (1). The large-square, higher degree and collision deletions of rough §5 have power savings and remain valid here.

## 5. Second moments for the successful rotations

Let D_*,d_i,e_i and the balanced bin be as in rotations §3. In the common divided boxes of volume scale V=N₁^{2n}N₂^{2n}, write E_i for the success event of (1) for index i on (ρ,τ). For fixed original patches, fixed W and a bin I of cardinality ≫L^b with b>2, one has

    Σ_{i∈I} |E_i| ≫ V |I|/L³,
    Σ_{i,j∈I} |E_i∩E_j| ≪ V |I|²/L⁵.                              (5)

To justify the second bound, the diagonal costs O(V |I|/L³) by the elementary upper sieve on P(d_iρ), H(e_iτ), G(D_*ρτ). For distinct i,j use the upper sieve on the corresponding five distinct irreducible factors. At a good prime p outside W the density of a zero of G(D_*ρτ) on the product of the two binary planes equals ρ_p/q+O(1/q²), and its intersection with any one of the four single-input zeros has density O(1/q²). Indeed off nonunits multiplication is a bijection in either variable, and opposite-axis pairs have density O(1/q²). The two P root sets and the two H root sets are individually disjoint away from the respective resultants. Their distribution therefore gives an upper bound

    ≪ V L^{−5} ∏_{p|R_{ij}, p∉S∪W}(1+C/Np),

where R_{ij} is the product of the two nonzero resultants in the divided coordinates. The upper blocks of NP:eq6 suffice since the only moduli are of small fixed power and the divided boxes exceed N^{1−o(1)} in side lengths. The G factor is unchanged across rotations and its root count outside W is unchanged by multiplication by D_*.

Here one must bound the **average**, not the supremum, of the resultant factors in order to deduce the stated constant in (5). For arbitrary balanced bins the following argument assumes the density property described next. Choose the exponents i₁,…,i_m from 1 to U−1 with U=⌊L^θ⌋, in a bin of fixed width in Σ_j i_j log |Nβ_j| of cardinality ≫U^{m−1}. For each such multi-index fix a balancing unit as in rotations. Its exponent vector in a fixed unit lattice is a rounded real linear function of i, up to a bounded error, and it may take many values. To avoid this extra difficulty, one can take a **simultaneously balanced bin**. Impose also bounded-width intervals for every archimedean log |d_i|, before applying any balancing unit. By pigeonholing a fixed number h of independent archimedean log conditions, a bin contains ≫U^{m−h} indices. The components of d_i are then comparable to common component scales, not necessarily to one another. Apply one common balancing unit to all these d_i and another to D_* to obtain the balanced boxes, keeping every ratio d_i/d_j unaltered. Use m sufficiently large in terms of h and θ. The next paragraph gives the corresponding average bound.

Write B for the fixed real matrix whose rows are the independent archimedean log conditions above, discarding redundant rows and making the slabs sufficiently narrow initially. Differences of indices in the bin satisfy ‖B(i−j)‖≪1. If d_i,d_j are two such rotations and p divides either resultant, the projective ratio d_i/d_j carries one geometric root of the corresponding binary cubic to another modulo p. For the complementary factors e_i,e_j that ratio is inverted. There are therefore at most 18 possible projective ratios at p, since the root directions avoid both axes and the invertible projective multiplier carrying one to another is unique. This holds in the split and nonsplit quadratic algebra alike. For fixed i and one such ratio, distinct j,j′ give

    ∏_l (β_l / bar β_l)^{j_l−j′_l} ≡ 1 mod p.

The product on the left differs from one in characteristic zero by the mutually private ideal divisors of the β_l. Its height is at most exp(O(‖j−j′‖)). Clearing the denominators and taking norms therefore gives ‖j−j′‖≫log q. Pack these separated points in the intersection of the box of side U with the bounded-width slab ‖B(i−j)‖≪1. Orthogonal projection to ker B, or thickening the slab by the packing radius, bounds their count by

    ≪ (1+U/log q)^{m−h}.

Only q≤exp(O(U)) occur since each nonzero resultant has that height bound. Consequently for each i the proportion of j≠i with p dividing either resultant is ≪(log q)^{−(m−h)}. Expand the Euler factor in (5) by its largest prime in a fixed ordering by norm. The product of all earlier potential factors is ≪(log q)^C by Mertens. Its average contribution beyond 1 is bounded by

    ≪ Σ_p 1/(q (log q)^{m−h−C}),

which converges by choosing m sufficiently large. This proves (5). The same argument allows an extra fixed collection of smooth residual factors provided opposite-axis directions stay excluded and the height and slab bounds persist.

Since |∪E_i|≪V/L by sifting G alone, Cauchy gives ≫V/L different pairs with ≫|I|/L² successful rotations apiece. Indeed discard pairs with fewer than c|I|/L² successes at cost O(c V|I|/L³) in the first moment, then apply (5). Power-saving collision exclusions over all pairs of indices cost negligibly as in rotations. All constants here may depend on the fixed choices, in particular the local patches and fields. No estimate for a chosen subset conditioned on further moving residue classes is asserted.
