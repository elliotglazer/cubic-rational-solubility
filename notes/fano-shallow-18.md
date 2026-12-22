# A toric and angular estimate for M=54, both signs

Proof, 22 December 2026. Use the hypotheses and peripheral classification of fano-picard-exchange §§1–3 for $d=3,c=2$, and the full elementary divisor and distance estimates of fano-shallow-large §1. In particular $K$ has elementary ideals $1,A=18,M=54$. The conclusion is strict genus greater than one and bounded area for fixed genus, provided the period curve lies in no rational mirror. No principalization or Picard model is needed.

## 1. Neighborhoods and charges

Normalize to holomorphic sectional curvature $-1$ as usual. We use three types of finite-order charges.

* For each norm-two mirror $M_0=m^\perp$ use a tube of charge $p=2.07$, meaning a tube of radius $R_M=\operatorname{arcosh}(1+p)$.
* At a negative unit center $v$ there is a splitting
\[
                  K=Ov\perp Ob\perp Oc,\qquad H=(-1,18,54).
\]
Indeed the argument of fano-shallow-21 §1, dividing the binary lattice by $A=18$, gives the same short norm class $-2$ modulo three and the same determinant three. Use the auxiliary geodesic $G=c^\perp$ through this center. Its normal is intrinsic, being perpendicular to the unique shortest line in the complement. Use these geodesics over all unit vectors, with tube charge $q=.95$ and radius $R_G=\operatorname{arcosh}(1+q)$. At the unit centers themselves use further point adjustments of total charge $P=5.001$, writing $R=\operatorname{arcosh}(1+P)$.
* At each high center $h$, of norm $-54$, which is on a mirror $M_0$, use a point adjustment of cost $P$ normal to the mirror and $P/4$ along it, as specified below. High centers off mirrors are handled separately in §4.
* For each primitive cusp use the horoball parameter $D=6.30>2\pi$ in fano-picard-angle §3.

The standard local potential on the ball is $-2\log(1-x-y)$ with squared moduli $x,y$ of the two coordinates. Use the toric adjustment given by restricting the moment variables $s,t$ dual to $\log x,\log y$ as in fano-picard-toric §2. At orthogonal tube intersections take both separate lower bounds, normal to the tubes. If there is just one tube normal to the first coordinate, its constraint is $s\ge b_0$, where $b_0$ is its charge. At a unit center add $s+t\ge P$ to $s\ge q$, in coordinates with $G$ normal to the first coordinate. At an incident high center add $s+4t\ge P$ to $s\ge p$, in coordinates with $M_0$ normal to the first coordinate. The finite-order costs at the first kind of center are thus at least $P$ upstairs. At incident high centers of order three the charge is at least
\[
                        P/4+3p/4>2.
\]
At order six the two parameter orders are $(1,4)$ or $(5,2)$ modulo six, in normal, tangent order, since the cube of monodromy is reflection and the square is scalar rotation. Thus the charge is at least $P$ in the first case and $5p>5$ in the second. Pure mirror penalties are covered by $p>1$. These statements follow by taking the minimum of $is+jt$ for coordinate orders $i,j$ as in fano-shallow-21 §2.

The following bounds on the supports of the *additional* adjustments will be useful. On an intersection of orthogonal geodesics the adjustment adding the second constraint $t\ge b'$ after $s\ge b$ is supported where projection onto the first geodesic has distance from the crossing at most
\[
        R(b,b'):=\operatorname{arcosh}(1+2b'/(2+b)).
\]
Indeed for given $s$ the optimum in $t$ is $(2+s)y/(1-y)$, and the projection keeps the second coordinate. Similarly, the additional point corrections are inside their radius-$R$ balls and the distances to the projections along the incident geodesics are at most
\[
            R_U=R(q,P-q),\qquad R_H=R(p,(P-p)/4)
\]
respectively. Indeed the initial unconstrained optimum is $(2x,2y)/(1-x-y)$, and imposing the tube constraint can only increase both moment coordinates. At a high center one has in addition
\[
                     2(x+4y)\le P(1-x-y).                      \tag{1}
\]
All these estimates apply also to the closures of the indicated supports. Thus we can use the toric formulas in separate charts if the designated extra adjustments miss every other correction except that for the corresponding individual tube.

## 2. Separation away from centers off mirrors

We give details since a few close pairs use the projected radii essentially. We use the distance formulas of fano-picard-exchange §4. The notation $N$ for the norm of an Eisenstein integer means its squared modulus.

First consider geodesics. Two distinct ordinary mirrors have squared pairing $4\bmod18$ greater than four, the latter by the no-isotropic-perpendicular argument. The values $22,40,58$ are not norms (use inert primes), leaving at least 76. Hence their distance is at least $2\operatorname{arcosh}\sqrt{19}>2R_M$ and in fact exceeds $R_M+R$. For two distinct auxiliary geodesics use the unit frame of the first. The other normal has coordinates $(54a,3b',c')$ by divisibility, with $N(c')=1+54N(a)-3N(b')$. Equality to one would give an isotropic line in $\operatorname{diag}(-1,18)$, impossible at two. The value four would give $N(b')=18N(a)-1$, impossible modulo three. Thus the squared normalized pairing is at least seven, giving strict separation. For a mirror and an auxiliary geodesic the squared normalized pairing is either zero or at least 27, also sufficient.

For cusp pairings use divisibility by 18 and that 18 is not itself a norm. Two cusp vectors have squared pairing at least $9\cdot18$. The horoballs are disjoint, and they miss mirrors and auxiliary tubes by
\[
      D e^{R_M}<\sqrt3\cdot36,\qquad D e^{R_G}<2\sqrt3\cdot54 .
\]
They miss all unit balls by $D e^R<2\sqrt3\cdot36$. For a high center $h$ on a mirror with normal $m$, the squared normalized pairing $L=|H(h,f)|^2/54$ with a primitive isotropic $f$ is a positive multiple of 18. We claim $L\ne18$. Otherwise $|H(m,f)|^2/2$ is at least 18 by nonorthogonality, and at most $L$ by the positive complement. Thus $f$ belongs to the span of $h,m$. The coefficient of $h$ has modulus $1/\sqrt3$ and lies in $\lambda^{-1}O$ by divisibility of $h$; the coefficient of $m$ lies in $\frac12 O$, so is integral at $\lambda$. This contradicts primitivity of $h$. Hence such horoballs miss also the corresponding high balls.

Two unit centers have squared half-distance cosine $1+18n$, with positive integral $n$. Values from $n\ge2$ suffice for full ball separation. At $n=1$ they lie on the same $G$ by the splitting, since the third coordinate is zero, and the complement to $c$ at the second center then has a positive line of norm 18. Use $R_U<\operatorname{arcosh}\sqrt{19}$. A nonincident auxiliary tube misses a unit ball since its squared half-distance sine from the unit center is at least 54. For a unit center and an ordinary mirror, the squared pairing is $-2\bmod18$, thus either 16 or at least 52. At least 52 suffices by $2\operatorname{arsinh}\sqrt{26}>R+R_M$. If it is 16, the mirror normal has zero third coordinate in the unit frame, so $M_0$ is orthogonal to $G$. Along $G$ we have
\[
         R_U+R(q,p)<2\operatorname{arsinh}\sqrt8 .              \tag{2}
\]
Consequently the additional point correction at the unit misses the region where imposing $M_0$ on top of $G$ makes a difference.

For a high center on a mirror, that mirror is unique and the correction misses every other ordinary mirror tube by their separation. Two such centers on the same mirror have squared half-distance cosine at least 19 as in fano-picard-exchange §4, so the bound $R_H$ separates the corrections. For distinct incident mirrors use the following improved bound. In the same assigned-axis case, with $N(\kappa)=|H(h,h')|^2/54^2$, the value is one modulo 18. The value 19 is impossible: the squared half-distance sine to the other mirror would be at least 18 by mirror separation, at most 18 by the center distance, and would have the form $9 N(e)$ by divisibility, impossible since two is inert. Hence the value is at least 37, sufficient for full balls. Opposite assigned axes give an even larger bound.

Consider now a high center on a mirror and an auxiliary geodesic. The squared half-distance sine to the geodesic is a nonzero norm $N(c_0)$: in a unit frame the center has coordinates
\[
                     h=(18\lambda a,\lambda b_0,c_0),\qquad
                  N(b_0)+N(c_0)=18N(a)-1 .                      \tag{3}
\]
Both latter norms are one modulo three. If the geodesics are not orthogonal the center is separated from the tube by the bound 27 on their squared normalized pairing. Otherwise projection along $M_0$ gives
\[
            R_H+R(p,q)<2\operatorname{arsinh}1,                 \tag{4}
\]
as needed. To check the close inequalities (2) and (4), their respective margins are greater than $.006$ and $.005$.

## 3. One remaining configuration of two point charges

Consider a high center $h$ on the ordinary mirror $M_0$ and a unit center $v$. The squared half-distance cosine is $18N(a)$ by (3). Only $N(a)=1$ requires checking. Then $|H(v,m)|^2$ is at most $2(18-1)=34$ since $m\perp h$, so is 16 as in §2. Thus $m=(e,e',0)$ in the unit frame with $N(e)=16,N(e')=1$. The equality $m\perp h$ gives $N(b_0)=16,N(c_0)=1$.

We can now use orthonormal ball coordinates at $M_0\cap G$, normal first to $M_0$ and second to $G$. Let $x,y$ denote here the two absolute values, not squared moduli. The center vectors after unit normalization are
\[
                     (3,\sqrt8,0),\qquad(\sqrt2,0,1)
\]
after suitable phases. By projection to $M_0$ the support of the high correction has
\[
               y\ge \tanh((2\operatorname{arsinh}1-R_H)/2)>.4372 .
\]
Write $L_0=1-x^2-y^2$. If both corrections were active then, using the full unit ball and (1) at $h$, respectively,
\[
             (3-\sqrt8x)^2\le 3.5005L_0,\qquad
          x^2+4(1-\sqrt2y)^2\le 2.5005L_0 .
\]
For the second inequality one uses the positive directions $(0,1,0)$ and $(1,0,\sqrt2)$ at $h$. Add half the second inequality to the first, minimize the quadratic in $x$, and note that the remaining quadratic in $y$ increases for $y\ge.4372$. At $.4372$ the minimum difference of left and right sides already exceeds $.015$. This excludes the overlap.

At this point the local toric adjustments glue as prescribed in §1. Apply them on the base after a torsion-free level, using invariance and local finiteness under the lattice group. The corrected curvature is positive and agrees with the original off the union of these adjustments. Its atoms at the indicated finite and cusp ends contribute the charges above. This is the usual potential argument of fano-picard-toric and fano-picard-angle, including that at the cusp the correction has logarithmic coefficient giving at least $D/(2\pi)>1$ per unit central translation, and that finite radii stay away from the cusp ends.

## 4. The remaining high centers

A high center $h$ not on an ordinary mirror has order-three penalty only. Around it use an unadjusted test ball of radius $R_*=\operatorname{arcosh}(3.25)$; we will use area outside all previous adjustments. Such test balls are mutually disjoint by the squared half-distance cosine bound 19. They miss every ordinary mirror tube since
\[
                R_*+R_M<2\operatorname{arsinh}3
\]
and the squared half-distance sine is a positive multiple of nine. They miss all the previous high-center adjustments by the projection lattice calculation below.

**Improved pair distance, valid for any two high centers.** Project $K$ onto the positive plane perpendicular to $h$, obtaining a lattice $B'$ there. Its pairings agree with those on $K$ modulo 18 by divisibility, and in particular it has no vectors of norm one by the residual norm of $K$ modulo three. If the assigned axes coincide then
\[
               h'=\sigma h+(54/\lambda)x,\qquad x\in K
\]
for some $\sigma\in O$. Indeed the mixed integral lifts $(\lambda/54)(w_i+s h)$ and $(\lambda/54)(w_i+s'h')$ from fano-picard-exchange §4 have coefficients $s,s'$ invertible modulo $54/\lambda$, so subtract and use an inverse of $s'$ there. Projection onto the positive plane now gives squared half-distance cosine $1+18\|\mathrm{proj}(x)\|^2\ge37$. For the opposite axes use the previous larger bound. This also supplies a uniform alternative to the pair distance arguments of §2.

Cusp neighborhoods miss the test balls by $D e^{R_*}<2\sqrt3\cdot18$. If there is no auxiliary geodesic at squared half-distance sine four from $h$, reduce the test radius to $\operatorname{arcosh}(3.001)$ and it misses all earlier adjustments. Indeed if the squared half-distance sine (3) equals one, the norm-two vector $(\bar b_0,\bar a,0)$ is perpendicular to $h$, impossible here. Seven or more suffices for separation from the auxiliary tubes. Also
\[
              R+\operatorname{arcosh}(3.001)
                            <2\operatorname{arcosh}\sqrt{18}.
\]
Thus in this case area gives a charge $2.001$ as desired.

Otherwise use the entire test ball of radius $R_*$. It can meet only the following adjustments:

* auxiliary tubes at squared half-distance sine four,
* unit balls at squared half-distance cosine 18.

In fact $2\operatorname{arsinh}\sqrt7>R_*+R_G$. We claim there are at most three and twelve of these, respectively. To see this, put $h$ in the frame (3) of one such geodesic. After an integral isometry we may take
\[
                       a=1,\quad b_0=4+\zeta,\quad c_0=2 .
\]
Here is the transitivity argument on the first two coordinates. We have $N(b_0)=18N(a)-5$. The orthogonal vectors $(18a,b_0)$ and $(\bar b_0,\bar a)$ have norms $-90$ and five and determinant five. Both are primitive since the common coordinate divisor would have norm dividing five, and five is inert. For the first vector note also that $b_0$ is a unit at two and three. Their lattice has index ideal five in $O^2$. The gluing subgroup in its division by five, over $\mathbf F_{25}$, is a line necessarily of the form $(1,\sigma)$ by primitivity, with $N(\sigma)=18\bmod5$ by integrality. The six units of $O$ biject to the norm-one group in that field, so by multiplying the second vector by a unit one can match this subgroup for any other such pair. This extends the isometry to the whole lattice; $c_0$ can be adjusted separately by a unit.

Here are reproducible finite counts in that frame. Use the norm $a^2-ab+b^2$ on $a+b\zeta$ and pairing $(-1,18,54)$, linear in the second slot. Let $W(n)$ denote all Eisenstein integers of norm at most $n$, obtained by running both integral coordinates from $-\lceil2\sqrt{n/3}\rceil$ to $\lceil2\sqrt{n/3}\rceil$ and testing the norm.
~~~~
U = 0
for j in W(72), k in W(24):
    e = 1 + conjugate(b0)*j + lambda*conjugate(c0)*k
    if N(e) == 1 + 18*N(j) + 54*N(k): U += 1
G = 0
for i in W(5), j in W(90), k in W(271):
    if 1+54*N(i) != 3*N(j)+N(k): continue
    if pairing((54*i,3*j,k),h) == 108: G += 1
assert U == 12 and G == 3
~~~~
For the unit count scale by a unit to set the pairing with $h$ to the value giving the first formula. Its pairing with the frame's unit center has absolute value at most $18+17=35$ by projecting at $h$, giving the bounds. For the second count the normal has divisibility 54 and we can set the pairing to 108 because its quotient by 54 has norm four. Its squared pairing with the frame's unit center, divided by 54, is at most $(2\sqrt{18}+\sqrt{5\cdot17})^2$, so $54N(i)$ is at most this number. The remaining bounds follow by the norm identity.

## 5. Shell tests, with a nonnegative truncation

Use ball coordinates $z$ centered at $h$ and write $r=|z|$, $t=2r^2/(1-r^2)$. We may charge all area in the test ball outside the caps from §4. On a shell, with $Y$ complex orthogonal projection of $z/r$ onto the appropriate unit direction, the caps have the form
\[
 |r Y-a_0|^2<k^2(1-r^2),\qquad
  (a_0^2,k^2)=\left(\frac45,\frac{.95}{10}\right),\quad
       \left(\frac{18}{17},\frac{7.001}{34}\right)
\]
respectively. These follow from the normalized pairings with a positive unit normal and with a negative unit vector. The cutting circle in the $Y$-disk meets the boundary whenever the cap is nonempty. Put $l=k\sqrt{1-r^2}$, let $\beta$ be the half-angle of its intercepted arc and $\nu$ the harmonic measure of that arc on the interior cutting circle:
\[
 \cos\beta=\frac{a_0^2+r^2-l^2}{2a_0r},\qquad
 \cos((1-\nu)\pi)=\frac{a_0^2-r^2-l^2}{2rl}.
\]
This follows by the inscribed-angle formula. Let $\Omega$ be harmonic measure of the arc as a function of $Y$; thus $\Omega\ge\nu$ inside the cap. For the empty cap take $\Omega=\beta=0,\nu=1$. The following table gives upper bounds on $1000\beta/(\pi\nu)$ in the two cases at the successive right endpoints. Both ratios are increasing in this range by the displayed cosine formulas, and are zero through $t=1.55$.
~~~~
1.60    14   0
1.65    24   0
1.70    31   0
1.75    37   0
1.80    42   0
1.85    46   0
1.90    50   0
1.95    53   0
2.00    56   0
2.05    59  12
2.10    61  19
2.15    64  25
2.20    66  29
2.25    68  32
~~~~
For example, the table can be checked by bisection for both angles on $[0,1]$ against the cosine Taylor sum through degree fourteen with error at most $1/16!$, bracketing the square roots to $10^{-12}$ and using $3.1415926535<\pi<3.1415926536$.

Use on the ball interior to each shell
\[
                       \phi_t=\max(0,1-\sum\Omega/\nu)
\]
where $Y$ uses the fixed shell radius to divide $z$. This is nonnegative subharmonic on the lifted period curve, and at most one on the shell, zero on caps. In the notation of fano-shallow-21 §3, Green's identity becomes the inequality
\[
  \int_{2|z|^2/(1-|z|^2)=t}\phi_t\,d^c\log |z|^2
   \ \ge\ \int_{2|z|^2/(1-|z|^2)<t}\phi_t\,dd^c\log |z|^2 .
\]
Indeed the extra term integrates the positive measure $dd^c\phi_t$ against $\log(r^2/|z|^2)\ge0$. One can use a smooth convex approximation to the maximum and replace $Y$ by $(1-\epsilon)Y$ first, then pass to the limit as in that note. The exceptional boundary directions have shell measure zero by the no-rational-mirror assumption. The same compactness argument there applies on the torsion-free cover with chart balls marked individually.

The original curvature is
\[
       t\,dd^c\log|z|^2+dt\wedge d^c\log|z|^2.
\]
Thus integrating the boundary inequality and retaining only the atoms at center hits on the right gives, in normalized area, a charge per hit at least
\[
        2.25-.05\sum_{\rm rows}
                 (3\cdot {\rm column}_2+12\cdot {\rm column}_3)/1000>2.07 .
\]
The nonnegative truncation is useful because no allowance for negative shell terms inside previously used regions is necessary. Test balls are disjoint, so their charged area lies in the part of the preceding corrected curvature not assigned to the old atoms. This finishes the required strict order-three charge. Together with §§1–3 all peripheral penalties have been beaten by a uniform positive margin, proving the genus and bounded area assertions.

