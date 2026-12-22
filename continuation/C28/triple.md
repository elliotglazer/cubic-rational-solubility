# Detecting a triple of branch labels at any positive depth

This note strengthens the sign argument of [C13, sextic.md §3](../C13/sextic.md) by using a critical point in the open annulus. Depths throughout are measured with v(λ)=1, λ=ζ−ζ². No lower bound other than strict positivity is needed for the length of an edge.

## 1. Statement

Work at three with either the four finite simple labels of a Picard curve (fifth branch point of weight two at infinity), or the six equally weighted labels of a cyclic triple curve. Work over a finite local extension containing ζ and all labels. In the first case suppose three finite labels are closer to one another than to the remaining finite label. In the second case suppose there is an edge separating two triples, with any positive length. Write w for the triple incidence vector on the first kernel, using the three finite labels in the first case and either triple in the second. In finite coordinates this vector has three ones and all other entries zero. Its norm is zero, under the form proportional to minus the dot product.

Suppose the resulting principally polarized threefold or fourfold is identified at three with an actual polarized abelian variety over the local field or with an orthogonal product P⊕E there, with E elliptic. We allow identifications after finite extensions and prime-to-three isogenies preserving the form at three, as in [C13, sextic.md §§1–2](../C13/sextic.md). The first conditions must be the actual Kummer conditions, compatibly after further finite extensions.

* In the product case w is perpendicular to E, so lies on P.
* If the threefold P (or the original Picard Jacobian) has an actual descent action preserving the Hermitian form up to nonzero scalar on its first kernel, then every such local descent transformation fixes the **line** of w.

For the last assertion we use the ternary nondegenerate residual space of the threefold. There is no need to realize the given descent on the branch labels, nor on the auxiliary elliptic curve. In the non-product fourfold case the same argument gives orthogonality of w with its images, without the assertion about lines.

## 2. Proof by critical variation

Choose the parameter with one of the inner labels at zero and a label on the other side at infinity. In the Picard case preserve the given infinity of weight two. After scaling, write the two remaining inner labels as a,b with min(v(a),v(b))=m>0, and the finite exterior labels as cⱼ with min v(cⱼ)=0. There are one or two exterior factors. This is the usual coordinate on an edge: both inequalities are strict throughout 0<v(t)<m. A change of parameter in the six-label case only changes the coefficient by a constant modulo cubes, since the total weight is six. Remove the cube t³ from the polynomial and absorb fixed factors into the coefficient, leaving the Laurent polynomial

    G(t)=(1−a/t)(1−b/t) ∏ⱼ(1−t/cⱼ).

There is a point t₀ in the open annulus with G′(t₀)=0. Indeed at depth zero the reduction of G is a nonconstant polynomial of degree one or two with constant term one. At depth m, using t divided by a parameter of depth m, its reduction is a nonconstant polynomial of degree one or two in the inverse parameter with constant term one. Thus tG′ has a positive exponent minimal at the first endpoint and a negative exponent minimal at the second. The respective opposite-sign exponents are strictly higher, and the constant term of tG′ vanishes. The Newton polygon supplies a root at a depth strictly between. Both degrees are smaller than three, as needed for the reductions of the derivative.

Let δ>0 be the minimum of v(t₀), m−v(t₀). All nonconstant monomials in the displayed product at t₀ have depth at least δ. The value G(t₀) is a unit. For any z of positive depth, expansion in the integral power series for (1+z) and its inverse gives

    v(G(t₀(1+z))/G(t₀)−1) ≥ δ + 2v(z),

since the linear term cancels exactly. Enlarge the local field to a finite H Galois over the original sign base containing the constants, t₀ and a lift of the point at t₀. We can make e=v_H(λ) arbitrarily large and divisible by six. Take either j=3e/2−1 or j'=3e/2+1, with 2/e<δ. For every z of H-depth j or j', the value ratio is a cube by the strict depth-three bound. The parameter t=t₀(1+z) gives a point of the same curve.

Use the first Kummer of this point minus the one at t₀. On each inner label the factor changes by 1+z up to a relative correction of depth at least v(z)+δ, since the inner labels have greater depth than t₀. On each exterior label the relative change has at least this latter depth. Consequently the first row lies in unit filtration j or j' and its leading class is

    w [1+z].

This holds at both grades and for every leading coefficient in the residue field. Both grades are prime to three. Projection to an actual factor preserves the filtration, and replaces w by its projection. The local Hilbert pairing vanishes above complementary grades and pairs the grades j and 3e−j perfectly, as in the unit filtration argument of [C13, sextic.md §3](../C13/sextic.md). Consequently on each orthogonal summand the projected w is isotropic: pair the two projected rows with leading coefficients chosen for nonzero Hilbert symbol. These are Kummer rows on that summand, so the local pairing vanishes. The elliptic line is nonsingular, forcing the projection there to be zero.

Apply any lift of descent to the row of grade j'. It remains an actual Kummer row on the threefold since H is Galois over the descent base. On the leading grade the coefficient classes are permuted bijectively by the field action, up to the uniform cyclotomic sign for the character convention. Their full span therefore persists. Pair with the rows of grade j. The identical argument shows that w is perpendicular to its transformed line. In a nonsingular ternary space two perpendicular isotropic lines must coincide, by dimension. This proves both assertions.

## 3. Consequences for positive short sign and even b

Apply [result.md §1](result.md) to the unequal scalar H₃ branch with u_f≡+1 and even b. The negative element has signs +,−,+ on e,f,g. Hence the only possible invariant isotropic line is in the e,g plane. There is none if u_g≡−1. If u_g≡+1 the two possibilities are e±g.

In the Picard principalization the g pair is x,y and f is 0,1. Thus a prohibited triple is one omitting 0 or 1, since its line is e±f. In particular x and y cannot both have positive depth, and x−1 and y−1 cannot both have positive depth. There is no hypothesis on their mutual distance inside that triple.

In the positive-long auxiliary six-label case put the true E pair at 0,∞ and the remaining four in pairs f,g as above. A triple edge must keep the E pair together since w is perpendicular to E. Its other triple must consist of both f members and just one g member, by the same sign argument. This distinction uses the actual residual f,g lines and the argument does not require that the six-label model itself descend.
