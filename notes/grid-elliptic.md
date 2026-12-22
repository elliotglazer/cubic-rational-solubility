# An elliptic normal quartic attached to a grid on a cubic surface

Research note, 21 December 2026. This gives a geometric reduction in the elementary rotation cases of Weyl-prime-to-three.md, notably its group A (scalar plus cyclic permutation in another marking). The arithmetic specialization needed for a decision procedure is still missing.

## 1. Input

Let $k$ be a number field. Pass if needed to an extension of degree prime to three, which preserves solubility in both directions by [Alexeev–Schreieder, Theorem 1.2](https://arxiv.org/abs/2609.15930). Suppose a smooth cubic surface $X\subset\mathbf P^3$ has a Cayley–Salmon presentation by two triples of planes, denoted by their points $A_i,B_j$ in the dual space. Both triples are stable and their Galois permutations are cyclic. Index them by $\mathbf F_3$; reverse the order of the second triple for the other construction. The equation is a linear combination with nonzero coefficients of the products of the two triples of forms. All indices below are cyclic. See [Elsenhans–Jahnel](https://arxiv.org/abs/1006.1474) for the general Steiner-trihedron setting.

Assume the six dual points are in linear general position. For two points in each triple this follows already from smoothness of $X$, since a common zero of the corresponding four plane forms would be singular. The additional cases with three in one triple would give Eckardt points. Write $L_{ij}=A_i\cap B_j$ for the nine lines on $X$.

## 2. The pencil

For each $d$ let $Q_d$ be the unique smooth quadric in the dual space containing the three skew lines $A_i B_{i+d}$, $i=0,1,2$. The quadrics belong to a common pencil. Indeed choose the first three coordinate points for $A_i$, and write $B_j=(b_{0j},b_{1j},b_{2j},1)$ and $H=(u_0,u_1,u_2,h)$. Put
$$
  p_d=\prod_i(b_{i,i+d}h-u_i).
$$
Then $Q_d$ has equation $(p_{d+1}-p_{d-1})/h=0$. This is polynomial, and each of the indicated lines is contained by direct substitution. Nonvanishing follows by taking a coefficient of $u_i u_j$. The equations sum to zero. Two quadrics cannot coincide, since two of the $d$-lines would meet any one of the $d+1$-lines, and the third would be skew to it by linear general position. This is incompatible with the two rulings on a smooth quadric.

The intersection $D$ is defined over $k$. Geometrically it is a complete intersection of two quadrics of degree four, arithmetic genus one. In the remainder suppose it is smooth. This is a nonempty open condition: for example, modulo $61$ take rows of $b$ equal to $(0,1,2),(0,1,3),(0,1,57)$. Up to a common sign and factor the symmetric matrices of the first two quadrics are
$$
 U=\begin{pmatrix}0&-1&3&0\\-1&0&-1&2\\3&-1&0&-3\\0&2&-3&0\end{pmatrix},
\quad V=\begin{pmatrix}0&5&-1&-4\\5&0&2&-2\\-1&2&0&0\\-4&-2&0&0\end{pmatrix}.
$$
The determinant of $U+tV$ has four distinct roots $23,40,53,59$ there. For these six points a general characteristic-zero lift and a general member of the pair-of-products pencil give smooth $X$, by Bertini off the base lines and direct differentiation there.

For the equivalent description in the original space, the dual quadric $Q_d^\vee$ contains the skew lines $L_{i,i+d}$. A plane $H$ avoiding those lines belongs to $Q_d$ precisely when its three intersections with them are collinear: the transversal is a line in the other ruling on the tangent conic section. Thus for $H\in D$ the three cyclic diagonals of the nine marked points on $X\cap H$ are collinear in addition to the three rows and three columns. The pencil proof avoids any assertion about smoothness of $X\cap H$ in passing from two diagonals to the third.

## 3. Rational points and torsion on the base

$D$ contains all six dual points. In particular a hyperplane section minus $\sum A_i$ has degree one and is rational as a divisor on $D$. Its unique effective representative gives a rational point by Riemann–Roch. Use this or any rational point as origin. Write $\mathscr L=\mathcal O_D(1)$.

The divisors $A_i+B_{i+d}$ are linearly equivalent independently of $i$. On $Q_d$ these are the intersections with one ruling, each of degree two. Thus $A_{i+1}-A_i=-(B_{j+1}-B_j)$ in the group law for every $i,j$, by taking $d=j-i$. Consequently
$$
                 A_i=a+i\omega,\qquad B_j=b-j\omega
$$
where $\omega\in D(k)$ has exact order three. Write $\pi:D\to D'=D/\langle\omega\rangle$. Then $a'=\pi a$ and $b'=\pi b$ are $k$-rational. The two cubic permutation characters, up to a sign on the second, are their Kummer classes for $\pi$. In the independent case the classes are independent. This gives points in $D'(k)/\pi D(k)$, without presuming that both lift to $D(k)$.

## 4. The norm form

A point $x$ in the original space is a nonzero section $s\in H^0(D,\mathscr L)$ up to scalar, since the elliptic quartic is linearly normal. Its hyperplane divisor is exactly the set of planes in $D$ containing $x$, with multiplicities. The norm of $s$ along $\pi$ is a section of $\operatorname{Nm}\mathscr L$ on $D'$. In rational trivializations at $a',b'$ the two values of this norm are the products of the three plane evaluations, up to constant factors. Thus $X$ is given by
$$
     c_a\,(\operatorname{Nm}s)(a')+
     c_b\,(\operatorname{Nm}s)(b')=0,\qquad c_a c_b\ne0.
$$
The values at the two points define independent functionals, and the two cubic products on $H^0(D,\mathscr L)$ are rational forms after normalization, so the constants can be chosen in $k$.

A plane $P\in D$ restricts to sections vanishing at $P$, namely $H^0(D,\mathscr L(-P))$ of dimension three. Translation by $\omega$ preserves this degree-three bundle up to isomorphism, and so acts projectively on the plane. If $P$ avoids the six plane points, it preserves the cubic section $C_P=X\cap P$. Indeed the norm of a translated section of $\mathscr L(-P)$ changes by a common scalar, as can also be seen from its pushed-forward divisor. Multiplication by the canonical section of $\mathcal O(P)$ does not affect that scalar. All these statements are over $k(P)$.

## 5. Explicit Hesse fibres

For any $Q'\in D'(k)$ there is a unique $P\in D(k)$ with
$$
           \mathscr L(-P)\simeq \pi^*\mathcal O_{D'}(Q').
$$
This follows by taking the unique effective representative of a degree-one class. The map $Q'\mapsto P$ is a translate of minus the dual isogeny, so is of degree three. One can also use $Q'=\pi(Q)$ and $P$ representing $\mathscr L(-3Q)$. The latter map from $D$ has degree nine.

For these $P$ the translation action lifts to an order-three linear action by the displayed pullback. Over $k(\zeta_3)$ its eigenspaces on sections all have dimension one by decomposition of $\pi_*\mathcal O_D$ and Riemann–Roch on $D'$. In eigenbasis coordinates $(x,y,z)$ the norm expression is invariant, and the plane equation is
$$
       A x^3+B y^3+C z^3+D_0 xyz=0 .
$$
If the section is smooth, then $ABC\ne0$ and $D_0^3+27ABC\ne0$. Its quotient by the action is
$$
       XYZ=W^3,\qquad AX+BY+CZ+D_0W=0
$$
under $(x:y:z)\mapsto (x^3:y^3:z^3:xyz)$. The map has degree three and no fixed points since the eigenvertices are off the smooth cubic. The quotient is a smooth plane genus-one curve with rational points on $W=0$; for example take $X=W=0$. This last point descends even without $\zeta_3$ by using $x$ for the trivial eigenspace and conjugate choices for $y,z$. In particular the original fibre class lies in the image of the cohomology of its rational subgroup of order three. Over the field containing $\zeta_3$ a representative, up to change of generator, is the cube class of $-C/B$, by taking the fibre over that quotient point. Over $k$ the subgroup has a rational generator; no split eigenbasis over $k$ is asserted.

## 6. Arithmetic boundary of the reduction

The unrestricted incidence surface $(P,x)$ with $P\in D$ and $x\in C_P$ maps to $X$ in degree four. In particular any rational $x$ lies on at least one such plane over an extension of degree at most four prime to three, by the degree of its effective plane divisor. The converse follows by the cited degree-prime-to-three theorem. This incidence statement does **not** persist automatically after the degree-three pullback in §5. Nor does local solubility of $X$ force solubility of one fixed equianharmonic fibre. Forcing a soluble specialization over an extension of degree prime to three remains a separate problem. The elliptic curve $D'$ need not have rational points dense simultaneously at the desired local places, and varying the field changes both the unit and class-group contributions to an isogeny Selmer calculation.

## 7. Killing the scalar Fourier class by changing the marked surface

This section addresses a different part of the same arithmetic case. It uses the hypotheses on the smooth ordered vertex surface $B\to S$ in [vertex-slice.md](vertex-slice.md) and the line-Kummer identification there. It does not require the normal quartic $D$ above to be smooth. I claim that the extra degree-three cover selecting a vanishing scalar Fourier class admits an incidence divisor of degree prime to three for the **vertex** hyperplane class. This gives a global marking with the relevant class zero, before the simultaneous old-place conditions. It does not yet impose those conditions.

Write $R$ for the geometric root lattice, $\Lambda$ for its dual, and $f:R\to J$ for restriction to the Jacobian of the moving smooth equianharmonic plane section. In the internal Eisenstein notation of Weyl-prime-to-three.md put
$$
  r=e_1+e_2+e_3,\qquad
  h_0=r/\lambda_d,\qquad \lambda_d=\zeta_d-\zeta_d^2 .
$$
The marking has cyclic scalar rotations, the cyclic permutation, and optionally simultaneous negative conjugation. The latter acts on $r$ by negation, and the permutations fix $r$. Consequently for every Galois element $\sigma$ there are a sign $s_\sigma$ and an element $m_\sigma\in R$ with
$$
                      \sigma r=s_\sigma r+3m_\sigma .
$$
Indeed $(1-\zeta_d)r/3$ is a unit multiple of $h_0$. The vectors $r,\zeta_d r,\zeta_d^2r$ have norm six; their images modulo $3\Lambda$ coincide and are nonzero. With the usual sign coupling of scalar plus permutation, $s=\chi$. The functional on $R/3\Lambda$ pairing against $r$ is a nonzero multiple of the sum of the three middle coordinates. For example the pairing with each $e_i$ is two, and the pairings with $h_0$ and $\lambda_d e_i$ vanish.

On the smooth ordered surface consider the three choices of $P$ satisfying
$$
                             \lambda P=f(r).
$$
Here $\lambda=\zeta-\zeta^2$ is the external Eisenstein endomorphism on the elliptic Jacobian. The multiplication by $\zeta$ on a single Fermat coordinate induces the same action on the Jacobian whichever coordinate is chosen, and it is conjugated under a change of cyclotomic sign. Put the following descent data on this cover:
$$
          \sigma*P=s_\sigma\chi(\sigma)\sigma P+
                                   s_\sigma\lambda f(m_\sigma).
$$
Applying $\lambda$ gives $f(r)$ as required, using $\lambda^2=-3$. The cocycle identity follows from $m_{\sigma\tau}=s_\tau m_\sigma+\sigma m_\tau$. Equivalently these are the natural descent data on the evaluation at $r$ of the simultaneous divisions of $f$ on the root lattice. For $s=\chi$, existence of a rational choice is precisely vanishing of the affine class $\delta$ in $H^1(k,\epsilon)$ obtained by pairing $b$ against $r$. Indeed a compatible division map on $R$ evaluated on $3m$ is $-\lambda f(m)$, giving exactly the correction in the formula above. Changing the initial compatible divisions changes the obstruction by a coboundary.

The geometric cover on $B$ is connected by the root Kummer calculation and the nonzero image of $r$. It extends étale over $B$, as can also be seen at every generic cusp from the local calculation below followed by purity. Call this surface $Y$. Swapping the two unmarked vertices leaves the Jacobian point $P$ unchanged, giving an involution on $Y$ commuting with descent. Its quotient $Z$ maps with degree three to the one-vertex surface $V$. The smooth locus of $Z$ above smooth plane sections parametrizes the same choices with just the first vertex marked. For the index argument one can use a smooth projective resolution or take the finite quotient and work with curves avoiding its isolated singularities.

### 7.1. Effective divisors from the three planes of skew lines

Each of $r_j=\zeta_d^j r$ is the sum of three pairwise skew line classes minus the hyperplane class. For example the unitary Fourier change of marking $(\zeta_d^{ij})/\lambda_d$ sends $r$ to $-\lambda_d e_1$ up to overall sign, and the sum of the three weights $(e_1-\zeta_d^i e_2)/\lambda_d$ is precisely this vector. For the opposite sign use the pair $(3,1)$ rather than $(1,2)$. The action on the discriminant group can be corrected by an overall sign in the Fourier change of marking. See the lattice verification in Weyl-prime-to-three.md.

The locus $f(r_j)=0$ is the pullback of the quadric of planes giving collinear intersections with that skew triple. This is a divisor identity on the smooth-section locus. The three intersection points are distinct, and the evaluation determinant for linear forms on the plane cuts out collinearity. It is also the determinant for vanishing of a section of the degree-zero bundle formed by subtracting these three points from the plane polarization. On an elliptic curve the latter determinant cuts out the origin with multiplicity one: locally one may add a fixed point to the degree-zero bundle and evaluate its unique section there, giving the usual simple incidence divisor. The determinant of the three line-intersection vectors, each linear in the plane, is the plane covector times a quadratic scalar, since all vectors lie in the plane. Thus the pulled-back origin has divisor class $2H$, where $H$ is the plane hyperplane class. The quadric cannot contain the whole cusp image, whose reduced divisor in $S$ has class $6H$ on the quartic.

Writing $r_j=r-3h_j$, set $P_j=P+\lambda f(h_j)$, so $\lambda P_j=f(r_j)$. Let $G_j$ be the closure on $Y$ of $P_j=0$ over smooth sections. These choices are compatible with changing the reference $r$ to any $r_j$, and the Galois group permutes the $G_j$. A change of sign negates the point in the defining equation, with no effect on the divisor. The three geometric deck translates of $G_j$ add to the full pullback of the quadric, including multiplicities. There are no missing vertical divisors because the quadric misses the generic boundary. In particular
$$
        H\cdot G_j=48,\qquad  L_1\cdot G_j=64
$$
using pullbacks of $H$ and the vertex hyperplane class $L_1$ on $B$, and $H^2=24$, $HL_1=32$ there.

### 7.2. Why the three divisor classes coincide

For $j=1,2$ put $h=h_j$. Both $h$ and $r-h$ are roots, since $r^2=r_j^2=6$, $r\cdot r_j=-3$, and $h=(r-r_j)/3$. Every root is the difference of two skew lines. For a root $a$ the section $f(a)$ is never the origin over the smooth-section locus. It still has nonzero additive specialization at a general cusp, since the lines do not pass through the cusp, and give distinct smooth points in the additive group of the cuspidal cubic.

For a point $A$ on the elliptic family write $L(A)$ for the pullback of the symmetric rigidified line bundle $\mathcal O(0)\otimes\omega$, using additive notation for the Picard group. The Hodge bundle $\omega$ is $H$ by adjunction for plane sections of $X$. The theorem of the cube and $\widehat\lambda=-\lambda$ give the canonical rigidified identity
$$
\begin{aligned}
 L(P_j)-L(P)
 &= 3L(f(h))-\mathcal B(f(r),f(h))\\
 &=2L(f(h))+L(f(r-h))-L(f(r)),
\end{aligned}
$$
where $\mathcal B(A,B)=L(A+B)-L(A)-L(B)$. Indeed $P_j=P+\lambda f(h)$ and $\lambda P=f(r)$. The right side is $2H+H-3H=0$ by the two root identities and the quadric identity. Thus the natural comparison of $G_j$ and $G_0$ is principal on the smooth-section locus.

Here is the extension check at a generic missing divisor. Work geometrically and strictly locally along any one $\Gamma_i$ on the ordered surface. In the cusp coordinates of vertex-slice.md use a parameter $u$ with Weierstrass equation
$$
                          y^2=x^3+u^2
$$
after absorbing a unit and signs. After $u=w^3$, write $x=w^2 X,\ y=w^3 Y$ to obtain good reduction. A section specializing to a nonzero smooth additive point in the cuspidal model has contact exactly one with the origin in the good model: its new parameter $-X/Y$ is $-w x/y$ with $x/y$ a unit. The old invariant differential $dx/(2y)$ is $w^{-1}$ times the good one. These properties apply to $f(h)$, $f(r-h)$, $f(r)$ and $f(r_j)$. For the last two the generic nonvanishing follows from the collinearity determinant, also valid on an integral cuspidal cubic.

In the good model $P$ reduces to a $\lambda$-kernel point. Its lift near the identity has contact one if the reduced point is zero, and contact zero otherwise, since $\lambda$ is étale here. The same holds for $P_j$, with identical reduced point because $f(h)$ reduces to zero. The points dividing $f(r)$ are already unramified on the ordered surface: the degree-three inertia of $w/u$ acts by the CM scalar on the good model and fixes its $\lambda$-kernel pointwise. This proves the asserted extension in codimension one.

For clarity, the canonical comparison of the rigidified bundles above acquires no vertical term in this calculation. On the good elliptic scheme it extends by the theorem of the cube there. The rational section of $\mathcal O(0)$ from its defining divisor at each of the four additive sections acquires order one on the good model; tensoring with the old frame of $\omega$ cancels this order. At $P_j$ and $P$ the orders are equal, hence cancel in their ratio. All determinant and root sections used in trivializing the right side are units in the old frames along the generic boundary, by nonvanishing there. Thus the rational function comparing the two effective divisors has no residual order along the boundary after this base change. Valuations multiply under the extension, so there was no residual order before it either. The missing tacnodes are codimension two. It follows that
$$
                       [G_0]=[G_1]=[G_2]\quad\text{on }Y_{\bar k}.
$$

### 7.3. Descent and index

The common geometric class is invariant under arithmetic Galois. Its Brauer obstruction has order dividing three: $G_0+G_1+G_2$ is an honest rational divisor. To see the obstruction vanishes, take a smooth complete intersection curve on $Y$ cut by the rational line bundle $L_1+3mH$ for sufficiently large $m$, choosing a general $k$-section. Its intersection with $G_0$ is $64+144m$. Its canonical degree is divisible by three by adjunction, since both its class and $K_Y$ are pulled back through the étale degree-three map $Y\to B$. So its structure-sheaf Euler characteristic is divisible by three. The restriction of the invariant class to this curve has Euler characteristic prime to three. For any invariant geometric line bundle the obstruction is annihilated by that Euler characteristic: the scalar descent cocycle acts on the determinant of cohomology by its power equal to the Euler characteristic. Its obstruction on the curve is the same because the restriction uses the same scalar descent cocycle. This proves descent of the common class to $Y$.

Taking the norm, or pushing forward a rational divisor representative under $Y\to Z$, produces a rational divisor on $Z$ of vertex degree $64$ and plane degree $48$. One may use a general high ample twist by $3mH$ on $Y$ to avoid all exceptional points before pushing down, or take differences of two such effective divisors. The intersection with the rational vertex hyperplane class gives a zero-cycle of degree prime to three. In particular $Z$ has index prime to three. The conclusion persists on the open locus by moving divisors, and one can choose a geometrically integral curve of vertex degree prime to three by an ample twist divisible by three. A high linear system on this curve of degree prime to three now permits a Hilbert specialization retaining any prescribed finite linear disjointness data compatible with the cover. This recovers nontrivial cyclotomic sign if initially available; it does not require splitting the two other vertices at the specialized point.

The remaining restriction is important. The exhibited divisor has plane degree $48$, divisible by three. Intersecting it with the system of planes passing through a local point of $X$ does not give the prime-to-three degree available in vertex-slice.md §4 on the original surface. Thus this index calculation does not by itself give a marking whose plane section is locally soluble everywhere. Also, losing the $\delta$ coordinate changes the affine monodromy of the 243-cover. The resulting residual modules and the elliptic tests require separate treatment.

## 8. Why vanishing of the first Fourier moment is insufficient on its own

In the scalar-plus-permutation case the rational elliptic factors of the principally polarized fixed part $M=R_{\mathcal O}+\lambda\Lambda_{\mathcal O}$ come from the permutation-fixed plane and its complement. Here the notation is that of neighbor.md and the associated abelian varieties are twists of products of the companion elliptic curve $E$. The eigencharacters of the second summand over $K=k(\zeta)$ include the twists by the cyclic-permutation character. The constant permutation $p$ commutes with all line data in this case. There is a useful obstruction to simply making those factors have rank zero.

In the internal Eisenstein coordinates one has
$$
                   \Lambda^{p}=R^{p}=\mathcal O_d h_0.
$$
Indeed these are exactly the vectors with three equal coordinates in the dual lattice, and they already lie in the root lattice. The equality persists under flat external scalar extension. Thus the inclusion $R_{\mathcal O}\to M$ induces an isomorphism on the connected permutation-fixed summands, using the saturated intersection with the fixed rational subspace. The induced abelian-variety map (with the relevant quadratic grading) is the isogeny with one-dimensional kernel coming from the radical line. On the fixed summand it has trivial kernel, as is seen directly from the equality of lattices.

Suppose the sixfold has no rational 3-primary torsion, as ensured by the independent binary sign. If the complementary rational summand has rank zero, every rational point becomes a point of the connected fixed summand after multiplication by a number prime to three. In fact $(p-1)$ applied to a rational point gives a torsion point of order prime to three. After killing it the point is fixed. To handle a possible disconnected fixed kernel, its finite component index is a power of three, and a rational point in a nontrivial component need not itself be torsion. The following direct check is needed. The geometric fixed kernel in the lattice $M$ has component group a quotient of a submodule of $M/3M$, by the $p$-norm formula. On the arithmetic torsion this group carries the independent character $\epsilon$ on all composition factors up to twists by the line and cyclotomic characters. Equivalently, represent a component by a geometric three-torsion point by adjusting in the connected fixed summand. Such representatives exist because the norm $1+p+p^2$ takes values in the fixed identity component and acts by three on fixed points. The residual Galois element fixing lines and $\zeta$ and negating $\epsilon$ acts as scalar $-1$ on the uniformizer-graded pieces of the three-torsion. Hence the component group has no rational invariants. It follows that the radical-isogeny connecting class vanishes on all rational points under this rank-zero assumption.

The scalar $c$ in the marked sixfold condition is precisely that radical-isogeny projection of a $\lambda$-Kummer. If $c\ne0$, the nonfixed rational summand therefore needs positive rank for any successful twist. Vanishing of $\delta$ alone permits the first Fourier images to vanish, but cannot license forcing rank zero on all complementary factors. This distinguishes the first residual step from the actual higher lifting problem.


## 9. Explicit simultaneous rank on the nonfixed Fourier factors

Here is a positive construction with **free** binary form. It does not by itself put the form and the resulting residual class on the required marked surface. Use the scalar-plus-permutation case with the simultaneous internal inversion coupled to $\chi$, and $K=k(\zeta)$ quadratic, $\lambda^2=-3$. Let $a\in k^\times$ represent the scalar character, and $\gamma\in K^\times$ the Kummer representative of the cyclic permutation character over $K$. Thus $\bar\gamma\equiv\gamma^{-1}$ modulo cubes. The two signed Fourier pairs have characters $z_s=a^s\gamma,\bar z_s$ over $K$, $s=\pm1$. Use the convention that the twist by $z$ is the Jacobian of $C_z:zX^3+g(Y,Z)=0$; inversions can be absorbed into $a,\gamma$.

### 9.1. The interpolation

After a tower of quadratic extensions still disjoint from any prescribed finite Galois extension containing $K$ and the line data, one can arrange a monic binary cubic $g$ with independent $S_3$ roots, such that $1,z_+,z_-$ are represented over $k,K,K$ respectively. Replace $k,K$ by the enlarged fields as needed.

Choose four distinct nodes $u,\bar u,v,\bar v$ in $K$, in two conjugate pairs. With $P(T)$ their monic product polynomial, require
$$
                         d_+=z_+/P'(u)=D/\lambda
$$
for some $D\in k^\times$. Write $u=x+y\lambda$ with $y\ne0$. It suffices to impose $u^2-r u+s=t z_+$ for a freely chosen $t\ne0$, solving uniquely for $r,s\in k$. Choose $v,\bar v$ with sum $r$ and product $s$ by adjoining the square root of $(r^2-4s)/(-3)$ to $k$. For general $u$ this discriminant is a nonsquare polynomial in $t$ even over algebraically closed constants: writing $z_+=A+B\lambda$, it is
$$
                 4y^2+(4/3)At-B^2 t^2/(3y^2).
$$
Its discriminant when quadratic is nonzero by $A^2+3B^2\ne0$. Hilbert specialization gives the disjointness and avoids all collisions. Put $d_-=z_-/P'(v)$.

Interpolate $g(T,1)$ with values $z_+w_+^3,z_-w_-^3$ at $u,v$ and the conjugate values at the conjugate nodes. The leading coefficient is $\operatorname{Tr}_{K/k}(d_+w_+^3+d_-w_-^3)$. Set $w_+=X+Y\lambda$. The first trace term is $6DY(X^2-Y^2)$. Choose $Y\ne0$ and the two coordinates of $w_-$ freely and solve for $X$ by a quadratic. The resulting cubic is monic and represents $z_\pm$ at $(u,1)/w_+,(v,1)/w_-$. It represents $1$ at $(1,0)$.

The parameter variety for this last step is geometrically integral: over algebraically closed constants it is the affine smooth diagonal cubic in four variables with nonzero constant, with smooth projective closure. The generic polynomial has full geometric $S_3$, since this variety amounts to adjoining cube roots of four rescaled evaluations to the rational space of monic cubics. This extension has abelian 3-group, disjoint from the splitting field with group $S_3$. Thus the quadratic step and the $S_3$ disjointness can be kept together by ordinary Hilbert irreducibility on the three free variables, applying it to the composite of the quadratic function field, the splitting field there and the previous constant fields. In particular the sign $\epsilon$ of the three roots can be taken independent.

### 9.2. The integral lift

Keep the conventions of neighbor.md with $M=B^\chi$. In one signed triple of the two-triple realization write $v_1=(1,\zeta,\zeta^2)$ and $v_2=(1,\zeta^2,\zeta)$, choosing the $p$-direction to agree with $z_s$. The other triple is zero. Both vectors belong to $R_{\mathcal O}$: their half-differences are constant modulo $\lambda$. But
$$
                        (v_1-v_2)/\lambda=(0,1,-1)
$$
lies in $M$ and not $R_{\mathcal O}$, since the half-difference has augmentation zero and is nonconstant modulo $\lambda$. The inclusion of the two vectors into the coefficient lattices of $B$ gives a homomorphism from the restriction of scalars of $E_{z_s}^\chi$ to $B$, factoring through the root-lattice variety. Prime-to-three factors in realizing it globally are harmless and can be chosen equal for both signs. This agrees with the cyclic permutation and scalar eigencharacters; over the base field the two vectors are conjugate under external conjugation and the internal negative conjugation with the extra $\chi$ twist of $B$.

The class of the binary flex torsor is $c\in H^1(k,\epsilon)$. The points on $C_{z_s}$ give points $P_1\in E_{z_s}(K)$ whose connecting classes for $\lambda:E_{z_s}^\chi\to E_{z_s}$ are $c$ after the identification over $K$, up to a common unit. Indeed the affine discrepancy of a binary flex is $c$ and all binary flex differences are the uniformizer kernel. Trivializing the quadratic twist over $K$ exchanges the two uniformizer arrows up to sign. Take the conjugate point $P_2$ for the other character. Its connecting class is $-c$ under the same geometric identification because the descending kernel on this arrow is $\epsilon\chi$. The normalization of the common scalar uses the same binary axes throughout.

Choose $\lambda$-divisions $Q_1,Q_2$ over $\bar k$ with opposite connecting **cocycles** on $G_K$ by adjusting torsion. Then $Y_s=v_1Q_1+v_2Q_2$ is $K$-rational in $B$ since $v_1-v_2\in\lambda M$. In the root-lattice variety its discrepancy is precisely $(v_1-v_2)c$, a nonzero multiple of $c$ on the radical isogeny kernel by the lattice calculation. Taking the average of the two conjugates descends this point to $k$ after clearing the factor two. The projection to $c$ remains nonzero: the radical kernel descends with character $\epsilon$ and $c$ comes from $k$. This proves positive rank in each nonfixed orbit, by independence of the sign. The ordinary companion has a point as well.

For additional precision the residual class of $Y_s$ on $M[\lambda]$ lies, over $K$, in the span of $v_2$ and $(v_1-v_2)/\lambda$: the point belongs to the subvariety whose saturated lattice consists of $(q_1 v_1+q_2v_2)/\lambda$ with $q_1+q_2=0\bmod\lambda$. Indeed these are precisely the integral vectors in that signed triple which have sum zero. The first generator reduces to a constant middle vector; the second has middle part $(0,1,-1)/2$ and opposite radical coefficients for the two signs. This also proves vanishing of the first Fourier moment. Combining the two signed points with opposite coefficients therefore leaves the common radical and a constant middle vector only. The residual span is defined over $k$ and restriction to $K$ is injective. The construction gives no reason, however, that the required twist of the marked surface has index prime to three.