# Three nodal sections in the nonradical case of determinant 6 and degree 9

Retain the assumptions of `contact.md`. We now assume that $\delta$ is nontrivial on the positive group, which includes the varying-sign question. Use only the first three paragraphs of §1 of that note and its fixed-label fibration argument. The quadratic contact-grid coordinates, Gale comparisons and Weil pairing are unnecessary here. We write $q:Q\to X$ for the asymptotic-direction double cover of the paper and $p:\widehat{\mathcal F}\to Q$ for the deck quotient on the blowup at the 27 fixed lines.

**Conclusion.** Besides the distinguished smooth rationally defined section there is a Galois orbit of three nodal plane sections, each defined over a pure cubic field of the singleton ratio. For each plane there are coordinates over the algebraic closure, with that plane $w=0$, in which the equation is
$$
 \boxed{\
 x^3+y^3+3xyz+3w(Ax^2+B y^2-z^2)
      +4w^2(Bx+Ay)+(8/3)w^2 z+M w^3=0 .\ }
 \tag{1}
$$
These are necessary conditions, with no rational normal form claimed. In particular the field of the three planes is not a prime-to-three transfer field.

## 1. The norm-four maps

Let $f$ have norm three and reduce to z, and $f'$ be the norm-nine singleton. Normalize $f'$ to have the same reduction and put
$$
                           y_j=(f'-\zeta^j f)/\lambda
                              \qquad(j\in\mathbf F_3).
$$
Use these vectors also for their adjoint maps on $\mathcal F$, based at $\ell_{12}(0,0)$ as in `contact.md`. Each has norm four and reduction $b e_3+a_j z$, with $b\ne0$ independent of j and the $a_j$ all distinct. Consequently its zero fibre $F_j$ contains fifteen fixed lines. Nine have labels from the entire 12-grid. The other six have the form
$$
                   \ell_{23}(a,c_j),\qquad \ell_{31}(c_j,b')
                      \quad(a,b'\in\mathbf F_3).
$$
For clarity the selected third-coordinate value is the same in both positions. Pairing with $b e_3+a_j z$ measures only the third-coordinate label on each of the two outside grids. For each tritangent triple
$\ell_{12}(b',a),\ell_{23}(a,c),\ell_{31}(c,b')$
the three target values sum to zero since a tritangent sum is the plane class and three copies of the based line have the same image. Thus the two outside targets are opposites. The $c_j$ run once through all three values.

The positive action takes $y_j$ to unit multiples of the three $y_i$, transitively by the nonzero character ratio, and preserves the 12-grid. Conjugation may also invert $\zeta$, so the full group still permutes the three zero fibres. Changing the base line within the 12-grid produces no translation. The action is the affine action on the third-coordinate labels c, with sign $\chi$ and cyclic character on the positive group equal up to sign to the singleton ratio. Thus a field fixing a single fibre is isomorphic to $\mathbf Q(\sqrt[3]{d})$ in the notation of `nonradical.md`. More precisely the stabilizer's fixed field is this pure cubic up to embedding. Indeed the two affine permutation actions agree on the positive group after relabelling and differ at most by a coboundary since $H^1(C_2,\mathbf F_3^\chi)=0$.

Each $F_j$ is smooth at the fifteen fixed lines. On the nine labels from the 12-grid this follows by intersecting with the distinguished smooth fibre F of f. The two have no common component since the restriction of $y_j$ to F has degree nine by `axisquotient:gram`. Thus all nine intersections are simple and exhaust the degree. At the remaining six labels, a singularity would put the corresponding branch line in the differential hyperplane of $y_j$. The rotations $(a,-a,0)$ fix the axis and send each such line to a triple of pairwise skew lines. This is impossible in a plane section. This uses the same tangent bundle identification as `fano-hecke-three.md` §3.

## 2. The degree-three image must be a plane section

Let $p^*D_j=\widehat F_j$ on the blowup, and $C_j=q_*D_j$. The fixed lines give simple intersections with the exceptional curves. The adjunction computation of `fano-hecke-three.md` §3 gives
$$
              K_{\mathcal F} F_j=24,\qquad
              H_X C_j=(24-15)/3=3 .
$$
There are no line components in the image. Indeed the exceptional curve $E_L$ on Q over a line L has self-intersection $-3$ and maps isomorphically to L. Its intersection with $D_j$ is zero or one. If L were in the image, then the preimage other than $E_L$ would occur in $D_j$, since strict transforms have no exceptional component. This component has intersection $-1-(-3)=2$ with $E_L$, impossible. Here q is finite since there are no Eckardts. This is precisely the no-line argument in `fano-gale-transverse.md` §5. It proves that $C_j$ and $D_j$ are integral and the map between them birational.

We compute the class of $C_j$ without assuming Picard rank one over the cubic field. By rotations $(a,-a,0)$ any line of the 12-grid has an orbit of three forming a tritangent plane. Therefore $C_j$ intersects each such line with number one. The same rotations are transitive on each triple $\ell_{23}(a,c)$ or $\ell_{31}(c,b')$ for fixed c. There exists a positive element with $\delta=-1$ which interchanges the two triples for every c. Indeed by `repeatedmixed:group` and the signed permutation action this element interchanges positions 1,2 and translates the c-index. Correct the translation by a rotation in A. It then fixes every $F_j$ since the $c_j$ are distinct. The two triples therefore have equal intersection numbers with $C_j$. Using the tritangent relation with a line of the 12-grid, both numbers must be one. Since the lines generate the geometric Picard lattice, $C_j$ is a plane section.

The canonical formula gives
$$
       D_j^2=-15/3=-5,\qquad K_Q D_j=(24+15-30)/3=3 .
$$
Hence $D_j$ has arithmetic genus zero and is smooth rational geometrically. Its image $C_j$ is an integral singular plane cubic with normalization $D_j$. The three planes are distinct. Indeed two different $D_j$'s cannot map to the same plane section because they each meet $E_L$ once for any label L from the 12-grid, whereas $q^*H_X E_L=1$. The $D_j$'s themselves differ by their outside fixed labels.

## 3. The Hessian calculation

Each $C_j$ has a section of the asymptotic-direction double cover over its normalization. Equivalently the determinant of the four-variable Hessian of the equation is a square there, up to a nonzero constant. To see the criterion, choose at a smooth point of X an affine tangent basis, the radial vector and a transverse vector. The radial vector pairs to zero with the tangent plane by Euler's identity, and its pairing with the transverse vector is nonzero. The determinant is thus the determinant on the two tangent directions times the negative square of this last pairing. A chosen isotropic direction makes the negative tangent determinant a square. All this is over the rational function field of the normalization. Consequently pulling back by a polynomial parametrization gives a polynomial square over the algebraic closure.

A cuspidal section is impossible. Such a plane model has coordinates in which the surface equation is
$$
         -x^3+y^2 z+w(z^2+a xz)+w^2(l x+m y+n z)+M w^3=0 .
$$
Here the coefficient of $wz^2$ is nonzero by smoothness, and adding multiples of w to the plane coordinates removes the other quadratic terms. At $(t^2,t^3,1,0)$ the Hessian determinant divided by four is
$$
 t^2\big(12+12a t^2+4a^2t^4+12n t^6+12l t^8+12m t^9\big).
$$
Thus $m=0$ by even degree. The involution $y\mapsto-y$ then gives an Eckardt point, impossible.

At a node take the plane model $x^3+y^3+3xyz=0$, with node at $[0:0:1]$, and write the surface as
$$
     x^3+y^3+3xyz+3w(Ax^2+B y^2-z^2)
                                +3w^2 L+M w^3=0 ,
$$
with L linear in $x,y,z$. This uses smoothness at the node and translation of the three plane coordinates by multiples of w to remove the $xz,yz,xy$ terms from the coefficient of w. Parametrize the section by $(x,y,z)=(3t,3t^2,-1-t^3)$. The determinant of the Hessian matrix divided entrywise by three, then divided by four, equals
$$
  (Ax^2-B y^2)^2+z^4-4xyz^2+2Axz(xz-2y^2)
                              +2B yz(yz-2x^2)+4Lxyz .
 \tag{2}
$$
At the node this expression is one. The two points $t=0,\infty$ of the normalization lie on opposite sheets, because $D_j\subset Q$ is the normalization and these are distinct points. Thus a square root of (2), normalized to constant term one, has leading coefficient $-1$. Here the values of the square root distinguish the sheets even in the nodal limit. Indeed the Hessian determinant is a section of $\mathcal O_X(4)$ and the asymptotic discriminant is a section of $(\det T_X^\vee)^2\otimes\mathcal O_X(6)=\mathcal O_X(4)$. Euler's identity above identifies the two up to one scalar, and the chosen normalization has the same plane coordinates at the two ends in the homogeneous parametrization.

Comparison through order two at both ends shows that the square root has the form
$$
                      1+9At^2+b t^3-9B t^4-t^6 .
$$
At the three values $t^3=-1$ its square must equal $81(At^2+Bt)^2$ by (2). Hence $b=0$, for otherwise the quadratic $b-18(At^2+Bt)$ would vanish at three distinct roots. Subtracting the terms of (2) preceding $4Lxyz$ from the resulting square gives
$$
       t^3(1+t^3)\big(32(1+t^3)-144B t-144A t^2\big).
$$
It follows that $L=4(Bx+Ay)/3+8z/9$, exactly (1).

**Scope.** The three nodal planes and their singular points descend separately to the cubic fields stated in §1. In particular there are three distinguished points on X, conjugate over $\mathbf Q$. The argument does not produce a rational point. It is important that the involution exchanging the outside triples in §2 is positive; that is why the extra hypothesis on $\delta$ was retained.

**Checks.** `check_nodal.py` and `nodal.log` verify the Hessian expressions and the forced square as exact polynomial identities.
