# A required scalar test in the additive fourfold case

Research note. This gives one **necessary** local criterion for the wild extension search in fano-additive-vanishing. It does not assert that the remaining C tests have a solution.

## 1. A scalar formula

Use a finite extension D of K = Q₃(ζ). Set d, θ, L, τ as in fano-additive-vanishing §1. Use χ trivial, and all cocycle coordinates additive. Assume n=2 in that note. At the wild completions used below the characters d, θ are the restrictions of the cyclotomic and pure scalar pair at 3, with d odd and θ additive. Suppose τ₀=−d, Δ=τ+d. Suppose d and θ are local first Kummer on E₁, E₂ respectively for both τ₀ and τ. Assume also

- Δ is in the first conditions of E₁ and E₂ at τ.
- θ b is a first Kummer class on C at τ.

Thus Δ e is also in the first condition of C by taking the torsion lift of e. Hence Δ q is a test for the bottom z discrepancy. If x_A+r z is Kummer at τ, where r is in the E₁ first condition, this test must be zero since r pairs trivially with Δ. For our D of degree divisible by three over K the test at τ₀ with any RHS holds after a suitable z correction, or one can compare directly as Δ=0 there.

Write U_i(x) for the lower cochain of any two-layer Kummer lifting x on E_i at τ, and use a superscript 0 at τ₀. Put
\[
          u=U_1(d)-U^0_1(d),\qquad v=U_2(\theta)-U^0_2(\theta).
\]
Thus ∂u = −Δ ∪ d and ∂v = −Δ ∪ θ. At τ use the lifts provided by x_A via projections B† and E₂, respectively. At τ₀ use the torsion lift of d on E₁ and any lift of θ on E₂.

The required Δ-test has value, up to a common nonzero factor,
\[
 \operatorname{inv}_D\!\left(
  \theta\cup u+d\cup v+(\Delta\theta)\cup d+
       (\Delta d)\cup\theta+\Delta\cup(\theta d)\right).
\tag{1}
\]
Here products not denoted by cups are pointwise. A change in u by an E₁ first Kummer or v by an E₂ first Kummer need **not** be harmless. To compute the invariant with independent lifts one must verify the two contractions (see below).

For the derivation let \(X=d b^*+db+\theta e-\theta e_2\) and \(q=e+e_2\). At τ write the first and second action digits on \(E_2\times C\) as \(A=A^0+\Delta I\), \(H=H^0+\Delta A^0+\frac12\Delta^2 I\). Thus \(Aq=\Delta q+d e_2-\theta b\). Let N be the lower cochain lifting X. The lower z discrepancy is \(q\cdot N-\eta_z\), where \(\eta_z=-d\theta\) by the exponential coordinates up to a fixed linear combination of d, θ. Such a fixed combination pairs to zero with Δ. Pair the Kummer torsion cochain \((Aq,Hq)\) with \((X,N)\) under the Weil form through two layers. The degree-two integrand is
\[
               (Aq)\cup N+(A^2q-Hq)\cup X.
\]
This uses the alternating upper/lower form in a constant Gram frame through two layers. If a nonconstant frame is used the fixed upper/upper form changes the difference computation by a combination of Δ cups with d and θ, giving the same answer. For the reference at τ₀ replace the C part of X by the torsion lift of \(-b^*\), so that only its b entry changes. This replacement does not affect the comparison since \(A^0 q\) and \((A^0)^2q-H^0q\) both have b* entry zero, the latter by taking the true B pairing. The E₂ lift of −θ is arbitrary. Subtracting, using q·X=0, gives (1). In particular the term in Δ times \(A^0q\) has accounted for both \((\Delta\theta)\cup d\) and \((\Delta d)\cup\theta\). One can also check directly that the integrand in (1) is closed.

## 2. Computing the symbol without a global extension cochain

Work at the parameter a=9, so that, ignoring fixed signs, θ corresponds to \(s=(9+3\lambda)/(9-3\lambda)=-\zeta\), and d corresponds to \(D_0\sim s(1+s)=\lambda\). The two factors use their common elliptic orientation. At any other a with the same local d, θ up to rescaling the expression changes by an overall scalar, in the correctly matched lower coordinates. In \(D_\theta=D[t]\), \(t^3=s\), let \(p=t+t^2\). In \(D_d=D[w]\), \(w^3=\lambda\), let
\[
                         b_0=(s-\zeta w+w^2)/(\zeta^2s-\zeta).
\]
Their norms are λ and s, respectively. The second identity follows by multiplying the conjugates. For a conceptual construction use the endomorphisms t and \(W=p\sigma\) of \(D_\theta\), where \(\sigma(t)=\zeta t\). One has \(W^3=\lambda\) and in the cyclic basis \(1,W(1),W^2(1)\) of W the image of 1 under multiplication by t is \(b_0(W)(1)\). Multiplication by t thus identifies with \(b_0(W)\) times the automorphism \(W\mapsto\zeta^{-1}W\). Cubing gives the norm identity.

The formula (1), with the stated character normalizations, is the sum of two Hilbert symbols
\[
       \operatorname{inv}_{D_d}\!\big(\kappa b_0 \cup u|_{D_d}\big)
       +\operatorname{inv}_{D_\theta}\!\big(\kappa p \cup v|_{D_\theta}\big).
\tag{2}
\]
To see this choose cube roots of the conjugates of \(b_0\) and p with products giving \(t,w\) respectively. Use the resulting induced Kummer vectors \(B_j,P_j\) indexed by j modulo three, for the action \((gB)_j=B_{j-d(g)}\) and similarly with θ for P. Their sums are θ,d. Put \(W=\sum j B_j,\ V=\sum j P_j\); then
\(\partial W=-d\cup\theta,\ \partial V=-\theta\cup d\).
All these choices can be made over K, so that \(W+V-\theta d\) is a character restricted from K. The coinduced vector for the restriction of u to \(D_d\) may be taken as \(u-\Delta d+j\Delta\), by checking the cocycle equation and the zeroth coordinate on the kernel of d. Shapiro yields
\[
       \theta\cup(u-\Delta d)+(W-d\theta)\cup\Delta
\]
for the first summand and analogously for the other. The difference from (1) is a coboundary plus
\(-(W+V-\theta d)\cup\Delta\).
This vanishes in our applications since Δ annihilates all restricted K characters. Explicitly they are spanned by d, θ, the class of 4 and the unramified class. The first two vanish by hypothesis, the third by depth or by the E₁ condition, and the last since Δ is a unit.

For the lower digit of a point \(y(y+U)=x^3\), set \(A^3=y,\ B^3=y+U,\ AB=x\). A λ-division, up to a fixed change of sign, has second coordinate
\[
                         U\,\frac{\zeta^2 B-\zeta A}{B-A}.
\]
Indeed its first coordinate is \(-U/(B-A)\), and the formula for λ checks by substitution. Over the kernel of the upper character one reads the lower by applying the same first descent function y to this division. Thus the lower *differences* in (2) are obtained by taking ratios of these values, with common orientation. Changing the division changes the answer by a multiple of the respective first torsion character, so in a comparison the corresponding division choices must be respected. In the cases at hand the only scalar classes that can arise this way are τ,d,Δ, all annihilated by the relevant test θ or d. To compare with the t coordinate using the inverse-parameter trial elliptic one must negate the lower difference because the orientation of λ reverses.

The file fano-delta-test.py implements (2) for specific scalar lower lifts and the local fields below. It uses direct finite uniformizer arithmetic and **diagnostic** precision. It is not a substitute for checking that the chosen lift in the first summand is the one coming from C. For the cubic Hilbert symbol write \(\{x,y\}\) additively, normalize the unramified value on \(\pi,1+\pi^m\) by the Artin–Schreier residue of \(\pi^m/(\zeta-1)^3\) at \(m=3v(3)/2\), and expand principal units by \(1+\pi^j\), replacing the generator by \((1+\pi^{j/3})^3\) when \(3\mid j<m\). At each prime-to-three j the symbol of π with this generator vanishes by Steinberg. The two-principal-unit calculation uses
\[
        \{1+a,1+b\}=
        \{-a/(1+b),\,1+ab/(1+a+b)\},
\]
again by Steinberg, so one depth strictly increases each time.

## 3. Candidate table

Write \(D=\mathbf Q_3(\pi)\), \(\pi^e=-3(1+\pi^\ell)\), with \(\zeta\) as in the script. Integers in square brackets give the product of units \(1+\pi^i\) for the indicated i; a minus denotes an inverse. The three entries after Δ are the two terms of (2) and the first term if the inverse-parameter t trial is substituted in its place.

| e | ℓ | Δ | E₁ | E₂ | t trial |
|---|---|---|---|---|---|
| 6 | 1 | [7,8,−9] | 1 | 1 | 1 |
| 18 | 4 | [19,23] | 0 | 0 | 0 |
| 18 | 5 | [20] | 1 | 2 | 2 |

In the middle case all detected terms vanish. The remaining requirements include actually matching the C lower data and testing the other high unit directions in \(K_Q\). One cannot infer that x is Kummer merely from this table.

