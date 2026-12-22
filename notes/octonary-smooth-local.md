# Octonary degeneration for every smooth cubic sixfold

21 December 2026. Companion to §§1–3 of octonary-quintic-point-proposal.md and §3 of nonary-hasse-proposal.md. This note proves geometric assertions there for every fixed smooth cubic hypersurface in $\mathbf P^7$ in characteristic zero. All varieties in this argument are over an algebraically closed field of characteristic zero. The arithmetic and the sieve are separate.

Write $V$ for the eight-space, $B$ for the symmetric trilinear polarization of $F$, $B_u=B(u,-,-)$ and $D_u=B(u,u,-)$. Take a general $u$ with $a=F(u)\ne0$. Put $H=\ker D_u$, $Q=B_u|_H$, and
\[
 Y_u=\{F=Q=0\}\subset\mathbf P(H).
\]
Take $v$ general on $Y_u$ and put
\[
 M=\ker D_u\cap\ker D_v\cap\ker B(u,v,-),\quad R=M/\langle v\rangle,\quad
 C=(q_1=q_2=0)\subset\mathbf P R,
\]
where $q_1,q_2$ are the restrictions of $B_u,B_v$.

We prove that $R$ has dimension four, $q_1,q_2$ are nonsingular, $C$ is a smooth elliptic quartic, and $F(w)$ is nonzero at all eight ramification points of the two rulings of $q_1$ on $C$. Some geometric component of the incidence marking one ramification point has $F(w)/a$ a noncube in its function field. There is also a formal arc of the incidence of a line $W$ with a two-plane $U$ on which the binary discriminants have respective orders five and four.

## Lines through a general point

The projective polar map $[x]\mapsto[D_x]$ is finite since it is base-point free and pulls back the hyperplane bundle to the ample $\mathcal O(2)$. Thus $B_u$ and $Q$ are nonsingular for general $u$. For $v$ general in the cubic $X$, the differential of the Gauss map has full rank six for the same reason. This differential is represented by $B_v$ on $\ker D_v/\langle v\rangle$, so $B_v$ is nonsingular there and also on $V$.

The smoothness and irreducibility of the fourfold $Y_u$ follow as in §3 of the nonary note. In detail $Q$ is nonsingular and $B(u,v,-)$ independent of $D_u$. A singular point would thus have $D_v$ in their span. Evaluation at $u$ gives $D_v$ a nonzero multiple of $B(u,v,-)$. If such pairs dominated the $u$-space, generic smoothness on a dominating stratum would let us lift arbitrary variations of $u$. Differentiating $F(v)=B(u,v,v)=0$ forces $D_v(du)=0$ for every $du$, impossible. This also rules out redundant equations. Connectedness of a projective complete intersection of positive dimension gives irreducibility here. Furthermore $v$ is general in $X$ for a general pair. Indeed the pair space has dimension $7+4=11$, while for fixed $v$ the possible $u$ lie in the hyperplane $\mathbf P\ker D_v$ of dimension six and on the quadric $B_v$. Where the restricted form vanishes identically, the Gauss differential has rank zero, a locus of dimension zero by finiteness and separability of the Gauss map on every subvariety. Else the fibre has dimension at most five.

At a general pair $M$ therefore has dimension five. The form $q_2$ is nonsingular since $R$ identifies with the quotient by the isotropic line $u$ of its orthogonal in the nonsingular space $\ker D_v/\langle v\rangle$ for $B_v$. The condition $D_u=0$ chooses the representatives modulo $u$.

Lines on $Y_u$ through $[v]$ are exactly the points $[w]$ of $C$ satisfying $F(w)=0$, by expanding along $v$. Use any linear choice of representatives in $M$. The equation is independent of the choice on $C$. The three equations in $\mathbf P^3$ have at least one common zero. Every line through a general $v$ is free. Indeed a dominating family has surjective evaluation differential at its general line and point by generic smoothness. This gives generation of the normal bundle at that point. A locus of lines where generation at a general point fails cannot cover $Y_u$, by applying the same argument to any dominating stratum of this locus. As $-K_{Y_u}=2H_{\rm hyp}$, the normal bundle has degree zero, so is trivial. In particular the line scheme through $v$ has zero tangent space there, by $H^0(N_{\ell/Y_u}(-v))=0$. Hence the above three equations cut finitely many reduced points transversely. It follows that $C$ is a complete intersection curve smooth at all its points with $F(w)=0$.

It is also smooth off those points at a general pair. Indeed adding an arbitrary lift $[w]\in\mathbf P M$ off $[v]$ adds one affine parameter. For fixed $v$ the plane $\langle u,w\rangle$ in $\ker D_v$ is isotropic for $B_v$, projects injectively modulo $v$ by $D_u(w)=0$ and $D_u(u)\ne0$, and is marked by the two ordered diagonal axes $u,w$ of its separable binary cubic. Conversely all such marked planes supply exactly the lift incidence. The relative isotropic Grassmannian here is smooth over the open of $X$ with $B_v$ nonsingular, by choosing the projected isotropic plane in the nonsingular quotient and then its lifts. The marking is étale because the axes are the two simple roots of the binary Hessian. Generic smoothness of projection to $(u,v)$ proves the claim. Thus $C$ is a smooth elliptic quartic by connectedness and adjunction.

## Varying $u$ along a line

Write $E=\langle v,w\rangle\subset H$ for the vector space of any of the above lines. We will use 
\[
 E^{\perp_Q}/E\xrightarrow{\;\sim\;}\operatorname{Sym}^2 E^*,\qquad
 d\longmapsto B(-,-,d)|_{E\times E}.
\]
Both sides have dimension three. A nonzero kernel vector would let $w$ move by this vector to first order with $v$ fixed, contradicting the vanishing tangent space just proved.

Write $D$ for a lift of $E^{\perp_Q}/E$ in $H$. Let $K=\ker B(E,E,-)$, of dimension five, and take $T$ complementary to $E$ in $K\cap H$. It has dimension two. The preceding isomorphism implies $T\to E^*$ via $B(u,-,-)$ is an isomorphism. In particular
\[
 V=E\oplus ku\oplus T\oplus D.
\]
For any $\lambda\in E^*$ let $d=d(\lambda)\in D$ correspond to $\lambda^2$, and $h=h(\lambda)\in T$ correspond to $-\lambda$.

**Claim.** For a general triple $(u,v,E)$ on any component dominating $(u,v)$ and $\lambda\ne0$ annihilating $v$, the scalar $b=B(v,h,h)$ is nonzero.

First, the family of its $E$'s has dimension at least eight and covers $X$. Indeed the triples have dimension eleven and cover $X$ via $v$. For fixed $E$, $v$ has dimension at most one. Modulo $E$, the projective class of $u$ is an isolated solution on $\mathbf P(K/E)$ to the two quadratic equations $B(E,u,u)=0$, since their differential in the directions $T$ is invertible. Thus for fixed $E$ the local dimension of choices of $[u]$ is two. This proves the bound. For fixed $(u,E)$, $v$ varies freely along the line.

If the claim failed generically, the quadratic polynomial $B(-,h(\lambda),h(\lambda))|_E$ would annihilate $\ker\lambda$ for every $\lambda$. It would then equal $L(\lambda)\lambda$ for a linear form $L$, by coprimality of the two coordinates of $\lambda$. Replacing $h$ by $h+L(\lambda)u/2$ gives a two-space in $K$ disjoint from $E$ on which $B(E,-,-)$ vanishes. A zero of the binary cubic on that two-space gives a plane on $X$ containing the given line.

This is impossible for our family. Otherwise some irreducible family of planes in $X$ would have dimension at least $8-2=6$ and cover $X$. For a plane $\Pi$ its normal bundle is the kernel of
\[
 \mathcal O_\Pi(1)^5\longrightarrow\mathcal O_\Pi(3)
\]
given by five quadrics with no common zero. If the quadrics span at least four dimensions, their linear multiples fill the cubics. Indeed three general ones form a regular sequence, and the Artinian complete intersection quotient has socle degree three and one-dimensional degree three. A fourth independent quadric has some nonzero linear multiple in that quotient by the socle pairing. Thus the tangent dimension is $15-10=5$. If instead the quadrics span three dimensions, the linear syzygies are only those from constant relations, as the three independent ones are a regular sequence. The normal sections then lie entirely in a rank-two subbundle $\mathcal O_\Pi(1)^2$, so cannot generate the rank-four normal bundle even at a general point. This contradicts generic smoothness of evaluation for a covering family. Fewer than three quadrics cannot be base-point free on the plane. This proves the claim.

Normalize $\lambda$ by $\lambda(v)=0,\lambda(w)=1$. For $z=rw+sv\in E$ replace $u$ by $u_z=u+z$. This preserves $a$ and $E\subset Y_{u_z}$. Define $Q_z=B_{u_z}$ and
\[
 d_z=d+rh+(r^2/a)u.
\]
Then $D_{u_z}(d_z)=0$, $Q_z(E,d_z)=0$, $B(E,E,d_z)=\lambda^2$ as a bilinear form on $E$. Indeed these identities follow by expansion using $B(u,e,h)=-\lambda(e)$ and $B(u,e,d)=0$ for $e\in E$. The map to $\operatorname{Sym}^2 E^*$ displayed above remains an isomorphism after this replacement. Its kernel is zero on the quotient since on $K=E\oplus ku\oplus T$ the $E$-pairings first remove $T$, then $D_{u_z}$ removes $u$. In particular $D_{u_z},B(u_z,v,-),D_v$ stay independent, and the equations of the line through $v$ continue to cut transversely at $w$. The latter follows directly because the kernel calculation is the linearized line calculation.

The tangent direction to $C$ at $[w]$ for this new pair is represented by $d_z$ modulo $E$. Its being tangent to a ruling of the first quadric, where that quadric is nonsingular, is the equation
\[
 A_z(\lambda)=Q_z(d_z)=B_u(d+rh,d+rh)+B(z,d+rh,d+rh)-r^4/a=0.
\]
The expression is nonzero as a polynomial in $(r,s)$, by the $r^4$ term. The perturbations of a general triple by $z$ remain in the same component wherever the general properties persist, since $z=0$ is the identity and a general triple lies in only one component. Thus at a general pair no line through $v$ has this tangency. This proves the desired simultaneous nonvanishing of $F(w)$ at all the ramification points once nonsingularity of $q_1$ is established.

## Producing a simple zero and proving nonsingularity

The coefficient of $s$ in $A_z(\lambda)$ is
\[
 B(v,d+rh,d+rh)=B_v(d_z,d_z)=br^2+O(r),\qquad b\ne0.
\]
For general $r$ solve the linear equation $A_z(\lambda)=0$ for $s$. At infinity its solution satisfies $s=r^2/(ab)+O(r)$, and $q_2(d_z)\ne0$.

At this solution $q_1$ is nonsingular. To see it, write $\mu(v)=1,\mu(w)=0$ and differentiate $A_z(\lambda+t\mu)$ with $z$ fixed. In the formula for varying $\lambda$ use $r=\lambda(z)$, whose derivative is $s$, and the same linear and quadratic maps $h,d$ as before. We obtain
\[
 \partial_t A_z\big|_0=2rs^2b-4r^3s/a+O(r^4)
 =-2r^5/(a^2b)+O(r^4)\ne0.
\]
All orders refer to rational functions of $r$ at infinity. The leading terms are from differentiating $r^2 B(z,h,h)$ and $-r^4/a$. Now $[w]$ is isotropic for $q_1$ and $q_1(w,-)$ on $R$ is nonzero, for instance pairing with $h$ gives $-1$ after correcting by a multiple of $u$ to kill $D_{u_z}$. The two-space $w^\perp/\langle w\rangle$ in $R$ corresponds exactly to the quadratic forms on $E$ vanishing at $(v,v)$. Its two independent vectors given by $d_z$ and $\partial_t d_z|_0$ have nonzero mutual pairing by the displayed derivative, while $d_z$ is isotropic. The two-space is nonsingular, proving the assertion. Since this specialization is in the closure of the general pair family, $q_1$ is nonsingular generically as well. More explicitly, the affine space of $z$ is irreducible and its origin gives the original general pair, so the entire family is contained in that closure.

At the specialized pair $C$ is smooth at $[w]$ and the first ruling tangency there is simple, even if $C$ is singular elsewhere. Indeed on the smooth first quadric the restriction of the second quadric to the ruling line generated by $w,d_z$ has exactly a double zero by $q_2(d_z)\ne0$. Thus one ruling has ramification index two and the other is unramified. Equivalently in local product coordinates on the first quadric the tangent value $q_1(d_{\rm tan})$ is a unit times the product of the derivatives of the two ruling coordinates in a curve parameter. It has a simple zero.

The base $(u_z,v)$ is smooth in the pair incidence by independence of the three covectors above. In the relative curve of directions the equation $F(w)=0$ also cuts an étale multisection locally since its derivative along the fibre is $3B(w,w,d_z)=3$. On this multisection we can vary $s$ with $E,v,w$ fixed. The derivative of the ramification equation there is $\partial_s A_z=q_2(d_z)\ne0$. Thus the multisections intersect transversely. In particular $F(w)/a$ has a simple zero on the ramification incidence, on a geometric component which dominates the pair space by étaleness. This proves the noncube assertion, independently of the behaviour of the other seven points at this specialization. At the general pair the eight points exist and are distinct since a smooth $(2,2)$ curve has two separable degree-two ruling maps ramified at four points each, with no tangent lying in both ruling directions.

## Odd order on the line cover

Use the special pair, writing $u$ for $u_z$, $d$ for $d_z$, and $\beta=B_v(d,d)\ne0$. In the deformation of §2 of octonary-quintic-point-proposal.md take $v_\epsilon=v+\epsilon^2 l$ with
\[
 D_v(l)=\beta/3,\quad D_u(l)=B(u,v,l)=0.
\]
The lifted line $W=\langle w',v'\rangle$ exists by the divided-equation calculation there. Only the chosen tangency must be simple and $q_2(d)\ne0$ is needed for this lift. We have $w'=w+O(\epsilon)$, $v'=v+\epsilon d+O(\epsilon^2)$ and the binary coefficients on $W$ are
\[
 F(w')=O(\epsilon),\quad
 3B(w',w',v')=3\epsilon+O(\epsilon^2),\quad
 3B(w',v',v')=O(\epsilon^2),\quad
 F(v')=\epsilon^2\beta+O(\epsilon^3).
\]
In the second identity the possible extra first-order term vanishes since $B(v_\epsilon,w',w')=0$ identically, and $B(w,w,d)=1$. The last two identities follow from the same orthogonality identities as in §2. The term $-4B_{\rm bin}^3D_{\rm bin}$ is the unique leading term of the binary discriminant, of order five. On $U=\langle u,v_\epsilon\rangle$ the discriminant has order four by $F(u)=a\ne0$, $F(v_\epsilon)=\epsilon^2\beta+O(\epsilon^4)$ and the mixed terms of order at least four.

The initial arc can be perturbed at sufficiently high order into any prescribed dense open of the two-plane space, preserving the leading terms of the divided equations and their simple selected solution. For example add very high powers of $\epsilon$ times algebraically independent vectors to the moving basis before lifting $W$. The generic pair then meets every prescribed dense open and the orders remain unchanged. In particular, if the 16-line cover is geometrically integral over its étale open, neither the $W$ discriminant nor its product with the $U$ discriminant can be a square up to constants on the cover. For the square-class argument the independent vector parameters can be taken transcendental, making the projected arc dominant. The $U$ discriminant itself can be handled by the primitive-action argument of the higher-dimensional note.
