# A lower uniform degree for the labelled substitution

This is an alternative to the first construction of §5 in moving.tex. Keep the disjoint preliminary quadratic field F splitting the parameter conic and its coordinate z, with endpoints $\lambda,\bar\lambda$ finite and every geometric branch target finite. Retain the homogeneous Hesse coefficients $A_z,B_z,D_z,J_z$ of degrees at most $3,3,6,4$.

## A one-dimensional family

Put $P(X)=X^3-D$, $q(j)=(j-\lambda)(j-\bar\lambda)$, and take general quadratics $F_2,G_2$ over F. The rational map in source variable X is given by
$$
 F_j(X)=jP(X)+q(j)X F_2(X),\qquad
 G_j(X)=P(X)+q(j)X G_2(X).
$$
At $X=0$ the parameter is j. At each endpoint the pair is proportional with simple common cubic P. This gives the identity labelling over the residue field of the endpoint.

**Joint geometric group.** For a branch target c, the inverse cubic is obtained by pulling back the degree-three map
$$
              X\longmapsto X(F_2-cG_2)/P
$$
by $j\mapsto(c-j)/q(j)$, which has degree two. The first map is generically simply branched with four distinct branch values. To witness this, $X/P$ has derivative $-(2X^3+D)/P^2$, three distinct finite critical points with distinct nonzero images, and a simple critical point at infinity with image zero. The degree-two map is unbranched over zero and infinity, and scaling $X/P$ avoids either of its other critical values. A general choice therefore has disjoint branch sets for the cubic and quadratic maps. The fibre product is integral by the coprime degrees, with simple ramification at eight distinct j-values and geometric group $S_3$.

For two targets $c\ne c'$, the two quadratics $F_2-cG_2$, $F_2-c'G_2$ vary independently. The branch locus on the j-line for either target avoids any prescribed individual j generically. Indeed the fibre of $X(F_2-cG_2)/P$ at any given value can be made simple, including zero by choosing the numerator with distinct roots and infinity by the denominator. Thus the 24 sets of eight branch points are pairwise disjoint generically. Their inertia transpositions together with surjectivity of each projection give the full product of symmetric groups.

**A transverse common root.** For the Kummer test in moving.tex §5 we also need a j-value away from the endpoints where $F_j,G_j$ have one simple common root $X_0$, all inverse cubics are separable of degree three, and the two roots collide transversely as j varies. These are nonempty open requirements on the incidence of such a pair $(j,X_0)$. Indeed fix $j\ne0$ off the endpoints and all targets and $X_0\ne0$ with $P(X_0)\ne0$. At that j the two cubics vary independently with fixed nonzero constant terms, and after imposing a root at $X_0$ the residual quadratics vary freely with fixed nonzero constants. Thus general choices give the stated separability and no other common root. Moreover
$$
        (\partial_j F_j,\partial_jG_j)(X_0)=
        P(X_0)(1-jq'/q,-q'/q)
$$
is nonzero and $(\partial_XF_j,\partial_XG_j)(X_0)$ can be chosen independent of it. The incidence therefore projects étale locally to the six-dimensional direction space. Its image contains a nonempty open, so the construction works simultaneously with the preceding requirements.

At this transverse root, each target has a single label going to $X_0$ and the labels are selectable independently on the joint splitting curve. The derivatives in j of two such roots are distinct, since
$$
              -\frac{\partial_jF_j-c\partial_jG_j}
                         {\partial_XF_j-c\partial_XG_j}
$$
is a nonconstant fractional linear transformation in c. Thus their difference vanishes simply. The same Jacobian gives a simple zero of $G_j$ at the colliding inverse root as j varies. These are precisely the valuations used to prove independence of the three monomials of moving.tex §5. They hold over algebraically closed constants.

## A three-section over the label curve

The curve of all twelve triangle labellings by the roots of P has degree $d=6^{12}$ over the j-line and is geometrically integral. Its smooth completion $\mathcal L$ has
$$
                   2g(\mathcal L)-2=-2d+96d/2=46d,
$$
since each of the 96 geometric branch values has inertia two acting freely on the labels.

Over the smooth j-parameters the adjusted torsor $w-\epsilon\rho$ at source zero is the Hesse equation of moving.tex §5 with z replaced by j. It has a specified point over the endpoint $\lambda$ and a conjugate point over $\bar\lambda$. Intersect its plane model with a general line whose three coefficients are polynomials of degree at most two in j, requiring it to pass through these two specified points. On the elliptic surface over the j-line this linear system has finite base locus, exactly these points on the smooth affine open. Its image has dimension two. For example away from the endpoints the subsystem $q(j)$ times all constant linear forms separates the plane coordinate. At a point with plane coordinate different from the two fixed points, another section can be chosen to have scalar value nonzero at one endpoint, and the ratio to the subsystem is then a nonconstant function of j for fixed plane coordinate. Equivalently the linear system is the projection of the Segre–Veronese system of bidegree $(2,1)$ from the secant of the two specified points. At a general point away from that secant the differential still distinguishes the base direction. If desired, directly check that on the tangent vector with plane coordinate fixed at j, a section $(j'-j)\ell_{j'}$ can have nonzero derivative, taking the linear family $\ell_{j'}$ through the two prescribed points with nonzero value at that plane coordinate. Hence the pulled-back systems on any of the finite normalizations over the j-line also have two-dimensional image and finite base locus on the smooth open.

Bertini irreducibility on these surfaces gives a geometrically integral three-section, still integral over the full joint inverse splitting curve extended by the three Kummer cube roots used for the independence test. A general line at each endpoint through its specified point is transverse there. The label curve is étale over the endpoints. The resulting smooth projective curve $\mathcal C$ over $\mathcal L$ therefore has degree $3d$ over the j-line, contains the desired degree-two point B, and preserves all the splitting and Kummer degrees generically. One can apply Bertini on the open over which every finite cover is étale. The base points for this open can be omitted and endpoint transversality imposed separately. This also avoids fixed boundary components of compactifications.

To bound the ramification of the three-section choose one nonzero line coefficient $a(j)$ and call the others $b(j),c(j)$. Parametrize the line by
$$
              (x_1,y_1,p_1)=(-b(j)Y-c(j)Z,a(j)Y,a(j)Z).
$$
The resulting binary cubic has coefficients of degree at most twelve in j, hence nonzero discriminant of degree at most 48. This detects all possible branching at finite j, since when $a(j)=0$ the binary cubic becomes a scalar times the cube of a linear form. The three-section over $\mathcal L$ can therefore branch over at most $49d$ points including infinity. Each contributes at most two. Thus
$$
                 2g(\mathcal C)-2\le3\cdot46d+98d=236d .
$$

## Integral control

At source zero the parameter is always j. Therefore it suffices to mark the inverse images of the 24 original branch points and infinity to ensure good reduction of the parameter and scalar data at zero off a fixed finite set. This costs degree at most $75d$. All other exceptional points of the finite covers and open charts can be excluded just at the Hilbert specialization itself. The same Riemann–Roch and Hilbert procedure as in moving.tex now works with
$$
                     m=156d+1,\qquad n=4m=624\cdot6^{12}+4.
$$
Indeed $2m-2-75d=237d>236d$, and m is prime to three. The total degree n includes the initial disjoint conic-splitting quadratic field.
