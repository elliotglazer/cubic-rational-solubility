# A relative prime-weight lemma for the cube multiplier

Argument for independent audit, 22 December 2026. This note concerns prime values only. It does not address the global gluing or Selmer issues of reverse-conic.md.

## 1. Statement

Fix a quadratic extension \(K/k\), nontrivial automorphism \(\rho\), and a finite-order Hecke character \(\psi\) of \(K\) such that \(\psi/\psi^\rho\) has order greater than two. In particular one can take a nontrivial cubic character with \(\psi^\rho=\psi^{-1}\). Let \(n=[k:\mathbf Q]\). Take any fixed fractional ideal \(\mathfrak a\) of \(k\) with a fixed integral basis. Define
\[
 f(x)=
 \begin{cases}
 \displaystyle (\log N\mathfrak p)\sum_{N_{K/k}\mathfrak P=\mathfrak p}\psi(\mathfrak P)
 &\text{if }(x)\mathfrak a^{-1}=\mathfrak p\text{ is prime},\\
 0 &\text{otherwise.}
 \end{cases}
\]
The sum is over prime ideals of \(K\). Discard primes over the discriminant and the conductor. The claim is that for each fixed \(s\ge1\) there is \(c>0\) with
\[
             \|f\|_{U^{s+1}([-X,X]^n)}\le \exp(-(\log X)^c)
\]
for \(X\) large. The same holds with a convex-domain restriction and a fixed congruence.

We use the quantitative results in W. Kai, [*Linear patterns of prime elements in number fields*](https://arxiv.org/pdf/2306.16983), especially §§8–11 and Appendix A. The proof below explains what changes from his proof of Proposition 9.4. The two essential points are to obtain the horizontal obstruction in the larger number field while lowering the step in the smaller one, and to cancel *both* terms in Mitsui’s theorem, including any real exceptional character, by changing the ideal representatives in the larger field.

## 2. Unfolding from \(k\) to \(K\)

Choose representatives \(\mathfrak b\) of fractional ideal classes in \(K\), coprime to the conductor. Write \(\mathfrak P=(z)\mathfrak b^{-1}\) with \(z\in\mathfrak b\). Only classes with
\(\mathfrak a(N_{K/k}\mathfrak b)^{-1}=(\alpha_0)\)
contribute. For each such class use
\[
               x=\alpha N_{K/k}(z),\qquad
 \alpha=\alpha_0 u,\quad
 u\in\mathcal O_k^\times/N_{K/k}\mathcal O_K^\times
\]
with a fixed finite system of representatives. This quotient is finite since all squares are norms. For each pair \(x,\mathfrak P\) precisely one \(u\) occurs, and the choices of \(z\) then form one orbit of the norm-one units.

Use an archimedean fundamental domain for these units on nonzero elements. At a split archimedean place \(v\) of \(k\), write
\(t_v=\log(|z_{v,1}|/|z_{v,2}|)\)
with ordinary absolute values. Their translations form a lattice of full rank in the space of the \(t_v\), by Dirichlet's theorem and finiteness of the quotient of units above. Choose among all translates one minimizing \(\|t\|_\infty\), breaking ties in lexicographic order on \(t\). The minimum is bounded by a fixed constant. Thus in the bounded range only finitely many comparisons are needed. Each comparison between a signed \(t_v\) and another signed coordinate plus a constant is semialgebraic, by exponentiating and clearing denominators. We can count all torsion associates and divide by the number of norm-one roots of unity.

Now \(x\) in the original box implies \(z\) in a fixed larger box of size \(O(\sqrt X)\). This follows from the ratio bound at the split archimedean places, and from \(|N(z)_v|=|z_{v,1}|^2\) at the others. Put \(Y=\sqrt X\). On \(\mathfrak b\) the map \(P(z)=\alpha N_{K/k}z\) to \(\mathfrak a\) is a homogeneous quadratic polynomial map in the chosen integer bases. All its coefficients are fixed. At fixed \(\alpha,\mathfrak b\) the weight \(\psi((z)\mathfrak b^{-1})\) is determined by a fixed congruence, with the real signs if needed. Any coset restriction on \(x\) modulo the integer \(q\) costs at most \(O(q^{2n})\) cosets on \(z\). An ideal modulus can first be refined to its absolute norm.

Consequently the sum against a test function on \(x\) is a finite combination of sums of \(\Lambda_K^{\mathfrak b}(z)\) against that test function at \(P(z)\), with the indicated character and restrictions. The difference from prime powers or primes of residue degree at least two over \(k\) is
\(O(X^{n/2}(\log X)^{O(1)})\)
times the supremum bound of the test. Indeed there are this many such ideals of norm \(O(X^n)\), and the number of generators in any of the fixed lattices and boxes is logarithmic to a bounded power by the unit theorem. A finite set of excluded primes costs no more.

For any integer \(2\le R\le Y^{1/2}\), the prime sums for box conditions on \(x\) can be computed using \(O(R^{2n})\) boxes in \(z\) of mesh \(Y/R\), with boundary error
\(O(X^n(\log X)/R)\)
times the supremum bound. In fact the scaled region in \(z/Y\) has boundary contained in a bounded number of algebraic hypersurfaces of bounded degree. 
The bound of [Wongkew on tubular neighborhoods](https://msp.org/pjm/1993/159-1/pjm-v159-n1-p10-s.pdf) shows the volume of boundary boxes is \(O(1/R)\) in scaled coordinates, and each contains \(O((Y/R)^{2n})\) lattice points. This argument only needs boxes on \(x\). A convex set in the original box may first be approximated by \(O(R^n)\) boxes with the analogous boundary error since bounded convex sets have uniformly bounded surface area.

## 3. Cancellation at step zero

We claim that for some \(c_0>0\) and all \(q\le \exp((\log X)^{c_0})\), the sum of \(f\) over any box and any prescribed congruence modulo \(q\mathfrak a\) is
\[
                           O\big(X^n\exp(-(\log X)^{c_0})\big).
\]
Here and below increasing the exponent required of a final saving is accomplished by first proving a result with sufficiently small positive input exponent and then shrinking it.

Choose a fixed fractional ideal \(\mathfrak h\) of \(K\), supported away from the conductor and its conjugate, such that
\[
 \mathfrak H=(\mathfrak h/\rho\mathfrak h)^2,\qquad \psi(\mathfrak H)\ne1 .
\]
Such an ideal exists by nontriviality of \((\psi/\psi^\rho)^2\) on the common ray modulus. Choose a finite idèle \(r\) generating \(\mathfrak H\) locally, in the form \((s/\rho s)^2\), with \(s=1\) on both conductors. Thus \(r\) is a square, has norm one locally and is 1 on the conductor. Repeat the unfolding using \(\mathfrak b'=\mathfrak b\mathfrak H\) for each representative. This is again a complete system. The norms of the corresponding fractional ideals are the same even as ideals of \(k\), so \(\alpha\), archimedean regions and test restrictions are identical.

Take a modulus \(\mathfrak q\) divisible by \(q\mathcal O_K\) and the conductor, of norm \(O(q^{2n})\). Pair each generating residue on \(\mathfrak b/\mathfrak q\mathfrak b\) with its multiple by \(r\) on \(\mathfrak b'/\mathfrak q\mathfrak b'\). This preserves all \(x\)-congruences because the local norm of \(r\) is one. Nongenerating residues capture only primes dividing the modulus, a negligible contribution.

Apply [Kai, *Notes on Mitsui’s Prime Number Theorem with Siegel zeros*, Theorem 3.1.1, pp. 10–11](https://arxiv.org/pdf/2209.11816#page=10) to each box and generating class. Use the identical archimedean boxes for the paired representatives. The leading measures agree since \(N\mathfrak b=N\mathfrak b'\). The possible exceptional corrections agree too. In the idèle description of the class of an archimedean point with a prescribed generating residue, the replacement multiplies the finite components by \(r\) or \(r^{-1}\) according to convention. This follows directly by taking local generators of the lattices lifting the residues, and their multiples by \(r\) in the second lattice. Thus the quotient of the two classes is a square. The exceptional character is real, so its value does not change. The remaining weight \(\psi((z)\mathfrak b^{-1})\), however, is multiplied by \(\psi(\mathfrak H)^{-1}\) since \(r\) is 1 on its conductor and the archimedean signs agree.

Take \(R=\lceil\exp((\log X)^{1/8})\rceil\) and \(c_0<1/10\). The number of boxes and classes costs \(\exp(O((\log X)^{1/8}))\), absorbed by the exponential square-root error of Mitsui’s theorem. For open boxes one can change faces at an \(O(Y^{2n-1})\) cost per box in number of lattice points. Since we have merely permuted ideal representatives, this proves the claimed cancellation by comparison with \(\psi(\mathfrak H)^{-1}\) times the very same sum. In particular the argument works even when the relative character is unramified at all finite places.

## 4. The input from Type I and II sums

Here is the precise part of Kai's argument we need. In a fixed number field \(D\) of degree \(m\), take a fixed fractional ideal \(\mathfrak b\). Let \(G/\Gamma\) have step \(s\ge1\) and bounded filtration degree, and take \(F\) of nonzero vertical frequency \(\xi\) on \(G_{(s)}\), with a polynomial sequence \(g\) on the lattice of \(\mathfrak b\). Write
\[
                     H_\delta(N)=\exp((\log N)^\delta).
\]
Suppose the dimension is at most \((\log N)^\delta\), the complexity, frequency size and Lipschitz norm are at most \(H_\delta(N)\), and
\[
 \left|\sum_{z\in[-N,N]^m}\Lambda_D^{\mathfrak b}(z)F(g(z)\Gamma)\right|
                                \ge N^m/H_\delta(N).
\]
For sufficiently small \(\delta>0\), with \(N\) sufficiently large in terms of the fixed data and \(\delta\), there are horizontal characters \(\eta_i:G\to\mathbf R\) of sizes at most \(H_{C\delta}(N)\), in number \(O(\dim G)\), satisfying
\[
        (\bigcap_i\ker\eta_i)_{(s)}\subseteq\ker\xi,\qquad
        \|\eta_i\circ g\|_{C^\infty([-N,N]^m)}\le H_{C\delta}(N).             \tag{1}
\]
Here a horizontal character has integer values on the period lattice. The constant \(C\) may depend on the fixed degree, step and field, and need not be the same at each occurrence.

This is the intermediate implication in [Kai §§9.5–11.4, pp. 41–54](https://arxiv.org/pdf/2306.16983#page=41). In applying it one should not replace the prime weight in the display by a difference of prime weights. More precisely his Proposition 8.5 decomposes \(\Lambda_D\) alone into ordinary Type I and II terms and negligible terms. Use it with cutoff \(O_D(N^m)\) large enough to contain the norms in the box. Its total coefficient mass is logarithmic and the negligible terms are discarded as in §9.5. Therefore (9.7) holds with an **untwisted** term, which is the only input used in §§10–11 before refactorization. The Type I argument yields Situation 10.1 and the global smoothness bound at the end of §10.3, just before the factorization in §10.4. For Type II, (11.9) and the check of the commutator inclusion in §11.4 give exactly (1) with the two families of horizontal characters. These uses have identical step and degree hypotheses because the filtration degree is allowed to exceed the step. In particular one needs the statement on the *whole* \(s\)-fold commutator and quantitative bounds with exponent \(C\delta\), both supplied in this argument.

## 5. Descent through the norm

We claim the estimate
\[
 \left|\sum_{x\in[-X,X]^n\cap\Omega\cap(x_0+q\mathfrak a)}
              f(x)F(g(x)\Gamma)\right|
                          \le X^n/H_\delta(X)                           \tag{2}
\]
for all sufficiently small fixed \(\delta>0\), with nilsequence data as in §4 **without** assuming vertical frequency, any box \(\Omega\), and integer \(q\le H_\delta(X)\). It is enough to allow fixed upper bounds on step and filtration degree. The proof is by induction on the step; the above step-zero bound suffices after shrinking \(\delta\).

Suppose (2) fails. Decompose in vertical frequencies as in Kai §9.4 using his Proposition A.8, approximating to error \(H_{2\delta}(X)^{-1}\). There are at most \(H_{C\delta}(X)\) terms, of size and Lipschitz norm at most \(H_{C\delta}(X)\). Since \(|f|\ll\log X\), a single term has correlation at least \(X^n/H_{C\delta}(X)\). The zero vertical frequency factors through the quotient by \(G_{(s)}\) and is impossible by induction. Keep the chosen nonzero frequency \(\xi\) and denote the new function by \(F_\xi\).

Unfold by §2 with \(R=H_{C'\delta}(X)\) rounded up and \(C'>C\) sufficiently large. The total error is negligible before the pigeonhole over subboxes. The number of boxes and congruences and the costs of the fixed character weights are at most \(H_{C''\delta}(X)\). Remove the box and congruence cutoffs in \(z\) by Fourier expansion on the ambient integer box (viewed as a product of cyclic groups), and on the congruence groups, respectively. The Fourier coefficient \(\ell^1\)-norm of each interval is \(O(\log Y)\) by the geometric series bound. 
We thus obtain a correlation of size at least \(Y^{2n}/H_{C\delta}(Y)\) between \(\Lambda_K^{\mathfrak b}(z)\) and
\[
                    F_\xi(g(P(z))\Gamma)e(\theta\cdot z)
\]
over a centered ambient box of sidelength comparable with \(Y\). The additive linear form \(\theta\) absorbs both types of cutoffs. This is a nilsequence on the product with a circle. Use the filtration with indices repeated twice, so that \(g\circ P\) has degree at most twice the original bound. This follows by substitution in the ordinary polynomial coordinates of a filtered polynomial map, or the composition law for filtered maps. The step remains \(s\). Its nonzero vertical frequency restricts to \(\xi\) on the original \(s\)-fold commutator, including for \(s=1\).

Apply (1) with \(D=K\) and restrict the resulting horizontal characters to the original \(G\). Write them as \(\eta_i\) after restriction. The commutator inclusion survives: the common kernel inside \(G\times\{0\}\) is contained in the common kernel in the product. The analytic bounds read
\[
             \|\eta_i(g(P(z)))+b_i\theta\cdot z\|_{C^\infty}
                         \le H_{C\delta}(Y)
\]
for integers \(b_i\). Write each \(\eta_i\circ g\) in ordinary polynomial coordinates. Its homogeneous degree \(j\ge1\) component contributes to precisely degree \(2j\) on substitution, so the extra linear phase never intervenes. Converting binomial coefficient bounds to monomial bounds costs a bounded integer multiplier (clearing factorials), with the same power of \(Y^{-1}\) per degree by triangularity.

For each \(j\), the map from degree \(j\) forms in \(x\) to degree \(2j\) forms in \(z\) given by \(P\) is a fixed injective rational linear map. Indeed restriction to \(z\) in the subspace \(k\) gives \(z\mapsto\alpha z^2\); this is dominant since its derivative at 1 is an invertible \(k\)-multiplication on the underlying rational vector space. A rational left inverse exists with bounded denominator. Multiplying the characters by one fixed nonzero integer to clear the denominators, we obtain bounds \(H_{C\delta}(X)X^{-j}\) modulo 1 for each order \(j\) coefficient. Here \(Y^{-2j}=X^{-j}\). Returning to binomial coordinates gives
\[
                  \|\eta_i\circ g\|_{C^\infty([-X,X]^n)}\le H_{C\delta}(X)
\]
with the **original** degree and parameter dimension.

We can now apply the factorization argument of Kai §10.4 **over \(k\)**. In detail, use his Proposition A.5 with the restricted horizontal characters. This factors \(g\) as smooth, subgroup and rational terms. The subgroup lies in the common kernel, whose \(s\)-fold commutator is killed by \(\xi\). Partition the original box into sufficiently small boxes to freeze the smooth factor, and partition into residue classes to freeze the rational factor. As in §10.4 the bounds for the new periods, Lipschitz constants, nilmanifold complexity and number of pieces are \(H_{C\delta}(X)\), with dimension at most \((\log X)^{C\delta}\). One can take the uniform approximation error smaller than the given correlation divided by \(O(X^n\log X)\), using \(|f|\ll\log X\); the fixed congruence refinements multiply the original modulus by at most another such period.
On each piece conjugate the subgroup by the fixed rational term and quotient by its intersection with the kernel of \(\xi\) in the central \(G_{(s)}\). The test descends, the step drops by at least 1, and the original degree bound is retained. This uses exactly the subgroup and lattice bounds in §10.4; that part of the proof depends on the summed weight only through its size and the starting correlation. Pigeonholing a piece contradicts (2) at the previous step with exponent \(C'\delta\). Taking \(\delta\) sufficiently small in terms of the fixed step closes the induction.

Finally apply [Kai, Theorem A.1](https://arxiv.org/pdf/2306.16983#page=59) to \(f/(C\log X)\), which is 1-bounded for suitable fixed \(C\). If the asserted Gowers bound fails with sufficiently small exponent \(c>0\), this gives a correlation contradicting (2), exactly as in his §9.1. All losses \((\log(1/\epsilon))^{O(1)}\) in dimension and \(\exp((\log(1/\epsilon))^{O(1)})\) in inverse correlation and complexity are absorbed by taking \(c\) sufficiently small. This proves the claim.

## 6. Application to the four marks

Let \(\Psi\) be a fixed finite group of cubic Hecke characters of \(K\), each inverted by \(\rho\), and let \(m=|\Psi|\). At places \(\mathfrak p\) of \(k\) split in \(K\), prescribe triviality of all the characters at a prime above \(\mathfrak p\). Either choice of prime gives the same test. On a fixed affine ray and archimedean component where the ideal \((x)\mathfrak a^{-1}\) is constrained to split when prime, the prime weight with this test, multiplied by \(m\), is
\[
 \Lambda^{\mathfrak a}_k(x)
                 +\tfrac12\sum_{\substack{\psi\in\Psi\\\psi\ne1}} f_\psi(x)
\]
up to higher powers and bad primes. 
Indeed this identity follows by averaging the group character sum over the two conjugate primes. Even outside the prescribed rays the expression on the right is bounded by \(O(\log X)\). The set of higher powers and bad primes is negligible in each fixed bounded-order Gowers norm after normalization because it contains only \(O(X^{n/2}(\log X)^{O(1)})\) elements in the box, and the weights are logarithmic.

Thus in applying the comparison of products in cube-multiplier.md §2 use the expression on the right on the entire ambient lattice. The variables in the product already satisfy the selected rays. The generalized von Neumann bound in Kai’s Theorem 12.1 proof makes every product term with a nontrivial \(f_\psi\) negligible to arbitrary logarithmic savings, even with the fixed-power polylogarithmic coefficients of that argument. Alternatively use the direct telescoping comparison against the full Cramér weights there with these new individual differences. The collision estimates use only polylogarithmic upper bounds and the sieve lower bound is unchanged. Consequently the extra splitting requirements can be imposed on any of the linear output prime ideals where the rays already enforce splitting in \(K\). For inert primes one can leave the ordinary weight unchanged.

In particular take \(K=k(\zeta_3)\) and for a finite list \(u_i\in k^\times\) the cubic characters attached to the extensions \(K(\sqrt[3]{u_i})/K\). These are inverted by \(\rho\) because the \(u_i\) lie in \(k\) and the cube roots of unity are conjugated. This supplies the additional nonabelian Frobenius restrictions mentioned in reverse-conic.md §3, subject to obtaining the required initial abelian ray conditions. The proof permits a fixed list chosen after earlier constructions, with arbitrary dependence of the thresholds on those data. It does not supply prescribed mutual cubic residue symbols between several simultaneously varying output primes.
