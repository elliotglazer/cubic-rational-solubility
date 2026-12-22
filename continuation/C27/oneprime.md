# A prime on a relative cubic norm plane by repeated Buchstab subtraction

This note gives the sieve deduction from C07 [typeii.md](../C07/typeii.md), especially (1)–(2) and §5. It is a proposed proof subject to that lemma and its stated prime-element inputs. In the fixed-modulus case it uses just the polylogarithmic version of the lemma. It concerns a **single binary cubic**. No simultaneous primality of two different forms is asserted. A condition on the terminal prime that does not follow from the abelian product law needs a further argument.

## 1. Statement and base settings

Use the notation of paper/normprimes.tex, abbreviated NP. Let k be a fixed totally imaginary number field of degree n, L/k a cubic field, V the kernel of a nonzero k-linear form on L, and J a fixed fractional ideal of L. Take a compact archimedean patch in V with every L-component nonzero, of positive relative interior, and at an initial finite set S take open integral conditions on V∩J specifying local generators of J as in NP:product. Assume nonempty interior in the local plane. Include all lattice, separability and denominator exceptions in S. Write

    Y=X^n,           I(w)=(w)J^{-1},          NI(w)≍Y³.

Count w∈V∩J with w/X in the patch and the initial local data. The conclusion is

    # {w : I(w) a prime ideal of absolute degree one} ≫ Y²/log Y.    (1)

It holds for all large X in the fixed-modulus form of C07's lemma. Any abelian Frobenius condition over L compatible with the product Artin class of NP:product can be imposed by the initial local data. Indeed this Artin class is the Frobenius of the single prime. No individual nonabelian prescription is used below.

The same proof permits marked lines as in §7, on the common sequence of scales there. The basic smooth weighted conclusion is an asymptotic relative to the unrestricted prime-element density. We give the details of the comparison to explain the constants, the orientation of the two Type II factors, and the loss at the two narrow boundaries.

## 2. Reference sequence and local factors

Let A denote the lattice count on V with a fixed nonnegative smooth weight on the archimedean patch. Let B be the unrestricted count on J with the same initial finite conditions, using the corresponding ambient balls. Choose its compact smooth weight with components nonzero so that the two **normalized archimedean volume** distributions of NI(w)/Y³ agree. This is possible by radial coordinates. First push forward the smooth measure on the plane, then prescribe the same smooth radial distribution with any smooth angular bump in ambient space. Norm scales as the 3n-th power of radial dilations. Write A₀≍Y² and B₀≍Y³ for the two volume counts including the respective finite additive densities. For a factorization property E write A(E),B(E) for the weighted counts.

At a good k-prime v of norm Q let u_A(v) be the additive fraction on the plane modulo v for which w is an L-unit in every component. Let u_B(v)=∏_{λ|v}(1−1/Nλ), the ambient fraction. Put

    𝔖=∏_{v∉S} u_A(v)/u_B(v),         C_S=(Res_{s=1}ζ_L(s))^{-1}
                                           · ∏_{λ|S}(1−1/Nλ)^{-1}.

By the line count in NP (7), both fractions are 1−ρ_v/Q+O(1/Q²), where ρ_v counts the degree-one L-factors over v. Thus 𝔖 is finite and positive upon including the small exceptional primes in S. The unrestricted prime-element theorem in NP on the full generator lattice gives

    B(prime)/B₀ ∼ C_S/(3 log Y).                                     (2)

Here the normalization can be seen by comparing ideals in each generating ray and unit angular patch. The number of all integral ideals prime to S has density (Res ζ_L) ∏_{λ|S}(1−1/Nλ) per unit norm length. Prime ideals have density 1/log norm, and both distributions use the same normalized ray and angular measures. One can take a fundamental logarithmic cell for units and the finitely many translates meeting the fixed compact patch. Since log NI(w)=3 log Y+O(1), this gives (2), also for a finite union of initial balls. Prime ideals of higher absolute degree have negligible effect.

The comparison to be established is

    A(prime)/A₀ ∼ 𝔖 · B(prime)/B₀.                                  (3)

## 3. Preliminary sieve and exceptional factors

Choose a small fixed κ>0 and put z=Y^κ. Say an ideal is z-rough if no prime above a k-prime of norm <z divides it outside S. The use of the base norm here only changes the usual ideal Mertens product by 1+o(1). Indeed the extra higher-degree Euler terms are supported over Q≥z^{1/3} and are O(Q^{-2}). For an ideal d which is a product of absolute-degree-one prime ideals above distinct rational primes, each of norm ≥z, write S_A(d,h) for the count with d|I(w) and no prime below h in I(w)/d, with the same base-norm convention. Define S_B likewise. We need only h≥z.

For Nd≤Y the Type I estimate at cutoff z is

    S_A(d,z)/A₀  = (1+O(η)) · (Nd)^{-1} ∏_{v∉S, Nv<z} u_A(v),
    S_B(d,z)/B₀  = (1+O(η)) · (Nd)^{-1} ∏_{v∉S, Nv<z} u_B(v),          (4)

uniformly in d, with η≤κ⁴ for all sufficiently small κ and then all sufficiently large X. In fact the divisibility by d has lattice index Nd in both counts, by one root line at each base prime. In the plane the first minimum is ≫(Nd)^{1/(3n)} by the norm of a nonzero lattice point. The first n and last n successive minima are each comparable, by multiplying a vector by a fixed integral basis and then taking an independent vector over k. The last is therefore ≪(Nd)^{2/(3n)} by the determinant. For a further base modulus of norm ≤Y^{1/4}, one may multiply the original lattice by a nonzero element of that ideal of embedding size ≪Y^{1/(4n)}, obtained by Minkowski. Thus the new last minimum is ≪X^{11/12}; this also bounds the cell diameter up to a fixed constant. The additional congruences have power-saving relative-to-volume lattice error on every residue and on every union of residues.

Use the upper and lower block polynomials of NP (6), splitting the sieving primes into blocks by halving the logarithmic endpoints. For large enough places the sum of excluded probabilities on a block is bounded and the product of surviving fractions bounded below by a positive constant, by Mertens and NP (7). At block j starting at j=0 the order can be 2K(j+1) and its neighbor, with K a sufficiently large multiple of log(1/κ). The factorial errors relative to the block products have summable total ≪κ⁴, and the combined modulus is at most z^{O(K)}≤Y^{1/4}. The sum of the absolute monomial densities is at most a fixed power of log Y by the Euler expansion, so the lattice errors above suffice. The unrestricted argument is easier and uses the same blocks. This proves (4).

In all z-rough calculations we can discard repeated prime factors, primes of absolute degree >1, and two distinct factors over one rational prime with total error O(Y^{2−c}) on A and O(Y^{3−c}) on B, some c>0 depending on κ,k. To see this, nonprimitive content at a good k-prime of norm Q≥z costs O(Y²/Q²) up to Q≪Y, by packing in each coordinate ideal. A primitive zero on the plane forces a single degree-one relative component, by separability and the binary norm equation. For base primes of absolute degree ≥2 use one of at most three root lines modulo v. For a square at a degree-one prime use the lifted line modulo v². For a repeated rational prime p under two distinct degree-one base primes use the two chosen lines simultaneously, of index p². There are boundedly many assignments per p. A line lattice of determinant comparable to D has shortest nonzero vector ≫D^{1/(3n)} by the norm polynomial. If there are two k-independent points in the box, use the covering radius bound to get O(Y²/D) points. Otherwise a single k-line gives O(1+Y/D^{1/3}). Thus summing the square and double-line cases D=p² for z≤p≪Y^{3/2} saves a power, and the case D=Q with absolute degree ≥2 does as well since there are O_k(T^{1/2}) such primes up to T≪Y³. For B use ordinary ideal packing on J. These deletions remain negligible after counting any ordered subfactor subsets of rough values, since the number of factors with multiplicity is bounded by 3/κ+O(1).

In particular all remaining prime norms are distinct, so strict increasing or decreasing norm orders can be used throughout. When we compare again to (4) after a deletion, the same power-saving total cost covers restoring the exceptional factors in the sum of those estimates.

## 4. Interior Type II comparison

Let E describe a product of a bounded number of prime factors of I(w) of norms ≥z, with any fixed set of linear comparisons on their log norms, allowing the total log norm as well. No restriction is placed on the Frobenius of an individual factor. Suppose that these primes are grouped into two nonempty ideals a,b with

    1+δ ≤ log_Y Nb ≤ 3/2−δ,                                        (5)

for fixed δ>0. The comparison implied by C07 [typeii.md](../C07/typeii.md) is

    A(E)/A₀ = 𝔖 · B(E)/B₀ + o(1/log Y).                            (6)

Multiplicities from labelling the prime factors can be included. Here are details of the deduction to avoid assuming an independent prime theorem on the plane.

First one can separate cross inequalities by an inner and outer grid in the individual norms with ratios 1+(log Y)^{-C}. Use half the gap δ in (5) for the bounding grids. A product of each grid's intervals imposes separate restrictions on a and b. Linear boundaries in the Buchstab calculation below are nonconstant on the total-exponent hyperplane and their neighborhoods have vanishing mass after normalization by 1/log Y in B. Indeed fix all but one of the primes in the product, and count the last by the generator prime theorem, or bound by the same theorem on its norm interval. This costs O_κ(1/log Y) times reciprocal weights for the others; after fixing the ideal classes, balancing the other generators puts the last in one of finitely many lattices and compact patches. The reciprocal prime sums are bounded, and converge to dt/t in exponent t on each fixed interval in [κ,3]. For an inequality involving the last exponent, replace that exponent by 3 minus the sum of the others at O(1/log Y) precision. Thus the boundary assertion follows by first taking fixed arbitrarily thin neighborhoods. One can instead use a fixed arbitrarily fine exponent grid and dyadic scale subdivisions. The outer and inner comparisons transfer this bound to A.

Split a by ideal class and use fixed lattices J₁,J₂ with J₁J₂=J. Write w=A'B' where (A')=J₁ a, (B')=J₂ b. A smooth partition of unity for multiplication by the units of L on A' counts each ideal factorization once. For instance normalize by the positive scalar norm root, periodize a compact bump positive on a normalized fundamental cell, and divide the bump by that periodization including all torsion units. Use dyadic balanced sizes H,D' for A',B' respectively. Then HD'≍X and D'²/H exceeds a fixed positive power of X by (5). A fixed number of generator cosets suffices at S. The primes in each group are all distinct and of absolute degree one by §3, hence the generators are primitive over k away from S. Removing coincidences or higher degrees in a single factor weight is harmless by the one-variable estimate or by the exceptions already bounded. Cross coincidences can equivalently be retained until the end.

In the notation of C07's lemma take A' on the arbitrary side and B' on the compared side. The product weight on B' has the required equidistribution by C07 §5. Here it has a particularly simple **radial** model. Fix the other primes of b and count its last prime, unrestricted in class apart from making the product principal in the chosen lattice. Balance the product of the earlier prime ideals after multiplication by an inverse-class ideal. This leaves the last prime in one of finitely many fractional lattices. Multiplication by the balanced generator transports the uniform local generator measures. At infinity it is linear with fixed normalized condition number and determinant the absolute norm. The unweighted prime main density depends only on the remaining norm, hence the model for B' depends only on its own norm. Its finite probabilities are the normalized generating residues at S and at the small moduli, independently of the product of the other primes. This computation works also when b is just one prime. The norm intervals and all log-order conditions can be inserted using the stated meshes. Every b in each part therefore has at least one unrestricted prime for the comparison.

Replace the B' weight by the normalized rough model of C07 §5, with cutoff R=exp((log X)^{1/20}) and primitivity. C07 (2) gives the required error on A. On B the same replacement follows from the one-variable comparison by summing first on B'. For the remaining smooth product weight, use the fine boxes allowed by that proof and zero extensions. All dyadic summations, finite Fourier inversions and mesh errors have arbitrary inverse-log room. The support on either factor has bounded multiplicity up to fixed divisor powers, as required there.

For completeness, the physical lattice evaluation of this rough model is as follows. Fix A'. The map B'↦w=A'B' identifies the actual B' plane lattice with precisely the sublattice of V∩J with a|I(w). Its index is Na, as for the unrestricted lattice. The preimage of the initial conditions at S has the same additive proportions by these lattice identifications. Any normalization for generators at S is common to the two applications of the model, so cancels on dividing by A₀,B₀. At good primes in the model all of a's prime divisors have norm ≥z>R. Hence the trace-plane rough probability is exactly the local plane unit probability of NP (7), whereas the unrestricted one is the additive probability on J₂. Their product ratio is 𝔖+o(1), with an error bounded by the tail O(R^{-c}) since all missing higher-degree terms are summable. The normalized radial integrals are identical: the remaining model density is a function of |NB'|=|Nw|/|NA'|, and both normalized archimedean measures have the same norm pushforward. This proves the main comparison in (6).

To justify the lattice approximations, remove first those A' whose plane for B' has first minimum below H^{1/2} X^{-η'}, for sufficiently small positive η'. Their number is O(H^{3n}X^{-2nη'}) by NP (4) or the balanced-normal argument of C07 §2. Per such A' the actual primitive B' count is O(1+D'^{2n}/H^n), by the covering radius if there are two independent B' and the bounded primitive unit choices on a single line otherwise. Hence this deletion saves a power on A, and the ambient count on these A' is negligible too. The remaining last minima are O(H^{1/2} X^{(2n−1)η'}), leaving a power of room. The ordinary factorial truncation of C07 §5 has modulus norms and number of terms exp(O((log X)^{3/20})), so all lattice errors save a power and its tail is smaller than every inverse log power. Removing the content of B' above R^{1/3} is harmless even in the model sum. For content ideal of norm h the balanced primitive representative of the direction of B' has scale E≍D'/h^{1/n}. There are O(E^{3n}) choices and O(H^{2n}/E^n) orthogonal A' per such choice, since E≪D'≪H; for the given content, unit multiplicity in the balanced boxes is bounded. Summing gives O(H^{2n}D'^{2n} R^{-1/3}) up to log powers. This proves (6), including the thin boundary approximations.

## 5. The descending Buchstab tree

Apply the following identities to each sequence separately, keeping the exclusions of §3. Let A(prime) denote the single-prime contribution. On every z-rough composite ideal take its smallest prime l. Writing t_l=log_Y Nl, we have the exact identity

    A(prime) = S_A(1,z) − Σ_l S_A^+(l,Nl),                            (7)

where t_l≥κ and the superscript means the remaining cofactor must be nontrivial. It also forces t_l≤3/2+O(1/log Y). The first summation includes no term with larger least factor. At any d with u=log_Y Nd<1 the cofactor is automatically nontrivial. If l₀ is the last selected prime, the exact Buchstab identity is

    S_A(d,Nl₀) = S_A(d,z) − Σ_{z≤Nl<Nl₀} S_A(dl,Nl).                (8)

Indeed each cofactor removed from the first term has a unique least prime l below Nl₀. The newly included primes in d are therefore strictly **decreasing** along a path. The remaining cofactor is only constrained by the most recent cutoff and may contain primes larger than all those selected. This is why (8) is inclusion-exclusion, not a count of successive least factors in increasing order.

Take 0<δ<1/50 small after κ. Start at (7). Whenever an accumulated d has u<1−2δ, expand by (8), retaining its S_A(d,z) term for (4). The number of stages is bounded by 1/κ+2. After any expansion following the first subtraction, both the previous product exponent and the next added prime exponent are <1−2δ. Consequently the new exponent is <2−4δ. The initial single l already has exponent ≤3/2+o(1).

At any stopped branch with u≥1−2δ do exactly one of the following.

* If |u−1|≤2δ or |u−3/2|≤2δ, bound it by the narrow-interval upper estimate below.
* For 1+2δ<u<3/2−2δ, take b=d in (6).
* For 3/2+2δ<u<2−4δ, take b=I(w)/d. Its exponent is 3−u+O(1/log Y), in (5).

Thus neither the first factor above the cutoff nor a later jump from just below one can miss all the comparisons. In every use of (6) the remaining cofactor is z-rough. Split it into its ordered prime factors, at most 3/κ+O(1) of them, imposing the last cutoff and the order by inequalities. This is a finite decomposition of exactly the type in §4. In particular the compared side is always nonempty and has an unrestricted final prime.

The reciprocal mass of the Type I leaves in (4), including the root, is at most

    ∏_{z≤Nλ≤Y} (1+1/Nλ) ≪ 1/κ                                     (9)

by Mertens. Each d occurs at most once because its selected primes are decreasing. The implicit constant can be absolute for all sufficiently large Y after fixing the field and κ. The Euler product for S_B(1,z)/B₀ is O(C_S/(κ log Y)). Thus total normalized absolute error from using (4) to compare all Type I terms is at most

    O(η/κ²) · 𝔖 C_S/log Y + o(1/log Y).                              (10)

This is uniform as κ decreases with the order of limits specified here. In particular one never pays a factorial for permuting the chosen primes.

## 6. Narrow intervals and conclusion

For the narrow stopped terms use positivity and bound each by S_A(d,z) or S_B(d,z). The signs in the tree can be discarded for this error. Throughout, Nd≤Y^{3/2+2δ}. The RP §4 upper sieve, or the calculation below, gives

    S_A(d,z) ≪_κ A₀/(Nd log Y),        S_B(d,z) ≪_κ B₀/(Nd log Y)      (11)

apart from errors negligible after summing over d. Here as elsewhere the constants can depend on the initial field and conditions. The constants in (11) are independent of δ. Namely use d≤Y^{8/5}, a fixed gap from exponent two. The line lattice of index Nd has last minimum ≤X^{1−c} except for skew cases treated next. The upper blocks of (4) with sufficiently small fixed power cutoff ≤z then give (11). On a dyadic shell Nd≍D₀, a last minimum >X^{1−c} implies a nonzero vector of length ≪D₀^{1/n} X^{-1+c} by the two groups of successive minima. The number of such vectors is O(D₀² Y^{-2+2c}) in a nonempty range. Each fixes at most Y^{o(1)} candidates d by divisibility of its nonzero norm. On the corresponding skew lattice one needs only primitive points, which number O(1+Y²/D₀) by the two-vector or single-line bound. Their summed contribution is ≪D₀Y^{2c+o(1)}, saving a power on choosing c<1/10. At the fixed places contents are bounded by the initial generator conditions. The ambient lattice needs no skew argument.

The sum of 1/Nd over the narrow d in (11) is O_κ(δ)+o(1). For each of finitely many factor counts, fix all but one factor. The last prime exponent is in an interval of width at most 4δ bounded below by κ. The reciprocal prime sum there is ≪δ/κ+o(1) uniformly by Mertens, and all other sums over [κ,2] are bounded in terms of κ. This proves the assertion. In particular the upper errors in (11) can be made arbitrarily small without tightening any fixed Type I lattice gap.

Comparing the entire tree in (7)–(8) now gives

    | A(prime)/A₀ − 𝔖 B(prime)/B₀ |
          ≤ [O(κ²)+O_κ(δ)+o(1)] · 𝔖 C_S/log Y.

In this formula first choose κ arbitrarily small, then δ in terms of κ and the fixed data, then Y sufficiently large. The bounded number of Type II leaves and their norm-interval comparisons may have arbitrary dependence on those fixed choices. Letting first Y tend to infinity, then δ and then κ decrease proves (3) and (1).

## 7. Good markings and simultaneous auxiliary exclusions

The argument in [smallprime.md](smallprime.md) §6 applies with the following normalizations. Let W=exp((log X)^{1/100}). At fixed good places allow individual generating residues of w or primitive projective lines of modulus norm in product at most W^C on which the cubic is a unit. At additional good primes up to Z=(log X)^J' allow a bounded number of extra forbidden lines through the origin with positive survival. Write d_v for the ordinary additive density on the plane of each marked unit prescription and u_A^*(v) for the joint survival fraction of the intrinsic cubic unit test and the extra tests. With no overlap between the two sets of places the multiplier for the A side relative to the B side in (3) is now

    𝔖_* = 𝔖 · ∏_{v marked} d_v/u_A(v)
              · ∏_{Nv≤Z with extra tests} u_A^*(v)/u_A(v).         (12)

Keep A₀,B₀ with their original meanings. All constants in the marked-power estimates can depend on the fixed supports and fields. The limit is along the common sequence of C07 §5. For fixed powers only one can use the fixed-modulus version.

In (4) and (11), all divisors d have only prime factors of norms ≥z. The extra places are therefore untouched by the congruences on d. Their exact marked densities can be inserted at the start. The extra small exclusions are imposed by the combined upper and lower sieve at their primes, with their product of local survival factors. This gives the same relative error in (4) on replacing 𝔖 by (12) in the comparison. The marked moduli W^{O(1)} can be dropped from every power-saving lattice error. In (6) use instead the upper and lower polynomials for the small exclusions and impose each monomial and all marks by residues on the two generators. The total cost is W^{O(1)}, permitted by C07 (2) and §5, with R=exp((log X)^{1/20}) exceeding every fixed power of W. All tests lie below R and their conditional probabilities give exactly (12) in the model. The content and factorial errors in §4 are smaller than every inverse W-power with those parameters.

For detail on the sandwich, every Type II leaf is a **nonnegative** count in each sequence before its alternating sign in the full tree. The upper and lower small-test polynomials have expectation differing by at most any fixed relative tolerance from the joint product survival conditional on intrinsic units, by the block estimates. At fixed κ,δ the sum of normalized absolute masses of the B leaves is O_{κ,δ}(1/log Y). This follows either by fixing an unrestricted final prime as in §4 or by the crude bound 2^{3/κ+O(1)} times the rough mass in (4). Take the separate polynomial tolerance small enough after κ,δ; this adds arbitrarily little to the relative error of the final result. The ratio of the signed small-test lower and upper masses on actual prime values can likewise be made arbitrarily close to one. Their difference is nonnegative and can be bounded on the intrinsic rough sequence rather than on primes. Use the small-test boundary polynomial times the intrinsic upper sieve, with the small primes through R treated by the long factorial truncations of §4. This gives its independent boundary expectation times the intrinsic upper density up to a negligible relative error. The prescribed tolerance can absorb any fixed ratio of the intrinsic upper to the prime count. The power cutoff of the subsequent angular sieve of C08 [rough.md](../C08/rough.md) is unaffected by increasing this fixed small-test order.

At additional fixed good places with **nonunit** generator data put the corresponding ideal factors in J to begin with. The same normalization can be read relative to the unscaled initial plane lattice, since the volume A₀ includes the exact local density of the prescribed balls there. In the main term the additional factor of C_S is u_B(v)^{-1}, and removing the old factor of 𝔖 costs u_B(v)/u_A(v), giving net u_A(v)^{-1} as in (12). This verifies compatibility with simple-root markings and their fixed higher powers without absorbing an arbitrary constant per marked place.

## 8. Consequences and limits

The geometric input is an irreducible binary cubic written, after an invertible coordinate choice, as a fixed scalar times N_{L/k}(x−αy). The relative plane version (1) then supplies precisely one new absolute-degree-one prime of that cubic, subject to the abelian product constraint and the fixed hypotheses above. In the reversed fixed-γ setting of C08 one can take this output for P. The ordinary readings of its only prime are forced by reciprocity; there is no unknown smaller-prime row from P. Its quadratic inertness can be enforced by the usual initial cube scaling. One can use separately the ordinary two-prime theorem or C07's marked two-prime theorem for H, including its nonabelian variations. This removes one potential mixed prime-reading obstruction. The proof does not control a lifted ray of the unique P-prime over a nonabelian extension of the root field. The other H-prime reading, the simultaneous lower cochains and the actual-lift conditions remain to be handled.
