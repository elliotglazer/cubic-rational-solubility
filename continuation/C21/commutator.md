# C21. A single detector outside the old abelian readings

This strengthens [exceptional.md](exceptional.md) and [primary.md](primary.md). It needs only Chebotarev on fixed finite extensions. It also avoids one of the two new G-primes used in the latter note.

**Improved scope.** In exceptional.md the extra prime hypothesis for $g=\chi\delta$ may be replaced by the assumption that the cubic fields of J and H are nonisomorphic. In primary.md the first prime hypothesis may be replaced by nonisomorphism of J and G, and the second by nonisomorphism of J and H. Retain all other assumptions. Consequently for H,G,J irreducible the combined implication under (E), NP, and ordinary Schinzel for the degree-three and degree-nine pairs leaves at most the cases
$$
 \begin{array}{c|ccc}
 &\text{coincident cubic fields}&\delta&\text{forced sign}\\ \hline
  \text{dual}& J\simeq H & 1 & g=\chi\\
  \text{primary}& J\simeq G & \chi & h=\chi.
 \end{array}
$$
Indeed $j=\chi hg$. If $J\simeq H$ then $g=\chi$, so the dual obstruction needs $\delta=1$. If $J\simeq G$ then $h=\chi$, so the primary obstruction needs $\delta=\chi$. The local exclusions in exceptional.md remain available even in those cases. In the surviving $m=2,\ N>4$ setting C01 also points out the separate geometric axes route for $\delta=\chi$ under its own project hypotheses. This note proves no unconditional analytic replacement for the two-polynomial assumption.

## The character at a root

Let F denote the compositum of the quadratic sign fields including $\mathbf Q(\zeta_3)$. Write R for H on the dual side, G on the primary side. Thus R is the polynomial at whose roots the new ramified class is allowed, and the given class b being tested comes from the roots of the *other* cubic. Let $F_R/F$ be the cyclic cubic splitting R, and take a root t of R. In the notation of exceptional.md, over $F_R$ use
$$
 U_i^3=d_i(t-r_i),\qquad \prod_i U_i=1,\qquad
 \sigma U_i=\zeta^{e_{\sigma,i}} U_{i+b_\sigma},\qquad
 p_t(\sigma)=\sum i e_{\sigma,i}.
$$
The $r_i$ here are the roots of the other cubic. On the primary side use the reversed polynomial pair and the normalization in primary.md. We have a character $p_t:G_{F_R}\to\mathbf F_3$, since the unweighted sum of exponents is zero. It is independent of the radical choices of product one. The formulas are statements about units in number fields, with no use of an elliptic fibre at a singular parameter.

For $\gamma\in G_F$,
$$
                  p_t(\gamma^{-1}\sigma\gamma)=p_{\gamma t}(\sigma).
$$
In fact $\gamma$ only translates the indices of the $d_i,r_i$ and fixes $\zeta$, and translation does not affect a weighted sum with unweighted sum zero. By equation (5) and the computation of $f^3/L^3$ in exceptional.md, for two distinct t's the difference of these characters is $\pm b_J|_{F_R}$. That computation works verbatim over $F_R$, including the correction for the other cubic's rotation. To see the identification with $b_J$, the three roots are $\zeta^i U+\zeta^{-i}k/U$ with $U^3=\mathcal J$, so the radical character is their rotation character.

If J and R are nonisomorphic cubic fields, $F_J\ne F_R$. Indeed a common nonzero line over F would have the same sign under the quadratic group, and injectivity by restriction through degree a power of two would give the same affine cubic class over $\mathbf Q$, up to relabelling. Thus $b_J|_{F_R}\ne0$. Choose $\sigma\in G_{F_R}$ with this nonzero reading and $\gamma\in G_F$ moving t. The commutator
$$
                     \omega=\gamma^{-1}\sigma\gamma\sigma^{-1}
$$
has $p_t(\omega)\ne0$ and is killed by **every** character on $G_F$. In particular it splits both cubic root triples and D and is zero on all relaxed classes of either scalar sign module. The character $p_t$ here is only defined on the subgroup $G_{F_R}$, so there is no contradiction.

## One private prime

At the moment a detector is required let $S_0$ contain all fixed places, prescribed cuts, and supports of the norm elements for the two lifts. Use the Selmer structure on the detector's module that is zero at $S_0$ and unramified elsewhere. Its relaxed dual consists of the dual-module classes unramified outside $S_0$. All restrict to characters on $G_F$. Use Chebotarev at a large rational prime $\ell$ for the image of $\omega$ in the finite Galois closure of the named fields, the $p_t$-extensions and all these relaxed classes. Choose the embedding giving this Frobenius, so the local t is specified. All relaxed dual classes are zero there. By Poitou–Tate a nonzero ramification value at this one prime can therefore be realized by a detector with zero localization at $S_0$, unramified elsewhere. The opposite current Selmer group is contained in the relaxed dual group. The new test with R of valuation one thus adds precisely this detector line, leaving the opposite group unchanged.

At $\ell$ use the t-root branch. The local contribution is the nonzero unramified $p_t$-class paired with the ramified detector. The calculated value at t applies to every nearby specialization by the unit and product-one calculation of exceptional.md. At conjugate places over $\ell$ the contributions agree. More explicitly, although $p_t$ can depend on d, that norm element is defined over the original working field $K=\mathbf Q(\zeta_3,\sqrt\delta)$ together with the other cubic, not necessarily over $\mathbf Q$. Under a change of embedding of K transport the triples and the scalar signs as in exceptional.md. An additional change $d_i\mapsto d_i'$ of equal norm replaces the radicands by $d_i'/d_i$ with product one, indexed by the same translated other roots. Its contribution to $p_t$ defines a character on the whole of $G_F$, using cube roots of these ratios with product one. It therefore vanishes on $\omega$. To guarantee this at the chosen prime include in the finite extension for Chebotarev the finitely many such ratio radicals and conjugates. The remaining sign factors cancel, since the sign of the other triple times the cyclotomic sign equals the kernel sign in the lift. Thus the sum over the places of K is nonzero.

All old contributions vanish because the detector is zero there. Later good primes have zero contribution by the unramified calculation as in exceptional.md. At the other polynomial's bad primes the detector is forced to vanish by the strict local condition. The terminal torsion argument from result.md still ensures this. If both detectors are used, choose the dual one first, then include its site in $S_0$ for the primary one. The dual detector is zero at the new G-prime since it has a character over F.

Accordingly replace the two G-primes of primary.md by this single G-prime, omit the cut removing the surplus fourth primary generator, and retain only this one $\ell$ in the cube and normic prescriptions of normic.md. Every other step there works with one such prime. The new line has a nonzero pairing without comparing two final specializations.

## Limitation

When $J\simeq R$, $p_t$ is invariant under the conjugations above and this commutator vanishes. This is a concrete reason the method stops in the two displayed cases. It is not a proof that the corresponding surfaces have an extra obstruction.
