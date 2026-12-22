# C10. Exact signed first dimensions and an initial tangent section

Keep the residual hypotheses and geometric identifications in C26/pair.md, C10/primary.md and C26/induction.md. Write $L$ for the line field after each change of constants, $\chi,\sigma$ for the cyclotomic and ordering signs, $s=\chi\sigma$, and $E_1,B,W$ for the distinguished pure axis, exchanged pair, and normalized mixed surface. We use the signed first systems in C26/simultaneous.md, with the first mark on the left.
$$
\begin{array}{c|cc}
 &\mathcal A&\mathcal B\\\hline
 E_1 &s&\sigma\\
 B&s,\chi&\sigma,1\\
 W&s,1&\sigma,\chi
\end{array}
$$
Let $e_F=\dim\mathcal A_F-\dim\mathcal B_F$ for the respective Selmer groups, using the actual first Kummer conditions. The assertion concerns the **differences**. It does not minimize the individual dimensions.

**Claim.** At every prescribed finite precision of C26/induction.md and also after C10/oneorbit.md one can require
$$
                  (e_{E_1},e_B,e_W)=(1,1,-2).                  \tag{1}
$$
Whenever there is an active pole one can and will keep at least one local copy with nonzero good-axis second reading of the opposite pair correction, including when all active poles are $1\bmod 9$. In the latter case use the active-pole argument for the remaining equation of C26/induction.md §5, as verified in §7 below. At a numerator there is an active pole, since otherwise rational $q$ would have all valuations divisible by three, contrary to the order-108 line action.

The proof changes the first global point used in C10/primary.md. Take a general point $C$ by quadratic projection from the Eckardt point on the auxiliary surface. Use the rational normalization of the tangent section at $C$, and choose the first successful point on **that section** by the degree-nine interpolation. This point already has a rational tangent-section parameter over its field. The node at $C$ need not be rationally split over the global field. In particular no further splitting field for a tangent discriminant is taken. The local choices of this initial construction are important for (1).

## 1. Signed Euler contributions

For a row with residual module $V$ of dimension $g$, write
$$
  d_v=\dim L_v-\dim H^0(k_v,V),\qquad
  c_v=d_v-[v\mid3]\,g[k_v:\mathbf Q_3]/2
$$
at finite places, where $L_v$ is the first Kummer in the left column. On a totally imaginary field the Greenberg–Wiles formula gives
$$
 e=\dim H^0(k,V)-\dim H^0(k,V^*)+\sum_{v\text{ finite}} c_v .   \tag{2}
$$
Indeed the complex terms cancel the subtracted total at three. The initial differences of global invariants in the order $E_1,B,W$ are $0,-1,1$, since both signs remain independent. The local indices on a field containing $\zeta$ have $c_v=0$, by the square $-3$ of the signed map. Away from three unramified conditions have zero index as well.

At a good prime away from three with line Frobenius of order dividing two and scalar valuation prime to three, the Kummer image reads on inertia as exactly the $\chi(\operatorname{Frob})$-eigenspace of Frobenius on $V$. In fact after the degree-at-most-two unramified splitting, scalar inertia fixes precisely first-kernel torsion, and all first readings are supplied by those torsion Kummers. Inertia evaluation is injective there, and descending multiplies its sign by the cyclotomic sign. Thus $d_v$ is the difference of the dimensions of this eigenspace and the invariant subspace. For the only two noncyclotomic signs this gives
$$
\begin{array}{c|rrr}
 (\chi,\sigma)& E_1&B&W\\\hline
 (-,-)&-1&0&-2\\
 (-,+)& 1&2& 0
\end{array}                                                      \tag{3}
$$
Each row will occur exactly once. The remaining total required at three is $(1,0,-1)$.

## 2. Exact values at three

Both signs agree there. In this section $K$ is totally ramified of odd degree $d$ over $\mathbf Q_3$, $K'$ its unramified quadratic, $K''=K(\sqrt3)$, and $M=K'(\zeta)=K''(\zeta)$. Thus $M$ has residue degree two and absolute ramification index $2d$. For either $H=K',K''$ the marked first kernel on $E_1$ is trivial as an action, and so are both coordinates on $W$. The pair $B$ is exchanged by $M/H$. Hence its first index over $H$ equals that of one ordered elliptic curve over $M$, by the induced product and restriction to one coordinate. This gives $c_H(B)=0$.

Use the short model $y^2=x^3+a^2$ over $M$ of paper/mixedpairthree.tex, Lemma mixedpairthree:cube. Denote its Kummer space in $M^\times/M^{\times3}$ by $L_a$ using the tangent function $y+a$. For a signed first **kernel with trivial action** on $H$, the centered index is
$$
                \dim L_a^{-}-1-d,                              \tag{4}
$$
where the minus refers to the ordinary field action of $\operatorname{Gal}(M/H)$. Indeed this ordinary short model has constant kernel, so the target for that isogeny descends with the negative sign. Equivalently the positive Kummer dimension is the index on the opposite twist with no invariant kernel, and the two indices sum to $2d$. The kernel on the indicated sign has dimension one. The numerator and denominator comparisons below use this sign, including on the two central mixed characters. The sign of the map $\lambda$ itself does not affect the index.

For a cube $a$, the occupied grades are the top grade and all internal grades $3d/2<j<3d$ prime to three, by the proof of that lemma. The top is negative and cancels the kernel subtraction in (4). Each full internal grade has dimension two. For $H=K'$ it has sign $(-1)^j$, and for $H=K''$ it splits one of each sign. In particular the cube gives zero centered value over $K''$ and gives $+1$ over $K'$ for $d=3,27$. For $d=3$ the grades are $5,7,8$, and for $d=27$ the interval $41,\ldots,80$ has fourteen odd and thirteen even grades after omitting multiples of three.

**Numerator.** Use the totally ramified degree-nine field in C26/hessian.md §1, enlarged by any totally ramified cubic, giving $d=27$. Use $H=K'$ and scalar $T=1$. The distinguished parameter $1/(2q)$ is a cube over $K$, so (4) gives $+1$. The mixed image over $M$ is the toric line times $M^\times/M^{\times3}$ as in C26/matching.md §2. The two sign spaces in that scalar quotient have the equal dimension $2d+1$ by local units. Thus the local Kummer dimension is $2d+1$ and its rational kernel dimension is two, giving $c_H(W)=-1$. This supplies the whole required triple at a single noncyclotomic completion.

**Denominator.** Use $K=\mathbf Q_3(\pi)$, $\pi^3=3/2$, $d=3$. Use one $K''$ with $T=q$ and two $K'$ with $T=1$. The centered values are
$$
\begin{array}{c|rrr}
 & E_1&B&W\\\hline
 K'',\ T=q&-1&0&-1\\
 K',\ T=1& 1&0& 0
\end{array}                                                       \tag{5}
$$
Here $[q]=[1/2]$ over $K$, and a representative is
$$
            1+\theta=\frac{-1}{2(1-\pi)^3},\qquad
      \theta=\frac{3\pi}{(1-\pi)^2},\qquad
                  \theta/\pi^4\equiv-1\pmod\pi .
$$
The equality follows by subtracting $(1-\pi)^3$ from $1-\pi^3=-1/2$. Thus for either nonzero multiple of this class the exceptional grades of mixedpairthree:cube are $4,5$, each of dimension one, and the other two occupied internal grades are $7,8$, full. Over $K'$ the negative dimensions on those four grades are $0,1,2,0$, giving centered zero. Over $K''$ for $[1/2]$, the grade at four is positive since $2\theta$ is square in $K$. Indeed it arises from the ordinate at $x=-1$. The grade at five is then also positive by anti-invariant perfect pairing on complementary grades. The two full grades give two negative dimensions in total, so the centered value is $-1$.

The distinguished parameter is $T/(2q)$. The mixed calculation uses the central comparison of C26/tworanks.md, last section, with the closer good-coordinate calculation in C26/degrees.md. It applies to either $H$: the field above the two signs is the **same** $M$, the ordered eigencurves descend separately up to a common sign, and the additional sign acts by the same negation of the completed ordinate in the comparison. The trace-one estimate is over $M$, with the same $1/9$ loss and depth one. The kernel comparison there identifies the two central first kernels with the marked mixed kernel over $H$ as well, so both have trivial action for this signed computation. Hence one uses (4) on each of $qT/2,q/(2T)$. At $T=q$ the first is a cube and the second is $1/2$. At $T=1$ they are both noncubes of class $[q/2]$. This gives (5), including the $+1$ on the distinguished cube at $K'$. The claimed total follows.

## 3. The local preliminary center

Use the auxiliary surface
$$
 V:\quad\Im(bY^3-X^3)=0,\qquad
 T=bY^3-X^3,\qquad b=qP,\quad A=(1,0),
$$
of C26/pair.md. Here $X,Y$ are in the quadratic ordering algebra. Use an initial totally imaginary field $k_b$ of degree 56 at a numerator and 14 at a denominator. At three its algebra is
$$
 \begin{array}{c|l}
  \text{numerator}&K\times K\times\mathbf Q_3(\zeta)\\
  \text{denominator}&K\times K\times K\times K\times\mathbf Q_3(\zeta).
 \end{array}
$$
Use one unramified local extension of the full initial degree at each active pole and at each numerator prime other than three. Elsewhere on the finite original set use copies of the ordinary cyclotomic algebra, except for a reserved split probe of C26/hessian.md §6. Include all sufficiently small residue characteristics. Impose disjointness from the prescribed Galois data by a fresh totally ramified prime. These field conditions are compatible by polynomial approximation as in C26/pair.md.

The preliminary quadratic projection is from $A$ along a variable line, giving residual points $C,C'$ with $C'=(-\bar X,Y)$ if $C=(X,Y)$. They have the same Hessian square class $N(XY)$. At every original completion apart from the probe, choose them so this is a nonzero square in each field of the quadratic algebra. We use the following prescriptions.

* At the $K$ factors over three, take the preliminary quadratic **field** $K'$ at the first numerator factor or $K'',K',K'$ at the first three denominator factors, respectively. At the remaining $K$ in each case take the quadratic field $K(\zeta)$. Rescale $Y=Y_0 y$, $bY_0^3=q$, as in C26/hessian.md §2, with $N(Y_0)=1$. This gives $\Im(X^3)=q\Im(y^3)$. At every numerator factor and at the first and last denominator factors take the point near $B_0=(0,1)$ in these coordinates. For the other two denominator factors take it near $A$.

  Explicitly, write the desired quadratic field as $K(\sqrt a)$. Take $X=x\sqrt a+sD$, $y=r+hD$ with $x,s,r,h\in K$, so the equation becomes
  $$
             3ax^2s+D^2s^3=q(3r^2h+D^2h^3).
  $$
  Near $B_0$ take $r=1$, $x\ne0$ small, $s\ne0$ much smaller and solve for small $h$. Near $A$ take $x=1$, $r\ne0$ small, $h\ne0$ much smaller and solve for small $s$. In the latter case the projective point approaches $A$ after scaling. The implicit derivatives are nonzero. In each case $N(X)$ has class $a$ over $K$ and $N(y)$ is a square there. The two conjugate points are exactly the residual points of the projected direction, since their real X-coordinates are $\pm x\sqrt a$ and $sY\ne0$. This remains valid for the ordering extension itself, working over its split ordering algebra after base change. Both local branch discriminants are thus squares. The original scalar has class $[q]$ near $B_0$, trivial in the numerator, and zero near $A$. The local marked lifts and first-division comparisons at those limits are exactly those of C10/primary.md §1 and C26/matching.md §3.
* At $F=\mathbf Q_3(\zeta)$ take two split residual points. In the denominator case use the ordinary near-$B_0$ prescription with $a=1$. In the numerator case take C10/lower.md §3, namely $X=(x,1)$ and $bY^3=(\zeta+x^3/2,-\zeta^2-x^3/2)$. The components of $Y$ may be negative conjugates. Then $N(Y)$ belongs to $\mathbf Q_3^\times$ and has locally fixed square class for small rational $x$. Choose such a nonzero $x$ making $xN(Y)$ a square. Both residual nodes are split. The two local scalars have classes $\pm\psi$ and the discrepancies are those of lower.md §3.
* At a numerator prime away from three with $\psi\ne0$ use $X=(x,1)$, $bY^3=(\zeta+x^3,-\zeta^2)$, over the split ordering algebra with the appropriate ordering. The cube roots exist for small $x$; the two scalars are $\zeta,-\zeta^2+x^3$, nonzero unramified classes. Choose the square class of small nonzero $x$ to split the node as above, now just over the completion itself. If $\psi=0$, take $X=(x,x)$, $bY^3=(1,1)$ with $1\pm x^3$ both nonzero unramified classes by C26/matching.md §4. The residue-field estimate still holds in both larger even degrees prime to three, and $p=2$ cannot occur in this subcase. Now $N(Y)^3=q^{-2}$ is square. Perturb off the exceptional projection directions in either case.
* At an active pole use the construction of §4. At other ordinary places take the two split near-$A$ points of C26/centers.md §2, before taking any further tangent or secant. Their scalar classes are trivial and their Hessians square.
* At the split probe choose $C$ to be the point of C26/hessian.md §6 with $x=-1+\varpi$. The companion $C'$ also has unit scalar. We require just a unit scalar on the tangent sections there, which can be achieved as in §5.

All assertions here are open in local directions. At split branches with an initially exceptional coordinate one perturbs on the smooth surface before taking its direction, as in C26/pair.md. For nonsplit branches the explicit formula above gives the required open sets directly. A globally general center is off the lines, has a nondegenerate node, and its tangent plane meets each of the nine boundary lines transversally away from all their intersections, by C26/hessian.md §5. Consequently its tangent section has a rational normalization by directions at the node. At every completion above where the node was split, directions tending to a branch of this node give third points tending to the chosen local center. Indeed an inflectional direction there has triple intersection and is not a line of the surface. We may therefore impose all the original open scalar and first-division prescriptions on points of this particular rational curve.

## 4. An active pole, including residue characteristic one modulo nine

Use the split cone coordinates of C26/centers.md §1 and its elliptic curve
$$
      E:\ x^3+z^3=w^3,\qquad e=(1:1:0),\qquad
      f(x:w:z)=(wz/x^2,-w^3/x^3)\in E_* .
$$
This is a degree-three isogeny with rational three-element kernel. The residue field $\kappa$ contains the cube roots of unity, and $E_*[3]$ is rational. The image of $f(E(\kappa))$ in $E_*(\kappa)/3E_*(\kappa)$ has order three. Indeed it contains $3E_*(\kappa)$ via the dual isogeny and has index three by equality of the point counts. The good-axis first reading vanishes on it. This follows either by the explicit cube ordinate or by the first isogeny. Thus the second unramified reading identifies this image with a line. Reduction and quotient by three commute since the reduction kernel is pro-$p$.

Choose a residue point $Q$ with prescribed image modulo three. The companion on the chord through $e$ is $Q'=-e-Q$. At $p\equiv4,7\bmod9$ use $f(Q)=f(Q')=f(e)$ modulo three, as in C26/auxiliary.md §1. At $p\equiv1\bmod9$ take any **nonzero** image for $Q$. Here $f(e)$ is zero modulo three by the nine-torsion calculation in C26/centers.md §2, so the other reading is its negative and is also nonzero. The bounded coordinate, tangent and coincident exclusions on $Q,Q'$ can all be avoided by the same point count as C26/centers.md §4. In particular $x,w,z$ on both points are units. Lift the first point to the surface with small nonzero bad-axis coordinate $y$, choosing its square class so that $b_0 x w y z$ is square in the notation of centers.md. The other point on the projection line has the indicated reduction and the same Hessian class since $N(XY)$ is unchanged. Use the resulting split local pair as $C,C'$. Both scalars are cubes and remain so at the nearby tangent outputs. Their good-axis reductions remain the chosen ones.

In C10/lower.md §4 the local opposite-pair prescription is consequently the same at $4,7\bmod9$ as before, and at $1\bmod9$ is a pair of opposite nonzero unramified good-axis readings, in the same ordering $\psi=\alpha$. For the latter assertion the chosen sign of the good-axis point is common to both branches. The normalization by a cube root of the scalar does not change its second reading because the first is zero. The line subgroup of the quotient by three coming from $f$ is deck-fixed. The two new values therefore cancel in **each** of the inflated Poitou equations over the preliminary center field. At the other active poles the old equation is multiplied by twice the common residue degree. This proves the required compatibility at all active places.

## 5. Global center with unrestricted good places

Choose the global preliminary projection direction by weak approximation. Require a genuinely quadratic extension $k_0=k_b(C)$ disjoint from the original prescribed fields by the additional ramified prescription at a fresh large split place of C26/pair.md §4, where $C$ has unit scalar. Require as well the generic tangent conditions of §3. These are possible on a nonempty open subset of directions since the projection is generically finite. For the degree-nine interpolation we need control at any further good primes where the chosen center happens to reduce badly for the section. The following avoidance suffices.

After discarding a fixed finite set, all 27 auxiliary lines on $V$ and their incidence relations extend over good reduction after an unramified splitting. At each of these primes avoid reductions of $C$ at **all intersections of two auxiliary lines other than $A$**. This is a fixed finite set over the algebraic closure disjoint from $A$. Its projections from $A$ are a finite set on the direction plane. The discarded finite set may be included in the original set with the ordinary prescriptions, including all residue characteristics below a bound for the size of the finite set and the degree bounds below.

Here is a direct simultaneous avoidance argument. Choose a rational projective line in the direction plane passing sufficiently near all the prescribed local directions, missing the finite forbidden set geometrically, and not contained in the excluded closed locus for the generic conditions. For all but finitely many primes its reduction still avoids the forbidden set. At the remaining unprotected primes use a primitive local equation for the line. It has more rational residue points than the forbidden set, so impose a lift of an allowed point there. Weak approximation on this rational line meets those conditions together with the original open conditions, avoiding any remaining proper closed subset. If the residual point over an unprotected prime reduced to a forbidden point, the reduction of its direction would be its projection from $A$, since that point is distinct from $A$. This proves the assertion also after passing to the preliminary quadratic field.

At every good place so treated there is a local tangent input with unit scalar in primitive coordinates. Indeed for a primitive center $C$, in its tangent plane write
$$
            F(C+td)= t^2 B_C(d)+t^3 F(d),\qquad F=\Im(bY^3-X^3).
$$
Take an integral lift of a basis of tangent directions modulo the radial vector. The third point is represented by $F(d)C-B_C(d)d$. On reduction this is generically nonzero. If $B_C$ vanishes identically there, the generic image is $C$, an Eckardt point, which has unit scalar by avoidance. Otherwise, for generic directions the image is moving. If it lay entirely on the boundary, its closure would be a boundary line in the tangent plane not passing through $C$, since a line through $C$ accounts for only one direction. The remaining conic of the plane section would then be singular at $C$, hence a union of two lines through that point. They are distinct, since a smooth cubic surface cannot have a tangent plane containing a doubled line. For the last fact the gradient would give a constant tangent plane along that line, so the plane-normal partial derivative, a homogeneous quadratic on the line, would vanish somewhere along with the tangential derivatives, contradicting smoothness. When $C$ reduces to $A$, the generic tangent output is $A$ itself. At every other allowed reduction the argument now excludes the residual-line possibility. The degree-nine polynomial of the output scalar is consequently nonzero, so an allowed local rational input exists by the residue-size bound.

At the fresh split place for quadratic disjointness the reduction of the chosen center has $T\ne0$. One may require that reduction off the auxiliary lines by choosing the residue data generically in the ramified prescription. More explicitly all such points there have $X=(D,-D)$, and prescribing the nonzero cubes on the other two coordinates with their fixed difference leaves a smooth affine Fermat curve. Each line of the surface meets that plane slice in a bounded number of points, as its projective closure is a smooth plane cubic. Avoiding those finitely many points is possible by taking the prime sufficiently large. At the probe of §3 the chosen branch is off every line on reduction by C26/hessian.md §6. For its companion, in the split notation there the coordinates are $(-z,1,-x,w)$, with $x=-1$ and $w^3=z^3+2$ on reduction. The four terms of its diagonal equation reduce to $z^3,1,1,-z^3-2$. Pairing them into opposites would require $z^3=-1$. Thus the companion is off the lines as well. In both cases generic local tangent inputs have unit scalar.

On the chosen probe branch take the tangent direction coordinate of C26/hessian.md §6. Use a finite integral input $\tau$ avoiding the six finite reduced boundary directions and any exceptional inputs, with unit output. It need not be a preimage of the node. The roots in $1/(s-\tau)$ have the very same three-root collision and all other differences are units, by the formula $s_{ij}=v_j/u_i$ there. Choose the subsequent global coordinate to take the actual successful input to infinity and to agree locally with this reciprocal coordinate up to a unit scaling and integral translation. Arbitrarily close approximation at the probe, and an integral translation avoiding the finitely many forbidden residues, give precisely the chart required in C10/primary.md §1.

## 6. Initial scalar and the two lower characters

Over $k_0$, parametrize the rational normalization by a projective line. Its scalar is a homogeneous degree-nine form $g$ with nine simple roots in a single orbit, by the general conditions of §3 and C26/hessian.md §5. Take an affine chart with all these roots finite and the desired local inputs finite. Put the finitely many further bad primes of this form and this chart in the protected set, including primes of nonintegral coordinate changes. The good-place argument of §5 gives a unit scalar in primitive coordinates at the added primes. In a different chart its valuation may change by a multiple of three, which is harmless. Outside the enlarged set take the degree-nine polynomial integral, with unit leading coefficient and discriminant, and assume all further constant data unramified and integral.

Apply the Poitou construction of C10/marking.md §2 and C10/lower.md §5 **over $k_0$**. At every old center and nearby tangent input the required discrepancies are constant in the indicated local quotient by continuity. At the three-adic $K$ extensions they are restrictions from the limiting points of §3, at the ordinary cyclotomic numerator completion use lower.md §3, and at active poles use §4 above. At all other original or added places prescribe zero. The inflated equations vanish by §4 and by the three-adic argument in primary.md §1. The two resulting characters have their respective auxiliary primes $p_+,p_-$ of signs $(+,-),(-,-)$ and the other character is zero there, as in marking.md. Both primes may be chosen sufficiently large with line Frobenius of order two after the tangent form and all bad primes of the form are fixed. Add a third large auxiliary prime $p_0$ of type $(-,+)$ with both characters zero, using their independent private ramification as in marking.md §3.

At each of these three primes the involution on the nine boundary labels has a fixed point because the orbit size is odd. Thus there is a simple residue root of $g$, lifting locally. The scalar itself has a simple zero there, so one can prescribe an arbitrary sufficiently small scalar of valuation one modulo three, with arbitrary unit class. At $p_+$ choose the class matching the positive character. At $p_-,p_0$ take a uniformizer. The local Kummer checks are exactly marking.md §3. The choice between valuations one and four at $p_+$ and independently at $p_0$, keeping the unit class, toggles the two independent quadratic characters of the ray requirement for the designated output prime. Only one local interpolation input is changed each time. Indeed the norm of the ratio of the two local polynomial evaluations at the degree-nine root changes valuation by three there, by the norm-resultant identity. Away from the simple root all linear factors are units. These are unramified quadratic characters at the auxiliary primes, so the changes give respectively $(+,-)$ and $(-,+)$. Set the designated sign to $(+,-)$.

Use a sufficiently large odd prime degree $n>9$ for the initial interpolation. At each noncyclotomic old completion take one linear root near the chosen input and $(n-1)/2$ pairs giving the cyclotomic quadratic extension, all sufficiently close to the same input. These can be chosen as $z+\epsilon_i\sqrt{-3}$ and their conjugates with $\epsilon_i$ small and distinct up to sign. Use completely split distinct roots at the remaining places. For the order-three adjustment at $p_0$ change just the linear input. At every root over an auxiliary prime the old ramified class is retained by restriction. This leaves exactly one noncyclotomic copy of each of $p_-,p_0$ and of each required completion over three.

Now apply C26/pair.md §4 directly to $g$ with this prescribed local algebra. Its root field inside the line field has stabilizer $Z\rtimes S$, with abelianization the two signs, so an involution with the specified signs is available in the designated ray class. The interpolation and Eisenstein argument gives a field of degree $n$ disjoint from the prescribed data. The homogeneous resultant gives just one new order-one scalar prime and all other new valuations divisible by three, with no further residual quadratic step. The two characters vanish at the designated output by the negative ordering sign and reciprocity of the positive character with $[T]$ in marking.md §3. At a denominator, the extra near-$A$ choices have trivial scalar and the other choices satisfy exactly the same orthogonality to $\alpha$ as in primary.md §1. The old corrections therefore give C10/lower.md §7. We have the actual pair points, first mark and successful tangent parameter required in C10/primary.md §1. The indices are (1) by (2), (3), (5) and the numerator calculation, with no other contributions.

## 7. Preserving the differences at every later step

Here are two refinements of C10/splitcurve.md §4. For any specified places in its moving lemma we can retain **completely split** local algebras, or one unchanged local factor with every other factor the cyclotomic quadratic field. We use arbitrarily large odd prime degrees as before.

For the first assertion, on the local curve of genus $g_0>0$ choose $g_0$ distinct local points arbitrarily near the given point $P$ at which the degree-$g_0$ Abel map, translated by $-g_0P$, is étale. This follows by successively imposing independent vanishing conditions on regular differentials, since a nonzero differential has only finitely many zeros. Shrink the product of their neighborhoods to map isomorphically in the local analytic topology to a coset of an open subgroup of the local Jacobian. The subgroup has finite index by compactness. A sufficiently large fixed multiple of this tuple, with at least three copies, has sum zero in the Jacobian after allowing the inputs to vary in their neighborhoods. Indeed the corresponding coset multiple is the open subgroup itself. Pad to any sufficiently large degree by points equal to $P$. The sum equation admits nearby solutions with all points distinct and different from $P$. To check this, any two of the tuples or single padding points can be varied freely in small neighborhoods while a third tuple adjusts the sum by the local inverse. Thus each coincidence cuts out a closed subset with empty interior in the solution manifold. This gives a reduced divisor in $|nP|$ with the required split support. For genus zero choose the points directly. The same proof supplies a split reduced $E\in|dP|$ in the notation of splitcurve.md. In perturbing $P+2E$, choose the value $-a_Q(-3)$ instead of $-a_Q$ at each double point. Its two nearby roots now lie in the cyclotomic quadratic extension and are exchanged, by Hensel after the same rescaling. The single factor near $P$ remains rational. All these prescriptions are open in the vector space used for weak approximation and Hilbert irreducibility.

At every such movement preserve at least the one unchanged local factor and add only cyclotomic copies at the noncyclotomic places that contribute in (2). At the old cyclotomic places, especially the ordinary numerator completion at three, the finite numerator primes and the active poles, use the completely split version. In the subsequent arithmetic interpolation use the linear-plus-cyclotomic prescription of §6 at noncyclotomic old places, with all roots near the required input, and ordinary split prescriptions at cyclotomic places. Thus every nonzero old centered contribution occurs exactly once and all further copies contribute zero. Outside the protected places the twists stay good or unramified except for scalar primes with split cyclotomic sign. The latter include the designated prime in C10/primary.md §7, every transfer and designated prime of C26/transfer.md, and every further scalar prime of C10/oneorbit.md.

In particular the interpolation changes no angular equation. At an old place with input zero the local monic polynomial can be arbitrarily close to $t^n$, so its evaluation at each nonzero root divided by the reference evaluation is a local cube, regardless of its splitting type. The transfer references and all root-collision and auxiliary comparisons use split places, where the original prescriptions can be kept literally. For an old primary error the line field is split as well. Local Kummer conditions at the extra cyclotomic copies follow by restriction and continuity. The one distinguished local copy required for earlier angular comparisons is preserved at every step.

When the active pole used in §4 is $1\bmod9$, the proof of C26/test.md §5 still applies. Its only input there is a nonzero unramified component of the good-axis discrepancy. The class $u y_-$ has nonzero unramified reading on the ramified axis, since $u=-(\bar w_2+\bar w_3)$ and the two opposite signed components of the good-axis vector are nonzero. The inverse lower condition excludes that reading by C10/twosign.md §1. Thus local duality gives precisely the same freedom for the remaining equation in C26/induction.md §5. Preserve this copy unchanged throughout. If there is no active pole, retain instead the no-active-pole construction of C10/cross.md and C26/induction.md. This completes the preservation of (1) at each fixed precision.

Nothing here provides the one-extra-prime specialization on a fixed number field in C26/oneprime.md without its additional prime-value hypothesis. Nor do the Euler differences by themselves prove a Kummer stopping assertion.
