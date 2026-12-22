# Both signs at A = 21 by a Poisson estimate

Calculation, 22 December 2026. Refer to fano-shallow-large §§1–2 for the peripheral hypotheses in depth two, fano-picard-exchange §§1–4 for notation and the centers, fano-picard-toric for the potential, and fano-picard-angle §§2–6 for the area argument. We assume the period curve is contained in no rational positive-vector mirror. We show that the same strict genus and bounded-area conclusions hold for $M=63$ and either sign.

The ordinary toric argument also includes $A=M/3\ge39$. In fano-picard-toric use $\cosh R=6.01,\cosh r=2.01,D_0=6.68$. The inequalities for center/center, mirror/mirror and nonincident center/mirror become $A>6.01^2$, $1+A/4>2.01^2$, $1+A-2>\cosh(R+r)$ respectively, all true for $A\ge39$. The cusp inequalities there have strict margins as well. Thus with this calculation the only $d=2$ Eisenstein norms $c=M/9$ not covered are $1,4$.

## 1. Lattice and first neighborhoods

Take $A=21$, $M=63$. Use the complex hyperbolic metric of holomorphic sectional curvature $-1$. Take cusp neighborhoods with $D=6.60$, mirror tubes with
\[
       \cosh r=1+p,\qquad p=1.05,
\]
balls about the negative unit centers with $\cosh R=6.62$, and balls about the high centers with $\cosh R_h=6.01$. We shall shrink the high-center regions anisotropically. Put $w=.047$. A fraction $1-w$ of a cusp or mirror charge suffices since
\[
               (1-w)D>2\pi,\qquad (1-w)p>1.
\]

If a negative unit center $v$ occurs, the mixed lattice is
\[
              K=O v\perp O b\perp O c,
                \qquad H=\operatorname{diag}(-1,21,63).
\]
Indeed the complement divided by $A$ is positive integral of determinant three. Its unit norm class modulo three is $+1$. To see this, the homogeneous lattice over three has orthogonal basis $(w_1-w_2)/\lambda,w_1+w_2$ with norms $2A,2M$. The anti-isometry of discriminants gives a lift $x/A$ in the dual of the complement with $H(x,x)/A\equiv -2\bmod3$. The form modulo three has rank one. A shortest vector of this divided lattice has norm at most two. For a primitive shortest vector of norm $m$, complete it to a basis and reduce the other vector to have squared pairing at most $m^2/3$ using the Eisenstein covering radius. Thus $3\ge2m^2/3$. Norm two is excluded by the residue, so the lattice splits as asserted.

Unit balls are mutually disjoint. In fact the squared half-distance cosine from $v$ to another unit center is $1+21 n$, $n$ a positive integer represented by $(1,3)$ over $O$. Value 22 is not an Eisenstein norm and $n=2$ is not represented. This gives at least 64. For high versus high use the squared half-distance cosines, integers congruent to one modulo $21$ on the same assigned axis and squared norms of multiples of $21$ on distinct axes. Distinct centers therefore give at least 43. Distinct mirror tubes are disjoint by squared half-distance cosine at least $25/4$. The cusp horoballs are disjoint and miss the mirror tubes by $D^2<3\cdot3\cdot21$ and $D e^r<\sqrt3\cdot21$.

## 2. The high centers

A high center off all mirrors has local order three at most and needs only the smaller ball of hyperbolic cosine $3.01$. This ball misses all the other neighborhoods apart from its own larger ball. Indeed the unit/high distance is at least $2\operatorname{arcosh}\sqrt{21}$, the mirror/high distance at least $2\operatorname{arsinh}\sqrt{21/2}$ and $D\exp(\operatorname{arcosh}3.01)<2\sqrt3\cdot21$.

Suppose a high center $h$ is on the mirror with normal $m$. The mirror is unique. Use orthonormal ball coordinates $z_1,z_2$ based at $h$, so its equation is $z_1=0$, and put $a=|z_1|^2,b'=|z_2|^2$. In the moment expression for the potential $-2\log(1-a-b')$ of fano-picard-toric §2, call the dual variables $s,t$. Use the mirror correction $s\ge p$, with the further constraint
\[
                 s+4t\ \ge P,\qquad P=5.01.                      \tag{1}
\]
Blend this system with weight $1-w$ and the system with just (1) with weight $w$. Away from adjustments at high centers the mirror tube therefore uses only $1-w$ of the original area. It leaves $w$ of the original, pointwise available for the unit balls.

The adjustment (1) in either system is supported in
\[
                (P+2)a+(P+8)b'\le P.                            \tag{2}
\]
Indeed for the unconstrained maximum $s=2a/(1-a-b'),t=2b'/(1-a-b')$ and imposing $s\ge p$ can only increase each coordinate. At a high center, if the orders of the two coordinates on a lifted disk are $i,j$, the atom divided by $2\pi$ is bounded below by the blended minima of $is+jt$ on the two indicated regions. This follows by the local logarithmic bound from the support function, or directly since each term on $s+t=L$ is bounded above by $-(is+jt)\log(1/|z|^2)+O(L+\log(2+L))$ in a local curve parameter $z$. Large $L$ do not enter the maximum near zero. If a coordinate is identically zero use the respective infinite-order convention. The case $z_1\equiv0$ was excluded.

For order three we can use $i,j\ge1$ and the blended lower bound
\[
                 P/4+(1-w)3p/4>2.
\]
For order six the cube is reflection in the given mirror and the square is a scalar rotation on the tangent plane. Therefore the two exponents modulo six are $(1,4)$ or $(5,2)$ in the order normal, tangent. In the first case both systems charge at least $P$. In the second case the blended charge is at least $P/2+(1-w)9p/2>5$. At an order-two end only the mirror charge is needed. As in fano-picard-toric, compactly supported potential adjustments give a lower bound on total area by the atoms. Equivalently, first apply the blended correction to the weighted inputs consisting of $1-w$ of the original area in mirror tubes away from (2), and full area elsewhere, leaving the indicated $w$ of area unchanged. The actual blended positive curvature outside (2) is the adjusted part plus $w$ times original curvature.

To check disjointness of (2) from every neighborhood apart from its own tube, the only cases not settled by distances are as follows.
* A unit center with squared half-distance cosine $21$.
* A cusp with $|H(f,h)|^2/M=21$ for the primitive vector representing $h$.
* A nonincident mirror with $|H(m',h)|^2/M=21$.

Indeed a larger value in each case is at least $42$ by divisibility, and the spherical distance or Busemann estimate then suffices even on the whole high-center ball. Normalize the three respective test vectors $v,f,m'$ by $1,1,1/\sqrt2$. The squared absolute values of their coordinates in the ball frame of $h$ are, in order (negative, normal, tangent),
\[
         (21,9.5,10.5),\qquad (21,10.5,10.5),\qquad
         (10.5,6.25,5.25).
\]
Indeed the normal square is respectively $|H(v,m)|^2/2$, $|H(f,m)|^2/2$, $|H(m',m)|^2/4$. In the first row the unscaled squared pairing is $-2\bmod21$ and at most 40, and 40 is not a norm. In the second it is a positive multiple of 21 at most 42, and 42 is not a norm. In the last it is $4\bmod21$, greater than four and at most 46, and 46 is not a norm.

Call a row $(L,U,V)$. For respective $D'=3.81,2,.53$ we have
\[
       (1+.12P)\left(\frac U{1+.12(P+2)}
             +\frac V{1+.12(P+8)}+D'\right)< L.
\]
Thus $\sqrt{Ua}+\sqrt{V b'}+\sqrt{D'(1-a-b')}<\sqrt L$ by Cauchy on (2). The normalized squared pairing at every point there exceeds $D'$. The thresholds for the unit ball, cusp and tube are respectively $3.81$, $6.60/(2\sqrt3)$, $.525$, as required.

## 3. The unit-center angular estimate

Use coordinates $v+z_1 b/\sqrt{21}+z_2 c/\sqrt{63}$ at $v$ in the splitting of §1. The only possible overlaps of the unit ball with the other adjusted regions are now mirror tubes and horoballs. The charge still available is fraction $w$ there and one elsewhere. The only overlapping mirrors and cusps have primitive vectors $av+b$ up to a unit, with $|a|^2=19,21$ respectively. Indeed a nonzero third component or a second component of norm greater than one gives squared pairing at least $61$ with $v$, enough for separation. There are twelve values of $a$ in either case by Eisenstein factorization, also directly by enumeration.

Put $x=|z_1|^2+|z_2|^2$, $q=2x/(1-x)$. On a shell $q=t\le5.62$ put $r_t=\sqrt{t/(2+t)}$, $Y=z_1/r_t$. Up to independent rotations of the unit disk the two possible kinds of caps are exactly
\[
        |r_t Y-a_0|^2<k^2(1-r_t^2),\qquad
       (a_0^2,k^2)=(19/21,p/21),\ (1,D/(42\sqrt3)).
\]
Use $q_0=4.20$. No cap intersects $q\le q_0$. For larger $t$ write $\beta$ for the angular half-length of the intercepted arc on the unit circle, and $\nu$ for the harmonic measure of that arc seen from a point on the cutting circle inside the disk. By the inscribed-angle formula the measure is constant there and greater anywhere inside the cap. Directly, with $r=r_t$ and $l=k\sqrt{1-r^2}$,
\[
      \cos\beta=\frac{a_0^2+r^2-l^2}{2a_0r},\qquad
      \cos((1-\nu)\pi)=\frac{a_0^2-r^2-l^2}{2rl}.
\]
Use $\beta=0,\nu=1$ for a missing cap. The $\beta$ increase and the $\nu$ decrease in the range of interest by these formulas.

Let $\Omega_t$ be the harmonic measure, as a function on the disk, of the union of these at most 24 arcs. Use $h(t)$ a lower bound for both $\nu$, and $u(t)$ an upper bound for $12(\beta_1+\beta_2)/\pi$. On $q=t$ use the harmonic test
\[
              \phi_t=1-\frac{1-w}{h(t)}\Omega_t(Y)
\]
and for $t\le q_0$ use one. It is at most one and at most $w$ on the caps. Throughout $q<t$ it is at least $1-(1-w)/h(t)$; at the center it is at least $1-(1-w)u(t)/h(t)$.

Here is a short numerical certificate. Use the following table on successive intervals with the given right endpoints, starting just above $4.20$. Columns are $t$, $1000h(t)$, $1000u(t)$.
~~~~
4.30   956    68
4.40   924   118
4.50   902   150
4.60   885   235
4.70   871   303
4.80   858   351
4.90   846   388
5.00   836   420
5.10   826   447
5.20   817   470
5.30   809   491
5.40   801   510
5.50   793   527
5.60   786   542
5.62   785   544
~~~~
For instance one may check the $\nu$ by comparing the displayed cosine to the degree-12 Taylor polynomial for $\cos((1-h)\pi)$ with error at most $1/14!$. For the combined half-length use the cosine sum formula and compare to $\cos(\pi u/12)$ with the same error. All compared angles are in $[0,1]$. Squaring or outward interval evaluation with square roots bracketed to $10^{-10}$ and $3.1415926535<\pi<3.1415926536$ suffices. Summing rational numbers in this table gives
\[
 4.20+\int_{4.20}^{5.62}\left(1-\frac{(1-w)u(t)}{h(t)}\right)dt>5.02,
\quad
 \int_{4.20}^{5.62}\max\left(0,\frac{1-w}{h(t)}-1\right)dt
       <.181<w q_0 .
\]

For clarity recall the flux argument. On the torsion-free cover put $\mu=dd^c\log x$. The pulled-back original curvature is
$q\mu+d q\wedge d^c\log x$. On a regular shell $q=t$, Green's identity for $\phi_t$ gives
\[
    \int_{q=t}\phi_t\,d^c\log x=\int_{q<t}\phi_t\,d\mu .
\]
For boundary values of the harmonic measure one may replace $Y$ with $(1-\epsilon)Y$ and take a bounded-convergence limit. Points with $|Y|=1$ on a fixed shell have zero shell measure because the curve does not lie in $z_2=0$. Integrate the identity in $t$. Each atom of $\mu$ from a center hit contributes more than $5.02$ times its mass. Off the center the weighted first curvature term contributes at least $wq$ times $d\mu$. When $q\ge q_0$ this exceeds the entire possible negative contribution just bounded; for $q<q_0$ the first term has full weight and the additional test-one interval supplies $q_0-q$. Therefore the available weighted area is at least $2\pi\cdot5.02$ per lifted hit counted with multiplicity.

Summing on the torsion-free cover now charges strictly more than each possible finite order penalty or cusp penalty, with a uniform positive margin per end. This proves both the genus exclusion and bounded area at fixed genus, by the argument of fano-picard-exchange §5.

