# Ramification and the three torsion classes of a norm-three section

Continue fano-hecke-three §§3–4 with $F=F_j$ smooth and $\pi:F\to C=C_j$. Write $H$ for the plane class on $C$ and $R$ for the sum of the nine fixed points on $F$, each with coefficient one.

## 1. The third root is forced

We have the line-bundle identities
\[
 \omega_F=\mathscr O_F(2R)
        =\pi^*\mathscr O_C(H)\otimes\mathscr O_F(R).
\]
Indeed the first is Riemann–Hurwitz, and for the second $F$ is a fibre with trivial normal bundle on $S$. Its dualizing sheaf is the restriction of $K_S$, the Plücker bundle; intersection with the branch hyperplane is the linear subsystem whose simple base points on $F$ are the nine points of $R$. Consequently
\[
                         \mathscr O_F(R)=\pi^*\mathscr O_C(H).
\]
The line bundle $\mathscr L$ on $C$ specifying the cyclic cover, written with uniform inertia generator, satisfies $\pi^*\mathscr L=\mathscr O_F(R)$ and $\mathscr L^3=\mathscr O_C(\pi_*R)$. Pullback on Picard groups is injective since the cover is ramified of prime degree. Indeed any nontrivial kernel element would have order three by the norm, and the corresponding connected degree-three étale cover would split over $F$, impossible. We deduce
\[
                                  \mathscr L=\mathscr O_C(H).
\]
Thus over the geometric closure $F$ is a complete intersection of two cubics in $\mathbf P^3$, given by the plane cubic $C(x)=0$ and $w^3=U_1(x)U_2(x)U_3(x)$ where $U_i$ cut the tritangent planes from the three divisors $\Delta_i$. One can equivalently use the other three tritangent planes in the grid. Indeed both triples cut out the same branch divisor, and their products are therefore proportional on $C$.

## 2. The three classes are collinear

Use $\gamma:C\to E/\mu_3$ from fano-hecke-three §4. The elliptic covering $E\to E/\mu_3$ is specified by $\mathcal O_{\mathbf P^1}(1)$ with three simple branch points $e_i$. Equivariance and nonzero degree identify $F$ with the normalization of its base change to $C$: the orbit over a general point maps bijectively onto the corresponding orbit of size three. In particular
\[
       \mathscr L=\gamma^*\mathcal O_{\mathbf P^1}(1)
                          \otimes\mathscr O_C(-D_1-D_2-D_3).
\]
This follows also by normalizing a local cubic-root equation at each multiplicity divisible by three. Since $\Delta_i\sim H$, comparison with $\gamma^*(e_i)=\Delta_i+3D_i$ now gives
\[
                  2D_1-D_2-D_3\sim0 .
\]
Thus the three divisor classes form an affine line or are equal. The rotation subgroup permutes them cyclically, so in the first case the difference $\tau=[D_2-D_1]$ is a rational point of order three. The curve $C$ represents the image of the cubic line character $v_1-v_2$ (up to sign) along this rational cyclic subgroup of its Jacobian, by the degree-one correction in fano-hecke-three §4.

## 3. The tangent direction is a nowhere-zero section

The inclusion of $C$ into $Q$ gives a line subbundle $\mathscr P$ of $T_X|_C$, namely the selected asymptotic tangent direction. The value of the cubic on the corresponding line, translated to its contact point, is a section of $\mathscr O_C(3H)\otimes\mathscr P^{-3}$. It vanishes simply at the nine marked points and defines the covering by taking its cube root, as is seen in the coordinates $tw^3=c$ of mastergeo.tex. Hence $\mathscr L=\mathcal O_C(H)\otimes\mathscr P^{-1}$, which proves $\mathscr P\simeq\mathscr O_C$. Equivalently the tautological plane defining each of the tangent lines has determinant $\mathcal O_C(-2H)\otimes\mathscr P$, so its dual determinant pulls back to $\omega_F=\pi^*\mathcal O_C(2H)$ and one uses injectivity directly.


## 4. The tangent field is projectively linear

Take a nowhere vanishing generator $v$ of $\mathscr P$. Its normal part $s\in H^0(C,\mathscr O_C(H))$ is nonzero. Otherwise $C$ would be everywhere inflectionary, because its tangent inside $X$ is asymptotic. The zeros of $s$ are three simple inflection points of $C$. Indeed the second fundamental form of $X$ on the tangent of this plane section is the usual inflection section. This has nine simple zeros on a smooth plane cubic in characteristic zero (its Hessian cuts the nine distinct flexes). At each zero of $s$ the two directions agree to at least the order of vanishing of $s$, forcing that order to be one.

Over the algebraic closure put the plane at $w=0$ and set $s=z$. After coordinates the equation is
\[
 F=C+3wQ+3w^2L+mw^3,\qquad
 C=x^3+y^3+d z^3-3a xyz,\qquad d(a^3-d)\ne0 .
\]
Indeed normalize the three distinct points at $z=0$ and translate $x,y$ by multiples of $z$ to remove $x^2z,y^2z$. Writing the remaining extra terms as $3z^2(bx+cy)$, the flex condition at all three points kills $b,c$ by the Hessian determinant (its value there is proportional to $xy(bx+cy)$). In these coordinates $d=0$ would make $(0,0,1)$ singular.

A global vector field along $C$ in ambient projective space is represented by a vector of linear forms plus a constant multiple of the translation field
\[
                T=(y^2-axz,-x^2+ayz,0,0)/z.
\]
The projectivization of $T$ is regular since the numerator at each of the three zeros of $z$ is radial, and it is a nonzero tangent field. The Euler sequence restricted to $C$ has cokernel of dimension one on global sections after the linear-form map. The translation field is not projectively linear because the automorphism group of a polarized elliptic curve is finite.

Translate $x,y,z$ by multiples of $w$ to kill their linear field coefficients of $z$, after subtracting a multiple of the Euler vector so that the $x^3,y^3$ terms of $dF(v)$ vanish (their coefficients initially agree). Comparing the $x^2y,xy^2$ terms and then dividing by $z$ gives
\[
     v=V+cT,\quad V=(af y,ag x,fx+gy,z),\qquad
     Q=a^2(fy^2+gx^2)-dz(fx+gy).
\]
On $z=1$ the coefficient of $3t^2$ in $F(P+t v(P))$ after substituting $x^3+y^3=3axy-d$ becomes
\[
  L(x,y,1)-ad(f^2y+g^2x)+a^2dfg+
                   (a^3-d)\{cfy^2-cgx^2+c^2xy\}.
\]
This can also be checked by adding
$xv_x^2+yv_y^2+dv_z^2-a(xv_yv_z+yv_xv_z+v_xv_y)$,
$dQ(v_x,v_y,v_z)$ and $L$. The expression vanishes on $C$ and has degree at most two, hence $c=0$ and $L=ad(f^2y+g^2x)-a^2dfgz$. In particular the original $v$ is induced by a linear map $V$ from the plane vector space $W$ to the ambient vector space, unique up to a scalar multiple of the inclusion. The vanishing of the obstruction to choosing this map descends because the linear-form map is defined over the field of the section. The line bundle $\mathscr P$ and its generator can likewise be taken there since its space of global sections has dimension one.

## 5. The six parameters

Write the three row and three column tritangent planes of the marked grid as $U_i,V_j$ (plane forms; $V$ without a subscript still denotes the linear map). Then
\[
          F=\alpha\prod_i U_i-\beta\prod_j V_j,\quad\alpha\beta\ne0.
\]
Indeed the two products have the same Cartier divisor on $X$, and the difference after scaling vanishes there. Each row and column meets the chosen plane in a line through three distinct marked points $P$. For each such point $\langle P,VP\rangle$ is the branch line itself. It follows that
\[
                 A V=\lambda_A\, A|_W
\]
for each of the six plane forms $A$. None vanishes identically on $W$ by irreducibility of $C$. The products of the restricted triples are independent for the same reason. Evaluating $F(P+t VP)$ for $P\in W$, the coefficients of $t,t^2$ are multiples of $F|_W$, by asymptotic contact on the irreducible cubic. Hence the two monic cubics in the three $\lambda$s on each side have the same quadratic and linear coefficients. Their constants differ since otherwise the entire line $\langle P,VP\rangle$ would lie in $X$ for every $P\in C$. The two triples are thus disjoint.

Each triple is transitive under $A$ (the rotation subgroup), by the two tritangent systems of the grid. We show neither can have all three parameters equal to some $\lambda$. In that case $V-\lambda I$ has rank at most two, since the image is annihilated by three distinct plane forms. In the coordinates of §4 this forces rank at most one for
\[
                  \begin{pmatrix}-\lambda&af\\ag&-\lambda\\ f&g\end{pmatrix}
\]
since the last coordinate of $V$ is $z$. If $f=g=0$, necessarily $\lambda=0$, and $v$ vanishes along each flex at infinity. If $a\ne0$ the minors force $fg\ne0$ and $f^3=g^3$. The kernel then lies on $C$ at $z=0$, again impossible.

Finally $a=0$ gives
\[
              F=x^3+y^3+dz^3-3d(fx+gy)zw+mw^3.
\]
Here $m\ne0$ by smoothness at the $w$-axis. Interchange $z,w$ as $(z,w)\mapsto(cw,c^{-1}z)$, where $c^3=m/d$. This fixes $F$ and is a projective reflection, so its isolated fixed point is an Eckardt point. Indeed the equation in eigenspace coordinates has the form $F_3(X)+t^2 F_1(X)$, and the tangent section there is the cone $F_3=F_1=0$, three distinct generators by smoothness. This excludes the last case.

Consequently all six $\lambda_A$ are distinct. Write $V=(B,s)$ in coordinates adapted to $W$. No eigenvector $x$ of $B$ lies in $\ker s$. Otherwise at least five of the six plane forms vanish at $x$, making $X$ singular by the displayed product equation. Thus $s,sB,sB^2$ are independent, since any common annihilator would be a nonzero invariant subspace by Cayley–Hamilton. For each $\lambda$ the one-dimensional solution of $AV=\lambda A|_W$ is spanned by
\[
             (s\,\operatorname{adj}(\lambda I-B),\det(\lambda I-B)).
\]
The four entries form a basis of the polynomials of degree at most three, by the independence just established. Thus identify an ambient point with a polynomial $P(T)$ of degree at most three and the six plane forms with evaluations. This identification is over the field of the grid and of the two ordered plane triples as sets. Denote the corresponding monic cubics, after a common translation, by
\[
        U(T)=T^3-3bT-c_1,\qquad V_0(T)=T^3-3bT-c_2.
\]
Our equation has become
\[
        \prod_i P(u_i)=t\prod_j P(v_j)
\]
where $u_i,v_j$ are the roots and $t$ is nonzero and rational over that field.

## 6. The auxiliary cyclic field

This also gives a restriction using the three other line parameters. For short write $V$ for $V_0$ and $\Delta_U,\Delta_V$ for the two polynomial discriminants, both nonzero. We regard the following linear combination as a homogeneous binary cubic:
\[
                    D(T)=\Delta_U V(T)-t\,\Delta_V U(T).
\]
The three roots of $D$ parameterize the three outside lines for each matching of the rows to columns. To see this, each outside line meets three lines of the grid, one for each row and column, giving a matching $\rho$. This is also immediate from the labels of definitepair:model. Thus along the outside line the restrictions of $P(u_i),P(v_{\rho(i)})$ are proportional with nonzero constant $e_i$, and $\prod e_i=t$. Neither is identically zero since the tritangent planes contain only grid lines. The three equations
\[
                   P(u_i)=e_i P(v_{\rho(i)})
\]
are dependent. Every two are independent because evaluation at four distinct points on cubics is independent. All relations on six evaluations are parameterized by $r\in\mathbf P^1$, with coefficients $(r-x)/(UV)'(x)$ at a root $x$ of $UV$, interpreting the numerator as 1 for $r=\infty$. This follows by Lagrange interpolation, or by taking the coefficient of $T^5$ for $(r-T)P(T)$. None of the six coefficients vanishes here. Since $V(u_i)=-U(v_j)$ is constant,
\[
                   e_i=\frac{(r-v_{\rho(i)})U'(u_i)}
                                  {(r-u_i)V'(v_{\rho(i)})}.
\]
Taking the product yields $D(r)=0$. Each matching has exactly three outside lines by the labels. They give three distinct roots of $D$ as otherwise they have the same linear equations. In particular $D$ is separable.

Two matchings differing by a transposition share exactly one matched pair. Their lines for a common $r$ intersect, being distinct lines in the same plane given by the corresponding equation. The lines for different parameters cannot intersect, since the coefficients for that matched pair are different, forcing an intersection on a grid line and hence an Eckardt point.

Take the grid $(12)$ in definitepair:model. Its row and column triples have indices $a-b,a+b$ on $\ell_{12}(a,b)$, in either order. The outside lines $\ell_{23}(d,s)$ and $\ell_{31}(s',e)$ meet respectively the grid lines with $b=d$ and $a=e$. The corresponding matchings share one matched pair. These outside lines meet if and only if $s=s'$ by the intersection pairing. It follows that the parameter $r$ is, up to a fixed bijection independent of matching, exactly $s$ on both kinds of outside lines. Thus for the group $A$ the character on the three roots of $D$ is $v_3$, whereas the two characters on the roots of $U,V$ are $v_1-v_2,v_1+v_2$. Since $v_3=-(v_1+v_2)$, the auxiliary cubic has **the same cyclic field as one of the two plane triples**. The other field is independent. This also shows that $D$ has no rational root at infinity. Exchanging the two triples if needed, its monic normalization has the shape $T^3-3bT-c_3$, with
\[
                     t=\frac{\Delta_U}{\Delta_V}
                         \frac{c_3-c_2}{c_3-c_1},
                   \qquad L_{c_3}=L_{c_2}.
\]

For $A$ all the preceding equations are over the ground field. For $H_3$ they are over the field of the chosen plane section, a cyclic cubic over the ground field. The restrictions alone do not prove a rational point in either case.
