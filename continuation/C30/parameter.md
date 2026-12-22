# A single rational parameter for the remaining nonradical 6,9 case

Keep the hypotheses of C30 `contact.md` and `nodal.md`. In particular the varying sign is nontrivial over $\mathbf Q(\zeta)$. This calculation uses the four norm-three contact-grid identities of `contact.md`, the three norm-four plane sections of `nodal.md`, and the differential computation of `fano-grid-converse.md` Part 1 at a fixed branch line. It needs only the planarity conclusion of `nodal.md`. The result is a necessary model, not a sufficiency theorem.

**Claim.** With notation below, up to simultaneous inversion of the two Fourier parameters $c,r$, there exists $h\in\mathbf Q^\times,\ H=h^3$ with
$$
 \boxed{\quad r^2=H(9-8H),\qquad c=H/r,\qquad
               a=r(8H-7+1/H),\qquad b=c+1/c .\quad}              \tag{1}
$$
The ratios $[r],[u]$ must still be independent over the 2-power field of the grid, where $u+u^{-1}=a$. In particular $[r]=-[9-8H]$ in additive notation. The quadratic character $\delta$ is given by $(1-8H)(9-8H)$. The parameter reduction is conditional on the stated geometric inputs. No use is made here of elliptic finiteness or a prime-value hypothesis.

## 1. The coordinates and descent

Write the three triples as $u_i=U\zeta^i+(U\zeta^i)^{-1}$, $v_j=V\zeta^j+(V\zeta^j)^{-1}$ and $r_k=R_0\zeta^k+(R_0\zeta^k)^{-1}$, with Fourier cubes $u,c,r$. These triples are the roots of $T^3-3T-a,T^3-3T-b,T^3-3T-d$, respectively, so $d=r+r^{-1}$. The three constants are distinct, none equal to $\pm2$. As in `contact.md`, $rc$ is a cube over the 2-power field K and one of
$$
              \mathrm{I}:\quad a=c+2/r-c/r^2,
         \qquad
              \mathrm{II}:\quad a=2r+(1-r^2)/c                 \tag{2}
$$
holds. These alternatives swap under simultaneous inversion of $r,c$.

Here the product $rc$ is rational. Indeed the row and column triples of the 12-grid are separately preserved over $\mathbf Q$, with index slopes $\chi\delta,\chi$. The Gale pencil has only one cube, since no nonconstant cube of a linear form belongs to the span of $T^3-3T,1$. Consequently its normalized affine parameter is unique up to sign. The outside triple has this same normalization since it is read from the grid relations in `fano-hecke-ramification.md` §6. Its index slope is $\chi$ by the third-coordinate action. Thus the two Fourier cubes $c,r$ transform by a common sign, the sign from the affine parameter, as the actions of the cyclotomic character and the two index slopes cancel. The field K can be taken to be Galois of 2-power degree since the fixed line field of A, $\zeta$ and the square root in this normalization suffice. As $rc\in\mathbf Q^\times$ is a cube in K it is a rational cube.

In polynomial coordinates put
$$
 P=p(T^3-3T)+qT^2+xT+z,\qquad S=z+ap,\quad L=z+bp,
 \qquad \Delta_a=4-a^2,\quad \Delta_b=4-b^2 .
$$
The equation in `fano-hecke-ramification.md` becomes
$$
 \begin{split}
 F&=N_a(q,x,S)-t N_b(q,x,L)=0,\qquad
                 t=\frac{(d-b)\Delta_a}{(d-a)\Delta_b},\\
 N_a&=a^2q^3-3a q^2x-3a qxS+a x^3
                         +9q^2S+6q S^2-3x^2S+S^3 .
 \end{split}                                                     \tag{3}
$$
All these coordinates are projectively defined over K. One can rescale the six evaluations using their Lagrange relations over the line field. Any ambiguity fixing the six projective evaluations individually is scalar, since every four are independent. Hence the projective identification descends to K by equivariance.

## 2. Bilinear tests at the fixed lines

A linear form $\alpha$ on the ambient four-space represents a majority differential on the Fano surface via the normal boundary in `fano-grid-converse.md` Part 1. This is a projective identification over K by the normal sequence. The common scalar ambiguity from choosing a volume form does not affect ratios. Suppose a fibre has this annihilating differential and its descended section is the plane $W=0$. At each fixed branch line of the fibre,
$$
          (\alpha W)|_{\ell}\ \text{belongs to the span of }
                        (\partial_i F)|_\ell .                    \tag{4}
$$
In fact the fibre tangent corresponds to the linear normal variation in the deck direction vanishing at the contact point on $\ell$, hence is proportional to $W|_\ell$. This follows by taking the limit of intersection with the branch hyperplane, since the fibre is smooth at the fixed line. The displayed condition is the twisted normal-sequence boundary pairing of that note. For the distinguished fibre of f the annihilating form is q. This follows also by applying (4) with $W=p$ on all nine lines as below, where the solution space has dimension one.

For the three norm-four maps $y_j$, the forms $\alpha_j$ are of the shape
$$
        \alpha_j=A S+B L+h_j q+e x,\qquad h_j=h_0+\zeta^j s .
$$
Here $A,B,e,h_0$ belong to K, $s^3\in K^\times$ is a noncube, and the index order is immaterial. Indeed the maps are proportional to $f'-\zeta^j f$ up to adjunction. The axis $f'$ defines a projective differential over K, and the coefficient ratio for f and $f'$ is permuted by their character ratio. The three forms are distinct, their field is the column field, and $A,B,e$ are not all zero. The forms $W_j$ of the planes in `nodal.md` satisfy (4) on the nine lines of the 12-grid and on six outside lines at a common value $r_j$. In the calculations below write $\alpha,W,h$ for one of these pairs and its coefficient, with h temporarily distinct from the rational parameter of (1).

On a grid line put $P=(X+YT)(T-u_i)(T-v_j)$. The two normal quadrics are spanned by $X^2-u_iXY+(u_i^2-3)Y^2$ and the analogous expression for $v_j$. For linear forms $\alpha,W$ with coefficients ordered by $T^3,T^2,T,1$ on raw polynomials, put $U=u_i,\ V=v_j$,
$$
             P_0=(0,1,-U-V,UV),\quad P_1=(1,-U-V,UV,0),
                    \quad P_+=P_1+(U+V)P_0 .
$$
Thus (4) says
$$
 \alpha(P_+)W(P_+)-(U^2+UV+V^2-3)\alpha(P_0)W(P_0)=0 .
$$
Reduce by $U^3=3U+a,V^3=3V+b$ and set
$m=A+B,\ D=A-B,\ R=aA+bB,\ E=aA-bB,\ K_1=aA^2-bB^2$.
With $\alpha=(R+3e,h,e,m)$ in raw coordinates the four independent equations are precisely the rows of
$$
 \begin{pmatrix}
 R+3e&3h+(a+b)e&(a+b)h&abm\\
 -e&-h&-R&0\\
 m&2e&2h-3m&R\\
 0&-m&-e&3m-h
 \end{pmatrix} W=0 .                                             \tag{5}
$$
The reduction is equivalent since the three roots of each polynomial are distinct.

For use on the six outside lines, there is a second reading of these four equations. Their six-dimensional solution space on quadrics is spanned by the three partial derivatives each of $N_a,N_b$ (divide the partials by three). Each of these quadrics satisfies the nine grid conditions by the product form, and independence follows by comparing the three terms $S^2,qS,xS$, then $L^2,qL,xL$, using $\Delta_a\Delta_b\ne0$. Write $Q_a,X_a$ for $\Delta_a$ times the coefficients on $N_{a,q}/3,N_{a,x}/3$ in this expansion. If $\alpha W$ has coefficients $I,J,K_2$ on $S^2,qS,xS$, then
$$
                 Q_a=8I+aK_2-2J,\quad X_a=-2K_2-4a I+aJ .
$$
Use $Q_b,X_b$ likewise at L. The outside condition at parameter $\rho$ is
$$
        \rho Q=X,\qquad
        Q=(d-b)Q_a+(d-a)Q_b,\quad X=(d-b)X_a+(d-a)X_b.           \tag{6}
$$
Indeed take $Z_i=P(u_i)/(3u_i^2-3),\ V_j'=P(v_j)/(3v_j^2-3)$. On this outside line $(\rho-u_i)Z_i=(\rho-v_{\pi i})V'_{\pi i}$. The gradient quadrics from the six independent coordinates are proportional to pairwise products of the other two entries in the same triple. The three $Z$-products are independent on the line because their three zeros are distinct by absence of Eckardts. For variations $\dot Z,\dot V'$, their coefficients on the line are proportional to $\dot Z_i-(\rho-v_{\pi i})\dot V'_{\pi i}/(\rho-u_i)$, with the common proportionality from the product identity. The weighted sum with weights $\rho-u_i$ vanishes on ambient variations by the two Lagrange relations
$\sum Z_i=\sum V'_j=q,\ \sum u_i Z_i=\sum v_j V'_j=x$.
This gives the one relation on the normal quadrics, since the gradient span on a smooth line has dimension two. Thus the partials on $N_a$ read as $\rho,-1,0$, and on $N_b$ as the same entries divided by t, since the ambient variations in the second triple enter (3) with multiplier $-t$. This gives (6).

## 3. Solving the bilinear tests

First $D\ne0$. If $D=0$, the determinant in (5) has degree at most two in h, so must vanish identically. Its linear coefficient forces $m^2e=0$. For $m\ne0$ the constant term then forces $a+b=0$, impossible by the independence of $[u],[c]$. For $m=0$ normalize $e=1$. Then (5) gives $W=P(-h)$ up to scalar. But its section is singular only if $h$ is of degree at most one over K or if $3h-h^3\in K$, both impossible. To see this directly, put $P=(T+h)P_2$. The resulting equation on quadratics $P_2$, viewed as unordered pairs of roots, is the fixed product pencil
$$
       \varphi(x_1)\varphi(x_2)=t\frac{b-(3h-h^3)}{a-(3h-h^3)},
                 \qquad \varphi(T)=\frac{T^3-3T-a}{T^3-3T-b}.
$$
If the right side is zero or infinite the conclusion holds. For finite nonzero values the base points are smooth by transversality. Off the diagonal singularity requires two critical points of $\varphi$, among $\pm1,\infty$. On the diagonal it requires at least the vanishing of the first derivative by varying both roots equally. Thus the singular values are in K. The h orbit $h_0+\zeta^j s$ cannot have $3h-h^3$ constant by comparing the linear coefficient of its depressed cubic.

The coefficient of $h^3$ in (5) is $(a-b)D$, that of $h^2$ is $-3m(a-b)D$. Hence $h_0=m$. Vanishing of the linear coefficient in $h-m$ gives
$$
                  eK_1=-D(m^2+e^2).
$$
In particular $e\ne0$, since $e=m=0$ leaves zero constant term. With $s=h-m$ put
$$
       Z=\frac{e s}{m^2-e^2},\qquad v=Z^3
          =\frac{e^2(R+2e)}{m(m^2-e^2)}\quad(m\ne0).                            \tag{7}
$$
Here $m^2-e^2\ne0$ since for $m\ne0$ the constant-term equation before division is
$me s^3=(m^2-e^2)^2(R+2e)$. At $m=0$ use only the definitions $Z=e s/(m^2-e^2), v=Z^3$, and the separate expansion below.
Also $v\ne0$, and $K(Z)$ is the column field.

Suppose first that $AB\ne0,\ m\ne0$, and normalize $m=1$. Write $W=A S-B L+k q+n x$, after scaling. Indeed the coefficient of SL is zero, and if both S and L coefficients vanish then the $q x,x^2$ conditions give $k=n=0$ as $h\notin K$. Comparing the three remaining quadratic coefficients gives
$$
  hn+e k=-K_1,\qquad en=3D-k-Dh,\qquad
                     hk=-(3e+R)n-E e .
$$
Consequently
$$
               n=\frac{D(1+e Z)}{e+Z},\qquad
               k=D\left(1-\frac{(1-e^2) Z^2}{e(e+Z)}\right).
$$
Insert these expressions in (6). Up to one common nonzero scalar the answer is
$$
 \begin{split}
        Q&=Q_0+\tfrac v2 Z-Z^2,\qquad
        X=-\tfrac v2-Q_0 Z+\tfrac d2 Z^2,\\
        Q_0&=\frac{e^2-D^2}{1-D^2}
                          +\frac{v((1+e^2)v-de^2)}{4e(e+v)} .
 \end{split}                                                     \tag{8}
$$
For details use $I=A^2,J=A(k+h),K_2=A(n+e)$, and
$I=-B^2,J=B(k-h),K_2=B(n-e)$ for the second triple. Substitute
$$
           a=\frac{(1-D)R-2D(e+1/e)}{1+D},\quad
           b=\frac{(1+D)R+2D(e+1/e)}{1-D},\quad
           R=(1-e^2)v/e^2-2e.
$$
The coefficient of $Z^2$ in Q after multiplying by $(1+Z/e)$ is $4D(1-e^2)^2(e+v)/e^4$, up to the choice of common sign. All removed factors are nonzero since $a-b=-4D(1-e^2)(e+v)/((1-D^2)e^2)$.

The exceptional cases are as follows.

* If $AB=0$, by exchanging the triples in the algebra of (5)–(6) assume $A=0,B=1$. Then $D=-1,\ b=-e-1/e,\ v=-e$. The displayed solution for n and k still holds, since it was obtained without dividing by $AB$. Directly $Q_a=X_a=0$, and $X_b/Q_b=-Z$, with $Q_b\ne0$. This cannot be an outside root since $-Z$ has a pure cubic minimal polynomial. The equations are symmetric when A and B are exchanged, up to overall scaling of W.
* If $m=0$, take $D=1$. Then $e=(b-a)/4,\ Z=-h/e,\ v=(a+b)/2$. The equations give $W=(S+L)/2+(1+Z^2)q+Zx$. Direct substitution gives the first line of (8) with $Q_0=1-e^2+v(v-d)/4$.

In either case where (8) holds, the corresponding outside root can be written
$\rho=P_0 Z+1/(P_0 Z)$ for some $P_0\in K^\times$, since $Z$ and $R_0$ generate the same cyclic cubic and we can simultaneously invert $r,c$ if their characters are opposite. After this orientation $r=P_0^3v$. Comparing $1,Z,Z^2$ in (6) gives
$$
       2P_0^2-P_0-1=0,\qquad
       Q_0=\frac1{P_0(1+P_0)},\qquad
       d=P_0v+\frac{2Q_0}{P_0v}.
$$
If $P_0=-1/2$, the last equation with $d=r+1/r$ forces $r^2=1$, excluded. Hence $P_0=1,\ Q_0=1/2,\ r=v$.

In the case $m=0$ we obtain $e^2=1/4$, so up to simultaneous negation $a=r+1,b=r-1$. Substituting (2) into $b=c+1/c$ leaves $2r^3+6r^2+4r+1=0$ in I and $2r+3=0$ in II, after removing $r=1$. The cubic is irreducible and K has 2-power degree. The second value gives $rc=3/4$, not a cube in K. Thus this case is impossible.

## 4. Final eliminations

In the remaining case $m=1$, (8) reduces to
$$
 \begin{split}
 r&=\frac{e(3-4e^2+D^2)}{1-D^2},\\
 a&=\frac{4(1-e^2)^2}{e(1+D)^2}-(e+1/e),\qquad
 b=\frac{4(1-e^2)^2}{e(1-D)^2}-(e+1/e).
 \end{split}                                                     \tag{9}
$$
Put $Q_*=(1+D)^2-4e^2,\ P_*=(1-D)^2-4e^2,\ N=3-4e^2+D^2$. Neither $P_*,Q_*$ vanishes since $(1-D^2)^2(r^2-1)=-(1-e^2)P_* Q_*$.

In I we have
$$
 c=\frac{a r^2-2r}{r^2-1}
          =-\frac{e N(7+4D+D^2-4e^2)}{(1+D)^2 Q_*}.
$$
Substitution into $b=c+1/c$, cancelling nonzero factors, gives
$$
 4(1-D^2)^2+4D(1-D)(3+D)Q_*+8D Q_*^2+D Q_*^3=0 .
$$
This curve admits an explicit parameter. Set $T=(Q_*+4)/(1+D)$; then
$$
 (T^3-4T+4)D^2+(T^3-4T^2-4T+8)D+4=0 .
$$
The discriminant is $T^2(T-2)^2(T-6)(T+2)$. The leading coefficient cannot vanish in K by irreducibility of the cubic; $T=0,2$ force $D=-1,1$, respectively. Thus write
$T=2+2(z+1/z)$ with $z\in K^\times$, choosing the inverse if necessary. The quadratic formula gives
$$
        D=-1/(1+2z+2z^2+2z^3).
$$
Insertion in (9) and the formula for c yields
$$
            rc=(1+z)(2z^2+z+2),\qquad
            r^2=-\left(\frac z{1+z}\right)^3 rc .
$$
Since $rc$ is a cube over K, so is r, a contradiction.

In II, $c=(r^2-1)/(2r-a)$, so $c^{-1}=(D+3)(1-D)/(eQ_*)$. Substitution into $b=c+1/c$ leaves $4e^2=D(D+3)$, giving
$$
          r=\frac{3e}{1+D},\qquad c=\frac e{D+3},\qquad
                             rc=\frac{3D}{4(1+D)} .
$$
This proves (1). Finally
$$
            \frac{a^2-4}{r^2}
              =\left(\frac{(1-H)(3-8H)}H\right)^2
                                \frac{1-8H}{9-8H}.
$$
The square-root sign on $(u-u^{-1})/r$ is $\delta$ by §1, giving the claimed character.

This calculation leaves the rational parameter free. Verifying the contact inputs, finding a decision argument on the resulting family and checking actual realization are separate tasks.

## 5. A rational equation

Write $R_*=H(9-8H)$, $A_*=(8H^2-7H+1)(9-8H)$, $B_*=9-7H$. Then $ar=A_*,br=B_*$. Multiply each of the six normalized Gale parameters by r. They now transform just by label permutations over $\mathbf Q$, since r cancels precisely the common sign. This projective identification descends over $\mathbf Q$: after applying any Galois element the two candidate identifications induce the same six projective evaluations, and a projective map fixing those six evaluations individually is the identity because every four are independent. The scalar t is unchanged, so (3) is rationally projectively equivalent to
$$
 \boxed{\quad
 \prod_{T^3-3R_* T-R_* A_*=0} P(T)
          =\frac{(9-8H)(3-8H)^2}{81}
               \prod_{T^3-3R_* T-R_* B_*=0} P(T),\quad \deg P\le3 .
       \quad}                                                    \tag{10}
$$
The scalar follows by substitution in (3). In particular this reduction does not leave free coefficient twists in the product equation.

The tests `check_parameter.py` and `parameter.txt` verify finite-field versions of the matrix-kernel, outside-reading, exceptional, and elimination identities, and the two critical parametrization identities over the rationals using the elementary polynomial class in `phi_identity.py`. The preparatory scripts `polar*.py` retain intermediate expansions. These algebra checks do not certify that a general member of (10) has the claimed period lattice.
