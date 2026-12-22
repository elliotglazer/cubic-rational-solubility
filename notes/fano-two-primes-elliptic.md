# The two terminal primes in the scalar case

Use notes/fano-two-primes.md. Here is the argument for the E side,
the product-Artin constraint, and a sufficient seven-dimensional
evaluation criterion for the J side. The criteria on the pre-terminal
Selmer spaces are hypotheses, not asserted automatic.

## 1. Field and signs

Let $k$ be a number field not containing the third roots of unity,
$\chi$ its cyclotomic sign, $K=k(\zeta)$, $\lambda=\zeta-\zeta^2$.
In the scalar $H_3$ case consider the subcase in which the line
action over $k$ is $H_3$ and a negative involution $c$ acts
trivially on the lines. Thus $K$ is disjoint from the line field.
The scalar elliptic on the active sign may be written
$$
 E:\quad y^2=x^3+D t^2,\qquad D\in-3k^{\times2},\quad t\in k^\times.
$$
The first kernel of $E$ has character $\chi$. We take the positive
Selmer group $A_E\subset H^1(k,\mathbf F_3)$ from the map
$\lambda:E^\chi\to E$ and the opposite group
$B_E\subset H^1(k,\mathbf F_3(\chi))$ from
$\lambda:E\to E^\chi$. Here $E^\chi$ is the quadratic twist and
we identify the two curves geometrically. All old data correspond
to the parameter $t$. At the end its replacement $t'$ agrees
locally modulo cubes at the prescribed old places.

For the line representation the field reduction is as follows.
The positive scalar action on the two-dimensional homogeneous
space makes its saturated first kernel $D_0$ fixed by the
three-Sylow. In case $H_3$ this is the isotropic fixed plane.
Its stabilizer in the Weyl group has unipotent radical precisely
$H_3$, since the flag with block dimensions $(2,1,2)$ has a radical
of order $3^3$. The three-Sylow is thus normal in the line group.
Over $\mathbb Q$ a complex conjugation is an involution normalizing
this image. If the original positive image is scalar only on a
Sylow, one can pass to the prime-to-three field retaining the
positive three-Sylow and an appropriate negative involution whenever
that involution normalizes the positive Sylow in the joint data.
For the scalar case with globally defined definite pair, the finite
positive Hom representation has scalar three-Sylow, hence normal,
and its residual prime-to-three image is faithful after removal of
that Sylow. Indeed the congruence kernel modulo $\lambda$ is pro-three.
In the joint finite image on lines, finite Hom and sign, the kernel
of taking the two associated graded actions on $D_0$, the middle
line and sign is therefore a normal three-group and is precisely
the Sylow. Reducing the full Tate image modulo $\lambda$ adds no
further finite quotient beyond the line action. Thus complex
conjugation normalizes a full positive Sylow in these data.
On the smaller field its eigenlines on $D_0$ lift by
$(1\pm c)/2$ on the localized Hom module. The claims below use
the case $c=1$ on the line representation, not merely existence
of an involution. Full rational stability of a line in $D_0$ is
not a formal consequence of the $(2,2)$ lengths: the orthogonal
group of a nonsplit residual binary form allows order-four rotations.
The relative two-prime theorem avoids any need for rational
stability over $\mathbb Q$ in the smaller-field application.

## 2. Local plane elements and the center Artin constraint

Fix a nonzero additive character $\alpha:G_k\to\mathbf F_3$
in $A_E$ lifting to the $\lambda^2$-Selmer group on $E$. Put
$L=k^{\ker\alpha}$, a cyclic cubic extension.
For each chosen old place $v$, select a local point $P_v\in E(k_v)$
realizing this lift. Set $r=t\sqrt D$ and $T_0=(0,r)$.
For a compatible $\lambda^2$-division $R_v$ of $P_v$, put
$Q=\lambda R_v$ and $Q_j=Q+jT_0$, $j\in\mathbf F_3$.
Use the character convention
$$
 gQ=\chi(g)(Q+\alpha(g)T_0).
$$
We may avoid all zero denominators by adding $\lambda^2$-multiples
to $P_v$, with the corresponding changes of divisions, even when its
local class is zero. Since
$x(\lambda Q)=-(x(Q)^3+4Dt^2)/(3x(Q)^2)$, the three entries
$$
 w_j=\frac{2t}{x(Q_j)}
$$
constitute an element $w_v$ of the trace-zero plane of $L\otimes k_v$:
$g w_j=w_{j+\alpha(g)}$ and they are the roots of
$$
 D w^3+3x(P_v) w+2t=0.
$$
In particular $Nw_v=-2t/D$. This also shows that the prescribing
plane is the same at all places.

Conversely, choose a global nonzero $w$ on this plane. Write its
conjugates $w_j$ in the same order and put $t'=-D Nw/2$.
Their common cubic equation has the displayed shape for one
$x\in k$. Its discriminant
$-108(x^3+Dt'^2)/D^3$ is a square, so $x^3+Dt'^2$ is a square
as $D\in-3k^{\times2}$. No repeated root is possible: a nonzero
trace-zero element of a cubic field generates it. The two points
with this $x$ on $E_{t'}$ have Kummer characters $\pm\alpha$.
Indeed over $K$ the roots identify with the three distinct
$x$-coordinates of the $\lambda$-divisions of either point,
so their permutation characters have fixed field $KL$.
Restriction to $K$ is injective on additive characters.
This proves actual global realization of $\alpha$ up to sign.

Now suppose $\mu$ is any additive character with an additive-valued
cochain $z$ satisfying $d z=\alpha\cup\mu$ (the differential is the
inhomogeneous left-cochain differential). Use a set $S$ including
infinity, all bad and ramified places of the fixed objects and
cochains, and the places above 2 and 3. The following constraint
holds for Artin products normalized by the finite elements $w_v$:
$$
 \sum_{v\in S}\ \sum_{u\mid v}
   \operatorname{inv}_u\big(z|_{G_{L_u}}\cup\kappa(w_{v,u})\big)=0 .
 \tag{1}
$$
Here use conjugate local embeddings as in Shapiro, and $\kappa$
is the cubic Kummer map. We may enlarge $S$ to include the
ramification of the finitely many global cochains in the proof.
In particular (1) applies to the central coordinate in a
Heisenberg quotient with base characters $\alpha,\beta$.

To prove (1), choose $\varepsilon\in\mathbf F_3^\times$ so that
over $K$ the elliptic $\lambda$-Kummer coordinate relative to
$T_0$ is $\varepsilon\kappa(y-r)$. This is the usual descent
function with divisor $3(T_0)-3(O)$, by the dual-isogeny pairing.
Regularizing at $T_0$ gives $1/(2r)$ since $x$ is a local
parameter there. As $2r$ and $-2t/D$ differ by a cube over $K$,
the Kummer character of $T_0$ is $-\varepsilon\tau$, where
$\tau=\kappa(-2t/D)$. Take a lift $R_0$ with $\lambda R_0=T_0$.
Then $gR_0=R_0+s(g)T_0$ with $s$ a $\chi$-valued cocycle, and
we can take $s=-\varepsilon\tau$ literally by shifting $R_0$
since the equality holds in cohomology by restriction to $K$.
Write the fixed global $\lambda^2$ lift as $\alpha R_0+Y T_0$.
Thus
$$
 dY=\varepsilon\tau\cup\alpha.
$$
Choose local divisions so that the chosen global cocycle, not
just its class, is realized locally. Changing a division by a
three-torsion point accomplishes this.

The Kummer cocycle $X_v$ of $(w_j)_j$ has coefficients in
$\mu_3^{\mathbf F_3}$ with action
$(gX)_j=\chi(g)X_{j-\alpha(g)}$ in additive coordinates. Choose
the product of the local cube roots to match the fixed global
root in $\tau$. Then $\sum X_j=\tau$ literally. Set
$U_v=\sum j X_j$. Thus $dU_v=-\alpha\cup\tau$, the differential
also of the global cochain
$$
 U=Y/\varepsilon+\alpha\tau
$$
where $\alpha\tau$ is pointwise product. Their difference is a
local cocycle whose cup with $\mu$ has trivial local class. In fact on $\ker\alpha\cap\ker\chi$,
$Y/\varepsilon$ represents the Kummer class of $Q$ evaluated
by $y(Q)-r$, while $U_v$ represents $w_1/w_2$. The addition
formula gives
$$
 \frac{w_1}{w_2}=\frac{x(Q-T_0)}{x(Q+T_0)}
   =-\frac{y(Q)+r}{y(Q)-r}
   \equiv y(Q)-r\pmod{\text{cubes}},
$$
because $(y(Q)+r)(y(Q)-r)=x(Q)^3$.
If $\chi$ is locally nontrivial the difference class therefore
inflates from a subgroup of $C_3\times C_2$ containing the
central sign acting by $-1$ and hence vanishes. If $\chi$
is locally trivial this last reasoning only gives a multiple
of $\alpha$, whose cup with $\mu$ vanishes since $dz=\alpha\cup\mu$.

Indeed the coinduced cocycle representing $z|_{G_L}$ has coordinates
$Z_j(g)=z(g)+j\mu(g)$ with permutation action by $\alpha$. In the
sum pairing with $X_v$, the Shapiro corestriction identity gives
the local two-cocycle
$$
 (z+\alpha\mu)\cup\tau+\mu\cup U_v.
$$
Replacing $U_v$ by $U$ preserves the cohomology class by the preceding
calculation. The result is a global two-cocycle, directly by
$dU=-\alpha\cup\tau$ and $d(z+\alpha\mu)=-\mu\cup\alpha$.
It is unramified off $S$, so (1) follows by global reciprocity.

For the product form of the two-prime theorem take the local factors
just constructed. The total Artin element kills every additive
character from $k$: the norm is the same global scalar $-2t/D$
at all the specified places, supported on $S$. It also kills the
central character on $G_L$ in the Heisenberg case by (1).
Take the test extension to have group a three-group extended by the
cyclotomic involution, as is possible for the residual data in use.
Arrange a positive total sign by multiplying one local $w_v$ by a base
scalar at an inert place, adding such a place to $S$ if necessary.
The norm changes by a cube, hence the prescribed $t$-class is unchanged.
The central condition is also unchanged: the transfer of $z|_{G_L}$
to $k$ is zero, since in the displayed induced cocycle the sum of
the three coordinates is zero. It follows that a chosen lift of
the total Artin element in $G_L$ is positive, acts trivially on the
lines and kills all the tested additive characters of $k$.
Given a first negative Frobenius trivial on the lines, a second such
Frobenius can therefore satisfy the product condition, with opposite
additive evaluations. Multiplication of its lift by commutators in
$G_L$ changes none of these data, including the line action since
the image of $G_L$ on the lines is abelian.

## 3. The opposite E pairing

Suppose $A_E=\langle\alpha,\beta,\gamma\rangle$ is three-dimensional,
where $\alpha,\beta$ define the line abelianization. Assume $\alpha$
has the global lift of §2. Choose the first Frobenius negative, trivial
on lines, nonzero on $\gamma$, the second as in §2. These choices
are possible since $\gamma$ is independent of the additive characters
from the line group. Both new places are inert for $\chi$, and the
class $\xi=\kappa(t'/t)$ is zero at $S$, unramified elsewhere outside
the new places, and has valuation one at each new place. At the new
places the positive local Kummer condition becomes zero instead of
the full unramified line, and the opposite condition becomes the
whole one-dimensional local space instead of zero. Hence the new
$A_E$ is $\langle\alpha,\beta\rangle$, and the new $B_E$ is the old
$B_E$ plus the line of $\xi$ by Poitou--Tate and the old torsion class
$\tau$. Assume a reference scalar place, so $\tau$ and $\tau+\xi$ span
respectively the old and new torsion Kummers on this sign and the
positive sign has none. The new opposite quotient by torsion identifies
with the old $B_E$, **including** its old torsion.

Here is why the primary pairing on the latter space can be prescribed
arbitrarily without changing either Frobenius on the lines or on any
old positive residual Selmer cocycle for the line module. For
$b,c\in B_E$ take compatible cochain representatives and choose
$$
                  d\theta_{b,c}=b\cup c
$$
with trivial target. Such a primitive exists as follows. At places
with nontrivial $\chi$, $H^2(k_v,\mathbf F_3)=0$. At split places the
two adjoint local conditions identify with the same condition, which
is isotropic. Thus the global class vanishes by the Hasse principle
for this $H^2$, or by restriction to $K$ followed by Brauer reciprocity
and corestriction. Include all ramification of the finitely many chosen
primitives in $S$ before making the two-prime construction.

For clarity we give the cochain computation, up to one simultaneous
nonzero multiplier of the pairing. On the opposite grade normalize
the length-two extension by $f=s=-\varepsilon\tau$ from §2.
A local lift of $b$ has second coordinate $y_b$ with
$dy_b=-f\cup b$. The primary pairing is the sum of invariants of
$$
                    y_b\cup c-f\cup\theta_{b,c}.
 \tag{2}
$$
Indeed the elementary section with second coordinate zero has
differential $f\cup b$, whose cup with $c$ has global primitive
$-f\cup\theta_{b,c}$. Subtracting the local lift gives the usual
local difference, up to the common sign convention for the
Cassels--Tate pairing. On changing the parameter, $f$ changes by
$-\varepsilon\xi$. If $\xi=dC$ locally the compatible local $y_b$
changes by $\varepsilon C\cup b$, by identifying the twists through
the corresponding local cube root (equivalently by the isomorphism
of the two extensions adding $\varepsilon C b$ in the lower
coordinate). The change in (2) is then a coboundary.
At a new prime write $b=dB$, possible since it is unramified and
of negative sign. One may use $y_b=f\cup B$ there on either twist,
by lifting the coboundary. The difference in (2) is
$$
          \varepsilon\,\xi\cup(\theta_{b,c}-B\cup c).
$$
The second factor is an unramified character with trivial coefficients.
Its value on a negative Frobenius $g$ is
$\theta_{b,c}(g)-b(g)c(g)$, since $B=b(g)$ in characteristic three.
Thus the change is a common nonzero multiple of the sum of these
two values. Unramified places elsewhere contribute zero.

Let $N$ be the kernel of the line action and $\chi$. On $N$,
the opposite classes of $B_E$ restrict to independent additive
characters: the inflated kernel is zero by the central negative
involution on the quotient acting by $-1$ on coefficients.
They collectively attain all dual values. Moreover we can attain
them on elements killing any given list of old positive Selmer
cocycles with coefficients in $M$, and positive scalar characters.
Indeed on $N$ all these readings are additive, the latter ones are
even under conjugation by a lift of the negative involution trivial
on the lines, and the $B_E$ readings are odd. Taking differences
with conjugates and scaling by $1/2$ gives the assertion.
Multiplying the second Frobenius by $[g,h]$ for such $g,h\in N$
does not alter the product-Artin condition, since $N\subset G_L$.
It changes the last display's unramified value by
$$
         \pm\big(b(g)c(h)-b(h)c(g)\big).
$$
The signs and scalar are common, and such decomposable alternating
forms span the full alternating space. Every fixing and prescription
used here takes place in one finite Galois extension, chosen before
the prime theorem is applied. This is a construction of the
opposite E pairing alone; any additional simultaneous prescriptions
on opposite J pairings require their own compatibility argument.

In particular, if $\dim B_E$ before the terminal pair is even, the
new primary pairing on the opposite grade modulo torsion can be
made nonsingular. Assuming finiteness of the two three-primary
Tate--Shafarevich groups, the new effective rank is then at most
two and even, by the alternating pairing descent. It is at least
one by the point of §2, whose positive Kummer class is nonzero.
Consequently it is two and both positive characters are Kummer.
Equivalently one may use the perfect alternating pairing on the
finite three-primary Tate--Shafarevich group: the opposite residual
group has no nontorsion lifts, so the surviving positive residual
dimension is the full rank, even by the residual parity sum.

## 4. Sufficient hypotheses for seven independent J evaluations

We now give a finite cohomological test. It is conditional on the
shape of the old Selmer spaces. Work in the standard Witt model
$$
 M=D_0\oplus k_0 e\oplus D_0^*,\qquad k_0=\mathbf F_3,\quad
 \dim D_0=2.
$$
Here rescale the scalar pairing to put the norm of $e$ equal to one
and use dual coordinates on the outer two summands. For column
coordinates $(d,m,p)$ write the unipotent action as
$$
 (d,m,p)\longmapsto
 (d+r m+(zJ-\tfrac12 rr^t)p,\quad m-r^tp,\quad p).
 \tag{3}
$$
Here $J$ is a fixed invertible skew-symmetric two by two matrix,
$r:G_k\to D_0$ is the additive line abelianization and $z$ is the
central coordinate. Multiplication gives
$z(gh)J=z(g)J+z(h)J+(r(h)r(g)^t-r(g)r(h)^t)/2$.
This differs from the primitive for $\alpha\cup\beta$ of §2 by
a nonzero scale and a product of the two base characters, which
vanishes on $\ker\alpha$. Use that the marked class $\eta$ has
top coordinate an invertible skew map applied to $r$. This follows
also from the rotation model: on $p$ the movement of $e_1-e_2$
along $u$ is $-u$, and on $r_v$, $\sum v_i=0$, its movement along
$z$ is $-(v_1-v_2)z$, while the pairings of the mark with $z,u$
are respectively $(-1,0)$ and $(0,v_1-v_2)$ in those conventions.
Only the alternating relation matters.

Assume the old positive Selmer space $\mathcal A$ of $J$ has dimension
eleven, contains $\eta$ and the image of $D_0\otimes A_E$, and projects
in top coordinates into $D_0^*\otimes A_E$. Write the top of a cocycle
$x$ as
$$
                  p_x=S_x r+q_x\gamma.
$$
Here $S_x$ is at first an arbitrary two by two matrix. Require the
map $q:\mathcal A\to D_0^*$ to be onto. On its kernel subtract the
unique multiple of $\eta$ making $S_x$ symmetric. The middle
coordinate then has the form
$$
            m_x=\mu_x-\tfrac12 r^t S_x r
$$
where $\mu_x$ is an additive character of $k$, well-defined modulo
the two base characters (changing the cocycle by a coboundary).
The image of $D_0\otimes A_E$ has dimension five since the only
coboundaries with values in $D_0$ are multiples of $r$.
Consequently
$$
 V=\ker q/(\langle\eta\rangle+\operatorname{im}(D_0\otimes A_E))
$$
has dimension three. We require the linear assignment
$x\mapsto(S_x,\bar\mu_x)$ on $V$ to be injective, and require both
its projections to be nonzero. Here $\bar\mu$ is taken modulo
the base characters only, not modulo $\gamma$.

**Claim.** Under these conditions, if every nonzero linear combination
of the two base characters admits the old $\lambda^2$ Selmer lift of
§2, then one can choose $\alpha$ among them and choose the two
negative Frobenii subject to the product-Artin restriction so that
the joint evaluation on $\mathcal A$ has rank seven. Its kernel is
exactly $\langle\eta\rangle$ plus the image in $D_0$ of the two
base characters, of total dimension four.

Indeed choose a nonzero $v\in D_0$ and $\alpha$ with $\ker\alpha$
on $D_0$ equal to its span. The choices of $v$ are specified below.
The two Frobenii $g_1,g_2$ are trivial on lines, and their values on
every fixed additive character of $k$ under consideration sum to zero.
In particular on the top we get the opposite pair $\pm q_x$ after
taking $\gamma(g_1)=1$. On $\ker q$ the middle is an opposite
pair with functional $\mu_x(g_1)$, since $r$ vanishes there.
The two copies of $\gamma$ on $D_0$ give all opposite bottom
vectors. It remains to ensure that on $V$ the single middle
functional and the two **sum** bottom functionals are independent.

The values of the middle functional range over the dual of the
space of $\bar\mu$ characters with the sole restriction
$\gamma(g_1)=1$ if that character is in their span. Indeed on
the kernel of the lines and sign the only additive characters
that vanish come from the base characters of $H_3$. Thus there
is no loss for selecting a nonzero vector up to scaling outside a
specified line in a space of dimension at least two. Given $g_1$,
take any $g_2$ giving the required Artin product. For $g,h$ positive
with $r(g)=v,\ r(h)=0$, multiplication of $g_2$ by $[g,h]$
preserves this product because $g,h$ fix $L$. It preserves
all the higher (top and middle) rows on $\ker q$. Its change to
the bottom sum there is
$$
                       v\mu_x(h)-z(h)J S_x v .
 \tag{4}
$$
To see this, the two line actions commute as $h$ is central on
the line representation. Therefore the cocycle on their commutator
is $(\rho(g)-1)x(h)-(\rho(h)-1)x(g)$, giving (4) by (3).
We may independently prescribe $z(h)$ and $\mu_x(h)$ over the
dual of the $\bar\mu$ characters: use a commutator producing a
central generator to adjust $z$ without changing the additive
characters. The same formula with zero $r(g)$ is unnecessary.

Suppose $\bar\mu$ has rank at least two. Choose $v$ so that
$S\mapsto v^tSv$ is nonzero on $V$, possible since $S$ is not
identically zero and the characteristic is odd. The component of
$JSv$ modulo $v$ is, up to a nonzero scalar, this functional.
If $\bar\mu$ has rank two, choose $v$ making this component
nonzero on $\ker\bar\mu$, possible by injectivity. Choose the
middle functional independent of this component. The component
of (4) along $v$ can be varied by any functional in the
$\bar\mu$-row space. Select one independent of the two chosen.
These variations give an invertible triple in the absence of
offsets. In the presence of offsets, scale the $z(h)$-direction
and the selected $\mu(h)$-direction independently. The determinant
polynomial has nonzero mixed term, degree at most two in the first
variable and at most one in the other, so it is nonzero somewhere
over $\mathbf F_3$.

If $\bar\mu$ has rank one, its kernel is a two-dimensional pencil
of symmetric matrices by injectivity. Choose $v$ making the map
$S\mapsto Sv$ injective on that pencil. For two independent symmetric
matrices $S_1,S_2$ the binary polynomial $\det(S_1v,S_2v)$ is not
identically zero. This follows immediately if one is invertible
by considering eigenlines, and if both are rank one their images
are distinct (symmetric rank-one matrices with the same image are
proportional). Its degree two is less than three. Take a nonzero
middle row and vary $z(h)$ alone. The leading coefficient of the
quadratic determinant is nonzero, so again some value works.
This proves the claim. In particular rank eight is impossible for
this same pre-terminal E dimension and a locally unchanged twist:
the top contributes at most two, the middle on its kernel at most
one, and the two bottoms at most four.

If $b_J$ is the dimension of the old opposite group of $J$,
the new opposite dimension is $b_J+3$ by Poitou--Tate in this
rank-seven case. The two new torsion Kummers span a plane
independent of the old opposite group by their independent
inertial values in the fixed plane $D_0$. Thus the old opposite
group embeds with codimension one in the new opposite quotient
by torsion. A nonsingular opposite primary matrix on that old
group suffices for a one-dimensional radical after quotienting
by torsion. This last nonsingularity is not proved here.
