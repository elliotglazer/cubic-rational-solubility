# A small simultaneous-twist model for a cyclic trace form of a Fermat surface

Research note, 21 December 2026. This is a geometric reduction, not a solution of the last arithmetic step.

Let $L/k$ be cyclic cubic with generator $\sigma$, $\zeta_3\notin k$, and take
$$
X:\quad F(x)+bT^3=0,\qquad F(x)=\operatorname{Tr}_{L/k}(a x^3),\qquad a\in L^\times,\quad b\in k^\times.
$$
Let $C\subset\mathbf P(L)$ be the smooth plane cubic $F=0$. Over the algebraic closure this is a Fermat cubic, so $E=\operatorname{Jac}C$ has $j=0$ and an order-three endomorphism $\rho$ with $1+\rho+\rho^2=0$. Galois acts on $\rho$ through the mod-three cyclotomic sign $\chi$. The canonical action of $E$ on its torsor $C$ needs no choice of origin. Write $\pi=1-\rho$.

## 1. A moving collinear triple

Choose a general $k$-line in $\mathbf P(L)$ with intersection $Q_0,Q_1,Q_2$ on $C$. We may require the splitting field of the three points to have group $S_3$ disjoint from $k(\zeta_3)$ by Hilbert irreducibility. Indeed the ordered triple cover of the dual plane is geometrically irreducible: two general points of $C$ determine the third by their line. The generic field therefore has full geometric group $S_3$. All proper geometric exceptional sets below can be avoided. If $X$ has local points, at any desired finite set of places take a line whose section with the $T$-coordinate adjoined is smooth and has a local point. A general local point of $X$ has $T\ne0$ and a general line through its projection meets $C$ transversely. Solubility of this smooth section is open in the local topology, so Hilbert irreducibility with weak approximation allows these conditions.

Replace $k$ by its quadratic extension cutting out $\chi\epsilon$ where $\epsilon$ is the sign of the chosen triple. This extension does not contain $\zeta_3$ and is disjoint from $L$. A point over the extension descends by a secant. Continue to use $k,L$ for the extended fields. Now $\epsilon=\chi$. The binary form on the line can be written
$$
g(Y,Z)=rY^3+s Z^3,\qquad g(Y,Z)=F(\Phi_0(Y,Z)),
$$
for a $k$-linear inclusion $\Phi_0:k^2\to L$. Indeed the Hessian roots of a separable binary cubic split exactly when $-3$ times the discriminant is a square, and their directions diagonalize the form. Label the projective roots $R_i$ of $g$ so that $\Phi_0R_i=Q_i$. A Galois element $h$ sends $i$ to $\chi(h)i+\nu(h)$, with $\nu$ a Kummer cocycle (the root torsor).

Define the elliptic twist $D$ of $E$ with underlying geometric points of $E$ and action $h_D(U)=\rho^{-\nu(h)} h_E(U)$. Then
$$
P_i(U)=Q_i+\rho^i U
$$
is a Galois-compatible ordered family: $hP_i(U)=P_{h i}(h_D U)$. The three points stay collinear, since their sum in the degree-three Picard torsor stays equal to the hyperplane class. They are distinct away from a finite set. The unique projectivity sending the ordered $R_i$ to the ordered $P_i(U)$ on their line is defined over $k(D)$. Represent it by a matrix $\Phi_U$ of size $3$ by $2$. Then
$$
F(\Phi_U(Y,Z))=\lambda(U)\, g(Y,Z),\qquad \lambda\in k(D)^\times .
$$
Changing the matrix by a scalar multiplies $\lambda$ by a cube. One can match $\Phi_0$ at $U=0$ and thus $\lambda(0)=1$ locally.

For $t\in k^\times/k^{\times3}$ define
$$
B_t:\ t g(Y,Z)+bT^3=0,\qquad
A_t:\ z^3=\lambda(U)/t\quad\text{over }D,
$$
taking the smooth projective model. If $B_t$ has a point and $A_t$ has a zero-cycle of degree prime to three, then $X$ has a point. Indeed move away from the finite exceptional locus on the two curves using Riemann–Roch. Over the points of the cycle take $x=\Phi_U(Y,Z)/z$. This gives a cycle of the same degree on $X$. Apply the [cubic surface degree theorem](https://arxiv.org/abs/2609.15930) and then quadratic descent. This is only a sufficient construction for this particular line.

At the initial twist $t=1$, $A_1$ contains a $k$-point over $U=0$. At the finitely many specified local places $B_1$ has points. New local places still require analysis. If the reference line is chosen to have $B_1$ soluble everywhere, the initial local data are simultaneous. One cannot deduce that stronger choice solely from the preceding weak approximation.

## 2. Explicit branch calculation

Over the algebraic closure fix a flex origin $O$ on $C$. Write $Q_i=O+\rho^i u+\rho^{-i}v$. Such $u,v$ exist since the two-by-two matrix defining $Q_0,Q_1$ has determinant $\rho^{-1}-\rho$, an isogeny. The hyperplane condition then gives $Q_2$. Set $S=U+u$, so $P_i=O+\rho^i S+\rho^{-i}v$. The collision of $P_{i+1},P_{i-1}$ occurs along
$$
\Delta_i=\rho^i v+E[\pi].
$$
Each consists of three reduced points. Indeed subtraction gives an associate of $\pi$ applied to $S-\rho^iv$. The three cosets are pairwise disjoint unless $v\in E[3]$, a proper exceptional condition by varying $u,v$ independently before taking the line.

The rational projective matrix $[\Phi]$ extends from the smooth parameter curve to a morphism to the projective space of matrices. Put $M=[\Phi]^*\mathcal O(1)$. The entries of $\Phi$ are global sections of $M$. Evaluation at $R_i$ vanishes precisely on $\Delta_i$, simply at each point. To see this, at a collision of two of the three target points the matrix must have rank one. Its kernel is the remaining reference point, because the distinct third target cannot be the common image. The wedge of the evaluations at the two coalescing points vanishes simply by the étale difference calculation, and the same order holds for any two of the three reference vectors, as their wedges are constant nonzero multiples. This proves the assertion.

Consequently $M=P_i^*\mathcal O_C(1)\otimes\mathcal O_D(\Delta_i)$, of degree six. In the $S$ coordinate the first summand has divisor $3[-\rho^iv]$ and the second has point sum $3\rho^i v$. Hence $M$ is geometrically equivalent to $6[O]$. The scalar $\lambda$ interpreted as a section of $M^3$ has divisor
$$
2\sum_i\Delta_i .
$$
Indeed it vanishes to order at least two at each collision: both nonzero evaluations move along $C$, so each first derivative is in the affine tangent plane of the common point. Every linear combination has the same property, giving zero first derivative of the cubic. The degree of $M^3$ is exactly 18. In particular $A_t$ is geometrically connected of genus ten by Riemann–Hurwitz.

Write $E$ geometrically as $y^2=x^3+d$ with $\rho$ scaling the first coordinate. Put $H(S)=y(\pi S)-y(\pi v)$. Its simple zeros are exactly the nine points of the three $\Delta_i$, and its poles have order three at the three points $E[\pi]$. Thus
$$
\lambda \equiv H^2\pmod{\bar k(D)^{\times3}} .
$$
More precisely for a rational frame of $M$ with divisor $M_0$ the divisor of $\lambda/H^2$ is $3(2\sum_{R\in E[\pi]}[R]-M_0)$. The class in parentheses vanishes by $M\sim6[O]$ and the point sum of the order-three subgroup. This proves the identity including the potential unramified defect. It is a geometric identity. No assertion that the indicated cube root or flex origin descends is implicit.

## 3. The small deck group and the elliptic and genus-two factors

Over $\bar k$ the curve $A_t$ has the same function field as the cover of the $Y=y(\pi S)$ line generated by
$$
(Y-d_1)^{1/3},\quad (Y-d_2)^{1/3},\quad (Y-e)^{1/3},
\qquad d_1^2=d,\quad d_2=-d_1,\quad e=y(\pi v).
$$
Indeed the curve of $\pi S$ is obtained by $X^3=(Y-d_1)(Y-d_2)$. The étale degree-three cover $S\mapsto\pi S$ is the adjoining of a cube root of $Y-d_1$: the divisor on the target is three times the difference of the nonzero fixed point $(0,d_1)$ and the origin, generating the kernel of the dual isogeny. The last cube root gives the geometric model of $A_t$. In particular this is a generalized Fermat cover of degree 27 of a line, with four branch points. It is a complete intersection of two diagonal cubics geometrically, by homogenizing the two linear relations among the four cubes.

The group over the curve of $\pi S$ has order nine and exponent three. One subgroup corresponds to the projection $A_t\to D$. The other three order-three subgroups are permuted through $L/k$. To see this intrinsically, over $L$ the coordinate action on the three geometric variables of $F$ by $\operatorname{diag}(1,\zeta_3,\zeta_3^2)$ preserves $F$. It acts on $C$ as a fixed-point-free order-three translation since its coordinate fixed points are not on $C$. Its generator $R$ lies in $E[\pi]$: in geometric Fermat coordinates an order-three automorphism with fixed points obtained by scaling one variable commutes with this translation and has linear part $\rho$ or $\rho^{-1}$. Thus $P_i(U+R)=P_i(U)+R$ for every $i$. Model the fibre of $A_t$ by the three representative matrices $\widetilde\Phi$ with $F(\widetilde\Phi)=t g$. The diagonal matrix acts on the left and lifts $U\mapsto U+R$. The other generator of the group is scalar multiplication of the matrix by $\zeta_3$. Galois permutes the three ambient coordinates cyclically and raises $\zeta_3$ to its cyclotomic power. The first lift therefore transforms to its cyclotomic power times a scalar determined by the cyclic coordinate permutation. The scalar generator transforms by its cyclotomic power alone. This proves the three remaining subgroups are a cyclic orbit defined over $L$ and identifies the group with that of the preceding geometric field description (the action on $\pi S$ is trivial and the nine lifts are distinct).

Each of the other three quotients has genus four. Over $\bar k$ its equations can be put in the form
$$
W^3=Y,\qquad X^3=(Y-a_1)(Y-a_2)
$$
after changing the coordinate on the line. Indeed over the curve of $\pi S$ each quotient adjoins a cube root of $(Y-e)(Y-d_1)^j$ for $j=0,1,2$. The four inertia vectors in the two Kummer coordinates, at $d_1,d_2,e,\infty$, are $(1,j),(1,0),(0,1),(1,-1-j)$. Exactly two of the first, second and fourth agree. Move the remaining one of those three to infinity, $e$ to zero, and subtract a multiple of the first Kummer coordinate from the second to make those two equal vectors $(1,0)$. This gives the claimed form. The four degree-three quotients on this genus-four model use $W,X,XW,X/W$, with genera $0,1,1,2$ respectively by counting the nonzero branch exponents. The first elliptic factor is the curve of $\pi S$.

It follows that the Jacobian of $A_t$ is isogenous geometrically to four elliptic curves of invariant zero and three genus-two Jacobians. For a direct dimension check, the thirteen order-three character lines of the full group of order 27 correspond to inertia exponent vectors on four letters summing to zero up to negation. Six have two nonzero entries (genus zero), four have three (genus one), and three have four (genus two). Their invariant differential subspaces are disjoint and exhaust dimension ten. The induced sum of pullbacks is an isogeny. This calculation does not justify passing a degree-one divisor through the isogeny in reverse: the pull-push degrees have powers of three. It also does not identify all factors over the ground field without further descent calculations.

## 4. A direct invariant check

On an arbitrary diagonalized line write $\Phi_0(Y,Z)=A Y+B Z$ with $A,B\in L^\times$ and let $z=A/B\notin k$. Writing $w=a B^3$, the mixed coefficients vanish precisely when $\operatorname{Tr}(wz)=\operatorname{Tr}(wz^2)=0$. Thus
$$
w z=\lambda_0(\sigma z-\sigma^2 z)
$$
for some scalar $\lambda_0\in k^\times$ by the two trace orthogonalities. The characteristic equation of $z$ gives $\operatorname{Tr}(w z^3)=(N z)\operatorname{Tr}w$. If $z_i$ denote its cyclic conjugates, then
$$
\sum_i(z_{i+1}-z_{i-1})/z_i
=-\frac{\prod_i(z_{i+1}-z_{i-1})}{N z}.
$$
Consequently $\operatorname{Tr}w=-N(w)/\lambda_0^2$ and $r/s=N z$. This sign can also be checked by the singularity of the matrix sending $z$ to $wz-\lambda_0(\sigma z-\sigma^2 z)$. Since signs are cubes, the scale modulo cubes is $[N(a)]-2[\lambda_0]$. This provides an explicit normalization, but the norm relation and the two trace conditions are genuine constraints.

**Unresolved step.** These computations reduce a sufficient construction to one simultaneous twist of a diagonal plane cubic and a cyclic cover of an elliptic curve with nine branch points of controlled configuration. They do not prove that such a twist exists, or that checking a finite collection of these choices suffices. The three conjugate genus-four quotients live over a cubic extension, and a zero-cycle there alone has no prime-to-three descent.

