# The Fano cover and differential tests for the signed surface

Work in characteristic zero. The signed model and the double Fermat change of variables are in paper/signedmodel.tex §§6,8. This note gives necessary tests, not an exclusion of all low-genus curves.

## 1. Rational equivariance

Write $s=\lambda u$, $\lambda=\zeta-\zeta^2$, $X=sZ^3$, $U^3=Y$, $V=X/U$, $s^2-1=T$ and
$A_i=V-\zeta^iU+\zeta^{-i}T$. Then
\[
        (x_1,x_2,x_3,x_4)
       =((\zeta^i A_i/(sZ))_{i=0}^2,3)
\]
satisfies
\[
       \sum x_i^3=0,\qquad x_1x_2x_3x_4=-27/s^2=(3/u)^2 .
\]
This is the double cover of the Fermat cubic $T_0$ branched along its Hessian in coordinates free of the cube root of 3. It is valid arithmetically on the signed open: conjugation on the cyclic cover may be chosen by $\bar U=-V$, $\bar V=-U$, since $\bar Y=-X^3/Y$ and $X$ is fixed. Then $\overline{\zeta^i A_i}=\zeta^i A_i$. The generator $p: U\mapsto\zeta U$ commutes with conjugation and cyclically permutes the first three coordinates. Thus the cover by the double Fermat surface is defined over the rational ground field, with the real square-root coordinate $b=3/u$.

Write $D$ for the minimal resolution of $b^2=\prod x_i$ in weighted projective coordinates. The 18 exceptional curves over the vertices with just two nonzero coordinates are denoted by $N_\nu$, with $N=\sum N_\nu$. A lifted component $C\subset D$ of a curve $\Gamma$ on the signed surface with nonconstant $s$ is always taken with normalization. For a geometrically connected cover the genus is
\[
          g_C=3g_\Gamma-2+r
\]
where $r$ counts the branches at which $Y$ has nonzero valuation modulo 3. In particular unramified geometric nontriviality forces $g_C=1$ if $g_\Gamma\le1$.

## 2. Two triple covers

Take the Fano surface $F$ of the smooth Fermat cubic threefold $\sum_{i=1}^5X_i^3=0$ and $\sigma$ given by $X_5\mapsto\zeta X_5$. The minimal resolution of $F/\langle\sigma\rangle$ is $D$. This is the case III(3) of X. Roulleau, *Quotients of Fano surfaces* (2012), Prop. 15, citing Ikeda. The following details specify the branch labels.

The rational map from $F$ to $T_0$ cuts each line by $X_5=0$. At a general point $x$ on $T_0$ the line is spanned by $(x,0)$ and $(y,1)$ with
\[
  \sum x_i^2y_i=\sum x_i y_i^2=0,\qquad \sum y_i^3=-1 .
\]
On $x^\perp/\langle x\rangle$ for the form $\operatorname{diag}(x_i)$ the two null lines are defined after adjoining $\sqrt{\prod x_i}$, as removal of a hyperbolic pair changes the discriminant by a minus sign. Each direction gives three choices of scale. This identifies the deck involution of $D\to T_0$ and the cyclic action on $F$. It is compatible with $p$, which is an even permutation of order three. The only fixed points of $\sigma$ are the 27 lines $L$ in the hyperplane, since the complementary eigenpoint lies outside the cubic. At each such point of $F$, the coefficients of $X_5|_\ell$ in a local basis of the varying line $\ell$ are regular parameters. Indeed their differential has zero kernel by the reducedness of the lines on the smooth cubic surface, and the two dimensions agree. Both parameters have $\sigma$-weight one. Blowing up gives $F^\sharp$ with quotient $D$, the exceptional divisor at $L$ mapping isomorphically onto one curve $L^+$ lying over $L$ by its kernel point. In particular it has self-intersection $-3$ downstairs. Composition with the involution of $D$ gives the other triple cover with exceptional images $L^-$. Each set of 27 curves is disjoint. The full branch of the corresponding triple cover is the reduced sum $B_\pm=\sum L^\pm$, with local scalar map $z\mapsto z^3$ transverse to it.

Write $H=K_D$, the pullback of the hyperplane class on $T_0$. Since each line contains two vertices and each vertex belongs to three lines,
\[
     B_++B_-+3N \sim 9H,\qquad
     \sum_{i=1}^4 R_i+N\sim2H,
\]
where $R_i$ are the strict transforms of the four coordinate sections. Indeed the union of lines in $T_0$ is the divisor of $\prod_{i=1}^3(x_i^3+x_4^3)$ and the second formula is the divisor of $b$. At a node, each factor cutting a local line has order one on the exceptional curve since the transverse quadric cone resolves by its blowup. No $C$ with nonconstant $s$ is a $B$- or $N$- or $R$-component, except possibly a line component, which merits a separate check: on a line $x_i^3=-x_4^3$, $x_j^3=-x_k^3$, the relation $x_j/x_k=-\zeta^a$ makes the parameter $s$ proportional to $x_4/x_j$, hence degree one on that component. Its $p$-orbit is split geometrically.

## 3. Differential inequality

Assume $C$ has nonconstant $s$ and is not a line component. Set
\[
  k=C.H,\qquad m=C.N,\qquad a_\pm=C.B_\pm,
       \qquad n_\pm=\#\{P\in C^{\rm norm}:P\mapsto B_\pm\}.
\]
Here $m\le2k$ and $a_++a_-=9k-3m$. For each orientation,
\[
           2a_\pm-3n_\pm\ \le\ 3(2g_C-2).                \tag{1}
\]
If $g_C\le1$ then each of the two triple covers of the normalized $C$ is geometrically connected with nonempty ramification. For rational $C$, (1) in particular implies $a_\pm\ge 6$.

To see this, use the tangent bundle theorem (Clemens--Griffiths Thm. 12.37, also Roulleau, *Elliptic Curve Configurations on Fano Surfaces*, Thm. 7, https://arxiv.org/abs/0804.1861). Under the cotangent map, each tangent plane of $F$ is the two-dimensional vector space underlying the corresponding line. Let $\omega_i$ be the one-forms from the five coordinates. A nonconstant map of a curve of genus at most one to $F$ can only have elliptic image, by the Albanese embedding. In that case the image is one of the 30 curves of lines through a vertex of the Fermat threefold with exactly two nonzero coordinates. Indeed all the pulled-back $\omega_i$ are constant multiples of one differential and hence there is a common point of all the lines. Their cone fills the irreducible tangent section, so the second fundamental form vanishes on the tangent hyperplane. Equivalently the diagonal form with the point's coordinates on its diagonal vanishes on a codimension-one subspace, forcing rank at most two. The cubic then gives the claimed vertices. Conversely lines through such a vertex are parametrized by the smooth Fermat cubic on the three other coordinates. The image in $T_0$ is either a single vertex or a coordinate section, so none can dominate $C$ under either orientation. This proves the connectivity and ramification assertion by Riemann--Hurwitz.

At a fixed point $[L]$ the line $L$ joins two of these vertices, with disjoint support. The two corresponding elliptic curves on $F$ are transverse at $[L]$ since their tangent lines correspond to those distinct vertices. The form $\omega_5$ vanishes on both of them. It vanishes as a cotangent vector exactly at the 27 fixed points and has simple ideal there by the parameter calculation above. It is closed as an Albanese differential. Its local primitive, normalized to vanish at $[L]$, is therefore a unit times the product of the two elliptic equations. In particular a lifted curve through the point cannot have $\omega_5$ identically zero unless it is one of the two elliptic curves.

When $a_\pm>0$, on the normalization $\Sigma$ of the full pullback of $C$ the differential is thus nonzero on every component. Over a point of intersection order $j$ with $B_\pm$, the local ramification index is $e=3/\gcd(3,j)$ and the exceptional ideal upstairs has order $ej/3$. The pulled-back differential vanishes to order at least $2ej/3-1$ at each of the $3/e$ lifts. Subtracting $3-3/e$ from their total lower bound gives $2j-3$. Summing and using Riemann--Hurwitz proves (1). For $a_\pm=0$ the same inequality follows from the previous connectivity and ramification result.

There is also a version with an explicit correction. The two elliptic curves through each $[L]$ project in $D$ to the two $N_\nu$ over the vertices on $L$. For the chosen orientation their strict transforms through the blowup account for the remaining excess in the order of the primitive at each lift. Thus one may add
\[
  3\sum_{\substack{P\in C^{\rm norm}\\P\mapsto B_\pm}}
         \operatorname{ord}_P N
\]
to the left of (1). Moreover all intersections with $N$ away from $B_\pm$ are unramified lifts where the primitive is constant along the relevant elliptic curve, and hence contribute at least
\[
  3\sum_{\substack{P\in C^{\rm norm}\\P\mapsto N\setminus B_\pm}}
            (\operatorname{ord}_P N - 1).
\]
Consequently, setting $n_N^\pm=\#\{P\in C^{\rm norm}:P\mapsto N\setminus B_\pm\}$,
\[
        2a_\pm - 3n_\pm +3(m-n_N^\pm) \le 3(2g_C-2).       \tag{2}
\]
Here the inverse over each $N_\nu$ away from the exceptional curves is precisely the elliptic curve of lines through that vertex: every line meeting a vertex in $X_5=0$ is such a line, and its stabilizer under $\sigma$ away from $B_\pm$ is trivial. This also verifies the stated strict-transform multiplicity.


## 4. Permutation fixed points

If $p$ acts on $C$, $r$ denotes its number of fixed points, and both $a_\pm>0$, there is an additional term after adding (2) for the two orientations. For each fixed point $P$ of the normalized curve let $\nu_P$ be the order of the maximal ideal of its image on $D$. One may add
\[
                  3\sum_{pP=P} (2\nu_P-1)
\]
on the left. Indeed fixed points on $D$ lie over $(1,1,1,\alpha)$ with $\alpha^3=-3$, away from $N$ and both sets of lines. For each such point the two null directions in the tangent plane are precisely the two nontrivial eigendirections of the three-cycle. In the first four coordinates they are $(1,\zeta,\zeta^2,0)$ and $(1,\zeta^2,\zeta,0)$, in either order. In the orientation with eigenvalue $\zeta^j$ the three lines above the point are fixed separately by $\tau_j=p\sigma^j$.

The action of $\sigma$ on the first four cotangent coordinates has common factor $\zeta$ by its local action at each fixed line, and therefore on the fifth it has factor $\zeta^2$. For $p$ there is no common projective scalar: the scalar is a character on permutation matrices and a three-cycle is conjugate to its inverse. Here equivariance up to scalar follows from the tangent bundle theorem, or Roulleau, loc. cit., Proposition 12. Thus $\tau_j^*\omega_5=\zeta^{2j}\omega_5$. In the local parameter $t$ of $C$ at $P$, the action of $p$ is by some primitive cube root $\zeta^e$ to first order. Every lift has order of vanishing of $\omega_5$ at least $\nu_P-1$, and that order plus one is $2j/e$ modulo three. Since $j$ has opposite values in the two orientations one of the two lower bounds improves by at least one. All three lifts are unramified, which gives the displayed total.

## 5. Two other presentations

The cover by the Fermat sextic $\sum z_i^6=0$ has group the four even coordinate sign changes modulo simultaneous sign change, via $x_i=z_i^2$, $b=\prod z_i$. Together with $p$ this realizes the signed surface birationally as the quotient by $A_4$. Equivalently, put
\[
             v_i=b/(x_i x_4)\quad(1\le i\le3).
\]
Then $x_i/x_4=v_jv_k$, $\prod v_i=b/x_4^2=1/(3u)$, and
\[
 \sum_{i<j}v_i^3v_j^3=-1,\qquad
             \prod_{i=1}^3\frac{v_i^3+1}{v_i^3-1}=1 .
\]
Consequently one can use plane coordinates $h_1:h_2:h_3$ with
$h_j/h_k=(v_i^3+1)/(v_i^3-1)$ for cyclic indices. This gives a cover of the plane by adjoining cube roots of $(h_j+h_k)/(h_j-h_k)$ for all three pairs. In particular on a geometrically unramified elliptic $C$ one is looking at three translates of a meromorphic function by a three-torsion point. The double and triple intersections of this six-line arrangement prevent a direct use of ramification indices along the six lines to force high genus.

These tests have not excluded nonconstant low-genus images in general.

