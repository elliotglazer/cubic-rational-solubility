# A cubic norm-product model for a Steiner pair

Research note, 21 December 2026. This is an exact reformulation and a degree-four check. The passage to degree three remains the point problem.

## 1. Setup

Let $X$ have two Galois-stable triples of tritangent planes forming a Steiner pair over a field $k$ of characteristic zero. Assume the six dual points are in linear general position. Normalize their linear forms over the two cubic étale algebras so the equations in six coordinates become
$$
 \sum_i U_i=\sum_j V_j,\qquad
 \sum_i a_i U_i=\sum_j b_j V_j,\qquad
 b\prod_i U_i=\prod_j V_j.
$$
Indeed take a general basis of the two linear relations and multiply each coordinate by its coefficient in the first, with a sign on the second triple. The ratios in the other relation are six distinct finite scalars since no four of the original dual points are coplanar. The triples are Galois permuted separately. This uses the generalized Cayley–Salmon form of [Elsenhans–Jahnel, §§3–4](https://arxiv.org/pdf/1006.1474#page=6). Write
$$
 A(T)=\prod_i(T-a_i),\qquad B(T)=b\prod_j(T-b_j),\qquad f=B/A,
 \qquad d=\operatorname{disc}(B)/\operatorname{disc}(A).
$$
Up to a nonzero scalar the auxiliary binary cubic is $A-B$, with the signs arranged as here. Write discriminants for degree-three binary forms, so the second one in the ratio is the ordinary monic discriminant and the numerator includes $b^4$.

## 2. A linear change of coordinates

For a homogeneous binary form $W$ of degree $n$ disjoint from the zeroes and poles of $f$, define $f[W]$ to be the product of $f$ evaluated at its $n$ geometric zeroes, with multiplicity. This includes values at infinity. Equivalently
$$
                   f[W]= b^n\,\frac{\prod_j W(b_j,1)}{\prod_i W(a_i,1)} .
$$
This follows by multiplying the formulas for linear factors, including the factor with root at infinity.

There is a $k$-linear isomorphism from the four-coordinate vector space of the two linear relations to binary cubics $W$. In affine coordinates it is
$$
 \frac{W(T,1)}{A(T)B(T)}=
       \sum_i\frac{U_i}{T-a_i}-\sum_j\frac{V_j}{T-b_j}.
$$
The two relations are exactly the vanishing of the first two coefficients in the Laurent expansion at infinity. The residues give the inverse linear map. In this parametrization the open part of the cubic surface with all coordinates nonzero is exactly
$$
                                  f[W]=d.
$$
Indeed $\prod_i A'(a_i)=-\operatorname{disc}(A)$, $\prod_j B'(b_j)=-\operatorname{disc}(B)/b$, and $\prod_i B(a_i)=-b^3\prod_j A(b_j)$. Substituting the residues gives
$$
                  \frac{\prod_j V_j}{\prod_i U_i}
                      = b\cdot f[W]/d .
$$
The cross-multiplied equation holds on the entire projective space. When both triples are transitive, a rational solution must be on this open locus. A zero in one coordinate would force its whole triple to vanish and then also the other triple.

## 3. Why the target occurs automatically one degree higher

Set $R=AB'-BA'$, homogenized to degree four. The leading degree-five terms cancel. This is the critical divisor of the cubic rational function $f$. It is disjoint from the zeros and poles. The same resultant identities give
$$
               f[R]=b^4\,\frac{\prod_j A(b_j)B'(b_j)}
                                    {\prod_i(-B(a_i)A'(a_i))}
                    = d.
$$
This identity in degree **four** is automatic. It does not give the required effective divisor of degree three. In particular moving a critical point to infinity does not eliminate it from the product, since the value there is the new leading ratio. The analogous equation in degree two is a plane cubic in the three coefficients of the binary quadratic. For any fixed $k$-rational unbranched point $u$ off the zeros and poles, specializing $W$ to contain $u$ gives precisely this plane cubic with right side $d/f(u)$.

## 4. The auxiliary cubic for the coupled scalar and permutation case

In the notation of [grid-marking.md](grid-marking.md), choose the grid of line weights
$$
              L_{i,j}= z^j p^i(e_1-e_2)/D,\qquad i,j\in\mathbf F_3 .
$$
The row-plane triple has cyclic field $L$ with character $q$. The column-plane triple has the scalar pure cubic field, with its three embeddings permuted by the scalar shifts and the cyclotomic inversion. Denote this étale algebra by $T$.

The auxiliary triple has the same $k$-algebra as the column triple. To see it, use [Elsenhans–Jahnel, Propositions 4.5–4.6](https://arxiv.org/pdf/1006.1474#page=9). Each auxiliary root gives two triples of skew lines among the 18 remaining lines, indexed by even and odd bijections of the row and column indices. Over $k(\zeta)$ the two parities are preserved. For a fixed auxiliary root, neither parity triple can be preserved by $z$: its orbits on the remaining lines consist of the three scalar shifts of a weight, whose sum is zero and whose three distinct lines are pairwise incident. The last assertion follows directly by the weight inner product or from their sum as a hyperplane section. Thus $z$ acts nontrivially on the auxiliary triple. Its action is faithful on that cyclic subgroup, and factors through the arithmetic line group since the six-element sets for the roots are disjoint. The commuting $p$ must act by a power of that 3-cycle. Conjugating by $\tau$ fixes $p$ and inverts the 3-cycle of $z$, so this power is trivial. This gives exactly the action on the column triple, up to relabelling. Consequently one can equivalently look at cubic rational functions whose fibers at zero and one are isomorphic pure cubic algebras, and whose pole fiber is cyclic.

The isomorphism of these two fibers does not make $d$ a cube. For example take
$$
     B=x^3+3 y^3,\qquad
     A=B-3((x-2y)^3+3 y^3)
$$
before dividing both by the leading coefficient of $A$. The cubic $A$ has discriminant $11664=108^2$ and is irreducible over $\mathbf Q$ by reduction modulo $7$ (or the rational-root test). The raw ratio of discriminants, unchanged by common scaling, is $-243/11664=-1/48$. The fibers of $B$ and $A-B$ are distinct copies of the same pure cubic field. This example only tests the algebra of the reduction.
