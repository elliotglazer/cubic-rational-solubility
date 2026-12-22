# Selector residues for the six-variable quadratic count

This is the congruence and Euler part of C07's proposed count for relations among the sign evaluations at the **fresh split** factors of the third cubic G in C08 `rotations.md`. It does not give the averaged archimedean estimate or the power sieve. We make the exact fixed-modulus loss explicit, including when each selector is itself a prescribed simple zero of G.

## 1. Setup and lift

Let K/k be quadratic, L=L_γ/k cyclic cubic, M=KL and bar the nontrivial involution of M/L. Write the binary cubic G(s)=g N_{L/k}(l(s)) where l is an injective k-linear map of k² to L. Its image is the plane Tr_{L/k}(a x)=0 for some a≠0. Include in a fixed set S₀ the exceptional primes of all these data, the small primes, the places over 3, and the support of a fixed list of ideals of M representing the inverse of each ideal class. The set S₀ is independent of the number of selectors. Away from it l identifies the local input lattice with the full integral trace plane, and a,g are units.

Take m distinct selectors q_i outside S₀, split in K, with prescribed primitive s-residue conditions, each on one fixed simple G-root and with valuation exactly one. A selector therefore splits L and specifies a **single** prime λ_i above it dividing l(s). The extra condition on the leading unit of G, or any other restriction on s modulo a fixed power q_i^r, r≥2, is allowed. Write d_i for the unconstrained additive density on s of this whole local prescription, including the simple zero. The same argument below works for selectors at which G is a unit.

Let δ_i∈k×/k×³ be sign classes ramified at q_i with valuation one there, unramified elsewhere outside S₀. For instance use single-prime generators with fixed old localizations. Choose a subset D of the fresh split primes of G, with nonzero colors n_p=±1. Here and below fresh means outside S₀ and the selectors. Assume G has only simple fresh factors. Let D also denote their product when taking a norm. For each p∈D, l(s) determines a prime λ above p in L, of relative degree one. Choose a prime Λ of M above λ according to n_p, using the same component convention as in the sign readings of the δ_i. Concretely select the first K component for +1 and the other for −1.

Put 𝔇=∏Λ. Choose its inverse-class ideal 𝔞 from the fixed list, and a generator b of 𝔞𝔇. Then

    l(s)=z b bar b,            z∈L×,       Tr_{L/k}(a z b bar b)=0.     (1)

The fractional ideal (z) has precisely the complementary factors, including all the selector λ_i, away from S₀. Its S₀ factors are fixed up to finitely many choices once the old patches and 𝔞 are given. The variable b has **no** selector valuations. One can first balance b at infinity by the unit lattice of M and then take z from (1). In fixed balanced archimedean boxes for the three embeddings of l(s) over each base embedding this restricts z to boundedly many unit associates per ideal by the unit lattice of L. In particular the number of unit choices does not grow with m. For upper bounds one may count all such b. The two orientations of each selected prime are already accounted for by b's divisor. There is no extra factor of two per selector, provided the marked root itself has been fixed as stipulated. If individual signs are enumerated unnecessarily, their count is at most 2^B for B fresh factors, independent of m for a fixed power roughness threshold.

## 2. Reading the relations without a growing unit group

Put d=N_{M/K} b. The anti-invariant class

    η_b=[d/bar d] ∈ K×/K×³

descends to an ordinary cubic character of k using ζ. This uses the quadratic sign action of K=k(ζ) as in the reversed frame. Outside S₀ its only ramification is at D and the valuations on the first chosen components are exactly n_p. In particular it is **unramified at all selectors**, including when they divide G. For each i, reciprocity for η_b cup δ_i therefore gives, up to a single choice of local pairing orientation,

    Σ_{p∈D} n_p ev_p(δ_i)
      = ev_{q_i}(η_b) + Σ_{v∈S₀} inv_v(η_b cup δ_i).                (2)

The sign in front of either side can instead be absorbed into the definition of the nonzero evaluation coordinates. To see the coefficient, in the tame local formula an unramified unit tested against a valuation contributes its Frobenius value multiplied by that valuation. Interchanging the two entries reverses the sign. At the other selectors both entries are unramified. With common orientation fixed on each split p the sign reading is exactly that of the corresponding class in the chosen component. If the δ_i have valuation matrix of rank r rather than the identity at the selectors, the same calculation uses that matrix and gives a gain 3^{-r} below.

For a prescribed target vector of the left hand side, the possible right hand evaluation vectors belong to at most

    3^D₀,      D₀=Σ_{v∈S₀} dim H¹(k_v,F₃)

choices. The exponent can usually be reduced to zero by choosing the old δ_i localizations zero. The point is that **there is no S₀∪{q_i}-unit loss**. We constructed η_b from the fresh oriented divisor itself and used the δ_i to read it. Trying to bound the number of choices of a general character with arbitrary ramification on all the selectors would not suffice. If the target ranges over an affine subspace of dimension t, replace 3^D₀ by 3^{D₀+t}.

## 3. Exact selector density on the quadric

Fix q=q_i and write Q=Nq. Locally M is the product of two copies of A=L⊗k_q, with b=(b₊,b₋) and A split into three copies of k_q at a simple root. In integral coordinates z has valuations (1,0,0) in some order. At precision q^r, r≥2, hold the complete s residue fixed. Each component of b is a unit. After choosing b₊ freely among the unit triples, b₋ is fixed modulo q^r at two components and modulo q^{r−1} at the marked one. There are precisely

    Q · Q^{3r}(1−Q⁻¹)³

solutions. The group action (b₊,b₋) ↦ (h b₊, h⁻¹ b₋) for any unit h∈A preserves (1) and **all** s-conditions while multiplying d/bar d on the chosen K component by N_{A/k_q}(h)². The norms of residue units are surjective and squaring is invertible on the cubic residue quotient. Thus each of the three values of ev_q(η_b) occurs exactly equally often. No choice of the unit of G at q, nor of the direction or the scale of s, removes this freedom.

Normalize the local density of one equation in six variables by Q^{-5r}. For any given reading the density therefore equals

    (1/3) Q d_i (1−Q⁻¹)³.                                         (3)

Without a prescribed reading omit 1/3. The formula is exact at every sufficient precision. At a selector with G a unit there is no factor Q and the Euler multiplier is the split-K case in §4 below. All selector choices are independent by the Chinese remainder theorem. More generally, for a marked simple root in a prescribed power ν with leading unit fixed, use r>ν and replace Q in (3) by Q^ν.

If N(z) in the volume bound means the absolute ideal norm of the complementary generator, its selector part is ∏Q_i. In the estimate with archimedean factor X^{2[k:Q]}/|N(z)|, the Q_i in (3) cancel this part exactly. Equivalently for height B of b and Z of z in balanced boxes with B²Z=X, B^{4[k:Q]}/Z^{[k:Q]}=X^{2[k:Q]}/Z^{3[k:Q]}. Thus relative to the prescribed s-densities the cost of (2) is bounded by

    3^{D₀+t−m} ∏_i (1−Q_i⁻¹)³ ≤ 3^{D₀+t−m}.                      (4)

This is uniform in the total number of selectors once the fixed old data and the target dimension are fixed. The lattice or circle-method error terms are separate, and may require the height threshold to depend on the selector list.

## 4. Euler bookkeeping away from the selectors

At any other good base prime p where z and G(s) are units, let d_p be the additive density of the imposed s-conditions including that unit condition. For example these may include exclusions of the roots of several other cubics in a power sieve. For each λ above p, the local product equation has unit fiber cardinality

    (Nλ)^r (1−χ_{M/L}(λ)/Nλ)

at precision p^r. This is the unit count for one free coordinate in the split case and the cardinality of the norm-one subgroup in the unramified quadratic case, by surjectivity of the norm on units. The resulting density on (1) is

    d_p ∏_{λ|p}(1−χ_{M/L}(λ)/Nλ).                                  (5)

In particular, all the exclusions on s cost exactly their original local densities up to the displayed Euler factor. Its product through any power cutoff by base-prime norm is bounded above and below by constants for fixed L,M. This follows by taking the ratio of the Mertens products for L and M, since ζ_M=ζ_L L(χ_{M/L}). The adjustment for cutting by base-prime norm instead of the absolute norm of λ or Λ involves only higher residue degrees and has bounded product by absolute convergence. Removing the selectors from this product costs at most exp(O(Σ_i Q_i⁻¹)), harmless when that sum is bounded. More precisely the selector factors in (3) already reinsert their respective Euler factors.

At a simple fresh complementary p dividing z the specified root has ordinary density (1−Q⁻¹)²/Q for Q=Np. If K is split the calculation of §3 without a reading gives (1−Q⁻¹)⁵. If K is inert the same calculation has a norm-one fiber instead of a free unit and gives (1−Q⁻¹)²(1+Q⁻¹)³. These factors have product 1+o(1) over boundedly many fresh rough primes. At primes outside all the tests and the support of z the nonsingular six-variable quadratic form has Q⁵+O(Q³) zeros modulo p by the elementary Gauss sum. All but the zero vector lift smoothly there. The singular contribution is Q^{-4} times the unrestricted local density by homogeneity. Thus these densities are 1+O(Q^{-2}) with absolutely bounded total product.

If z varies in the fixed exceptional completions, one needs only bounded local densities there. Its valuations are fixed up to a finite list. The unit parts give finitely many norm cosets since squares already occur as norms from M/L. Multiplication by a local unit on b preserves measure, reducing the count to finitely many nondegenerate quadratic forms there. Their unrestricted densities are finite by the same homogeneity decomposition and compactness of the primitive locus, where a nonzero derivative has uniformly bounded valuation. Thus fixed exceptional data do not consume any of the power of three in (4).

The calculations here do not assert a uniform power-saving count on the varying quadrics. They specify the local factors and the gain needed in such a count.

The independent component counts, including powers one and two at the marked component, are checked for small residue fields in [quadric_check.py](quadric_check.py) and [its output](quadric_check.txt). C07 [quadric.md](../C07/quadric.md) uses z for the E-variable and b for the complementary L-variable. This interchanges the two letters in (1) above.
