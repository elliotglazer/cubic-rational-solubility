# A second marked tritangent grid and its three equations

Calculation, 22 December 2026. This is a necessary arithmetic condition in the two norm-three axis case. It is independent of the Picard first-digit calculation. It does not prove that every point on the resulting parameter spaces has two such axes.

## 1. Scope

Use the rotation model of paper/definitepair.tex and the contact-section argument of notes/fano-hecke-three.md and notes/fano-hecke-ramification.md. In addition to the hypotheses there, suppose the homogeneous plane has a primitive orthogonal basis of norm three (polarization $3I$), with a scalar action over the positive Sylow field. Assume the individual axes are represented by these two maps over that field. Use the rotation group $A$ after adjoining the cubic field of grids, if necessary. The chosen norm-three images in $M$ are two different directions of $D=\langle z,u_{\rm mid}\rangle$. We can choose coordinates so that those directions are $z$ and $u_{\rm mid}$ when the first is the movement direction $z$ for $A$. In fact the second direction $u_{\rm mid}+s z$ is changed to $u_{\rm mid}$ by a rotation with arbitrary sum (which normalizes $A$). The two grids then considered are all the labels $\ell_{12}(a,b)$, and the nine labels $\ell_{ij}(a,a)$, respectively. They meet in three lines.

The calculation only needs the necessary condition of §5 of the ramification note on each of these two grids. For clarity, the geometric part there applies to either direction provided the three fibres of the respective axis are geometrically integral plane sections as described there. For the second direction the restriction to a stabilizer of a fibre is now a different subgroup, so integrality must be checked. If a descended cycle of degree three is not integral, it contains a line. The degree-three cycle has class $-K_X$ if the norm-three fibration yields that class. One cannot assume a single fibre invariant under all of $A$ for the second direction. Section 5 below addresses the precise issue needed to use the calculation.

## 2. Forms and coordinates

Assume for now the double grid condition just described. Use notation of fano-hecke-ramification §§5–6 and suppose $b\ne 0$. We can adjoin a square root of $b$ and rescale to make $b=1$, without changing a positive three-Sylow image. Include $\zeta=\zeta_3$. Label rows and columns of the first grid by $i=a-b$ and $j=a+b$, now writing $a,b\in\mathbf F_3$ for indices only. In §6 the parameters are
\[
 u_i=U\zeta^i+(U\zeta^i)^{-1},\quad
 v_j=C\zeta^j+(C\zeta^j)^{-1},\quad
 r_s=R\zeta^s+(R\zeta^s)^{-1}.
\]
Here we use $r_s$ on both $\ell_{23}(d,s)$ and $\ell_{31}(s,e)$. Fourier inversion supplies $U,C,R$ with exactly these orientations because the triples have sum zero and common linear coefficient $-3$. Put
\[
 u=U^3,\quad c=C^3,\quad r=R^3,\quad x=C/R^2,\quad h=rx=CR,
 \qquad a=u+u^{-1},\quad b_0=c+c^{-1},\quad d=r+r^{-1}.
\]
The letters $u,c,r,x,h,a,b_0,d$ are in the grid field. Indeed for $g\in A$ the characters of $C,R$ are $v_1+v_2,v_3=-(v_1+v_2)$. Those of $U,R$ are independent. Thus $c=r^2 x^3$ and $[u],[r]$ are independent Kummer classes. The three numbers $a,b_0,d$ are distinct and different from $\pm2$.

Set $Z_i=P(u_i)/U_0'(u_i)$, $W_j=P(v_j)/V_0'(v_j)$ with $U_0(T)=T^3-3T-a$ and $V_0(T)=T^3-3T-b_0$. These are six linear forms on a four-dimensional vector space. The two relations and the cubic are
\[
 \sum Z_i=\sum W_j,\quad \sum u_i Z_i=\sum v_j W_j,\qquad
 \prod Z_i=\theta\prod W_j,\qquad
 \theta=(d-b_0)/(d-a).
\]
The relations follow by reading the first two coefficients of the remainder of $P$ modulo each cubic. Use $v'_j=v_{-j}$. For each $s$ the two outside lines in the second grid are
\[
 (r_s-u_i)Z_i=(r_s-v'_{s-i})W_{i-s},\qquad
 (r_s-u_i)Z_i=(r_s-v'_{s+i})W_{-i-s}                  \tag{1}
\]
respectively, for $i\in\mathbf F_3$. This follows by substituting the matched pairs in the ramification note. The two triples of plane forms of the second grid consist of $Z_0,N_+,N_-$ and
\[
 M_j=(r_j-u_0)Z_0-(r_j-v'_j)W_{-j}.
\]
Here $N_\pm$ denote planes containing respectively the first and second lines of (1) for all $s$.

## 3. The two relations on the new plane forms

Write $z_j=\zeta^j$, and set
\[
 P_j=\frac{U-(Rz_j)^{-1}}{(U-z_j/C)(U-Rz_j)},\qquad
 Q_j=\frac{U-Rz_j}{(U-C/z_j)(U-(Rz_j)^{-1})}.
\]
One may take
\[
 N_+=\alpha_+ Z_0-\sum_j\frac{P_j}{r_j-v'_j}M_j,
 \qquad
 N_-=\alpha_- Z_0-\sum_j\frac{Q_j}{r_j-v'_j}M_j,                     \tag{2}
\]
where
\[
 \alpha_+=\frac{-3C^2(C-R^2U)}{U(CR-1)(C^3-R^3)},\qquad
 \alpha_-=\frac{3CR^2(CU-R^2)}{U(CR-1)(C^3-R^3)} .
\]
Here are algebraic checks. Write $A_s=(r_s-u_0)/(r_s-v'_s)$, $B_s=1-A_s$. To vanish on the first line at $s$, it suffices to test at the two points where $W_{2-s}$ or $W_{1-s}$ vanishes. For example, at the first point $W_{-s}=A_s Z_0$ and
\[
 W_{1-s}=-B_s\frac{r_s-u_1}{u_1-v'_{s-1}}Z_0
\]
by the sum relation. Thus the formula for $\alpha_+$ is equivalent to the two identities
\[
 \alpha_+= A_{s-1}P_{s-1}+A_{s+1}P_{s+1}
     + B_s\frac{r_s-u_i}{u_i-v'_{s-i}}P_{s-i}
     \qquad(i=1,2).
\]
These follow by direct substitution and $\zeta^2+\zeta+1=0$. One short way to check the simplification is that the last summand minus $A_sP_s$ equals
$3 U C^{-1}(RU-(CU)^{-1})/[R(R-C^{-1})(U^3-C^{-3})]$,
independent of $s,i$. Now sum
\[
 A_jP_j=-\frac{U(Rz_j-U^{-1})^2}{R(R-C^{-1})z_j(Rz_j^2-C)(U-z_j/C)}
\]
over the three $j$. Reversing the indices $s,j$ and inverting $R,C$ gives the second identity in (2).

Regard (2) as two independent linear relations. The projective ratios of their six coefficient pairs, up to a simultaneous fractional linear transformation, are the parameters on the rational normal cubic of the new grid. Indeed for six distinct evaluations on cubics, the two relations are evaluation weights times $1,T$ by Lagrange interpolation. Conversely the new contact condition supplies such evaluations with distinct parameters. Applying a common scale to the ratios, they are
\[
 0,\infty,1,\qquad s_j=(Q_j/P_j)(\alpha_+/\alpha_-).
\]
None of the denominators used here vanish under the hypotheses. In particular the parameters of the six evaluations are pairwise distinct, so $\alpha_\pm$ are nonzero.

## 4. Necessary equations

The new triples admit parameters with matching sums and pairwise sums. Equivalently the pencil of the two binary cubic forms has a cube, because the difference of the two normalized monic cubics is a nonzero constant in such a coordinate. In the displayed coordinates the forms are $T(T-1)$ (including the point at infinity) and $\prod(T-s_j)$. Evaluating at zero and one shows that with
\[
 X=\prod s_j,\qquad Y=\prod(1-s_j)
\]
one must have $X=e^3,Y=(1-e)^3$ for some $e$, and therefore
\[
                     (1-X-Y)^3=27XY .                            \tag{3}
\]
Conversely these two evaluations suffice for the pencil to contain $(T-e)^3$.

Here is the factorization, which gives a small rational-function restriction even though the six forms in the second grid need not themselves be rational. Put
\[
 D=(c-u)(CU-R^2)^3(ru-1)^2.
\]
Multiplying the three conjugate fractions in (2) gives
\[
 DX=(C-R^2U)^3(r-u)^2(cu-1),\qquad
 DY=u(U^2-1)^3(c-r)^2(r^2-1).
\]
For example the numerator for the $Y$ multiplication is a constant times
$(C^2-R^4)+R^2(2CR+1)z_j-CR(CR+2)z_j^2$, so one may use
$\prod_j(A+Bz_j+Lz_j^2)=A^3+B^3+L^3-3ABL$.
Also
\[
 D(1-X-Y)=3U(C-R^2U)(U^2-1)R^2(CU-R^2)\,T_0
\]
with
\[
 T_0=r^4ux^4-2r^3ux^3+r^2(u^2+1)(x^3-x)-r^2ux^4+r^2u+2rux-u.
\]
After cancellation (3) becomes
\[
 T_0^3-(r^2-1)(r-u)^2(ru-1)^2(rx^3-1)^2(r^2x^3-u)(r^2ux^3-1)=0.
\]
The left side expands to
\[
\begin{split}
&r(rx-1)^2
(r^3ux^3-ru^2-rux^3-r+2u)\\
&\quad {}\cdot(2r^3ux^3-r^2u^2x^3-r^2u-r^2x^3+u)\\
&\quad {}\cdot\big((u^2+1)(r^2x^4+2rx^3-2rx-1)
     +u(r^2x-3r^2x^3+2r-2rx^4+3x-x^3)\big).
\end{split}
\]
Since $rx=CR\ne1$, this gives three alternatives
\[
 \begin{array}{ll}
 (I)& a=c+2/r-c/r^2,\\[2pt]
 (II)&a=2r+(1-r^2)/c,\\[2pt]
 (III)&a=-\dfrac{r^2x-3r^2x^3+2r-2rx^4+3x-x^3}
                   {r^2x^4+2rx^3-2rx-1}.
 \end{array}                                                     \tag{4}
\]
In the third expression the denominator cannot vanish together with the numerator. In terms of $h=rx$, simultaneous vanishing would give $x^2=(2h+1)/(h(h+2))$ and then $(h^2-1)^3=0$ by substitution. This would force $r^2=1$.

Thus a concrete arithmetic test, using the independent cubic characters $[u],[r]$, is $a^2-4$ square with
\[
\begin{array}{ll}
(I)&(r^2-1)(r^2x^3-rx^3+2)(r^2x^3+rx^3-2)/r^2,\\
(II)&(r^2-1)(2r^2x^3-r-1)(2r^2x^3-r+1)/(r^4x^6),\\
(III)&-(r^2-1)(x^2-1)^2(2rx^2-rx+x-2)(2rx^2+rx+x+2)/
             (r^2x^4+2rx^3-2rx-1)^2.
\end{array}
\]
These displayed square conditions by themselves are far too weak for finiteness. For instance (III), after extraction of the indicated square, has a double-cover equation of bidegree $(4,4)$. A scalar equality of the two elliptic *characters* is stronger than having fixed residual directions. It has not been used in (4).

## 5. Why the second grid gives plane forms too

Here are the details for an individual primitive norm-three axis over the field of the positive three-Sylow, assuming the entire homogeneous part has totally isotropic reduction and the positive image contains $A$. We apply the argument of fano-hecke-three §3 to a fibre $F$ of $f$ over a deck-fixed value. Its fixed lines are the nine labelled by that grid. The differential hyperplane of $f$ is defined over the positive field even if the value defining $F$ is not. Thus the orbit of a fixed line in that hyperplane would contain at least nine lines, and smoothness at the fixed lines follows as there. The descended cycle $D$ on $Q$ has $q_*D$ of degree three. The central rotation $I$ fixes the fibre for both directions, and has only the hyperplane class in invariant Picard group. Hence $q_*D$ is a plane section.

**No line component.** Denote the exceptional curves on $Q$ by $E_L$ for the branch lines $L$. They are disjoint, $E_L^2=-3$, and $q:E_L\to L$ is an isomorphism (the local binary-direction model in mastergeo.tex). Each is a component of $q^*L$. If $L$ belongs to $q_*D$, its lift in $D$ cannot be $E_L$, by construction using strict transforms. The double cover thus gives $q^*L=E_L+D_L$ with $D_L$ an integral component of $D$. But $D_L\cdot E_L=(-1)-(-3)=2$, while $D\cdot E_L$ is zero or one by transversality over the exceptional curves. The latter formula follows also by projection from $p^*D$ and $p^*E_L$ on the blowup. This contradiction rules out any line. In particular $q_*D=C$ is integral and $D$ maps finitely and birationally to it, using absence of Eckardts as in the previous note.

**The plane section, including singularities.** With $p$ the degree-three quotient on the blowup, $p^*D=\widehat F$ and
\[
                   D^2=-9/3=-3,\qquad K_QD=(18+9-18)/3=3
\]
by the canonical formula and the nine fixed points. Hence $D$ has arithmetic genus one, the same as $C$. The cokernel of $\mathcal O_C\to q_*\mathcal O_D$ has length zero and $D\simeq C$. The cyclic cover $F\to C$ is étale except at the nine fixed points, where $C$ is smooth since the action on the smooth fibre is by a primitive cube root. In particular its building line bundle $\mathscr L$ with those simple branch points is still $\mathcal O_C(H)$. Indeed the dualizing-sheaf calculation of fano-hecke-ramification §1 applies to these Cartier curves with $\omega_C$ trivial. Pullback on $\operatorname{Pic}^0$ remains injective without a smoothness assumption: the cyclic algebra is $\mathcal O_C\oplus\mathscr L^{-1}\oplus\mathscr L^{-2}$ with $\deg\mathscr L=3$, so a degree-zero line bundle whose pullback has a section must itself have a section, hence be trivial.

Consequently the chosen asymptotic direction on $C$ is a nowhere-zero section $v$ of $T_X|_C$ as in §3 of the ramification note. For a smooth $C$ its projective linearity was proved there. For a cuspidal cubic take affine coordinates with cusp $y^2=x^3$ at zero and view $X$ formally as a graph $w=G(x,y)$ with $G$ a unit times $y^2-x^3$. The selected direction at zero is horizontal. Write the slope as $p\in(x,y)$ on $C$. The asymptotic condition for the graph is $G_{xx}+2pG_{xy}+p^2G_{yy}=0$. The first term has a nonzero linear $x$ coefficient mod $(x,y)^2$ and the last two terms lie in that square. This is impossible.

In the nodal case use
$C=x^3+y^3+3xyz$ in the plane $w=0$, with the node at $[0:0:1]$. One obtains this form by fixing the two node tangents, changing $z$ by a linear form and rescaling. Choose the branch tangent $y=0$ as the direction of the section there. Its normal component $s\in H^0(C,\mathcal O_C(1))$ is nonzero, since an everywhere tangent asymptotic field would make every smooth point a flex. It is a multiple of $y$. Indeed in the graph of $X$ at the node the quadratic part of $G$ is a nonzero multiple of $xy$. Thus $G_xv_x+G_yv_y$ is a nonzero multiple of $y$ modulo the square of the nodal maximal ideal. Choose $s=y$ by scaling. The Euler sequence on $C$ now represents the field by linear forms plus a multiple of
\[
               T=((y^2+xz)/z,-(x^2+yz)/z,0,0).
\]
Here $T$ is regular and tangent, since along $z=0$ its numerator is radial at three simple zeros of $z$. Its nonzero projective tangent field cannot be linear since the projective stabilizer of the nodal cubic is finite. Indeed on the normalization, an automorphism fixing the two points over the node multiplies the ratio of the two coordinates by a scalar. The cubic linear system identifying the two points is preserved only for cube-root scalars. The cokernel of the linear-form map has dimension one by $h^1(\mathcal O_C)=1$, $h^1(\mathcal O_C(1))=0$.

Write $F_X=C+3wQ+3w^2L+mw^3$. Translate $x,y,z$ by multiples of $w$ to remove the linear field's coefficients of $y$, after subtracting an Euler multiple to make the first variation identically zero in the plane. The linear part is now $(Ax+Bz,C'x+D'z,ex+fz,y)$. The first variation at $y=0$ forces $A=D'=0$ and $C'=-B$. Since the field is nonzero at the node, $B\ne0$. Rescale the field and $w$ so that $B=1$ and $s=y$ still. Then
\[
         v=(z,-x,ex+fz,y)+cT,\qquad Q=-z^2+xy-ex^2-fxz.
\]
Write $L=l x+m' y+n z$. At $z=1$, the second-order coefficient divided by three is
\[
 x v_x^2+yv_y^2+v_xv_y+yv_xv_z+xv_yv_z
             +y\,dQ(v_x,v_y,v_z)+y^2 L .
\]
Its remainder modulo $x^3+y^3+3xy$ as polynomial in $x$ equals
\[
 e(c-f)x^2y-fx^2+lxy^2-(c-f)^2xy+(cf+e+m')y^3+(n+1)y^2-(c+2f)y .
\]
It vanishes, forcing $c=f=0$. Thus the field is projectively linear. The map $V-\lambda I$ from the plane space to the ambient space has rank three for every $\lambda$: a kernel vector must have successively $y=x=z=0$.

Finally, in either smooth or nodal case, the six evaluations are distinct even if the stabilizer of the plane section does not act transitively on each triple. Indeed any two distinct plane forms with the same eigenvalue would already force rank at most two for $V-\lambda I$. For a nodal section this was just excluded. For a smooth section use the rank calculation of fano-hecke-ramification §5, which excludes that rank independently of any transitivity hypothesis. The remaining observability and evaluation argument there now proves the double grid condition in §1.

This file does not cover the special first-grid parameter $b=0$ or a homogeneous form for which the two norm-three axes are unavailable simultaneously. Nor have (4) alone been shown to imply a point.
