# Triple-root incidence for a cubic threefold

Working argument, 21 December 2026. This concerns one geometric input for the varying-vertex analogue of [senary-quadric.md](senary-quadric.md). Work over an algebraically closed field of characteristic zero. We can use complex geometry by descent to a finitely generated field. Write \(F(v)=B(v,v,v)\), \(D_v=B(v,v,-)\), \(B_v=B(v,-,-)\), and \(X=(F=0)\subset\mathbf P(V)=\mathbf P^4\). Assume \(X\) is smooth and \(F\) is not a direct sum of nonzero cubics in disjoint groups of variables over the geometric field (Thom–Sebastiani type, abbreviated TS).

For vertices \(x\) with \(F(x)\det B_x\ne0\) put \(Q_x=\{B_x=0\}\subset\mathbf P(\ker D_x)\). The triple-root locus consists of \(x\), a line \(\mathbf P W\) on \(Q_x\), and \(y\in\mathbf P W\) such that \(F|_W\) is a nonzero cube vanishing at \(y\). For any vector \(w\) complementary to \(y\) in \(W\), the class of \(F(w)/F(x)\) modulo cubes is independent of choices.

**Claim.** Some three-dimensional component of the incidence is generically smooth of the expected dimension and has noncube \(F(w)/F(x)\) in its function field. At its generic point the two parameters of the depressed binary cubic vary independently, and the component projects onto a divisor in the vertex space. We distinguish these claims from assertions on the whole compactified ordering space.

## 1. There is no rank-three curve on \(X\)

The polar map \(y\mapsto D_y\) is finite since \(X\) is smooth. Its differential on \(X\) at rank \(r\) has rank \(r-2\), by restricting to \(\ker D_y\) and passing to the projective quotients. Separability bounds each rank stratum on \(X\) by \(r-2\). In particular the rank-two points on \(X\) are isolated and there are no lower ranks there.

By [Bricalli–Favale–Pirola, Theorem A and §2](https://arxiv.org/abs/2406.12024) the ambient locus of rank at most three has dimension one in our non-TS case. Suppose an integral curve of it lies in \(X\). On its normalization \(C\) let \(d=\deg\mathcal O_C(1)>0\). Let \(K\subset V\otimes\mathcal O_C\) be the generic kernel of \(B_y\), a rank-two bundle extended by saturation. Write \(h=\deg\det K^*\ge0\). The complementary form on \(V/K\) is generically nonsingular, with determinant divisor \(Z\) of degree \(3d-2h\), so \(h\le3d/2\).

Along \(C\) the derivative of the form on its chosen kernel is
\[
 T_{\mathbf P^4}|_C\longrightarrow \operatorname{Sym}^2 K^*(1),\qquad
 \dot y\mapsto B(\dot y,-,-)|_K .
\]
The image from \(T_X\) has rank at most two generically by differentiating along the curve, thus everywhere. It is a base-point-free pencil on every \(\mathbf P K\). Indeed a common zero \(k\) would give \(D_k\) proportional to \(D_y\), impossible since \(B_y(k,-)=0\) would make some \(y+\lambda k\) singular. This works even at the rank-two points where \(K\) is a chosen two-subspace of the larger kernel. A single quadratic has a zero on a projective line, so the rank is exactly two.

Write this image as \(Q(1)\) and set \(M=\operatorname{Sym}^2 K^*/Q\). A base-point-free pencil of binary quadrics has nonsingular determinant form on its two parameters, since a tangent line to the conic of squares consists of quadrics with a common linear factor. The discriminant on \(Q\) therefore gives a nondegenerate pairing with values in \((\det K^*)^2\), so \(\deg Q=2h\) and \(\deg M=h\).

Here is the higher-order calculation including curves meeting rank-two points. Over the generic point of \(C\) take a local parameter \(u\) transverse to \(X\) using a local equation of \(F\), and a smooth parameter along \(C\). The three rank conditions in the ambient four-space are the entries of the two-by-two Schur complement for the nonsingular complementary three-by-three block. Two of these equations solve for the two remaining coordinates by the pencil calculation on \(X\). The third must have finite positive order \(m\) in \(u\) after substitution, since the ambient rank locus has dimension one. Equivalently in the completed local ring at the generic curve point the first two equations leave one formal parameter and the third generates an ideal \((u^m)\). Its leading term is a nonzero rational section of \(M(1-3m)\).

Indeed the obstruction takes values in \(\operatorname{Sym}^2 K^*(1)\) modulo \(Q(1)\), and changing the local equation of \(X\) contributes the \(m\)-th power of its conormal line \(\mathcal O_C(-3)\). Compare lifts to order \(m\) with the same transverse coordinate and curve parameter. Through order \(m-1\) the first two equations determine the lift uniquely and all three vanish. At order \(m\) changing the lift in \(T_X\) changes the coefficient by the pencil. Changes of the curve parameter inducing the identity on the curve substitute a series differing by \(O(u)\) in this leading coefficient. Changing the complementary block or basis makes the natural change of the restricted form on the kernel at the first nonzero order, by block Gaussian elimination.

At a point of \(Z\) the leading section has pole order at most \((m-1)\operatorname{ord}Z\). Work locally along the normalized curve with a frame of \(K\) and a complement. Use ambient coordinates varying the original point, with first coordinate \(u\) and two further directions in \(T_X\) whose kernel restrictions form a basis of \(Q(1)\) even at the special point. Keep the fourth coordinate fixed at its value on the moving curve. This gives power series with regular coefficients by the formal implicit function theorem in the ambient smooth spaces. At the starting point the blocks touching \(K\) are zero. A term of order \(j\ge2\) in the Schur complement costs at most \(j-1\) inverse complementary matrices, since the two off-diagonal blocks each have positive order. The first derivative is regular. Solving the two equations order by order divides only by a unit from the pencil. Inductively a product of \(j\) substituted terms of total order \(m\) costs at most \(m-j\) extra determinant inverses in addition to the \(j-1\) from the coefficient. This proves the pole bound including higher multiplicities in \(Z\).

The nonzero section would therefore exist in a line bundle of degree
\[
 h+(1-3m)d+(m-1)(3d-2h)=(3-2m)h-2d<0 .
\]
This contradiction proves the assertion.

## 2. The parabolic surface and the two planes

Put \(D=X\cap\{\det B_y=0\}\). At a rank-four point with kernel generated by \(k\), \(D_y,D_k\) are independent by the singular-vector argument. Thus \(D\) is smooth there with affine tangent \(\ker D_y\cap\ker D_k\). The complete intersection is connected and smooth outside finitely many points by §1, hence normal and integral. Also \(F(k)\ne0\) at general \(y\in D\), since otherwise the tangent direction \(k\) would contradict generic separability of the restricted finite Gauss map.

No line in \(X\) through such a general \(y\) has \(\dim B(E,E,-)<3\), writing \(E\) for the vector plane. The normal quadrics on a line are base-point-free, so in this exceptional case the Gauss map on it is double onto a line. These lines vary in at most one parameter. Indeed the locus in \(X\) with another Gauss preimage has dimension at most two by biduality, the second preimage costs no parameters by finiteness, and a general such pair determines the line. Subtract one parameter for the marked point. Therefore if such lines covered \(D\), a general one would be contained in it and the second point \(y'\) would be general in it. At the common Gauss image the affine annihilator of the image tangent is \(\langle y,k\rangle\), by applying \(B_y\) to \(\ker D_y\cap\ker D_k\). Hence \(y'\in\langle y,k\rangle\), excluded by \(F(y+\lambda k)=\lambda^3 F(k)\).

On \(R=\ker D_y/\langle y\rangle\) the form \(B_y\) has rank two. Its two null planes \(A\) meet in \(k\). The binary cubic \(G=F|_A\) is defined independently of lifts and is separable. Otherwise the repeated direction \(w\), distinct from \(k\), gives a line through \(y\) with \(D_w\) in the span of \(D_y,B(y,w,-)\). Indeed \(w\) is on just one line of the direction conic, and the differential of the restricted cubic vanishes on that line. This contradicts the preceding paragraph.

For a separable binary form the two Hessian axes are the distinct coordinate lines putting it into diagonal form over the geometric field. This is seen by carrying its three roots to the three cube roots of unity. Take an ordered pair \(x,w\) of axes. Lift \(x\) arbitrarily along \(y\) and put \(W=\langle y,w\rangle\). The null-plane conditions and \(D_x(w)=D_w(x)=0\) give \(\mathbf P W\subset Q_x\) when \(\det B_x\ne0\), and \(F|_W\) is the nonzero cube with coefficient \(F(w)\). Conversely a triple incidence forces \(x,w\) to be independent orthogonal isotropics modulo \(y\) in the ternary space \(R\), then the two axes of the induced binary form. In particular it forces \(\det B_y=0\).

Call a plane usable if \(k\) is neither of its axes. For such planes either ordering gives \(\det B_{x+\mu y}\ne0\) for general \(\mu\), since its coefficient of \(\mu^4\) is a nonzero multiple of \(D_k(x)\). At least one plane is usable. Otherwise on
\[
 L=(\ker D_y\cap\ker D_k)/\langle y\rangle
\]
the binary forms \(B_k,B_y\) are proportional, say \(B_k=cB_y\). Indeed the two isotropic directions for \(B_y\) are precisely the complementary axes in the two planes. Differentiating \(B_y(k,-)=0\) gives
\[
 d k\equiv-c\,d y\pmod{\langle y,k\rangle}.
\]
Here the orthogonal of the affine tangent \(\ker D_y\cap\ker D_k\) under \(B_y\) is \(\langle y,k\rangle\). With local lifts and \(p=k+c y\), write \(d p=\alpha p+\beta y\). Taking \(d^2p=0\) modulo the two-space gives \(\beta\wedge d y=0\). The two derivatives of \(y\) are independent modulo \(\langle y,k\rangle\) as \(F(k)\ne0\), so \(\beta=0\). Thus \([p]\) is constant. Then \(D_y(p)=0\) on \(D\), impossible since an integral complete intersection of type \((3,5)\) lies on no quadric, and \(B_p=0\) would contradict smoothness.

## 3. Noncube ratio in the absence of rank-two points on \(X\)

The preceding rank-drop analysis shows that all singularities of \(D\) in this case are rational double points. At a rank-three point the derivative into binary quadrics on \(K\) from \(T_X\) is base-point-free, again by the singular-vector argument. It has rank two or three. Accordingly the quadratic term of the determinant on \(X\) has rank at least two. The local analytic splitting lemma gives \(uv=f(z)\) with \(f\) nonzero by isolatedness. Thus the singularity is of type \(A_m\). Since \(D\) is a complete intersection, the Koszul sequence gives \(H^1(D,\mathcal O_D)=0\), and the resolution has irregularity zero.

Assume that \(F(w)/F(x)\) is a cube on every component arising from a usable plane. Over the field of such a plane its binary form then has a rational zero. Indeed it has a zero after the at most quadratic extension ordering its two axes. A cubic with a root in such an extension has a root over the original field. The free lift of \(x\) only adjoins a transcendental variable and does not change cube classes of ground-field elements. This gives a line through \(y\) on \(X\) over an extension of degree at most two of the function field of \(D\).

If this is a single rational line we have a rational map from \(D\) to the Fano surface of lines. If it is a pair of conjugate distinct lines, their plane cuts out the two lines and a rational residual line, again giving such a map. A smooth cubic threefold contains no plane since the two normal quadrics would have a common zero. By the [Clemens–Griffiths embedding of the Fano surface in the intermediate Jacobian](https://arxiv.org/abs/0704.0558), every such rational map is constant. Indeed a resolution of its graph still has irregularity zero. A fixed line cannot contain general \(y\). Nor can a fixed residual line \(E\) work. The planes through \(E\) are parametrized by a projective plane, and reducible residual conics occur on at most a curve. To see this, projection from \(E\) after blowing up the line has smooth generic fibre by generic smoothness, with fibres the residual conics. Each pair of distinct lines in a conic determines its intersection point. Thus their intersection points cannot cover \(D\). This proves noncubeness in this case.

## 4. Specialization at a rank-two point

Let \(p\in X\) have rank two and put \(K=\ker B_p\). Then \(\ker D_p=\langle p\rangle+K\). The restriction \(f=F|_K\) defines a smooth plane cubic \(E\), since a singular point would have gradient proportional to \(D_p\) and make some \(p+\lambda k\) singular. Locally on \(X\), with tangent coordinates in \(K\), identify the ternary quotients \(\ker D_y/\langle y\rangle\) with \(K\). Their quadratic forms \(B_y\) start at zero and have first variation \(B_t|_K\) in direction \(t\in K\), since \(B_p(K,-)=0\). Hence the exceptional plane curve on blowing up \(D\) at \(p\) is the Hessian of \(f\). One can use the determinant of this ternary form as the local equation of \(D\), by splitting a hyperbolic plane containing \(y\).

At a smooth point of the exceptional curve with \(\operatorname{rank}(B_t|_K)=2\), the strict transform of \(D\) is smooth and the limits of the two null planes are the two components of that polar conic. More explicitly divide the ternary form by a local equation of the exceptional divisor. It has rank two along the indicated open of the strict transform, so the two choices of plane form an étale double cover. At the generic point of any such exceptional component, if the limiting \(G=f|_A\) is separable, its two ordered axes also specialize by an étale cover. A unit that is a cube in a function field still gives a cube in the residue field at any such divisor. We will contradict this for the ratio.

First suppose \(E\) is not geometrically Fermat. No polar of \(f\) can have rank one, because that would split off one cube in a linear change of coordinates, with a separable binary complement. For this assertion a rank-one vector \(z\) has \(f(z)\ne0\) by smoothness and the decomposition is along \(\ker B_z\). Choose a flex \(P\) of \(E\). Such a point exists by intersecting \(E\) with its Hessian, since the Gauss map on the smooth cubic is generically separable. Its polar has rank two. The flex tangent line \(\ell\) is one component of that polar by the order-three contact. Write \(k_0\) for the radical of the polar on \(K\). The exceptional curve is smooth at \(P\), with tangent annihilator \(D_{k_0}|_K\) by differentiation of the determinant. This is independent of \(D_P|_K\) by the singular-vector argument on \(E\).

Follow \(t\) on the exceptional curve near \(P\) and the polar component \(\ell_t\) deforming \(\ell\). For generic \(t\) there, \(f(t)\ne0\), since the Hessian does not contain \(E\). Its polar radical \(k(t)\) satisfies \(B_{k(t)}(t,-)|_K=0\). The polar at \(k(t)\) has rank two, so it is nonsingular on \(\ell_t\), since \(t\notin\ell_t\). In particular \(k(t)\) is not a binary Hessian axis whenever the binary form is separable. This also proves usability of the corresponding generic plane upstairs.

The binary restriction to \(\ell_t\) is separable generically and has noncube axis ratio. Here are the local details. Choose \(z(t)\in\ell_t\) lifting \(P\) at \(t=P\). Differentiating \(B(t,z(t),z(t))=0\) there gives
\[
                     2D_P(\dot z)=-D_P(\dot t)\ne0.
\]
Thus the constant coefficient of the restricted binary form changes to first order. In suitable coordinates the special form is \(s^3\), and the varying form is \(a s^3+3b s^2r+3c sr^2+d r^3\) with \(a\) a unit, \(b,c\) vanishing and \(d\) having a simple zero. The binary Hessian is proportional to
\[
      (ac-b^2)s^2+(ad-bc)sr+(bd-c^2)r^2.
\]
After dividing by one local parameter it has two distinct limiting axes, one being \(s=0\). On that axis the binary form has order one, and on the other it has order zero. This proves generic separability and the assertion on the axis ratio, even in the field ordering the axes.

Now suppose \(f=z_1^3+z_2^3+z_3^3\). On the exceptional component \(t=(1,b,0)\), the planes are \(z_2=\alpha z_1\) with \(b=-1/\alpha^2\). The resulting irreducible quadratic cover shows that the two null planes are conjugate at the generic point of \(D\) as well, since a split étale algebra there would specialize to a split one. Thus both generic planes are usable by §2. On this exceptional cover the restricted form is \((1+\alpha^3)z_1^3+z_3^3\). It is generically separable, has both axes rational, and its ratio is not a cube by a simple zero. This completes the proof of noncubeness.

## 5. Transversality of the incidence

Work at the generic point of a usable component just found. With \(y\in X\), the condition of a null two-plane in the ternary space \(R\) is three equations on \(\operatorname{Gr}(2,R)\). Varying the plane gives independent variations of two equations. Indeed the cross-pairing with a complementary vector is a nonzero linear functional on the plane, and the variations are its products with all linear forms. The remaining condition tests the variation on the radical squared, precisely the first-order condition of \(\det B_y=0\), which is transverse on \(X\). Ordering the two binary axes adds two independent equations on two projective-line parameters, since the mixed coefficients of a diagonal separable binary cubic have independent first variations under the two off-diagonal coordinate changes. Lifting \(x\) along \(y\) adds one free parameter. This proves smoothness of dimension \(3+2-3+2-2+1=3\).

These are the actual incidence equations. In the variables \(y,x,w\), with \(w\) a direction modulo \(y\), the two flag descriptions amount to regrouping the same equations
\[
 F(y)=D_y(w)=D_w(y)=D_x(y)=D_x(w)=D_y(x)=D_w(x)=B(x,y,w)=0 .
\]
Thus in the smooth fivefold of \((x,W)\), with one more parameter for the marked root, the three equations for a triple root are transverse. Depressing the monic cubic in an affine root chart puts them in the form \(s=p=q=0\), where \(s\) is the translated root coordinate and \(p,q\) the other two coefficients. In particular \(p,q\) are independent and the local ordering cover is the usual smooth root model near a triple collision.

Finally the projection to \(x\) is generically finite on this component. At \(y\) the section \(S_x=X\cap Q_x\) is smooth, since \(D_x,B(x,y,-),D_y\) are independent. Evaluate at \(x\) for the first one and use \(x\notin\langle y,k\rangle\) for the other two. The selected ruling gives a map from this smooth curve germ to a line with local degree three, since \(F|_W\) has a triple zero and is not identically zero. Its ramified point is isolated for fixed \(x\), giving the claimed divisorial image.

This proves the stated geometric input. If the TS case or extension of a divisor relation across boundary components is needed, those require separate arguments.

## 6. Extension to TS forms and comparison with the moving-vertex test

The claim also holds for TS forms. One summand has dimension at most two, and a smooth binary cubic diagonalizes geometrically. Thus write \(F=Z^3+f_4\), with fixed cube axis \(k\) and a smooth quaternary complement \(f_4\). Take as \(D\) the smooth cubic surface \(Z=f_4=0\). At general \(y\in D\) the ambient form \(B_y\) has rank four by generic separability of the polar map on the smooth cubic surface. In particular this component of \(X\cap\{\det B_y=0\}\) has multiplicity one.

Now the two null planes in the tangent quotient have coordinates \(k,w\), where \(w\) is one of the two null directions on the cubic surface. Their forms are diagonal with coefficients \(1,f_4(w)\), both nonzero as general \(y\) lies on none of the finitely many lines of that surface. Use the ordering \(x=k+\mu y\) with \(\mu\ne0\). Despite the alignment of \(k\) with an axis, \(B_x\) is nonsingular, by its direct sum description. The same argument as in §3 using irregularity zero of this \(D\) shows \(f_4(w)\) is not a cube over at least one plane field. Indeed otherwise a single line or conjugate pair through general \(y\) would again give a fixed line by the Fano embedding. The incidence calculation in the first two paragraphs of §5 applies without any change, since the transverse rank condition and diagonal binary equations are unchanged. For the projection to \(x\) use instead that \(y\) is recovered by dropping the \(Z\)-coordinate of \(x\). This proves generic finiteness even though \(S_x\) can now be singular at \(y\).

In [quinary-moving-sketch.md](quinary-moving-sketch.md) §5 the local contradiction needed at the triple locus is precisely that \(F(x)F(w)^2\) is not a cube. Its class is the inverse of the class proved nontrivial here. The versal calculation shows that the ordered cover has smooth local parameters given by two independent root differences and the three remaining parameters. The third root difference is, up to signs, their sum. Therefore the three pair-collision divisors are the only local branch divisors of the displayed twisting function on this chart. This argument requires the compact model to leave this smooth chart intact, as specified there.
