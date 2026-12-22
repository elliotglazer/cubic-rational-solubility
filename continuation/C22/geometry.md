# Independent geometric check of the Hesse pencil

I checked C16/c16geometry.tex against the Hesse equation in C09 and the lattice convention $\Lambda_V=\chi T_3 V$. The norm-three construction is valid, including divisibility on the original fivefold. It does not assume the desired elliptic factor in advance. The proof below records the checks that seem most sensitive to an omitted degree, sign or saturation argument. I also checked the resulting inputs to C09/c09descent.tex. All constructions here are in characteristic zero.

## 1. Fano input and the cone elliptics

For the Albanese embedding $j:\mathcal S\to J$ of the Fano surface take the usual principal class $\Theta$. We use $j_*[\mathcal S]=\Theta^3/3!$ and the canonical incidence formula $K_{\mathcal S}\equiv3j^*\Theta/2$. The cotangent map identifies the embedded tangent planes in $\operatorname{Lie}J$ with the two-spaces of the lines in the cubic. The automorphism identification is the projective differential on the Albanese. These are precisely [Roulleau, Elliptic curve configurations, Theorem 7 and Proposition 12](https://arxiv.org/pdf/0804.1861#page=3) and [Roulleau, Fano surfaces with 12 or 30 elliptic curves, Theorem 11](https://arxiv.org/pdf/1001.4855#page=4), with $K_{\mathcal S}\equiv3C_s$ and $j^*\Theta\equiv2C_s$. The Plücker class is $K_{\mathcal S}$ also by adjunction on the Grassmannian, since the normal bundle is $\operatorname{Sym}^3\mathcal L^\vee$ for the tautological rank-two bundle $\mathcal L$. The all-surfaces marking used here is the line-difference isomorphism of paper/mastergeo.tex, not an irreducibility assertion for this small Galois group.

Write $G=U^3-h_0V^3$, $t=((a^2-9)V-(a^2+3)U)/12$, $z=V-U$, $H=G+t^3$, $M=(a^2-9)/2$. Over the field trivializing the coordinate twists the threefold is
$$
             x^3+y^3+3txy+G(z,t)=Z^3.
$$
On the cone hyperplane $\zeta^i x+\zeta^{-i}y=t$ the equation becomes $Z^3=H(z,t)$. Varying $[z:t:Z]$ gives a smooth plane cubic in the Plücker embedding, hence a curve of $\Theta$-degree two. Its Albanese map is an embedding up to translation. The tangent line to this elliptic image is the common vertex, by intersection of the varying two-spaces. Fixing the identification of the three parameter curves by the rotation $\alpha=(\zeta x,\zeta^{-1}y,z,t,Z)$ gives maps $j_i:E_H\to J$. The multiplier of the differential of $\alpha$ relative to this displayed matrix is one, since $\alpha$ is a product of two conjugate coordinate interchanges whose differential multipliers are equal signs. Consequently $j_0+j_1+j_2=0$ on differentials and as maps. Their cyclic inner product in $\mathbf Z[\zeta]$ has real part $-1$ and absolute value less than two by independence. This forces $-1$. Thus $j_0-\zeta j_1,\ j_0-\zeta^2j_1$ are orthogonal of norm three and have integral divided difference.

For the coordinate twists, a determinant $u$ taking $H$ to $Yt(Y+t)$ satisfies $u^6\Delta=1$ for the binary discriminant. The elliptic invariant differential scales by $u$, just as the parameter $u^{-3}$ acts on $dY/X^2$ in $Y(Y+T)=X^3$. This gives $\tau_H=\sqrt\Delta$ modulo cubes over the positive field. The two rotation characters produce the pair $\tau_H/D,\tau_H D$. Indeed
$$
           \tau_H h_0=\frac{M^3 a}{2(M+18)^2}
                 =D\left(\frac{M}{2(M+18)}\right)^3
$$
up to a cube sign. Their positive parameters are $T_b=1/h_0$ and $T_b/D$. This is the source of the precise relative digit $-d$.

## 2. Line lattice and first neighbor

For $v_3(a)=2$ none of $M,M+2,M+18,a$ vanishes. In particular the charts involving $A_3=-M(M+2)/(2(M+18))$ are valid. The factorization $\prod_i(\zeta^ix+\zeta^{-i}y-t)=x^3+y^3+3txy-t^3$ yields the nine grid lines. For the other eighteen, with $P=H(z,1)/A_3$, interpolation at its roots gives $\sum(r_j-u)/P'(r_j)=0$, $\sum r_j(r_j-u)/P'(r_j)=1$, and
$$
      \prod_j 3(r_j-u)/P'(r_j)=27A_3^3 H(u,1)/\Delta.
$$
This gives exactly the required $-A_3$ at a root of $H_*$. For equal slope, different intercept and equal $u$, an intersection would give $x=y=0$. The polynomial $3(r-u)(z-rt)+tP'(r)$ is linear in $r$ after cancellation. It vanishes at the three roots, so evaluation at $u$ gives $t=0$ and then $z=0$. For opposite slopes and distinct $u,u'$, agreement at one position forces the remaining two roots there to sum to $u+u'$, giving a shared root of $H,H_*$, impossible. Together with the evident shared-coordinate cases these checks give the stated incidence table by the ten intersections per line.

In the auxiliary Eisenstein lattice, duality for the trace on $\mathcal O_d=\mathbf Z[\zeta_d]$ first gives $\lambda_d^{-1}\mathcal O_d^3$. Pairing against $(1,1,1)/\lambda_d$ imposes $\sum x_i\in\mathcal O_d$. The proposed differences generate the lattice because single index changes generate each integral direction, and the difference between two cyclic coordinate-pair labels supplies the remaining index three. Each label has squared trace norm $4/3$. The cross terms of two labels are $1/3$ for skew lines and $-2/3$ for meeting lines, by $\operatorname{Tr}(\zeta_d^{j-k})=2$ or $-1$. This proves the primitive lattice identification.

In the quotient by three times its dual the increments $j\mapsto j+1$ on the cone lines are $y-\epsilon i z$. Their trace norm is one modulo three, while their actual polarized norm is two by the cone embedding. The negative trace normalization follows by full-family monodromy as in paper/mastergeo.tex. Thus the two cone images are independent modulo $\lambda$ and span $\langle y,z\rangle$. Both norm-three axes reduce to nonzero multiples of $z$. In particular each is an elliptic embedding. A nontrivial kernel would have order three by its norm and would be deck-stable, so would be the first kernel killed by $\lambda$, contradicting reduction. The three positive rotation coordinates $x=(\theta+d,\theta-d,\theta)$ give $r_x v=v-(x\cdot v)z$ on integral-coordinate vectors and $r_x h=h-x-(x\cdot x)z$. The displacement of the initial line is $d(b+b^*)+\theta y-d\theta z$. The two characters are independent on every indicated rational fiber by their first unit grade and valuation at three, and generically by their orders at $m=0,1$.

The two normalized generators $w_i$ reducing to $z$ have $e_i=w_i/\lambda$ with $e_2-e_1$ integral and reducing to $y$ modulo $z$ by their relative digit. Let $T_0\subset T_J$ be the inverse image of $z^\perp$, $T'=T_0+\mathcal O e_1$. Both index changes are three. Pairing with $T_0$ is integral, $e_1$ has unit norm and $T'$ is self-dual. The subgroup $\lambda^{-1}T'/T_J\subset J[3]$ has order $3^5$ and is isotropic for the three-Weil form because $3H(\lambda^{-1}v,\lambda^{-1}w)=H(v,w)$ is integral. Its quotient has the principal polarization pulling back to three times the original. The map sends each $w_i$ into $\lambda^2T'$, so the resulting homomorphism factors by $[\!-3]$ on the source. Its divided norm is $3\cdot3/9=1$. The two unit axes split orthogonally, with polarized complement $C$. In $T'/\lambda T'$, writing $Q=\lambda h=e_1+e_2+e$, one has $Q\cdot e_i=1,\ Q^2=0,\ e^2=1$. The middle quotient is $Q^\perp/Q=z^\perp/z$, and the positive first digit after subtracting the first elliptic scalar obeys
$$
           D^\circ e=d e-\theta b .
$$
Indeed $D^\circ Q$ has middle $dy-\theta b$, and pairing against $e_1$ determines the multiple of $Q$ uniquely.

## 3. A smooth fiber and the integral restriction statement

For one of the two norm-three maps write $w_y$ for the one in the ambient $y$-direction. Its adjoint on the Albanese gives an elliptic map $f_y$ on $\mathcal S$. Consider
$$
 \Gamma\colon u^3=-G,\quad c^3=-H,\qquad
 (u,c,z,t)\longmapsto
 \langle (0,u,z,t,0),(u,-t,0,0,c)\rangle .
$$
The two branch sets are simple and disjoint. Thus the two independent cyclic extensions give a smooth connected degree-nine cover and genus ten. The displayed line is on the cubic by expanding the two line parameters. Its Plücker quadrics have no base point and the map is generically one-to-one, as the point with $x=0$ recovers the first generator projectively and the other generator is determined by the line and this normalization. The image has canonical degree eighteen.

For precision regarding the tangent identification, the normal derivative $N:V/\mathcal L\to\operatorname{Sym}^2\mathcal L^\vee$ has determinant valued in $(\det\mathcal L^\vee)^2$ up to a constant. The kernel of the symmetrization $\mathcal L^\vee\otimes\operatorname{Sym}^2\mathcal L^\vee\to\operatorname{Sym}^3\mathcal L^\vee$ is $\mathcal L\otimes(\det\mathcal L^\vee)^2$. Applying the adjugate in the second variable and canceling the determinant twists gives a morphism $\mathcal L\to T_{\mathcal S}$, equal to the inverse syzygy rule up to scalar when $N$ is invertible. Under the tangent bundle theorem any such endomorphism is scalar. Dualizing gives an endomorphism on all five global sections of $\mathcal L^\vee$, hence a linear map on the ambient vector space preserving each two-space. It preserves the general point of the cubic since distinct lines meet there. An irreducible nondegenerate cubic cannot be covered by the eigenspaces of a nonscalar map. Along $\Gamma$ the three partials in $z,Z,y$ span the normal quadrics generically. The derivative of the first line generator gives, at $t=1$, the quadratic $u'B(B-uA)$ on a general point $A(0,u,z,1,0)+B(u,-1,0,0,c)$. Removing the factor $B$ gives the tangent point $(u^2,0,z,1,uc)$. Thus $f_y$ is constant on $\Gamma$.

In a unitary coframe the pullback of the elliptic point class to $J$ is $3\omega_1$, with $\omega_i$ the coordinate area forms and $\Theta=\sum\omega_i$. The fiber has canonical degree $\tfrac32\int_J3\omega_1\Theta^4/3!=18$. Ampleness forces the displayed image to be the full fiber with multiplicity one. Its arithmetic genus is ten by adjunction, so its normalization is an isomorphism. This smooth connected fiber also forces connected fibers by Stein factorization. For $i_*:J_\Gamma\to J$, $i^*=i_*^\dagger$, integrating two first cohomology classes instead gives
$$
                          i_*i^*=3I-w_yw_y^\dagger .
$$
Indeed the same integral is zero on the first axis and three times the polarization pairing on each other axis.

There is a separate saturation issue here. The embedded elliptic gives a surjection on integral homology for its adjoint, so the elliptic point pulls back to a primitive degree-two cohomology class of $J$. The form $\int_J u v\Theta^3/3!$ on the integral second cohomology has determinant a unit at three. In a symplectic basis the five area coordinates have matrix $\mathbf 1\mathbf 1^t-I$, determinant four. For each pair of distinct axes the four mixed wedges pair in unimodular pairs and have no other partners. Thus restriction to $\mathcal S$ is injective modulo three by the minimal class formula. No fiber of $f_y$ can have every component multiplicity divisible by three. Any mod-three character of $\mathcal S$ trivial on the smooth fiber comes on the smooth open from the punctured base. A meridian of a component of multiplicity $m$ maps to $m$ times the base meridian. Since some such $m$ is invertible modulo three, every omitted base meridian has zero reading. The character extends over the full base and agrees on all of $\mathcal S$ since the complement of divisors surjects on the fundamental group. Applying the Kummer sequence to $\operatorname{Pic}^0$ now gives
$$
      \ker(i^*:J[3]\to J_\Gamma[3])=w_y(E_H)[3].
$$
Three-torsion on the quotient lifts to three-torsion on $J$ by divisibility of the embedded elliptic. Consequently the induced map $J/w_y(E_H)\to J_\Gamma$ has saturated image on the three-adic lattice, using also the finite-kernel assertion from the displayed trace identity.

## 4. The third axis and its norm

The rotation on $\Gamma$ sends $(u,c)$ to $(\zeta^{-1}u,\zeta c)$ and is free. Its degree-three quotient $\nu:\Gamma\to\mathcal B$ is $r^3=GH,\ r=uc$. Write $h=h_0$ temporarily, $s=z(z+1),\ p=(M+18)s,\ q=(M-6)s-6,\ R=p-6H/h$. The identity needed to map $\mathcal B$ to an elliptic has a short verification without interpolation. Put $r_0=H/h$. Then
$$
  4r_0-p=(2z+1)(4-(M+2)s),\qquad
  (1+4s)(4-(M+2)s)^2=-p^2/3+2(hp^3-q^3)/27.
$$
The second equality has coefficients $16,\ 48-8M,\ M^2-28M-60,\ 4(M+2)^2$. Squaring the first equality gives
$$
          G(-p)^3+h^{-1}Hq^3=R^3.
$$
Thus $Y=G(-p)^3/(Hq^3),\ X=r(-p)R/(Hq^2)$ satisfy $Y(Y+h^{-1})=X^3$. The degree-nine forms in the numerator and denominator of $Y$ have no common root. At the two roots of $p$, $H=\pm h$. At a potential common root of $G,q$ one has $H=1,\ s=6/(M-6)$, giving $R=36(M+18)/(M(M-6))\ne0$, a contradiction. At infinity $G,H$ are both nonzero. Comparing the two degree-three maps to the coordinate lines shows that the induced map $\varphi_0:\mathcal B\to E_b$ has degree nine. Hence $\varphi=\varphi_0\nu$ has degree 27.

The kernel of $\varphi^*$ on the source elliptic contains $E_b[\lambda]$, since $Y$ has divisor $3((0,0)-O)$ and $G/H=(u/c)^3$ on $\Gamma$. On $\mathcal B$ this ratio is not a cube. On the rational line $G/H$ and $GH$ are independent by the two branch valuations, and adjoining a cube root of $GH$ kills only its own Kummer line. Thus $\varphi_0^*$ is injective on $E_b[3]$, since any nonzero deck-stable subgroup would contain $E_b[\lambda]$. Pullback by the connected cyclic unramified cover $\nu$ kills at most three divisor classes, by associating the character of the function making the pulled-back divisor principal. Consequently $\varphi^*$ does not kill $E_b[3]$. Factoring on the **source** by $\lambda$ gives $j_b=\varphi^*/\lambda$ of norm $27/3=9$, nonzero on the first kernel.

The pullbacks of the three invariant differentials from the $z,t,Z$ coordinates are $(z,1,r)\omega$ by the tangent calculation. The nine poles of $r$ at infinity have order two, so $\omega$ already has its entire canonical divisor there. It is proportional to $dz/r^2$, with no zeros at finite points since the ramification index at each simple branch is three. Differentiating $Y$ gives
$$
 \varphi_0^*(dY/X^2)=
 \frac{G'(-p)q+3GH((-p)'q-(-p)q')}{R^2}\,\frac{dz}{r^2}.
$$
The prefactor is a polynomial by holomorphicity and has degree at most one since the numerator has degree at most seven. Its constant and leading terms are $-9h,Mh$, respectively. In particular the pullback is in the image from $J$. Thus $\varphi_*$ kills the connected kernel of $i_*$, by its differential, and duality gives $j_b(E_b)\subset i^*(J)$.

Set $B=i_*j_b/3$ initially as a rational homomorphism. Its image is invariant under the rotation and is therefore in the rational $C$ summand. From the fiber trace and the containment just proved,
$$
           i^*B=j_b,\qquad B^\dagger B=j_b^\dagger j_b/3=3 .
$$
The integral lattice of the invariant part of the quotient $J/w_y(E_H)$ is exactly the lattice of $C$ in $T'$. Indeed a representative $v+x e_y\in T_J$, $v\in C_{\mathbf Q_3}$, pairs trivially with the other $w_i$, so lies in $T_0$. Hence $v$ is integral on $C$. Conversely $Q\cdot e_y=1$ permits an integral $x$ making any such integral $v+x e_y$ reduce into $Q^\perp$, which is the image of $T_0$ in $T'/\lambda T'$. Saturation from §3 and $i^*B=j_b$ put $B$ in this $C$ lattice. Its reduction is nonzero because $j_b$ is nonzero on the first kernel.

The map defining the axis is invariant under the coordinate rotation, so receives no twist by $D$. Its positive elliptic parameter is $T_b$, that of $w_1$. Hence $D^\circ\bar B=0$. Pairing with $e$ gives $d\,(\bar B\cdot e)-\theta\,(\bar B\cdot b)=0$. Independence forces both pairings zero, so $\bar B$ is a nonzero multiple of $b$. In particular $\bar B\perp Q$. Thus the image is in the original $T_0\subset T_J$. Since $i_*j_b$ is an actual homomorphism, its divisibility on this lattice says it kills the entire three-torsion on the source. It factors through multiplication by three, proving that $B$ is an actual homomorphism on the original fivefold. The same residual test against $b\ne0$ excludes any kernel of order three. This last step is stronger than divisibility on the first neighbor alone.

## 5. Remaining polarization and descent checks

The replacement $b\mapsto b+A z,\ h\mapsto h+A b^*$ on the rational branch preserves the Gram matrix and both nilpotents. The extra $-A d z$ in the mark is a coboundary. A sign-compatible lift of $b^*$ on $C$ can be normalized by $H(B,b^*)=1$ since the pairing is a unit fixed by conjugation. Its plane with $B$ is unimodular. The perpendicular generator can be scaled to norm $-2$ by a square root in $1+3\mathbf Z_3$. Then $Q=e_1+e_2+e$ has norm zero and is in $\lambda T_J$ by the opposite sign of $\lambda T'/\lambda T_0$. In the second neighbor put $\beta_1=B/\lambda,\ t=\lambda b^*+\beta_1$. One has $H(t,\beta_1)=0$ and $H(t,t)=3H(b^*,b^*)-1$, giving precisely residual norms $-1,1$ on $t,e$. The quotient polarization and actual elliptic splitting are the same calculation as for the first neighbor. The two direct maps between $J,Y$ follow from both lattice inclusions after multiplication by $\lambda$, and $\overline\lambda=-\lambda$ gives the asserted adjunction.

A small wording issue in C16 lines 681–84 is harmless. A change of $y$ by a multiple of $z$ is excluded by sign on **both** pencils if the lifts respect their involutions. The text only needs the weaker fact that any such shift could be paid by the $\theta z$ coboundary when allowed. For the arithmetic it is useful to distinguish the field root $\ell=\zeta-\zeta^2$ and the deck endomorphism $\lambda=\sigma-\sigma^2$. The choice $\sigma:X\mapsto\zeta^{-1}X$ of C09 has differential $-\ell$. The cone and the repeated elliptic have the same deck type since $Z$ and $X$ transform by the same root. Choosing signed Tate generators is independent of the geometric homomorphisms. In particular no arbitrary three-adic unit is needed as an actual elliptic endomorphism.

I checked C09/c09descent.tex at this interface. The first character on the auxiliary pencil has the geometric bad set stated there. The local semisimple calculation at $d_I\ne0$ gives $L_I=\theta_I^2/d_I$, and the two dyadic orders fix the exponent of $3m^2+1$. On the genus-two factor the positive diagonal difference distinguishes the branch ordering and forces $C_0\sim1/T$. In the compact-type specialization at seven the outer elliptic has the reversed deck coordinate $(z-1)/x$. With $\zeta=2$ modulo seven the derivative of $\lambda$ is two, selecting $\pi_E=(-1-3\lambda)/2$ and $(\overline\pi_E-\pi_E)/\lambda^3=-1$. This fixes the remaining constant. The descent comparison uses the two rational fixed branch differences on the actual branch, so any discrepancy fixes all four quotient points and is a deck power. These calculations agree with $L=-\epsilon\kappa(h_0)$. They use the ordinary characteristic-zero Torelli, good-reduction and genus-two Jacobian inputs stated in C09.

## 6. Cardano factorization check

As a check independent of interpolation let $b_0=3m$, so $h=(b_0^2+3)/(b_0^2-9)$. The coefficients of $H/h$ in decreasing order are $(3b_0^2+5)/4,\ 3(b_0^2+7)/4,\ 6,\ 1$. The discriminant divided by $h^4$ is $-27 b_0^2(b_0^2-9)^2/16$. For the two cubics the Cardano numerators $(q_0+\sqrt{-27A_3^2\Delta})/2$, divided by $h^3$ and with compatible square roots chosen, factor respectively as
$$
 \frac{27}{64}(b_0+1)^3(b_0-3)(b_0+3)^2,\qquad
 -\frac{27}{64}(b_0+1)^3(b_0-3)^2(b_0+3).
$$
For the second discriminant one multiplies by $16/(3b_0^2+5)^2$. These formulas give the claimed inverse radical classes. At $a=9u_0$, $m=-\ell u_0$ has first unit grade after taking the ratio $(m+1)/(m-1)$ up to sign. Thus the independence check also covers the elementary parameters for which $D/9$ itself is a cube.
