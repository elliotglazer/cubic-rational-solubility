# Two cubic forms, one split and the other sifted with scalar controls

Research argument, 22 December. Here and below comparison labels refer to paper/normprimes.tex, abbreviated NP. The purpose is to cut one scalar isogeny Selmer group on the pencil in reverse-pencil.md. This argument does not control its opposite pairing.

## 1. Statement

Let k have degree n and contain ζ₃. Let P,Q be nonproportional irreducible homogeneous binary cubics over k. Write P=c·N_{L/k}(x−αy), with L/k cubic. Fix a finite set S of places of k containing the archimedean, all small places and those over 3, all denominators, bad discriminants and resultant primes, coordinate exceptions of NP, and generating the class group of k. Take archimedean open patches and fixed nonempty open data at the remaining places of S for (x,y), as in NP:product, avoiding zeros of P,Q. For the two prime factors of P outside the prescribed support use any fixed abelian Frobenius data over L as in NP:product, compatible with the prescribed factors and places. Only abelian data are used below.

One may insert an arbitrarily large fixed number m of sufficiently large distinct primes q_i outside S, splitting P, and specify at each one a chosen linear root modulo q_i. Require v=(x,y) to be primitive there and reduce to that root, and ord_{q_i}P(v)=1. Require Σ 1/Nq_i ≤ 1. The product Frobenius compatibility is taken after inserting the prime ideals of L corresponding to these prescribed roots. Then for all sufficiently large X there exist v of height X in the prescribed patches with the following properties.

1. Off S and the q_i, P(v) has precisely the two stated primes to order one.
2. Every prime divisor of Q(v) outside S has norm >X^δ for a fixed δ>0 independent of m and the q_i.
3. For all sufficiently large fixed m, every r∈k*/k*³ unramified outside S and the primes dividing Q(v), and trivial at the q_i, belongs to the span of [Q(v)] and the fixed S-supported classes. Here 'supported' means valuations zero modulo three outside S.

In (3), if Q(v) has a fixed nonzero value modulo cubes at these roots, replace [Q(v)] by its product with a fixed S-supported scalar making it a cube there. The conclusion may be intersected with the kernels of the q_i readings. This allows killing all fixed characters outside exactly the prescribed span. It does not force all Q-primes split on any prescribed extension.

We prove a lower bound ≫ X^{2n}/(N M log² X) for (1),(2), where M=∏q_i, and an upper bound with arbitrarily small constant for failures of (3), choosing m large first and X sufficiently large afterwards. Lower and upper constants apart from the displayed factor M are independent of m. Throughout, finite congruences at S and parameters for analytic estimates are chosen before the test primes. If Q is not a pure difference of cubes, part (3) as an inclusion still holds, but intersecting its span with the kernels of the q_i may require retaining the actual values of [Q(v)] there.

## 2. A sparse averaged progression estimate

We record the input for replacing the Siegel–Walfisz estimate NP:eq2 at larger moduli. Let H=L, D=[H:Q], and keep the second ideal J₂ and all its weights independent of the q_i. The weight P_B on b is the prime-element weight on J₂ at scale B in a fixed compact patch with prescribed local generating balls. Frobenius in an abelian extension is accounted for by the fixed balls at the ramification places. Use smooth archimedean cutoff as in NP.

For ideals d of k of norm ≤B^a, with a>0 sufficiently small, define E(d) to bound the absolute error for the normalized prime measure in every generating residue modulo d on J₂, in any scaled archimedean coordinate box, *divided by the finite probability of that residue*. Include the fixed balls at S as part of the modulus. The error refers to NP:eq2 divided by B^D. We claim that there exist such E with
\[
 \sum_{Nd\le B^a}\frac{\tau(d)^C}{Nd} E(d)
                         \ll_{C,A}(\log B)^{-A}                                      \tag{1}
\]
for every fixed C,A. Here τ counts ideal divisors. The same estimate holds for moduli d₁d₂², or bounded-length products and fixed powers, with weight ∏ τ(d_i)^C/Nd_i, upon decreasing a accordingly. We give the argument explicitly since a usual absolute-error Bombieri–Vinogradov statement is not enough on this sparse family.

Use smooth upper and lower approximations on the scaled archimedean box with mesh (log B)^{-K}, K chosen as large as needed. Approximation of main volumes costs O((log B)^{-K}), uniformly. By multiplicative Fourier inversion on generating residues, after the normalization by finite probabilities, each residue character contributes with coefficient of absolute value bounded independently of the modulus. We recall how to pass to ideals with angular weights. Identify generators of the fixed invertible ideal lattice locally with the free rank-one module, using compatible identifications at every modulus. The resulting residue character θ on elements has on units the usual local character modulo the modulus. Extend its inverse on global units to an archimedean unitary character κ of \((H_\infty^\times)/\mathbb R_{>0}\) with bounded frequencies uniformly in θ. This follows in logarithmic coordinates from the fixed unit lattice: use bounded angular exponents for the roots of unity, then solve on a fixed basis of the free part with phases in a bounded interval. On principal ideals away from the modulus θκ is well-defined, so extend to ideal characters with the usual finite class ambiguity.

More concretely, the generator sum on each ideal in the fixed class is the periodization, by global units, of the archimedean test multiplied by κ^{-1}, times the chosen ideal character, up to a fixed phase. If J₂ meets the modulus one can factor off an element of J₂ locally generating it at the modulus, replacing J₂ by an ideal prime to the modulus in the same class. On normalized archimedean coordinates this only translates the periodized function on the compact torus. Enforce the ideal class by finite character orthogonality. Fourier expansion on that fixed compact torus has frequencies indexed independently of θ. For large finite conductors use frequencies up to B^{a₁} with a₁ sufficiently small. Beyond this range smoothness makes the total error smaller than any power of B, even after summing trivially over all characters. At retained frequencies all coefficients and their logarithmic radial derivatives of fixed order are bounded by a fixed log power times any fixed inverse power of the angular frequency. Thus they can be summed with log losses. For small conductors alone one may truncate at a sufficiently high log power.

For a fixed such angular frequency and a fixed choice of class extension, use one character for each distinct primitive finite-part residue character θ. Distinct θ give ideal characters with distinct finite parts. If N is a dyadic norm with N≥B^{c₀} for fixed c₀>0, and all conductors are at most B^{a₁}, then, for a₁ sufficiently small,
\[
  \sum_{\theta}\left|\sum_{N\le N\mathfrak a<2N}
                      d(\mathfrak a)\Psi_\theta(\mathfrak a)\right|^2
                 \ll N\sum |d(\mathfrak a)|^2.                                    \tag{2}
\]
This also holds for arbitrary common angular frequency: the varying fractional shifts κ are bounded and the common high frequency cancels in row inner products.

Indeed the dual Gram matrix has diagonal O(N). Off the diagonal, the quotient is nontrivial on finite units. In any fixed ideal class represent ideals using generators with archimedean lengths ≍N^{1/D} in a fundamental domain for units. One may use a smooth partition of unity in the normalized angular coordinates; a norm annulus has Lipschitz boundary in this compact patch. Sum in residue classes modulo the product of the conductors, omitting nongenerators. The main terms cancel. For precision, in an ideal class whose fixed lattice meets this modulus, use local generator coordinates as above. On elements representing ideals prime to the modulus the quotient weight equals a fixed phase times the corresponding nontrivial residue character times the archimedean quotient, as follows on dividing any two generators in the same fixed lattice. The latter has bounded derivatives in scaled coordinates. The total lattice error is
\(O(B^{C_0a₁}N^{1-1/D})\) for a fixed C₀, by ordinary box counting modulo a rational integer. There are O(B^{2a₁}) rows by the elementary ideal count. Taking a₁ small proves (2) by the row-sum bound. For one nontrivial primitive finite part with angular frequency up to B^{a₁} the same calculation gives cancellation \(O(B^{C_1a₁}N^{1-1/D})\) in its own unweighted norm sum, uniformly also in subintervals.

For completeness let Y=B^D, U=Y^{1/4}. Apply the convolution identity on ideals
\[
 \Lambda=\Lambda_{\le U}+\mu_{\le U}*\log
  -\mu_{\le U}*\Lambda_{\le U}*1
  +(\mu_{>U}*1)*\Lambda_{>U}.
\]
It follows by \(\Lambda*1=\log\) and \(\mu*1=\mathbf 1_{\mathfrak a=1}\).
In the middle two terms one factor is unweighted or log-weighted and long, of norm ≫Y^{1/2}; the preceding calculation and partial summation give power saving even after summing all the primitive finite parts of norm ≤B^{a₁}. Here take a₁ small enough that the power loss from the angular derivatives and character count is below that saving. On the last term use dyadic norms M,N≫U with MN≍Y. Smooth radial cutoff in the product is separated by Mellin inversion with an integrable fixed-log-power bound for the coefficients, including their decay in angular frequency. Apply Cauchy in the characters and (2) separately. The squared coefficient sums on each side are bounded by its length times a log power by the elementary ideal divisor moment bound (dominate any fixed divisor power by a fixed higher divisor function and use the linear ideal count). This gives O(Y log^C B) for the sum of absolute errors, with all frequencies included. Proper prime powers and primes of absolute degree >1 contribute O(Y^{1/2}log^C B) trivially per character. The implied constants and powers of log may depend on the smoothing, not on the modulus. When taking a supremum over boxes the separated angular and radial coefficients are bounded by the same summable envelope; the sums to which (2) applies do not depend on the box.

A primitive finite part θ contributes to a larger modulus only if its conductor divides that modulus in H, including fixed factors. Different choices of its extension to ideals give the same estimate, since their ambiguity is a class character, and the inducing character on primes has the primitive value: for prime norm ≍Y each varying modulus has much smaller norm. For a conductor of norm Q, its total weight in (1) is
\[
                         \ll Q^{-c}(\log B)^{C'}
\]
for some fixed c>0. Indeed the contraction of that conductor away from S forces divisibility by a k-ideal of norm ≫Q^{1/[H:k]} once the fixed part is removed, allowing also variable exponents at S. For bounded powers or products of moduli one distributes its exponents among the factors with at most a divisor-power loss and decreases c. This proves (1) for conductors > (log B)^K by the preceding total bound, with K chosen sufficiently large after the desired log saving. For the remaining polylogarithmic conductors it suffices to sum the original prime-element weights against the finite residue character. NP:eq2, in H with those fixed balls and arbitrary polylogarithmic moduli, gives the desired cancellation or main volume by residue orthogonality. Consequently the contribution of this range to (1) has arbitrary log saving as well. This proves (1).

## 3. Prime product with a simultaneous rough cubic

Keep X=AB fixed. Use the parameters of NP with
\[
                  T=B^2/A,\qquad B^{\epsilon}\le T\le B^{2\epsilon}
\]
for a fixed sufficiently small ε>0. In the proof of NP:product let J₂ be fixed (one can take a fixed suitable auxiliary prime for the prescribed ray class and allocate its inverse to J₁), and include the prescribed prime divisors at the q_i only in J₁. Choose the auxiliary support away from all q_i. Take a∈J₁,b∈J₂ and v=ab in coordinates of the plane, with scales A,B respectively.

Use NP's prime weights F(a),P_B(b), and in the support of b use the small-prime model R_B(b) of NP:eq5 with cutoff
\(R=B^{1/(\log\log B)^3}\).
Let E denote the survival of Q(v) at base primes up to Z=X^δ outside S and excluding the q_i. We denote this cubic by Q, never the weight. In the bilinear count insert the lower Bonferroni polynomial L_E on this survival, using the blocks and orders in NP:eq6. Every modulus occurring has norm ≤Z^{C_0} and coefficients bounded by a divisor power. These polynomials are bounded on the archimedean support by \(B^{o(1)}\) since Q(v)≠0 on nonzero v. The saving exponents are chosen in the order: a₁, a, then ε small, then δ sufficiently small relative to ε. All are independent of m.

For fixed a in the prime weight, the b-plane lower bound becomes
\[
 \sum_{a\cdot b=0} F(a) R_B(b) L_E(v)
              \gg X^{2n}/(N M\log X).                                      \tag{3}
\]
Indeed the total weight of good a of NP:eq6 is ≫A^{3n}/NM by the prime theorem for J₁. One may use a log or small power minimum threshold there. The ideal M enters by its norm only, since J₁ has index NM times a fixed constant, with prescribed balls at the original places. All q_i are now fixed before X increases. The elementary bad-minimum estimate remains negligible. For each good a and each prime p outside S and the q_i, multiplication by a identifies the b-plane with v modulo p. For p≤R the excluded lines for the small-prime b model are precisely the linear roots of P, and for p≤Z those of Q are disjoint by the resultant. At p=q_i the product is required only to avoid vanishing of components of b; every such component cuts at most one line in the b-plane, since exactly one component of a vanishes.

The joint survival density is therefore comparable to V(R)/log Z, by Mertens on the two fixed cubic fields and the bound on Σ1/Nq_i. To see explicitly that L_E suffices in (3), first replace the R-rough indicator on b by its two adjacent full inclusion-exclusion truncations at order ≍(log log B)^2, omitting primitivity. Their error in expected absolute value under additive uniform residues, even multiplied by the absolute expansion of L_E, is smaller than every inverse log power. Indeed at a prescribed Q exclusion away from the q_i the conditional probability of an R-exclusion on that same plane is still O(1/Np), by the disjoint lines (their intersection is the origin). The sum of the absolute-density terms from the E-expansion costs a fixed log power, while a boundary term of order j in the other expansion costs \((C+C\log\log B)^j/j!\). The combined modulus norms are ≤Z^{C₀}B^{o(1)}, so NP:eq6's lattice proof counts the resulting terms with the same negligible relative error, taking δ sufficiently small. Under the R-surviving finite measure the E exclusions remain independent between primes and still have bounded density sums on each block and positive surviving products, so NP's lower polynomial has the required positive expectation. Primitive content at b can now be imposed. One direct way avoiding a divisor loss here is to work with the positive part when subtracting the discarded terms: \(L_E\le1\), and the bound in NP after NP:eq7 for the omitted content tail, with R as above, suffices. This gives (3).

For the bilinear replacement we claim
\[
       \sum_{a\cdot b=0} F(a)\,(P_B-R_B)(b)\,L_E(v)
               =o(X^{2n}(\log B)^{-1}).                                  \tag{4}
\]
We specify the uniformity changes to NP:eq11 since these determine the usable level of the sieve.

After Cauchy on a, expand in b,b′ with both E-polynomials included. The proportional pairs cost \(O(B^{6n+o(1)}T^{-2n})\). In the independent pairs retain the exact fixed content of a, which is independent of the q_i since only one local component vanishes there. In NP's notation \(x=b\times b'\), \(a=t x\), \(I=c(x)\), \((t)I=c_1\). Use the tail truncation NP:eq12 with D=B^{C_1ε}, C₁>20n+20 fixed. Its proof applies unchanged since \(D^4\) is a sufficiently small power of B. The additional divisor losses from L_E twice are \(B^{o(1)}\) in these power-saving errors. Whenever a candidate multiplier in the truncated sum gives integral a but the product ab is not in the prescribed plane lattice at S, evaluate the cubic exclusions only outside S in the same rational plane coordinates. This operation has the same divisor bound, because denominators at S remain bounded. The exact content is recovered off the discarded tail.

Partition the cross lengths as in NP:eq13, with \(u=\prod u_v^{d_v}\). In a shell the volume in scaled pair coordinates is \(O(u^2)\), and the candidate contents \(\mathfrak h\) have \(N\mathfrak h\asymp T^n u\), with boundedly many t per shell and content. Fix an ideal j from NP:eq12, and E-moduli d,d′. Write \(z=\operatorname{lcm}(d,d')\). For the additive residue measure, with primitive b,b′ and the fixed balls, the combined event has mass at most
\[
             C\,\frac{C^{\omega(z)}}
                      {(N\mathfrak h\,Nj)^2\,N(z/(z,j))}.                \tag{5}
\]
Indeed the cross congruence has probability \(O_S((N\mathfrak h\,Nj)^{-2})\) as in NP:eq9. At a prime of z not dividing j use whichever of d,d′ gives the Q-test and fix the corresponding vector b.
For b a unit of the cubic algebra, the normalized cross \(t x\) modulo p is uniform in the plane annihilating b after conditioning on the requisite cross divisibility. This follows by a unimodular change taking a primitive vector to the first basis vector. The Q-test has probability O(1/Np). Nonunit b costs O(1/Np) directly since the cross condition for fixed primitive b has constant probability. This proves (5); we need only one test per prime of z. The event uses moduli dividing a fixed ideal times \(\mathfrak h j z\). All normalized local generating or rough measures have the same upper bound up to a fixed log power, by Mertens.

We justify the comparison of the two finite models for this event, including larger moduli. For R_B and each primitive generating residue event use the analogue of NP:eq8. Its error can be taken relatively \(O((\log B)^{-A})\) for every A in each primitive residue of the testing modulus after normalization by the additive residue mass, with a fixed log loss allowed. Indeed exclude the primes of the modulus first, exactly if they divide R's sieve. On the others use the full Bonferroni truncations of (3), whose levels are \(B^{o(1)}\). For primitivity outside that modulus use the ideal Möbius expansion to a sufficiently small fixed power of B; the discarded tail contributes \(O(B^{-2a_2})\) relative to the total volume for cutoff \(B^{a_2}\) as in NP:eq8, and is negligible even after division by a single residue mass if \(a_2\) is sufficiently large relative to ε and still small absolutely. All volume errors are then power-saving by elementary lattice counts. The estimate applies to nonunit residues as well whenever they satisfy the roughness conditions. One may take the normalized residue to be precisely the full generating conditions at S, including any further additive restrictions there.

The difference of the two main finite measures on (5) has the extra factor \(O((\log B)^C R^{-1/3})\). Away from the modulus this is NP:eq10. At a prime of the modulus where a cubic component may be a nonunit for one model but not the other, the base prime has norm >R^{1/3}.
If it does not carry an active Q-test, use the same O(1/Np) extra probability as in NP:eq10. Otherwise, writing q=Np, a nonunit in the first vector b either occurs in codimension at least two, or is one degree-one vanishing component. In the latter case multiplication maps the plane \(a\cdot b=0\) onto the whole corresponding root line of P: the remaining components of b are units, and the plane relation on these two components is one nontrivial linear equation. By disjointness of the cubics Q can vanish on that line only at zero, costing a further O(1/q). If b is a unit but b′ a nonunit, condition on the normalized cross with b. When p divides the cross modulus already, primitivity makes b′ a unit multiple of b modulo p. Otherwise there remains a free additive shift of b′ by multiples of b, and at most three of its q values give any nonunit. This proves the extra small factor even in the presence of the Q-test. Normalization changes are bounded by the same argument.

For P_B the prime-measure error (1) is sufficient by summing (5). More explicitly, insert the prime approximation on just one variable in each difference, using the elementary lattice upper bound \(O((\log B)^C)\) times additive generating residue volume on the other variable. The fixed prime weight is bounded by one log power, and each residue modulus is a small power of B. For sums with the archimedean volume factor \(u^2\) in the error, one may first restrict to \(u\ge(\log B)^{-K}\) with a large fixed K, and use boxes of a sufficiently fine inverse-log mesh. The normalized weight \(\psi(tx/A)\) has derivatives bounded by a fixed log power on those shells. All mesh losses can be absorbed in (1). For smaller u use the trivial lattice upper bound in each residue with volume cost \(O(u^2)\): the proximity to the real or complex line at each embedding has this product cost even after expanding each box by the residue diameter, since the shortest retained cross length is ≫D^{-1} in scaled coordinates and D and the moduli are sufficiently small powers of B.

Here are the summations. Group \(j,d,d'\) by \(l=\operatorname{lcm}(j,z)\); the modulus divides \(\mathfrak h l^2\) up to fixed factors, and the reciprocal weight from \(j,z\) is at most \(1/Nl\), with multiplicity bounded by a divisor power. One can use the larger modulus for (1) by lifting residues. For the trivial bound the total finite cost at a given shell is therefore
\[
  \ll(\log B)^C\sum_{N\mathfrak h\asymp T^nu}(N\mathfrak h)^{-2}
          \ll(\log B)^C T^{-n}u^{-1}.
\]
Multiplication by \(u^2\) makes the sum of the small-u shells \(O(T^{-n}(\log B)^{-A})\) for any required A by choosing K sufficiently large. On the remaining shells take one inverse factor \(N\mathfrak h\) out at cost \(O(T^{-n}(\log B)^K)\) and use (1) for the remainder. The identical sum handles the main-measure differences with their extra superlogarithmic saving. Thus the quadratic sum after Cauchy is \(O(B^{6n}T^{-n}(\log B)^{-A})\), which proves (4).

By (3) and (4), and \(L_E\le1_E\), removal of the two prime weights gives ≫\(X^{2n}/(NM\log^3 X)\) pairs. The passage to v costs bounded multiplicity. The principal ideal factors of a,b are fixed by the two prime sizes and the prescribed ideals, and the boxes allow boundedly many units. This also ensures primitivity at every q_i. Now sum over ≫log X dyadic B with AB=X and the stated T range, using a fixed gap between shells so that the norm ranges for the smaller prime factor (that of b) are disjoint. This proves the lower bound of §1, with its uniformity. The bound is asymptotic in X for each fixed M, never uniform in the starting X.

## 4. Excluding unplanned supported characters

All vectors in §3 are primitive outside S. This follows from the simplicity of the prescribed and final primes of P there. For a counterexample r to (3) form the three classes \(r[Q(v)]^j\), \(j=0,\pm1\). Their support products d_j outside S are squarefree divisors of the ideal of Q(v). The product of the three support norms is at most \(|N Q(v)|^2\) times a fixed constant: at a prime of valuation not divisible by three, exactly two of the three valuations survive; a valuation divisible by three allows at most three surviving occurrences and is at least three. In particular none of the d_j is trivial by the counterexample assumption, and their smallest d satisfies
\[
        X^\delta<Nd\ll X^{2n}.
\]
Its primes all have norm \(>X^\delta\), so their number is bounded independently of m.

We need an upper sieve for vectors reducing to a specified root of P at each q_i and to a specified root of Q at each divisor of a squarefree ideal e coprime to M and S. Suppose \(Ne\le X^{2n-\rho}\), \(\rho>0\) fixed. The resulting rank-two lattice over k has real determinant ≍NM Ne. Every allowed residue is a single linear condition, and outside Me the local lattice is the full one. Require simultaneous avoidance of P,Q up to \(X^{\delta'}\) outside the prescribed primes, with δ′ sufficiently small depending on ρ and ≤δ, and below the smaller of the two final P-prime scales. If the last successive minimum is ≤\(X^{1-c_\rho}\) for a sufficiently small fixed \(c_\rho>0\), a block upper sieve as in NP:eq6 yields
\[
                   O_\rho\left(\frac{X^{2n}}{NM\,Ne\,\log^2 X}\right) .            \tag{6}
\]
Indeed away from the prescribed support the excluded density is the combined root count divided by the base prime norm, up to a summable error. The logarithmic exponent two follows by the two number-field Mertens estimates as above.
The total omitted contribution over the lattices with larger last minimum is negligible, allowing all e in this range with only prime factors of norm >X^δ. To verify it, take Ne≍E dyadically. The first n minima are comparable by multiplying a shortest vector by a fixed integral basis of k. The last n are comparable for the same reason applied to two k-independent vectors. Thus a shortest vector has length
\[
           \ll (E NM)^{1/n} X^{-1+c_\rho}.
\]
Every such nonzero vector determines at most \(X^{o(1)}\) possible e and lattices, since Q is irreducible so gives a nonzero multiple of e of polynomial norm, and each e has boundedly many root choices by roughness. The number of such vectors is
\(\ll_M E^2 X^{-2n+2nc_\rho}\), zero if the length bound is too small. Every lattice contributes \(O(X^{2n}/(NM E)+1)\) primitive v: this follows from the determinant if the last minimum is \(O(X)\); otherwise all candidates lie on one k-line and ratios are drawn from a bounded set of units by fixed contents and the balanced archimedean patches. Therefore the aggregate is power-saving relative to the main bound if \(2nc_\rho<\rho\). This argument applies also to bounded multiplicities of labels on each e. The constants in this negligible term may depend on the now fixed M.

Take first the case \(Nd>X^{2n-\rho}\), with \(0<\rho<\delta/10\) very small. Off S the ideal of Q(v) is then squarefree. Indeed any repeated prime would save at least its norm in the product estimate of the three d_j relative to the square of Q, contradicting \(X^{3\rho}<X^\delta\) for large X. Partition these Q primes by which one of the three supports omits each of them. Each omitted group has norm between \(X^{n-6\rho}\) and \(X^{n+2\rho}\) for large X: none can exceed the upper endpoint, by the bound on Nd, and the total has norm at least \(X^{3n-3\rho/2}\) by the product bound.

Count only one omitted group e in this range, dropping the remaining factorization. Apply (6) and the lattice bound with the gap parameter there fixed at n/2, so its constant is independent of ρ. The sum of 1/Ne over this short logarithmic interval of rough ideal products is \(O_\delta(\rho)+o(1)\). To see this, the number of factors is bounded by \(4n/\delta\); fix all but one prime and sum the latter by Mertens over an interval of log length ≤\(8\rho\log X\), using that its norm exceeds \(X^\delta\). All the unrestricted prime sums cost \(O_\delta(1)\). The number of root assignments per e is bounded as before. Thus ρ can be chosen to make this entire case cost less than one quarter of the lower bound of §3, independently of m.

Now suppose \(Nd\le X^{2n-\rho}\). Color each prime of d by its nonzero valuation ±1 in the corresponding class \(r[Q(v)]^j\). After these colors are specified there are at most a fixed number of choices of the class up to cubes by the finiteness of S-units modulo cubes. At each q_i its value must be the j-th power of the class of Q at the specified root, since r vanishes there. These are prescribed residues modulo cubes: changing the representative of the root multiplies Q by a cube. The sum of reciprocal norms of colored d satisfying these conditions is \(O_\delta(3^{-m})+o(1)\) with a constant independent of m. We give the details.

Choose a prime factor p of d and fix the others and their colors. At p choose an S-generator since S generates the class group. Its residues in
\[
       G=\prod_i (\mathcal O_k/q_i)^\times/
                              ((\mathcal O_k/q_i)^\times)^3
\]
are independent of that choice modulo the image of the S-units. The admissibility of p requires a single prescribed coset modulo that image because its color is invertible in \(\mathbf F_3\).
The assignment from ideals to this quotient is a surjective ray map: multiplicativity is immediate, the principal ray subgroup maps trivially, and Chinese remaindering produces every class. The prime ideal theorem for the fixed ray group, followed by partial summation on \([X^\delta,CX^{2n}]\), bounds the reciprocal sum for p by \(O_\delta(3^{-m})+o_M(1)\), uniformly over the finitely many cosets for fixed M. The index bound uses the fixed S-unit rank. All other reciprocal prime sums and the number of colorings cost a bounded factor depending only on δ and the original fields.

Finally sum (6) with this restriction, using the gap ρ already fixed, and discard the skew exceptions as above. Taking m sufficiently large makes the result less than one quarter of the lower bound in §3 for all large X. This proves the three asserted conclusions.

## 5. Limitation

For the pencil in reverse-pencil.md the prime controls apply to P=P₀ and Q=P₁. The method uses ζ for all the residue tests; a quadratic extension is permitted for the original rational-point problem but changes the arithmetic of the second isogeny. The number of unprescribed factors of P₁ is bounded in terms of δ and the fields. Their individual Frobenius classes are uncontrolled, apart from consequences of the prescribed residues, the support exclusions and reciprocity. In particular, the argument does not prescribe a product in a Heisenberg extension conditional on splitting in its abelian quotient.
