# The scalar (2,2) marking on a principally polarized Picard surface

Research note, 22 December 2026. These are partial results for the repeated character, not a resolution of arbitrary line groups. Use the conventions of paper/picardrestriction.tex with $\lambda=\zeta-\zeta^2$. Here the elementary lengths of the mixed lattice at $\lambda$ are $0,2,2$. Retain a unit vector $e_0$ orthogonal to the last two, scale the latter two by dividing by $\lambda$, and suppose the resulting local lattice is that of a **principally polarized** replacement $P$ over the base. At the other primes a self-dual enlargement is needed for this. For example if the homogeneous pair has scalar marking and the determinant of the polarization has even valuation at every inert prime, one can make the enlargement. Use one whole side at split primes. At an inert prime remove even lengths from the discriminant modules by middle powers. Two remaining odd lengths leave a Hermitian plane over the quadratic residue extension, in which one chooses an isotropic line. The homogeneous scalar action preserves the choices, so transport by the gluing anti-isometry gives the required isotropic groups. This argument requires scalar action over that base, also away from three.

## 1. The two independent Kummer equations

Suppose $H(e_0,e_0)\equiv-1\bmod\lambda$ and the projective action on the first kernel of $P$ is trivial. This is the case for (2,2) over a geometric scalar marking with positive sign on the unit quotient and principalization as above. Put $K$ for the unscaled mixed lattice, $K'$ for the scaled one. Over a positive monodromy group normalize the common scalar on the homogeneous factor away. The gluing then gives
\[
                   (R-1)K^\#\subset K.
\]
Writing $K=\OO e_0+\lambda F$ and $K'=\OO e_0+F$, this means that the block on $F$ is identity modulo $\lambda^2$ and the off-diagonal blocks are divisible by $\lambda$. This uses only the indicated two elementary lengths. In arithmetic applications a common elliptic action can likewise be divided out of the comparison operator. We retain only the conclusion that the first digit, modulo scalar, has **scalar compression** to $F/\lambda F$.

Over a complex function field use the ordered Picard coordinates $(x,y,0,1)$ of paper/picardrestriction.tex, with infinity the singleton. In the sum-zero four-space $V$ the form is minus the dot product, and we may choose
\[
 e=(1,1,-1,-1),\qquad u=(1,-1,0,0),\qquad v=(0,0,1,-1)
\]
as residual directions for $e_0$ and its perpendicular. Write $l_{ij}=[t_i-t_j]$ for the Kummer characters modulo cubes. By the braid calculation picardrestriction:first the first digit is a common nonzero multiple of the Laplacian with edge weights $l_{ij}$, up to a scalar. Its equal diagonal compressions on $u,v$ require $l_{12}=l_{34}$. Its off-diagonal compression is zero precisely for $l_{13}-l_{14}-l_{23}+l_{24}=0$. Thus
\[
                 a^3=x-y,\qquad b^3=\frac{x(y-1)}{y(x-1)}.       \tag{1}
\]
The remaining off-diagonal entries involving $e$ span the two Kummer characters
\[
                  p=[x/y],\qquad q=[x/(x-1)].                     \tag{2}
\]
More precisely $e,u$ gives $p$ up to a unit and $e,v$ gives $q$ up to a unit. This follows by substituting
$(l_{13},l_{14},l_{23},l_{24})=(R,R-q,R-p,R-p-q)$, $R=[x]$.

The Laplacian formula applies in the same way to the **arithmetic** representation over a field of characteristic zero containing $\zeta$ on which the ordered Picard model is defined. To see this without an arithmetic monodromy assertion, take $P_i=(t_i,0)$ on $Y^3=c\prod(T-t_i)$, and the ramification point $P_\infty$. Evaluate the functions $T-t_i$ on the classes $P_j-P_\infty$, using leading terms at their common divisors. Their divisors are $3(P_i-P_\infty)$. Each off-diagonal evaluation is $[t_j-t_i]$ plus a common column-independent term from the denominator at infinity. In local coordinate $s=T/Y$, $T=c^{-1}s^{-3}(1+\cdots)$, so the constant correction from the denominator is $[c]$. Every row sums to zero by the relation among the classes. On sum-zero combinations the matrix of common off-diagonal corrections, with diagonal entries determined by row sums, is scalar. The evaluations are the cup-product coordinates of division by three against these points under the Weil pairing. Indeed evaluation of a function with divisor $3D$ on a disjoint degree-zero divisor is the usual Tate pairing with $D$, by Weil reciprocity, and moving the first divisor gives the leading-term convention. Projection from the three-division cocycle to the $\lambda$-division cocycle uses $3=-\lambda^2$. Pairing against $P_i-P_\infty$ factors through this projection since the first kernel is maximal isotropic in $P[3]$. The resulting nondegenerate pairing on the first kernel is a scalar multiple of the reduced Hermitian form by the polarization formula, or by the same permutation symmetry on the universal ordered Picard model. Thus this matrix identifies the first digit up to nonzero scalar and additive scalar matrix. Scalar twists do not alter (1) or (2).

For a repeated-character group, if the shift of a lift of the middle coordinate $e_0$ in the original five-dimensional residual representation has image line $Z\subset D$, then $(p,q)$ spans a single character line. Indeed the off-diagonal block from $e_0$ to $F$ in $K'$ is $\lambda$ times the residual movement of $e_0$ into $D$ in $K$. The gluing on the normalized two-planes identifies $D$ with $F/\lambda F$ with reversed form, namely the reduction of the homogeneous form divided by three on $D$ and the displayed form on $F$. This follows directly by taking representatives of the two discriminant groups with denominator $\lambda^2$ and multiplying the discriminant congruence by three. Thus, when the normalized norm of the line $Z$ is $-1$, its image in $F/\lambda F$ is one of the two coordinate directions. After permuting the pairs this gives $p=0$. When that norm is $1$ the line has both coordinates nonzero, so $p=q$ or $p=-q$. For $H_3$ neither extra assumption follows.

## 2. The surface defined by (1)

A smooth model of the degree-nine cover (1) is of general type. Use the blowup $Y$ of the four triple points of the arrangement of six lines $X-Y, X, X-Z, Y, Y-Z, Z=0$ in the plane; $x=X/Z$, $y=Y/Z$. Write $D_{ij}$ for the edges of the boundary divisor on the moduli of five points: for the six lines take the labels $12,13,14,23,24,34$ respectively. The four exceptional divisors $D_{i5}$ belong to the triples omitting $i$. Incidences are precisely disjoint pairs of labels. In the indicated order the two inertia coordinates are
\[
         (1,0),\ (0,1),\ (0,-1),\ (0,-1),\ (0,1),\ (-1,0).
\]
Use the sum of the three incident vectors for each exceptional divisor. In particular every boundary component ramifies. The generators at a crossing are independent except at
\[
 \begin{array}{c|l}
      \text{opposite}& 12|34\\
      \text{equal}&13|24,\ 14|23,\ 12|35,\ 12|45,\ 34|15,\ 34|25 .
 \end{array}                                                       \tag{3}
\]
The normalization has three singular points over each dependent crossing. Locally take cube roots of both parameters and quotient by the kernel of the two inertia vectors. The equal case gives a cyclic $A_2$ singularity, hence zero discrepancy. The opposite case gives the scalar quotient, resolved by one curve of square $-3$, discrepancy $-1/3$. As in picardrestriction:type the canonical divisor before resolution is the pullback of $-K_Y/3$. Its square is five; the three scalar quotients cost one in total. Thus the resolution has canonical square four and the canonical class meets the pullback ample class positively, proving the assertion by Riemann--Roch and duality.

This statement concerns the indicated cover. To use weak Bombieri--Lang on a fixed arithmetic model, one must ensure the markings lift over a **fixed number field**, not merely that their degrees are bounded.

## 3. A strict degree inequality for moving curves

Let $B$ be smooth projective connected over $\C$, with the above marked data nonconstant and geometrically simple as an Eisenstein abelian variety. Map $B$ to $Y$ by properness. Let $d$ be the degree pulled back from the plane, $m$ the total multiplicity of the four exceptional curves (cusps), and $c$ the number of points mapping to the cusps. Count by $e'$ the number of points away from cusps where some one of the six boundary line orders is nonzero modulo three. Then
\[
                     2d<3(2g(B)-2+c)+2e'.                          \tag{4}
\]

For details, the one-dimensional Hodge line of the Picard variation is generated by $dT/Y$ on the affine ordered model. At the finite branch points this form is holomorphic and at infinity it is nonvanishing. The Hodge norm squared is a constant times
\[
              \int_{\C} \prod_i|T-t_i|^{-2/3}\,dA(T).
\]
Under a simultaneous scaling of the four points by $a$ it acquires the factor $|a|^{-2/3}$. In a local frame for the plane map choose a triple $(X,Y,Z)$ of holomorphic functions without common zero, so the four entries are $(X,Y,0,Z)$. The displayed integral is bounded above and below by positive constants near a single or disjoint double collision. This follows by scaling a disk of radius twice the separation near each pair; outside that disk use the integrable majorant of radial exponent $4/3$. At a triple collision its growth is at most logarithmic in the inverse local parameter, with a positive lower bound. Indeed scale a disk containing the three colliding points by twice their diameter. In that disk at least two scaled points stay separated, so the double-collision bound applies. On the outer annulus the radial exponent is two. All nonidentically zero separations along the curve have finite orders. Consequently the degree of the Hodge metric is $d/3$, with no point masses. More explicitly, on the punctured curve the logarithm of the norm is superharmonic; its growth estimate extends its negative as a subharmonic potential with zero Lelong number. The homogeneous transformation rule of the cubed metric computes the total first Chern mass.

The map to the ball of negative lines has pullback area $4\pi d/3$ in curvature $-1$, by the usual potential $-2\log\|dT/Y\|^2$ and $d^c=i(\bar\partial-\partial)/2$. At a finite line collision the local projective monodromy has order dividing three by the two-point calculation in picardrestriction:first (products of the commuting rotations at disjoint collisions). On a finite cover from a torsion-free congruence subgroup the map fills these punctures. The cover can be obtained in the projective action on integral endomorphisms by level at least three. Only the cusps stay deleted. Schwarz--Pick, Gauss--Bonnet and Riemann--Hurwitz give the weak version of (4).

Equality for a nonconstant map would force a complex geodesic. Then the monodromy preserves the plane of signature $(1,1)$ and its unitary perpendicular. The induced group on the plane projectivization is a finite-area Fuchsian group, because equality makes the universal-cover map an isometry onto the geodesic. The commutator subgroup fixes exactly the perpendicular line: the commutator has no fixed vector in the plane, since a nonelementary Fuchsian group has nonelementary commutator, and is trivial on the line. Thus this line is defined over the Eisenstein field by the simultaneous kernels of rational matrices. It is a sub-Hodge structure throughout the family, since it is orthogonal to the varying negative line. It gives a proper Eisenstein elliptic subvariety, contradicting geometric simplicity. One can pass from a fibrewise statement here to the geometric generic one by the polarized Hom scheme for the fixed equianharmonic elliptic curve with the induced fixed polarization degree. Its image is constructible and contains the entire open complex curve. This proves strictness.

## 4. The vanishing coordinate case

Suppose $p=0$, equivalently $[x/y]=[(x-1)/(y-1)]=0$. Then a geometrically Eisenstein-simple nonconstant family on (1) has $g(B)\ge2$.

At any point of $B$ the orders of the two local boundary parameters, reduced modulo three, have to give zero in the two inertia coordinates. Thus outside the crossings (3) all orders are multiples of three. At the two corners $13|24$ and $14|23$, one of $x,y$ has nonzero order when the orders are exceptional, and the other has order zero. The condition $p=0$ excludes this. At $34|15$ and $34|25$ one of $x,y$ has a pole of strictly larger order than the other. The larger pole order is divisible by three by $a^3=x-y$, and their difference is divisible by three by $p=0$, so all orders are divisible by three there as well.

The only remaining possibilities are $12|34$, $12|35$, $12|45$. The two opposite boundary lines $D_{12},D_{34}$ together have degree $2d-m$ after pullback, since exactly one of them passes through each of the four blown-up points. At $12|34$ with nonzero orders they together cost at least two of that degree. Every cusp point contributes at least three to $m$ unless it is at $12|35$ or $12|45$ with exceptional orders. There the cusp order and the $D_{12}$ order add to a multiple of three, hence at least three. Consequently
\[
                         2d=m+(2d-m)\ge3c+2e'.
\]
This contradicts (4) when $g(B)\le1$. Interchanging the two finite pairs gives the same result when $q=0$.

The other line direction, $p=\pm q$, still allows one crossing from $13|24,14|23$ as well as $12|34$. The full $H_3$ case also allows the four cusp crossings. Thus the preceding budget by itself does not establish the general case.
