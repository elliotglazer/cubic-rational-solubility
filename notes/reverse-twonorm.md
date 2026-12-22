# Two cubic norms with scalar prime forms in a relative direction

Conditional on the estimates in paper/normprimes.tex and paper/reverseprimes.tex of the current draft. This is a lemma for the exceptional exchanged-axis construction. It does not address three unrelated cubic norms.

## 1. Statement

Let k be a number field of degree n, K/k quadratic with involution bar. On K take two irreducible binary cubic norms G(v), H(d) over k, not necessarily from the same cubic field. Give each the data and hypotheses of Corollary normprimes:product. Thus off a fixed finite set each is to have precisely two degree-one prime factors to order one in prescribed Frobenius classes, with the product compatibility over the corresponding cubic field. For pairwise nonproportional k-linear forms L_i on K we may require *in addition* that

\[
                       L_i(v\bar d),\qquad 1\le i\le r,
\]

give single prime ideals after the prescribed fixed factors are removed, with Frobenius conditions as in reverseprimes:main. Prescribe compatible fixed congruences and archimedean boxes on v,d in these statements and make the fixed set large as there. Use two-dimensional k-linear identifications of the norm planes with K, invertible integrally at all remaining primes. All auxiliary extensions are fixed first. The fresh scalar primes are distinct and separate from all four fresh norm primes. The construction uses d of size a fixed power of the logarithm of the size of v.

## 2. A sieved norm-plane estimate

Write X=AB with A=B²/T and T=(log B)^M, in the notation of normprimes. Let Z=(log X)^J, J fixed, M sufficiently large depending on J. In the construction of v on the norm plane we can require v to avoid the zeros of finitely many linear forms modulo every k-prime of norm less than Z off the fixed set. They need only be nonzero modulo each such prime, and can depend on B. Even with these restrictions there are

\[
                 \gg X^{2n}(\log X)^{-2}(\log\log X)^{-C}
\]

different v. Use rational primes below Z instead if desired by taking the larger cutoff Z^n. To specify a proof, use the weights F(a),P(b),Q(b) there, v=ab in plane coordinates. The additional exclusions will be called tests E. Put a lower Bonferroni polynomial L_E on their survival, using exactly the blocks and orders in the proof of normprimes:eq6, with Z for the endpoint and sufficiently large fixed initial order parameter. Each modulus has norm at most Z^C and the sum of the absolute coefficients is at most Z^C after increasing C. In fact each is supported on a squarefree product of such primes and can occur at most once per block plus once in the leading term.

For the rough weight Q we first bound the count with L_E below. Fix a good a as in normprimes:eq6. The excluded sets in each plane residue are unions of boundedly many proper subspaces since multiplication by a identifies the planes at every small prime. Write R=(log B)^{δ M}, δ small and M large enough that R>Z, and call the rough exclusions on b in normprimes:eq5 the tests F_r. Temporarily omit content primitivity. The true combined survival has density at least a fixed positive multiple of its product density by the same block calculation, using endpoint R; only the number of excluded lines has increased. The product is bounded below by V(R)(log Z)^{-C}. Here and below the level errors cost at most a fixed power of R times a fixed power of Z times (log B)^{4n} T^{-1/2}, relative to volume. We can make this smaller than every prescribed fixed inverse power of log log B by first taking δ small and then M large.

For clarity the difference between using actual E-survival and its lower polynomial is also small *after* restricting to the F_r-survivors. On each block j below Z let U_j be the E-upper and D_j its difference from the E-lower. Both are nonnegative. The difference from the full lower polynomial is bounded above by
\[
                       \sum_i D_i\prod_{j\ne i}U_j .
\]
For term i drop the rough restriction on the i-th block only. On every other block below Z, rough survival times U_j is bounded by the upper for the combined tests there plus D_j, by subtracting the true E-survival. Use a rough upper on the remaining primes above Z, with blocks cut off at Z. Products of these polynomials are counted at the same level. Under independent residue densities each block survival probability is bounded below by a uniform positive constant by Mertens and the compatibility at small primes. Every upper error and each expectation of D_j is bounded by C₁^{m_j}/m_j! as in normprimes:eq6. Therefore after division by the combined product density the total error is bounded by a constant times
\[
 \left(\sum_{j\ge0} C_1^{m_j}/m_j!\right)
      \prod_{j\ge0}(1+C_2 C_1^{m_j}/m_j!)^2 .
\]
This is arbitrarily small for sufficiently large fixed initial order. Archimedean weights can be counted with their volume by the same lattice bound, using the lower bound on a small ball for the true combined count and a bounded surrounding box for the error. To remove nonprimitive b one only loses the positive part of the polynomial, bounded by one. Use the same tail bound as in normprimes:eq6. This proves the claimed lower bound with normalized Q and L_E.

For P−Q use the argument of normprimes:eq11 separately on each polynomial term. For a fixed such term one inserts in the second moment the extra residues on (a,b) and (a,b′), modulo an ideal m of norm at most Z^C. After a=t(b×b′), these are just additional cylinder events, using the denominator of t in the enlarged residue modulus. This modulus stays polylogarithmic after all truncations. The tail estimates for the diagonal, bad cross lengths, content and truncation errors are unchanged per term. For good pairs the bound normprimes:eq10 is explicitly a total variation bound restricted to the cross divisibility event, and still applies to this smaller event. Thus the R^{-1/3} gain there and the T^{-n} relative gain in the diagonal term of the second moment are unchanged. Choosing M large absorbs the Z^C terms even after Cauchy. Choose the cross cutoff and the arbitrary distribution saving in normprimes:eq2 last as in that proof. This proves the lower bound with P. Passing from weighted pairs to elements loses O((log X)^2) for the weights. Multiplicity per v is bounded: the two primes are separated by size and the bounded archimedean boxes leave boundedly many units relating two generators of either ideal. This establishes §2.

## 3. Averaging the rotations

Take J sufficiently large, e.g. J=20, and a polylogarithmic height H₀=(log X)^D with D sufficiently large compared to J and the constants in reverseprimes. Choose the scale in normprimes for d to give size H₀. The resulting pool of distinct d has size
\[
                        \gg H₀^{2n}(\log\log X)^{-2}.
\]
All these d are primitive outside the fixed set in the sense of reverseprimes, since divisibility by an extended prime would give third-power divisibility of their norm form.
Apply the covariance estimate reverseprimes:cov to the small cutoff Z and the rotations v↦v bar d with d in this pool. The proof is unchanged. The coefficients are polylogarithmic, fixed congruences and signs hold, and primitivity guarantees surjectivity outside the fixed set. The number of pairs with a coincidence of directions is O(H₀^{4n−1}), since given one d each coincidence puts the other on a proper linear subspace. The second moment for the average over this restricted pool is therefore
\[
            O\bigl(X^{2n}(\log X)^{-J+2}\bigr)
\]
after increasing D if needed, counting the exceptional pairs trivially. By Cauchy on the v box this permits replacement of the small models by the prime weights on *any* subset of v, with total error O(X^{2n}(log X)^{1−J/2}). Use the full pool with the required norm condition on v.

For each d the small-model product is positive and bounded below by a fixed constant on all the v furnished by §2 with exclusions L_i(v bar d)=0 at primes above rational primes below Z. Thus the lower bound in §2 dominates this error. Remove the small output norms, higher powers, and if needed primes of absolute degree greater than one using the same fibre estimate as at the end of reverseprimes:main. Shared large scalar primes are impossible by pairwise invertibility and primitivity. A scalar prime shared with G(v) would divide the resultant of the fixed cubic with L_i(v bar d), a nonzero quantity of polylogarithmic size by irreducibility. The norm primes of H(d) are polylogarithmic. This proves §1.

## 4. Geometric application with fixed γ=w

Use the notation of reverseconic over K=k(j), with Im the coefficient of j and A_* of class u+w. Take independent s,d∈K and a square root V²=s/d. We may work over a degree at most four extension of K containing both square roots. More intrinsically, take the radical as an element of the quadratic étale algebra after a tower of quadratic extensions of k. For instance write s/d=g+jh, take t²=g²+3h², a²=(g+t)/2 and V=a+jh/(2a) on the suitable open. All these extensions have degree prime to three and restriction followed by norm multiplies Kummer classes by that degree.

Put F=V³ and A=A_* d³ V³. Take x=Re F/Re A and y=Im F/Im A as in reverseconic, avoiding all zeros. Writing D=x−y, S=x+y, set
\[
     G(s)=\operatorname{Im}(A_*s^3),\quad
     H(d)=\operatorname{Im}(A_*d^3),\quad
     R(s\bar d)=\operatorname{Im}((s\bar d)^3).
\]
Multiplication by Re A Im A takes D to Im(A barF)=N(V)^3 H(d) and S to Im(AF)=G(s). Also 2 Re F Im F=R(s bar d)/N(d)³. It follows that
\[
  \gamma=w,\qquad c=[uR/H],\qquad M=[uRGH],\qquad T=[RGH].
\]
These labels are already defined over the base fields. The actual points on both exchanged factors over the extension therefore give the indicated first Kummer labels over K by norm and multiplication by the inverse degree modulo three.

Since w≠0, G,H are irreducible. Indeed a zero would make A_* a scalar times a cube. The cubic R splits into the three distinct scalar linear forms from Im(v³)=3 Im(v)(Re(v)²−Im(v)²). Thus §1 supplies exactly these three k-linear prime factors alongside the two cubic outputs. The freedom of the two cubic Frobenius products is subject to the full product conditions over their cubic field.

At a fresh G or H prime the character w vanishes. At G one has c=0 locally since A_*s³ reduces to a scalar t of class u and R/H to −N(s)³/t. At H one has c=−T if u vanishes, since G/R reduces to t/N(d)³ with t=A_*d³. At R one has c=T if u vanishes since G/H reduces to a cube. Here all statements are away from the fixed exceptional primes and imposed on distinct prime factors. At the R primes require in addition w=0. There remains a genuine arithmetic condition. At h=0 with γ=w, local membership of z=(−w,−γ) requires c∪γ=0 and c∪w+U∪γ=0. In particular U∪w must vanish. This method does not settle the other old local conditions, the rank choices or the lower obstruction.
