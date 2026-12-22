# A conditional two-sign norm construction for the reflected scalar plane

Draft, 22 December 2026. This treats a negative involution acting
as a reflection, with positive scalar action. It is conditional on local
conditions stated below. None of the local hypotheses in Section 1 is
asserted here for every cubic surface. The argument uses the arithmetic
lemmas of the paper, especially grassmann.tex, frozensplit.tex,
normprimes.tex, middleprobe.tex and middlelocal.tex. It does not use the
claim that vanishing of one opposite first Selmer group would kill
higher opposition.

## 1. Set-up and sufficient local conditions

Write $k$ for the working number field, $\chi$ the nontrivial sign of
$k(\zeta)/k$, and identify odd characters with $\mu_3$-classes.
Use the graph of middledirections.tex with plane metric $G$ diagonal in
the two eigenaxes. Take $T=\chi T_3J$ on the fivefold and let the order-two
normalizer act by $(+,-)$ on both plane slots and $-$ on the middle slot,
besides conjugating Eisenstein coefficients. Use $G$ to normalize the
dual plane. Write
\[
  r=(u,v)^t,\qquad u\text{ odd},\quad v\text{ additive},\qquad
  J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
The positive line image is $H_3$ with coordinates $r$, the centre is
odd, and the mark has top $J_0r$ and middle $\delta$,
$d\delta=r^tJ_0\cup r$. Assume $u,v$ independent on the positive group.
By multiplying the two projections by $\lambda$ one obtains the
self-dual-at-three factor lattices of ranks three and two with these
grades on the threefold, in order middle, first plane, second plane:
\[
 A=(+,+,-),\qquad B=(-,-,+).
\]
Here $A$ is the grade of the projected mark. The first-digit matrix on
the positive group is
\[
        \begin{pmatrix}\tau+\rho&-r^t\\ -G^{-1}r&\tau I\end{pmatrix},
\]
using the normalizations of the paper. Only a fixed unit in the
lower-left entry would make no difference to the argument. We use the
actual second digit on the middle row as in middleprobe:digits.
The scalar elliptic curve has additive and odd grades, with torsion
character $\tau$ in the odd grade. Thus the two scalar equations require
$v$ in the additive grade and $u$ in the odd one. We assume the
isogenies and local scalar identifications of scalarassembly.tex,
and finiteness of the relevant three-primary Tate–Shafarevich groups.

Take old sites $S$ as in grassmann.tex, enlarged to kill the relevant
class groups. Write
\[
 U=\bigoplus_{w\in S}H^1(k_w,\mathbf F_3),\quad V=U^\vee,\quad
 n=\dim U,\quad D\subset U,\quad K=D^\perp\subset V,\quad d=\dim D
\]
for the additive and odd elliptic conditions $D,K$. Write
$L_A\subset U\oplus U\oplus V$ and $L_B\subset V\oplus V\oplus U$
for the threefold local conditions. Orthogonality includes the fixed
diagonal metric. Use $D_A=D\oplus K$ and $D_B=K\oplus D$ on the planes.
Assume the following.

1. The current twist has actual local Kummer lifts of the mark on $J$.
In particular $u\in K,v\in D$ and the local projected mark is
$(0,v,-u)$. We are given the resulting local comparison through three
letters as in middlelocal:prescribed. Away from $S$ the data are good
and unramified.
2. For each $i=A,B$ the inclusion $D_i\subset\pi_F L_i$ holds. Equivalently
the pure plane in the opposite grade is in $D_{\bar i}$. This is the
strong version of the local plane hypothesis in middlelocal.tex.
3. The scalar index (additive dimension minus odd) is $-1$,
and $d_B=\dim B_P-\dim A_P$ on the threefold is even. These indices are
the differences for the associated first Selmer structures.
4. The old recorded sites include coupled split copies of the form
in middledirections:coupled. At these copies $\tau$ is ramified, and
the map from the two local scalar lines to the middle component modulo
the pure middle on ramified plane entries $p$ is
$-r^t p/\tau$, in inertia coordinates. Require the global images of
the three rows
\[
                       u,\qquad u^2/\tau,\qquad v^2/\tau
\]
on those copies to be linearly independent, and the two rows $v,uv/\tau$
also independent. For example two copies of a mixed direction with
opposite choices of nonzero scalar inertia, together with one copy of
a pure direction, suffice. It also suffices to use copies differing in
other ways, as long as the two ranks hold.
5. We can use as many split sites of the second kind as needed, with
trivial lines, $\tau$ ramified and $\rho$ nonzero unramified. Their
local first conditions are direct sums of the middle line of
$\tau+\rho$ and the two plane lines of $\tau$. At such sites the local
lower choices over the zero mark can be taken zero. A sufficient
source is $\rho$ independent of $u$ on the positive group. Choose the
additional prime trivial on all old additive characters and on the
lines, with nonzero reading on $\rho$, by ordinary Chebotarev. The odd
switch there may be taken trivial at all older places by duality, and
the indices do not change. Repeat. The strict injectivity used on the
enlarged recorded set follows again from the class group criterion.

We use a split prime for the ordered norm pair construction with
$L=k^{\ker v}$, and the product input of normprimes:product over $L$.
All switches must leave the local cube class at every previously
protected place unchanged. From these hypotheses we obtain a twist
where the mark is a genuine Kummer class on the fivefold.

## 2. Selecting the two opposite graphs

Let $E_i$ be the pure middle in $L_i$, $T_i=\pi_e L_i$ and
$G_i=\pi_e(L_i\cap(*\oplus D_i))$. Then
\[
 T_A=E_B^\perp,\quad T_B=E_A^\perp,\quad G_A=G_B^\perp.
\]
The last formula follows by taking the annihilator of the intersection
defining $G_B$, then restricting to the middle. Write
\[
 e_0=\dim E_B,\quad g=\dim G_B/E_B,\quad
 p=\dim \pi_F L_B/D_B.
\]
By the plane hypotheses,
$\dim L_B=e_0+n+p,\ \dim T_B=e_0+g+p$. The relaxed scalar group on
the additive side has dimension $n-d-1$ by the index.
Consequently $d_B=e_0+p+d+1-n$ by orthogonality. Take a large odd
integer $b$, with $a=b-d_B>0$. After adding sufficiently many sites
of the second kind we shall realize an allowable odd space $H'\subset V$
of dimension $d+1$ with
\[
 H'\cap K=\langle u,\tau\rangle,\qquad
 H'\cap T_B=\widehat G_B\oplus B_0,\qquad
 \widehat G_B\xrightarrow{\sim}G_B/E_B,
\]
where $B_0$ is a space of $b$ pure middle classes on private sites.
The additive space $H=(H')^\perp$ will then have
\[
 H\cap D=\langle v\rangle,\quad H\cap E_A=A_0,\qquad
 H\cap T_A\subset G_A
\]
with $A_0$ a pure middle space of dimension $a$ on other private
sites. In fact $H\cap T_A$ surjects onto $G_A/E_A$ since
$(H\cap T_A)^\perp=H'+E_B$ meets $T_B$ in $G_B$.

Here are details of the choice. The torsion rows in $A$ and $B$ are
respectively
\[
 (-v,0,\tau),\qquad (-u,\tau,0),\quad(\tau+\rho,-G^{-1}r).
\]
For each $i$ the map $\gamma_i:D_i\to G_i/E_i$ is the middle of a
lift. Restrict it to the three plane rows
\[
 R_A=\langle v\rangle\oplus\langle u,\tau\rangle,\qquad
 R_B=\langle u,\tau\rangle\oplus\langle v\rangle.
\]
The rank in $A$ is two with kernel the mark, and in $B$ three,
by the two rank hypotheses. In particular $u,\tau+\rho$ are
independent modulo $E_B$, and $v\notin E_A$. We have $G_B\perp v$
by the first torsion row.
Choose $A_0\subset E_A$ on independent pairs of fresh sites with
the coefficients on each pair chosen to make the total pairing with
$\tau$ zero. Choose $B_0\subset E_B$ on disjoint fresh sites. Lift a
basis of $G_B/E_B$ beginning with $u,\tau+\rho$ to $\widehat G_B$
so that, except for $u$, the lifted rows together with $B_0$ are
independent modulo $K$ already on the fresh sites. This is possible
by assigning separate fresh middle coordinates to all but $u,\tau+\rho$
and leaving one further coordinate to detect $\tau+\rho$. Use another fresh site
as a pivot, with every complementary row zero there except
$\tau+\rho$ itself.

Set $R_*=\langle v\rangle+A_0,\ C=\widehat G_B+B_0+\langle\tau\rangle$.
We have $C\subset R_*^\perp$ by the preceding orthogonality. Also
$\tau\notin T_B$ on the fresh sites. In the quotient $R_*^\perp/C$ the
projections of $T_B\cap R_*^\perp$ and $K\cap R_*^\perp$ have the same
dimension
\[
 e_0+p-b-1=n-d-a-2.
\]
Indeed the $T_B$ calculation removes one condition from $v$,
then $g+b$ dimensions. The $K$ calculation removes $a$ conditions,
then two dimensions. Their common codimension is $d-g-b$.
Choose a common complement and lift it, adjoining $C$, to get $H'$.
The asserted intersection properties follow, including
$\dim(H\cap E_A)=n-(d+1)-(e_0+g+p)+g+b=a$.

Apply grassmann:formula retaining $v$ and $u,\rho$. On the positive
line kernel these are exactly the unavoidable linear relations on
additive and odd readings, with the extra requirement of killing
$\rho$. Indeed the abelianization of $H_3$ has characters $u,v$ of
opposite signs. The scalar $\tau$ is independent from $u,\rho$ by
the fresh sites. All graph switches split on the lines and kill
$\rho$, so that the middle and plane scalar lines are the same
there. They can therefore be imposed first in the relaxed problem.
We get the claimed $H,H'$ and hence
\[
 A_{\rm ell}=\langle v\rangle,\qquad B_{\rm ell}=\langle u,\tau\rangle.
\]
On $P$ the first spaces have dimensions $3+a,3+b$. Their plane
projections are exactly $R_A,R_B$ and pure middle parts $A_0,B_0$.
Indeed the middle projections lie in $G_i$, so the plane belongs
to $D_i$ by the opposite plane hypothesis. Every indicated plane
row lifts by the surjectivity on $G_i/E_i$.
After removing torsion and the mark, each side has one nonpure row
and its private pure rows. Their middle components are independent
in the additive case modulo $v$, and in the odd case modulo
$u,\tau,\rho$. This follows from the ranks of $\gamma_i$ and
$\tau\notin T_B$.

## 3. Preliminary orders and the terminal elliptic points

Include all graph switches in the full set $\Sigma$ for cochains
from now on. We use their local direct sum conditions when computing
the first spaces. At any fresh site with $r=0$ and direct sums on
ramified scalar lines, both local elliptic second letters may vary
freely on their local Kummer lines. This applies in particular at
the sites of the second kind, at graph switches and at the preliminary
site below. Indeed one changes the marked comparison by dividing
a plane kernel vector on both sides. As in middleprobe:choice this
also changes the next local middle letter by $B_1 J_0 d$ when
$Y$ changes by $\tau d$. Here $B_1$ is the fixed second digit in
middleprobe:digits. The plane comparison is unchanged because the
action on the plane agrees with the scalar through its first two
digits and $r=0$. Reserve these as free places.

Both scalar first groups admit global second letters. On the additive
side this is primary alternation in dimension one. On the odd side
the two-dimensional alternating primary form contains a genuine
torsion row and hence is zero.

First arrange the **ordered** second letter of $v$ as follows.
Use the one-prime preliminary switch of middlefour.tex with a positive
site $p_0$ trivial on all old additive characters and on the lines,
killing $\rho$ and nonzero on $\tau$. The first spaces persist by
the one-prime argument there. At each protected old completion prescribe
the desired second letter of $v$ up to multiples of $v$ at split
places, and allow shifts by the global classes $u,\tau$. Differences
lie in the odd elliptic Kummer conditions. Dual tests are local
additive cosets modulo the additive elliptic conditions, zero on
the free places, annihilating $v$ by the local cup at every split
place, and annihilating $u,\tau$ in the sum. These are exactly the
necessary tests. Each is represented by a global additive $x$
unramified off the old set by Poitou–Tate. The choices for a basis
are independent modulo $v$ by those local cosets.
Choose $z_x$ with $dz_x=x\cup v$.
Solubility follows by the split local annihilation and the vanishing
of additive $H^2$ at nonsplit places, followed by degree-two injection.
With $\tau_*$ the changed scalar and $Y_v$ the new second letter,
\[
       z_x\cup\tau_*+x\cup\big(Y_v-(v\tau_*)\big)
\]
is closed; juxtaposition inside parentheses denotes pointwise
product. Its invariant sum, using the notation of middleprobe.tex,
determines the desired pairing by the single reading $z_x(p_0)$
times a fixed unit since $x(p_0)=0$. At negative places the local
scalar identification is applied to both choices, and a frame
change contributes only a coboundary to this closed expression.
Commutators of a positive element reading $v$ with elements dual
to the $x$ and killing $u,v$ prescribe the readings independently,
without affecting the lines. Thus the stated prescription holds.

Use the resulting global lift to fix the old orders for the norm
problem over $L=k^{\ker v}$. At a split place where it changed by a
multiple of $v$, change both local comparisons by that same scalar
multiple of the first letters. Over a nonsplit place use the compatible
frame. At free places choose the local elliptic divisions realizing
the lift just obtained. These operations are possible by local
Kummer surjectivity at the second letter and the direct sum calculation.
Use the ordered norm construction of normprimes.tex to obtain $v$ as
an actual additive elliptic point with the prescribed old orders.
The terminal sites $o,p,q$ and their prescriptions are those of
frozensplit.tex. Take $o$ split in all the fixed data. At $p,q$ take
positive Frobenius representatives killing the lines and every old
additive character, with the prescribed opposite nonzero readings
on the additive source at $o$. Kill all old odd characters at $q$
and require the odd source at $o$ nonzero there. At $p$ require
$\tau(p)\ne0,\ \rho(p)=0$, with extra zero odd readings specified
below. The total Artin compatibility over $L$ is simpler here than
for an independent sign. On the positive subgroup over $L$ the
two line coordinates are $u$ and the centre, both odd. Their values
can be removed in the commutator subgroup over $L$, using the
negative involution. All old additive totals are zero by the norm
and reciprocity, as is the total on the additive source at $o$.
The overall sign can be changed by an inert base uniformizer with
unit initial data away from every fixed condition, by multiplying
the local plane element by that scalar. Its norm changes by a
cube. This is exactly the mixed case of frozensplit.tex.

The terminal twist preserves all first spaces with the continuation
there. The additive ones are literal, the odd characters continue by
a multiple of the switch. For the middle coordinate use $\tau+\rho$
instead of $\tau$, with the same value at $p$. The scalar class $v$
is now genuine. Consequently the odd group $\langle u,\tau'\rangle$
is genuine too, where $\tau'$ is the final torsion character.
Indeed for $\phi:E\to E'$ with additive kernel the map on finite
Tate–Shafarevich groups is injective on the three-primary part.
The order of the kernel of the dual map equals the ratio of the
two group orders by the perfect pairings, hence is a square.
Its dimension is at most one by the genuine torsion row. It is zero.
This reasoning does not assert that either whole Tate–Shafarevich
group vanishes.

## 4. Matching both second letters

Write $Y=(Y_u,Y_v)$ for the two second letters of signs $(+,-)$
in the scalar towers,
\[
                   dY=-\tau'\cup r .
\]
On the old groups $Y_v$ differs from the prescribed local order by
a multiple of $v$ at split places only, after frame identifications.
Indeed restrict to the group fixing the first division, where the
ratio of the two ordered entries is the second Kummer coordinate,
as in middlelocal:kernel. The kernel of restriction consists of the
claimed multiples at a split place and is zero at a negative place.
At $p,q$ the oriented entry is the one of nonzero valuation, so
the ratio of the other two is a unit. In particular $Y_v$ has
zero inertia there.

It suffices to arrange at protected places that the differences
from the two desired local letters are common multiples of $(u,v)$
at split places and vanish at nonsplit ones. We also allow global
changes $(c v,d u)$ on $(Y_u,Y_v)$ with constant scalars $c,d$.
These are realized by changing genuine continuations since both
elliptic first groups are genuine. They retain the zero inertia of
$Y_v$ at $p,q$. The torsion shift in $Y_v$ is no longer needed.

Dual probes of the two differences are pairs $(x,y)$ of additive
and odd local cosets modulo their scalar conditions. They vanish
on the free places and satisfy
\[
  x\cup v+y\cup u=0\ \text{in local additive degree two},\qquad
  \sum\operatorname{inv}(x\cup u)=
  \sum\operatorname{inv}(y\cup v)=0 .
\]
At a split place the first equation means annihilation of the common
shift. At nonsplit places additive degree two is zero. The displayed
tests pair $x$ with $Y_v$ and $y$ with $Y_u$. For a probe with
$\sum\operatorname{inv}(x\cup\tau)\ne0$, use a spare pivot of the
second kind to compensate that sum by an extra $x$-coset at the
pivot. This is possible since $\tau$ is nonzero there. The value of
$Y_v$ is fixed there by the local order, since $v=0$. Its difference
is zero before the harmless global changes, also $u=0$ there.
Thus the same probe still applies.

By Poitou–Tate we may represent the probes by global $x,y$ on the
preterminal set. The local cup identity holds for these representatives,
since at a split place the two elliptic lines are identified and
isotropic. Choose
\[
                 dz=x\cup v+y\cup u .
\]
For local order tests with $y=0$ as a coset everywhere, the pairing
already vanishes by the order on $Y_v$ and local annihilation.
Choose a basis of the image of the probes in the $y$-cosets and
one representative per basis vector. The resulting global $y$ are
independent modulo $u,\tau$ by their cosets. They can be required
to vanish at $p$ without conflicting with $\tau(p)\ne0$ or the
other prescribed odd readings. Indeed modulo the local elliptic
conditions they vanish on all private sites of the second kind,
whereas the non-torsion middle rows of $B_P$, and more generally
the lifts in $H'\cap T_B$ apart from $u$, were given independent
coordinates there. The row $\tau+\rho$ has its own such coordinate.
The preliminary continuation at $p_0$ does not change this check.

Put $U_r=Y-(r\tau')$ pointwise. Then $dU_r=r\cup\tau'$ and
\[
                  z\cup\tau'+x\cup U_v+y\cup U_u
\]
is closed. At the new primes $x,y$ vanish and the sum of the
invariants there is the total reading of $z$ times a fixed unit.
At old places this measures exactly the proposed probe, up to the
known old constant. A simultaneous frame change adds a coboundary,
as is also seen by restriction to the sign field. Take positive
elements $h$ dual to the selected $y$ modulo $u,\tau$ and killing
$v$, and a positive element $g_u$ reading $u$ alone on the two
line characters. Multiplying one representative by powers of
$[g_u,h]$ varies the reading of $z$ by successive units for the
chosen probe only. Both elements belong to $G_L$, and $h$ has
central line image. Thus the Artin requirement, the line image
and scalar readings are unaltered. After these choices and the
permitted changes the two second letters are matched, including
the common shift at a split place.

## 5. Primary pairings

Take the complementary $1+a$ rows on $A_P$ and $1+b$ rows on
$B_P$ modulo the indicated torsion and, on $A_P$, modulo the mark.
Both numbers are even. Subtract the appropriate torsion rows to remove
$\tau$ from the plane, and in $B$ subtract the other torsion row
to make its middle vanish at $p$. We may equivalently have specified
this vanishing on fixed representatives at the start. The middle
characters on $A$ remain independent modulo $v$, and those on $B$
remain independent modulo $u,\tau,\rho$. These representatives vanish
literally at $o,p,q$ and are unchanged by terminal continuation.

The primary pairings on the two complements may independently be
made nonsingular. Indeed apply the primary change formula gen:change
to positive commutators with the two elements dual to a pair of
the middle characters and killing $r$. On the additive side use
elements killing the odd characters and on the odd side elements
killing the additive characters. In either case kill $\tau,\rho$.
All are in $G_L$. The plane contributions to the changes vanish,
and the middle determinant effects one elementary skew change.
All readings in Section 4 are preserved since both elements kill
$r$. The marked primary entries vanish since its two-letter
comparison gives a global Selmer lift, and the actual torsion
entries always vanish. The primary radicals are therefore exactly
the torsion and mark on $A$ and the torsion on $B$.

## 6. The common third letter

Let $Z$ be the next scalar letters of the two genuine continuations.
The desired threefold cochain has the shape
\[
            (\lambda\delta+\lambda^2 m,\
               J_0 r+\lambda J_0Y+\lambda^2(J_0 Z+U_0)),
\]
with $U_0=-G^{-1}\eta_d$ as in scalarassembly.tex. The plane
equation is automatic by the graph calculation there. The only
variable left is the additive middle cochain $m$. Its differential is
\[
 C_0+C,\qquad
 C=-\tau'\cup\delta+r^t J_0\cup Y+(\tau' r)^t J_0\cup r ,
\]
with $C_0$ fixed as in middleprobe:c. Both summands are separately
closed. All pointwise-product and cup formulas are understood with
the indicated grade signs. They follow also by the cup calculation
of middleprobe:theta, since pointwise products multiply their
characters. Local Kummer continuations exist for the chosen two
lower letters. The local version of $Z$ need not be the one from
the two global genuine points.

At a local site where the lower order changes by a common split
shift, change the marked continuation by the corresponding multiple
of $\lambda$ times the lower lift, including the change of $m$ by
that multiple of $\delta$. At a fresh free place use the kernel-vector
change in Section 3. At the three terminal sites $r,\delta,U_0$
vanish and the second letters lie on scalar lines. The same
kernel-vector comparison works there. In particular $dm=C_0+C$
is soluble globally by degree-two injection.

Apply the annihilator computation of middlelocal:PT. A test has
middle $\mu$ an odd global character with $(\mu,w_1,w_2)$ locally
in $L_B$ and the plane annihilating allowed global scalar next-letter
changes. At auxiliary sites of direct sum type impose first their
middle and scalar conditions. Then $\mu$ belongs on the original
recorded coordinates to $H'\cap T_B\subset G_B$. One can therefore
choose all the local $w$ in the opposite scalar conditions $D_B$,
and every other choice has this property too by Section 1. Thus
there is no global nonzero plane row in the test. In particular
the local difference between the actual and trial $Z$ pairs to zero
with $w$. The test against either of the two torsion middles
$u,\tau'+\rho$ vanishes automatically. Indeed one can take the
actual torsion row and the obstruction to continuing a cochain of
length two pairs trivially with a genuine class, as in
middlelocal:kernel. Use the one-prime and terminal continuations to
choose a basis of the remaining tests vanishing at the preliminary
and terminal sites. Concretely, already at $p_0$ kill a complement of
$u,\tau+\rho$ in the original $H'\cap T_B$, and at $p$ kill these
same characters. All these evaluations are compatible by the
fresh-site independence of Section 2, also taking into account
Section 4. The preliminary and terminal additive and odd continuation
formulas justify removing these new local groups before computing
the test space.

For every remaining test choose
\[
             dL_*=\mu\cup r,\qquad
             dV_*=\mu\cup\delta+L_*^tJ_0\cup r .
\]
The coordinates of $L_*=(L_u,L_v)$ are additive and odd, respectively,
and $V_*$ is additive. For the first equation, use orthogonality
of $(\mu,w)$ with the divisions of the two plane kernel vectors.
The plane terms pair to zero by the scalar conditions. At negative
places one may restrict to the sign field and descend, by the
same orthogonality on the extended local groups. Thus the two
cups are locally zero. The second right side is closed by the
defining equations. Where $r\ne0$ at a split old place its class can
be killed by varying the two local components of $L_*$ modulo
the elliptic lines, by local duality. At a nonsplit place additive
degree two vanishes. At a split place with $r=0$ the class vanishes
by pairing $(\mu,w)$ with the local lower comparison
$(\delta,J_0Y)$, since $w$ and $Y$ are scalar Kummer there.

At all free places assign the cosets of $L_*$ modulo the local scalar
lines so as to cancel the variations of $Y$ by $\tau d$. Explicitly
the condition is
\[
    \operatorname{inv}\big((L_*)_j\cup\tau\big)
       =-\operatorname{inv}\big(\mu\cup(B_1)_j\big),
\]
in a split identification. The scalar is ramified there. At the
pivot one can leave the $L_u$ coset free since it pairs with the
ordered $Y_v$, already fixed exactly, and $\mu$ vanishes there.
When $r=0$ and no free variation is used, there is no prescription
from this rule.

These local choices can be made globally. The tests for changing
$L_u$ are $u,\tau$, and that for $L_v$ is $v$. At a mixed coupled
copy the variation, preserving the local $V_*$ equation, satisfies
\[
         \operatorname{inv}(\Delta L_u\cup v)
                      =\operatorname{inv}(\Delta L_v\cup u).
\]
It supplies a line with both coordinates nonzero in the two tests
against $u,v$. At a pure coupled copy it supplies one coordinate
axis. Together these span both tests. They are not subject to a
private-site prescription since $r\ne0$. The remaining test against
$\tau$ is adjusted at the pivot. Poitou–Tate gives the desired
global changes. The second equation is now globally soluble as
well, on the fixed preterminal set.

With pointwise products as before, put
\[
 \Theta=(\mu\tau')\cup\delta+L_*^t J_0\cup Y+
          (L_*\tau')^t J_0\cup r-\tau'\cup V_* .
\]
Then $d\Theta=\mu\cup C$ by direct expansion. Add a fixed primitive
of $\mu\cup C_0$, available by cohomological dimension two. The
obstruction from the test is the sum of invariants of these two
terms and $\mu\cup m_w^0$, with $m_w^0$ from a local matching
continuation. This is the formula in middlelocal:PT with zero
plane test. The old contributions are fixed. A common split
shift of the two lower scalar letters changes the expression
by a multiple of the right side of the $V_*$ equation, of zero
invariant. Free shifts at $r=0$ cancel by the preceding choice of
$L_*$. At a nonsplit place use the identical frame on the scalar
and the marked comparison. All such claims may be checked after
restriction to the sign field and division by its degree.

At the two new oriented primes require $L_v=0$ on Frobenius.
Then the cup $L_*^tJ_0\cup Y$ has zero invariant, since the ordered
$Y_v$ has zero inertia. The only varying value left is the sum
of the readings of $V_*$ times a fixed unit. The place $o$ may
be taken split in all the preterminal cochains. These requirements
are attainable as follows.

* On $G_L$ the cochain $L_v$ is an odd character. For an element
  $h$ dual to one of the chosen $\mu$, killing $u,v$, the positive
  commutator $[g_v,h]$ changes the corresponding $L_v$ reading by a
  unit, where $g_v$ reads $v=1,u=0$. The commutator is in $G_L$
  and fixes the lines. Commuting it once more with the negative
  involution puts the change in $[G_L,G_L]$ and multiplies the
  $L_v$ value by $-2$. Thus there is no Artin compatibility issue
  for setting $L_v$ to zero separately at both primes. The second
  commutator also kills the additive primitives of Section 4 and
  the additive primary primitives, since the first commutator has
  zero first readings and conjugation then acts on those additive
  coordinates trivially.
* Vary the individual $V_*$ by $[[g_v,g_u],h]$ with $h$ as above.
  This is a commutator over $L$ and changes no first or second
  readings. Its nonzero coefficient is the skew difference of
  the off-diagonal entries of $J_0$, by the differential of
  $\delta$. This works independently for a dual basis. Conjugacy
  over $L$ does not introduce any ambiguity at an oriented prime:
  there the relevant $\mu,r,\delta,L_v$ are zero and $v$ is zero
  on all of $G_L$.

Every step is a prescription in fixed finite extensions before
the norm theorem is applied. All changes after selecting the
initial pair preserve the Artin product over $L$. Thus every
test is zero simultaneously. This solves the third-letter
problem with the specified plane and the middle free.

## 7. Genuine lifts and what remains

The alternating radical argument following middlelocal:PT applies.
The first mark is genuine. Indeed the primary radicals modulo
torsion have dimensions one and zero, and the former contains
the mark. If the mark were not genuine, both finite groups would
have no surviving rational direction there, contradicting the
odd rank parity. The specified length-two lift that continues
to length three is genuine, since its opposite image lies in
the intersection of the opposite first kernel with the image
of the dual map, which is zero by the opposite primary radical.
Subtract a genuine length-three lift with that truncation.
Its residual plane difference belongs to $R_A$ and is absorbed
in the two elliptic continuations, whose first spaces are all
genuine. The graph calculation of scalarassembly.tex now gives
the Kummer mark on $J$.

This is a conditional route only. In particular it uses the two
local plane inclusions, nontrivial opposition modulo the odd
line, and the two rank conditions on coupled copies. Replacing
the rank conditions when only one kind of inertia is available,
and obtaining local hypotheses at all places above three, are
separate questions. Neither C4 with central sign nor the exchange
of two positive eigenaxes has been disposed of by this argument.
