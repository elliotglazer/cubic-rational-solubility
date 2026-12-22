# Which residual skew ambiguities can survive?

Arithmetic note for [neighbor.md](neighbor.md), 21 December 2026. This is a calculation in its simultaneous-conjugation setting. The assertions below presume a compatible marking and the stated old place. They do not give existence of that marking, the elliptic switches, or a solution for all cubic surfaces.

## 1. Hypotheses and coordinates

Write $\lambda$ for the external CM operator and $\lambda_d=\zeta_d-\zeta_d^2$ for the internal one in the root lattice. Thus $\lambda^2=\lambda_d^2=-3$. Keep the lattices
$$
 R_0=\mathcal O_d^3+\lambda_d^{-1}\mathbf Z_3\mathbf e,\qquad
 \Lambda=\{\lambda_d^{-1}z:z\in\mathcal O_d^3,\ \sum z_i=0\bmod\lambda_d\},\qquad
 \mathcal M=R_0+\lambda\Lambda,
$$
where $\mathbf e=(1,1,1)$, $\mathcal O_d=\mathbf Z_3[\zeta_d]$ and the two terms in $\mathcal M$ use the external CM coefficient ring. The variety $M$ carries the external $\chi$-twist in neighbor.md. On $\mathcal M/\lambda\mathcal M$ use $i$ for the coefficient of $\lambda\ell$, $\ell=(1,-1,0)/\lambda_d$, and $v$ for the residual root component $\mathcal R=R_0/3\Lambda$. Then $F=M[\lambda]=\epsilon\oplus\epsilon\chi\mathcal R$.

Assume the internal rotations form a subgroup $K\subset\mathbf F_3^3$, the cyclic permutation $\rho$ is either present or absent, and simultaneous negative conjugation $\tau$ is present with $\chi(\tau)=-1$. Here $\chi$ is trivial on rotations and permutations. We assume the actual elements of the subgroup act this way. In particular a cyclic permutation alone is available whenever the permutation projection is nontrivial and $\tau$ belongs to the group. Indeed conjugating $n_c\rho$ by $\tau$ changes $c$ into $-c$ and yields $2c\in K$ by division.

Use coordinates $(t,x,u)$ on $\mathcal R$, of dimensions $1,3,1$ respectively. The top $t$ records the pole coefficient on $\lambda_d^{-1}\mathbf e$, the bottom $u$ can be represented by a multiple of $\lambda_d e_1$, and the middle is the reduction of the three integral real coordinates. Adjust the top vector by the bottom to make it isotropic. As in [prym-small-W.md](prym-small-W.md), after harmless scalar choices the form on $\mathcal R$ is $2tu+x\cdot x$ and the internal action is
$$
 n_c(t,x,u)=(t,x+ct,u-c\cdot x+c^2t),\quad
 \rho(t,x,u)=(t,\rho x,u),\quad
 \tau(t,x,u)=(t,-x,u).
$$
In this formula $c^2=c\cdot c$ and a common change of sign of the rotation coordinates is allowed. Put $p=(i,x)$ and give the four-space $P$ the orthogonal sum of the norm $ri^2$, $r\ne0$, and $x\cdot x$. On the underlying six-space the residual form $\beta$ is $2tu+p^2$. After dropping the common $\epsilon$ scalar, $\tau$ acts on $F$ as $(t,p,u)\mapsto(-t,p,-u)$.

## 2. Classification

A skew map $A:F\to F^\chi$ is a linear map on the underlying vector space skew for $\beta$ and intertwining Galois up to the character $\chi$. The sign of $\tau$ forces it to be off-diagonal in the two-plus-four splitting. Hence it is exactly
$$
 A(t,p,u)=(-b\cdot p,\ at+bu,\ -a\cdot p),\qquad a,b\in P .
$$
If $\rho$ is present then $a,b$ are $\rho$-fixed. Commuting with $n_c$ for $c\in K$, viewed as $(0,c)\in P$, requires and suffices that
$$
 b\cdot c=0,\qquad b\wedge c=0.
$$
Indeed the top coordinate gives $b\cdot c=0$, and the middle gives $b(c\cdot p)=c(b\cdot p)$ and $bc^2=0$. The latter follows from the other two conditions. Substitution in the bottom coordinate gives no new equation. In particular, for nonzero $K$ the only possible nonzero $b$ occurs when $K$ is an isotropic line, and $b$ then runs on this line in the middle coordinates. Every nonzero isotropic vector here has three nonzero coordinates. If $\rho$ is present, that line is necessarily $\langle\mathbf e\rangle$.

## 3. Integral geometric lifts

Each operator in this section preserves $\mathcal M$, commutes with $\lambda$, transforms with character $\chi$ and is skew-adjoint for the polarization. It therefore gives the skew pair on the two grades needed for the zero entry of the secondary pairing in neighbor.md §2. It suffices to work up to denominators prime to three.

* The $x$-coordinates of $a$ are realized by $\lambda_d$ on individual internal factors, zero on the others. When $\rho$ is present use their sum. Each sends $R_0$ and $\Lambda$ into integral internal vectors, hence preserves both lattices. The map on the pole has a nonzero entry on the specified middle axis. The map on the bottom is zero modulo $3\Lambda$, and the $i$-axis dies because the image of $\ell$ is in $R_0$. This realizes precisely the asserted span.
* For the nonzero $b$ case, conjugate the individual negative coordinates by negative complex conjugation in the corresponding $A_2$ factors to reduce the rotation line to $\langle\mathbf e\rangle$. These are root-lattice isometries that preserve $\Lambda$, commute with $\tau$ and carry the individual rotations to their inverses. With a permutation present no such conjugation is needed. In the reduced coordinates use the internal operator $\mathbf e\mathbf e^{t}/\lambda_d$. It preserves $R_0$ because the coordinate sum of a root vector belongs to $\mathcal O_d$, and it preserves $\Lambda$ by skew-adjointness and duality. It commutes with a common rotation and with $\rho$, and changes sign under $\tau$. It kills $\ell$ and takes $\lambda_d e_1$ to $\mathbf e$, giving the required $b$ up to the already realized middle part of $a$.
* If $\rho$ is absent, the $i$-coordinate of $a$ is realized by the **external** operator $\lambda\,\mathrm{diag}(1,-1,0)$. Write $D_0$ for this diagonal matrix. One has $D_0R_0\subset\Lambda$ by the zero coordinate sum of $(1,-1,0)$ and $3D_0\Lambda\subset R_0$ directly. These inclusions give integrality on $\mathcal M$. The operator is skew by the external conjugation, transforms by $\chi$, and commutes with all rotations. The vector $\lambda\ell$ goes to $-3D_0\ell$, which is nonzero on the bottom since $(1,1,0)$ has nonzero coordinate sum mod three. Integral real vectors map to zero on the residual module since $D_0$ sends them into $R_0$. This is the remaining skew direction.

Consequently for $K\ne0$ the only direction yet to consider is the $i$-coordinate of $a$ **when $\rho$ is present**. Its membership in the second Selmer group is excluded by a single local test.

## 4. The old $\Gamma_2$ place

Suppose $q\nmid 3$ is split on $\chi,\epsilon$, the line field is unramified there, and the internal Frobenius is $g=n_d\rho^{\pm1}$. Suppose the companion Jacobian $E$ locally has good reduction after undoing a ramified cubic scalar twist, and the marked companion class $c$ is ramified in its ordinary $\lambda$-Kummer line. Let $\theta=(c,v)$ be ordinary Kummer for $M$ there and write $\gamma=t(v)$. These are the local hypotheses intended at a good $\Gamma_2$ transverse marking. In the diagonal local equation with the first and third coefficients of valuation two the product has valuation four, and the companion binary-root class has nontrivial inertia. See [prym-affine.md](prym-affine.md). The following argument uses the hypotheses just stated and works even when $g$ is of order three.

For each residual cocycle, use subscripts $I,F$ for evaluation at a tame inertia generator and at Frobenius, the latter modulo coinvariants when needed. For $E$ the action on the length-two CM torsion is multiplication by $1+\lambda z_I$ on inertia and $1+\lambda z_F$ on Frobenius, with $z_I\ne0$ since the inertia scalar is primitive cubic. The inertia-invariant 3-primary torsion is precisely the $\lambda$-kernel. At residue characteristic different from three, Kummer images are computed on rational 3-primary torsion by passing to a finite-index formal subgroup uniquely divisible by three. Thus the companion Kummer slope is $c_F=h c_I$ with $h=z_F/z_I$.

The same calculation on $M$, with $g$ acting on the lattice, uses a target vector $\lambda\ell\,i_0+r_0$ modulo $\lambda\mathcal M$, $r_0\in R_0$, fixed by $g$ modulo $\lambda\mathcal M$. The inertia discrepancy divided by $\lambda$ is $z_I$ times that residual vector. In particular $c_I=z_I i_0$. For Frobenius the scalar term again contributes $h\gamma_I$ to $\gamma_F$. There is one further contribution. Namely $(g-1)r_0\in3\Lambda$ since the root class is fixed. On division by $\lambda$ this can only contribute on the $i$-axis. But $(g-1)\lambda\ell\,i_0$ upon division contributes $(g-1)\ell\,i_0$ in the root lattice. Therefore
$$
 \gamma_F=h\gamma_I+z_I^{-1} t((g-1)\ell)c_I .
$$
One has $t((g-1)\ell)\ne0$: reducing the numerator of $\ell$ modulo $\lambda_d$, the rotations act trivially there and either cyclic permutation changes $(1,-1,0)$ by $\pm\mathbf e$ modulo three. The coinvariant test is well-defined since $t$ is invariant under $g$. This proves $c\cup\gamma\ne0$, as the tame local symbol is proportional to $c_I\gamma_F-c_F\gamma_I$. No prior assertion that $\gamma$ is unramified is necessary. In the order-nine case $\mathcal R^g$ has zero top projection (sum the middle fixed-vector equations and use $\sum d_i\ne0$), so $\gamma$ indeed is nonzero unramified.

Let $u_*$ be a bottom vector with $\beta(v,u_*)=s\,t(v)$, $s\ne0$. The exceptional skew direction sends $\theta$ to $(\gamma,-(r/s)c u_*)$, up to a scalar. Its local Tate pairing with $\theta$ equals
$$
 r(c\cup\gamma-\gamma\cup c)=2r\,c\cup\gamma\ne0 .
$$
The ordinary Kummer spaces of dual isogenies annihilate one another. This rules out the exceptional direction in the opposite Selmer group, even after adding any of the realized skew directions. In the full monomial situation the only surviving skew direction is the simultaneous internal rotation difference.

## 5. With no internal rotations

If $K=0$ the classification in §2 still holds, but the lift argument in §3 was not asserted to handle arbitrary $b$. There is a separate elementary geometric reduction. Pass to the extension of degree at most two removing $\tau$. If $\rho$ also vanishes, all lines split. Otherwise the projected weight
$$
 w=(1,-\zeta_d,0)/\lambda_d
$$
has norm $4/3$ and $(w,\rho w)=(w,\rho^2w)=1/3$ for the trace metric. With the appropriate common sign the three weights are the projections of lines: choose the coset of $\Lambda/R_0$ corresponding to divisor degree one, then add $H_X/3$ to each projection in the Picard group. The resulting class has degree one and self-intersection $-1$. Riemann–Roch gives an effective representative since $K_X$ minus the class has negative degree, and degree one forces a line. The intersections of distinct lines in this orbit are $1/3-1/3=0$. Contracting the stable disjoint triple gives a degree-six del Pezzo surface. The [degree-six Hasse principle](https://www.numdam.org/item/10.1007/BF02684357.pdf#page=12), p. 109, Corollary 2, suffices over the number field. Points lift to the blowup, as a rational point at a center has a projective line as fibre. As elsewhere, descent from an auxiliary field of degree prime to three uses the separate cubic point descent theorem.

## 6. Scope of the calculation

The subgroup with a simultaneous negative conjugation aligned with $\chi$ is an assumption, not a consequence for an arbitrary subgroup of the Weyl group. The local test presumes the indicated simultaneous Frobenius and marking. For an arbitrary input surface both these hypotheses and the full translation hypothesis of neighbor.md need verification or separate reductions. The skew classification alone also does not establish any Cassels–Tate variation formula.

## 7. Self-adjoint directions for the higher lift

For the odd steps of [jet.md](jet.md), a self-adjoint map $F\to F$ commutes with $\tau$ and therefore has the form
$$
        (t,p,u)\longmapsto (a t+b u,\ Pp,\ d t+a u)
$$
for a self-adjoint $P$ on the four-space above. If $K\ne0$, commuting with the rotations forces $b=0$ and $P(c)=a c$ for every $c\in K$, which also suffices. Thus after subtracting a scalar the possibilities are $t\mapsto u$ and the symmetric forms on the quotient of the four-space by $K$, subject to the cyclic symmetry if present. Here a symmetric form is viewed as a self-adjoint endomorphism using the given nondegenerate form on the four-space.

For full rotations with $\rho$, the only possibilities after removing the identity are $t\mapsto u$ and the $i$ projection. They are both excluded at a split-sign $\Gamma_2$ place with pure permutation $g=\rho$ as in jet.md §8. In detail an $i$ residue produces a nonzero top slope correction, impossible on either image. Once the $i$ coefficient vanishes, a pure $u\gamma$ has the wrong scalar slope since $u$ survives in the coinvariants, and the $\gamma$ slope is shifted by the calculation in §4.

For full rotations without permutation, $t\mapsto u$ is induced up to a nonzero scalar by the self-adjoint operator $3\operatorname{diag}(1,0,0)$. This preserves both lattices and takes the pole to $-\lambda_d e_1$. The $i$ projection is excluded by a $\Gamma_2$ prime of nonpermuting rotation $n_a$ with at least two nonzero entries. Indeed the discrepancy of $\ell$ has middle coordinate proportional to $(a_1,-a_2,0)$, nonzero modulo $\langle a\rangle$. If in doubt one may choose all three entries nonzero.

When $\rho$ is absent and the rotations have a repeated coordinate, reduce equal-up-to-sign characters by the individual negative conjugations as in §3. Suppose all three coordinates have nonzero characters. The cases to discuss are $(a,a,b)$ with $a,b$ independent, or $(a,a,a)$. Then $K^\perp$ in the middle space is respectively spanned by $(1,-1,0)$ or equal to $\mathbf e^\perp$. Choose $h$ in this perpendicular space supported on the equal-coordinate block, lifting it integrally with coordinate sum zero. The following operators are self-adjoint and preserve the CM lattice:
$$
                 hh^t,\qquad (\lambda_d/\lambda)hh^t .
$$
For the first use the sum condition and skew duality of the lattices. For the second, $\lambda_d hh^t R_0\subset3\Lambda$ and $\lambda_d hh^t\Lambda\subset R_0$, by the same sum condition. It is self-adjoint since both CM factors are skew and is invariant under simultaneous conjugation. The first induces the rank-one form on the $h$ coordinate, up to a possible $i$ projection. The second exchanges $i$ with $h$ up to an invertible normalization whenever $h\cdot(1,-1,0)\ne0$, as one sees on $\lambda\ell$. Those $h$ span $K^\perp$ in the two cases in question. Hence all symmetric directions except the separate $i$ projection are accounted for. The same local test excludes that last projection after subtraction of liftable maps.

With rank-two sum-zero rotations $K=\mathbf e^\perp$, there is a special difficulty. The residual symmetric exchange of $i$ and the isotropic $\mathbf e$ commutes with the indicated group, but the operators $hh^t$ used above need not commute with distinct rotations. At a pure rotation $\Gamma_2$ prime with $\mathbf e\cdot x(b)$ unramified the exchange can satisfy the ordinary local condition by the symmetry of the discrepancy matrix: the slope correction for the $\mathbf e$-direction is the $i$-coordinate dual to the $\mathbf e$ projection of the correction for $i$. Thus a general higher-step exclusion in this smaller group is not asserted here.
