# Linear prime values and a prescribed exceptional class modulo cubes

Proof draft, 22 December 2026. This supplies the prime values needed for the paired elliptic conic in reverse-conic.md. The proof uses the quantitative savings in [Kai, *Linear patterns of prime elements in number fields*, Corollary 9.2 and proof of Theorem 12.1, pp. 54–55](https://arxiv.org/pdf/2306.16983#page=54). It is independent of the Selmer assertions. A cube multiplier is essential to this argument. In particular it does **not** prove simultaneous primality of the norm and the linear forms.

## 1. Statement

Let \(K/k\) be a fixed quadratic extension of number fields, \(n=[k:\mathbf Q]\), \(d=2n\). Fix nonzero \(k\)-linear maps \(L_i:K\to k\), \(1\le i\le r\), with pairwise distinct kernels, fractional ideals \(\mathfrak a_i\) of \(k\), and integral bases for taking boxes. Use any fixed full lattice \(\mathfrak b\) in \(K\) which is a fractional ideal of \(K\). Write \(S\) for a fixed finite set of rational primes, containing the small primes specified below, the ramified primes of \(K\) and all denominators and exceptional primes of the lattices, forms and pairwise determinants. In particular, outside \(S\), all the indicated ideals are locally the unit ideals and the maps and each pair of them have full rank on integral reduction at each prime of \(k\).

Consider \(v\in\mathfrak b\) in a fixed box of sidelength \(O(X)\), satisfying

* fixed congruences at \(S\) ensuring \(L_i(v)\in\mathfrak a_i\) with \(L_i(v)\mathfrak a_i^{-1}\) coprime to \(S\) for every \(i\),
* \(v\mathfrak b^{-1}\) is prime with norm \(\gg X^d\).

Here boxes are inside \([-C X,C X]^d\) with fixed \(C\). Fix any \(R>0\). With \(O(X^d(\log X)^{-R})\) possible exceptions among all these \(v\), one can choose \(\beta\in\mathcal O_K\), of size at most \(O((\log X)^D)\) for a suitable constant \(D\), such that

\[
                L_i(\beta^3v)\mathfrak a_i^{-1}
            \quad(1\le i\le r)
\]
are distinct prime ideals of \(k\), each of norm \(>X^{n/2}\), coprime to \(S\) and to \(v\mathfrak b^{-1}\). One can prescribe \(\beta\equiv 1\) to any fixed accuracy at \(S\), and require \(\beta/(\log X)^D\) to lie in any fixed open box. Thus the exceptional coordinate \(u=\beta^3v\) has exactly the prescribed class of \(v\) modulo cubes.

In particular the \(v\)'s can be drawn from *any* set of size \(\gg X^d(\log X)^{-R+1}\) subject to these conditions. There is no need to treat a Frobenius condition on this set by the linear-forms theorem. The conclusion here about primes in \(k\) does not prescribe nonabelian Frobenius for those primes.

## 2. Comparing large and small prime models

Put \(Z=(\log X)^B\) and \(H=(\log X)^D\). First \(B\) will be sufficiently large in terms of the fixed fields, the number of forms and \(R\), then \(D\) sufficiently large in terms of \(B\). In particular fixed powers of \(\log\log X\) cost less than \((\log X)^\delta\) for any fixed positive \(\delta\), even if their implied constants depend on \(D\).

Write \(\Lambda_i(y)\) for the ideal von Mangoldt function of \(y\mathfrak a_i^{-1}\), zero at zero. Let \(C_{i,z}\) denote Kai's Cramér model, Definition 5.1, with rational prime cutoff \(z\). This is the indicator that the same ideal is coprime to all rational primes below \(z\), multiplied by
\[
    (\operatorname{res}_{1}\zeta_k)^{-1}
    \prod_{p<z}\ \prod_{\mathfrak p\mid p}(1-1/N\mathfrak p)^{-1}.
\]
The multiplier is bounded below by a positive constant and above by \(O((\log z)^n)\), by the ordinary Mertens bound.

Restrict \(v\) to the fixed congruences, a finite union of lattice cosets. Write \(v=v_*+M x\), \(x\in\mathbf Z^d\), on each coset. Restrict \(\beta\) to a fixed congruence coset of 1 modulo an integer supported in \(S\), sufficiently tight for all the output valuations at \(S\). For fixed \(\beta,\beta'\) of size \(O(H)\), consider the \(2r\) affine maps
\[
                L_i(\alpha^3(v_*+Mx)),\qquad
                \alpha\in\{\beta,\beta'\}.
\]
Call the pair good if the \(2r\) kernels over \(k\) are all distinct and both multipliers are primitive over \(k\), meaning neither is divisible in \(\mathcal O_K\) by any prime ideal of \(k\). Thus the restriction of any linear part to the integral kernel of any other has finite cokernel. Their coefficient heights are \(O(H^3)\). For good pairs we claim that in a box \(\mathcal V\) for \(v\) as above, subject to these congruences only, one has
\[
 \sum_{v\in\mathcal V}
   \left(\prod_i\Lambda_i(L_i(\beta^3 v))-
         \prod_i C_{i,Z}(L_i(\beta^3v))\right)

   \left(\prod_i\Lambda_i(L_i(\beta'^3 v))-
         \prod_i C_{i,Z}(L_i(\beta'^3v))\right)
 \ll X^d(\log X)^{-B+1}.                                      \tag{1}
\]
This step treats all \(v\), including composites.

To prove (1), expand the product and replace each occurrence of \(\Lambda_i\) by \(C_{i,Q}\) at the large cutoff of Kai's proof of Theorem 12.1. The replacement costs \(O_A(X^d(\log X)^{-A})\) for any fixed \(A\). Indeed the designated difference has the arbitrarily large logarithmic savings of Corollary 9.2 on a box of sidelength \(O(X(\log X)^{3D+1})\). The other factors, including the small cutoff models, are bounded by \(O((\log X)^{O(1)})\). The generalized von Neumann theorem D.3 applies exactly as in that proof after rescaling. Different fixed target ideals cause no difficulty, since each is identified with \(\mathbf Z^n\) by its own basis and D.3 concerns integer matrices. The coefficient bound costs just a fixed power of \(\log X\). We only need \(Q\) larger than every fixed logarithmic power with \(\log Q\ll(\log X)^{1-\delta}\) for some fixed \(\delta>0\), as in that proof.

For clarity take any mixture of the two cutoffs on the \(2r\) forms. Its main term divided by \(X^d\) is the box volume divided by \(X^d\), with the fixed lattice normalization and the common factor \((\operatorname{res}_1\zeta_k)^{-2r}\), times the product of the local densities. At \(p\), impose nonvanishing modulo every prime above \(p\) only for the forms active there, multiplying by \(\prod_{\mathfrak p\mid p}(1-1/N\mathfrak p)^{-1}\) for each active form.

Here are details of the uniform error. Outside the fixed exceptional set any one active form has full integral rank on reduction at each prime of \(k\). Indeed write \(L_i(y)=\operatorname{Tr}_{K/k}(b_i y)\) and include all exceptional primes of the \(b_i\) in \(S\). If a prime splits in \(K/k\), primitivity of \(\alpha\) means at least one coordinate of \(\alpha\) is a unit, which suffices for the trace. For an inert prime the claim follows by nondegeneracy. Thus the excluded fraction \(g(p)\) is \(O(1/p)\). At the fixed primes it is zero by the congruences. Include all sufficiently small primes in \(S\), so that all fractions are bounded away from one. This gives the sieve dimension bound in [Kai, Lemma B.2](https://arxiv.org/pdf/2306.16983#page=64) over the rational integers, by Mertens. The lemma applies also to the mixed system, since it is just one excluded subset at each rational prime. At a squarefree modulus \(m\le X^{1/4}\), counting the allowed or excluded residue classes separately in the box gives discrepancy \(O(m X^{d-1})\). Summing costs \(O(X^{d-1/2})\). The fundamental lemma with this level and sieving limit \(Q\) gives error \(O_A(X^d(\log X)^{-A})\) after all normalizations, since \(\log X/\log Q\gg(\log X)^\delta\).

Except at a set of primes with product \(\ll H^{O(1)}\), even pairwise independence holds on reduction by the nonzero pairwise determinants. There each normalized factor is \(1+O(1/p^2)\), for every choice of active forms. This follows from the first two terms of inclusion–exclusion, using independence also across distinct primes above \(p\) by CRT. At exceptional primes it is \(1+O(1/p)\) by the preceding single-form calculation. The factors below \(Z\) are identical in all four terms and their product is bounded by a fixed power of \(\log\log X\), by the bound on the product of exceptional primes. Above \(Z\) the products differ from 1 by \(O((1+\log H)/Z)\). This gives (1) upon subtracting.

## 3. Averaging the multipliers

Take the \(\beta\)'s in the indicated fixed congruence and a fixed open subbox of the desired box of scale \(H\), retaining only nonzero primitive ones. Normalize all sums by \(H^d\), without dividing by their actual number. The fraction of bad pairs relative to \(H^{2d}\) is \(O(H^{-1})\). Indeed for fixed nonzero \(\beta\), coincidence with any of the other kernels fixes the projective class of \(\beta'^3\) over \(k\). This is a nonzero homogeneous cubic condition on \(\beta'\), since cubing in the two components after extending scalars is dominant. The elementary polynomial zero bound in a box proves the assertion.

For bad pairs use the pointwise bound \(O((\log X)^{O_r(1)})\) in the sum in (1). Thus if \(F(v)\) is the average over the retained \(\beta\)'s of \(\prod_i\Lambda_i(L_i(\beta^3v))\), and \(F_Z(v)\) its small-model counterpart, then
\[
             \sum_{v\in\mathcal V}|F(v)-F_Z(v)|^2
                         \ll X^d(\log X)^{-R-3}                 \tag{2}
\]
by choosing \(B>R+5\) and then \(D\) sufficiently large. Again, (2) precedes restriction to prime \(v\).

Fix \(v\) as in the statement. For all \(p<Z\) outside \(S\), it is a unit above \(p\). For each prime of \(k\) above \(p\), the forbidden condition \(L_i(v\beta^3)=0\) modulo that prime is the zero set of a nonzero cubic on its two-dimensional residue algebra. After extending scalars, the form is the sum of two cubes with nonzero coefficients. Thus the excluded fraction in the \(\beta\)-box modulo \(p\) is at most \(3rn/p\), uniformly in \(v\). At \(S\) there is no exclusion. Include all \(p\le 6rn+3\) in \(S\). Applying the same fundamental lemma in the \(\beta\) variable with level \(H^{1/4}\), choosing \(D/B\) sufficiently large, shows that at least
\[
                 \gg H^d(\log Z)^{-O_{r,n}(1)}
\]
multipliers survive. The level error is \(O(H^{d-1/2})\) as above. Those surviving are automatically primitive at the sieved primes and at \(S\). At larger primes \(\mathfrak p\) of \(k\) the number of nonzero \(\beta\in\mathfrak p\mathcal O_K\) in the box is \(O(H^d/(N\mathfrak p)^2)\), since nonzero elements have absolute norm at least \((N\mathfrak p)^2\), and the same minimum size separates any two elements. Summing loses \(O(H^d/Z)\). The small model therefore satisfies
\[
                       F_Z(v)\gg(\log\log X)^{-O_{r,n}(1)} .
\]
By (2) all but the permitted exceptional set have \(F(v)>0\).

For each fixed \(\beta\) remove all \(v\) giving an undesired small prime or prime power of exponent at least two in any coordinate. The possible ideals have norm at most \(O(X^n(\log X)^{O(1)})\), so their number in either excluded category is \(O(X^{n/2}(\log X)^{O(1)})\). In the relevant box each such ideal gives at most a polylogarithmic number of generators by the unit theorem. Each residual fibre has \(O(X^{d-n})\) points by fixing \(d-n\) coordinates and using a nonzero minor. Even summed over \(\beta\), this removes \(O(X^{d-n/2}(\log X)^{O(1)})\) points. The large primes in \(k\) are automatically distinct. A common prime outside \(S\) forces \(\beta^3v\) to be divisible by its extension to \(K\), by the fixed pairwise determinants. The norm bounds exclude divisibility of \(\beta\) at any prime above it, and the one prime in \(v\) cannot contain the entire extension as a divisor. The prescribed prime in \(v\) lies over a prime too large to occur among the linear forms: if inert of relative degree two, its underlying norm in \(k\) has order \(X^n\), so here one should additionally require the prescribed prime to be split over \(k\). Alternatively discard all those inert \(v\) in advance, costing \(O(X^{n}(\log X)^{O(1)})\) by the same norm count and unit theorem. This completes the proof.

## 4. Flexibility and a limit

The proof works unchanged with \(\beta^m\) for a fixed positive integer \(m\), enlarging the small exceptional set. A fixed archimedean open condition on \(\beta^3 v\) can be arranged by restricting both boxes in advance. The density restriction on \(v\) is compatible with a prescribed prime in the exceptional quadratic extension. It does not authorize arbitrary Frobenius prescriptions on the output linear primes, nor remove fixed local cup-product constraints.
