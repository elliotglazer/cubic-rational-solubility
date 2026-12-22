# The smooth senary case via lines on an auxiliary quadric threefold

Working proof, 21 December 2026. This is a geometric reduction for a smooth cubic fourfold and a check of the residual geometric image. The arithmetic step on a companion elliptic curve and a cubic Prym is separate. I do not assume an arithmetic Hasse principle for the resulting twists.

Let $X=\{F=0\}\subset\mathbf P(V)$, $\dim V=6$, be smooth and everywhere locally soluble over a number field, initially $\mathbf Q$. Put $F(u)=B(u,u,u)$ with $B$ symmetric trilinear, $B_x=B(x,-,-)$ and $D_x=B(x,x,-)$. We allow temporary towers of quadratic extensions. A point on $X$ over such a tower descends by the usual successive secants (if a conjugate pair spans a line on $X$, the line itself is rational). When the initial field lacks $\zeta_3$ we may keep it out throughout. All unqualified geometric statements are in characteristic zero over an algebraically closed field.

Choose a general $x$ with $a=F(x)\ne0$, put $H_x=\ker D_x$, and consider
\[
 Q_x=\{B_x(y,y)=0\}\subset\mathbf P H_x,\qquad S_x=X\cap Q_x.
\]
For any projective line $\mathbf P W\subset Q_x$, the plane through $x$ and that line has section
\[
                   a X_0^3+G_W(Y,Z)=0,\qquad G_W=F|_W .
\]
Here $X_0$ is the coordinate along $x$. Thus we can work with the entire three-dimensional variety of these lines. The key facts are that ordering the roots of $G_W$ gives a smooth threefold with zero first mod-three cohomology and that the three ramification divisors have exactly one dependence modulo three. No additional $E_6$ lattice occurs.

## 1. The auxiliary K3 and its variations

The polar morphism $[y]\mapsto [D_y]$ is finite (its pulled-back hyperplane bundle is ample) and its differential has rank $\operatorname{rank}B_y-1$. On $X$ the Gauss differential has rank $\operatorname{rank}B_y-2$. By separability on each stratum the rank-$r$ locus therefore has dimension at most $r-1$ in the ambient space and $r-2$ in $X$. In particular $B_x$ is nonsingular for general $x$.

**Uniform codimension-one assertion.** Outside a closed subset of codimension at least two in the space of $x$ we have a geometrically integral complete intersection surface $S_x$ smooth away from finitely many points. It is smooth for general $x$.

Indeed the rank bounds imply that away from codimension two either $x\notin X$ has rank at least five or $x\in X$ has rank six. In either case $B_x$ on $H_x$ has rank at least four, so $Q_x$ is integral with at most one singular point. Consider $y\in S_x$ where the three defining covectors $D_x,B(x,y,-),D_y$ are dependent. If the first two are dependent we are at the vertex of $Q_x$. If $x\notin X$, evaluating at $x$ gives $D_y$ proportional to $B(x,y,-)$, and thus
\[
                    x\in \langle y\rangle+\ker B_y.
\]
The total incidence in $(x,y)$ has dimension at most $(r-2)+(6-r)=4$ by stratifying by the rank $r$ at $y$. Thus outside codimension two in $\mathbf P^5$ these extra singular points are finite, and a general $x$ has none.

For general $x\in X$ there is a separate simple argument. On $Q_x$ the restriction of $F$ is constant modulo the $x$-coordinate, so $S_x$ is the cone on the scheme of lines of $X$ through $x$. A line $E$ on $X$ for which $\dim B(E,E,-)<3$ has dimension two for this span, since the normal quadrics are base-point free. The Gauss map on that line is then two-to-one onto a line. Such lines vary in dimension at most two: the locus in $X$ with a second Gauss preimage has dimension at most three by biduality, all Gauss fibres are finite, and a general such pair on the line determines it. Remove one parameter for marking the first point on the line. Thus a general $x\in X$ lies on no such line. At a singular point of the line-direction scheme the covectors $D_x,B(x,y,-),D_y$ would be dependent for a line $\langle x,y\rangle$, impossible. Hence the cone is smooth off its vertex.

These arguments also exclude identically zero restrictions to $Q_x$ in the asserted ranges, since those would give dependent covectors everywhere. The resulting surface is geometrically integral: it is a projective complete intersection, connected by the Koszul sequence, and normal by Serre's criterion (regular in codimension one and Cohen–Macaulay). In the smooth general case it is a $(2,3)$ K3 surface by adjunction and the same Koszul sequence. Write $Q=Q_x$, $S=S_x$ for general $x$.

**Absence of lines on $S$.** The Fano scheme of lines of $X$ is smooth of dimension four. Indeed the four normal quadrics on a line have no base point, so the linear multiples of two coprime members already span all four cubics on the line. Suppose a line $E$ in $X$ lies on $S_x$. Then
\[
 x\in K_E=\ker B(E,E,-),\qquad B(E,x,x)=0 .
\]
Here $x\notin E$ since $a\ne0$, and the same conditions hold under arbitrary shifts of $x$ by $E$. In the rank-three case $\dim K_E=3$. The family of such admissible lines has dimension at most two. Otherwise take a general smooth stratum of dimension at least three. Every infinitesimal variation $e\mapsto\lambda(e)x\bmod E$ for $\lambda\in E^*$ is tangent to the full Fano scheme. So some nonzero such variation lifts to the stratum together with $x$ by generic smoothness, since codimension is at most one. Differentiating $B(E,E,x)=0$ gives $\dot x\in K_E$. Differentiating $B(E,x,x)=0$ then gives $\lambda(e)F(x)=0$, since $K_E=E+\langle x\rangle$, a contradiction.

In the rank-two case $\dim K_E=4$ and the family of lines has dimension at most two by the preceding Gauss argument. Unless both $B(e,-,-)|_{K_E}$ vanish identically, the possible $[x]$ for each line have dimension at most two. In the exceptional case the restriction $F|_{K_E}$ is a binary cubic on $K_E/E$. It is nonzero and separable, since a repeated factor (or zero restriction) would give a whole projective plane with gradient vanishing on $K_E$, and the remaining two normal quadrics would have a common zero. The three distinct planes it gives lie on $X$ and meet along $E$. There are finitely many planes on a smooth cubic fourfold: the three normal quadrics of each are a base-point-free regular sequence and hence have no linear syzygy, so its tangent space in the scheme of planes vanishes. This leaves finitely many exceptional $E$. In every case the total image in $[x]$ has dimension at most four, as desired.

## 2. The ordered threefold

Over the geometric field identify $Q$ with the Lagrangian Grassmannian of two-planes in a four-dimensional symplectic space $V_4$ via Plücker. Write $\mathscr E$ for its tautological rank-two bundle with determinant $\mathcal O_Q(-1)$. An isotropic line on $Q$ consists of planes containing some one-space $s\subset V_4$ and contained in $s^\perp$. These are all the lines: two distinct planes corresponding to points of a Grassmannian line have a common one-space. Thus the parameter space is $\mathcal P=\mathbf P V_4$. With $H$ its hyperplane class the rank-two bundle of lines $W$ in Plücker coordinates is
\[
           \mathscr W=\mathcal O_{\mathcal P}(-1)\otimes\mathscr N,\qquad
           \mathscr N=s^\perp/s,\qquad \det\mathscr W=\mathcal O(-2).
\]
One has $0\to\mathcal O(-1)\to\Omega^1_{\mathcal P}(1)\to\mathscr N\to0$ from the symplectic form. These formulas are also elementary from the flags $s\subset\mathscr E_y\subset s^\perp$.

Use projective bundles of lines. The incidence of a line with one marked root of its binary cubic is
\[
        U=\mathbf P_S(\mathscr E|_S)\subset \mathbf P_{\mathcal P}(\mathscr W).
\]
It is smooth. With $L$ the pullback of $\mathcal O_S(1)$ and $H$ the pullback from $\mathcal P$, the two projective-bundle tautological duals in this display are $H$ and $L$, respectively. Thus $K_U=L-2H$. The map $U\to\mathcal P$ is finite flat of degree three since $S$ contains no line. In particular $H$ is ample. The incidence $U$ is given on the right by the section of $3L$ cutting out $F$.

On $U$ let $A$ denote the condition that the marked root $y$ is double or triple. With $w$ a complementary vector to $y$ on the line, this is $D_y(w)=0$. On $A$ let $T$ denote the condition that the root is triple, namely $B_y(w,w)=0$. As the quotient $\mathscr W/\langle y\rangle$ has class $-2H+L$, these are sections of
\[
                A\sim L+2H,\qquad T\sim J|_A,\quad J=4H-L .
\]

**Versality.** At a double root the first-order perturbation of its constant coefficient is available because lines with a marked point map smoothly to $Q$ and $S$ is smooth. At a triple root we also need independent variation of its linear coefficient with the constant one held fixed. Put $w_0=B_x^{-1}D_y$ using the nonsingular form on $V$. It lies in $H_x$ since $D_y(x)=0$ and is perpendicular to $y$ since $F(y)=0$. It is independent of $y$ since $S$ is smooth. Lines on $Q$ through $y$ form the conic of null directions in $y^\perp/\langle y\rangle$ inside $H_x$. Varying the line on that conic gives the desired linear coefficient unless $D_y$ cuts it tangentially at $w$. The exceptional case is precisely $D_y(w_0)=0$ with $w=w_0$ after an allowed change of lift and scale.

In that case varying $y$ in $S$, with the line lifted arbitrarily, gives differential $2B(y,w_0,\dot y)$ of $D_y(w)$: the term $D_y(\dot w)$ is $-B_x(\dot y,w_0)=-D_y(\dot y)=0$. Suppose this differential vanishes on $S$. Then
\[
 B(y,w_0,-)=bB(x,y,-)+cD_y ,
\]
since the possible additional $D_x$ coefficient vanishes by evaluation at $x$. This bad incidence cannot dominate the space of $x$. Otherwise at a general point we may lift arbitrary variations of $x$ to it by generic smoothness. Differentiating $D_y(w_0)=D_y B_x^{-1}D_y=0$ gives
\[
       0=4B(y,w_0,\dot y)-D_{w_0}(\dot x)
        =-2bD_y(\dot x)-D_{w_0}(\dot x)
\]
by varying $B_x(y,y)=F(y)=0$. This forces $D_{w_0}=-2bD_y$, contradicting $F(w_0)\ne0$ (the line is not on $S$ and the marked root is triple). Hence the two variations are independent for general $x$ throughout the triple locus.

The cubic is therefore locally the usual universal one-parameter simple collision at a double root, and the universal depressed cubic $z^3+pz+q$ times an extra smooth parameter at a triple root. This follows by choosing coordinates with finite roots, making monic, and translating to eliminate the quadratic term. It follows that $A$ and $T$ are smooth of the indicated codimensions, whenever present. The divisor $A$ is ample and nonempty, and connected by Kodaira vanishing. The curve $T$ is nonempty since
\[
              H A J=8H^3+2H^2L-HL^2=24+12-6=30.
\]
We used $H^3=3$, $H^2L=HL^2=6$, by the finite cover and the projective bundle over $S$.

The cover $B_0$ ordering all three roots is smooth by these local models. In particular at a triple root it has transverse parameters $r_1+r_2+r_3=0$ in the local roots. The monodromy there gives $S_3$, hence the cover is connected. Write $L_i$ for the evaluations and $R_i$ for the divisor where the other two roots coincide. Each $R_i$ is isomorphic to $A$, via the repeated root. The three divisors meet pairwise along the triple curve $T$, the fixed locus of the cyclic order-three permutation.

## 3. Two cohomology calculations on the triple curve

We have
\[
             H^0(T,\mathcal O_T)=k,\qquad H^0(T,\mathcal O_T(K_U))=0 .
\]
Here $k$ in this display is the algebraically closed geometric field. In particular $T$ is connected and $K_U|_T$ is nontrivial.

For the first equality use $H^1(A,-J)=0$. By the restriction sequence from $U$ this follows from $H^1(U,-J)=0$ and $H^2(U,-6H)=0$. The latter is Kodaira vanishing by duality. The former is dual to $H^2(U,2H)$, whose dual on the K3 base is $H^0(S,\operatorname{Sym}^2\mathscr E)=0$. Indeed two disjoint tautological two-spaces on $S$ suffice: any section would give a constant tensor belonging to the squares of both. Such spaces exist because a plane in the family meeting one given plane lies in a hyperplane section of $Q$, and $S$ spans its ambient space.

For the second equality $H^0(U,K_U)=0$ by the $\mathbf P^1$ fibres. By the two restriction sequences it suffices to check
\[
 H^1(U,K_U-A)=0,\qquad H^1(U,K_U-J)=0,\qquad H^2(U,K_U-6H)=0 .
\]
By duality these ask for $H^2(U,A)=H^2(U,J)=H^1(U,6H)=0$. On the K3 the first one follows from $H^0(S,\operatorname{Sym}^2\mathscr E(-1))=0$ by inclusion in a sum of negative line bundles. The second is dual on the K3 to $H^0(S,\operatorname{Sym}^4\mathscr E(1))=H^0(U,4H-3L)$ using the rank-two determinant identity. The hypersurface restriction sequence in $\mathbf P_{\mathcal P}(\mathscr W)$ injects this last space into
\[
 H^1(\mathbf P_{\mathcal P}(\mathscr W),4H-6L)
 =H^0(\mathcal P,\operatorname{Sym}^4\mathscr W\otimes\det\mathscr W(4))
 =H^0(\mathcal P,\operatorname{Sym}^4\mathscr N(-2))=0.
\]
The bundle $\mathscr N$ is trivial on a general projective line in $\mathcal P$: take a symplectic two-space in $V_4$, whose constant perpendicular identifies every $s^\perp/s$ along the line. These lines cover $\mathcal P$. Finally the same restriction sequence for $U\in |3L|$ gives
\[
 0\longrightarrow\mathcal O_{\mathcal P}
 \longrightarrow\pi_*\mathcal O_U
 \longrightarrow\mathscr W\otimes\det\mathscr W
 \longrightarrow0.
\]
After twisting by six the right term is $\mathscr N(3)$, with $H^1=0$ by the displayed sequence for $\mathscr N$ and the Euler sequence. This proves the claims.

## 4. The three ramification divisors and the first cohomology of the ordering

We have
\[
              R_i\sim 4H-L_i,\qquad
              R_1+R_2+R_3\sim6H,\qquad
              L_1+L_2+L_3\sim6H.
\]
For the first equality use the double cover of $U$ which orders the two roots residual to the chosen $i$-th one. Their quadratic is a section of $\operatorname{Sym}^2\mathscr W^*\otimes(\mathscr W/\langle y\rangle)^*$. Its square-root discriminant has divisor $R_i$ and bundle $\det\mathscr W^*\otimes(\mathscr W/\langle y\rangle)^*$ as asserted. These equalities hold integrally: on local binary frames the square-root discriminant with sign determined by an ordering is the leading coefficient times the difference of the residual roots, with the determinant transformation law under a frame change. For the second equality do the same with the binary cubic, giving the determinant bundle cubed. The third follows by addition.

**Exactly one relation modulo three.** The vectors $(d_i)\in\mathbf F_3^3$ for which $\sum d_i R_i$ is divisible by three in $\operatorname{Pic}(B_0)$ are precisely the constant vectors. Here is a proof, including the needed absence of 3-torsion.

First $H^1(B_0,\mathbf F_3)=0$. Work over $\mathbf C$. The quotient by any root transposition is $U$ and $H^1(U,\mathbf F_3)=0$ since $U$ is a projective bundle over a smooth complete intersection surface (weak Lefschetz). Taking invariants under a group of order two is exact in these coefficients, even for the branched quotient via the invariant direct image. Thus every transposition acts by $-1$ on $H^1(B_0,\mathbf F_3)$, so the three-cycle acts trivially. An invariant triple torsor admits a lift of the three-cycle commuting with the deck translations. Choose it to fix a point over the fixed curve $T$. Its cube is then the identity. Since $T$ is connected, it fixes every sheet on the entire fixed locus. The torsor descends to an ordinary unramified torsor on $Y=B_0/A_3$. Indeed near fixed points take small invariant neighborhoods over which the covering is trivial; the lift preserves each sheet. But $Y$ is the double cover of $\mathcal P=\mathbf P^3$ branched over the discriminant. Its plus part in degree one vanishes, and the minus part is $H_c^1$ of the discriminant complement with the sign local system. This is zero by Poincaré duality and the cohomological dimension bound for a smooth affine complex threefold: the discriminant is an ample hypersurface. The argument applies to the singular double quotient as well since the minus summand of the finite direct image is extension by zero and the higher direct images vanish. This proves the assertion and in particular $\operatorname{Pic}(B_0)[3]=0$ by Kummer.

If there were a nonconstant relation among the $R_i$ modulo three, subtract its image by a transposition of two unequal coordinates. Thus $L_1-L_2=3N$ in $\operatorname{Pic}(B_0)$ up to relabelling. With $\rho$ the cyclic permutation sending $L_1\mapsto L_2\mapsto L_3\mapsto L_1$, we obtain
\[
            3(1-\rho)N=L_1-2L_2+L_3=3(2H-L_2).
\]
Cancel three and restrict to $T$, where $\rho$ acts pointwise. This would give $(L_2-2H)|_T=0$, contrary to §3 since this is $K_U|_T$ under the triple-root identification. Thus the only relation is the one asserted.

## 5. Choosing the ground field, the vertex and an initial everywhere soluble companion

Here are details justifying that local approximations in the construction can be chosen beforehand. A common issue in choosing the vertex is that $S_x$ might acquire new bad primes after the choice. We use §1 to avoid this.

Use the following elementary form of the geometric sieve in both selections below. On affine space over a fixed number field, a closed set of codimension at least two can be avoided modulo every sufficiently large prime simultaneously, together with any nonempty finite open local conditions, provided these conditions have been chosen away from the primes still to be sieved. Indeed restriction of scalars to $\mathbf Q$ turns the incidence with at least one bad reduction into the union over the conjugate factors of their preimages of the closed set, still of codimension at least two. Away from the ramified primes and the finitely many primes needed to spread out the equations this catches every bad residue modulo a prime of the number field. The [Poonen–Stoll sieve, Lemma 2](https://math.mit.edu/~poonen/papers/pennstate.pdf#page=2) bounds the tail; at the remaining primes the full local densities multiply to a positive number by the codimension-two bound and the Chinese remainder theorem. Equivalently one can first include all exceptional rational primes and all primes over them in the finite local conditions. At a large exceptional prime one only needs a single good residue in each residue field, supplied by the uniform dimension bound. Open real cone conditions, if needed, can be imposed on a bounded region of positive volume. Thin subsets from finite irreducible covers of degree bigger than one can simultaneously be avoided by quantitative Hilbert irreducibility in boxes. For example after restriction of scalars also the finite geometrically integral covers used below give irreducible covers of higher degree, since geometrically they become products. A constant quadratic extension can instead be kept by prescribing a split and an inert Frobenius as explained below.

By §1 and spreading out, outside finitely many rational primes and a codimension-two closed exceptional set in $x$ (also exclude the origin), the reduction $S_x$ is a geometrically integral surface with at most finitely many singular points, cut out by the three stated equations. For all sufficiently large residue cardinalities it therefore has a point of independent differentials by uniform Lang–Weil. Conclusions remain true after residue field extension. Enlarge the finite set to cover the dimension bounds in the sieve.

At each of the finitely many exceptional places we may first pass to a local extension of degree at most two so as to give a nonempty open set of vertices with a soluble plane of the desired shape over a further tower of quadratic fields. Here is the precise construction. Start with a general local point $y\in X$, available by smooth local solubility, and a general vector $e$. With $x=e+r y$ put $a_1=D_y(e)$, $b_1=B_y(e,e)$, $c_1=F(e)$. The condition
\[
       F(x)B_x(y,y)=D_x(y)^2
\]
becomes $a_1c_1-b_1^2-a_1 b_1 r-a_1^2r^2=0$. It cuts two candidates over at most a quadratic extension. We may arrange $a_1\ne0$, separability, and for a chosen root $F(x)D_x(y)\det B_x\ne0$. To see this, for general $y$ the equation in $e$ has discriminant $a_1^2(4a_1 c_1-3b_1^2)$ which is not identically zero: $b_1$ is nonzero on $\ker D_y$ by the rank bound. If $D_x(y)=0$ at a solution then $b_1+2ra_1=0$ so that root is double. Finally the good incidence is nonempty: for general $x$ take $w\in Q_x$ with $F(w)\ne0$ and solve $y=w+s x$ on $X$ with $s\ne0$. Then $D_y(x)=s^2 F(x)$, $D_x(y)=sF(x)$ and the root at $e=x,r=0$ is simple. The finite étale projection to the general $(y,e)$ is open, so the required nonempty open conditions can be met using the local density of $X$. The resulting $w=y-(D_x(y)/F(x))x$ is a smooth point of $Q_x$ and $-F(w)/F(x)$ is a nonzero cube. This persists on an open set of $x$ by the implicit function theorem. After splitting the quadratic form on $H_x$ take any line of $Q_x$ through the deformed $w$. The plane section is locally soluble at a smooth point with nonzero $X_0$ coordinate. At archimedean places soluble smooth members are automatic by odd degree over the reals and by smoothness for a general line.

Use weak approximation on square classes to realize these finite local extensions simultaneously by a single quadratic extension (split wherever no extension is needed). To keep $\zeta_3$ out, choose another place away from all of them at which the cyclotomic quadratic is inert and the chosen extension splits. Use general vertices in the local opens over all the resulting places. At all remaining finite primes apply the codimension-two sieve to the vertex $x$. We obtain $x$ meeting the geometric open of §§1–4 and the required local conditions. At each place outside the initial set a smooth point of $S_x$ lifts by Hensel's lemma. Now split $Q_x$ globally by a tower of quadratic extensions. This can be done preserving absence of $\zeta_3$: for a nondegenerate form of dimension at least three, adjoin a square root of $-q(v)/q(w)$ for two perpendicular nonsingular vectors. At an auxiliary large place inert in the cyclotomic quadratic the ratio can be required to be a local square by choosing a split pair there (good reduction in dimension at least three). Approximate the pair globally, making the second perpendicular by projection. The resulting isotropic line splits off a hyperbolic plane. Repeat in dimension three. This gives the claimed split quadric. Write $k$ for the resulting field.

At every place we now have a nonempty open set of lines $W$ giving soluble plane sections. At a smooth point $y$ of $S_x$, choose a line through that point on $Q_x$ on which the binary cubic has a simple root there. Such directions exist over the local field since the split conic of line directions spans the projective tangent-direction plane and the differential of $F$ does not vanish there. The other specified places have the opens constructed above.

Choose $W_0\in\mathcal P(k)=\mathbf P^3(k)$ by a second sieve. Outside finitely many primes the model of $Q_x$ is split, $a$ is a unit, and the bad locus where $G_W$ is zero or a cube has codimension at least two by §§1–2 and spreading out. Away from this bad locus a reduced plane cubic $aX_0^3+G_W=0$ is geometrically integral (a separable binary cubic or a double and a simple root). Thus it has a smooth point over every sufficiently large residue field, giving a local point by lifting. At all remaining places use the opens just described. Apply the sieve to affine homogeneous parameters of $\mathbf P^3$, excluding zero. Impose as well that the cubic $g=G_{W_0}$ has splitting group $S_3$ with sign $\epsilon$ independent of the mod-three cyclotomic sign $\chi$. For this, the finite ordered-root cover is geometrically integral with group $S_3$. One may either impose full group after adjoining $\zeta_3$ by Hilbert irreducibility, or use two new large primes split in the cyclotomic extension with Frobenius a transposition and a three-cycle on the roots. The latter can be obtained by geometric connectedness and finite-field Lang–Weil on the respective Frobenius twists away from the discriminant. Their open conditions are compatible with local solubility at those primes. This gives an everywhere soluble companion
\[
                      a X_0^3+ g(Y,Z)=0
\]
over $k$. We may further prescribe any finite local conditions on $W_0$ that allow a smooth local point, using the same arguments.

## 6. The one-twist family and its residual monodromy

Twist $B_0$ over $k$ by the root labels of $g$. Thus a point of the smooth-root open of $B_g$ specifies $W$ and a matching of its binary roots with the roots of $g$. Over $W_0$ the identity matching gives a marked rational point $b_0$. A matching determines a projective isomorphism of the two binary lines, since three distinct points are matched. Lift it to a linear map $M$ from the fixed binary space to $W$, chosen rationally on the parameter space and regular invertible near $b_0$, with the identity lift there. This is possible by trivializing the projective representative locally. Then
\[
             G_W\circ M = h g,\qquad t=a/h
\]
with $t$ well-defined up to cubes and $t(b_0)=a$. Over the smooth-root open a lift exists locally everywhere, so all divisorial orders of $t$ are multiples of three there.

Each $R_i$ has order one modulo three for $t$. Indeed take geometric linear coordinates on the fixed binary form so that $g$ is $YZ(Y-Z)$ up to a scalar. On the moving line with affine roots $r_1,r_2,r_3$ and unit leading coefficient use
\[
 Y=(r_2-r_3)(u-r_1v),\qquad Z=(r_1-r_3)(u-r_2v).
\]
The three factors of $g$ multiplied together give $G_W$ times the Vandermonde, up to a unit. This coordinate choice represents $M^{-1}$ up to scalar, hence $h^{-1}$ has the claimed order. In particular the three divisors have the same branch exponent. They are permuted by the full $S_3$ on the roots of $g$, independently of $\chi$.

Choose a smooth sufficiently ample complete-intersection surface $\mathcal A$ in $B_g$ through $b_0$. The three curves cut on the geometric $R_i$ are smooth and connected by Bertini and ampleness on each smooth surface, with only finitely many common intersections. Weak Lefschetz gives $H^1(\mathcal A,\mathbf F_3)=0$ and injectivity on $H^2$ from $B_g$ geometrically. Thus by the Kummer sequence their three divisor classes still have precisely the single relation of §4. Blow up $b_0$ with exceptional curve $E_0$, and take the complete system of sufficiently large multiples of the pulled-back $H$ minus $E_0$. Choose the multiple divisible by six. A general member $D$ meets each branch curve transversely in $n$ points, $6\mid n$, with the same $n$ by the permutation symmetry. Choose it to avoid all triple intersections, and write the point over $b_0$ again as $b_0$.

The [full-relative-monodromy argument](vertex-pro3.md) of its final section applies with **three blocks** of $n$ points and with the relation space $N$ just the simultaneous constants. For clarity the ingredients are:

* The blowup still has zero geometric $H^1$ modulo three. A sufficiently ample complete system through the one marked point gives the full symplectic action on $T_D=H_1(D,\mathbf F_3)$ by the Lefschetz pencil argument of [vertex-slice.md](vertex-slice.md) §9. The same jet separation away from the exceptional curve gives independent full symmetric groups on the three blocks. One may avoid all the exceptional intersections in these local monodromy constructions.
* On the kernel of these linear actions, consider the translations of the relative homology extension with points $\Omega\cup\{b_0\}$ where $\Omega$ is the branch set. Write $L_\Omega=\mathbf F_3[\Omega]$. This kernel acts by exactly $\operatorname{Hom}(L_\Omega/N,T_D)$. Indeed the common annihilator of the translations is stable under block permutations. On block constants its members correspond to third roots of the restrictions to the generic curve of $\mathcal O(\sum_i d_i R_i-n\sum_i d_i E_0)$. As in vertex-pro3.md the central symplectic $-1$ gives a fixed root whenever the torsor is trivial on the translation kernel, and the universal incidence projective bundle and irreducibility in codimension one force such a root to come from the blown-up surface. These are exactly the simultaneous constants, by §4 and $3\mid n$. A vector not constant on one block would give all differences in that block by a transposition and conjugation, hence the entire block sum, contradicting that computation. Absolute simplicity of $T_D$ gives the full translation group claimed.
* The geometric and arithmetic actions on the finite residual data persist by Hilbert irreducibility, compatibly with finitely many nonempty open local conditions on the curve. In particular one has the full independent $\operatorname{Hom}(U_\Omega,T_D)$ on the unmarked residual extension for $U_\Omega=L_\Omega^0/N$, and an independent $T_D$ on a degree-one letter. The relevant arithmetic sign group is the full root permutation $S_3$ independent of the cyclotomic character, and the symplectic similitude sign is cyclotomic. Thus the independent-image hypotheses of [prym.md](prym.md) §5 hold here.

For a cubic twist parameter $v\in k^\times$ let $C_v\to D$ be the normalization in $u^3=t/v$. If both $C_v$ and $vX_0^3+g(Y,Z)=0$ have rational points over $k$, then $X(k)$ is nonempty. Indeed a point on the latter gives a rational map from $C_v$ to $X$ by using $X_0/u$ and the binary coordinates transported by $M$. It extends across all points by properness of $X$ and smoothness of the normalized curve. In particular no extra avoidance condition is needed for a point delivered by descent. At $v=a$ the first curve has a rational point above $b_0$ and the second is everywhere locally soluble. **The task of simultaneous twisting remains arithmetic.** The construction here verifies the specified geometric inputs and the initial local solubility. It does not postulate that local solubility alone supplies points on the two curves.

## 7. A prescribed simple collision with no rational three-torsion downstairs

Here is extra local freedom for the parity step of [prym.md](prym.md). After the surface $\mathcal A$ is chosen, and for a sufficiently large fixed multiple in the final slicing system of §6, there are arbitrarily large finite primes with $\chi=-1$ at which all three roots of $g$ split and one may impose the following on $D$ by open local conditions. No additional extension of the number field is necessary.

* $D$ has good reduction, with $J_D(\mathbf F_q)[3]=0$ on the reduced Jacobian.
* There is precisely one simple tangency to one boundary curve in the special fibre, at a rational point away from all other boundary components. All other intersections are transverse, including another prescribed rational branch point.
* In characteristic zero all intersections are simple. The two letters at the tangency have a simple collision with the cubic cover locally of form $z^3=t^2-\pi$, for a uniformizer $\pi$ and after formal étale coordinate changes by units. The other marked transverse branch gives a local point on the cubic cover.

### Geometric monodromy with the tangency imposed

Over the algebraic closure choose a point $p$ on the first branch curve and a point $r$ on the second, off every other component. Retain the marked $b_0$. On $\mathcal A$ take a high multiple as in §6 and impose the simple points $b_0,r$ and the length-two subscheme at $p$ in the tangent direction of the first branch. In local coordinates $u,v$ at $p$ with boundary $v=0$, this last ideal is $(v,u^2)$. General members are smooth, with precisely the indicated tangency and otherwise transverse to the boundaries. The linear conditions are independent with all further bounded jets needed below for sufficiently large multiple.

Consider a general pencil in this subsystem over $\mathbf C$. The distinct mandatory simple base points are ordinary transverse base points, and the base ideal at $p$ is exactly $(v,u^2)$. All further base points are ordinary transverse points. One blowup at $p$ and another at the infinitely near point in the tangent direction resolve the latter base cluster. There is a section, for instance at $b_0$. The only discriminant divisors in the system are:

1. The irreducible ordinary discriminant of members singular off the given base points. This follows from the point and first-jet incidence off the base points, with a general member irreducible with exactly one node by Bertini and independent jet conditions. Irreducibility of a general member with one imposed node follows also from Bertini on the resolved system imposing a double point there. The incidence has the required hypersurface dimension since these singularities are isolated.
2. The hyperplane where the coefficient of $v$ at $p$ vanishes. Its general member has an ordinary node at $p$ with neither tangent equal to $v=0$, is otherwise smooth and is irreducible, again by the independent second jet and Bertini.

A singularity at $r$ or $b_0$ has codimension two. A general pencil avoids these loci, the deeper exceptional strata and simultaneous conditions. The ordinary singular fibres each give a single Picard–Lefschetz transvection. The pencil meets the second divisor once. On the resolved surface that member is the normalization of the nodal curve plus the strict first exceptional curve, meeting transversely in two points. Indeed the first blowup subtracts one exceptional factor from the double point, and the tangent direction of the second blowup avoids both branches. Both multiplicities in this fibre are one. Its two vanishing cycles are homologous up to sign, as is seen by smoothing the rational bridge. Their product of positive local transvections is therefore a square of a transvection, still generating the transvection over $\mathbf F_3$.

These vanishing cycles together span $H_1(D,\mathbf F_3)$. To recall the topology, over a disk of regular values the fibration is a product; attaching the nodal fibres kills the individual vanishing circles, and the section kills the remaining base loops when one fills the base sphere. Equivalently van Kampen for the fibration with the small nodal neighborhoods attached gives the total first homology as the quotient of fibre homology by those vanishing cycles. The same argument for a fibre with the two disjoint nodes kills both circles, here the same class up to sign. The resolved total surface has vanishing first homology modulo three by §6 and invariance under blowups.

The geometric monodromy of the full smooth subsystem is generated by the pencil monodromy, by taking a general line in the projective parameter space and applying the fundamental-group Lefschetz theorem for the discriminant complement. The ordinary transvections are all conjugate in that full group by irreducibility of their discriminant. The spanning vanishing lines, enlarged by their group orbits, form a connected graph under nonzero symplectic pairing. Indeed any component span is orthogonal to all others, hence nondegenerate by spanning. Every generating transvection preserves each component. Thus the ordinary lines belong to the same component. The single further generating line cannot alone give a separate nondegenerate summand.

For completeness the transvections generate the full symplectic group in this situation. Any nonorthogonal two generating lines give all the lines on their symplectic plane by conjugation over $\mathbf F_3$. Take a maximal symplectic subspace $W$ all of whose transvections are present. If $W$ is proper, connectedness supplies a line $w+t$ with $0\ne w\in W$, $0\ne t\in W^\perp$, and spanning supplies a line $w'+s$, $s\in W^\perp$, with $t\cdot s\ne0$. If $w'=0$, first replace this second line by $w+t+s$, using the transvection along $s$ or its inverse. Now both $W$-components are nonzero. All their nonzero replacements are available by the symplectic group on $W$. Cancelling the $W$-components by adding lines with opposite such components gives the two lines $t+s,t-s$ (with the updated $s$ if changed), since the summands are nonorthogonal. These give the full new symplectic plane. The group on it and that on $W$ now transport the mixed line to every mixed line in their sum, contradicting maximality. This proves the full symplectic image. This proof uses only the elementary generation of a symplectic group by its nonzero transvections. Removing the extra proper loci to require exactly the stated good boundary behavior does not reduce the image.

### Reduction and lifting

Work over the splitting field of $g$ for this paragraph and let $p,r$ vary on the two specified curves. Their open parameter space and the projective bundle of members with the indicated jets are geometrically integral by the independence of the imposed conditions. Over the further cyclotomic extension the finite scheme of symplectic bases of the Jacobian three-torsion over this good family is geometrically connected, by the fixed-$p,r$ proof. It stays so after reduction outside finitely many primes by spreading out. By the independent signs and Chebotarev take arbitrarily large good primes of $k$ split in the root field and inert in the cyclotomic quadratic. A symplectic similitude of multiplier $-1$ and no fixed vector is obtained by taking the matrix
\[
                     \begin{pmatrix}0&1\\1&1\end{pmatrix}
\]
on each of a collection of symplectic planes. Use the finite-field twist of the symplectic-basis cover prescribing this Frobenius matrix (Frobenius on the Weil pairing has multiplier $-1$). More explicitly on a geometric basis with one chosen pairing value apply field Frobenius followed by the inverse matrix on the right, which preserves that component; the descent gives exactly the asserted twist. Geometric connectedness and smoothness give geometric integrality. Lang–Weil now gives a rational point on it for sufficiently large residue cardinality. The bounds can be taken uniform since these finite twists have fixed bounded complexity, or by the compact-support trace estimate with fixed geometric Betti numbers. This gives the prescribed rational $p,r$ and curve with no fixed Jacobian three-torsion.

Finally lift in the full slicing system through $b_0$, rather than preserving the tangency in characteristic zero. Near $p$ the boundary parameter restricted to the curve, including the unit of the cyclic-cover equation, is a power series with a double zero and invertible quadratic coefficient on reduction. Its constant term may be independently perturbed to order exactly one in the uniformizer by changing the section modulo the square of that uniformizer. Completing the square formally at the lifted simple critical point (residue characteristic different from two) gives $z^3=b(t^2-\pi')$ with $b$ a unit and $\pi'$ a uniformizer. Rescale both variables by units to replace it by $z^3=t^2-\pi$ with $\pi$ a uniformizer. The other marked point lifts as a simple intersection by Hensel. All these conditions persist on an open set of local parameters and so are compatible with the final Hilbert specialization. The same proof works at several separate primes.
