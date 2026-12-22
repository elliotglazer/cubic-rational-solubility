# C20. Explicit central character and its value at three

Use the graph and ordered labels of [multisection.md](multisection.md). The calculation is algebraic over any characteristic-zero field K with ζ and the indicated radicals. The three-adic application is to the examples in [descent.md](descent.md).

## 1. A secondary evaluation formula

Suppose all nonzero differences of the finite labels x,y,0,1 are cubes in K. In particular d is a cube, the movement characters p,q vanish over K and the local Picard equation can be taken with coefficient one. Write

    A=x/y=α³,       B=(x−1)/(y−1)=β³.

Then the central line character of the graph over K, up to common nonzero scaling in F₃, is the Kummer character

    [ (ζ²β−α)/(ζ²α−β) · (ζ²−α)/(ζ²−β) · ((ζ−α)/(ζ−β))² ].        (1)

Here all twists are with respect to the ordered graph, or its base change, and its geometric H₃ marking is retained. Over K the remaining line action is central or trivial.

**Reduction to one evaluation.** The three-torsion of P is rational by the zero first digit on its entire first kernel, using the branch formula of multisection.md §2, and so is that of E₁. On the respective Tate lattices write the actions modulo λ³ as 1+λ²C_g and 1+λ²c_g, with c_g scalar. The compressed plane block of C_g−c_g is alternating. Indeed the two polarization similitude multipliers agree, and λ² is real, so subtraction cancels the scalar derivative in the adjoint-sum identity. In orthogonal plane coordinates the adjoint is ordinary transpose modulo λ. The graph then sends the top v to a change in the bottom equal to −B₀(C_g−c_g)_{plane} v, where B₀ is the residual gluing matrix of multisection.md. The middle is unchanged, since a λ² change on a divided top contributes λ there. It suffices to calculate the f₂,f₁ entry of C_g, where f₁ and f₂ are the two branch differences [P_x−P_y] and [P₀−P₁]. This entry is obtained by evaluating t/(t−1) on a λ-division of f₁. Indeed the Kummer cocycle of such a division is the second digit applied to f₁. Any change of division by first-kernel torsion contributes zero by the first digit. Replacing λ by a unit associate changes only a common factor.

**An explicit division.** Put v=(t−x)/(t−y). Scaling the ordinate by v−1 and by a constant, we obtain

    C:   w³=v(v−A)(v−B)/(v−1).

The coefficient removed is a cube by hypothesis. The zero and pole of v are triple at P_x and P_y. On the connected étale cover π:D→C adjoining r³=v, let τ act by r ↦ ζr and let σ act by w ↦ ζw. These commuting automorphisms act by substitution on functions and pullback on divisors. Define

    h(r)=r(r−α)(r−β)/(r−1),         h_i=h(ζ^i r),
    f=1+w/h₀+w²/(h₀h₁).

As h₀h₁h₂=w³, one has τf=(h₀/w)f. It follows that r·σ(f)/f is invariant under τ, hence a function on C.

At each of α,β,1 and their ζ-translates there is one point of D with the specified r-value. All are σ-fixed. The orders of f at these points are as follows.

| r | z | ζz | ζ²z |
| --- | ---: | ---: | ---: |
| z=α or β | −2 | 0 | −1 |
| z=1 | 0 | −2 | −1 |

For example at α, w has order one, h₀ order three and h₁ order zero, so the unique term of smallest order has order −2. The other entries follow from the same three terms. Let D₀ be this part of div(f). Since div(h₀/w) has support only on these nine points, div(f)−D₀ is τ-invariant and is π*D₁ for a K-rational divisor D₁ of degree three. Taking divisors of r·σ(f)/f gives

    P_x−P_y+(σ−1)D₁   principal on C.

Consequently Q=[D₁−3P∞] is a (1−σ)-division of f₁, with 1−σ a unit associate of λ also if pullback instead of pushforward is used.

**Evaluation.** Let H=(r−α)/(r−β), with norm (v−A)/(v−B). Since t/(t−1) is y/(y−1) times that norm, its evaluation on Q equals H(div(f)−D₀) modulo cubes. The constant contributes a cube on the degree-three divisor, and t/(t−1) is one at P∞. By Weil reciprocity with leading terms, H(div(f)) is a cube because div(H) is three times the difference of the points above α and β. This leaves H(−D₀). The product of the leading coefficients of H at α and β, using w as local parameter, is

    (β/α)^5 (A−1)/(B−1).

Indeed at α the coefficient of r−α relative to w³ is (A−1)/(3α² A(A−B)), and likewise at β. The ratio (A−1)/(B−1)=(y−1)/y is a cube. The first row of the table now contributes the square of the displayed product times

    H(ζ²α)H(ζ²β)=(α/β)·(ζ²β−α)/(ζ²α−β).

The remaining factor (β/α)^9 is a cube. The second row contributes H(ζ²)H(ζ)². Together these give (1), independent as a class of the choices of radicals by the division argument.

## 2. The quartic family at three

Retain r=√5, b,c,s,Y from descent.md (here r is no longer the auxiliary variable of §1). The completion F at three of the ordering field is unramified of degree four over Q₃(ζ). Write λ=ζ−ζ², with λ²=−3, and normalize its valuation to one. The residue of r lies in F₉ and satisfies r²=−1. The element s is a unit of norm −1 over Q₃, and c/λ² reduces to −1/r. Put a=s³. Then

    Y²=(1−a)²+4a/c³,        (Yλ³)² ≡ −a r³   mod λ.

The residue on the right has norm −1 from F₉ to F₃, so adjoining Y gives the asserted unramified quadratic extension after adjoining r. Both x,y have depth −3, with x−y=a. In the following residue formulas the same letters denote reductions when appropriate. Put D=overline(y λ³), H=a/D. We have

    D²=−a r³,     H⁹=−H,     H²=−a/r³.

A unit of the form 1+λ³u is a cube precisely when the residue of u has trace zero to F₃. Indeed substituting (1+λt)³ gives the separable residue equation t³−t=ū and Hensel lifts every root. A nonzero trace therefore gives a nontrivial unramified cubic class.

The classes p=[x/y], q=[x/(x−1)] vanish. The two leading residues at depth three are a/D and 1/D, negated by the ninth power, hence of trace zero. As d and x(y−1) are cubes, this proves that all differences are cubes. We now compute (1).

Choose β=1+λt+O(λ²) with residue t=H³+H, since t³−t=H. In particular t is outside F₃. As α³−β³=−a/(y(y−1)) has depth six, choose α near β so that

    α−β=λ⁴d₀+O(λ⁵),        d₀=a/D²=H²/a.

This follows by substituting β+λ⁴z and dividing by λ⁶, leaving a linear equation with unit derivative. Using ζ≡1−λ and ζ²≡1+λ modulo λ² shows that the representative in (1) has the form 1+λ³κ+O(λ⁴) with

    κ=d₀(1+1/(t−1)+2/(t+1))
     =d₀(1−1/(t²−1))
     =(H²−Ht)/a
     =−H⁴/a
     =a.

The last equality uses r⁶=−1. The trace of a from F₈₁ to F₃ is twice the trace of s³ from F₉, which is nonzero. A trace-zero s of norm −1 would satisfy s²=1 and hence have norm one. We conclude that the local line action over the ordering field at three is **unramified and nontrivial, equal to the center C₃ of H₃**.

This determines the character even though all first movement digits vanish. It does not infer local solubility from unramifiedness at residue characteristic three.
