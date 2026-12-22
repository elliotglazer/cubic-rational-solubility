# A power level of auxiliary divisibility tests throughout the interior

This is a proposed extension of C07 [typeii.md](../C07/typeii.md) and [level.md](../C07/level.md). It uses their notation and the sparse progression estimate (1) of notes/reverse-primesieve.md, abbreviated RP. Section 5 below applies the extension to [oneprime.md](oneprime.md). In the prime deduction the relative accuracy is fixed **before** the level exponent. This suffices for many positive weights including a Maynard square. No joint asymptotic for two prime values on the same plane is claimed.

## 1. Setting and statement

Let k have degree n, let L/k be a fixed cubic field, V a k-plane in L. Use fixed lattices and finite patches as in oneprime.md. The intrinsic form is the restriction of the norm to V. At good primes v all auxiliary tests on w∈V are projective lines modulo v including their origin, chosen from the roots of a fixed finite list of irreducible binary forms coprime to the intrinsic form. All bad resultants, small primes and lattice exceptions are fixed in advance. One can also test just the origin. Multiple tests at the same prime reduce to these cases. In the input

    X=AB,     T=B²/A,      B^σ ≤ T ≤ B^{1−σ},      0<σ<1/2,

write w=ab, using dual k-bases to identify w∈V with a·b=0. Work on the fixed primitive sets of C07/typeii.md §1, compact balanced patches of scales A,B, and L₀=log B. Take the polynomial

    D(w)=Σ_d Σ_ℓ c(d,ℓ) 1_{w mod d ∈ ℓ},                            (1)

where d is a squarefree good ideal of k of norm ≤B^{λ n}. The choice ℓ gives one test at every prime of d. Require Σ_ℓ |c(d,ℓ)|≤L₀^C τ(d)^C. Each D has pointwise size B^{o(1)} on nonzero bounded-denominator plane vectors of size B^{O(1)}. Indeed all tested primes divide a fixed nonzero product of integral forms of polynomial size, after clearing the fixed denominators. The coefficients and choice of lines can depend on X.

Let Σ|F(a)|²≪A^{3n}L₀^C, |g(b)|≪L₀^C. We take g satisfying the following averaged progression condition at some fixed exponent c>0. For an ideal m of norm ≤B^{cn}, a residue r modulo m and a rectangular box I in the b patch, assume

    |Σ_{b in I, b≡r mod m} g(b)| ≤ (B^{3n}/(Nm)³)
                [ Δ(m) + L₀^C 1_{r bad} ],                        (2)
    Σ_{Nm≤B^{cn}} τ(m)^H Δ(m)/Nm ≪_{H,J} L₀^{−J}                   (3)

for every fixed H,J. Here Δ≥0 has a fixed log-power bound. A residue can be bad only if a good prime v dividing m of norm >R₀=exp(L₀^{1/25}) sees b nonunit in L. At the fixed primes use the primitive module and the fixed patches, or include each fixed condition by splitting into residues. Relative errors in (2) may absorb a fixed log power, by (3). For prime or bounded convolution weights minus their rough models see §4.

**Claim.** If 0<λ<min(c,σ)/1000 then for every fixed J

    |Σ_{a·b=0} F(a) g(b) D(ab)| ≪ X^{2n} L₀^{−J}.                    (4)

In particular this level can be chosen independently of n whenever c and σ can. Degenerate plane coordinates at some fixed places are dealt with by the same changes of lattice as in C07/typeii.md. The estimates use homogeneity of the good tests. They give no assertion for arbitrary affine congruences.

## 2. Cross products, local costs, and short factors

Apply Cauchy to a. As in C07/typeii.md (3), one needs a bound ≪B^{6n}T^{-n}L₀^{−J} for the expanded square with a smooth majorant. The proportional b,b′, small minimum deletion, large cross-content tail and very thin angular shells all permit the additional B^{o(1)} factors from the two tests. For detail, after deleting the bad a with shortest plane minimum <A^{1/2}B^{-c₁} at a power saving, all remaining last minima are O(B^{1−c₂}) for suitable c₁,c₂>0. One can take c₁=σ/10 and c₂=σ/3 by grouping the 2n minima in two comparable n-tuples as in C07/level.md. Thus the original angular deletion in C07/typeii.md §2 can be made at u_v<B^{-σ/10}, where

    x=b×b′,       u_v=‖x_v‖/B²,       u=∏ u_v^{[k_v:ℝ]}.

Use smooth cutoffs there. All content and coefficient powers on the discarded part are B^{o(1)}. For independent pairs a=t x, I=c(x), (t)I=c₁' fixed, and NI≍T^n u on a dyadic shell. There are boundedly many t on each such shell. Möbius inversion introduces q=I j, with j squarefree, requiring q|x. As in C07/typeii.md truncate at Nq≤T^n B^{σ n/3} at a power saving. Off the exact-content domain we still have a in a fixed bounded-denominator lattice, so (1) still has the divisor bound.

Let d,d′ be the two test ideals, z=lcm(d,d′). Uniform additive residues of b,b′ with primitive coordinates have joint density for the cross and tests bounded above by

    C C₀^{ω(z)} / ((Nq)² N(z/(z,j))).                            (5)

This is RP (5). The events use residues modulo qz up to fixed factors. For clarity at v|z with Q=Nv suppose v^i∥I and v^l∥j, l=0 or 1. Given a primitive b the cross congruence costs Q^{-2(i+l)}. If l=1 discard the test. If l=0 use the one test attached to b, interchanging b,b′ if necessary. A nonunit b already costs O(1/Q). For unit b the reduced vector x divided by a uniformizer to power i is uniform on the annihilator of b, since cross product with a primitive vector maps onto that plane. We can ignore b′ primitivity in this upper bound. Multiplication by b identifies that plane with V, so the test costs O(1/Q). The scalar t after clearing that uniformizer is a local unit and does not affect a line test.

We will also use (5) with the **extra condition** that either b or b′ is nonunit at a specified good prime of z. Then the bound has an additional factor O(1/Q), as follows. For l=1 this follows from uniform primitive proportionality, or by ignoring tests. For l=0, if the selected b is nonunit in two or more residue degrees or components it already costs O(1/Q²). If exactly one degree-one component vanishes, multiplication by b on its annihilator has image of dimension one, precisely the intrinsic root line for that component. Since the test line is different, the product must be zero, an extra probability O(1/Q). If only b′ is nonunit and i>0, primitive proportionality precludes unit b. If i=0 and b is a unit, fixing x leaves a uniform shift of b′ along b, costing O(1/Q) for any component to vanish. These arguments give the stated enhancement, including at an origin test.

As N(qz)≤B^{(1−2σ/3+2λ)n}, a cell for each residue in the b box has scaled diameter O(B^{−2σ/3+2λ}). Thus the enlarged dyadic angular shell has volume O(u²) in the scaled pair coordinates. Indeed for fixed nonzero b_v the tube for b′ around its line has real codimension 2[k_v:ℝ]. By (5), summing over I with NI≍T^n u, then over j,d,d′, costs

    ≪ B^{6n} T^{-n} u L₀^{O(1)}.

Here Σ_{I in shell} (NI)^{-2}≪1/(T^n u) in a nonempty shell, and the remaining sum uses Σ_{N z≤B^{2λn}}τ(z)^C/Nz≪L₀^{O_C(1)} and Σ_j N(z,j)/(Nj)²≪τ(z)^{O(1)}. The assignments of d,d′ to z cost just a divisor power. We may now delete all u_v<L₀^{-K}, choosing K large in terms of J. Smooth angular cutoffs, or their changes on a factor-two shell, have the same bound. The surviving smooth weight ψ(t x/A) times the angular cutoffs is replaced by constants on rectangular b,b′ meshes of inverse log-power size, as in C07/typeii.md §3, with total error negligible by this absolute estimate. The number of boxes and all subsequent multiplicity bounds can cost fixed log powers. For divisor multiplicity τ(q), one may discard τ(q)>L₀^{K'} at negligible cost by the preceding estimate with extra fixed divisor moments in I,j, exactly as there. We retain the freedom to save arbitrary log powers in the remaining progression comparison.

Write q=q₁ q₂, q₁ supported on z and the finitely many exceptional primes, (q₂,z)=1 with q₂ good. We may take

    Nq₁≤B^{10λ n},           s=q₁ z,          Ns≤B^{12λ n}.           (6)

Indeed if Nq₁ is larger, use (5) and ignore the test factor altogether. In a dyadic shell Nq≍Q'≥T^n L₀^{-O(1)}, summing first over q₂ gives ≪1/(Q' Nq₁) for the reciprocal-square weight. For fixed z the sum of 1/Nq₁ in the discarded range is at most

    B^{-5λn} ∏_{v|z or exceptional}(1−(Nv)^{-1/2})^{-1}
                = B^{-5λn+o(1)}.

Even the crude B^{2λn+o(1)} choices for d,d′ leave a power saving. Fixed changes in the modules at exceptional primes require at most fixed enlargements of s. The density estimates there lose bounded constants only.

## 3. Large and small Fourier denominators

Fix d,d′, the chosen tests, q₁ and its decomposition into I₁ j₁, and put Nq₂≍Q. The tests and the cross congruence at q₁ are conditions on the residue pair ρ,ρ′ modulo s, independent of the other primes of q. Indeed the valuations of t at each prime of z are already determined, and its remaining unit part drops out by homogeneity. Let E be the set of those residue pairs, including primitivity there. We have from (5) and its enhancement

    |E| ≪ (Ns)^6 C₀^{ω(z)}/((Nq₁)² N(z/(z,j₁))),                 (7)

with the enhanced bound for each specified bad component. Decomposition into I₂,j₂ and choices of t, shells and mesh coefficients can all be bounded by fixed log powers after taking absolute values at each q₂. We can bound by including every q₂ in the shell. We retain the consequence

    Q Nq₁ ≫ T^n Nj₁ L₀^{-O(1)}.                                     (8)

For each fixed residue pair and each q₂ apply the proportionality Fourier expansion of C07/typeii.md §3. Write ĝ_ρ(α)=Σ_{b≡ρ mod s} g(b) e(α·b) restricted also to the chosen box. Multiplication by a unit modulo q₂ permutes frequencies. Additive orthogonality, the sum over the proportionality unit and 2|xy|≤|x|²+|y|² give the bound

    (Nq₂)^{-2} Σ_{α mod q₂} (|ĝ_ρ(α)|²+|ĝ'_{ρ′}(α)|²).

The prime distinguishes the box on the second variable. After summing over q₂, a frequency of exact denominator e, coprime to s, costs O(1/(Q Ne)). We give the estimates for the first square. The second is identical.

For Ne≍Z≥B^{210λ n} sum first over ρ′, bounded crudely by (Ns)^3. Apply the large sieve of C07/typeii.md §4 to each ρ separately, and sum their L² masses, which are disjoint. The total bound for fixed outer data is

    ≪ (B^{6n}/Q) (Ns)^3 L₀^{O(1)} (Z^{−1/3}+Z/B^n).

Since Z≪T^n B^{σ n/3}≤B^{(1−2σ/3)n}, the last parenthesis is O(B^{-70λn}). To check summation, use (8) and (6). The crude cost exponents in units of λn are 36 for (Ns)^3, 10 for Nq₁ from (8), 10 for the number of possible q₁, and 2 for d,d′. Thus the net exponent is ≤58 before the saving of 70, with all assignments of j₁ absorbed by divisor powers. Dyadic sums and divisor coefficients are harmless.

For Ne<B^{210λ n} use Parseval at e, with m=s e of norm ≤B^{222λn}, and (2). Explicitly, summing first over all frequencies modulo e,

    Σ_{α mod e} |ĝ_ρ(α)|²
      = (Ne)^3 Σ_{η mod e} |Σ_{b≡ρ mod s, b≡η mod e} g(b)|²
      ≪ B^{6n}/(Ns)^6 · [Δ(m)²
               + L₀^{O(1)} (1_{ρ bad} + Σ_{v|e, Nv>R₀} 1/Nv)].

This uses the independent additive residues modulo e. In summing over E use (7), and its enhancement for the ρ-bad part. Up to log and divisor powers the total is now bounded by

    Σ_{q₁,z,e} B^{6n}/[Q Ne (Nq₁)² N(z/(z,j₁))]
                       · [Δ(m)² + L₀^{O(1)}/R₀].

By (8) the denominator supplies T^n Ne Nq₁ Nz=T^n Nm up to log powers, since Nj₁≥N(z,j₁). All assignments to a fixed m have multiplicity at most a fixed divisor power including the test coefficients. The sum of the errors follows from (3), Δ bounded by a log power, and the reciprocal divisor bound. This proves (4).

## 4. Checking the input on the compared variable

For oneprime.md §4 the g in (4) is a bounded convolution of prime-element weights on L minus its rough model. The prime ideals in b all have norms ≥Y^κ, Y=X^n, with κ>0 fixed. The mesh and dyadic intervals in that note require only fixed log powers, and there is at least one unrestricted prime in b. Here are details about (2)–(3) conditional on RP (1), with the enlarged field-independent range in C07/level.md §2 if desired.

Choose c>0 small enough in terms of κ for the sparse progression estimate for **each remaining prime variable**, taking also c<min(κ/10,1/100). For example, if that estimate for a prime-element scale H allows base moduli of norm ≤H^{an} for an absolute a≤1/10, take c<aκ/10. The remaining element scale H is at least a fixed multiple of X^{κ/3}. Fix all earlier ideals of the convolution and balance their product in one of the finitely many inverse classes. This gives a determinant and a local generating translation on the remaining prime-element lattice, as in oneprime.md §4. Earlier ideals are coprime to the test modulus m, and the remaining prime is too large to divide m. One-variable errors on a dyadic shell, normalized by the additive mass of a single b residue, satisfy (3) by RP (1). Division by additive mass in place of generating mass costs at most a fixed log power by Mertens. Rotations by the balanced earlier generators have bounded scaled condition numbers, so the box estimates are uniform by a sufficiently fine inverse-log grid and positivity. Use the same fixed dyadic norm shells for the remaining prime regardless of the earlier product. All shifted interval endpoints from that product become restrictions within these shells. The resulting bounded number of radial cuts per shell, and the transported box conditions, can be approximated on a common inverse-log grid with uniformly bounded boundary-tube cost by the scaled invertibility and the lower bounds on the components. Thus the supremum over shells and classes costs at most a fixed log power by dyadic subdivision and the finite choices of lattices. Summing the earlier ideals costs only their reciprocal sums and fixed logarithmic weights. More explicitly the remaining volume is O(B^{3n}/N𝔞) for earlier product 𝔞, and Σ 1/N𝔞 on the allowed factors is bounded in terms of κ for bounded factor count. Coincidences can be retained throughout and subtracted after the comparison by oneprime.md §3 with the pointwise divisor bound on D. This use needs no congruence-uniform coincidence discard. The partial convolution main density obtained by keeping all the earlier factors discrete is radial and bounded by a log power. Its norm interval faces obey the same mesh estimates by integrating the earlier reciprocal masses. Characteristic functions at inner boundaries may be replaced by smooth bounds or handled by partial summation in the last prime.

For the rough model take the cutoff R=exp(L₀^{1/20}) and the adjacent factorial orders near L₀^{1/10} of C07/typeii.md §5. For clarity the residue estimate after deleting primitivity at the large primes is uniform in each residue modulo m. Sieve at the primes off m after imposing the automatic conditions at primes of m. Each factorial term has extra modulus norm B^{o(1)}, the number of terms is B^{o(1)}, and ideal packing gives a power-saving volume error relative to the additive residue mass. The omitted factorial tail beats every log power. To impose primitivity, the primes ≤R^{1/3} in base norm are already handled. A prime above R^{1/3} dividing m is decided by the residue. For all others use the union bound in that residue up to base norm B^{n/4}. The additive proportion for each extra content prime is O((Nv)^{-3}), by counting a residue modulo mv, and one may first drop the roughness condition at cost O(log R). The larger content primes have total additive mass O(B^{-n/2}) by packing without the residue, negligible even on dividing by (Nm)^{-3}. At a nonbad residue the rough local normalization differs from the full generating normalization by a relative O(L₀^{O(1)}/R₀), because every missing component belongs to a base prime of norm >R^{1/3}>R₀. At a bad residue the trivial log bound suffices. This proves (2) and (3) for the difference, including the pointwise log bound from packing and the bounded multiplicity of the prime convolution. If the model includes normalization for primitivity off R it differs by O(R^{-1/3}) relatively.

For a single b-prime with a positive Frobenius prescription given by a fixed upstairs norm map or an induced signed combination, one may instead use C07/level.md §§2–3 under the hypotheses there. The same proof of (4) then applies to its corresponding model. This observation concerns the compared factor. It does not turn the ultimate unrestricted prime obtained by repeated Buchstab subtraction into a prime with an arbitrary nonabelian Frobenius requirement.

## 5. A positive weighted consequence for one prime

Take the hypotheses and notation of oneprime.md §§1–6. Write M(D) for the independent finite-prime expectation of D, conditioning at every good test prime on w being a unit of L. In particular the probability of a single extraneous line modulo v is

    (Nv−1)/[(Nv)² u_A(v)],

and a test for the origin alone has probability zero. Here u_A is the intrinsic plane unit probability of oneprime.md §2. Use good squarefree ideals in (1) of norm ≤Y^θ and allow X-dependent coefficients bounded as above. Assume D≥0 pointwise on all the lattice points under consideration. For any fixed tolerance ε₀>0 there exists θ>0 such that for every fixed J>0

    A(1_prime D)/A₀ =
          (1+O(ε₀)) · 𝔖 C_S M(D)/(3 log Y) + O_J((log Y)^{−J}).      (9)

Constants in the additive error may depend on all fixed data and coefficient bounds. The relative constant can be taken absolute. The power θ can be chosen independently of the number of forms, the coefficient log and divisor powers, and n if RP (1) is used with C07/level.md §2. In making the last uniformity assertion all fields and constants are fixed before X increases. We detail below how the errors are normalized. No simultaneous marked-power assertion with W=exp((log X)^{1/100}) is made in (9).

Use the descending tree of oneprime.md §5, retaining the same D on every term. Write z₀=Y^κ for its intrinsic cutoff. Choose κ small in terms of ε₀, then the width δ small in terms of κ,ε₀, then θ much smaller than κ,δ and the power furnished by (4). In particular θ<κ, and one may require θ<λ/4 throughout the interior with λ in (4), since B≥X^{1/3}. For the interior choose σ sufficiently small depending only on δ. All comparisons and sizes are as in that note. We verify three points.

### 5.1. Short products and discarded strips

Fix a selected product 𝔡 of descending prime factors of the intrinsic polynomial. None of its prime factors occur in D. In the Type I and strip estimates (4) and (11) of oneprime.md expand D and use the same independent local calculation. The shorter lattice room is still a fixed power. In (4) there we may use intrinsic upper and lower modulus budget Y^{1/5} and θ<1/100. In (11) the good lattices for N𝔡≤Y^{8/5} permit a fixed budget, e.g. choose the skew threshold X^{1−1/20} and a combined modulus ≤Y^{1/40}. The bad lattices and the original exceptional-factor deletions absorb the pointwise Y^{o(1)}. The union of residues for a given monomial may be counted with the relative cell error on each allowed residue. Summed absolute densities from the test expansion are bounded by fixed log powers by the line probabilities and the ideal divisor estimate.

Here is a direct verification of the intrinsic sieve comparison with D. For the very small primes of base norm ≤R=exp((log X)^{1/20}) use a single block of intrinsic exclusions with consecutive orders near (log X)^{1/10}. The intrinsic bad event at a good prime has probability O(1/Q), Q=Nv. An extraneous test at that prime also has probability O(1/Q), and its intersection with the bad event has probability ≤1/Q², because their only possible common point is the origin. Thus for a monomial in D supported on d, requiring in addition the intrinsic failures at any squarefree list f has additive probability at most

    C₁^{ω(d)+ω(f)}/(Nd Nf).

Consequently the absolute tiny-prime factorial remainder costs less than any inverse log power even after the full absolute D expansion and other blocks. The total modulus of this tiny block is Y^{o(1)}.

At larger primes in the usual halving blocks use the same upper and lower polynomials as oneprime.md. In the expectation of a monomial against either polynomial replace all intersections of its test events and intrinsic bad events at these larger primes by independence. For an event at a common v the absolute error is ≤C/Q². The error summed over all d,f containing at least one common large prime is bounded by fixed log powers times Σ_{Nv>R}(Nv)^{-2}, hence is negligible. This follows directly from the last probability bound by writing d=v d₁, f=v f₁, and summing the other reciprocal weights. The cutoff at this step can have fixed block orders. The same estimate replaces unconditional test probabilities by the conditional ones at these larger primes. Thus the main expectations are the original intrinsic sieve expectations times **exactly M(D)**, up to arbitrary inverse log errors. Since D is nonnegative, the two inequalities from the intrinsic sieve have their original direction. It follows that the Type I relative tolerance η≤κ⁴ multiplies M(D), as do the upper strip bounds. Neither error is multiplied by an uncontrolled log power.

### 5.2. Interior products

Apply (4) with (2)–(3) as in §4, using the box meshes of oneprime.md §4. For the physical rough model at fixed a the same lattice identification gives the normalized density ratio 𝔖 times M(D). Indeed all primes of the selected product (a) outside the prescribed support are larger than the tests. Multiplication by a identifies the plane and the intrinsic local ball probabilities at all good tested places. The rough restriction is on cubic components of norm ≤R. A tested prime at which some components are missing from this restriction has Q>R^{1/3}. The replacement of the conditional probabilities at all such primes costs O((log Y)^C R^{-1/3}) in total by the same intersection argument. At an untested place the local ratio has the 1+O(Q^{-2}) tail as before, also for a partial set of component restrictions because higher degrees cost O(Q^{-2}). The archimedean model is radial, independent of D.

For the lattice justification remove the bad a as in C07/level.md §4 and §2 above, with σ fixed. The good planes on b have last minimum ≪B^{1−σ/3}. Every monomial and the tiny-prime factorial expansion fit with room by λ<σ/1000. Their absolute densities cost log powers by the disjoint-line estimate. To delete content above the rough cutoff, for R^{1/3}<Nv≤B^{σ n/10} first omit roughness and impose the extra content prime on these good planes. Its additive cost is O(Q^{-2}). At a test involving the same prime the line condition then becomes automatic, so summing over test assignments at v still costs O(Q^{-2}) times fixed powers of logs and other reciprocal weights. The enlarged cells leave a power of room. For still larger content use the primitive-direction argument of oneprime.md §4 with threshold B^{σ n/10} in place of R^{1/3}. Its power saving absorbs the pointwise D and the rough normalization. The deletion of bad a for the physical model itself uses primitive b, as it does for the prime weight. This gives the weighted version of the comparison (6) of that note for each interior piece, with factor M(D) on its main term and any desired inverse log error from the analytic replacements.

For a bound on grid edges, nonnegativity permits bracketing the original count by the bounding grids with the same D. Use the preceding comparison on those grids. The total crossed boundary mass on B is o(1/log Y) as in oneprime.md §4, now multiplied by M(D). Thus no uniform continuity of D as a function of the archimedean variables is needed.

### 5.3. Summing errors and choosing the level

The reciprocal bound (9) and strip argument of oneprime.md give after the weighted comparison

    |A(1_prime D)/A₀ − 𝔖 M(D) B(prime)/B₀|
       ≤ (O(κ²)+O_κ(δ)+o(1)) 𝔖 C_S M(D)/log Y
           + O_J((log Y)^{-J}).

In particular (9) follows from the unrestricted prime-element density. The constants in the two displayed O-terms can be made independent of the fixed input fields and list of good tests. To see this, Mertens on the intrinsic cubic field bounds the limiting reciprocal sum on [Y^κ,Y²] by log(2/κ)+o(1), and on an interval of exponent width 4δ by 4δ/κ+o(1). The normalized intrinsic product through Y^κ is asymptotic to e^{−γ_E} 𝔖 C_S/(κ log Y). For the block factorial bounds one can take the very small block through R first as above. All later block endpoints tend to infinity, and the upper sums are at most log 2+o(1) with a bounded adjustment at partial endpoints. Thus the required block orders, intrinsic upper cutoff and relative errors can all be chosen with the stated parameter dependence. The k-dependent lattice constants accompany a genuine power saving. Since κ,δ can in this way be chosen before the fields, the exponents in §4, (4) and then θ are independent of n under the stated progression input.

The positivity hypothesis in (9) can be used on differences by expressing them as linear combinations of nonnegative weights. In that case the relative errors are bounded by the sum of the component masses. In particular this does not yield arbitrary inverse-log accuracy relative to M(D) at a fixed positive θ. The single-prime conclusion still admits only the abelian product constraints of oneprime.md.
