# A degree-nine cycle on the Fano surface, uniformly in the twist

23 December 2026 · Bounded geometry companion

This supplements the existing [C18 geometry review](../C18/result.md), which already proves the degree-20 implication and the equivalence of index one with splitting the Albanese torsor. It does **not** reopen that review or the separate [§102 arithmetic packet](https://github.com/elliotglazer/cubic-rational-solubility/commit/7e2d23a03975002fbcbc492091e40f9c2e542724). The additional unconditional observation is the index-nine bound, even without splitting.

Let \(K\) have characteristic zero, \(X=(F=0)\) be a smooth cubic surface, and \(t\in K^\times\). As in the [pinned geometric reduction](https://github.com/elliotglazer/cubic-rational-solubility/blob/b574eda2bb3b0b066d2f11f50a72b2b1ad0dc73d/paper/mastergeo.tex#L1-L41), write \(Y_t=(F=t z^3)\subset\mathbb P^4_K\), \(S_t=F_1(Y_t)\), \(J_t=\mathrm{Alb}(S_t)\), and \(T_t=\mathrm{Alb}^1(S_t)\), with canonical map \(a:S_t\to T_t\). Define the index to be the gcd of degrees of closed points.

**Proposition.** For every nonzero \(t\), \(\mathrm{ind}(S_t)\mid9\). Moreover \(\mathrm{ind}(S_t)=1\) iff \(T_t(K)\ne\varnothing\). Therefore if \(T_t\) is nonsplit, the only possible indices of \(S_t\) are 3 and 9. This is an upper bound on possibilities, not an example of index 9.

**Proof of the new bound.** Since the branch cubic surface is smooth, its scheme of lines gives a finite étale \(K\)-subscheme of \(S_t\) of degree 27. Denote the resulting zero-cycle by \(Z_{27}\). Let \(h=c_1(\mathcal O_{\mathrm{Gr}(2,5)}(1))|_{S_t}\) be the Plücker class. The zero-cycle class \(Z_{45}=h^2\cap[S_t]\) is defined over \(K\) and has degree 45.

For completeness, let \(x,y\) be the formal Chern roots of the dual tautological bundle on \(\mathrm{Gr}(2,5)\). The smooth Fano surface is the regular zero locus of the cubic section of its third symmetric power, whose top Chern class is
\[
(3x)(2x+y)(x+2y)(3y)=9xy(2x+y)(x+2y).
\]
For a symmetric polynomial of degree six the Grassmannian integral is the coefficient of \(x^4y^3\) after multiplication by \(x-y\). Thus the integral of the top class times \((x+y)^2\) is
\[
9(2+10+2)-9(5+4)=126-81=45 .
\]
See also [Ciliberto–Zaidenberg, Example 4.1, p. 18](https://arxiv.org/pdf/1903.11294#page=18). The smooth Fano surface has the expected dimension two, so the regular-section formula applies for this smooth twist, not merely for generic parameters. All classes are over \(K\); the degree calculation may be checked after base change. Consequently \(2Z_{27}-Z_{45}\) has degree 9. This is an integral **signed** zero-cycle class, not an effective degree-nine cycle nor a closed point of degree nine.

**Index-one equivalence (already in C18).** If \(T_t(K)\ne\varnothing\), choose its origin to identify it with \(J_t\). The difference image gives the \(K\)-defined theta divisor \(\Theta\); the translated Fano surface has cohomology class \(\theta^3/3!\), where \(\theta=c_1(\mathcal O(\Theta))\). Pull back the **line bundle**, even when the image is contained in the divisor. Its square on the Fano surface is a \(K\)-defined zero-cycle class of degree \(5!/3!=20\), by the principal polarization computation. The classical geometry and descent are detailed in C18. Combining 9 and 20 gives degree one (e.g. \(9(2Z_{27}-Z_{45})-4Z_{20}\)). Conversely each closed point of \(S_t\) of degree \(d\) gives a point of \(T_t\) over its residue field, so restriction–corestriction in \(H^1(K,J_t)\) kills \([T_t]\) by \(d\). A degree-one zero-cycle therefore kills \([T_t]\). More generally the index of \(S_t\) annihilates the torsor class. None of this uses Selmer or Tate–Shafarevich finiteness hypotheses.

**Scope.** Index one gives a closed point of \(S_t\) of degree prime to three, hence a line defined over that field. It meets \(z=0\) in a point of \(X\), or is contained there and has a rational point over the same field. [Alexeev–Schreieder v3, Theorem 1.2](https://arxiv.org/html/2609.15930v3#S1.Thmtheorem2) then gives \(X(K)\ne\varnothing\). Their statement was checked, not independently proved here. This does not show \(S_t(K)\ne\varnothing\), does not show that \(X(K)\ne\varnothing\) splits \(T_t\) at a specified \(t\), and supplies no method to find a twist of index one or decide insolubility. The common-twist arithmetic and §102 review remain distinct open work.

For an arbitrary smooth cubic threefold in characteristic zero the bound and index-one equivalence hold by using any smooth \(K\)-hyperplane section in place of the branch surface (the field is infinite). No claim of new arithmetic or formal verification.
