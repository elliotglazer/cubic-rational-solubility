# The split ternary–binary pencil of cubic threefolds

Research note, 21 December 2026. This is a reduction with a three-dimensional isotrivial variable factor. §§1–5 give geometric statements. §6 isolates a local obstruction to a tempting way of exploiting the variation.

## 1. Producing the pencil

Let X be a smooth cubic surface over a number field. Its polar map sends the projective space of directions linearly and injectively to the projective space of quadrics in four variables. A kernel would make X a cone. The symmetric rank-at-most-two locus has codimension three and degree ten. In fact over the algebraic closure it is the image of the generically two-to-one product map \((\mathbf P^3)^\vee\times(\mathbf P^3)^\vee\to\mathbf P^9\), so its degree is \(\binom63/2\). The refined intersection with the projective 3-space of polars yields a zero-cycle of degree ten on the intersection, including the case of improper intersection. Equivalently specialize a general translated proper intersection back along a parameter curve. Thus some direction is defined over an extension of degree prime to three.

Work over that extension. If the corresponding vector v is on X we are done. Otherwise choose the other three coordinates x in the orthogonal complement of v for its polar and let Z be the v-coordinate. Completing the pure cube in this way eliminates the \(Z^2\)-term. The polar restricted to the complement has rank at most one, giving
\[
        X:\ G(x)+aZ^3+bZ\ell(x)^2=0,\qquad a\ne0 .
\]
In the rank-one case put \(b=0\) and choose any nonzero linear form \(\ell\). If the binary form \(G_0=G|_{\ell=0}\) is zero or has a repeated root, then X already has a point, since a repeated root of a cubic is rational. Assume \(G_0\) separable.

Use
\[
 C_c:\ G_c(x)=G(x)+c\ell(x)^3=0,\qquad
 B_c:\ \psi_c(y,Z)=aZ^3+bZy^2-cy^3=0,
\]
\[
                 Y_c:G_c(x)+\psi_c(y,Z)=0.
\]
The section \(y=\ell(x)\) is X for every c. Outside finitely many parameters both forms are smooth and so is \(Y_c\). Indeed the pencil of plane cubics is smooth on the base locus by separability of \(G_0\), and generically smooth elsewhere by Bertini. Denote the three geometric roots of the binary cubic by B and their permutation sign by \(\varepsilon\). Write \(C=C_c,\ E=\operatorname{Jac}(C),\ Y=Y_c,\ S=F_1(Y),\ J=\operatorname{Alb}S,\ T=\operatorname{Alb}^1S\), with Albanese map \(\alpha:S\to T\).

## 2. The abelian surface quotient

Define the two-dimensional abelian variety and its torsor
\[
 D=\{(x_s)_{s\in B}\in E^B:\ \sum x_s=0\},\quad
 \mathcal D=\{(P_s)_{s\in B}\in C^B:\ \sum P_s\sim\mathcal O_C(1)\}
\]
using the given descent on the three indices. Write \(A=E^B/E_{\mathrm{diag}}\), naturally dual to D. There is a morphism
\[
                 p:S\longrightarrow\mathcal D
\]
which on a general graph line sends its ordered three binary directions to three collinear points of C. Concretely, project to the binary space. A line projecting isomorphically is the graph of a linear map from the binary vector space to the ternary space. For three distinct collinear labeled points of C there is a unique projective linear isomorphism from the binary line to their joining line carrying the labels accordingly. On a lift of this isomorphism the two cubic forms on the binary space are proportional, and scaling the lift to make them negatives has three choices. Hence the map has generic degree three and extends everywhere by the extension theorem for rational maps from a smooth variety to an abelian variety, applied over an algebraic closure and then descended.

Let \(\sigma\) multiply both binary coordinates by \(\zeta\). Its action is transitive on the generic fibres. The line \(Q_r(P)\) joining \(P\in C\) to \(r\in B\) is fixed by \(\sigma\). Its image under p is the tuple with entries P at \(s\ne r\) and \(\mathcal O_C(1)-2P\) at r. Indeed for \(s\ne r\) the hyperplane given by the binary direction s cuts this line in the point P, so specialization from the general graph gives that coordinate, and then the degree-three condition determines the last.

The induced surjection \(p_*:J\to D\) has connected kernel. Otherwise p factors through an isogeny of degree three to D followed, in the other direction, by a birational map of S onto its source torsor. The deck action induces an automorphism over D of the intermediate torsor, a translation since the isogeny has finite kernel. It fixes the image of \(Q_r(P)\), hence is trivial, contradicting the generic action on the degree-three fibre. Write \(K=\ker p_*\); it has dimension three.

## 3. Integral form of the fixed and moving parts

Let \(i_r:E\to J\) be induced by \(Q_r\). The sum of these three homomorphisms is zero because for each P the three joining lines cut out the plane section in the span of P and the binary line. Use the Abel–Jacobi identification of fano-ambient.md §2. Thus there is a map \(i:A\to J\) with
\[
                    p_*i(x)_s=\sum_j x_j-3x_s .
\]
The right side is an isogeny \(\nu:A\to D\) with kernel \(E[3]\otimes\varepsilon\): set one coordinate to zero modulo the diagonal, then the others must be T and \(-T\) for \(T\in E[3]\); a transposition acts by negation and a three-cycle acts trivially on this description.

Over the complex numbers, the residue description of \(H^{2,1}(Y)\) gives the first graded piece of the Jacobian ring, multiplied by the determinant character from the projective volume form. For the binary action its eigenvalues on the three x-coordinates are all \(\zeta^2\), and on the other two they are 1. Equivalently use Clemens–Griffiths, the tangent bundle identification (12.8)–(12.10), [p. 339](https://publications.ias.edu/sites/default/files/intermediatejacobian.pdf#page=59). The multiplicities, up to inversion, are all we require. Thus \(i(A)\) is the connected fixed part and K the complementary moving part. The principal polarization is invariant under \(\sigma\), so these complementary subvarieties are orthogonal.

In fact i is injective. Its image intersects K in a group of order \(9/|\ker i|\), by \(\nu=p_*i\). This intersection is the kernel of the induced polarization on \(i(A)\): the map from J to the dual of its subvariety induced by the principal polarization has connected kernel, here K by orthogonality and dimensions. Thus the order is a square. If it were 1 the principally polarized J would be a product. This contradicts the irreducibility of its theta divisor, the image of \(S\times S\) under the difference map. A product principal polarization has reducible theta divisor, and any choice representing the polarization is a translate. So the order is 9 and the claim follows. In particular the induced polarization on K has type \((1,1,3)\).

The operator \(\lambda=\sigma-\sigma^2\) on K satisfies \(\lambda^2=-3\), giving a degree-27 isogeny \(K\to K^\chi\). Since all three complex tangent eigenvalues of the deck action on K agree, K is geometrically a product of three copies of the elliptic curve of j-invariant zero. Indeed its period lattice is free of rank three over the Eisenstein integers, a principal ideal domain. The three basis vectors span the full complex tangent space since their Eisenstein span is a lattice. This identifies the complex torus, hence the abelian variety. It does not imply a product over the ground field.

## 4. A precise residual target for each marking

A necessary condition for \(T(k)\ne\varnothing\) is \(\mathcal D(k)\ne\varnothing\). For any \(b_0=(P_s)\in\mathcal D(k)\) the fibre \(T_{b_0}\) of the induced map \(T\to\mathcal D\) is a K-torsor. Its fixed scheme for \(\sigma\) is a torsor for \(K[\lambda]\), since \(\sigma-1\) is an isogeny with the same kernel. This scheme and its action descend, since Galois conjugation replaces \(\sigma\) by \(\sigma\) or \(\sigma^{-1}\).

Here is an explicit description of its 27 geometric points. Choose \(r\in B\), order the other two indices as \(j,k\), and take
\[
            x\in E,\qquad [3]x=P_j-P_k .
\]
The change of order replaces x by \(-x\). Set
\[
       v_j=0,\qquad v_k=x,\qquad v_r=P_j-P_r-x .
\]
Then
\[
                       \alpha(Q_r(P_r))+i(v)\in T_{b_0}
\]
is fixed and independent of the chosen order. Indeed the formula for \(\nu\) verifies the required p-coordinates, and switching the order subtracts the same x from all the coordinates of v. The nine choices above a given r differ exactly by \(i(\ker\nu)\).

The three cosets are distinct. If \(\alpha(Q_r(P))-\alpha(Q_j(P'))\) belonged to \(i(A)\) for distinct indices, translating the plane cubic by a nonzero \(T_0\in E[3]\) would fix that difference: such a translation preserves the plane bundle, hence lifts to an automorphism of the projective plane, and we may scale the linear lift so it preserves the ternary cubic exactly. Its extension to Y fixes the binary coordinates and induces the identity on \(i(A)\). On the other hand it changes the difference by \(i_r(T_0)-i_j(T_0)\), nonzero by injectivity of i. This proves distinctness and exhausts the 27 fixed points.

Consequently there is an exact sequence
\[
   0\longrightarrow E[3]\otimes\varepsilon
      \longrightarrow K[\lambda]\longrightarrow
             \mathbf F_3(\varepsilon)\longrightarrow0,
\]
since the order-three quotient acts simply transitively on the three cosets labeled by B, so its linear character is the permutation sign. The fixed torsor class \(\theta_{b_0}\in H^1(k,K[\lambda])\) projects to the affine class of B, up to the choice of generator of the quotient. The precise target is
\[
                  \theta_{b_0}\in\delta_\lambda K^\chi(k).
\]
It is equivalent to a rational point on \(T_{b_0}\). The existence of at least one marking \(b_0\) satisfying this is equivalent to \(T(k)\ne\varnothing\), which suffices for a point on X by the incidence or theta argument. The local Kummer condition is the analogous statement on this *specified* fibre. It is stronger than having an arbitrary local point on T. One may use the same statements over any extension of degree prime to three.

## 5. A marking available without a rational point on X

Let \(R\) be the constant étale algebra cut out by \(G_0\) in the line \(\ell=0\). Seek \(u\in R\) with
\[
      \operatorname{Tr}u=0,\qquad \operatorname{Tr}u^2=-2b/a .
\]
When \(b\ne0\) this is an open conic, rational after at most a quadratic extension. When \(b=0\) choose one of the two isotropic lines in the trace-zero plane after an extension of degree at most two. Take u with three distinct coordinates and set \(c=aN(u)\). The equation of B is the characteristic polynomial of u, up to its leading scalar a. Thus B identifies with the three common points of C in the line \(\ell=0\). Taking these for \(P_r\) gives a rational marking \(b_0\). The map to c is nonconstant, since every fibre with distinct roots is finite.

## 6. Local solubility of X is insufficient for this marking

There is an obstruction even if one is allowed every extension of degree prime to three locally. Consider over \(\mathbf Q_7\)
\[
 X:x_1^3+2x_2^3+7w^3+7Z^3+Zw^2=0 .
\]
This is smooth because the binary summands in disjoint variables are separable. There is a point by Hensel at \((-1,0,1,1)\) modulo 7, with x-coordinate derivative 3. Take
\(G=x_1^3+2x_2^3+7w^3,\ \ell=w,\ a=7,\ b=1\).
The fixed algebra R is the unramified cubic field, since \(-2\) is not a cube modulo 7.

Let L be any finite extension of \(\mathbf Q_7\) of degree prime to three, with normalized valuation v, uniformizer \(\pi\) and \(e=v(7)\). The extension \(R_L/L\) stays unramified cubic and \(3\nmid e\). Suppose \(7u^3+u-c=0\) cuts out that cubic field. For a root put \(m=v(u)\in\mathbf Z\). The nonzero residue of \(U=\pi^{-m}u\) has trace zero since the polynomial has zero quadratic term. Thus it lies outside the base residue field and has degree three.

If \(e+2m>0\), the residue of \(\pi^{-m}c\) equals that of U, impossible. Hence \(e+2m\le0\). Then \(v(c)=e+3m\); the only possible cancellation at equality would give the residue of U a polynomial of degree two. Put \(A=7\pi^{-e}\), \(C'=c\pi^{-e-3m}\), both units. On scaling \(w=\pi^{-m}W,\ y=\pi^{-m}V\), the equation of \(Y_c\) becomes
\[
 x_1^3+2x_2^3+\pi^e\left[
       (A\pi^{-3m}+C')W^3 + A Z^3+\pi^{-e-2m}ZV^2-C'V^3
                          \right]=0 .
\]
The reduction of the bracket is a smooth ternary cubic: its pure coefficient reduces to \(\overline{C'}\) since \(m<0\), and its binary part has the residue of U as a root and hence is irreducible and separable. The first binary form stays anisotropic in the residue field.

There is no line on this threefold over any further extension of degree prime to three. One can repeat the normalization argument over that extension, so suppose a line exists already over L. Its two-dimensional vector space projects injectively onto a two-dimensional subspace of the last three coordinates by anisotropy in the first two. For every primitive vector in the saturated lattice of this image, the bracket is integral and must reduce to zero. Otherwise the two summands of the equation would have incongruent valuations modulo three, since a nonzero binary value has valuation divisible by three. The reduced subspace is two-dimensional and the residue field has at least seven elements, so this puts a line on the smooth plane cubic, impossible.

The incidence descent of fano-ambient.md §1 applies to any smooth cubic threefold up to its conclusion that a rational Albanese origin provides a zero-cycle of degree 5 on its Fano surface. That contradicts the preceding line obstruction. Hence for this X, despite local solubility, **no** choice in §5 yields a locally soluble Albanese torsor, let alone a locally soluble specified fibre. This does not exclude varying the rank-two direction or choosing a different marking.
