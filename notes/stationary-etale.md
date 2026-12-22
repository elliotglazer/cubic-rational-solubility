# Keeping the CM factor fixed

Research reduction, 21 December 2026. No claim of a new Hasse principle. Notation for the ordinary singularity-free-at-the-boundary models follows vertex-slice.md. I exclude Eckardt points here. The issue is the line subgroup of monomial type with three independent internal rotations, cyclic permutation and **no internal conjugation** accompanying the arithmetic conjugation of the cube roots. In particular the two opposed triples of the neighbor are exchanged, and their stabilizer field contains the cube roots of unity. The usual rank argument for a single one-dimensional isogeny Selmer group with the opposite one zero is unavailable.

## 1. One branched and one étale cover

For the ordered section write $F_H=\alpha x^3+y^3+\beta z^3$. The parameters are well-defined modulo cubes. Put $d=\alpha(P)\beta(P)$ at an ordered smooth marked point. Work over a number field $k$ on which the vertices at that mark are ordered, allowing a preliminary extension prime to three. The surface
$$
 S_d^*:\quad w^3=\alpha\beta/d
$$
is the normalization over $B'$ of vertex-slice.md. The valuations of $\alpha,\beta$ along the three strict cusp curves are $(-2,2,0),(0,2,-2)$ respectively. They are multiples of three along the exceptional curves. Thus the product has valuation one modulo three at all three cusp curves and zero modulo three elsewhere. The covering is smooth and ramified simply in the sense of exponent one at the three disjoint curves. On it the further cubic
$$
 U_{d,c}:\quad v^3=\beta/c
$$
is everywhere étale. All divisorial valuations are multiples of three, and the assertion follows directly by taking local cube roots of the divisor on the smooth base. The geometric cover is connected by independence of the two valuation vectors over $\mathbf F_3$. The second root $u=w/v$ satisfies $u^3=\alpha/(d/c)$. This gives the simultaneous Fermat identification over $U_{d,c}$ with
$$
 Y_{d,c}:\quad (d/c)x^3+y^3+cz^3=0 .
$$
The two rotations on the original roots have product one for a generator of the residual cover. Consequently the deck generator acts on the identified elliptic curve by translation by an order-three point. This also follows directly from the absence of fixed points of $\operatorname{diag}(\zeta^{-1},1,\zeta)$ there.

For $c=1$ the point $[0:1:-1]$ is rational, so a degree-one cycle in the open of $U_{d,1}$ suffices for the original cubic. For fixed $d$, all the $Y_{d,c}$ have the same Jacobian $E_d$. The flex orbit $x=0$ is a torsor under the scalar kernel, representing $\pm[c]$ after identifying that kernel with $\mu_3$. Therefore
$$
 Y_{d,c}(k)\ne\varnothing\quad\Longleftrightarrow\quad
 [c]\in\partial_\lambda E_d^\chi(k)
 \subset H^1(k,\mu_3).
$$
This is a finite set at fixed $d$. In particular a naive prime-switching argument varying $c$ freely while keeping $d$ fixed cannot suffice.

## 2. A pair of marks eliminates the first degree obstruction

At $P$ choose $w=1$ by selection of representatives. The transposed ordered point $P'$ from interchanging the last two vertices is another rational point of $S_d^*$ since $\alpha'=\alpha/\beta$ and $\beta'=1/\beta$, and $w'=w/\beta$. In particular the geometric class of the étale cover evaluates to opposite values at these marks when its normalization is $c=1$. More precisely if $e=[\beta(P)]\in k^*/k^{*3}$ in additive notation, these evaluations are $e,-e$.

Choose a smooth sufficiently ample geometrically integral slice $D$ of $S_d^*$ through $P,P'$. Such slices exist by Bertini, and the pullback $C$ of $U_{d,1}$ is connected, since the full surface cover is connected and the inverse image of an ample divisor is ample. Write $\pi:C\to D$. For the rational degree-one divisor
$$
 Z=-P+2P'
$$
the evaluation of $C$ is zero, since $-e+2(-e)=-3e$. Equivalently one can use $(P+P')/2$ away from the prime two. In particular no prime-to-three restriction multiplier on the marked sixfold is needed for the following first lift.

Let $J=J_D$, $J'=J_C$, $P_C=\ker(\mathrm{Nm})^0$. The geometric class of the étale cover in $J[3]$ is a nonzero rational element $\eta$ by Kummer theory. The connected-kernel factorization of the norm is
$$
 J'\longrightarrow (J/\langle\eta\rangle)^\vee
 \longrightarrow J .
$$
Indeed the kernel of pullback on $J$ is exactly $\langle\eta\rangle$ by elementary cyclic descent of a trivialized line bundle, and dualizing gives the claim. The kernel of the second arrow is $\mu_3$. For any geometric degree-one lift of $Z$ the norm-component obstruction in $H^1(k,\mu_3)$ is the evaluation on $Z$, up to sign. To see this, use lifts of individual geometric points. The class of $[\sigma p]-[p]$ in the component group of $\ker(\mathrm{Nm})$ is constant in $p$ and gives an isomorphism from the geometric deck group. It is nonzero, because otherwise $[\sigma p]-[p]$ would be $(\sigma-1)A$ for some $A\in J'$, since the image of $\sigma-1$ is $P_C$. Then $[p]-A$ would be a deck-invariant degree-one class. It would descend over the algebraic closure by rescaling a linearization, impossible since degrees of pullbacks are multiples of three. Adding these formulas gives the evaluation identity.

It follows that the relative norm fibre above $Z$ admits a rationally defined connected component, a torsor under $P_C$. A rational point of this component would supply a rational degree-one class. Passing from such a class to an actual divisor also requires the Brauer obstruction to vanish, which follows if $C$ has degree-one cycles locally everywhere. Neither its local solubility nor global triviality follows from this first lift alone.

## 3. The next obstruction

Write $Q_C=P_C^\vee=J'/\pi^*J$ and $j:P_C\to Q_C$. The degree of $j$ is $3^{2g(D)-2}$. In fact the polarization on $\pi^*J$ pulls back to $[3]$ on $J$, and the pullback isogeny has degree three. The two complementary subvarieties have the same polarization kernel. Thus
$$
 \ker j=\pi^*(\eta^\perp)=\eta^\perp/\langle\eta\rangle=P_C[\lambda],
 \qquad \lambda=\sigma-\sigma^{-1}.
$$
Here perpendicularity uses the Weil pairing. One way to see it is that $\mathrm{Nm}^0\pi^*$ is the factor of $[3]$ through the connected-kernel target, and the map on $J[3]$ to its remaining $\mu_3$ is dual to the inclusion of $\langle\eta\rangle$. The $\lambda$ identity follows from fixedness and the order count using $\dim P_C=2g(D)-2$ and $\lambda^2=-3$. In particular $\lambda$ induces an isomorphism $Q_C\to P_C^\chi$.

The image of the degree torsor in $H^1(k,Q_C)$ therefore has an explicit representative. Over $k(\zeta)$ use $\sigma-\sigma^{-1}$ on a degree-one class and untwist the sign in the target. Its image is a fixed nonidentity component of $\ker(\mathrm{Nm})$ in the twisted grade, by the preceding component calculation. For a representative one can use $\pi^*x$ where $x\in J[3]$ pairs with $\eta$ to the chosen primitive cube root, replacing the root by its inverse if needed. Its coboundary in the twisted module is a class in
$$
 H^1\!\left(k,(\eta^\perp/\langle\eta\rangle)^\chi\right).
$$
This yields the same torsor by inclusion in $P_C^\chi$. Thus the rational pair of points does not make the Prym obstruction disappear by itself. This class is independent of the choice of $Z$ in the first step. It is also independent of a constant twist of the residual torsor as long as the slice and $d$ are held fixed, in the sense that the indicated residual modules and representatives are canonically identified. Their images in the respective abelian varieties may differ.

## 4. Why a simultaneous Kummer condition still occurs

There is a map $f:S_d^*\to B_d$ for the sixfold of prym-affine.md. Indeed on the simultaneous identification cover the difference-of-lines map modulo the degree character descends, since translation on the companion changes only the degree summand. More explicitly, choose a geometric flex origin $O$ and use the map $f_O$ to $A'_d$ as in that note. Its composition with the isogeny $a:A'_d\to B_d$ with scalar kernel does not depend on the lift to $U_{d,c}$. At a point of $S_d^*$, using the normalization $c=1$ and a rational flex of $Y_{d,1}$, the obstruction to lifting $f$ through $a$ is the residual étale class up to sign. This follows because changing $v$ translates all the geometric line points by the common generator, so changes $f_O$ by the degree character times that generator. The equality extends by properness and étaleness. Therefore a rational degree-one cycle on $U_{d,c}$ forces
$$
 [c]\in\partial_a B_d(k).
$$
Trace of the identity on individual closed points suffices. In particular varying the product $d$ and all four cyclic quotient Pryms cannot bypass the simultaneous Kummer condition for $c\ne0$. On the marked surface $S_d^*$ the condition for $Z$ above vanishes, by the same opposite-evaluation identity.

## 5. A limitation of coprime restriction multipliers

Suppose $\operatorname{NS}(S^*_{d,\bar k})^{G_k}$ consists of classes invariant under the product deck generator. This holds if the character twisting the product is independent of the finite field of definition of the geometric Néron–Severi classes of the untwisted surface, by descent of the action. In numerical equivalence invariant classes are rational combinations of pullbacks. For a divisibility conclusion one needs more than rational coefficients. If an actual invariant **line bundle** is used, it can be linearized by rescaling and its stabilizer weights eliminated by twisting at the three disjoint ramification curves. It then descends to $B'$. The ramification curves are contracted by $f$, since all line intersections there specialize to the same flex, so contribute zero to the restriction pairing. A pullback from $B'$ contributes a multiple of three on root pairings. To check the last assertion one may first remove exceptional curves and use the incidence square calculation of vertex-polarization.md §3 over the underlying curve. For a general representative avoiding all exceptional images and meeting the cusps transversally the degree on $S_d^*$ for a root $r$ is $3(H\cdot L)b(r,r)/2$. More generally take the class on $B$ before blowing up the tacnodes. A general representative avoids the blown-up points. Near ramified cusp images one can use the base-change of the original incidence calculation when the curve downstairs is a pullback from the unordered surface. For an arbitrary transverse ordered curve the only new local model on the unordered sections is $y^2=x^3+u t^2$ with $u$ a unit and $t$ the ordered local parameter. The root divisor on a resolution is pulled back from the incidence via its map to the original cubic, so has zero intersection with every contracted curve and degree zero on the strict transform of the fibre. This gives the same square calculation. The tacnode exceptionals themselves give $3(r\cdot L)^2$ after dividing the simultaneous-cover contribution by the étale degree three. This treats arbitrary pullbacks by additivity and difference of sufficiently ample representatives.

The deck-invariant representative required in this calculation exists for any invariant class in the **integral** Néron–Severi group. Indeed for any representative the discrepancy lies in $\operatorname{Pic}^0$, where $1-\sigma$ is an isogeny since the deck quotient has irregularity zero. Thus the discrepancy can be cancelled. If only invariance in the numerical lattice is given, a torsion discrepancy may intervene. For the monomial group with scalar self-adjoint endomorphisms, this strategy does not produce a restriction multiplier prime to three under the independence hypothesis.

