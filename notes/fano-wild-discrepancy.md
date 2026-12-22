# The first common b projection obstruction at wild places

Research note in the notation of fano-additive-vanishing.md and fano-delta-test.md. The scalar computations in the latter do not by themselves show an actual simultaneous lift. This note checks an earlier obstruction which eliminates all three best wild choices of that note at a=9.

## 1. The test

Use a positive local field D and let S consist of the characters v with v first Kummer on E₁ and \(v t\) first Kummer on F. Here \(B=\lambda\beta\) is the elliptic axis and \(b^*=(t-\beta)/\lambda\) after the second neighbor. On S compare the two length-two Kummer lifts. More precisely the upper coefficient v is the same in both lifts. The difference of the lower coefficients along the two axes is a character since the first action digits agree. Pair this character with S by cubic Hilbert symbol. The result is a well-defined alternating bilinear form M on S. Indeed lower lift ambiguities are first Kummers and so annihilate S. A change of lift of an axis in its two-layer lattice adds only an upper scalar multiple, also annihilating S. Alternation follows by pairing two two-layer Kummers on each factor, subtracting and using the matching first Galois actions. The two polarizations on the residual axes may be normalized separately.

If a first Kummer on C has coefficient v of \(b^*\), then
\[
                       v\in\operatorname{rad} M.
\]
In fact its local cobounding point projected to \(E_1 F\) gives the two length-two lifts with upper \(v(t-\beta)\) and lower auxiliary term \(c(t-\beta)+w e\). The lower contribution from B vanishes because \(B=\lambda\beta\). Changing sign on E₁ therefore gives the claimed match. This argument can be made with any chosen true lifts of the coordinates, modulo terms adding a multiple of v.

Consequently \(\tau\in\operatorname{rad}M\) by the torsion lift of \(b^*\). For an actual lift of the mark into A, even with an added z-character, one needs \(d\in\operatorname{rad}M\). Thus \(\Delta=d+\tau\) must also be in that radical.

## 2. Explicit lower coordinate

Use \(a=9,\ r=4^3,\ s=(-2)^3\), and set \(u=z/r,\ \xi=-2,\ U=s/T\) modulo cubes. Then F has the form
\[
             w^3=g(u)=\frac{u}{(1-u)(1-\xi^3 u)},
             \qquad w=\sqrt[3]U/x .
\]
Write \(\gamma(w)=\zeta w\) and let \(P_0,P_\infty\) be the points above 0 and infinity. The upper t-reading is the evaluation of u up to orientation. Recover the scalar elliptic model at \(\xi=1\). In fact \(y=U u/(1-u)\) gives \(y(y+U)=(U^{2/3}w)^3\) there. For the first reading one must normalize by the value at \(P_0\), which in the base-field parameter \(1/x\) is U. The elliptic \(\beta\) uses \(U^{-1}\) in this chart with \(\xi=1\).

An explicit choice of lower function is obtained from \(f=A+B w+C w^2\) having norm u. Write
\[
 \begin{aligned}
 h&=1+\xi+\xi^2,&g_0&=1+\xi(1+\xi)u,&g_1&=1+\xi+\xi^2u,\\
 A&=u\zeta\frac{h-\xi\zeta g_0}{g_0-u\xi\zeta g_1},&
 B&=g_0-A\zeta^2 g_1,&
 C&=\zeta g_1-Ah+(1+\xi)B .
 \end{aligned}
\]
For verification, take a formal \(x_0^3=u\), \(\sigma(x_0)=\zeta x_0\), and
\(R=x_0/((1-x_0)(1-\xi x_0))\).
Expansion gives \(x_0=A+BR+C R\sigma(R)\).
Now \(W=R\sigma\) acts on the cubic algebra with \(W^3=g(u)\). In the cyclic basis \(1,W(1),W^2(1)\), multiplication by \(x_0\) acts as \(f(W)\) times the automorphism \(W\mapsto\zeta^{-1}W\). Taking the cube proves the norm identity.

Put \(q=g_0-u\xi\zeta g_1\). For \(\xi=1,-2\) the roots of q are simple and away from \(0,1,\xi^{-3},\infty\). At each root, in the eigenbasis of W, exactly one component of 1 has a simple zero, the others being units. In fact the determinant of the basis \(1,W(1),W^2(1)\) in the monomial basis is \(\zeta q/[(1-u)(1-\xi^3u)]^2\), while the Vandermonde determinant on the eigenvalues is a unit there. Since multiplication by \(x_0\) shifts the eigenvalues by \(\zeta\) and is invertible, f has a simple pole on the sheet missing that component, a simple zero on the sheet with eigenvalue multiplied by \(\zeta\), and order zero on the remaining sheet. There are no other poles or zeros away from the branch points, by the formula and the norm. At the branch points the norm gives precisely \(P_0-P_\infty\).

For G take the sum of the two zeros over the roots of q less \(2P_\infty\). Then
\[
 \operatorname{div}(f)=P_0-P_\infty+(1-\gamma^*)G,
 \qquad
 \operatorname{div}(q\,\gamma^* f/f)=3\gamma^*G .
\]
Thus \(\gamma^*G\) is a \(\lambda\)-division of the corresponding first descent divisor up to a fixed unit. The ordinary Weil pairing reads the second digit on a point using \(q\,\gamma^* f/f\) over the extension splitting the twist U. Normalize the reading by dividing by its value \(\zeta\) at \(P_0\). Changing the lifting divisor or the unit identifying \(1-\gamma\) with \(\lambda\) adds an upper reading, harmless when pairing with S.

The action of \(\gamma\) on this outer F chart corresponds to the usual scalar action for parameter \(U=1/T\) modulo cubes, **opposite** the orientation on \(\beta\) with parameter \(U^{-1}\). Equivalently the two scalar first action digits in the chart orientations are opposite, and the digits in the common C orientation agree. Thus compare by taking the product of the two normalized readings after matching their first u-readings. Over \(D(\sqrt[3]U)\) this gives the restriction of the lower difference. Descend it modulo U by linear algebra on unit classes. Since U is a multiple of \(\tau\), this ambiguity annihilates S.

## 3. The three computations

With \(w=\sqrt[3]U\pi^j\), solve
\[
               u=U\pi^{3j}(1-u)(1-\xi^3u)
\]
by contraction. The first t-reading is the class of \(u/(U\pi^{3j})\). The remaining reading on F is zero since \((1-u)/(1-\xi^3u)\) differs from one by an element of valuation at least \(3j+2e\), using \(v_D(3)=e\). In these trials \(3j>e/2\), so the t-reading for F agrees with that on the scalar chart and so does its lower function modulo cubes on the splitting field. For the lower function, the coefficients A, B, C change by terms of valuations at least \(3j+e,e,e\) on replacing \(\xi=-2\) by 1. The normalized ratio extracts a further factor \(\zeta-1\) from any nonconstant change after dividing by w. Thus the change has valuation strictly above \(3e/2\). The q factor changes by valuation at least \(3j+e\) as well. In the diagnostic script the q factors themselves are dropped because \(v_D(q(u)-1)\ge\min(3j+e/2,6j)\), which suffices to annihilate all the listed high classes by the Hilbert symbol depth rule.

Use \(\pi^e=-3(1+\pi^\ell)\) and the bracket notation of fano-delta-test. The first two charts with \(\xi=1\) use \(U=\lambda/\pi^{e/2}\Delta\) (the denominator is \(\pi^{e/2}\Delta\)) and \(U^{-1}\). The high classes below belong to the span of the normalized readings on both charts. Descending and pairing gives the following matrices up to a simultaneous overall sign. Only the nonzero above-diagonal entries are displayed.

| e | ℓ | Δ | j | high basis | M |
|---|---|---|---|---|---|
| 6 | 1 | [7,8,−9] | 2–3 | [7,8],[9] | 12 = 1 |
| 18 | 4 | [19,23] | 5–9 | [19,23],[22],[26],[27] | 14 = 1, 23 = 1 |
| 18 | 5 | [20] | 4–9 | [17,22],[20],[23],[25],[26],[27] | 16 = 2, 23 = 2, 25 = 2, 34 = 2 |

All three forms are nonsingular on the indicated high span. In each case Δ lies in that span and is nonzero. This rules out the required upper \(b^*\) reading before looking at any z correction. Files fano-wild-discrepancy.py and fano-delta-test.py reproduce the finite diagnostic, using the same precision caveat as fano-delta-test.md. A second direct calculation by the index worker agrees on the obstructing pair in each degree-18 case.

