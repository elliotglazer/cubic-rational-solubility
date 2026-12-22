# Two geometric exclusions for an octonary cubic with a singular surface

Research note, 21 December 2026. These lemmas address the case of a singular locus of dimension at most two in a proposed extension of the octonary Hasse argument. The lemmas themselves use no conjecture about Tate–Shafarevich groups.

Let \(V=\mathbf Q^8\), let \(X=(F=0)\subset\mathbf P V\) be a cubic hypersurface, and assume \(X(\mathbf Q)=\varnothing\) and \(\dim\operatorname{Sing}X\le2\). Write \(F(v)=B(v,v,v)\), \(B_y=B(y,-,-)\), and \(r_y=\operatorname{rank}B_y\). All dimension and rank assertions below are geometric. We use [Bonolis–Browning–Glas–Wang, Lemmas 3.9 and 3.11](https://arxiv.org/pdf/2610.08226#page=13). The rank-at-most-two singular stratum is finite, and the singular locus contains no projective plane. In particular there is no vertex, also clear because the space of vertices is cut out by rational linear equations.

## 1. The general polar at a singular surface has rank at least four

Suppose an irreducible surface \(Y\) in the singular locus has general polar rank three. First note that the geometric orbit of \(F\) under \(\mathrm{SL}(V)\) is closed in the affine space of forms. Indeed any nontrivial rational cocharacter, in a rational eigenbasis and with weights taken on substitutions into \(F\), has a negative weight. The cube of its corresponding coordinate has nonzero coefficient since \(F\) is anisotropic over the ground field. Therefore this cocharacter has no affine limit at zero. The same holds for every rational change of coordinates. The rational orbit is cocharacter-closed and, since the ground field has characteristic zero, so is the geometric orbit. See [Bate–Herpel–Martin–Röhrle, Theorem 5.7(i) and Proposition 7.4](https://arxiv.org/pdf/1411.7849#page=15), applied to \(F\) over the ground field and its algebraic closure. The stabilizer is defined over the ground field and has a maximal torus there. Equivalently one can use rational optimal cocharacters for any nonclosed affine orbit. In what follows it suffices that any existing limit along a geometric cocharacter belongs to the original geometric orbit.

At a general smooth \(y\) of \(Y\), take the affine tangent three-space \(T\) to its cone and the five-space \(K=\ker B_y\). Then \(y\in T\subset K\) and \(B(T,K,K)=0\). For the latter, vary two kernel vectors along the constant-rank open of the surface and differentiate their vanishing pairing with \(B_y\). Split
\[
 V=\langle y\rangle\oplus T_0\oplus Z\oplus U,\qquad
 T=\langle y\rangle\oplus T_0,\qquad K=T\oplus Z .
\]
The four dimensions are \(1,2,2,3\). Give the corresponding coordinates \(s,t,z,u\) weights \(-4,-1,0,2\). The sum of the coordinate weights with multiplicities is zero. Every monomial in \(F\) has nonnegative weight, since one factor \(s\) forces two \(u\)'s and a factor from \(t\) with no \(s\) forces at least one \(u\). Thus \(F\) is geometrically equivalent to its weight-zero limit
\[
 F_0=sQ(u)+\langle u,A(t)\rangle+C(z).
 \tag{1}
\]
Here \(Q\) is a nonsingular ternary quadratic form, \(A\) a triple of binary quadrics, and \(C\) a binary cubic. The limit is nonconical and has a singular surface. If \(C\) had a repeated factor we could put it in the form \(z_1^2\ell(z)\) and use weights \(1,-1\) on \(z_1,z_2\) to erase it in an affine limit. The resulting cone is impossible. The zero binary cubic is excluded directly. Hence \(C\) is separable and the singular locus of (1) lies in \(z=0\).

Its part at \(s=0\) has dimension at most one. If \(t=0\) we have \(Q(u)=0\) in a projective plane. Otherwise \(A(t)=0\) leaves only finitely many projective \(t\), because \(A\) is not identically zero. At each such root at least one first derivative of \(A\) is nonzero, since a common double root would remove one variable of \(t\) from the form. With a representative of \(t\) fixed, the equations in \(u\) therefore include one nonzero linear equation and \(Q(u)=0\). A nonsingular ternary quadratic cannot vanish on a vector two-plane, so this has affine dimension at most one.

Consequently the chart \(s=1\) contains a singular surface. Differentiation in \(u\) gives \(u=-Q^{-1}A(t)/2\) in symmetric-matrix conventions. Differentiation in \(s\) now forces the polynomial identity
\[
                         A(t)^\top Q^{-1}A(t)=0 .
\]
The projective image of \(A\) lies on the dual nonsingular conic. It cannot be constant. In that case take coordinates giving \(Q=u_1u_3-u_2^2\) and \(\langle u,A(t)\rangle=u_1 q(t)\). Weights \(2,-1,-2\) on \(s,u_2,u_3\), zero elsewhere, give all monomials weight zero and have total weight \(-1\). Multiplying them by eight and adding one everywhere gives a special-linear cocharacter taking the entire form to zero, impossible.

The resulting nonconstant map to the conic has degree one onto that conic, since the coordinates have degree two and the conic has degree two. There is no common factor and the map is a Veronese parametrization. After linear changes of the two parameters and rescaling over the algebraic closure, (1) becomes
\[
 \det\begin{pmatrix}
 s&t_1&t_2\\ t_1&u_1&u_2\\ t_2&u_2&u_3
 \end{pmatrix}+C(z_1,z_2).
\]
Its reduced singular locus is exactly the Veronese surface of symmetric matrices of rank one with \(z=0\). This is the full geometric singular locus, so it descends as a smooth surface \(S\) over \(\mathbf Q\). The rational line bundle \(-K_S-\mathcal O_S(1)\) has geometric pullback \(\mathcal O_{\mathbf P^2}(1)\), since the embedding has degree two on lines. Its complete system gives a morphism to the ordinary projective plane that becomes an isomorphism after extension of scalars. Thus \(S\simeq\mathbf P^2_{\mathbf Q}\), contradicting \(X(\mathbf Q)=\varnothing\). This proves the rank-three exclusion.

## 2. There are only finitely many projective four-spaces on \(X\)

First, \(X\) cannot contain a projective five-space. Its two normal derivatives on that five-space would be quadrics vanishing simultaneously on a locus of dimension at least three, singular on \(X\).

Suppose an irreducible positive-dimensional family of projective four-spaces lies on \(X\). At a general member, the three normal quadrics must have a common surface. Otherwise their common zeros have codimension three, the quadrics are a regular sequence, and they have no linear syzygies. Such syzygies are precisely the first-order motions of the four-space inside \(X\), by differentiating the cubic on its graphs. The common zeros are singular on \(X\), so the family contains a fixed irreducible singular surface \(Y\) after restriction to a dense open, since there are finitely many components of dimension two. Its span is no smaller than a three-space because the singular locus contains no plane. A four-dimensional span would fix the member itself. Hence the span is \(\mathbf P H\) for a vector four-space \(H\), and \(F|_H=0\).

Choose a complementary vector space \(J\) to \(H\). Not all quadrics \(B(v,h,h)\) on \(H\), \(v\in J\), can vanish identically, as this would make \(\mathbf P H\) singular on \(X\). Each vanishes on \(Y\). Since \(Y\) is a nonplanar integral surface in \(\mathbf P^3\), it is a quadric \(q(h)=0\) and these quadrics have the form \(\lambda(v)q(h)\) for a nonzero linear functional \(\lambda\). Set \(J_0=\ker\lambda\) in \(J\). The projective four-spaces through \(\mathbf P H\) on \(X\) are parametrized by
\[
 [v]\in\mathbf P J_0\simeq\mathbf P^2,\qquad B(v,v,H)=0,\qquad F(v)=0 .
\]
A moving family contains an irreducible curve in these equations.

* A line of parameters gives a projective five-space on \(X\), already excluded.
* For an irreducible conic of parameters all the quadrics \(B(v,v,h)\) and the cubic \(F(v)\) on \(J_0\) are divisible by its equation. Hence \(F|_{H\oplus J_0}\) is a quadratic times a linear form or identically zero, again supplying a projective five-space.
* A curve of degree at least three forces every \(B(v,v,h)\) to vanish identically on \(J_0\). Together with the other vanishings, this makes \(B_y\) zero on the vector seven-space \(H\oplus J_0\) for every \(y\in Y\). Thus \(r_y\le2\) along a surface, contrary to the rank bound.

This finishes the finiteness proof. The second argument does not require the rank-three exclusion of §1.
