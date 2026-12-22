# An explicit low-genus exclusion on the ternary ball, including unequal levels

Draft, 22 December 2026. Finite arithmetic companion [fano-picard-angle.py](fano-picard-angle.py), SHA256 AE63AD4AEB76E0D6159ADA27F1B6792FF8EE2A6B89609E8249CBC97E347657B1. This is an independent geometric argument. Section 9 specifies the arithmetic interface, including its limits.

## 1. Statement

Use $\mathcal O=\mathbf Z[\zeta]$, $\lambda=\zeta-\zeta^2=i\sqrt3$. Let $K$ be an integral Hermitian lattice of signature $(2,1)$ over $\mathcal O$, linear in the second argument, with elementary lengths $0,a,b$ at $\lambda$, $3\le a\le b$. Suppose the rank-one form on the quotient of $K/\lambda$ by its radical represents $-1$ over $\mathbf F_3$. Write $K^\#$ for the full dual lattice, and $\mathbb B$ for the negative lines.

**Proposition.** Let $B$ be a smooth complete connected complex algebraic curve. Suppose the universal cover of a punctured $B$ admits a nonconstant holomorphic map into $\mathbb B$, equivariant for monodromy in $\mathrm U(K)$. For each peripheral monodromy one may choose a scalar multiple $R$ by a sixth root of unity. Suppose $R$ is quasi-unipotent, a unipotent power has square-zero difference from one, and
\[
                         (R-1)K^\#\subset\lambda K.               \tag{1}
\]
Then $g(B)\ge2$.

No condition on the images of the handle generators is imposed. No self-dual lattice or principalization away from three is used. Inequality (1) is an **integral** assertion at every prime.

## 2. Allowed ends and the area budget

Put $D=(R-1)/\lambda$. Each eigenvalue $\alpha$ of $R$ satisfies $v_\lambda(\alpha-1)\ge1$ because $D$ preserves $K$. Among roots of unity these are precisely $1,\zeta,\zeta^2$ (use the cyclotomic ramification index for the three-power part). Since $D K^\#\subset K$, its action on $K/\lambda$ has rank at most one. There is thus at most one eigenvalue $\alpha\ne1$, counted with multiplicity.

If such an eigenvalue occurs, the spectral projector onto its line is $D^2/((\alpha-1)/\lambda)^2$, by the assumed unipotent bound. It sends $K^\#$ into $K$, since the denominator is a global unit. It is self-adjoint by unitarity. Thus the primitive eigenvector $v\in K$ has norm $\pm1$, necessarily $-1$ by the residual form. On the positive-definite perpendicular $R$ is unipotent and therefore trivial. The induced ball isometry is an order-three rotation fixing just the point $v$.

Otherwise $R$ is trivial or a central translation
\[
              x\longmapsto x+i n\sqrt3\, f H(f,x)
              \quad (0\ne n\in\mathbf Z)
\]
with $f\in K$ primitive isotropic. Indeed the nilpotent difference is skew-adjoint with totally isotropic image of rank one. The coefficient is a multiple of $\lambda$ by (1), primitivity, and the purely imaginary condition.

Fill the punctures with projectively trivial monodromy by removability (a limit on the boundary would imply constancy by a supporting hyperplane). Let $e,c$ count rotation and translation ends. Pass to a finite cover of degree $d$ by imposing a sufficiently high ordinary congruence level in the projective target. This kills elliptic stabilizers, so the cover has index three at rotation ends. 
For example one may use reduction of the integral conjugation action on the lattice endomorphisms modulo an odd rational prime. Its congruence kernel is torsion-free, and the scalar kernel vanishes projectively. We obtain an ordinary ball quotient as target. The map extends across the rotation ends, necessarily through the indicated centers. Equip the ball with the complex hyperbolic metric of holomorphic sectional curvature $-1$. By Schwarz--Pick on the covering curve with just the translation ends deleted, followed by Gauss--Bonnet and Riemann--Hurwitz, the area of the map, counted with multiplicity, is at most
\[
              2\pi d\, (2g(B)-2+2e/3+c).                       \tag{2}
\]
The domain is hyperbolic since otherwise its universal cover has only constant bounded holomorphic functions. We will give strict lower contributions of $2\pi d c$ at translation ends and $4\pi d e/3$ at rotation ends, when present.

## 3. The cusp and center neighborhoods

For $f$ primitive isotropic define
\[
       y_f([Z])=\frac{-H(Z,Z)}{4|H(f,Z)|^2}.
\]
Use $D_0=6.68$, and the horoballs $y_f>\sqrt3/(2D_0)$. In the coordinates $Z=(z,w,1)$ with $f$ the first basis vector and Hermitian matrix
\[
              \begin{pmatrix}0&0&-i/2\\0&1&0\\i/2&0&0\end{pmatrix},
\]
the height is $y=\operatorname{Im}z-|w|^2$, and the primitive central translation shifts $z$ by $\sqrt3/2$. The Kähler form is $dd^c(-2\log y)$, where $d^c=i(\bar\partial-\partial)/2$.

For nonparallel primitive isotropics $f,g$ one has $y_f y_g\le1/(4|H(f,g)|^2)$ by projection to the positive perpendicular of $Z$. Locally at $\lambda$, split a unit line off $K$. In the remaining binary form all entries are divisible by $\lambda^a$. The unit coordinate of any isotropic is divisible by $\lambda^{\lceil a/2\rceil}$, so $|H(f,g)|^2\ge3^a\ge27$. The horoballs are disjoint since $D_0^2<81$.

For the central translation of shift $t$ about a puncture the area in these horoballs contributes at least $2D_0|t|/\sqrt3$. This is the curve estimate of [Bakker--Tsimerman, arXiv:1503.05654](https://arxiv.org/abs/1503.05654), but here is a direct verification. Locally with puncture coordinate $s$, the map has $z=(t/(2\pi i))\log s+z_0(s)$ with $z_0$ single-valued. Positivity of $\operatorname{Im}z$ implies $t>0$ in the positive loop orientation and $z_0$ holomorphic at zero: apply removability to $\exp(2\pi i z/|t|)$ and count its winding. Since $|w|^2<\operatorname{Im}z$ the single-valued $w$ extends as well. Thus $y$ tends to infinity with logarithmic coefficient $t/(2\pi)$ and is superharmonic. On the preimage of the cusp region its height is well-defined, by disjointness and invariance under the stabilizer. Closed horoballs here and below are locally finite in the ball by discreteness of the lattice and boundedness of vector coordinates from the height inequality on compacta.
 Integrate $-2dd^c\log y$ above a regular height $y_0$ and apply Stokes. The inner boundary contributions at infinity tend to zero, and at $y=y_0$ the outward integral of $-2d^c y$ is at least the sum of the $t$ by superharmonicity. Thus the area there is at least $\sum t/y_0$. Take the limit to the prescribed cutoff. Summing over lifts, the ramification indices at each translation puncture add to $d$. Charge just $1-w_0$ of the area of the horoballs to translation ends, with
\[
                       w_0=.059 .
\]
This suffices since $(1-w_0)D_0>2\pi$.

Around each negative unit center $v$, use the ball of radius $R_0$ with $\cosh R_0=4.35$. For distinct such points $v,v'$,
\[
         \cosh^2(\operatorname{dist}(v,v')/2)=|H(v,v')|^2
                       \equiv 1\bmod 9.
\]
Indeed $K=\mathcal O v\perp L$ with $H(L,L)\subset\lambda^a\mathcal O$ at three. The integer on the right exceeds one and cannot be ten since two is inert. Thus it is at least nineteen, and $4.35^2<19$ proves disjointness of these balls. Their images are embedded on the torsion-free cover.

## 4. Directions of possible overlap

Write points of a center ball as $[v+z]$, $z\in v^\perp=\mathbf C^2$, $x=|z|^2$. Set
\[
          q=2x/(1-x)=\cosh(\operatorname{dist}([v+z],v))-1.
\]
Thus $0\le q<Q=3.35$. If this ball meets the horoball of $f$, then $|H(f,v)|^2$ is a positive multiple of nine. Indeed the $\lambda$-valuation of $H(f,v)$ is at least $\lceil a/2\rceil$.
Also $y_f([v+z])/y_f(v)\le(1+\sqrt x)/(1-\sqrt x)\le\exp R_0$. This excludes squared norms at least twenty-seven, and eighteen is not a norm. Thus $|H(f,v)|^2=9$. Rescale $f$ by a unit so that $f=3v+3n$, $3n\in L$, $|n|=1$. A cap cut out by the cusp therefore has
\[
          |1-H(n,z)|^2<l(1-x),\qquad
                    l=D_0/(18\sqrt3)<.21427.                   \tag{3}
\]
No such cap meets $q<q_0=1.44$ by the preceding exponential inequality.

For these unit directions, $H(n,n')\in\lambda^{-1}\mathcal O$, since $H(L,L)\subset\lambda^3\mathcal O$. On distinct axes the squared absolute value is zero or $1/3$. If two axes are orthogonal there are no others by Parseval. Otherwise the possible directions, after unitary change of variables and up to sixth roots of unity, are a subset of
\[
            n_1=(1,0),\qquad
            n_{j+2}=(i/\sqrt3,\sqrt{2/3}\,\zeta^j),\quad j=0,1,2.
\]
Indeed the nonzero pairings of squared norm $1/3$ lie in $i\mu_6/\sqrt3$. With the first two axes fixed, the second-coordinate phase of any further representative pairs with the second axis to give $|1+2e^{i\theta}|^2=3$. This gives exactly the two remaining possibilities.

## 5. Angular test functions

On the tetrahedral configuration let $u=z_1^3$, $v_2=i z_2^3$, and define holomorphic forms of degrees six and twelve
\[
 P=u^2+5\sqrt2\,u v_2-v_2^2,\qquad
 Q_{12}=P^2/4+3\sqrt2\,v_2(u+v_2/\sqrt8)^3 .
\]
Both are invariant under simultaneous scalar sixth roots, $\operatorname{diag}(1,\zeta)$ and
\[
              \begin{pmatrix} i/\sqrt3&-\sqrt{2/3}\\
                               \sqrt{2/3}&-i/\sqrt3\end{pmatrix}
\]
by substitution. These transformations can send the first vector to every listed direction. For one or two orthogonal axes use $P=z_1^6+z_2^6$ and $Q_{12}=P^2/4$ in adapted coordinates. Use this latter choice also with no cap.

Here are the real inequalities in the companion file. They concern $P$ and $G=P-Q_{12}$ on the unit sphere. Section 8 gives details of the exact certificate.
\[
        -1.01\le\Re P\le 1.01,\qquad
        -23/16-.01\le\Re G\le .76.                              \tag{4}
\]
For $j=145,\ldots,335$ put $I_j=((j-1)/100,j/100]$. Let $G_j=P$ for $j\le210$ and $G_j=G$ otherwise. Write $c_j=0,1/4$ in these two ranges, and $L_j=1.01,23/16+.01$ for the corresponding global lower-bound magnitudes. For $q\in I_j$, condition (3) implies
\[
                   \Re G_j(z/\sqrt x)\ge p_j>0,                 \tag{5}
\]
where $p_j$ is computed by cap(j). Choose
\[
 b_j=(1-w_0)/(L_j+p_j),\qquad A_j=w_0+b_jp_j
\]
rounding each down to eleven decimal places in that order. We require
\[
   A_j+b_j L_j\le1,\qquad A_j-b_j p_j\le w_0,\qquad
                        q_0+.01\sum_j A_j>2.01.                 \tag{6}
\]
Also write $x_t=t/(t+2)$ and $j(t)$ for the bin containing $t$. Set
\[
                   d_j(r)= b_j(1.01r-c_jr^2)-A_j .
\]
Then
\[
 \begin{split}
   .01\sum_j\max(0,d_j(1))&<q_0 ,\\
   \int_q^Q d_{j(t)}\big((x_q/x_t)^3\big)\,dt&<w_0 q
                                      \quad(q_0\le q<Q).
 \end{split}                                                    \tag{7}
\]
All bin endpoint conventions are immaterial for these integrals. Notice that for $|\xi|\le1$ with $r=|\xi|^6$,
\[
             \Re G_j(\xi)\le 1.01 r-c_j r^2,                    \tag{8}
\]
by (4), since $G(\xi)$ is $r(1-r)P(\xi/|\xi|)+r^2G(\xi/|\xi|)$.

## 6. Angular flux through the preimage of a ball

We work on the ordinary covering curve of §2. On the preimage of a fixed center ball, pull back the coordinates $z$, $x$ and $q$ of §4. The inverse images of smaller closed balls are compact there, since the period map escapes to the cusps at translation punctures. Put $s=\log x$. The positive measure $\nu=dd^c s$ has atoms $2\pi m_P$ at inverse images $P$ of the center, with $m_P$ their orders of vanishing, and no other atoms. The pulled-back area form is
\[
            dd^c(-2\log(1-x))=q\,\nu + dq\wedge d^c s.          \tag{9}
\]
Both summands are positive measures and $q\,\nu$ vanishes at the atoms.

For a regular $t\in(0,Q)$ and any real harmonic $\phi$ on the preimage,
\[
            \int_{q=t}\phi\,d^c s = \int_{q<t}\phi\,d\nu        \tag{10}
\]
by Green's identity since $s$ is constant on the boundary. The boundary measure is positive with the outward orientation. In particular this applies to the real parts of the holomorphic angular polynomials scaled to any fixed radius, independently of self-intersections, branching or nonradial bending of the image.

Let $w$ be the weight equal to $w_0$ inside cusp horoballs and one elsewhere, the fraction still available after charging the translation ends. We show that the $w$-weighted mass of (9) in a ball is at least
\[
                         2\pi(2.01)\sum_{P}m_P .                \tag{11}
\]
On $q=t\in I_j$ use the harmonic test
\[
                  \phi_t=A_j-b_j \Re G_j(z/\sqrt{x_t}).
\]
It is at most $w$ there by (4)–(6). For $t<q_0$ take the constant one. Integrating (10) in $t$ lower-bounds the $w$-weighted second term of (9) by
\[
    \int_{q<Q}\bigg(\int_q^Q\phi_t(z)\,dt\bigg)d\nu(z).
\]
One may first use smaller regular radii and take a limit. The preimage of the closed ball in the quotient is contained in a compact part of the covering curve; the coordinates extend to a slightly larger ball, by the strict disjointness inequality, and $\nu$ is finite there. At each atom the inner integral is $q_0+.01\sum A_j>2.01$.

At a noncentral point with $q<q_0$, the inner integral plus the $wq$ supplied by the first term of (9) is at least $q_0-.01\sum\max(0,d_j(1))>0$ by (7)–(8). At points with $q\ge q_0$ this total is at least
\[
              w_0 q-\int_q^Q d_{j(t)}\big((x_q/x_t)^3\big)dt>0.
\]
This proves (11).

## 7. Concluding the genus estimate

Summing (11) over center balls gives at least $2\pi (2.01)de/3$, since there are $d/3$ preimages of each rotation end on the cover. Distinct center balls were disjoint, and we have used only the part left over by the cusp estimate, which by itself contributed at least $(1-w_0)D_0dc>2\pi dc$ if $c>0$. This contradicts (2) if $g(B)\le1$ and either kind of end occurs. With neither kind, positivity of area contradicts the same upper bound. This proves the proposition subject to the elementary inequalities.

## 8. Verifying the finite inequalities

The companion uses integer and rational operations for all comparisons. Python assertions must be enabled. Here are the derivations.

For (4) the orthogonal case follows immediately from $|P|\le1$, maximizing $\Re(P-P^2/4)$. In the tetrahedral case write $u=(\cos s)^3 e^{iV/2}$, $v_2=(\sin s)^3 e^{i(V/2+\beta)}$. Parameter $s$ need only range from zero to $\pi/2$, with the angles $V,\beta$ taken modulo $2\pi$. The coefficient lists for $P,Q_{12}$ in increasing powers of $v_2$ are
\[
         (1,5\sqrt2,-1),\qquad
         (1/4,11\sqrt2/2,33/2,-11\sqrt2/8,7/16).
\]
The function angular() tests the real parts at spacings $\pi/288,\pi/48,\pi/96$ in $s,V,\beta$ respectively. Trigonometric degrees are at most $12,2,4$. At grid nodes, cosines are approximated by the degree-forty Taylor polynomial on $[-\pi,\pi]$, using $\pi$ to fifteen decimals and truncating to $10^{-11}$. The error is below $2\cdot10^{-11}$ per factor by the Taylor remainder. The square root of two is truncated to the same scale. The additional integer divisions in coeff() contribute at most $1/D^{13}$ per degree-twelve coefficient at scale $D=10^{11}$. Thus the final error at grid nodes is below $10^{-6}$ by the triangle inequality (coefficient absolute sum below 40, at most 13 trigonometric factors in each term). The test shows bounds $[-1.00001,1.00001]$, $[-1.43751,.75001]$ before adding this last error.

For any real trigonometric polynomial with those degrees, multilinear interpolation has sup error at most $3(\pi/24)^2/8$ times the continuous sup norm. Indeed the one-variable linear interpolation error is bounded by spacing squared times the sup of the second derivative divided by eight. Apply [Bernstein's trigonometric inequality](https://arxiv.org/abs/1903.10801) twice and telescope the three interpolation operators. Suprema over unrestricted $s$ are the same as on the given parameter domain by phase changes. The relative bound is less than $.00643$, giving absolute error less than $.0094$ after dividing the largest node bound by $1-.00643$ and multiplying by $.00643$. This proves (4).

For (5) move the cap axis to the first direction. Write the normalized first coordinate as $s e^{i\theta}$ and let $X=\sqrt{1-s^2}/s$, $A=(1+X^2)^{-3}$. For a cap at $q\in I_j$ put $R=x_{j/100}$, $\ell=.21427$. Then
\[
    \cos\theta\ \ge\ \frac{1+Rs^2-\ell(1-R)}{2s\sqrt R}.
\]
Indeed the right side decreases in $R$ up to $(1-\ell)/(s^2+\ell)$, beyond the range here. It increases with $X$. The function cap(j) uses intervals of length $1/2000$ in $X$, stopping when the squared right side $z$ at the left endpoint exceeds one. It checks $z>.94$ and that the cutoff occurs by $X=.5$. Hence $T=32z^3-48z^2+18z-1$ is a positive lower bound for $\cos(6\theta)$ throughout that interval by the multiple-angle formula.

Writing $t=X^3$, the lower bound for $\Re P$ is
\[
                      AT-At(5\sqrt2+t).
\]
For $G$ it is
\[
\begin{split}
 AT-\tfrac14 A^2(2T^2-1)
  -At\big(&\sqrt{50+\tfrac{121}2A^2-110AT}
              +t(1+\tfrac{33}2 A)\\
         &+ A t^2(11\sqrt2/8+7t/16)\big).
\end{split}
\]
For the terms of degree one in $v_2$ combine the two phases before taking the absolute value, giving the square root. For the others use the triangle inequality. The first two terms increase in $T,A$ on $[0,1]$, and the radicand is convex in $A$ and decreasing in $T$. Thus taking endpoint bounds as done in cap(j) is rigorous. These same lower bounds hold in the orthogonal case by dropping or shrinking error terms.

Finally radial() checks (6)–(7). For $q\in I_i$ use the nonnegative part of $d_i(1)$ for the first partial bin. On later bins $I_j$, replace $r$ by $(x_{i/100}/x_{(j-1)/100})^3$ since $d_j$ is increasing. This gives a rational upper sum. The float conversions in the last line are for display only. Here is the run on the stored script.

    angular grid verified
    radial bounds verified 2.0264171610892 0.04645479276564202

The second number bounds the second left hand side of (7) divided by $q$.

## 9. Arithmetic interface

For a varying cubic surface with $m=3$, take a marked cover trivializing the lines and the homogeneous part $C$ (up to a common scalar deck twist, removed), and use the ball for its polarized perpendicular $W$. Condition (1) follows from the ambient unimodular lattice $T$: projection onto $K=T\cap W$ over the fraction field sends $T$ onto $K^\#$, and $(R-1)T\subset\lambda T$ with zero $C$ component. The sign of the unit quotient is $-1$ since the residual Hermitian form is the negative of the rotation-model form and two hyperbolic planes are removed. The quasi-unipotence and Jordan condition are the usual weight-one monodromy theorem. Period variation is nonconstant by Torelli since the other factor is isotrivial. The same argument needs only the peripheral condition on this marking. For example, with scalar inertia on $C$ and a pro-three line image, one may normalize away the scalar. The resulting operator is trivial on the discriminant of $K$. For $a\ge3$ the inertia calculation in fano-definite-small-frob §1 excludes every nontrivial $H_3$ element from the line image, and then (1) applies. This last reference is to the argument also recorded in fano-inertia-definite §§1–4, using monodromy in characteristic zero.

Suppose now that the fixed-field arithmetic lift has been justified, with the lattice data bounded as in fano-definite-finiteness. On any resulting positive-dimensional closure with dense rational points the proposition excludes dimension one by Faltings. For a surface, weak Bombieri--Lang and the classification used in §3 of that note leave only the simple abelian surface case, as every other case has a covering family of curves of genus at most one. Even the abelian case is impossible. The strict area lower bounds (6) and §3, compared to (2) after division by $d$, bound $e+c$ and then the period area uniformly for curves of genus at most two. Take a nonconstant genus-two curve on the simple abelian surface and its multiples by $n$, with general translations. Their period area cannot stay bounded: on the common open where the period map has rank two, choose a small compact coordinate ball on which the period form dominates a fixed positive multiple of the translation-invariant metric. The mean over translations of the area on this ball is bounded below by a positive constant times $n^2$, by Fubini and the differential of multiplication by $n$. General translates avoid the finitely many exceptional points of birational models, and the discarded exceptional parameter set has Haar measure zero. This is a contradiction. These arguments apply to finite-type covers that are locally actual families after the prescribed markings, or wherever their period maps and peripheral operators as above are defined.

This note does not by itself show the needed bounded arithmetic lifting to marked data in the presence of line-field ramification or a nontrivial projective action on $C$. It also does not treat $a\le2$.
