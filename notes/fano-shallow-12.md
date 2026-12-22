# Both signs at A=12 by two area estimates

Proof, 22 December 2026. This concerns $M=36$, so $A=M/3=12$. Use the peripheral classification and arithmetic marking assumptions of fano-shallow-large §§1–2, with fano-picard-exchange §§1–4. Use also its principalized Picard family, assumed nonconstant and generically with no additional definite factor. Then the period is in no rational positive-vector mirror. The result is the same strict genus and bounded-area conclusions as there, including the residual sign. No additional phase hypotheses are needed.

Normalize the area on the original punctured curve by dividing by $2\pi$, writing it $a$. We count all nontrivial ends, irrespective of their orientation. For the high centers let $H$ be their number, for translations $C$ their number, and for the negative unit centers put
\[
                   U=\sum_{\rm unit} 1/o
\]
where $o$ is the local projective rotation order. There are no norm-two mirrors as possible ends. Indeed at 2 the lattice $K$ splits as a unit line and a part with all pairings in $4O$. The unit coefficient would have norm $2\bmod4$, impossible at the inert prime two. Thus high centers have order three and unit centers have order at most six. For a compact base of genus $g$, the Schwarz bound is
\[
            a\le 2g-2+5U+2H/3+C .                               \tag{1}
\]
We will show
\[
 \begin{split}
             C&\le a/6-U/3,                                     \tag{2}\\
             a&\ge 5.998U+.8H/3+1.059C,                         \tag{3}\\
             a&\ge 8.8 H/3.                                     \tag{4}
 \end{split}
\]

These suffice by elementary linear programming. Here are explicit details. Divide through by $a>0$. For fixed $H$, the upper bound for $5U+C$ from (2) and (3) is obtained at
\[
    U_*=\frac{1-1.059/6-.8H/3}{5.998-1.059/3},\qquad C_*=1/6-U_*/3 .
\]
Indeed the two linear ceilings in $U$ for $5U+C$ have respective slopes of opposite signs. The resulting upper bound for $5U+C+2H/3$ is increasing in $H$, so we can take $H=3/8.8$ by (4). Substitution gives strictly less than one. This both excludes genus at most one and bounds $a$ at every fixed genus. If the lattice has no negative unit center, the simpler disjoint high-center radius of hyperbolic cosine $3.01$ and cusp neighborhoods with $D=6.30$ suffice by fano-shallow-large §3. We can thus assume such a lattice vector exists.

## 1. The principal model and the cusp count

Around any primitive negative unit vector $v$ take an orthogonal decomposition
\[
 K=O v\perp O b\perp O c,\qquad H_K=\operatorname{diag}(-1,12,36).
\]
This follows by exactly the binary determinant-three argument in fano-shallow-21 §1. We use $O=\mathbf Z[\zeta]$, $\lambda=i\sqrt3=\zeta-\zeta^2$. The principalized lattice is obtained by dividing $b$ by $2\lambda$ and $c$ by six. At two this is the middle subgroup of the discriminant. At three the isotropic enlargement is unique, since on two residual coordinates the two unit classes after scaling are both $+1$, so equal-depth nonintegral terms could not cancel. Thus this agrees with the principalization by the discriminant comparison. Use residual coordinates $e_0,e_1,e_2$ as in fano-shallow-picard §1. The first line is that of $v$ and $e_1$ is the short positive line, up to signs. Indeed $v\bmod\lambda$ spans the image of $K$ in the principal reduction; the image of $\lambda^{-1}K$ intersected with the principal lattice spans $e_0,e_1$ there.

On the ordered cover of the base (degree $n=1$ or $2$) use the four finite labels $x,y,0,1$. In what follows divide all degrees on that cover by $n$. Put $d=\deg[X:Y:Z]=\deg[x:y:1]$, and let $m_I$ be the total, over $I=(1:1:0)$, of the minimum order of $Z,X-Y$ in regular normalized coordinates. Then $a=2d/3$ by the Hodge norm calculation in fano-picard-sign §4. The function $s^3=x-y$ has degree $d-m_I$.

At every unit end the period in the principal model is a decomposable point, since $v$ is still a negative unit vector. It therefore cannot have an interior configuration limit. Here are the boundary details to see that its contribution to $m_I$ is at least $3/o$. At a smooth point of a single collision divisor the stable cyclic cover is of compact type, with one elliptic piece and the other a curve of genus two. Its principal polarized Jacobian cannot be the product of three elliptic curves, since the genus-two Jacobian has irreducible theta divisor. The complement of the unit vector on the principal lattice is the standard positive binary lattice, so the center does give this product of three elliptic curves. A triple cluster gives unipotent monodromy, hence is excluded. Thus two disjoint pairs collide. The residual negative direction is the central line of the two collisions, the difference of pair sums, since the residual directions in the two disk pieces are the two within-pair differences. As this must be $e_0$ we have pairs $12,34$, precisely $I$. On the ordered base the two positive orders $u,v'$ of $(1/x,(x-y)/x)$ are equal modulo three since $x-y$ has a cube root. If the original order is even the ordering cover ramifies with degree two, and otherwise it does not. Thus for orders three and six the contributions are at least one and one half respectively. At order two the ordered local twists are both trivial, forcing the two orders to be divisible by three; the contribution is at least $3/2$. We conclude that $m_I\ge 3U$.

At a translation end the configuration meets a triple-cluster divisor of the ordered compactification. Write $l$ for the contact on the ordering cover, which is unramified at such an end. Its primitive isotropic line in the principal lattice is the line of the three boundary circles on the cyclic cover. A full positive turn of the cluster acts by
\[
                   1\pm\lambda f' H_K(f',-)
\]
for an isotropic primitive $f'$ on the principal lattice. To check primitivity and the coefficient, the three parallel twists upstairs are along disjoint curves $f',\zeta f',\zeta^2 f'$ with sum zero. They are the three edges of the two-vertex dual graph. Their first two primitive cycle classes span a saturated lattice, as is seen by returning on the third edge when crossing either one. The product of the Dehn twists adds $\sum_{j=0}^2 \zeta^j f'\langle\zeta^j f',-\rangle$ up to overall sign. With the alternating pairing $\operatorname{Tr}_{\mathbf Q(\zeta)/\mathbf Q}(H_K/\lambda)$ the sum gives the claimed coefficient. At an additional nested pair collision its finite pair twist commutes with this action and must be projectively trivial since we are at a translation. In particular it does not alter the coefficient. By the same sum-zero description of a disk piece as in picardrestriction:first, the residual isotropic line is the sum of the three cluster labels. One can also see this directly since it is orthogonal to each within-triple difference, the latter represented by chains in the inner disk.

The primitive isotropic $f=(d_0,j,k)$ on $K$ maps to $(d_0,2\lambda j,6k)$ on the principal lattice, always divisible by $2\lambda$ by the isotropic equality and inertness at two. Thus $l$ is a multiple of twelve from the integral central translation on $K$. If the triple contains both labels 1 and 2, the residual isotropic direction is $e_0\pm e_2$, so $l$ is a multiple of 36 since the third coordinate is divisible by six. We spell out why. Write $f=\gamma f'$ with $\gamma\in O$ and compare coefficients, giving $l=|n_0|N(\gamma)$ for the nonzero integral central translation parameter $n_0$. The last coordinate of $f'$ is a unit at $\lambda$ when that residual direction has nonzero $e_2$ coordinate, so in this case $\gamma$ is divisible by $\lambda^2$ as well as two.

In the plane model, the two cusps of the latter kind lie at the intersections of $X-Y=0$ with the other pair-collision lines, away from $Z=0$. The other two cusps lie on $Z=0$ away from $X-Y=0$. Contact $l$ contributes at least $l$ to the respective zero or pole degree of $x-y$. Hence
\[
 C\le (d-m_I)(1/12+1/36)\le a/6-U/3.
\]

## 2. Geodesic tubes for the unit-center estimate

Use the orthogonal decomposition at each negative unit vector. Mark two complex geodesics through it, $G=c^\perp$ and $J=b^\perp$. They are intrinsic: $b$ is the unique shortest line in the positive complement and $c$ its perpendicular. The normal of either has divisibility its own norm. The following charges and radii will be used:
\[
  P=5.998,\quad p=1.81,\quad r=.30,\quad D=6.66,\quad q=.8.
\]
A charge $b_0$ means a radius of hyperbolic cosine $1+b_0$. Give the geodesics $G,J$ charges $p,r$ respectively, the unit centers $P$, the high centers $q$ and use the cusp parameter $D$ of fano-picard-angle §3. Below, $R,R_G,R_J,R_h$ are the corresponding radii.

At an intersection of orthogonal geodesics use the toric potential of fano-picard-toric §2, with nonnegative coordinates $x,y$ equal to the squared moduli of the two ball coordinates normal to $G,J$ respectively. For the adjusted potential the nonnegative moment variables $s,t$ dual to $\log x,\log y$ satisfy $s\ge p,\ t\ge r$. At an incident unit center additionally impose $s+t\ge P$. Away from intersections use just the one relevant geodesic constraint. The two separate constraints cannot decrease either moment at their optimum, since with $s$ fixed the free optimum has $t=(2+s)y/(1-y)$ and symmetrically. Hence the adjustment for a tube is supported within its radius, and the interaction of two adjustments within the overlap. The further adjustment for the point is supported in its radius-$R$ ball, with the extra projection bounds
\[
 \cosh d_G \le 1+\frac{2(P-p)}{2+p},\qquad
 \cosh d_J \le 1+\frac{2(P-r)}{2+r},                            \tag{5}
\]
where $d_G,d_J$ measure the distances along the geodesics to the respective perpendicular projections of the test point. Indeed $s+t\ge p+(2+p)y/(1-y)$ at the two-constraint maximum, giving the first bound, and likewise the second. Here the projection onto the first geodesic keeps the second coordinate.

Put $Y=\sqrt3/(2D)$ for the cusp cutoff. At an incident cusp and geodesic use Siegel coordinates $(z,w)$ as in fano-picard-angle §3, with height $y=\operatorname{Im}z-|w|^2$ and geodesic $w=0$. Write the potential $-2\log y$ as the supremum over $s\ge0,\ t>0$ of
\[
  -t\operatorname{Im}z+s\log|w|^2-s\log s+s\log t+s
                              +2\log(t/2)+2 .
\]
Use the constraints $s\ge b_0$ for the incident tube and $t\ge2/Y$ for the horoball. This gives a positive potential by taking the upper envelope. Without the cusp constraint the free $t$ increases on applying the tube constraint, so the change for the cusp remains supported at $y\ge Y$. Without the tube constraint the maximizing $s$ after the cusp correction is $2|w|^2/\min(y,Y)$. Thus within the cusp the adapted tube has width $|w|^2\le b_0Y/2$. In particular it has bounded width. Without the cusp adjustment this is the same distance-tube potential as in the ball: the change is intrinsic under the stabilizer, as follows from maximizing first in $t$ and using $|w|^2/\operatorname{Im}z=\tanh^2(\operatorname{dist}(G,-)/2)$ for $G:w=0$.

At a translation end the resulting potential near infinity is $-(2/Y)\operatorname{Im}z$ up to a bounded term and possibly an additional term $b_0\log|w|^2$ in the appropriate center of the transverse coordinate. Thus the atom at the cusp is at least $D$ per unit central translation on $K$. Equivalently apply Stokes after subtracting the original potential. Its sublogarithmic term has zero mass at the puncture. This reasoning uses the extension of $w$ and the logarithmic asymptotic of $z$ established in the cusp estimate; the curve is contained in no geodesic used here.

## 3. Separation for (3)

Here are detailed checks that the modifications can be combined. Use the distance and height formulas of fano-picard-exchange §4, including the Lipschitz bound on log height. All relevant sets and distances are taken before quotienting by the torsion-free group.

* Two distinct tubes of the same family have normals of equal norm $d\in\{12,36\}$. The hyperbolic cosine squared of half the distance is the norm of the pairing divided by $d^2$. This is an Eisenstein norm. For two $G$ normals write the second vector in the first adapted frame as $(36a_0,3b_0,c_0)$. Thus $N(c_0)=1+36N(a_0)-3N(b_0)$. Apart from the value one this is at least 16. For four, seven, thirteen the corresponding $N(b_0)$ is respectively $12N(a_0)-1,12N(a_0)-2,12N(a_0)-4$, excluded modulo three, four, three. These exhaust the possible norms between one and sixteen congruent to one modulo three. For two $J$ normals the second vector is $(12a_0,b_0,c_0)$, $N(b_0)=1+12N(a_0)-3N(c_0)$ and apart from one this is at least four. These give strict separation as $1+p<4$, $1+r<2$.
* The exceptional value one gives two asymptotic geodesics. Multiply one normal by a unit to make their difference $\kappa f$ for a primitive integral vector at their common cusp. On $G$, $f$ has the form $(a_0,b_0,0)$ with $N(a_0)=12N(b_0)$, necessarily $N(b_0)=1$ by primitivity, since $12$ has only inert and ramified prime factors. On $J$ the analogous claim holds with 36. In particular the respective divisibilities of $f$ have norms $12,36$. The difference of the two normals has divisibility at least $d$, so $|\kappa|^2/d\ge3$ for two $G$ and $\ge1/3$ for two $J$. To compare the two $w$-coordinates in the Siegel chart of §2, a unit-length normal to the first vertical geodesic can be taken to be the transverse coordinate vector; adding $(\kappa/\sqrt d)f$ shifts its zero set in $w$ by absolute value $|\kappa|/(2\sqrt d)$ in the displayed Siegel frame of fano-picard-angle §3, where the pairing with $f$ has magnitude $1/2$. Thus the actual squared differences are at least $3/4,1/12$ in that frame. The vertical neighborhoods cannot meet even with clipping, since these lower bounds exceed $2pY,2rY$ respectively.
* For $G,J$ the squared normalized pairing is $3N(c_0)$ in the displayed coordinates for the second normal of type $J$. If $N(c_0)=1$ then $N(b_0)=12N(a_0)-2$, impossible modulo four. Thus they are orthogonal or else separated by at least $2\operatorname{arcosh}3>R_G+R_J$. Orthogonal pairs meet in a negative unit center because their two normals split off orthogonally. The full interaction of their two tube corrections is confined to the overlap as checked by the moment calculation of §2.
* The cusp neighborhoods are disjoint by $D^2<3\cdot3\cdot12$. For a nonincident cusp and tube, the squared pairing divided by the norm of the normal is at least its norm by divisibility. Thus they miss by $D e^{R_G}<2\sqrt3\cdot36$, $D e^{R_J}<2\sqrt3\cdot12$. No two orthogonal geodesics share a cusp. A tube modified near an incident cusp only shrinks there.
* Two negative unit centers $v$ and $v'=(a_0,b_0,c_0)$ have squared half-distance cosine $1+12(N(b_0)+3N(c_0))$. If both coordinates are nonzero this is at least 49, strictly exceeding $(1+P)^2$. If $c_0=0$ they share $G$, because the primitive $c$ remains the long perpendicular in the complement of $v'$. If $b_0=0$ they share $J$ for the same reason. Their point adjustments have disjoint supports by (5), since the two right hand sides are less than $\sqrt{13}$ and $\sqrt{37}$ respectively.
* A nonincident tube misses the unit ball entirely by $R+R_G<2\operatorname{arsinh}6$, $R+R_J<2\operatorname{arsinh}\sqrt{12}$. To check the cusp at a unit center use the coordinates of $f$ there. When both positive coordinates are nonzero one has $N(H_K(f,v))\ge48$, so $D e^R<2\sqrt3\cdot48$ suffices. When either vanishes, project to the relevant geodesic, which can only increase height since $f$ lies in the geodesic plane. With $R_G',R_J'$ the distance bounds of (5), we use
\[
        D e^{R_G'}<2\sqrt3\cdot12,\qquad D e^{R_J'}<2\sqrt3\cdot36 .
\]
* Finally the high-center balls miss all the other regions. Their distances to one another and to the unit centers are at least $2\operatorname{arcosh}\sqrt{12}>R+R_h$. Their distance from the cusps is enough by $D e^{R_h}<2\sqrt3\cdot12$. A primitive high center in the unit frame has the form $(12\lambda a_0,\lambda b_0,c_0)$ by its divisibility. Here
\[
                   N(b_0)+N(c_0)=12N(a_0)-1 .
\]
Thus both norms are one modulo three, and neither can equal one by reducing the other modulo four. Both are therefore at least four. These two norms are the respective squared hyperbolic sines of the half-distances to the two tubes' axes. As $2\operatorname{arsinh}2>R_G+R_h$, both tubes miss.

All local adjustments are intrinsic under the stabilizers, by the toric formulas. Their differences from the original potential define one global correction on the curve. Local finiteness off the cusps follows by discreteness and bounded lattice coordinates in bounded regions; near a cusp only the adapted vertical tubes need be added locally and these are separated in transverse coordinates. Applying the curvature estimate of fano-picard-toric with the stated cusp atoms therefore gives (3), since $D/(2\pi)>1.059$.

## 4. Directions seen from a high center

We now ignore all earlier charges and give another lower bound on the same area. Around each high center take a ball of radius $R_*= \operatorname{arcosh}(11.3)$, writing $Q=10.3$. We need to describe intersections of these balls.

Let $h$ be the primitive negative vector of a high center. Its norm is $-36$ and its divisibility on $K$ is exactly $36/\lambda$. Indeed in the coordinates at the end of §3 the two positive coefficients $b_0,c_0$ are units at $\lambda$, giving equality there. At all other primes the asserted divisibility from the gluing already equals the norm ideal. Write $B'$ for the projection of $K$ onto the positive plane perpendicular to $h$. It has determinant 12 by primitivity and the determinant of $K$. Its pairings are integral and coincide with the original pairings modulo 12 by the divisibility. Its divided coordinates are particularly useful. Each $y\in B'$ lifts to
\[
                  y+\tau h/\lambda\in K,\qquad
                  \tau\bmod\lambda=\phi(y).
\]
Here $\phi$ is an $O$-linear functional on the residual space of $B'$, by primitivity of $h$ and the projection formula.

The shortest norm on $B'$ is at most four by the reduction argument of §1 (the bound is $\sqrt{18}$). Norms one and four are excluded by the $K$ residues modulo three, and two modulo four. Reducing a basis with shortest norm three gives the Gram matrix
\[
                   \begin{pmatrix}3&\lambda\\-\lambda&5\end{pmatrix}
\]
up to units: the off-diagonal entry has norm at most three, and zero would give a vector of norm four. Thus use the model
\[
   B'=\{(d,2e): d=\lambda l-e,\quad l,e\in O\}
\]
in orthonormal coordinates. The functional $\phi$ does not vanish on $(\lambda,0)$. Otherwise its kernel in $B'$ would have every norm zero modulo three. But $h^\perp\cap K$ contains vectors of unit norm locally at $\lambda$, by the coefficient $b_0$ of §3 being a unit there: the orthogonality relation on $(a,b,c)$ is $\bar a_0 a-\bar b_0 b-\lambda\bar c_0 c=0$ and allows $a$ a unit. After multiplying both coordinates by a sign and the first by an appropriate cube root we have $\phi(y)=l\bmod\lambda$. Indeed rotation of the first coordinate changes $l$ into $\zeta l+(1-\zeta)e/\lambda$.

Consider a different high center represented by $h'$ with overlapping ball. Its assigned axis must be the same by the opposite-axis distance bound $12^2>11.3^2$. Write
\[
       h'=\sigma h+(36/\lambda)x,\qquad
       \sigma\in O,\quad N(\sigma)\equiv1\bmod36,\quad x\in K .
\]
To see this, use the basis vector $u_0=(\lambda/36)(w_i+s h)$ of fano-picard-exchange §4. All pairings on its rank-two eigensublattice are divisible by $\lambda$, so $H_K(u_0,u_0)=(1-N(s))/12$ is a multiple of three (the form here is that of the ambient unimodular lattice). Thus $N(s)\equiv1\bmod36$, and similarly for the second vector. Subtract the two $u_0$'s to obtain the displayed formula using $s'$ invertible modulo $36/\lambda$.

Put $x=y+\tau h/\lambda$ and $\kappa=\sigma-12\tau$. Then
\[
       h'=\kappa h+(36/\lambda)y,\qquad
       N(\kappa)=1+12m,\quad m=\|y\|^2,\qquad
       m+\operatorname{Tr}(\bar\kappa\tau)=0\bmod3.
\]
The last relation follows by expanding $N(\sigma)$. The squared half-distance cosine is $N(\kappa)$, hence $1\le m\le10$. In the model of $B'$ the only possibilities are:

* $m=5$, $N(\kappa)=61$, with $d=-\zeta^i e$, $i=\pm1$, $N(e)=1$.
* $m=8$, $N(\kappa)=97$, with $d=2\zeta^i e$, $i=\pm1$, $N(e)=1$.
* $m=9$, $N(\kappa)=109$, with $d$ three times a unit, $e=0$.

Indeed $m=N(d)+4N(e)$, and $d+e$ is divisible by $\lambda$. If $e=0$, the only extra candidate is $m=3$, with $l$ a unit, excluded by the trace relation and $\kappa$ a unit at $\lambda$. For $e$ a unit, $N(d)\le6$ and $d$ is a unit modulo $\lambda$. Thus $N(d)=1,4$. The case $i=0$ gives $l=0\bmod\lambda$, excluded by the trace relation. Larger norms for $e$ exceed the bound.

In the ball coordinates based at $h$, let $n$ denote the unit direction of such an $h'$. Its complex line is that of $y$ and its phase varies as that of $y/\kappa$. For $m=5,8$ there are two lines per case. On either line there are at most six directions, in two triples under multiplication by $\zeta$. Indeed one can take $\kappa$ to be respectively $9+4\zeta,11+3\zeta$ or their conjugates, up to a common unit scaling of $h'$, by unique factorization at the split primes 61 and 97. Then $\tau\bmod\lambda$ is fixed by the trace relation, so three choices of $e$ remain per representative. For $m=9$ there is just one line with at most twelve directions, in two sixth-root orbits, using $12+5\zeta$ and its conjugate at 109. We can insert all listed directions when taking upper bounds for angular losses.

## 5. Counting the overlaps

On a shell $2|z|^2/(1-|z|^2)=t\le Q$ in the ball at $h$ put $r_t=\sqrt{t/(t+2)}$ and $Y=\langle n,z/r_t\rangle$ for a unit direction $n$. For $N=N(\kappa)$ the cap cut out by this direction is
\[
        \left|r_t Y-a_N\right|^2 < k_N^2(1-r_t^2),\qquad
             a_N^2=\frac{N}{N-1},\quad k_N^2=\frac{Q+2}{2(N-1)} .
\]
This is the ordinary ball distance formula with $h'$ as center. Write $\beta_N,\nu_N$ for the half-angle and the harmonic measure on the cutting circle as in fano-shallow-21 §3. On the full range we have
\[
        \beta_{61}<.094,\qquad \beta_{97}<.051,\qquad
        \beta_{109}<.038                                             \tag{6}
\]
in radians. Each cap requires
\[
      \Re Y>\frac{a_N-k_N\sqrt{1-r_t^2}}{r_t}
             \ge \frac{\sqrt N-1}{\sqrt{N-1}\,r_Q}>.960 .
\]
The function in the middle is decreasing up to $r_Q$ since $k_N<a_N\sqrt{1-r_Q^2}$. This also means (6) controls the arguments of all nonzero projections in a cap: the center of the cutting circle has squared distance minus squared radius greater than one on the normalized disk (or verify $a_N^2-k_N^2(1-r_t^2)>r_t^2$). Thus the extreme argument in the cap occurs on the unit circle.

No two such caps overlap. On distinct complex lines the absolute inner products are bounded by $\sqrt{7/10}$ from the listed coordinates, whereas simultaneous real projections above $.960$ would require real inner product greater than $2\cdot.960^2-1=.8432$. On the same line compare phases. For 61 and 97 the two triples differ by twice the argument of the indicated generator up to $2\pi/3$ since the conjugates have the same residue at $\lambda$; for 109 use the argument modulo $\pi/3$. The least gaps within a line are respectively greater than $.90,.52,.18$ radians, directly from those generators. These exceed the doubled half-angles. This proves multiplicity at most two for the high-center balls. Assign a ball full area where it is alone and half on overlaps.

For $N=61,97$, on each of its two lines take the harmonic measure of the union of the six cap arcs, evaluated at the corresponding complex projection onto that line. For $N=109$ use all twelve arcs of its one line. Denote the sum over the lines of a given $N$ by $V_N$. Use
\[
                    \phi_t=1-\sum_N \frac{V_N}{2\nu_N}.
\]
For an empty cap use $V_N=0,\nu_N=1$. This is at most one, and at most one half on overlaps. At the center it is at least
\[
                      1-\frac{6}{\pi}\sum_N\frac{\beta_N}{\nu_N}.
\]
To bound negative values away from the center put
\[
 B_j(\beta,r)=\frac2\pi\arctan\left(
               \frac{1+r^j}{1-r^j}\tan(j\beta)\right)
\]
for $0\le r<1$, with value one at $r=1$ for positive $\beta$, and always zero at $\beta=0$. On one line with two $j$-fold orbits the measure is at most $B_j(\beta,r)$ for projections of modulus at most $r$. Indeed quotient the disk by the $j$th powers and use the Poisson kernel on two arcs of total length at most $4j\beta$, maximized by a centered interval of that length. The two distinct lines for $N=61$ have absolute inner product $\sqrt{13}/5$, and for $97$ it is $1/2$. Thus at least one of the two projections of a vector of length $r$ has modulus at most $.928r$ or $.867r$ respectively, by the largest eigenvalue of the sum of the two orthogonal projections. We obtain
\[
 V_{61}\le B_3(\beta_{61},r)+B_3(\beta_{61},.928r),\qquad
 V_{97}\le B_3(\beta_{97},r)+B_3(\beta_{97},.867r),\qquad
 V_{109}\le B_6(\beta_{109},r).
\]

## 6. Numerical certificate and conclusion

Here are the numerical tests needed to apply the shell integration argument in fano-shallow-21 §3. They use only the inscribed-angle formulas, not the positions of the directions beyond the list in §4.

* On $0\le t\le4$ all caps are empty. On $0\le t\le Q$,
\[
       \int_0^Q\left(1-\frac6\pi
                    \sum_N\frac{\beta_N(t)}{\nu_N(t)}\right)\,dt>8.81 .
\]
* Let $4\le i\le10$ be integral. For $i\le q\le\min(i+1,Q)$ the upper bounds for the integrals
\[
        \int_q^Q\max\left(0,\sum_N
             \frac{V_N(t,r_q/r_t)}{2\nu_N(t)}-1\right)dt
\]
using the upper bounds of §5 are respectively
\[
              1.310,\quad1.967,\quad2.618,\quad3.079,
                   \quad2.972,\quad1.996,\quad.477 .
\]
These are strictly below $i/2$. For $q<4$ use the first upper bound together with the interval up to four on which the test is one.

For reproducibility, the accompanying file fano-shallow-12.py checks these bounds by directed fixed-point interval arithmetic with integer operations. The intervals have length $1/10$. For $\nu$ use the right endpoint, since
\[
    \cos((1-\nu)\pi)=\frac{2(a_N^2-k_N^2)+(a_N^2-1)t}
                              {2 k_N\sqrt{2t}}
\]
decreases on this range. For $\beta$ clip the critical point $r_t^2=(a_N^2-k_N^2)/(1+k_N^2)$ to the interval. For the noncentral tests use the argument $\min(1,r_{i+1}/r_{\rm left})$ throughout the interval. The script takes upward bounds on angles by bisection against the cosine Taylor polynomial with error bracket. Its output gives the central lower bound 8.815 and the displayed seven upper bounds, with rounding outward to thousandths.

The measure argument now applies with $w=1/2$ even though the high-center balls are not disjoint. Use the lifted inverse images of each ball, that is, the fiber products of the covering curve with the marked individual ball charts. Closed smaller radii are compact there, by local finiteness and proper discontinuity, and stay away from the cusp ends. On a torsion-free level the stabilizers of the centers are trivial; all statements about compactness also follow by taking closures inside a slightly larger ball chart. The area fractions sum to at most one by the multiplicity bound. At a noncentral point at shell $q$ the remaining half of the first area term $q\,dd^c\log|z|^2$ covers the whole possible negative integral just bounded. At a center the test integral exceeds 8.81. This proves (4), completing the area argument.

## 7. Scope

This argument requires the principalization and the stated list of peripheral alternatives. It does not address the case $M=9$ or claim an arithmetic descent to the ordered model. The estimates are applied to the complex curve after the bounded marking under study, with the possible ordering double cover used only in §1. The strict slack in (1)–(4) depends on counting the factor at the two different cusp types separately.

