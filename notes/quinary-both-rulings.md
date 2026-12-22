# A common local marking on both rulings for a quinary cubic

21 December 2026. Draft. This note addresses a geometric obstruction to using the reverse-order construction of higher-marked-slicing.md in five variables. The two rulings of the auxiliary smooth quadric surface need simultaneous local points above **one** choice of vertex. The result here treats smooth cubics, allowing preliminary local extensions of degree prime to three. Sections 1–5 treat the non-Thom–Sebastiani case and §§6–8 give a different argument for Thom–Sebastiani forms, where only one local ruling is controlled before a global zero-cycle construction. The arithmetic continuation, in particular the full Prym comparison, is separate.

## 1. A cone of cusps and its degree-forty test

Let $X=(F=0)\subset\mathbf P^4$ be a smooth cubic threefold over a nonarchimedean local field of characteristic zero, with a local point. Use symmetric polarization $B$, gradients $D_x=B(x,x,-)$ up to a scalar, and
\[
                Q_x=(B_x=0)\subset\mathbf P(\ker D_x).
\]
Take $P$ a general local point on $X$. As in wild-slicing.md §10, $B_P$ has rank five and the tangent section is a cubic surface with its only singularity a simple node at $P$. In coordinates with $P$ as the $z_0$ axis it has equation
\[
                     z_0 q(z)+g(z)=0
\]
where $q$ is a nonsingular ternary quadratic form and $g$ cuts six simple points on the conic $C=(q=0)$. Work first geometrically.

For each direction $w\in C$ take the plane through $P$ with directions $w^\perp$ for $q$. The restriction to this plane is an ordinary cusp unless $g(w)=0$. More explicitly choose $u$ completing $w$ to a basis of $w^\perp$, and write
\[
 g(\alpha w+\beta u)=G\alpha^3+L\alpha^2\beta+M\alpha\beta^2+N\beta^3,
       \qquad q(\alpha w+\beta u)=h\beta^2 .
\]
The surviving marked vertex is
\[
                   x(w)=[L^2/3-GM:\ hG w].
\]

In fact removing $\alpha^2\beta$ by completing the cube and absorbing all remaining terms in $\beta^2$ into $z_0$ gives exactly this isolated axis, and the complementary line $W$ is spanned by $P$ and $u-Lw/(3G)$. Thus $W$ is a line on $Q_x$, and $F|_W$ has a double root at $P$ and a distinct simple root.

The quotient bundle $w^\perp/\langle w\rangle$ on the conic is trivial: it carries a nowhere-degenerate rank-one form, and the geometric conic has torsion-free Picard group. Choose a generator, lifting it to $u$ on charts. Changing this lift by a multiple of $w$ leaves the displayed formula invariant. Under scaling $w$ the four coordinates of $x$ have weight four. At a zero of $G$ the coefficient $L$ is nonzero by simple intersection, so the formula extends without base points and maps all six of these directions to $P$. The vertex map therefore has pullback degree eight on the geometric conic. It follows that
\[
                     \det B_{x(w)}=0
\]
cuts a divisor of degree forty. It is a genuine divisor since $\det B_P\ne0$, and none of its members has $G=0$ or $F(x)=0$.

## 2. Rank at the forty directions

Suppose $X$ is geometrically non-TS. By [Bricalli–Favale–Pirola, Theorem A](https://arxiv.org/pdf/2406.12024#page=2) the ambient Hessian hypersurface is normal, so its rank-at-most-three locus has dimension at most one. Indeed that locus is singular on the Hessian by differentiation. The rank-one locus is finite by the finite polar map and the differential rank bound in characteristic zero.

For $x$ of rank two or three and $F(x)\ne0$, $Q_x$ has rank one or two. Its underlying surface is one or two planes. In particular the possible $P\in X$ on lines of $Q_x$ lie on one or two plane cubic curves, since a smooth cubic threefold contains no plane. For the latter fact, the two normal quadrics on such a plane would have a common geometric zero, necessarily singular on the threefold. These $P$ thus vary in dimension at most two together with $x$. The rank-one case likewise gives at most a surface of $P$, since each must lie in the hyperplane $\ker D_x$ for one of finitely many $x$. This proves that for general $P$ **every** member of the degree-forty divisor has rank four.

The construction descends, so take a closed point of this divisor of degree prime to three, possible since $3\nmid40$. No separability or simplicity of the divisor itself is needed. The local field of this point gives $w$, $x$, $W$ and the cuspidal plane over an extension of degree prime to three. At residue characteristic three this extension is tame.

## 3. Smoothing the surface without moving the plane

Let $w,x,W$ be the selected data. The cusp plane $\Pi=\langle x,W\rangle$ lies in the nodal tangent section. Write $r$ for an ambient normal coordinate to $T_P X$, and work on $z_0=1$ with equation
\[
                q(z)+g(z)+ r\,h_0(z,r)=0,\qquad h_0(0,0)=1 .
\]
If $A$ is the Hessian of $q$, move the hyperplane to $r=\tau w^t A z$, still containing $\Pi$. The critical point for the restricted equation near zero has coordinates $-\tau w+O(\tau^2)$ by the implicit function theorem. Its critical value is
\[
                          -\tau^3 g(w)+O(\tau^4).
\]
Indeed the quadratic part $q(z)+\tau w^t A z=q(z+\tau w)$ contributes only order four there, and so does $\tau w^t A z(h_0-1)$.

Hence the nearby surfaces are smooth and the cube power lets us prescribe the square class of this critical value. This is the correct smoothing parameter to use for the six pairs of lines in wild-slicing.md §10, even though the hyperplane deformation is not transverse to the discriminant. Here are details. In the full displacement space of hyperplanes the critical value defines a smooth discriminant by its nonzero differential in the constant displacement. Near each line through the node the Hilbert equation obtained after eliminating three variables is a simple quadratic in the fourth variable at the original surface. Its discriminant vanishes on the entire nearby critical-value-zero divisor: the moving singularity remains a node there and the six simple roots on its direction conic persist, with each corresponding line a double Hilbert point. The discriminant is thus a unit times the critical value, by the transverse one-parameter computation of §10. Its square class has the same constant factor as in that computation, independent of the line by the hyperbolic-plane argument there. Choose $\tau$ accordingly. This supplies a smooth surface $S$ with the six-point line action, still with $\Pi$ as its ordinary cusp plane.

## 4. Varying the vertex while keeping both local choices

Because $F(x)\ne0$ and $B_x$ has rank four, $Q_x$ is a quadric cone of rank three, smooth at $P$. Indeed $B_x(P,-)=B_P(x,-)\ne0$ since $B_P$ is invertible. The line $W$ is one generator of the cone. The function on its family of generators measuring whether $F|_W$ has a repeated root has nonzero differential at $W$.

To see this, project the cone from its radical. Moving the generator varies the point $P$ modulo $W$ through the one-dimensional quotient
\[
         \big(\ker D_x\cap\ker B_x(P,-)\big)/W .
\]
For the double root of the binary cubic the discriminant differential tests exactly the value of $D_P$ on that movement, up to a nonzero factor. This value is nonzero: $D_P$ already vanishes on $W$, but $D_P,B_x(P,-),D_x$ are linearly independent.

In fact the first two are independent by invertibility of $B_P$, and only the last is nonzero on $x$.

Near $x$ one can take nearby vertices $x'$ over the same local field with $Q_{x'}$ split and smooth. Indeed $\det B_x=0$ is transverse at rank four because its derivative is a nonzero multiple of $D_k$ for a kernel vector $k$, and $X$ is smooth. The rank-three quotient of the cone splits off a hyperbolic pair since $P$ is smooth rational. By analytic diagonalization the nearby forms on $\ker D_{x'}$ are locally equivalent to
\[
                   e f+\eta z^2+\delta u^2
\]
with $\eta$ a unit in the local field topology and $\delta$ a transverse parameter. This notation requires only $\eta\ne0$, not unit valuation. Taking $\delta=-\eta d^2$ and $d$ small nonzero gives the split surface. Both rulings have one-parameter families of lines specializing to $W$ and varying along the full family of generators at $d=0$. In coordinates with $W=(f=z=0)$, the families are
\[
         z\pm d u=c e,\qquad f=-\eta c(z\mp d u)
\]
for small $c$. Thus the preceding discriminant transversality persists independently in both families.

We can first choose a smooth local binary form arbitrarily close to the cuspidal binary in either family, with the prescribed quadratic discriminant character. More precisely, in the two binary coordinates near the double and simple roots, a nearby form can be taken by an analytic change of coordinates to
\[
                         h(Y^2 Z-s Z^3)
\]
where $h$ is near a fixed nonzero scalar and $s$ is a local parameter proportional to the discriminant times a unit. This follows by moving the simple root to $Z=0$ and completing the square. By the preceding derivative test $s$ can be prescribed sufficiently small in either ruling, uniformly for $d$ close to zero. The remaining coefficient $F(x')$ is near $F(x)$. Thus the companion coefficient $b^2=(F(x')/h)^2s$ can have any desired sixth-power class, and tend to zero in that class.

Choose the new containing hyperplane near that of $S$ for each plane. The line action on each new surface remains the given one by local constancy. As in wild-slicing.md §13, all line intersections approach the origin in the fixed elliptic model, because none of the original lines passes through the cusp. This gives simultaneous vanishing of the local affine components by the compatible formal divisions in higher-marked-slicing.md §3. All these properties hold on an open neighborhood of the chosen smooth $x'$ on the base. Either sheet of the double cover choosing a ruling is allowed.

## 5. Arithmetic scope

For any fixed finite set of nonarchimedean places with local solubility the local base choices can be put over one preliminary number field of degree prime to three. For each local field make the indicated extensions of prime-to-three degree, including the chosen Sylow reduction and the degree-forty root, with any further prescribed prime-to-three enlargements. Take a global polynomial of degree a common prime-to-three multiple of the degrees, approximating products of distinct primitive polynomials of these fields at each place. Irreducibility and disjointness from a fixed finite extension follow by prescribing a further totally ramified auxiliary place unramified in that extension. If necessary one can take even degree and make the number field totally complex. Local constancy of the étale algebras gives the desired completions.

The vertex $x'$ then has ordinary weak approximation in projective four-space. Once its discriminant double cover is taken, the local pairs just constructed are available on **both** local factors. The chosen ruling is a smooth conic over that double field. To make it rational globally if necessary, a quadratic extension split at all protected places suffices: intersect its plane model with a general global line whose local specifications give split simple intersections there. Having a rational point makes it a projective line, so use weak approximation for the generator and subsequently for the pencil of containing hyperplanes. This describes local approximation on a specified finite set only. Control of new bad primes and of line monodromy should be read separately in quinary-marked-pencil.md. At three one also needs the local scalar calculations after arbitrary tame preliminary enlargement, and in the reverse-order construction the single quadratic character must work for the different completions of the eventual marking field. See quinary-internal-permutation.md for that separate condition.

## 6. A special degeneration for Thom–Sebastiani threefolds

It is enough to make every choice in this paragraph locally. The global field will not need a specified pure cube axis. A smooth geometrically TS cubic in five variables has a geometric decomposition
\[
                         F(Z,v)=aZ^3+G(v),\qquad \dim v=4.
\]
Indeed the smaller summand has dimension one or two, and a smooth binary cubic diagonalizes geometrically. Pure axes are exactly the rank-one polar vectors: $B_e$ of rank one is a scalar times a square $\ell^2$ with $\ell(e)\ne0$ by smoothness, giving the decomposition against $\ker\ell$. Distinct axes are orthogonal for the full trilinear form against every third vector. In fact their two linear forms are independent, since proportional polar matrices would give a nonzero identically zero polar, and $B(e,e',-)$ belongs to both spans. Thus all axes are independent and can be split off simultaneously. Their number is one, two or five since any remaining one- or two-variable nonzero smooth summand would supply all its axes. In particular one can choose a pure axis over an extension of local degree prime to three.

Take $P$ general as in §1 before choosing the axis, avoiding every geometric coordinate hyperplane $Z=0$ of this type. Now choose a root of 
\[
                               Z(x(w))=0.
\]
The pullback divisor has degree eight and is nonempty: at the six exceptional directions $x=P$ this coordinate does not vanish. Thus one may again pass to an extension of local degree prime to three. Write $x_0=(0,v_0)$ for the chosen vertex, so $G(v_0)\ne0$. At this vertex $B_{x_0}$ has rank exactly three.

For the upper bound, rank four would force every maximal isotropic line on $Q_{x_0}$ to contain its radical $e$, the pure axis. But our $W$ has a double root at $P$ and therefore $D_P$ vanishes on $W$, whereas $D_P(e)\ne0$. For the lower bound use §2: the ambient rank-at-most-two locus always has dimension at most one by the finite polar map, and the argument excluding its contribution did not use non-TS. Consequently the Hessian of $G$ has rank three at $v_0$, and its determinant vanishes there with nonzero derivative by smoothness of $G$.

Use §3 without change, since it did not require the rank-four statement. This supplies the smooth surface with the prescribed six-point line action and the cuspidal plane with surviving vertex $x_0$. Although one cannot now assert the simultaneous approximation of §4, a smooth vertex $x=(Z,v)$ with its **one** local marked plane can be chosen arbitrarily near this configuration. Here are details of this density assertion.

In the flag space of $x,W$ with $x\notin W$, impose the five equations that the three-variable form in this basis have no mixed terms between the axis and its complementary two-space. The ambient dimension is ten. At the ordinary cusp with equation $X^3+Y^2Z$ in plane coordinates, changing the axis and complementary space inside the plane supplies the four mixed directions $X^2Y,X^2 Z,XY^2,XYZ$. Displacing the plane along $X$ supplies $XZ^2$ because the transverse derivative at the cusp is nonzero. A displacement along $Z$ independently supplies the binary discriminant parameter by its $Z^3$ coefficient. Thus the flag locus is smooth of dimension five at the cusp and the binary discriminant is a local parameter.

On the open $F(x)\ne0$, the part where $B_x$ has ranks $4,3,2,1$ has dimension at most four. The respective base bounds are $3,2,1,0$ by finiteness of the polar map; the line choices on $Q_x$ add at most $1,2,2,4$ respectively. Thus any sufficiently small local neighborhood with a smooth binary of specified sixth-power type, as in §4, contains a choice with $B_x$ nonsingular. The local surface and marked plane requirements are open there. Since $W$ is a maximal isotropic two-space the chosen vertex has a specified point on the discriminant double cover of vertex space, recording the ruling of $W$.

## 7. An auxiliary genus-three curve

The discriminant cover of the good vertex space is, up to square coordinate factors,
\[
                  y^2=F(x)\det B_x.
\]
Indeed splitting off $x$ in the nonsingular polar form gives this discriminant for the four-dimensional restriction to $\ker D_x$. Restrict the cover to a projective line $\ell$ of the vertex space. A general line gives a smooth double cover $C_\ell$ of genus three, with degree-two linear system denoted $D$. In the TS setting above, over the local field, take the following *special choice* of that line. Normalize the displayed nearby $(Z,v)$ in an affine chart of the $v$-space through $v_0$ whose hyperplane at infinity is not a component of $\det B^G=0$. Such charts exist even when the Hessian contains planes. Choose a general direction $u$ at $v_0$ in this chart, and put
\[
                (Zs,\ sv+tu)\qquad [s:t]\in\mathbf P^1 .
\]
Removing the scalar twist $aZ$ from the equation, one obtains
\[
        \widetilde y^2=s\left(a Z^3s^3+G(sv+tu)\right)
                                 \det B^G_{sv+tu}.
\]
A fixed convention-dependent nonzero scalar may equally be removed with $aZ$.

At $Z=0,v=v_0$ the right side has eight distinct geometric roots for general $u$. The Hessian determinant of $G$ is squarefree, since rank-three points are smooth there and rank at most two has dimension at most one. It has no component in common with $G=0$ by maximal Gauss rank on that smooth surface. A general line through $v_0$, a smooth point of the determinant and off $G=0$, meets the product simply away from it by Bertini and transversely there. The extra point at infinity can be arranged off both surfaces. Thus this formula gives a smooth family near the limit, and the specified lift $p$ at $[s:t]=[1:0]$ tends to a simple ramification point on this family after removing the scalar twist.

Consequently, **for every fixed positive integer $M$** one can arrange
\[
                         [2p-D]\in M J_\ell(K),
                \qquad J_\ell=\operatorname{Jac}(C_\ell)
\]
over the local base $K$. In the untwisted family the class tends to zero because twice a ramification point is a fibre. Multiplication by $2M$ on the relative Jacobian is étale near the identity in characteristic zero, so the class is a $2M$-multiple over the field of degree at most two splitting the scalar twist. There are only finitely many quadratic extensions of the local field, permitting one common neighborhood. Taking the trace of a division point gives the $M$-multiple assertion back over $K$, with the degree-one case immediate. This divisibility condition persists on nearby arbitrary projective lines and nearby marked points, by the same local inverse theorem. It is essential here that the displayed degeneration becomes smooth after a scalar twist: mere closeness of two points on a family approaching an unspecified singular curve would not justify divisibility.

## 8. Degree correction without a second local ruling

First work over one preliminary global field realizing the initial local choices as in §5, allowing the choice of local pure axis to vary between places. In particular the place at three has the initial local 3-Sylow and the further tame extensions just described. Include all places at which local choices are specified. Fix
\[
                            M=12\cdot 51840.
\]

There is no optimization intended in this choice. The order $51840$ is that of $W(E_6)$. Choose one global line approximating the local lines of §7, and general enough so that outside finitely many points of $C_\ell$ the good vertex conclusions of quinary-marked-pencil.md §§1–2 hold. This is possible by the open conditions there. We now construct a local divisor in $|(2+4M)D|$ at every member of the initial finite set.

Choose four distinct points $p_1,\ldots,p_4$ sufficiently close to the point $p$ of §7. They can have distinct images on the projective line, and can all carry the required local marked data on their indicated ruling. By openness,
\[
                  [p_1+\cdots+p_4-2D]=M\xi
\]
for some $\xi\in J_\ell(K)$. Choose a reduced effective divisor $A$ representing $4D-\xi$, disjoint from the selected points and with every point a good vertex. Indeed the line bundle exists over $K$ since $C_\ell$ has a $K$-point, and degree eight is very ample on a genus-three curve. The divisor
\[
                          p_1+\cdots+p_4+M A
\]
is in the required complete linear system. Replace each multiple point of $M A$ as follows.

Over the residue field $K_R$ of a point $R$ of $A$, take all twelve simple branch lines on the indicated ruling, as a degree-twelve étale algebra. They exist and have the stated degree by quinary-marked-pencil.md §2. Over each factor one has an ordinary cusp plane. A general hyperplane containing it gives a smooth cubic surface: Bertini away from the base, smoothness along its regular part, and at the cusp avoid the one hyperplane tangent to the threefold there. Enlarge each factor by an extension of degree $51840$ containing the splitting field of the 27 lines of that surface, possible by the line action and divisibility of its group order. This gives a degree-$M$ étale algebra over $K_R$.

Over each enlarged factor one can perturb the ruling line slightly while keeping the same vertex, since its binary discriminant has a simple zero. The nearby companion and the containing surface can now have the local properties of §4, with trivial line action. In particular the scalar defects vanish for every companion in this split-line situation by the constant-triples argument of wild-slicing.md §7. The local affine vanishing follows from proximity to the cusp. All choices persist for nearby vertices on the same sheet.

Replace $M R$ by the traces of points over the factors of this algebra taken sufficiently near $R$, each point generating its full factor over $K$. Indeed choose a local parameter at $R$ over $K_R$ and vary it through primitive elements in the chosen factor, avoiding the finitely many proper intermediate fields and all conjugate coincidences. Closeness to $R$ forces the field of the new point to contain $K_R$ by Krasner's lemma in a local coordinate separating the conjugates of $R$. This replacement can be made simultaneously over all $R$, yielding a reduced divisor arbitrarily close to $M A$.

Adjust the four original points slightly to restore the exact divisor class. The Abel map on their product is a submersion because the canonical series on a hyperelliptic curve of genus three is $2D$, and a canonical differential cannot vanish at four points of distinct abscissas. The local implicit function theorem therefore corrects the small error in the Jacobian while retaining all four good neighborhoods. This proves the local divisor assertion.

Finally apply Hilbert irreducibility with these local approximations in the global complete linear system. Its universal incidence is a projective bundle over the geometrically integral curve, so one can obtain one closed point of degree
\[
                              4+8M
\]
with the prescribed local behavior, disjoint from a fixed finite field extension if required. The degree is prime to three. This gives a global vertex with one global choice of ruling and the required local data in every completion above the original finite set. As in §5 one can split its ruling conic by a further quadratic extension split at the protected places, and apply weak approximation on the rational ruling and hyperplane pencil.

The extra high degree is used only to obtain the marking choices on the specified finite set. This device constructs no rational point on the original threefold. Even if all remaining arithmetic inputs produced a point on the auxiliary cubic surface over this extended field, descent to the original threefold would still require a separate argument.
