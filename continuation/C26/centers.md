# Moving the projection center at the active poles

This refines C26/pair.md. Assume its hypotheses throughout. Let $\mathcal P_1$ be any set of active rational poles $p\ne3$ of $q$ with $p\equiv1\bmod9$. Thus $3\nmid v_p(q)<0$ in the sense that $v_p(q)<0$ is prime to three. Use the single local ground field of degree $d$ over $\mathbf Q_p$ and the further degree-$n$ concentration from §7 there.

**Claim.** All the conclusions of pair.md hold with both completions over every $p\in\mathcal P_1$ having normalized scalar class $-\alpha$, where $\alpha=[q]$. At any remaining active pole retain the earlier choice of one completion of class $-\alpha$ and the other of class zero. In particular the forced contribution from the class-zero poles in C10/twosign.md can be restricted to the rational primes $p\equiv4,7\bmod9$.

## 1. A local center at an active pole

Let $V\subset\mathbf P^3$ be the auxiliary surface of pair.md, $\Im(bY^3-X^3)=0$, with Eckardt point $A=(X,Y)=(1,0)$. At a place above an active pole both $D$ and $\zeta$ are in the completion, and the ordered coefficients $b,\bar b$ have classes $-\alpha,0$ after choosing the ordering. Absorb local cubes into the two $Y$ coordinates. Write the resulting equation in local coordinates $(x,w,y,z)$ as
$$
                b_0 y^3-x^3=z^3-w^3=T,\qquad
                v(b_0)=1\ \text{or}\ 2.
$$
Here $x,w$ are the two coordinates of $X$, and $v$ is integral. The reduction is a cone over the elliptic curve
$$
                     E:\quad x^3+z^3=w^3 .
$$
We use $B=(0:1:1)$ as origin on $E$ in the order $(x:w:z)$. The projection of $A$ is the nonzero three-torsion point $e=(1:1:0)$.

For any center $C\in V$ reducing in these coordinates to $(0,1,0,1)$, the desired local pair exists. Normalize $w_C=1$ and keep $x=x_C,w=1$ along a line through $C$, with
$$
           y=y_C+t,\qquad z=z_C+r t,\qquad r=b_0/(3z_C^2).
$$
After removing the known root and dividing by $b_0$, the quadratic in $t$ reduces to $t^2-1$. Thus the residual two points are distinct and rational. At each of them $y$ is a unit and $v(x^3)\ge3>v(b_0)$, so $[T]=[b_0]=-\alpha$. These are admissible by C10/stopping.md. The conditions persist on an open set of lines through that center.

## 2. The two tangent sections

We construct a single ground-field point $C$ satisfying these reductions at all selected places and arbitrarily close to $A$ at the finitely many other places used in pair.md. Use the following rational procedure. Pick a line through $A$, with residual points $Q,Q'$ over an étale quadratic algebra. In each tangent plane at these two points take the third intersection with a variable tangent line there, giving $R,R'$. Require tangent directions conjugate over the ground field, so that the third intersection $C$ on the line joining $R,R'$ is rational. We show that all the required local prescriptions can be attained with the first quadratic algebra split locally, hence the two tangent parameters independent locally.

At $p\in\mathcal P_1$ the nine-torsion on $E$ is rational over $\mathbf F_p$. Indeed all nine flexes are rational because $\zeta$ is rational there. Frobenius commutes with the order-three automorphism multiplying $x$ by $\zeta$ and fixing $B$. As in the Frobenius computation of rm.md, it is an Eisenstein integer of norm $p$, congruent to one modulo three. The local test $4p=i^2+2187j^2$ therefore makes it $a+c\sqrt{-3}$ with $a\equiv1\bmod3$ and $27\mid c$ over $\mathbf Z_3$, using the sign and conjugate of the generator $(i+27j\sqrt{-3})/2$. Since $p\equiv1\bmod9$, one has $a\equiv1\bmod9$. It follows that Frobenius acts trivially on the nine-torsion.

Choose $Q_0\in E(\mathbf F_p)$ with $3Q_0=e$. Write $Q'_0=-e-Q_0$. These are distinct points of order nine with all three coordinates nonzero, and
$$
                     -2Q'_0=-Q_0.
$$
On the cone take the two lifts of these residue points with $y=0$; the line through them and $A$ is in the plane $y=0$. Choose a local lift $Q\in V$ of the first residue point such that the tangent section at $Q$ has a split node. To do so choose $y$ arbitrarily small and nonzero with the square class making $b_0 x w y z$ a square, and lift the equation at the three unit coordinates by Hensel. Their unit square classes are fixed. The determinant of the Hessian has precisely this square class by the diagonal equation. It is the discriminant class of the tangent directions, since in a basis starting with the point and a transverse vector the Hessian determinant is minus a square times the binary Hessian determinant on the two tangent directions. We may perturb off all 27 lines while preserving these open conditions.

The residual point $Q'$ on $AQ$ reduces to the indicated lift of $Q'_0$ by distinctness of the intersections on the smooth plane cubic. In the split nodal tangent section at $Q$ one can obtain $R$ arbitrarily close to $Q$: vary a tangent direction toward either branch direction, where the third intersection is $Q$ and the line is not contained in the surface. At $Q'$ choose a tangent line reducing to the tangent of $E$ in the plane $y=0$. Lifting this direction uses only the linear tangent equation at a smooth reduction. Its third point $R'$ reduces to the lift of $-2Q'_0=-Q_0$ with $y=0$. The chord through $R,R'$ now reduces to the secant of $Q_0,-Q_0$ in that plane. Its third point has reduction $B$ with $y=0$, exactly the required reduction for $C$.

At all other prescribed local places we can make $C$ arbitrarily close to $A$. In the original coordinates take $X=1+sD$, and $Y$ a sufficiently small nonzero element of the ground completion. Solve
$$
                3s+D^2s^3=\Im(b)Y^3
$$
for $s$ near zero; $\Im(b)\ne0$. Then $Q=(X,Y)$ and $Q'=(-\bar X,Y)$ are distinct residual points of the same line through $A$. Both tangent sections have split nodes since their Hessian discriminants have square class $N(XY)$. Indeed in the diagonal coordinates the constant factor is $b\bar b=q^2$, and the two coordinate changes for $X,Y$ together have rational determinant over the completion. The fourth power from the equation scaling is also square there. Here $N(X)=1-D^2s^2$ is sufficiently near one, and $N(Y)=Y^2$. Perturb slightly if necessary to avoid all lines on the surface at either point. We may therefore take $R,R'$ arbitrarily close to $Q,Q'$, giving the asserted approximation to $A$.

These prescriptions are open. Choose the original line through $A$ globally by weak approximation in its direction space. Its residual points have a quadratic étale algebra split at all the specified places. Use weak approximation over that algebra for the tangent direction, independently on the two local factors. If the algebra is split globally this amounts to two independent global directions. The third point of the resulting chord gives the required $C$. At one ordinary place one may insist that it lie in any fixed Zariski open neighborhood of $A$ used below. No hypothesis of arbitrary weak approximation on a cubic surface is being used.

## 3. Retaining the support argument

For clarity take the auxiliary prime ensuring the final quadratic ramification in pair.md §4 among the places of approximation to $A$. Include also all previously specified old and optional places there. Split the two residual directions at that prime only for the construction of the center, not for the final quadratic prescription. Approximation of $C$ to $A$ preserves the originally prescribed open conditions on the residual pairs, including the nonsplit ramification condition. Indeed a line through $A$ deforms to one through $C$, and separable roots of a quadratic continue in their respective completions. Enlarge the original fixed old set, before constructing $C$, to make the ground ring of integers away from the set a PID, using further good primes with the same approximation to $A$. At such primes choose ordinary local unit pairs near $(X,Y)=(1,0)$ as in pair.md.

Write $F=\Im(bY^3-X^3)$ and $H=\Re(bY^3-X^3)$ as homogeneous cubics. Use a primitive vector for $C$ outside the fixed old set. Take a four-coordinate variable $a$ and intersect the line $a+zC$ with $V$. Write
$$
        F(a+zC)=A_1(a)z^2+A_2(a)z+A_3(a),\qquad
        G_C(a)=\operatorname{Res}_z(F(a+zC),H(a+zC))
$$
with fixed degrees two and three. As in (1) of pair.md, $G_C=A_1^3 TT'$. It is homogeneous of degree nine by scaling the direction. For generic $C$ in a Zariski open neighborhood of the Eckardt point, its geometric factors are the nine distinct linear forms defining the spans of $C$ with the nine lines of $F=H=0$. Indeed each span gives a zero of the resultant, and all claims of distinctness, nonzero degree, and coprimality with the leading coefficient $A_1$ and the quadratic discriminant are open in $C$ and hold at the Eckardt point by pair.md. These spans are permuted exactly as the nine lines. The stabilizer and ray argument of pair.md §1 and §4 therefore apply unchanged.

At a further prime of good residue characteristic, $A_1$ is nonzero on reduction by smoothness of the reduction of $C$. Also $G_C$ is not identically zero there even if $C$ lies on a boundary line in the reduction. Indeed the residual intersection points on a generic line through a smooth point are different from the center. A direction on which either residual point is on the boundary is contained in one of the finitely many spans with boundary lines, or gives the boundary line itself when the center lies on it. This is a proper set of directions. Since $A_1\ne0$ generically there is no common root at infinity of the polynomials in the resultant. Thus one may enlarge the old set again to include all primes of nonunit $H(C)$, prescribing a direction with $A_1G_C$ a unit by the degree-ten bound. This requires no new choice of the center. The two output values there are units. Use the same argument for the primitivity congruences on the global affine line in the four direction coordinates and the subsequent interpolation in pair.md §§3–4.

It remains to check unramifiedness at other places with $G_C$ a unit but $A_1$ not a unit. Use primitive local coordinates for the direction as in pair.md. A nonintegral residual root $z$ gives
$$
            H(a+zC)=z^3 H(C+a/z)
$$
of valuation divisible by three, since $H(C)$ is a unit. An integral root has unit output, because otherwise its reduction gives a common finite zero and the resultant is a nonunit. At the designated prime, $A_1$ and the quadratic discriminant are units by the same resultant exclusions as before. The original proof of exactly one ramified scalar place above that prime applies. Finally the modifications at the active poles are identical in both optional searches. Their local indices are zero by cyclotomic splitting and away from three. Thus the parity comparison is unchanged. This completes the refinement.

The choice of center above uses $3Q_0=e$. When $p\equiv4,7\bmod9$, the same Frobenius calculation gives $a\not\equiv1\bmod9$, $3\mid(a-1)$. No element of order nine on $E$ is rational over a residue extension of degree prime to three: Frobenius to that degree is still a nonidentity scalar congruent to one modulo three on the nine-torsion. Thus this specific construction of the center does not apply there. This is not an impossibility result for other center constructions or for marked lifts.

## 4. A residue invariant at the other poles

Suppose now $p\equiv4,7\bmod9$ is active, and work over a local extension of $\mathbf Q_p$ of degree prime to three. Let $\kappa$ be the residue field. In the local coordinates of §1 define
$$
     r: V(K)\longrightarrow E(\kappa)/3E(\kappa)
$$
by normalizing $(x,w,z)$ to have minimum valuation zero and reducing these coordinates. Indeed these three coordinates cannot all vanish on a point, and $b_0 y^3=x^3+z^3-w^3$ forces $v(y)\ge0$ since $v(b_0)=1$ or 2.

For three local intersection points with multiplicities on a line not contained in $V$, the three values of $r$ sum to zero. To prove this, take a primitive basis of the line over the valuation ring. If the projection of its reduced line to $(x,w,z)$ has rank two, the reduced binary cubic is the restriction to a line of the smooth plane cubic $E$. It is nonzero, and the reduced roots with their multiplicities are its intersection divisor by the primitive factorization of the binary cubic. Their sum is zero in the elliptic group. If the projection has rank one, all three points reduce to the same elliptic point, so the sum is zero modulo three. Rank zero is impossible by the dimension of the projection kernel.

In particular for any center made in §2 with the first quadratic algebra split locally, one has
$$
                       r(C)=-2r(A)=e\bmod 3E(\kappa).
$$
Indeed $r(Q)+r(Q')=-e$, the tangent outputs are $-2r(Q),-2r(Q')$, and their chord negates their sum.

Define the degree-three isogeny
$$
 f:E\longrightarrow E_*:\ y_E(y_E+1)=x_E^3,\qquad
       (x:w:z)\longmapsto (wz/x^2,-w^3/x^3).
$$
The three flexes with $x=0$ map to the origin. The map has degree three since the ordinate has three choices for $w/x$, with $z/x$ then specified by the abscissa; it is a group homomorphism since the origin maps to the origin. Both finite elliptic groups have three-primary subgroup exactly their full three-torsion by the Frobenius calculation (also valid for $E_*$). Thus the image on the quotients by three is the line of $f(e)=(0,-1)$, identified with $E_*[\lambda]$.

A branch with $[T]=-\alpha$ always has $x\equiv0$ on this normalization, since a unit $x$ gives $[T]=0$. Its value under $fr$ therefore vanishes. A pair with both nontrivial scalar classes is consequently impossible for any center satisfying the displayed residue constraint. With one trivial branch and one nontrivial branch, the good-axis point on the trivial branch has reduction modulo three **fixed** at $-f(e)$. Indeed the chord identity gives exactly this value of $fr$. On that branch the good-axis point in the normalized equation is
$$
                (wz/T^{2/3},\ w^3/T).
$$
If $x$ is a unit, choose the cube root of $T$ reducing to $-x$ to see the formula for $f$ on reduction. When $x$ is small, both $w,z$ are units and $v(T)>0$, giving reduction at infinity. Changing the cube root cannot affect the resulting class since the deck acts trivially on $E_*[\lambda]$. Thus the second good-axis reading of the marked point cannot be varied independently by this construction at an isolated trivial branch.

If both branches are trivial, retain the Eckardt center locally. The two residue classes on the good axis can be any pair in $E_*[\lambda]$ with sum $-f(e)$. In fact choose any residue point $Q_0$ with $f(Q_0)$ the prescribed class modulo three, avoiding flexes and the finitely many tangent or coincident exceptions for the chord with $A$. This is possible by the elliptic point count since each fibre in the quotient has $\#E(\kappa)/3$ points, while active primes satisfy $p\ge547$ by the representation condition. Lift $Q_0$ on the cone with $y=0$ by Hensel. The chord gives the other branch and both twists are units in the cube class of one. The residue conditions are open, so a sufficiently near approximation to the Eckardt center is equally good.

This obstruction is confined to centers and pairs obtained by the indicated secant and tangent operations. No assertion about the reductions of arbitrary rational points of $V$ is needed or established here.
