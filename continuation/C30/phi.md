# The quotient isogeny on the two triples of line sections

C30. This gives the orientation and exact torsion translation requested in the matching-sign problem of C21 `primary.md` and `commutator.md`. The proof is an identity on the smooth generic fibre with no height, rank, or arithmetic hypotheses.

Write
$$
 H/p=s^3+As+B,\qquad G/p=s^3+As+C,\qquad
 A=B-C=1/p\ne0,\qquad
 J/p=s^3+As-\frac{4A^3+27BC}{27A}.
$$
Assume the three cubics separable. Their roots are $t_i,r_i,u_i$, respectively, indexed by $\mathbf F_3$, in arbitrary orders. For the reversed pair $1-H,-H$, the third polynomial has roots $-u_i$ in the indicated order. Put $\lambda=\zeta-\zeta^2$, and use
$$
 \Delta(v)=(v_0-v_1)(v_1-v_2)(v_2-v_0),\qquad
 \epsilon=\frac{3\lambda A\,\Delta(u)}{\Delta(t)\Delta(r)}\in\{\pm1\}.
$$
The sign is well-defined since $\Delta(u)^2=-\Delta(t)^2\Delta(r)^2/(27A^2)$, by expanding the three monic discriminants.

For $a=H(s)$ put $E=E_a,\ E'=E_{1-a}$, using the split coordinates $z_0z_1z_2=aT^3,\ \sum z_i=3T$, and likewise with $1-a$ in place of $a$. Both origins are $(0:1:-1)$. Let $Q,Q'$ be the translations shifting the triples to the right by one place. Negation exchanges entries 1 and 2. In Fourier coordinates $z_j=T+\zeta^j x+\zeta^{-j}y$, the normalized quotient is
$$
                        \phi(z)=((1-a)T^3:x^3:y^3).                       \tag{1}
$$
This is the quotient of C21 up to the cyclic reordering which sends the origin to the origin. Indeed the coordinates have sum $3Txy$ and product $(1-a)(Txy)^3$, the map is invariant by translation by $Q$, and the three cubics give a base-point-free degree-three map of the two cubics.

Consider the nongrid sections
$$
 (P_i)_j=\frac{3(u_i-t_j)(s-t_j)}{3t_j^2+A},\qquad
 (P'_i)_j=\frac{3(-u_i-r_j)(s-r_j)}{3r_j^2+A}.
$$
Their sums of coordinates are three, and their products $a,1-a$ respectively by the line identities of C17 §4. Each indexed triple sums to zero in its group law, as the points are collinear by linearity in $u_i$. The chosen origin is a flex. Then
$$
       \boxed{\ \phi P_i=\epsilon(P'_{i+1}-P'_{i-1}),\qquad
              \widehat\phi P'_i=-\epsilon(P_{i+1}-P_{i-1}).\ }           \tag{2}
$$
There is no extra multiple of $Q'$ or $Q$. In the second equation $\widehat\phi$ is the dual isogeny, with $\widehat\phi\phi=[3]$.

### Descent signs

On the split pencil, write the permutations on roots under $\gamma$ as
$$
  \gamma t_i=t_{h_\gamma i+b_\gamma},\qquad
  \gamma r_i=r_{g_\gamma i+d_\gamma},\qquad
  \gamma u_i=u_{j_\gamma i+c_\gamma}.
$$
Then
$$
 \gamma P_i=h_\gamma P_{j_\gamma i+c_\gamma}-h_\gamma b_\gamma Q,
 \qquad
 \gamma P'_i=g_\gamma P'_{j_\gamma i+c_\gamma}-g_\gamma d_\gamma Q'.
$$
Indeed the coordinate tuple of the transformed point is read at $h_\gamma k+b_\gamma$ or $g_\gamma k+d_\gamma$ in slot $k$. In (1), changing $\zeta$ to $\zeta^{-1}$ exchanges the last two entries, so $\gamma\phi=\chi_\gamma\phi$ as a map on the split curves. This agrees with (2) since $j=\chi hg$. On the twists of C21 multiply the displayed Galois actions on points of $E,E'$ by $\delta_\gamma,\chi_\gamma\delta_\gamma$, respectively, using the chosen split identifications. In the residual case $J\simeq H,\ \delta=1,\ g=\chi$, after equal numbering of $J,H$, a generator cycling both triples by $+1$ sends $P_i$ to $P_{i+1}-Q$ in this convention.

### Determinant proof

It suffices to take $\epsilon=1$, reversing the ordering of the other two $u$'s if necessary. Write $u=u_i,\ v=u_{i+1},\ w=u_{i-1},\ q=r_0$, and put
$$
 D=3q^2+A,\quad L=3u^2+A,\quad K_0=(s-q)/D,\quad R=r_1-r_2,\quad V=v-w.
$$
Thus $v+w=-u,\ vw=u^2+A,\ \Delta(r)=-RD,\ \Delta(u)=-VL$.
On $P_i$ use $T=1$ and put $d=x^3-y^3,\ M=3xy,\ P=1-a$.
Let $A_v,B_v$ denote the zeroth coordinate and the difference of coordinates 1 and 2 of $P'_{i+1}$, so
$$
 A_v=-3K_0(v+q),\qquad B_v=3(2v-2s+q-qA_v)/R.
$$
The second equation follows by summing the coordinates weighted by $r_j$, which gives $-3(s-v)$. Use $w$ in place of $v$ for the analogous $P'_{i-1}$. Negation reverses the sign of the coordinate difference.

The first equation of (2) follows if $P'_{i+1},-P'_{i-1},-\phi P_i$ are collinear. Taking sum of coordinates divided by three, zeroth entry, and difference of entries 1 and 2 as projective coordinates, the determinant vanishes exactly when
$$
                (A_v-A_w)d+(B_v+B_w)P-(A_wB_v+A_vB_w)M/3=0.              \tag{3}
$$
The first two points are distinct generically since their zeroth coordinates differ. The third is distinct as well since its zeroth coordinate vanishes at the three G-roots and its coordinate sum $M$ has degree at most two. In detail, equality of the third with one of the first two would require $M$ proportional to $(s-r_1)(s-r_2)$. This would force $xy=0$ at a G-root $s=r_1$; the relation $x^3+y^3=3xy$ there would give $x=y=0$. All three coordinates of $P_i$ would be 1 there, impossible since the equation $3(u-t)(s-t)=3t^2+A$ at three distinct roots would imply $u=-s,\ 3us=A$, contradicting $3s^2+A\ne0$.

Here is a direct polynomial verification of (3). Put $d_t=-4A^3-27B^2,\ d_r=-4A^3-27C^2$, and set
$$
\begin{split}
 c_0&=2A(u+s),\quad c_1=3us-A,\quad c_2=3(u+s),\\
 N&=\prod_{j=0}^2(c_0+c_1t_j+c_2t_j^2),\\
 M_0&=9A^2(u+s)^2-27B(u+s)(3us-A)-3A(3us-A)^2 .
\end{split}
$$
Then
$$
 M=M_0/d_t,\qquad d\Delta(t)/(3\lambda)=N/d_t,\qquad
 RVd=d_rN/(A L D d_t).                                                     \tag{4}
$$
For the first identity interpolate
$(P_i)_j=1+\alpha t_j+\beta(t_j^2+2A/3)$. Weighted sums give
$$
 -2A\alpha-3B\beta=-3(u+s),\qquad
 -3B\alpha+(2A^2/3)\beta=3us-A.
$$
Twice $M$ equals the sum of squares of coordinates minus three, hence is $-3(u+s)\alpha+(3us-A)\beta$, giving the formula. For the second, the Vandermonde of the three coordinates is $-3\lambda d$. Subtracting two coordinate fractions gives $3(t_j-t_k)(c_0+c_1t_l+c_2t_l^2)$ divided by the two denominators for the remaining index $l$. Thus $-3\lambda d=27N/\Delta(t)^3$. For the third, combine the second with $V=\Delta(t)RD/(3\lambda A L)$.

Multiply (3) by $R/3$, divide by $K_0$, and substitute $P=-K_0D(s^2+sq+q^2+A)/A$. With
$$
\begin{split}
 U&=(-2u-4s+2q)D+3q(s-q)(2q-u),\\
 W&=[4(u^2+A)-2qu+(q-2s)(2q-u)]D+6q(s-q)(q^2-qu+u^2+A),
\end{split}
$$
clearing the remaining denominator $ALD d_t$ via (4) gives precisely
$$
               -d_rN-U(s^2+sq+q^2+A)LDd_t+WM_0 A L=0.                     \tag{5}
$$
Expand $N$ as the determinant of multiplication by $c_0+c_1t+c_2t^2$ in the basis $1,t,t^2$ with $t^3=-At-B$. The left side reduces to zero using only $C=B-A,\ q^3=-Aq-C,\ u^3=-Au+4A^2/27+BC/A$. The standalone `phi_identity.py` performs this exact Laurent reduction over $\mathbf Q[A,A^{-1},B,s]$, with 239 monomials before reduction and none after. Reversing the sign in the first term leaves 77 monomials, as a check on the orientation. This proves (3) and the first equality in (2).

For the dual identity interchange $H,G$ with $-G,-H$. The new coefficient is $-A$ in the role of $B-C$, while the linear coefficient of the monic cubics stays $A$. To keep exactly the normalization used above replace the parameter by $-s$, so the new first two monic constants are $-C,-B$, their difference is $A$, the root lists are $-r,-t$, and the third list is $u$. Therefore the first identity just proved gives $\phi'P'_i=\epsilon(P_{i+1}-P_{i-1})$ for the normalized Fourier cubing map backwards. In the local coordinate $T/x$ at the origin, take $x=1,\ y=-1$ at $T=0$. Formula (1) gives $T'=Ty$ and $x'=(\zeta^2-\zeta)/3$ at $T=0$. The derivative in these local coordinates is $3/\lambda=-\lambda$ in either direction, hence the composition has derivative $-3$. In characteristic zero this determines the homomorphism, so $\widehat\phi=-\phi'$. This proves the dual line identity as well.

**Independent test.** `check_phi.py` checks the possible two signs and three torsion shifts by direct collinearity on split finite-field specializations. With $\epsilon=1$ all 228 tested configurations gave the positive sign and zero shift, and with $\epsilon=-1$ all 204 gave the negative sign and zero shift. The polynomial proof above applies without a splitting assumption.
