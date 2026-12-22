# Balancing the additive and cyclotomic groups of the scalar elliptic curve

Work over a number field $k$ not containing $\mu_3$. Write
$E^+: y^2=x^3+t^2$ and $E^-: y^2=x^3-27t^2$.
Use the $3$-isogeny $\phi:E^+\to E^-$ with $x$-coordinate
$(x^3+4t^2)/x^2$, differential one in the displayed coordinates.
Denote its additive Selmer group by $A$ (constant kernel) and the dual
group by $B$ (cyclotomic kernel). We use the scalar situation in
which the lines have image the Heisenberg group $H$ of exponent three,
disjoint from the sign. Thus over the retained number field $k$ we
have independent additive characters $\alpha,\beta$ spanning
$H^{\rm ab,*}$.

## 1. An auxiliary local field giving positive Euler contribution

Let $D/\Q_3$ be any finite extension with ramification index
$e\equiv3\bmod4$ and residue degree $f$. Then $\mu_3$ is absent.
Choose $t=1$ modulo cubes. Write
$$
 \delta(D,t)=\dim\operatorname{coker}(\phi:D)-1 .
$$
Then
$$
     \delta(D,t)=f(\lfloor3e/4\rfloor-\lfloor e/4\rfloor)
                =([D:\Q_3]+f)/2 .                                  \tag{1}
$$
Indeed after removing the cube by scaling, translate $x$ respectively
by $-1$ and $+3$ on the two curves. The equations are now
$$
 Y^2=X^3-3X^2+3X,\qquad Y^2=X^3+9X^2+27X .
$$
Scale $X,Y$ by the second and third powers of a local uniformizer to
powers $m=\lfloor e/4\rfloor,\ m'=\lfloor 3e/4\rfloor$ respectively.
The scaled equations are integral. The discriminant valuations are
$3e-12m=9$ and $9e-12m'=3$, so the equations are minimal.
In both cases the rational component group has order prime to three.
For example Tate's algorithm gives types III* and III. Explicitly the
source has the coefficient of $X$ of valuation three, that of $X^2$
of valuation at least two (at $e=3$ it is three), and zero constant.
The auxiliary cubic for $I_0^*$ reduces to $X^3$, the next quadratic
has a double zero and the coefficient of $X$ after dividing out the
cube of the uniformizer is a unit, giving III*. On the target the
coefficient of $X$ has valuation one, giving III. Both nonsingular
reductions of the identity component are additive groups. The pullback
of the minimal differential has valuation $m'-m$. Computing indices
via the formal groups, or integrating over the two compact groups,
now gives (1).

If $D$ is chosen so $2$ is not a cube, the opposite torsion Kummer
$\tau$ is nonzero here. Over $D(\zeta)$ it corresponds up to inversion to
the class of $2t$. This is the value of the descent function
$y-t$ regularized at $(0,t)$, up to inversion. Restriction to
$D(\zeta)$ detects the class.

## 2. Producing the Euler surplus

Let $k$ have degree prime to three over $\Q$, let $S$ include the
archimedean, three-adic and bad places, and fix local scalars there
making $\alpha,\beta$ locally Kummer. Choose $v_0$ over three with
odd ramification index. Form $D$ by splitting the lines, adjoining
the unramified cubic extension and, if the resulting ramification
index is one modulo four, adjoining a cube root of a uniformizer.
This gives the required index of (1), with $d_0=[D:k_{v_0}]$ a
multiple of three. A noncubic $2$ in the original local field
remains so. The initial Galois extensions of odd degree cannot contain
its nonnormal cubic extension. Adjoining a cube root of a uniformizer
preserves this property by comparing valuations in the Kummer group
after adjoining $\mu_3$. If initially cubic, drop the local claim
about $\tau$.

Choose $k'/k$ of degree $n=1+jd_0$, with $j$ positive even. Keep a
copy of each place of $S$, and supplement $v_0$ by $j$ copies of $D$
with scalar $1$, other places by $(n-1)/2$ copies of the quadratic
algebra splitting the sign (split algebra if already split) with
the same scalar as the initial copy. Any $D$-copy splits the lines,
so $\eta,\alpha,\beta$ vanish locally and a fixed line supplies the
local data without constraining the scalar. Realize the fields by weak
approximation on polynomials, taking an Eisenstein polynomial at an
auxiliary place unramified in any given data to ensure disjointness.

By the Euler formula
$$
 \dim A-\dim B=1+\sum_{w\ {\rm finite}}\delta(k'_w,t_w)
                  -r_1(k')-r_2(k').
$$
The finite sign-split terms are half the local degree at three and
zero elsewhere, by the endomorphism with square $-3$. Subtract half
the local degree at three from each corresponding summand and count
only $-r_1(k')/2$ at infinity. Every extra $D$ contributes exactly
$f/2$ by (1), and every other extra copy contributes zero. Thus the
Euler surplus before any fresh inert places is arbitrarily large.
At an inert fresh place away from three with twist valuation one the
contribution is $-1$, since the target has no rational three-primary
torsion by the inertia action, and the source has rational kernel.

## 3. Split switches

Assume now that the initial twist has been globalized with the desired
Euler difference one (choosing a fixed number of inert primes) and
$\alpha,\beta\in A$. The line and sign groups are disjoint, and the
only additive characters of the lines are spanned by these two.
Let $\tau\in B$ be the nonzero torsion Kummer, as assured by the
inertia at one new scalar prime. If $\dim A>2$ then $\dim B>1$.
At two fresh sign-split primes trivial on the lines, prescribe
opposite nonzero additive evaluations detecting an extra direction
of $A$ and odd evaluations independent on $\tau$ and one more
member of $B$. This is possible since on the positive line kernel
the two kinds of readings have opposite parities under the central
negative element. An odd character factoring through the joint
quotient must be a coboundary. Any additive reading factoring through
that quotient is in the span of $\alpha,\beta$. Hence restriction to
this kernel gives all the required readings independently.
Require opposite evaluations on all fixed additive characters
unramified outside the current old set. By the ray class theorem
modulo cubes one can take a scalar shift with valuations one at
both fresh primes, zero modulo three away from them and a local
cube at every old place. Indeed the two specified Frobenii cancel
on the exponent-three ray quotient for a modulus at the old places
deep enough to ensure local cubes, so their ideal product is principal
up to an ideal cube in that ray group.

By global reciprocity against the two old odd classes, a new
additive Selmer class has both fresh residues zero. The new local
additive line at each is transverse to unramified classes (the
torsion Kummer of the odd side has nonzero inertia). Thus the
new additive Selmer group is exactly the old group cut by the
single nonzero additive reading. The Euler difference did not
change. Repeating this gives $A=\langle\alpha,\beta\rangle$ and
$B=\langle\tau\rangle$, with the current torsion Kummer. This
argument handles only these two scalar Selmer groups.

The globalization for this assertion needs just the usual
line-trivial Ramification condition. Enlarge $S$ to contain the
support of $2$ and of the factor between the elliptic and geometric
twist parameters. Choose any scalar $t_0$ globally with the local
prescriptions. The outside-$S$ ideal of $t_0$ has trivial Artin
projection to the abelianized lines. Indeed $\alpha,\beta$ pair
trivially with $\kappa(2t_0)$ at every old place since the latter is
the opposite torsion Kummer; use reciprocity and the unramified
additive characters at other places. Choose as many fresh negative
line-trivial primes of order one in the divisor of the final scalar
as required, and one positive line-trivial prime supplying the
remaining projection to the exponent-three ray group. This last
choice is possible by Chebotarev since the intersection with the
joint line and sign field lies in the abelianized lines. Modulo
ideal cubes the new product represents the same ray class as the
outside-$S$ ideal of $t_0$. Taking their ratio, principal up to
a cube, supplies the shift. The scalar groups are then as assumed,
and line-trivial fresh sites preserve all inflated local conditions.

## 4. Simultaneous split reduction

For two systems with the same sign, fixed parameter ratio, nonzero
torsion Kummers and Euler differences $1,d_*\ge1$ we can arrange
$A=\langle\alpha,\beta\rangle$ and both odd groups generated by
torsion. Use opposite additive readings $F,-F$ killing $\alpha,\beta$
and nonzero on each additive Selmer with paired odd dimension at least
two, since such an additive group has dimension at least three. Choose
odd readings of rank two on every such odd group, first nonzero on
each then avoiding the spans of those restrictions. All these choices
exclude at most two proper subspaces. When one odd group already has
dimension one with generator $\tau_0$, take odd readings nonzero then
zero on $\tau_0$, still independent on the other space by extending
$\tau_0$ to a basis if it lies inside.

All groups with odd dimension at least two drop by one as before.
In the small system only the second additive residue can survive,
by pairing against $\tau_0$. If $F$ is nonzero on the old additive
Selmer this adds at most the dimension just cut. Otherwise make one
more Frobenius prescription. Write $p,q$ for the new primes in order.
In the small system there is an odd scalar character $Y_p$ satisfying
the old local conditions away from $p$ and with residue one at $p$.
This follows by PT because $F$ annihilates the old additive Selmer.
Choose $q$ with $Y_p(q)\ne0$ in addition to all previous requirements.
Independence follows from the private ramification at $p$. Pairing
against $Y_p$ forces the second additive residue to vanish, since
the first local class is zero. Indeed that class has zero residue and
its local condition is transverse to the unramified line. Thus the
small odd space stays of dimension one by the Euler formula and
torsion. The whole iteration terminates.

One may replace $d_*\ge1$ by $d_*\ge c-1$ where $c$ is an upper
bound on $\dim(A_*\cap\langle\alpha,\beta\rangle)$, using the same
argument. If $d_*=-1$ this only applies when $c=0$. The point is
that the large additive Selmer must have a class outside the protected
span, not necessarily three dimensions.

