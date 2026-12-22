# Secondary obstruction and final gluing for a scalar (2,2) pair

The lifting conditions and generation of the relaxed additive space
below are hypotheses. These calculations explain their use.

## 1. Coordinates

Take the mixed threefold in its self-dual lattice $P$ and scale the
two homogeneous elliptic copies to a self-dual lattice $C^\circ$.
Assume for the two elliptics a common scalar representation. Write
$P=\mathcal O e\oplus F$ with $e$ unit and $F$ a plane. The graph
identification of the discriminants lets us regard $C^\circ$
as having the same coordinates as $F$, with opposite pairings
modulo $\lambda^2$. Use
$$
 T=\{(m e+\lambda^{-1}p,\ \lambda^{-1}p+\lambda d):
                  m\in\mathcal O,\quad p,d\in\mathcal O^2\}
      \subset (P\oplus C^\circ)[1/\lambda].
 \tag{1}
$$
The intersections are $\mathcal O e+\lambda F$ and
$\lambda C^\circ$, their duals $\mathcal O e+\lambda^{-1} F$
and $\lambda^{-1} C^\circ$. The graph identifies the two quotients
of length four. Any integral lift of its matrix can be used above.
Include the overall Tate sign of the paper in all three lattices.
Here the line action is $H_3$ with an independent negative
involution acting trivially on the lines.

Write the $P,C^\circ$ operators before coefficient conjugation as
$$
 R_P(g)=
 \begin{pmatrix}a_g&\lambda b_g\\ \lambda c_g&\phi_g\end{pmatrix},
 \qquad R_C(g)=h_g I.
$$
Preservation of both mixed lattices forces the off-diagonal
divisibilities. Put $\epsilon=\chi(g)$ and denote coefficient
conjugation alone by $\vartheta$. In (1) the resulting coordinates
are
$$
 \begin{aligned}
 m'&=a_g\vartheta m+\epsilon b_g\vartheta p,\\
 p'&=\lambda^2 c_g\vartheta m+\epsilon\phi_g\vartheta p,\\
 d'&=\epsilon h_g\vartheta d-c_g\vartheta m+
              \epsilon (h_g I-\phi_g)\vartheta p/\lambda^2 .
 \end{aligned}
$$
In particular $\phi_g\equiv h_g I\bmod\lambda^2$.
In residual coordinates write
$$
 (d,m,p)\mapsto(d+r_g m+D_g p,\ m+\ell_g p,\ p),
 \quad
 r_g=-\bar c_g,\quad \ell_g=\epsilon\bar b_g,\quad
 D_g=\epsilon\overline{(h_g I-\phi_g)/\lambda^2}.
 \tag{2}
$$
Bars denote reduction, $\bar a_g=1$, $\bar h_g=\epsilon$.
In dual Witt coordinates one has $\ell_g=-r_g^t$ and
$D_g=z_g J-r_g r_g^t/2$ where $J$ is a nonsingular skew matrix.
A change to dual coordinates may be made after the graph
calculation, transforming all lower vectors by the same invertible
matrix. All three residual quantities in (2) are independent of
cubic twisting.

## 2. Secondary pairing against a pure elliptic test

The $P$ grades are $A=1\oplus\chi^{\oplus2}$ and
$B=\chi\oplus1^{\oplus2}$. Use the same notation for the
elliptic pair in those grades, omitting the first summand.
Suppose a length-two global $P$ Selmer cocycle in grade $B$ is
$$
                X_2=(\lambda\delta,\ p_2),
 \qquad p_2\bmod\lambda=p=S r,\quad
                 d\delta=-\ell\cup p ,
 \tag{3}
$$
with $S$ a constant matrix. In particular $d\delta=r^t\cup p$
in dual Witt coordinates. Assume $p_2$ has an actual global Kummer
continuation $p_3$ for the two elliptics, and take a residual
grade-$A$ test $Y=(0,y)$ in the primary radical on $P$, with
$y$ also in the elliptic local Kummer conditions everywhere.

Lift (3) as a cochain by $(\lambda\delta,p_3)$ to length three,
choosing any lifts of the entries of $\delta$. In grade $B$ the
matrix acting on the left is $\epsilon R_P(g)$. The $F$ part
of the differential, divided by $\lambda^2$ and reduced, is
$$
              -r\cup\delta-D\cup p .
 \tag{4}
$$
Indeed the two terms are
$\epsilon\lambda c_g\vartheta(\lambda\delta(h))/\lambda^2$
and $\epsilon(\phi_g-h_g I)p(h)/\lambda^2$ on reduction.
This proves the cancellation of the scalar terms without
expanding a cubic twist cocycle to second order.

If $p=Sr$ with $S$ symmetric in the dual coordinates, we may
take $\delta$ to be $-r^t S r/2$, subject to the Selmer condition
in (3). More generally one can add an additive character.
For the marked $p$ take the actual middle cochain of $\eta$.
Select an additive-vector cochain
$$
                 dU=r\cup\delta+D\cup p .
 \tag{5}
$$
Existence under (3) and the stated $p_3$ hypothesis follows from
the local length-three lifts and the local-global injection on
$H^2(k,\mathbf F_3)$ by restriction and Brauer reciprocity.
When considering several possible twists one can fix this cochain
once if (5) is unchanged. If no first twist is given, the local
solubility of (5) must be established independently. For the mark,
$U=-\eta_d$ works by (2).

Add $\lambda^2 U$ to the $F$ component of the trial lift.
Its differential is supported in the $e$ component of the last
layer and hence pairs identically to zero with $Y$. At each
place take a local Kummer continuation of $X_2$ through level
three, matching the length-two cocycle literally. Subtract the
local continuation from the trial lift and pair its $F$ component,
after division by $\lambda^2$, with $y$. This $F$ difference is
a local cocycle. The sum of local invariant pairings, up to
a common overall sign, is the secondary obstruction entry.
This is the relative local difference formula: the differential
paired with the test is zero, so the global scalar primitive can
be taken zero. Replacing a local continuation changes the
difference by a local residual Kummer by the bottom-layer
property. Its pairing with $Y$ is zero.

For the marked row suppose specifically that (3) is the
projection of $fX_2^J$ where $f=\lambda:T\to P\oplus C^\circ$
and $X_2^J$ is a genuine global Selmer lift of $\eta$. At each
place take the projection of a local length-three lift of $X_2^J$.
From (1) its $F$ component equals its elliptic component minus
$\lambda^2\eta_d$. This is exactly the correction $U=-\eta_d$.
Only the difference between two length-three continuations on
the elliptics remains. It is locally Kummer at the last layer,
and pairs to zero with $y$. The whole marked secondary entry is
zero under these hypotheses.

## 3. Fresh negative primes

Suppose a new good prime is line-trivial with negative sign and
a scalar twist of valuation one modulo three. For a symmetric
row take $\delta$ quadratic as above. Then $r,p,\delta$ vanish
literally on the decomposition group. The local $X_2$ and $p_2$
are bottom inclusions of the same elliptic-plane cocycle on
opposite grade. Its preimage is locally Kummer on each side
by the bottom-layer property. Choose length-three local
lifts by taking $\lambda$ times length-two lifts of that preimage.
Here the rational three-primary points on the target are exactly
the invariants of the first kernel, by scalar inertia, and they
give the whole local Kummer image. The $F$-valued first kernel
classes can therefore be lifted through length two by dividing the
same torsion vectors on the two sides. Their $F$ components agree:
at first order the off-diagonal contributions vanish by $r=\ell=0$,
and $\phi_g\equiv h_g I\bmod\lambda^2$. For the explicit torsion
lifts one further coefficient can occur because one first divides
a kernel point. Its $F$ discrepancy is
$\overline{(\phi_g-h_g I)/\lambda^2}$ applied to that point,
which too is zero by $D_g=0$ on this group. The $e$-component
of a difference is immaterial. Aligning representatives of the
preimage by the same coboundaries is allowed by the common
length-two $F$ block.

Consequently the contribution is the unramified reading of
$U$ paired with the residue of $y$, when the place avoids the
fixed ramification of $U$. The choice of global elliptic
continuation has no effect by the local Kummer condition on $y$.
The same comparison holds at line-trivial fresh positive primes
when the quadratic $\delta$ and the top $p$ are zero locally,
using the $F$ block for the preimage.

For precision let $L/k$ be the cyclic field of $\alpha$, a
nonzero combination of the two base characters, and
$v\ne0$ a column spanning its kernel in $r$ coordinates.
Take positive elements $g,h$ with $r(g)=v,\ r(h)=0,\ z(h)=1$.
Both fix $L$ and their actions on the lines commute. For a
quadratic $\delta$ as above, $\delta(h)=0$ and $p(h)=0$.
By (4) or (5), on the commutator the change in the reading is
$$
                           U([g,h])=J S v
 \tag{6}
$$
up to the fixed central sign convention. Indeed $-U$ is the
bottom coordinate of the cocycle with middle $\delta$ and top
$p$ for (2). Its commutator reading is
$(\rho(g)-1)x(h)-(\rho(h)-1)x(g)$, giving (6).
Multiplying a negative Frobenius by this commutator preserves
the two-prime Artin prescription over $L$, and the line group
does not change. The reading for the marked row vanishes since
its primitive factors through the lines. To infer a nonzero
pairing variation one still has to check that the affected
residue of $y$ pairs nontrivially with $JSv$, and that all
other desired simultaneous controls are preserved.

## 4. A relaxed additive gluing test

Suppose $X_2^J$ is a global Selmer lift of the marked cocycle
through length two and $fX_2^J$ is globally Kummer to length two
on both factors in (1). In this section put
$T^\circ=P\oplus C^\circ$, $N=T^\circ/\lambda$ in the opposite
grade, so $N=\chi\oplus1^{\oplus2}\oplus1^{\oplus2}$, and
$H=\{(0,p,p)\}$, the residual image of $f$. Write
$\pi(e,u,v)=v-u$ for the difference to the trivial two-space.
For each $v$ put $\mathcal Q_v=\pi(\mathcal L_{N,v})$, the
image of the local Kummer subgroup, equivalently the sum of
the two elliptic local images and the projection of the $P$
Kummer subgroup onto its two trivial coordinates.

**Sufficient gluing criterion.** Suppose every global additive
two-vector $w$ with $w_v\in\mathcal Q_v$ is represented by
a global elliptic Kummer class on these two coordinates. It
suffices that all its individual additive characters lie in
the span of the two genuine elliptic Kummer characters $r_1,r_2$.
Then $\eta$ is globally Kummer on the original fivefold.

Indeed take arbitrary global Kummer continuations $Y_3$ through
length three on $T^\circ$ agreeing literally with $fX_2^J$ through
two. Use any cochain lift $\widetilde X_2^J$ to the integral lattice.
Set
$$
             R=(Y_3-f\widetilde X_2^J)/\lambda^2\bmod\lambda.
$$
Its differential is in $H$ since $d\widetilde X_2^J$ is divisible
by $\lambda^2$ and $f$ reduces into $H$. Thus $\pi R$ is a
global additive cocycle, independent of the auxiliary lift. At
every place use a local Kummer continuation of $X_2^J$ in place
of this lift. The local $R$ obtained is Kummer at the last layer,
by the bottom-layer property. Hence $(\pi R)_v\in\mathcal Q_v$.

By hypothesis subtract from $Y_3$ the bottom inclusion of a global
elliptic Kummer representing $\pi R$. This is a literal equality
on that coordinate, since the residual action there is trivial.
The new $R$ lies in $H$ plus the $e$ component. The preimage of
this subspace in $T^\circ$ lies in $T$, directly from (1).
Apply the return map $g=\lambda:T^\circ\to T$ to $Y_3$:
$gY_3=\lambda^2\widetilde X_2^J\bmod\lambda^3 T$, as the added
term $\lambda^3 R$ now vanishes in this quotient. Thus the bottom
inclusion of $\eta$ at length three is globally Kummer. This is
equivalent to the assertion for $\eta$ by equality of the images
in the Weil--Châtelet group.

In particular, consider a starting set of places $S$ containing
all bad places. At a good fresh negative place trivial on lines
with nonzero scalar valuation modulo three, $\mathcal Q_v=0$:
on the two trivial coordinates inertia detects the opposite
kernel torsion, which has negative sign and hence is absent.
The $e$-kernel contributes nothing to these coordinates because
the off-diagonal first digits vanish at such a place by (2).
At good fresh split places the projected $P$ condition agrees
with the two elliptic conditions, again by (2) and the first
digit agreement. Thus one may kill the relaxed global additive
space by a supply of fresh negative Frobenii detecting its
quotient by the desired span, provided the other prescriptions
allow it. Global additive classes unramified at the old good
places stay so at a new inert place automatically (the local
additive group there is unramified). No new additive source is
introduced by these inert cuts.
