# A reduction of smooth septenary cubics to three collinear Eckardt points

21 December 2026. Working argument for independent checking. This is an arithmetic-geometric reduction. The Hasse principle for the resulting family of surfaces is **not asserted**.

Let $F$ on a rational seven-space $V$ give a smooth cubic $X\subset\mathbf P^6$. Assume $X$ is everywhere locally soluble. Subject to the quintic descent argument of quintic-descent-proposal.md, either $X(\mathbf Q)\ne\varnothing$, or there is a number field $K$ of degree 32 not containing $\zeta_3$ and an everywhere locally soluble smooth cubic surface over $K$ with no $K$-point of the form
\[
 A x^3+B y^3+3xy\ell(z,t)+G(z,t)=0.
\]
Here $A B\ne0$, $\ell$ is a nonzero linear form and $G$ and $G+\ell^3/(AB)$ are separable binary cubics. Every $K$-point of the constructed section suffices to descend to a rational point on $X$. The surface has three collinear geometric Eckardt points at $z=t=0$. Its pencil through that line has a rationally defined degree-three isogeny structure.

The geometry below is in characteristic zero over an algebraically closed field unless stated otherwise. Use $B(-,-,-)$ for the symmetric trilinear polarization of $F$, $B_t=B(t,-,-)$, $D_t=B(t,t,-)$. The same letter as the coefficient of $y^3$ will cause no ambiguity.

## 1. The auxiliary four-dimensional projective space

Take a general two-space $U\subset V$. Its separable binary cubic has two diagonal axes $e,f$ over an extension of degree at most two, the zero directions of its Hessian. Define
\[
 M_U=\ker D_e\cap\ker D_f,\qquad Z_U=(B_e=B_f=0)\subset\mathbf P M_U .
\]
The two conditions on $M_U$ are independent by restriction to $U$. This five-space and the pencil of quadrics on it are intrinsic over the ground field. Compared with the octonary construction we have dropped the equation $B(e,f,-)=0$. For any line $\mathbf P W\subset Z_U$, restriction to $S=U\oplus W$ has exactly the form in the statement, with $\ell=2B(e,f,-)|_W$.

We prove that the pencil has five simple singular members with transitive geometric monodromy, and the sixteen lines have primitive transitive geometric monodromy. We do this for every smooth $X$.

### The pencil determinant

The polar morphism $[t]\mapsto[D_t]$ is finite since it is everywhere defined and pulls back the hyperplane bundle to $\mathcal O(2)$. Its differential has rank $\operatorname{rank}B_t-1$, and the Gauss differential on $X$ has rank $\operatorname{rank}B_t-2$. Thus the strata of polar rank $r$ have dimensions at most $r-1$ in $\mathbf P V$ and $r-2$ in $X$, by separability on each stratum.

For general $[t]\in\mathbf P V$, $a=F(t)\ne0$ and $B_t$ is nonsingular. Write $U=\langle t,y\rangle$ with $y$ in $H=\ker D_t$ and put
\[
 b=B_t(y,y),\qquad c=F(y),\qquad q=B_t^{-1}D_y,\qquad p=q-(b/a)t .
\]
The restriction to $U$ is $aT^3+3bTY^2+cY^3$. On the open of separable binary forms $\Delta=4b^3+a c^2\ne0$. The case $b=0$ is included and corresponds to $t$ being a diagonal axis. A vector $v$ belongs to $M_U$ precisely if the binary quadratic $B_v|_U$ is proportional to the Hessian of this binary cubic, because both vanish on its two diagonal axes. That Hessian has matrix proportional to
\[
 \begin{pmatrix}ab&ac/2\\ac/2&-b^2\end{pmatrix}.
\]
Consequently $M_U$ is the $B_t$-orthogonal of the two vectors
\[
 h_1=2by-ct,\qquad h_2=q+\tfrac ba t.
\]
They are mutually perpendicular, with respective norms
\[
 d_1=\Delta,\qquad
 \Phi=D_y(q)+3b^2/a=B_t(p,p)+4b^2/a.
\]
Here and below the norm for a bilinear form means its diagonal value. The singular-member equation on this open is thus $\Phi=0$, up to a unit in the determinant.

### Smoothness of the quartic $\Phi$ for general $t$

We show its hypersurface in $\mathbf P H=\mathbf P^5$ is smooth. It suffices to exclude a component of singular points dominating $t$, which also excludes identical vanishing for general $t$. The following argument imposes **no** nonvanishing assumption on $b,c,\Delta$.

On $\Phi=0$ the vectors $t,y,q$ must be independent. Otherwise $q=r y+(b/a)t$, whence $\Phi=b(r^2+4b/a)$. For $b\ne0$ this forces
$D_{y-(r/2)t}=(b/a+r^2/4)D_t=0$, impossible. For $b=0$ the relation gives $D_y=r B(t,y,-)$ with $r\ne0$, $c=0$. A dominating stratum of such pairs would allow arbitrary variations of $t$ by generic smoothness. Differentiating $F(y)=B(t,y,y)=0$ then gives $D_y(dt)=0$ for every $dt$, also impossible. Thus no such $y$ occurs for general $t$.

At a hypothetical general point of a dominating singular locus the differential of $\Phi$ annihilates all variations of $(t,y)$ subject to $D_t(y)=0$. Indeed it vanishes on the vertical tangent space, and all variations of $t$ lift within this locus. Use affine vector representatives. The multiplier for the constraint is $4c/a$, by testing the $y$-differential on $t$. Differentiating in $y$ and in $t$ respectively gives
\[
 B(y,q+3(b/a)t,-)=(c/a)D_t,\qquad
 D_{q-3(b/a)t}= -8(c/a) B(t,y,-).
\]
For the latter equation, the derivative of $D_y(B_t^{-1}D_y)$ in $t$ is $-D_q$. Now choose a root $L$ of
\[
 L^3+12(b/a)L+8c/a=0 .
\]
Put $s=q-3(b/a)t$. The displayed identities and $B(t,q,-)=D_y$ give
\[
 D_{s+L y-(L^2/2)t}
 =(L^3+12(b/a)L+8c/a)\bigl((L/4)D_t-B(t,y,-)\bigr)=0.
\]
The vector is nonzero by the independence just proved, contradicting smoothness of $X$.

This proves the claim. In particular $\Phi$ is irreducible. We need one more consequence: $\Delta$ is nonzero and is not a square on $\Phi=0$ after trivializing its degree by any homogeneous chart. Here are elementary details.

The image of $b$ is prime in the homogeneous ring modulo $\Phi$. In fact the ring modulo the nonsingular quadric $b$ is factorial: in hyperbolic coordinates invert one coordinate, then its partner can be eliminated, giving a Laurent polynomial ring. The inverted coordinate was prime since the remaining quadratic has rank four, so the assertion follows by the elementary prime-element localization criterion for factoriality. If $\Phi$ factored modulo $b$ as $g h$ with positive degrees, write $\Phi=gh+b j$ with $j$ quadratic. There is a common projective zero of $g,h,b,j$ in $\mathbf P^5$, a singular point of $\Phi$. The case that $b$ divides $\Phi$ is excluded as well.

If $\Delta$ vanished or were a square in the indicated sense, it would be $L^2$ for a degree-three homogeneous element modulo $\Phi$. Indeed the smooth quartic's homogeneous ring is normal by the hypersurface criterion, so an integral square root in its fraction field belongs to the ring. Then
\[
 (L-\sqrt a\,c)(L+\sqrt a\,c)=4b^3.
\]
The two factors each have degree three, whereas a prime element of degree two cannot divide their product three times. This proves the assertion.

### No components over exceptional $t$

The flags $([t],U)$ have dimension $6+5=11$. A component of the singular-member locus of dimension ten over exceptional $t$ must consist of all general $U$ over a divisor of $t$'s. For $B_t$ invertible and $F(t)\ne0$, even at an exceptional $t$ the quartic cannot vanish identically. To see this, let $Q=B_t|_H$ and denote by $P(y,z)$ the symmetric bilinear map with $P(y,y)=p(y)$, the $Q$-dual of $D_y|_H$. Identical vanishing says $Q(p,p)=C b^2$ for $C=-4/a$. Differentiation gives $P(y,p)=Cby$. Differentiating this last identity in direction $p$ gives $P(p,p)=2Cc\,y-Cb p$. Take general $y$ with $b\ne0$ and $c^2\ne Cb^3$, possible since the nonsingular quadratic $b$ is not a square. The vectors $y,p$ are independent by the Gram determinant. On their span
\[
 p(\alpha y+\beta p)=(\alpha^2-Cb\beta^2)p+2C(b\alpha\beta+c\beta^2)y
\]
has no nontrivial zero. It therefore defines a quadratic self-map of that projective line, with a fixed point $[z]$. Write $p(z)=m z$ with $m\ne0$. Then $m^2=C Q(z,z)$ by $P(z,p(z))=C Q(z,z)z$. Hence $D_{z-(m/2)t}=0$, a contradiction.

For $t$ general on $X$ take $D_t(y)=1$ and after shifting $y$ by a multiple of $t$ arrange $B_t(y,y)=0$. The binary is $3T^2Y+cY^3$, where $c\ne0$ for general $U$ by transversality. The equations on $M_U$ become $B(t,y,v)=0$ and $D_y(v)=-cD_t(v)$. The $B_t$-orthogonal complement is spanned by $y$ and $B_t^{-1}D_y+c t$, with Gram determinant $-4c^2\ne0$.

Every remaining divisor has $a\ne0$ and rank six at its general point by the rank bounds. Write $k$ for a radical vector. With general $y\in H$ we have $B(k,y,y)\ne0$. Otherwise $B_k$ would vanish on $H$ and kill $t$, hence vanish entirely, contradicting smoothness. The equations for $M_U$ are the same Hessian equations as before, namely $B(t,h_1,v)=0$ and $D_y(v)=-(b/a)D_t(v)$. The second solves uniquely for the radical component of $v$ and the first on $V/\langle k\rangle$ is orthogonality to the nonisotropic image of $h_1$. Thus the restriction to $M_U$ is nonsingular.

This rules out vertical divisors on the open of separable binaries. The unique component obtained from the generically smooth quartic is generically reduced, by the Gram determinant formula. It dominates the two-plane space since a general pencil has nonzero determinant and five roots counted with multiplicity. Thus the generic five roots are simple and conjugate. In particular $Z_U$ is a smooth intersection of two quadrics.

## 2. Primitive monodromy of the lines

As in §3 of octonary-quintic-point-proposal.md, the sixteen lines are described by signs at the five eigenvectors of the pencil modulo simultaneous reversal. Hence geometric monodromy lies in
\[
 A_0\rtimes S_5,\qquad A_0=\mathbf F_2^5/\langle\mathbf1\rangle.
\]
Its projection $G$ is transitive on five letters, so contains a five-cycle. Such a cycle acts irreducibly on $A_0$, since $x^4+x^3+x^2+x+1$ is irreducible modulo two.

There cannot be a rational line section over the geometric function field of the two-plane space. Indeed on the flag chart above fix general $t$ and take $y$ indeterminate. A line would give a totally isotropic two-space on the nonsingular five-space $B_t|_{M_U}$ over the function field in $y$. By the Witt decomposition this form would be two hyperbolic planes plus a line. The disjoint orthogonal complement of norms $d_1,\Phi$ in the constant seven-space then shows that
\[
 \langle d_1,\Phi,d_1\Phi\rangle
\]
is isotropic, using determinants modulo squares and Witt cancellation. All constants are in the algebraically closed field here. At the valuation defined by the smooth quartic $\Phi=0$, $d_1$ is a unit with nonsquare residue by §1. A primitive solution of $d_1 X^2+\Phi(Y^2+d_1 Z^2)=0$ would have $X$ divisible by $\Phi$ and then $Y,Z$ divisible as well, impossible.

It follows that monodromy meets $A_0$ nontrivially. Here are the group details. A subgroup meeting it trivially is the graph of a cocycle of $G$ in $A_0$, and every such cocycle is a coboundary. Indeed the permutation module is the direct sum of $A_0$ and the constants, since five is odd. By Shapiro, the first cohomology of the permutation module identifies with $\operatorname{Hom}(G_1,\mathbf F_2)$ for a letter stabilizer, and the contribution from constants is restriction from $G$. This restriction is an isomorphism. If $G$ has normal Sylow five-subgroup, it is the semidirect product of that subgroup with $G_1$. Otherwise $G$ contains all six Sylow five-subgroups of $S_5$ and hence $A_5$, and the assertion follows from the respective pairs $(A_5,A_4),(S_5,S_4)$. Thus a complement would fix a line, already excluded. Irreducibility of the translation module now gives the full translations and primitivity, since a block through zero would be an invariant translation subgroup.

The two axes are ordered by adjoining $\sqrt{-3\operatorname{disc}(F|_U)}$. Their cover is geometrically connected, for instance by choosing general $e$ and then $f$ on the irreducible nonsingular quadric of isotropic directions in $\ker D_e$ for $B_e$, with $F(f)\ne0$. This gives the ordered cover on the dense open. More explicitly, the pairs over any exceptional locus of $e$ have dimension less than ten unless $B_e|_{\ker D_e}$ vanishes identically over a divisor of $e$, excluded by the polar rank bounds. By primitivity the degree-sixteen field has no quadratic subfield over the generic base. Therefore the combined degree-32 field with ordered axes is geometrically connected.

## 3. The surface section and its possible singularities

The mixed coefficient $\ell$ is generically nonzero for every one of the sixteen lines. Otherwise transitivity gives zero for all of them. They span $\mathbf P M_U$ since no hyperplane section of degree four contains sixteen lines. Thus $B(e,f,-)\in\langle D_e,D_f\rangle$ and evaluating at $e,f$ forces it to vanish. This is impossible as $B_e$ is invertible for general $e$.

If $G=F|_W$ vanishes identically or has a multiple root, we have a point defined over the line field, since a nonzero binary cubic with a multiple root has a rational root in characteristic zero. For the rest of this section assume $G$ separable generically. Then
\[
 T=G+\ell^3/(AB)
\]
is also separable generically, as we now prove. A multiple root of $T$ must have $\ell\ne0$ there, else $G$ also has a multiple root. Write $\tau$ for a linear form vanishing at the root. Factoring
\[
 A x^3+B y^3+3xy\ell-\ell^3/(AB)
\]
by the three-cubes identity gives an invertible change to three coordinates $X_i$ spanning $x,y,\ell$, with $\ell$ proportional to $\sum X_i$. Thus the surface in $\mathbf P S$ would have equation
\[
 X_1 X_2 X_3+\rho\tau^2(X_1+X_2+X_3)+\sigma\tau^3=0.
\]
If $T=0$ identically then $G$ is already a cube. Otherwise there are three independent singular points $p_i$, the coordinate vertices in the $X_i$-plane, and no others. For the last assertion, singularity in the original model with $x=y=0$ would contradict separability of $G$. A remaining singular point must have $xy\ne0$, $xy=\ell^2/(AB)$ and be over a multiple root of $T$, giving just the three points.

In the Grassmannian of four-spaces, of dimension twelve, the family of sections with three independent singular points has dimension at most nine. On a general stratum lift variations to the ordered points. The tangent variations of $S$ are maps $L:S\to V/S$, and the three functionals $D_{p_i}$ vanish on $S$ but not on $V$ since $X$ is smooth. Differentiating the three point equations gives the three independent restrictions $D_{p_i}(L p_i)=0$. When $\rho\ne0$ the group of projective automorphisms of this section is finite. Indeed after a permutation it fixes the three vertices, so it is diagonal there with possible shifts by multiples of $\tau$. Comparing the $\tau X_i X_j$ coefficients makes the shifts zero. Then the three nonzero coefficients of $\tau^2 X_i$ and the product coefficient leave just finitely many projective choices. A decomposition into the original spaces $U,W$ is recovered from the automorphism acting by $\zeta_3,\zeta_3^{-1}$ on the two axes and identically on $W$, by its eigenspaces. Consequently there are only finitely many such decompositions and a family of dimension nine cannot dominate the ten-dimensional base of $U$.

For $\rho=0$, $\sigma\ne0$ the automorphism group has dimension two by the same comparison. But now the family of sections has dimension at most seven. Indeed let $q$ be the fourth coordinate vertex, so $B(p_i,q,-)$ vanishes on $S$ for all three points. Differentiating $D_{p_i}(q)=0$ gives the additional constraints
\[
 D_{p_i}(L q)+2B(p_i,q,L p_i)=0.
\]
Variations of the marked vectors inside $S$ contribute zero. These equations add at least two independent restrictions if the span of the three $D_{p_i}$ has dimension at least two, by varying $L q$. If the span has dimension one, the three points have the same Gauss image. The locus of such triples has dimension at most five because the Gauss map is finite and generically injective by biduality in characteristic zero. Concretely at a general smooth point of the dual, the dual tangent hyperplane recovers the preimage wherever the Gauss differential has full rank. So points with multiple preimages form a proper closed subset after taking closure. The fourth direction lies in their common tangent hyperplane, adding at most two parameters modulo their span. This proves the bound seven in either case. Adding at most two parameters of automorphisms still gives less than ten.

Thus $T$ is separable. The derivative test above proves smoothness of the surface. The three points at $z=t=0$ are Eckardt points. Indeed at such a point $[x_0:y_0:0:0]$ put $c=A x_0^3=-B y_0^3$ and substitute $x=x_0(r+s),y=y_0(r-s)$. The terms involving $r$ are exactly $r^2(6c s+3x_0y_0\ell)$. Thus on the tangent plane the equation reduces to a binary cubic through the vertex, giving three lines. They are distinct since a repeated line in a plane section would force a singularity somewhere on it, at a zero of the remaining normal derivative.

## 4. Codimension-two failures for the sieve

The scalar-cube locus for $F|_U$, including zero, has dimension at most eight. Indeed a triple root $v$ lies in $X$, and the other direction is isotropic for $B_v$ on $\ker D_v/\langle v\rangle$, of dimension five. This gives at most $5+3$ parameters when the quadric is nonzero. The rank-two exceptional stratum of $v$ has dimension at most zero.

On the separable-binary locus a geometrically reducible surface in our family is a union of three distinct planes meeting at a point or along a line. To see this, a linear factor over the algebraic closure restricts on $U$ to a factor of $A x^3+B y^3$ with both coefficients nonzero. Substitution of $x=m y+h(z,t)$ with $A m^3+B=0$ yields $h=-\ell/(A m)$ from the $y^2$ term, and the $y$ term then vanishes. The constant term gives $G=-\ell^3/(AB)$, exactly the three-cubes factorization. This includes the case $\ell=G=0$.

We bound all such four-spaces $S$ inside $V$ by at most four parameters, so their two-spaces $U$ have dimension at most $4+4=8$.

First, planes $\Pi\subset X$ vary in dimension at most two. Their normal bundle in $X$ is the kernel of $\mathcal O_\Pi(1)^4\to\mathcal O_\Pi(3)$ given by four quadrics on the plane, with no common zero. If they are independent the linear multiples fill the ten cubics, since three general ones form a regular sequence and the fourth kills the degree-three socle of the Artinian complete intersection by its perfect pairing. The tangent dimension is $12-10=2$. If the quadrics span just three dimensions, the independent three are a regular sequence and have no linear syzygies. Thus the tangent dimension is three, all deformations being maps $p\mapsto \lambda(p)v$ modulo the vector plane $P$ of $\Pi$, where $v$ spans the kernel of the restriction $V/P\to\operatorname{Sym}^2P^*$ given by $B(-,P,P)$. Two or fewer quadrics cannot be base-point free.

If a family of dimension three existed, at its general point all these tangent variations would occur and the kernel vector $v$ could be chosen along the family. Differentiating $B(v,P,P)=0$ along $\lambda v$ shows that the three-space of quadrics on $P$ contains every product of $B(v,v,-)|_P$ with a linear form. A nonzero such factor contradicts base-point freeness, so $B(v,v,P)=0$ identically along the family. The first differentiation now also shows that $dv$ lies in $P+\langle v\rangle$. Differentiating $B(v,v,P)=0$ thus forces $F(v)=0$. But then $P+\langle v\rangle$ gives a projective three-space on $X$, impossible since the three normal quadrics on that three-space have a common zero.

For fixed $\Pi$ choose a fourth direction $z$ modulo $P$ to form $S$. Whenever the section on $\mathbf P S$ is three planes as above with one of them $\Pi$, the quadric $B(z,-,-)|_P$ is a product of linear forms, hence singular. This costs at least one condition on the projective three-space of choices of $z$ by Bertini's smoothness theorem for the base-point-free system of normal quadrics on $\Pi$. At most two parameters remain, proving the asserted bound.

## 5. Arithmetic consequences and the remaining problem

Take the two bad loci above with their closures, pull them back to the fourteen-dimensional two-column matrix space, and include the dependent matrices. This gives codimension at least two. The same exclusions suffice modulo every sufficiently large prime: the parameter spaces, their incidences and projections spread out after inverting finitely many primes. Equivalently the projective incidence of $U\subset S$ with the restriction on $S$ a product of three linear forms is closed after including the zero restriction.

At each of the finitely many other primes use local solubility on the smooth $X$ to prescribe a transverse local root of $F|_U$. At every remaining prime outside the bad loci any inseparable binary restriction has a simple rational root, while in the separable case every reduced $S$ gives a geometrically integral cubic surface. To see the latter assertion, choose saturated bases of the two-spaces over the local rings of their fields. The diagonal axes remain distinct on reduction by the binary discriminant, and the conditions defining $M_U$ remain independent, so the reductions of $U,W$ are disjoint. A reducible restriction was excluded above. Uniform Lang–Weil on the smooth locus and Hensel lifting supply points in every completion. Archimedean places are automatic.

Consequently [Poonen–Stoll, Lemma 2](https://math.mit.edu/~poonen/papers/pennstate.pdf#page=2) and the ordinary finite congruence sieve as in §5 of octonary-quintic-point-proposal.md give positive density in integral boxes for these local conditions. The remaining open conditions and the Hilbert irreducibility requirements remove a set of density zero. Use the geometrically connected degree-32 cover, pulled back to the independent two-column matrices, and require it to remain a field after adjoining $\zeta_3$. This is an irreducible degree-64 specialization requirement over $\mathbf Q$ since the original cover is geometrically connected. We obtain a degree-32 field $K$ not containing $\zeta_3$, and the chosen surface has the asserted local points.

A $K$-point is sufficient by §6 of octonary-quintic-point-proposal.md. Briefly, first descend the quadratic choice of axes by secants on $X$. Since all sixteen lines are conjugate, $X$ has a point over every line field. After choosing a root of the quintic determinant, a ruling of the associated rank-four quadric is available over a tower of quadratic extensions. Its degenerate residual conics give a line after extensions of degrees one, two or four followed by at most a quadratic extension. Descend those by the [cubic-surface theorem](https://arxiv.org/pdf/2609.15930v3#page=2) on the rational span of a quartic point, then descend the initial quintic by quintic-descent-proposal.md. This applies also to the exceptional case where $G$ was identically zero or generically inseparable.

For the smooth Hesse section, fixing $[z:t]$ and scaling by an auxiliary coordinate yields a pencil of plane cubics. On each smooth general member the action $(x,y)\mapsto(\zeta_3 x,\zeta_3^{-1}y)$ is fixed-point free, as its only possible fixed points are coordinate vertices, excluded when $ABG\ne0$. Hence it acts by translations on the genus-one curve and gives a rational subgroup scheme of order three on its Jacobian. This says nothing by itself about whether **some** member of the pencil is soluble. Diagonal-surface criteria do not apply with the extra mixed term. The missing step is to ensure solubility of one of the selected locally soluble Hesse sections, possibly by imposing appropriate further local conditions. The reduction is not an asserted Hasse theorem for smooth septenary cubics.

## 6. Explicit line fields and two further Hasse cases

This section applies over any number field $k$ to a smooth section as above, with $\ell\ne0$. Take $\ell=t$ as coordinate. If $G(1,0)=0$ the surface has a $k$-point immediately. Otherwise put $g=G(1,0)$ and
\[
 m=1/(ABg),\qquad
 H(Z)=G(Z,1)/g+m,\qquad 
 P(Z)=H(Z)+\operatorname{disc}(H)/(27m).
\]
The monic cubic $H$ is separable. Also $P$ is separable since
\[
 \operatorname{disc}(P)=
 -\operatorname{disc}(H)\operatorname{disc}(H-m)/(27m^2).
\]
This follows by depressing $H$ and using the discriminant $-4p^3-27q^2$ of $Z^3+pZ+q$.

Let $R_i$ range over the roots of $R^3=A^2 B$, and write $r_j$ for the roots of $H$. Put
\[
 u_i=R_i x+(AB/R_i)y-t .
\]
Then $\sum_i u_i=-3t$, and the surface equation is exactly
\[
 \prod_i u_i=-ABg\prod_j(z-r_j t).
\]
The nine lines $u_i=z-r_jt=0$ form one grid. All eighteen remaining lines are as follows. Choose a root $d$ of $P$ and a bijection $\sigma$ of the three $i$-labels to the three $j$-labels. Set
\[
 c_j(d)=3(r_j-d)/H'(r_j),\qquad
 u_i=c_{\sigma(i)}(d)(z-r_{\sigma(i)}t).
\]
Indeed $\sum c_j=0$ and $\sum r_j c_j=3$ by Lagrange interpolation, while $\prod c_j=27H(d)/\operatorname{disc}(H)=-ABg$. Thus the equations are consistent and express $x,y$ linearly in $z,t$. These give eighteen distinct lines: their nonzero coefficients identify the assigned root for each $i$ and then $d$. None is a grid line since $z,t$ are unrestricted. This accounts for all 27 lines and their Galois action without a further extension.

Two elementary consequences follow if the surface is everywhere locally soluble.

* If $P$ has a rational root, fix it. The three even bijections are preserved as a set after at most a quadratic extension, by killing the relative sign of the actions on $R_i,r_j$. Their lines are pairwise skew. Indeed any intersection would make the three values $c_j(d)(z-r_j t)$ equal. It would follow that $(Z-d)(z-Zt)$ is proportional to $H'(Z)$, since the identities hold at three distinct arguments. The proportionality coefficient cannot be zero for nonzero $(z,t)$, and $H'(d)=P'(d)\ne0$, a contradiction.
* If after a tower of quadratic extensions the root sets of $R^3-A^2B$ and $H$ have a Galois-equivariant matching, the three corresponding grid lines are a stable skew triple. Indeed two distinct matched lines force $z=t=0$ and then $x=y=0$ at any putative intersection.

A Galois-stable skew triple contracts to a degree-six del Pezzo surface over the same field, by the equivariance of the contraction or by the complete series of the pullback of its anticanonical divisor. The six exceptional lines there form a hexagon, so after at most one more quadratic extension a triple of alternate lines is preserved. Contract them to a form of the projective plane. This Severi–Brauer surface has points in every completion, hence splits by the Brauer–Hasse–Noether theorem. A rational point off the contracted loci lifts back, and secants descend the quadratic steps. Thus in either case the Hesse surface has a $k$-point.

For orientation, after adjoining the square roots of all three cubic discriminants the arithmetic permutations become translations $i\mapsto i+a,\ j\mapsto j+b,\ d\mapsto d+c$ in suitable cyclic labels. On the eighteen residual lines with assignment $j=\epsilon i+n$ the two coordinates $(n,d)$ translate by $(b-\epsilon a,c)$. The case $a=0$ is soluble directly by the original binary form after this base change. The two tests above dispose respectively of $c=0$ and $b=\pm a$, interpreted as identities of characters. They do not treat the case of three independent translations, among other possibilities.

## 7. Arranging the three sign characters

For the smooth septenary construction we can impose that the square classes of the discriminants of $G$ and $T=G+\ell^3/(AB)$ remain independent geometrically on the degree-32 cover. The assertion is about the **ordered** axes of $U$. We prove it here by exhibiting valuations on this cover, without assuming that the fixed septenary cubic is generic in its coefficients.

### A special line on the original cubic

Let $\mathbf P E$ be a line on $X$, and put $K_E=\ker B(E,E,-)$. Generically the three covectors have rank three. We claim there is a line $E=\langle v,w\rangle$ for which they have rank three, with $B_v$ nonsingular, and a vector $x\in K_E$ independent of $E$ satisfying
\[
 B(E,x,x)=0,\quad F(x)\ne0,\quad B(v,x,-)|_{K_E}\ne0.
\]
For this purpose consider the six-dimensional scheme of lines of $X$. At each line the normal bundle is the kernel of $\mathcal O(1)^5\to\mathcal O(3)$ given by five quadrics with no base point. Their linear multiples span the cubics on the line, since two relatively prime quadrics suffice. Thus the scheme is smooth of dimension $10-4=6$. It is nonempty for instance by intersecting the two equations for lines through a smooth point in its projectivized tangent directions. Lines of rank less than three for $B(E,E,-)$ have dimension at most three. Indeed the rank must then be two, and on this line the finite Gauss map has degree two onto a line. The locus of points of $X$ with a second Gauss preimage has dimension at most four by biduality, and a general such pair on the line determines it. Lines lying on a plane in $X$ vary in dimension at most four by §4.

On the rank-three locus put $T_E=K_E/E$, of dimension two. The two binary forms $B(e,-,-)|_{T_E}$, indexed by $e\in E$, have a common zero precisely where their resultant vanishes. The resultant is a section of
\[
 (\det E^*)^2\otimes(\det T_E^*)^4=(\det E^*)^{10}
\]
up to a constant one-space. Indeed $\det K_E=(\det E)^3$ up to constants by the exact sequence with quotient $\operatorname{Sym}^2 E^*$. There is a family of lines of dimension at least five where the resultant vanishes. This is immediate if it vanishes identically on a component. Otherwise the section extends across the excluded locus by smoothness, and its ample bundle forces a nonempty divisor on the projective component.

For a general line of this family there is no containing plane on $X$. Hence at any common root $x$ we have $F(x)\ne0$. We may assume some common root is not a common radical vector. Otherwise on a dominating stratum mark a common radical vector and lift it to $K_E$. The tangent directions $e\mapsto\lambda(e)x$ for $\lambda\in E^*$ form a two-space of first-order line deformations, since $x\in K_E$. The family has codimension at most one, so one nonzero such direction lifts to the marked stratum by generic smoothness. Differentiating $B(E,E,x)=0$ gives $dx\in K_E$, since $B(E,x,x)=0$. Differentiating $B(e,x,x)=0$ now gives $\lambda(e)F(x)=0$ by the common radical condition, a contradiction.

Any family of lines of dimension at least five on $X$ covers $X$. Indeed if its swept locus has dimension $d<5$, the directions through a general point of that locus have dimension at least $6-d$ in the projectivized tangent space of dimension $d-1$. This forces $d=4$. The general point $v$ of the locus has $\operatorname{rank} B_v\ge6$ by the rank bounds. On the five-space $\ker D_v/\langle v\rangle$ the induced form has rank at least four, so the four-space tangent to the swept locus is not totally isotropic. Its directions contain a surface in the resulting quadric in $\mathbf P^3$. Thus $X$ contains either a projective three-space or a quadric hypersurface in a projective four-space. The latter would leave a residual three-space as well. Both are impossible for smooth $X$ as in §4. Consequently on a general line of the family a general $v$ has $B_v$ nonsingular and $B(v,x,-)|_{K_E}\ne0$, completing the claim.

### A transverse configuration

Use this $v,w,x$. In particular $a=F(x)\ne0$. The five covectors
\[
 D_v,\ B(v,w,-),\ D_w,\ B(x,v,-),\ D_x
\]
are independent. Indeed the first three cut $K_E$, the fourth is nonzero on it, and $D_x$ is nonzero on $x$ while the other four annihilate $x$. Choose $d$ on which they take values $(0,0,1,0,0)$. Put
\[
 M_0=\ker D_x\cap\ker D_v\cap\ker B(x,v,-),\qquad R_0=M_0/\langle v\rangle .
\]
The form induced by $B_v$ on this three-space is nonsingular by reducing $\ker D_v/\langle v\rangle$ by the isotropic direction $x$ and using $D_x$ to fix the lift. Thus $\beta=B_v(d,d)\ne0$ since $w$ is isotropic, $B_v(w,d)=0$ and $d$ is independent of $v,w$ by $D_w(d)=1$.

We can arrange $\gamma=B(x,w,d)\ne0$. Indeed replace $x$ by $x+r w$ and $d$ by
\[
 d-(2r\gamma+r^2)x/a .
\]
This preserves the five required values and replaces $\gamma$ by $\gamma+r$. Now $[w]\in\mathbf P R_0$ is a transverse common zero of $B_v,B_x$ since $d$ is the first conic's tangent direction and $\gamma\ne0$.

Holding $v$ fixed, vary $x,w$ subject to
\[
 D_v(x)=D_v(w)=0,\quad B_v(x,x)=B_v(w,w)=B_v(x,w)=0,\quad
 D_x(w)=D_w(x)=0.
\]
Here $F(w)$ is allowed to vary and indeed has nonzero derivative. For detail, work modulo $v$ on the nonsingular five-space for $B_v$. Independent ordered isotropic orthogonal pairs form a smooth variety. On it the last two equations have independent derivatives, since varying $w$ by $x$ gives derivative $(a,0)$ and varying $x$ by $d$ gives $(2\gamma,1)$. Varying $w$ by $d$ gives $dF(w)=3$ and can be corrected using the two previous variations, neither of which changes $F(w)$ to first order. These tangent directions also work with arbitrary lifts, since the equations on the isotropic locus are unchanged by shifts by $v$. We therefore have a smooth formal family in which $F(w)$ is a local coordinate. The vector $d$ varies regularly by solving the five independent linear equations. In particular we may let $F(w)=\kappa\delta+\kappa_2\delta^2+\kappa_3\delta^3+\cdots$ with the other formal parameters fixed.

### Lifting the line and comparing the binary discriminants

Introduce $\epsilon=\delta^2$. Keeping $x$ as first axis, move the second axis to
\[
 y=v+\epsilon^2 l+O(\epsilon^4),\qquad D_v(l)=\beta/3,\quad
 D_x(y)=B_x(y,y)=0.
\]
This is possible by the independence above, taking $l$ also killed by $D_x,B(x,v,-)$. We use the formal family of $x,w,d,\beta$ just constructed, so $F(y)=\epsilon^2\beta+O(\epsilon^4)$. Set $M=\ker D_x\cap\ker D_y$ and lift $v$ to $v_0=v+O(\epsilon^2)$ in $M$ with $B(x,y,v_0)=0$. This can be done by the same linear independence.

There is a lifted common line in $M$ of the form
\[
 W=\langle w',v'\rangle,\qquad w'=w+O(\epsilon),\qquad v'=v_0+\epsilon d',\quad d'=d+O(\epsilon).
\]
Choose the two normalizing linear forms varying with $\delta$ to be dual to $v,w$ and to annihilate $d$ at $\epsilon=0$, so that the given representatives are attained. To justify the lift, normalize $w'$ modulo $v_0$ and scalar, and $d'$ modulo $v_0,w'$ within $M$. For the two quadrics $B_x,B_y$, impose vanishing on $w',w'$ and $w',v'$ and $v',v'$. Keep the first two equations, keep the $B_x$ mixed equation and divide the $B_y$ mixed equation by $\epsilon$. Divide the two last equations by $\epsilon$ and $\epsilon^2$, respectively. Reduction then gives
\[
 B_x(w,w)=B_v(w,w)=B_x(w,v)=0,\quad
 B_v(w,d)=0,\quad B_x(v,d)=0,\quad B_v(d,d)=\beta .
\]
In the last equation one uses $B_y(v_0,v_0)=-\epsilon^2\beta+O(\epsilon^4)$ by $D_y(v_0)=0$. The first three equations select the transverse common zero in $\mathbf P R_0$, while the other three select a nonzero tangent vector modulo $v,w$ with prescribed nonzero norm. Their differentials are independent. The formal implicit function theorem gives the lift. The calculation can first be made with $\epsilon$ independent of $\delta$ and then specialized.

Use coordinates on $W$ given by $w',v'$. The four coefficients of $G=F|_W$ in descending order are
\[
 A_0=F(w)+O(\delta^2),\quad B_0=3\delta^2+O(\delta^4),\quad
 C_0=O(\delta^4),\quad D_0=\beta\delta^4+O(\delta^6).
\]
Here $D_w(d)=1$, $B_y(w',w')=0$, and the leading value of $F(v')$ follows by putting $e'=v'-y$. The mixed conditions give $D_y(e')=-F(y)$ and $B_y(e',e')=F(y)$, hence $F(v')=F(y)+F(e')$. Furthermore
\[
 \ell(w')=2B(x,y,w')=-2\gamma\delta^2+O(\delta^4),\qquad
 \ell(v')=O(\delta^4).
\]
The first estimate uses $B_x(w',v')=0$, the second $B_x(v',v')=0$. Thus adding $\ell^3/(F(x)F(y))$ to obtain $T$ changes the first coefficient by
\[
 -\frac{8\gamma^3}{a\beta}\delta^2+O(\delta^4)
\]
and the remaining coefficients by $O(\delta^4),O(\delta^6),O(\delta^8)$. The symbols $a,\beta,\gamma$ in these estimates may vary as units in $\delta$.

With $\beta_0$ the initial value of $\beta$, the coefficient of $\delta^{10}$ in each discriminant is
\[
 -108\beta_0-27\kappa^2\beta_0^2.
\]
Only $-4B_0^3D_0$ and $-27A_0^2D_0^2$ contribute. Choose $\kappa^2=-4/\beta_0$. Now at order eleven the two discriminants differ by the change of $-27A_0^2D_0^2$ alone, which is nonzero by the displayed first-coefficient difference. Moreover each order-eleven coefficient changes by $-54\kappa\beta_0^2$ times a change in $\kappa_2$; all other contributions there depend only on the lower jets. Thus exactly one can be made zero, at our choice. Its order-twelve coefficient can likewise be made nonzero by varying $\kappa_3$. We have produced both valuation pairs $(11,12)$ and $(12,11)$.

The arcs can be made dominant on the ordered cover by sufficiently high-order perturbations of the ordered pair $(x,y)$ in the smooth locus $D_x(y)=D_y(x)=0$, with independent transcendental coefficients in local coordinates. Such perturbations preserve the leading coefficients and the simple solutions of the divided line equations. More explicitly the reduction at $(x,v)$ is smooth since $D_x$ and $B(x,v,-)$ are independent as differentials in $y$. The perturbed $M$ and $v_0$ are still obtained by solving the same independent systems, and changes of sufficiently high order remain arbitrarily high after the finitely many divisions. Dominance on the ordered pair space suffices by finiteness and geometric connectedness of the line cover over its generic point. Hence the valuation pairs prove independence modulo squares, including on the ordered cover.

### The three cubic Galois groups and the rotation characters

The cubic $R^3=A^2B$ is irreducible on the geometric ordered cover by the same arc, since $F(y)=B$ has valuation four. The binary $T$ is irreducible there as well. Indeed use the smooth deformation of the transverse configuration to choose $F(w)$ nonzero before taking the $\epsilon$-arc. This maintains the required open conditions by construction. Then in the basis $w',v'$ the coefficients of $T$ have respective valuations $0,\ge1,\ge2,2$ in $\epsilon$. The Newton polygon gives root valuations $2/3$, impossible for a root over the rational function field along a dominant arc. As before one may perturb at arbitrarily high order to ensure dominance.

Now impose Hilbert irreducibility also on the normal splitting data for the three cubics over the marked field. This is again a finite-cover condition: take an integral model of the composite splitting field over the connected marked cover, and require the full degree over the original matrix parameters on specialization. Since all actions are unramified off a proper closed set, the specialized marked field then carries the same splitting groups. The original exclusions, local solubility and avoidance of $\zeta_3$ are preserved simultaneously.

Over the resulting number field $K$ the three signs
\[
 \chi,\quad \epsilon_H,\quad \epsilon_P
\]
are independent, since $\chi$ is the sign of $R^3-A^2B$, and $\epsilon_P=\chi\epsilon_H\epsilon_G$ by §6. The geometric independence of the signs of $T,G$ proved above is unchanged by changing to the monic coordinates, since a binary cubic discriminant scales by the fourth power of the scalar and the sixth power of the coordinate determinant. If $P$ is reducible, §6 already supplies the rational point. Otherwise all three cubics are irreducible. Their combined splitting group over $K$ is then $S_3^3$. Indeed on the common kernel of the signs the rotations form a vector subspace of $\mathbf F_3^3$ stable under three independent sign changes. Each projection is nonzero since otherwise the corresponding cubic's splitting group would be a quotient of a two-group. Thus all the rotations occur, and the signs supply the rest.

Replace $K$ by the biquadratic extension cut out by $\chi\epsilon_H,\chi\epsilon_P$. The cyclotomic character is still nontrivial and the combined splitting group is now $\mathbf F_3^3\rtimes\langle-1\rangle$ with simultaneous inversion. This replacement is harmless for solubility by secants. With labels chosen as in §6 so the common involution negates all three, write $a,b,c$ for the affine shifts on the three root lists. They give independent characters in $H^1(K,\mathbf F_3(\chi))$ over the new field.

## 8. The lattice marking

For the geometric lines in §6 take cyclic labels $i,j,k$ on the roots of $R^3-A^2B,H,P$. The grid lines have coordinates $(p,q)=(j-i,j+i)$. The two remaining grids have coordinates $(p,k)$ for assignment $j=i+p$ and $(q,k)$ for assignment $j=-i+q$. Within each grid, distinct lines meet if and only if **both** coordinates differ. Between two grids the lines meet exactly when the shared coordinate agrees.

Here is a direct check. For the original grid the original row and column incidences are exactly the stated rule. A residual line meets a grid line exactly when its assignment matches the assigned pair. Two residual lines of the same parity with one matching coordinate are skew, by the arguments of §6 or, for identical assignments and different $d$, since the three equations would force all $z-r_j t=0$. Opposite-parity assignments agree in one index, say assigned to root $r_j$. If the two roots $d,d'$ are equal an intersection is obtained by equating the two other expressions $c_h(d)(z-r_h t)$, one homogeneous linear equation. If $d\ne d'$ the common index forces $z=r_jt$. Equating the remaining expressions then forces $d+d'$ to be the sum of the other two $r$'s, by the formula for $c_h$. The third root of $P$ would equal $r_j$, impossible. Each residual line therefore meets three original lines and three opposite-parity lines, and is skew to four same-parity lines. Since each line on a smooth cubic meets ten others, it meets all four remaining lines, as asserted.

In the orthogonal complement of the hyperplane class in the geometric Picard lattice take differences of lines in one grid varying only one label. The difference for a given ordered pair of values is independent of the other, fixed label by negative definiteness: it has square $-2$ and its pairing with the corresponding difference at any other fixed label is $-2$. Taking the difference in the other grid involving that label gives its negative. Differences for distinct labels are perpendicular by the same incidence calculation. Thus the three labels supply an orthogonal $A_2^3$ subsystem of the $E_6$ root lattice, of index three by determinants.

The three rotations on this marking are
\[
                 b-a,\qquad b+a,\qquad c.
\]
They are independent. On each $A_2$ permutation lattice, identifying the root $e_1-e_2$ with $1$ and its rotation with $\zeta_3$ makes cyclic shift multiplication by $\zeta_3$ and index negation negative conjugation. The index-three gluing to $E_6$ can be written with simultaneous equal residue coordinates after harmless sign choices: the gluing line in the discriminant group of $A_2^3$ is isotropic, hence has all three coordinates nonzero. This realizes exactly the rotation and involution conditions of neighbor-no-permutation.md, independently of that note's additional arithmetic hypotheses. It does **not** prove those additional hypotheses or imply solubility of the Hesse surfaces.

## 9. An old prime excluding the top class from the ordinary elliptic Selmer space

Here is a local sufficient condition for condition 1 of §6 of [neighbor-no-permutation.md](neighbor-no-permutation.md), assuming the geometric Kummer construction of [prym-affine.md](prym-affine.md). This calculation by itself does not show that every septenary cubic realizes the local input.

At a sufficiently large prime $p\equiv1\bmod3$, at a degree-one place of the marked field, write the Hesse surface
\[
  Ax^3+By^3+3xyz+G(z,t)=0,\qquad
  G(z,t)=Cz^3+p g(z,t),\qquad C=1/(8AB).
\]
Require $A,B$ units, $A/B$ a local cube, $g$ integral, $g(0,1)$ a unit, and $g(1,s)=0$ with simple reduction. The discriminant of $G$ is nonzero by the coefficient valuations. In §6 use the coordinate $Z=t/z$ and $m=(ABp g(0,1))^{-1}$. The monic cubic $H$ has integral quadratic and linear coefficients, and constant term $(9/8)m+O(1)$, where the error is integral. Its discriminant is $-27(9/8)^2m^2+O(m)$, a nonzero square, and the companion cubic $P$ has the same quadratic and linear terms and constant $(-9/64)m+O(1)$. Thus both have all roots of valuation $-1/3$ and square discriminant. The pure cubic $R^3=A^2B$ splits. The sign correction in §7 splits at this place, and all three internal characters $b-a,b+a,c$ of §8 are nonzero on inertia. The argument persists in every further extension of local degree prime to three.

Mark the plane $t=sz$. Its cubic has good reduction and is locally a split Fermat cubic after Fourier change of coordinates. Indeed take
\[
 X=x,\quad Y=(B/A)^{1/3}y,\quad Z=(2A(B/A)^{1/3})^{-1}z,\qquad
 U_i=X+\zeta^iY+\zeta^{-i} Z\quad(i\in\mathbf F_3).
\]
The equation divided by $A$ becomes $\sum_i U_i^3/3=0$. At this marked section the companion Jacobian $E$ has good reduction, the root and cyclotomic signs are trivial, and the companion flex class is zero locally. Moreover the section is a smooth point of the locus of equianharmonic plane sections: the Hesse ternary has a simple Aronhold zero at $8ABG(1,s)=1$ (its other Hesse zero is the diagonal case of vanishing mixed coefficient), and $g(1,s)$ has simple root. Here simple means in characteristic zero, sufficient for local approximation.

The grid lines of §6 with fixed first label $i$ and all second labels $j$ meet this section at the same point $P_i$ on $z=t=0$, since $G(1,s)+1/(AB)=9/(8AB)\ne0$. The three points correspond to $X=-\zeta^hY$ for the three choices of $h$. They are flexes lying on three different axes $U_h=0$ of the Fermat cubic. With any flex origin the triples on individual axes are the three cosets of $E[\lambda]$ in $E[3]$: multiplication of one coordinate by $\zeta$ fixes its axis triple pointwise and has linear part a primitive cube root on $E$. Thus nonzero differences of the $P_i$ are killed by $3$ and **not** by $\lambda$. As these flexes are collinear they are an affine line in $E[3]$; any indexing by $\mathbf F_3$ is affine.

Take the internal $A_2$ factor varying $p'=j-i$ at fixed $q'=j+i$, and denote a simple root in it by $e$ with internal coordinate $1$. For the line-restriction point $f_O\in E\otimes R=\operatorname{Hom}(\Lambda,E)$ in prym-affine.md we obtain
\[
 f_O(e)\in E[3]\setminus E[\lambda],\qquad f_O(\lambda_d e)=0.
\]
Indeed $i=(q'-p')/2$, so the three cyclically rotated differences all have the same image, and $\lambda_d$ is the difference of the two rotations.

Let $f$ be the image of $f_O$ on the neighbor lattice $R+\lambda\Lambda$. Use the positive internal eigenprojection $\pi$ of this particular factor as in §1 of [neighbor.md](neighbor.md). Multiplication by $\lambda$ clears its possible pole, and on the residual Kummer class $\theta=-\partial_\lambda f$ it gives the top coordinate $\gamma$ up to sign. By the trace-Hermitian pairing,
\[
        2(\lambda\pi) f=\lambda f_O(e)- f_O(\lambda_d e).
\]
Indeed on a coordinate $z$ the two pairings are $z+\overline z$ and $-\lambda_d(z-\overline z)$, with internal $\zeta_d$ sent to the external $\zeta$. This identity may be read on the 3-primary completion, where denominators prime to three are harmless. The right side is a nonzero $\lambda$-torsion point. Its $\lambda$-preimages are 3-torsion points outside $E[\lambda]$. On the untwisted good-reduction elliptic curve all are unramified; on the internal elliptic twist inertia acts through a nonidentity cube root of unity, so **none** of the preimages is inertia-fixed. Functoriality of the Kummer map therefore gives nonzero inertia restriction of $\gamma$. At a good prime away from 3 the untwisted elliptic Kummer image is unramified. Consequently $\gamma$ is excluded from the initial ordinary space called $B$ in neighbor-no-permutation.md.

All uses here are local at the marked place. The conclusion persists under sufficiently small local perturbation of a smooth marked section, by finite étaleness of the Kummer torsor, the line cover and the companion identifications. In particular one need not impose exact Fermat flex coincidences at global specializations.
