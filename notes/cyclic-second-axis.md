# A second cyclic slice obtained by moving one binary coefficient

Calculation, 21 December 2026. This is an alternative to the reflected construction, specifically for the possible obstruction from a conjugate pair of CM factors over $k(\zeta_3)$. Here I compute the two-dimensional base, the complete mod-three branch code, and the projections of the marked torsor. I do **not** claim the required new arithmetic theorem.

Let $X:T^3+G(\mathbf x)=0$ be smooth cyclic. We work over a field $k$ of characteristic zero, writing the geometric calculations over an algebraic closure. Let $C:G=0$ be the branch plane cubic, with Jacobian $J_0$. Write $\Phi$ for the symmetric trilinear form giving $G$. Fix $B\in k^\times$ and use the family
$$
          E_t:\quad T^3+B Y^3+t Z^3=0 .
$$
A lift consists of vectors $x,z$ with $G(x)=B$, $G(z)=t$, $\Phi(x,x,z)=\Phi(x,z,z)=0$. Substitution $\mathbf x=xY+zZ$ then gives the desired map to $X$. The **moving** deck transformation is multiplication of $z$ by $\zeta_3$. Accordingly there are two old Albanese factors, of dimensions two and three, rather than just the three-dimensional factor. There is no independent binary sign in this variant.

## 1. Geometry of the base

Consider the incidence
$$
 S=\{([x],[z])\in\mathbf P^2\times\mathbf P^2:
                 \Phi(x,x,z)=\Phi(x,z,z)=0\}.
$$
It is a smooth K3 surface. Indeed the two derivatives in the two affine cones have block rows $(2A,B_x),(B_z,2A)$ where $A=\Phi(x,z,-)$, $B_y=\Phi(y,y,-)$. If $G(x)\ne0$, testing on $(x,0)$ separates the first row and the second has nonzero first block by smoothness of $C$. The same works with $z$ exchanged with $x$. If both vanish then the two points coincide since otherwise their full line is contained in the smooth cubic. On the diagonal the coefficient matrix of the two blocks has determinant three. Thus the equations have full rank everywhere. The adjunction formula and the Koszul resolution of the complete intersection of bidegrees $(2,1),(1,2)$ give trivial canonical sheaf, $h^0=1$, $h^1=0$ for the structure sheaf.

Write $H_x,H_z$ for the two hyperplane classes and $\Delta$ for the diagonal copy of $C$. Their products are
$$
 H_x^2=H_z^2=2,\quad H_xH_z=5,\quad
 H_x\Delta=H_z\Delta=3,\quad\Delta^2=0 .
$$
For each of the nine flexes $Q$ let $T_Q$ denote $z=Q$ with $x$ on the tangent at $Q$, and $U_Q$ its exchanged copy. The only intersections among $\Delta,T_Q,U_Q$ are triple crossings $\Delta\cap T_Q\cap U_Q=(Q,Q)$, with distinct tangent directions there. This follows from the diagonal tangent calculation and the fact that a flex tangent has no other intersection with $C$. The two rational curves at each crossing have self-intersection $-2$ by adjunction.

As divisors,
$$
               (G_z)=2\Delta+\sum T_Q,\qquad
               (G_x)=2\Delta+\sum U_Q.                             \tag{1}
$$
Here these are sections of the indicated cubic hyperplane bundles. For instance, if $z\in C$ and $x\ne z$, the line restriction is a pure cube, so $z$ is a flex and $x$ lies on its tangent. The multiplicity of $\Delta$ in the first formula follows by intersection with $H_z$. The remaining coefficients are all positive and have sum nine by intersection with $H_x$.

The linear system of cross products $x\wedge z$, divided by the diagonal, defines a morphism to the dual plane with pullback
$$
                        D=H_x+H_z-\Delta .
$$
Indeed the cross product vanishes simply in the normal direction to the diagonal by the two independent tangent components there. It gives the tangent line on the diagonal. The map contracts precisely the curves $T_Q,U_Q$. On any line supporting an independent polar pair the binary restriction is diagonal in that pair, and if it has distinct roots the two axes are uniquely determined up to order by the Hessian. A repeated root forces a pure cube in the diagonal case, hence a flex tangent. This proves the claim since the tangent map on $\Delta$ is finite. Also $D^2=2$, so this is generically the double map. Its Stein factor is the double cover branched over the dual sextic. For example on the open set of distinct roots interchanging the two axes is detected by the square root of the binary discriminant, by direct computation of the binary Hessian. The generic tangent gives a simple discriminant zero. Equivalently for the two small section counts used below, the trace-zero summand in the finite normal double cover is $\mathcal O(-3)$: it is a rank-one reflexive sheaf on the smooth dual plane and its square pairs to the branch equation. Thus
$$
                h^0(S,D)=3,\qquad h^0(S,2D)=6 .
$$
In particular all sections of $2D$ come from conics on the dual plane. No conic passes through the nine flex tangents. In the Hesse frame of cyclic-hesse, evaluating $\sum A_i X_i^2+\sum B_i X_{i+1}X_{i+2}$ at the dual points $(\delta\zeta^{2l},1,\zeta^l)$ and their cyclic shifts gives $B_i=-\delta^2 A_i$ and $A_i+\delta B_i=0$. Smoothness gives $\delta^3\ne1$.

Blow up the nine triple points to $S'$, with sum of exceptional curves $\mathcal E$ and strict transforms distinguished by primes. The strict branch curves are now disjoint. Use the cyclic cover $Y_B\to S'$ given projectively by $a^3=G_x/B$ and the simultaneous cover $Z_{B,t}\to S'$ given in addition by $b^3=G_z/t$, always normalizing. On the open set the desired vectors are $x/a,z/b$ in homogeneous representatives. The two characters are independent by (1). Both covers are smooth: in strict coordinates the exponents of $a^3,b^3$ on $\Delta'$ are $(2,2)$, on $U'_Q$ they are $(1,0)$, on $T'_Q$ they are $(0,1)$, and on $\mathcal E$ they are $(3,3)$. Each ramified component has cyclic inertia of order three. The final map
$$
                        Z_{B,t}\longrightarrow Y_B
$$
is geometrically cyclic of degree three, branched simply over the 27 pairwise disjoint rational $(-3)$-curves $T_{Q,v}$ above the $T'_Q$. Indeed each $T'_Q$ is disjoint from the first branch locus, and admits no nontrivial geometric étale cover.

## 2. First cohomology and irregularity

We use the following elementary cyclic covering observation over an algebraically closed field of characteristic zero. Suppose $A'\to A$ is a cyclic cover of degree three, smooth with nonempty smooth disjoint branch components $D_i$, and $H^1(A,\mathbf F_3)=0$. Form the code
$$
    \mathcal C_A=\{(b_i):\ \sum b_i[D_i]=0\text{ in }\operatorname{Pic}(A)/3\}.
$$
Then $H^1(A',\mathbf F_3)^{\mu_3}$ identifies with the code modulo the one cover character. Indeed on deleting the branch divisors, a deck-invariant character on the upstairs fundamental group extends downstairs. In the elementary presentation choose a lift of a deck generator given by a meridian of one branch component with local character one (replacing the meridian by a power if necessary). Its cube has zero value on the upstairs character because it fills in upstairs. Thus an extension exists. The only ambiguity is the deck character. Downstairs characters on the complement are exactly the displayed code by Kummer theory and the absence of unramified characters. Explicitly a Kummer function has its indicated valuations modulo three on the divisors and all other valuations divisible by three, which is equivalent to the divisor condition. Its pullback fills in upstairs.

For $Y_B\to S'$ the vector $(c,(b_Q))$ on $\Delta',U'_Q$ must satisfy $c+b_Q=0$ at each exceptional curve by intersection. Since $S'$ has no first cohomology the observation gives $H^1(Y_B,\mathbf F_3)=0$, using that a nonzero module in characteristic three has a nonzero invariant for a group of order three. Here the first cohomology of $S'$ also follows directly from the K3 calculation: a nontrivial torsion line bundle on $S$ has no sections and neither does its inverse, contradicting Riemann–Roch with trivial canonical and $\chi(\mathcal O)=2$. The same proof applies to the other single cover.

The simultaneous cover has irregularity five. For completeness the summand of the structure sheaf in the $(i,j)$ character, $0\le i,j\le2$, is $\mathcal O(-L_{ij})$ where
$$
 L_{ij}=iH_x+jH_z-\lfloor 2(i+j)/3\rfloor\Delta'
                             -(i+j)\mathcal E .
$$
This is obtained by dividing $a^i b^j$ by the largest integral powers of local transverse equations permitted by regularity. There is no $H^1$ from the terms with an index zero. For the remaining characters put $K_{S'}=\mathcal E$, using $D,\Delta$ for pullbacks. The calculations are

| $(i,j)$ | $L_{ij}$ | $\chi(-L_{ij})$ | $h^0(K_{S'}+L_{ij})$ | $h^1(-L_{ij})$ |
|---|---|---:|---:|---:|
| $(1,1)$ | $D-\mathcal E$ | $3$ | $3$ | $0$ |
| $(1,2)$ | $H_x+2H_z-2\Delta-\mathcal E$ | $-1$ | $0$ | $1$ |
| $(2,1)$ | $2H_x+H_z-2\Delta-\mathcal E$ | $-1$ | $0$ | $1$ |
| $(2,2)$ | $2D-2\mathcal E$ | $-3$ | $0$ | $3$ |

Indeed use $\chi(-L)=2+(L^2+L\mathcal E)/2$, and there are no nonconstant global functions on the connected proper cover. The mixed row $(1,2)$ uses that $H_x+2H_z-2\Delta$ on $S$ has intersection $-1$ with every $T_Q$. Subtracting all these fixed components leaves $H_x-H_z$, impossible by intersection with the nef $H_x$. The last row uses the absence of a conic through all nine dual flex points proved above.

## 3. Complete calculation of the 27-position code

Let $\mathcal C$ be the code on the curves $T_{Q,v}$ of $Y_B$. It has dimension six.

For the lower bound, the free integral first cohomology of $Z_{B,t}$ has rank ten by §2 and the complex Hodge decomposition. The deck generator $\tau$ for the last map satisfies $\tau^2+\tau+1=0$ there, since the rational invariant space comes from $Y_B$ and is zero. Reduction of this free group injects into mod-three cohomology, and $(\tau-1)^2=0$ on its reduction. Thus the mod-three invariant space has dimension at least five and §2 gives $\dim\mathcal C\ge6$.

Let $\sigma$ be the deck action of $Y_B$ over $S'$, cycling the three $v$ indices at each $Q$. The preimage in $Y_B$ of the exceptional curve over $Q$ is irreducible: its cover is ramified at the two points corresponding to $\Delta'$ and $U'_Q$. This preimage meets the three $T_{Q,v}$ once each and no other such curves. Thus each vector of $\mathcal C$ has sum zero at each $Q$, and $(\sigma-1)^2=0$ on $\mathcal C$.

For an invariant vector $(c_Q)$, the divisor $\sum c_Q\sum_v T_{Q,v}$ is the pullback of $\sum c_Q T'_Q$. If this is divisible by three in $\operatorname{Pic}(Y_B)$, its cube root line bundle is unique by $H^1(Y_B,\mathbf F_3)=0$. It therefore linearizes under the cyclic action (scale an isomorphism to make its cube the identity). Subtract multiples of the ramification curves to eliminate the stabilizer weights and descend; locally this just takes the invariant trivialization at the smooth ramification divisor. Cubing now gives that
$$
                  \sum c_Q T'_Q+d\Delta'+\sum e_Q U'_Q
$$
is divisible by three in $\operatorname{Pic}(S')$ for some integers $d,e_Q$. Here pullback on the latter Picard group is injective by the norm identity and absence of three-torsion. Intersecting with the exceptional curves gives $e_Q=-c_Q-d$ modulo three. Push down to $S$ and use (1) to obtain
$$
                  \sum c_Q(T_Q-U_Q)=0\bmod3\operatorname{Pic}(S).    \tag{2}
$$

This is a ternary code on nine positions of minimum weight at least six. The terms $T_Q-U_Q$ are mutually orthogonal with squares $-6$, hence any weight must be divisible by three. For a vector of weight three with representatives $\pm1$ the divided class would have square $-2$, and would be effective up to sign by K3 Riemann–Roch. Its intersection with $D$ is zero, so every component would be among $T_Q,U_Q$ by §1. This is impossible, as their block-diagonal negative definite intersection matrix makes the coefficients unique over $\mathbf Q$ and the divided coefficients are nonintegral. A ternary length-nine code of minimum weight six has dimension at most three. For if it contained a subspace of dimension four, the 80 nonzero vectors in that subspace have at most $80\binom32=240$ pairs of zero positions in total. Each pair occurs at least $3^2-1=8$ times, giving at least 288. This proves the upper bound $\dim\mathcal C^\sigma\le3$, and so $\dim\mathcal C\le6$.

In particular the first-cohomology calculation has no hidden three-torsion. To see the possible issue precisely, a larger mod-three module could have the same number of invariant generators if blocks of size two became blocks of size three. This does **not** happen here. The norm $1+\tau+\tau^2$ is zero on all of $H^1(Z_{B,t},\mathbf F_3)$. Indeed on the open complement the norm is pullback of transfer. Transfer is unramified along each branch component, since transfer of a meridian is represented by its cube upstairs and has zero value under any filled-in character. It thus comes from $H^1(Y_B,\mathbf F_3)=0$. Consequently every block has size at most two on this entire module. It has dimension ten and is exactly the reduction of integral cohomology.

Here is the code in the Hesse frame of cyclic-hesse. Label $Q=Q_{i,l}$ and define $v$ by
$$
                   X_i(x)=\zeta^v \sqrt[3]{B_0}
$$
on its tangent, where $x$ is now the actual vector $G(x)=B$. If $G$ is normalized by the $T^3$ coefficient as in (1) of cyclic-hesse, then $B_0=B$. More generally $B_0$ is the adjusted scalar obtained by restricting $G$ to the tangent. Work in the indicated normalization below. Write $j=v-i l$. Then
$$
             \boxed{\mathcal C
                =\langle 1,i,l,j,\ i(v+i l),\ v l\rangle .}          \tag{3}
$$
All labels and functions in (3) are ternary. To prove this, use the geometric automorphisms from cyclically permuting the Hesse coordinates, multiplying the $r$th coordinate by $\zeta^{-r}$, and interchanging indices one and two. They act on the labels as
$$
  P:(i,l,v)\mapsto(i+1,l,v),\quad
  Q:(i,l,v)\mapsto(i,l+1,v-i),\quad
  R:(i,l,v)\mapsto(-i,-l,v).
$$
They preserve the construction and the code. The invariant part $\mathcal C^\sigma$ on the nine pairs is exactly the affine functions. Indeed it contains the constants. If the linear functions it contains span at most one direction, pass to the quotient by the affine functions present and use a nonzero translation-invariant coset (the two translations form a three-group there). The differences of a representative under translation are affine, with linear parts in at most one direction. Regard functions as polynomials reduced to degree at most two in each variable. Taking forward differences shows this representative has total degree at most two. Its quadratic part is a nonzero square up to scaling since its polar form has rank at most one. The inversion $R$ separates the linear part, so the code contains this square and the corresponding linear function. It would then contain the indicator of a line, contradicting (2). This proves the assertion.

Now $(\sigma-1)\mathcal C=\mathcal C^\sigma$, by the dimensions. A lift of the constant is $j+A_0(i,l)$, with $A_0$ even by $R$. Its differences under $P,Q$ have affine remainder, so $A_0$ is quadratic modulo affine functions. A lift of the first coordinate is $ji+A_i(i,l)$ with $A_i$ odd. Modulo affine functions $A_i=a i^2 l+b i l^2$. Under $Q$ its difference has to be $-i^2$ modulo affine functions, since $j$ changes by $i$. Thus $a=-1,b=0$. Under $P$ the difference of the lift must be $j+A_0$ modulo affine functions. Since $j$ changes by $-l$, the found $A_i$ cancels the quadratic cross term and $A_0$ is zero modulo affine functions. A lift of $l$ now has the form $jl+A_l$ with $A_l$ odd. Under $P$ one obtains $\Delta_P A_l=l^2$ modulo affine, forcing $A_l=i l^2$ modulo affine. The $Q$ equation holds too. This gives (3).

## 4. The two Albanese factors and the marked moment

Over the algebraic closure choose $\alpha^3=-B/t$. The three points
$$
                 R_h=[x+\zeta^h\alpha z]\in C,\qquad h\in\mathbf F_3 ,
$$
using actual normalized vectors, form an ordered collinear triple. This identifies the diagonal deck quotient of $Z_{B,t}$ birationally with the surface of ordered collinear triples on $C$. Indeed over a generic line the two orders of the polar axes, then the three choices of each normalization, give 18 points upstairs and six in the quotient. Changing one normalization cycles the triple, and interchanging the two axes reverses its order up to a cyclic shift. All six orderings occur. Over the algebraic closure the ordered-triple surface is $J_0^2$ after choosing a flex as origin. Its two-dimensional contribution to the Albanese is consequently the part fixed by the simultaneous action of both deck transformations in the same direction. The Galois forms of this abelian surface are the augmentation kernel of the product of copies of $J_0$ indexed by the three roots of $X^3+B/t$. The triple itself is the fibre of the sum map on the corresponding copies of $C$ over the hyperplane class, using the group law in the Picard varieties. At a ramification curve $T_{Q,v}$ the three points all specialize to $Q$, because the actual normalized $z$ tends projectively to $Q$ with a pole and the actual $x$ stays finite. Its deck-fixed labels are thus the nine diagonal flexes.

For the other three dimensions use the maps $D_r$ of cyclic-hesse §2, on the Jacobian of $E_t$, obtained by intersecting the plane with the fixed 27 lines of $X$. A rational map from a smooth proper surface to an abelian variety extends after passing to its Albanese. Here is their boundary calculation. Write
$$
        P_u=(-\zeta^u\sqrt[3]B:1:0),\qquad e=P_1-P_0
$$
on the companion cubic. The difference $e$ is a nonzero generator of the kernel of the CM uniformizer, since all $P_u$ are fixed by the $Z$-axis deck action. The $T$-axis rotation maps $P_u$ to $P_{u+1}$, so $P_u-P_0=u e$.

At the boundary point indexed by $(i,l,v)$ the intersection with $L_{r,m,0}$ specializes to
$$
                      P_{v+(r-i)(m+l)} .                             \tag{4}
$$
For $(r,m)\ne(i,l)$, impose the tangent equation at $Q_{r,m}$ on $xY+zZ$. The tangent does not pass through $Q_{i,l}$, so $Y$ can be normalized to one and $Z$ tends to zero. The limiting point of $X$ lies on the tangent plane at $Q_{i,l}$, with $X_i(xY+zZ)=\zeta^v\sqrt[3]B$. The latter follows by taking the limit of the bounded multiple of the projective $z$ direction; its $X_i$ coordinate at $Q_{i,l}$ is zero. Thus if $T=-\zeta^u\sqrt[3]B$, the corresponding line through that flex is $L_{i,l,v-u}$. For $r=i+1$ the intersection rule for the two lines is $-m=v-u+l$ and for $r=i-1$ it is $v-u-l=m$, giving (4). For $r=i$ the equation $X_i+T=0$ gives $u=v$. In the remaining coincident case the three tritangent intersection terms for the same $r$ add to a hyperplane class. Two specialize to the same flex, hence so does the third.

Using the $T$-axis binary flex as origin in cyclic-hesse §2, its rotation acts linearly by $\rho$, and we obtain
$$
                    D_r|_{T_{i,l,v}}=(r-i-1)e.                       \tag{5}
$$
The linear parts of the $T$ and $Z$ rotations agree, for example by their equal multipliers on the differential. Thus these maps are nonconstant and lie in the other deck character than the ordered-triple quotient. They are independent: the order-nine geometric diagonal symmetry multiplying $X_j$ by $\zeta^{d_j}$ with $\sum d_j=0$ acts by three distinct characters on the three maps, by (3) of cyclic-hesse. This uses no independence of the actual Galois rotations. A nonconstant map to an elliptic curve in characteristic zero pulls back a nonzero differential. Together with the quotient of dimension two the maps account up to isogeny for all five dimensions. Their three-dimensional target is the same signed trace product as in cyclic-hesse, now for the companion with coefficient $t$ on the last slot. The missing integral gluing is not inferred from a rational isogeny.

Suppose the Galois action on the three axes fixes $i=0$. This includes a transposition coupled to $\chi$ which interchanges the other two axes. Choose a distinguished letter on a curve with $i=0$. The displacement of this letter under **every** Galois element has zero moment in each of the three elliptic projections $D_r$, by (5): both the initial and the moved letter have the same $i$. Equivalently the ordered tuple of the three values is invariant under the descended signed permutation action. In particular the projected class on the conjugate CM pair is zero. This differs from the construction with a varying $T$ coefficient, where over the axis field a companion class occurs as a difference of two nonzero marked trace classes.

For clarity (5) does not say that the entire moment on an integral saturation of the trace product is zero. Indeed the actual branch code gives the other coordinates explicitly. In the Hesse frame $sX_i=\zeta^{d_i(s)}X_{p(i)}$ and $s\sqrt[3]B=\zeta^{d_B(s)}\sqrt[3]B$. With $a=\operatorname{sgn}p$ the label action is
$$
  (i,l,v)\longmapsto\big(p(i),\ a\chi l+a(d_{i+2}-d_{i+1}),
                                      \ \chi v+d_B-d_i\big).
$$
When $p(0)=0$ choose the letter $(0,0,0)$. In the basis of functions of (3) after constants, its displacement has evaluations
$$
                 (0,c_s,b_s,0,c_s b_s),\qquad
        c_s=a(d_2-d_1),\quad b_s=d_B-d_0.                            \tag{6}
$$
The first two components are precisely the movement of the flex on the ordered-triple quotient. The two other evaluations can remain even though the raw trace projections vanish. The order of the deck generator or the choice of flex origin can change signs but does not affect the vanishing in (5).

## 5. What is gained and what remains

The prospective advantage is avoiding the demand for a *nontorsion* marked point on an elliptic factor over a field already containing $\zeta_3$. For such a factor a one-dimensional CM-uniformizer Selmer without rational kernel points does not by itself force a point. For example on a symplectic plane over $\mathbf F_3$ a nonzero square-zero nilpotent of rank one is skew adjoint, satisfies $\lambda^2=-3$ on that group, and has one-dimensional kernel. It models a possible even-length summand on the three-primary Tate–Shafarevich group. The polar second-coefficient construction replaces this test by a zero projection on the raw CM factors and a new problem on the ordered-triple factor.

The remaining difficulty is substantial. The projection to $J_0^2$ requires that $C$ acquire a point over the étale algebra of roots of $X^3+B/t$ (and the collinear sum condition). For instance a degree-one zero-cycle on a slice maps, on passage to this algebra and projection to a coordinate, to a degree-one cycle on $C$, which gives a point by genus one. The independent binary sign is no longer available: the roots of $T^3+B Y^3$ have sign $\chi$. In particular a split cyclotomic prime with negative binary sign cannot be used here. A silent-prime argument from the previous geometry cannot be carried over without a replacement for its residual acyclicity hypotheses. One would also need the integral gluing, a suitable supply of marks and full tests using (3) rather than the affine-code theorem of cyclic-reflected. A marked point on the moving *base* at least is easy after a possible quadratic extension: choose a generic $k$-vector $x$ and set $B=G(x)$. Its polar line and polar conic intersect in two conjugate directions $z$. This last base change is not an assertion about preserving a negative cyclotomic sign. In particular these calculations give a different reduction, not yet an arithmetic proof of the conjugate-pair case.
