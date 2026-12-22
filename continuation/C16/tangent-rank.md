# Extra genuine ranks forced at valuation two

Use [the tangent comparison](tangent-audit.md) with the horizontal refinement in [C09/tangent](../C09/tangent.md) and the proven wild sum in [C09/mixed-obstruction](../C09/mixed-obstruction.md). The result below concerns the actual line mark, beyond the stated sufficient test.

Let $v_3(a)=2$, in the non-elementary range, and take a good specialization over a number field $k/\mathbf Q$ of degree prime to three, $\zeta\notin k$. Use $L=k(\zeta)$. The degree-seven specializations with the extra degree-one place meet these assumptions. To state the rank consequences assume also $T,D$ independent in $L^\times/L^{\times3}$, automatic for those same specializations. A genuine mark on the indicated scalar over $L$ is equivalent to one over $k$ by restriction and corestriction on the image in $H^1(J)[3]$.

**Necessity.** If the original line mark is genuine, there exist additive first readings $s,r$ over $k$, not both zero, such that
$$
       s,r\text{ are genuine on }E(T),\qquad
       s\text{ is genuine on }E(T/D),\qquad
       (r,s)\text{ is genuine on }F_T
$$
in the V2 marked coordinates. In particular
$$
     \operatorname{rank} E(T)(k)\ge2,\qquad
     \operatorname{rank} F_T(k)\ge2 .
$$
If $s\ne0$ then $\operatorname{rank} E(T/D)(k)\ge2$ as well. If all ramification indices over three are prime to three, one necessarily has $s\ne0$.

**Proof.** In the audit the genuine first class is $\eta+W_0$ with
$$
          W_0=(\Delta_t-d)b+\mathcal D z,\qquad
          \mathcal D\equiv-\epsilon\nu\kappa(W)\pmod{\langle\tau,d\rangle}
$$
using the refined comparison. The coefficient of $\kappa(U)$ in this last congruence is zero, as checked in C09 by the two horizontal slopes. In detail, write it initially as $j\epsilon$. At $v=0,\ x=-3/a$ one has $U\sim Dh_0$ and $W=(3-a)/(3+a)$. At the two horizontal divisors $a=\pm3$ the third $t$ entry has nonzero inertia and the ratios to it of the two $e$ entries are opposite by the two saturated slopes. The ratios computed from the formulas for the two coefficients are $j-\nu,j+\nu$, forcing $j=0$. The two raw surface signs have ratio $\nu$. Thus the mixed correction is exactly the one tested in C09. The refinement is used here only for the second coordinate.

If $\eta$ is genuine, so is $W_0$. Choose an actual three-layer lift $W_3$ over $k$ with literal first representative $W_0$ using the signed V2 conventions. The map $f=\lambda:J\to Y^\chi$ has zero first coefficient on $b,z$. Therefore $fW_3/\lambda$ gives a genuine two-layer Kummer on $Y$ with additive upper
$$
           s Q+r R,\qquad Q=e_1+e_2+e,\quad R=t-\beta_1 .
$$
Indeed $f(b),f(z)$ start at order $\lambda^2$ in $Y$, and only the next $h,b^*$ entries contribute to the shortened upper. These equations prove the assertions on the factor readings.

If $s=r=0$, then the two-layer class shortens again to an actual first Kummer $Y_1$. Applying $g$ to the unshortened identity and using $gf=\lambda^2$ gives $gY_1=W_0$ on first representatives. This would realize the prohibited mixed test already on the second coordinate, since $g$ reduces on $e_1,e_2,e$ to $z$ and on $\beta_1,t$ to $b$. The $d,\tau$ ambiguity is genuine on $E(T)$. This proves $(r,s)\ne0$.

At every $w\mid3$ with $3\nmid e_w$, the parameter $t=-p^2v^3/(Dq)$ in C09/mixed-obstruction cannot be a nonzero unit by valuation. The displayed expression for $G$ there yields $T\sim D^2$ locally. Thus the simultaneous local first conditions give
$$
             r\in\langle d\rangle,\qquad s=0
$$
at that place. Indeed $K(T)\cap K(1/T)=\langle\tau\rangle$ by V5 since $T$ has nonzero valuation modulo three, while $K(T/D)=K(1/T)$ and the $e$ condition $K(TD)=K(1)$ contains only units. In particular there is a place over three of degree prime to three where $\theta$ remains nonzero and $s$ vanishes. If $s\ne0$ it is independent of $\theta$ globally.

If all $e_w$ are prime to three and $s=0$ globally, the $z$ coefficient of $W_0$ is the sum of the two actual elliptic first readings from the shortened $e_1,e_2$ entries and the lower $e$ character of a global surface Kummer with upper $rt$. This last lower is a global character since the first matrix digit on $F$ is diagonal. To check this coefficient explicitly, write $fW_3=\lambda(s Q+rR)+\lambda^2\xi$. The upper part contributes $s h+r b^*$ to $W_0$ only after multiplication by $\lambda$, hence zero on the first quotient. The lower $e_1,e_2,e$ entries contribute $\xi_{e_1}+\xi_{e_2}+\xi_e$ as claimed. At each wild place subtract from the surface lift a local multiple of the $t$ torsion lift, since $r$ is there a multiple of $\tau$. Its lower $e$ entry is a multiple of $\theta$ by V2. The remaining lower is an actual first $e$ reading. Both pair trivially with $\theta$ at three, the first by alternation and the second by C09/mixed-obstruction. The global elliptic contributions have total wild pairing zero by the same note. Thus the $z$ coefficient has total wild pairing zero, contrary to the nonzero total for $W$. This proves the last assertion.

Finally, since $T,D$ are independent, elliptic torsion supplies only the nonzero odd first lines $\tau,\tau-d$ on the respective curves. The surface torsion supplies exactly the two independent odd readings $\tau t,(\tau+d)e$. In each case the full first kernel is rational over $L$ and maps injectively to the first quotient by these readings, ruling out additional rational 3-primary torsion. The genuine classes $d,dt$ are independent of the corresponding torsion images. They are odd and hence independent of the new nonzero additive readings on $E(T)$ and $F_T$. If $s\ne0$, its independence from the additive $\theta$ supplies two readings on $E(T/D)$ beyond torsion as well. For any of these factors the free $\mathbf Z_3[\zeta]$ rank of its completed points over $L$ is its ordinary rank over $k$, since $\lambda$ exchanges the two rational signs isomorphically up to isogeny. The dimensions modulo $\lambda$ beyond torsion give precisely the stated lower bounds.

Thus in this family a successful realization on the same scalar would have to exploit further genuine points. Neither the elementary pair of readings nor the three guaranteed ranks in the tangent construction can account for the mark.


## The negative reference and the generic parameter curve

The following consequence was obtained independently with C09. It uses the necessity and $s\ne0$ conclusions, which did not need independence of $D,T$. That independence is required only for the rank statements.

**Corollary.** For every $a$ in the non-elementary valuation-two range the line mark is not genuine on the scalar $T=D^2$ over any number field of degree prime to three. Moreover, over the function field of the degree-seven parameter curve for this fixed $a$, even after any finite extension of degree prime to three, the actual line mark is not genuine. Thus the exclusion of generic prime-to-three multisections on this particular curve extends to the actual marking problem.

**Proof.** A mark over a prime-to-three extension at the rational scalar would descend by corestriction, so work over $k=\mathbf Q$, $L=\mathbf Q(\zeta)$. Use the good specialization $v=0,\ x=-3/a$, whose scalar in the rational frame $M=1$ is $D^2$. The auxiliary divisor on the surface extends to twice the branch point at zero before the usual translation and choice of base, and all finite divisions extend over this parameter place. The comparison and C09 wild obstruction hold there. There is just one wild place over $L$, of ramification index two, so the previous proof forces $s\ne0$, with zero wild restriction.

At a tame place where $3\mid v(D)$, every first reading on $E(T)$ has valuation divisible by three by comparing the two factors in the elliptic equation. At any tame place where $3\nmid v(D)$, the two roots $r_1,r_2$ after a simultaneous cube scaling are units, and their difference has valuation $v(D)$ modulo three. Indeed at odd primes with $a$ integral the only possible vanishing of one root is $a\equiv\pm3$, where $D$ is a unit. With negative valuation of $a$ divide both roots by $(a/3)^3$. At two an odd unit $a$ gives $v_2(D)=3$, and otherwise the same two unit arguments apply.

Every second raw surface reading at such a place is unramified. To see this over the residue field of any closed point, write $u_i=v(Z-r_i)$ in integral local valuations. If the valuations differ then $Z$ is a unit,
$$
       \min(u_1,u_2)=v(r_1-r_2)\equiv v(D),\qquad
       u_1+u_2\equiv v(T)=2v(D)\pmod3 .
$$
Thus $3\mid u_1-u_2$ also in this case. Move divisors away from the exceptional points and take norms. This proves the assertion for all surface classes, with no restriction on their first coordinate. Hence in particular $s$ is unramified at these places too, by its occurrence as the second coordinate of a surface class. Over $L$ the first module is constant and $\mu_3$ is present, so unramifiedness away from three is equivalent to vanishing of the valuation modulo three.

The character $s$ would now be everywhere unramified over $L$, impossible since $\mathbf Q(\zeta)$ has class number one. Equivalently the additive character is unramified over $\mathbf Q$ because the quadratic extension cannot kill any nonzero cubic inertia character.

For the generic assertion first descend a putative mark through the finite prime-to-three extension by corestriction on its image in $H^1(J)[3]$. At the smooth rational point $v=0,\ x=-3/a$ the scalar has a unit representative and the family has good reduction in the parameter direction. A genuine point extends by properness, and its finite division torsor specializes since the isogeny is étale in residue characteristic zero. The line cocycle specializes as well, so equality of Kummer classes over the function field gives equality at this place. More explicitly one may work over the henselian local ring, where finite étale torsors and their isomorphisms are determined by their unramified generic fibers. This contradicts the first assertion.

The proof also gives an arithmetic restriction for more general specializations. Over $L=k(\zeta)$, if every ramification index above three is prime to three, then a successful $s$ is zero at three and may ramify away from three only at places with $3\nmid v(T)$. If in addition all these places satisfy the two-unit-root hypothesis and $v(TD)\equiv0\bmod3$, the same computation forces $s$ unramified everywhere. Thus in that case a necessary condition is a nonzero unramified cubic character of $L$ trivial over three. This does not rule out successful isolated specializations on other scalar classes.
