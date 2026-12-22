# A global obstruction to the elliptic and pure surface tests of C09/tangent

**Scope.** Sections 6–8 exclude the version in which $U$ must be
an elliptic reading and $W$ may also use a surface class whose
first coordinate vanishes modulo $D,T$, under the explicit
nonvanishing hypothesis $\Sigma\ne0$. In fact those sections
exclude this $W$ even before imposing the $U$ condition.
The genuinely mixed test asks for the pair $(U,1/W)$ together
in a single surface class, up to the indicated torsion adjustment
of the first coordinate. The exclusion in this memo does **not**
apply to that test. C09 obtains exactly the genuinely mixed pair
for $a=24$ in §9 below. The starting parameter there is on the
boundary of the affine formulas, with the torsion normalization
shown explicitly. These results concern the stated tangent
construction, not a failure of rational solubility.

Use the hypotheses and signs of C09/tangent.md, writing
$$
 \begin{gathered}
 H=a^2+27,\qquad D=2aH,\qquad h_0=(a^2-9)/H,\qquad
 p_0=(a^2-9)^3/D^2,\\
 A_0=ax+3,\quad A_1=(a+3)x-3(a-1),\quad A_2=(3-a)x-3(a+1),\\
 H_a(x)=ax(x^2-9)+27(x^2-1),\\
 p_0^2v^3=\frac{A_0 A_1 A_2}{x^2-1},\qquad
 T\sim D^2 a^2 H_a(x),\\
 U=2(x^2-1),\qquad W=\frac{A_2(x+1)}{A_1(x-1)}.
 \end{gathered}
$$
The notation $\sim$ means equality modulo cubes. The two elliptics
are $E(T),E(T/D)$ in the model $E(B):Y(Y+B)=X^3$, and their
first reading is the ordinate class with the usual torsion
regularization. Passing to the quadratic sign field causes no
difficulty in any of the following exclusions.

## 1. Obstruction at a tame prime dividing H

Let $P\ge5$ be a prime with
$$
                n=v_P(H)>0,\qquad 3\nmid n .
$$
If $P\not\equiv1\bmod 9$, **no good specialization over any number
field of degree prime to three can give $W$ as a sum of readings of
the two elliptics**. In particular the proposed two simultaneous
readings on $E(T)$ alone are impossible. The conclusion holds even
if one may add multiples of $T,D$ to the prescribed readings.
Separately, $U$ as an elliptic reading requires $3$ to be a cube
modulo $P$.

Indeed at least one completion at $P$ has degree prime to three.
Use it, with ramification index $e$, residue degree $f$. We have
$a\equiv3\ell,\ \ell^2=-3$ in the residue field with
$\ell\in\mathbf F_P$, hence $P\equiv1\bmod3$. The sign is split.
The zeros and poles of $A_0 A_1 A_2/(x^2-1)$ consist of six
distinct residue points. For example the order-three transformation
$$
       \sigma x=(x-3)/(x+1)
$$
permutes the three poles, and
$$
 (A_0,A_1,A_2)(\sigma x)
     = (A_1,2A_2,-4A_0)/(x+1).
$$
At $x=-3/a$ the remaining two forms have common value
$-3(a^2+3)/a$, a unit, and $x^2-1$ is a unit there. This proves
the distinctness. Since $v_P(p_0)=-2n$, away from those six
points the proposed $v^3$ has valuation $4en$, impossible.

On the cover, with $v$ unchanged, we have
$$
 T(\sigma x)\sim T(x),\qquad U(\sigma x)\sim U(x),\qquad
 \frac{W(\sigma x)}{W(x)}
          =p_0^2\left(\frac{v(x-1)}{A_2}\right)^3\sim D^2.
$$
For the first two identities the ratio of the indicated polynomial
representatives is $-8/(x+1)^3$. Thus it suffices to work close to
$x=-3/a$ or $x=\infty$.

At the first, $a^2 H_a(-3/a)=216$. At the second,
$a^2 H_a(x)/(a x)^3$ tends to one. In both cases
$T\sim D^2$, since a unit congruent to one is a cube. In both cases
$W$ is congruent to
$$
                  W_0=(3-a)/(a+3)\equiv(1-\ell)/(1+\ell),
$$
a primitive third root of unity. At the first point $U$ has class
$U_0=-2(a^2-9)/a^2\sim 2a(a^2-9)$; at infinity use the regularized
representative $U/v^6$, of limiting value
$2p_0^4/(a^2(a^2-9)^2)\sim D U_0$. The class of $U_0$ reduces
to that of $-216\ell$.

For any scalar $B$ of valuation prime to three, the local first
readings of $E(B)$ lie in $\langle B\rangle$. This follows already
from $Y(Y+B)=X^3$. If $v(Y)<v(B)$, then $Y+B\sim Y$, forcing
the class zero. If $v(Y)>v(B)$, then $Y+B\sim B$. In the equality
case $Y/B$ must reduce to $-1$ since otherwise $v(X^3)=2v(B)$.
The torsion readings are in the same line. Here both $T$ and $T/D$
generate the ramified line $\langle D\rangle$. A unit belonging to
this line is a cube. Thus $W_0$ must be a cube in the residue
field, or $9\mid P^f-1$, equivalent to $9\mid P-1$ since
$3\nmid f$. Similarly $\ell$ must be a cube, equivalent to $3$
being a cube already in $\mathbf F_P$, as required.

## 2. Explicit soluble examples

In the Hesse form of C09/additive.tex, equation (wildext:hesse),
$$
 D X^3+D^2Y^3+Z^3-h_0V^3+
 \frac{D}{4}\big((a^2-9)V-(a^2+3)Z\big)XY=0,
$$
the following give actual rational points.

* For $a=24$, $H=9\cdot67,\ D=216\cdot134,\ h_0=63/67$.
  Take $(X,Y,Z,V)=(0,-1/2412,1,1)$. Here $P=67$.
* For $a=9/10$, $H=27\cdot103/100,\ D=25029/500,\ h_0=-91/309$.
  Take $(206,20,-927,-927)$ as in C09/result.md. Here $P=103$.

Both primes are $4\bmod9$ and have $3$ a cube modulo $P$.
In both cases $D$ and $\Theta=(a+3\sqrt{-3})/(a-3\sqrt{-3})$
are independent over the sign field. At the two primes over $P$
their valuation vectors are $(1,1)$ and $\pm(1,-1)$. Also
$h_0$ has nonzero valuation modulo three at $7$, where $D$
is a unit. The pure elliptic extra test therefore fails even for
soluble examples with these independence properties. No assertion
about avoiding every other geometric exception is needed.

## 3. Why the pure surface alternative remains open

In the local obstruction of §1 the pure $e$-reading on the genus-two
factor of C09/tangent.md can supply every unit. Indeed
$r_1=(a+3)^3/27,\ r_2=(3-a)^3/27$ are unit cubes with
$r_1-r_2=D/27$. Put
$$
                    z=r_2+(D/27)y.
$$
For integral $y$ with $y,y-1$ units this $z$ is a cube, and
$$
 \frac{(z-r_1)(z-r_2)}{Tz}
       =\frac{D^2}{27^2 T z}y(y-1).
$$
The prefactor is a cube by §1. Choose $y$ with $y(y-1)$ a cube
and $y$ in the desired nonzero unit class. Such residues exist:
on the good elliptic $E(-1)$ over the residue field the first
Kummer map is onto the three unit classes. In fact its rational
kernel of order three makes its cokernel on the finite group have
order three, and the connecting map injects this cokernel into
the residue cube classes. The exceptional ordinates $0,1,\infty$
have trivial regularized class. Lift such a residue arbitrarily.
Then $(z-r_1)/(z-r_2)=(y-1)/y\sim y$. To avoid the nontrivial
first reading of the reference divisor at infinity, subtract the
analogously constructed point for the opposite unit class and,
if necessary, reverse the difference. The two $z$'s are cubes,
so this degree-zero divisor has zero first coordinate and arbitrary
prescribed unit second coordinate. Multiples of the known $D,T$
are already supplied by the elliptic factors. This local construction
does not yield a global point with the required surface reading.

## 4. Obstruction to generic sections with a varying

At the rational parameter point $v=0,x=-3/a$, both readings are
units in the local ring of the smooth cover, with values $U_0,W_0$
as above and $T\sim D^2$ a unit. Any generic elliptic first reading
specializes to a first reading at that point. One can use properness
and the finite étale first division over the good local ring. The
same applies to sums of such readings. A finite extension of the
function field of degree prime to three does not help, by taking
the trace of the point and multiplying by the inverse degree modulo
three on first classes.

For indeterminate $a$, both $U_0,W_0$ have valuation one at
$a=3$ while $D$ is a unit there. Good elliptic first readings
are unramified, hence have valuation divisible by three. This
excludes both generic readings separately over the base curve of
the universal family, even with the trace allowance. The same
argument works for a fixed rational $a$ whenever some $P\ge5$
has $v_P(a^2-9)>0$ not divisible by three. This last argument
excludes generic points only, whereas §1 excludes all good
prime-to-three specializations under its hypotheses.

## 5. A caution on the simplest torsion reductions

Write $s=x(x^2-9)/(x^2-1)$. Then
$$
 T/U\sim D^2(s+27/a)/2,\qquad
 p_0^2 v^3=a(9-a^2)(s+27/a)-216.
$$
Thus $T\sim U D^i$ gives a point on the diagonal cubic
$$
                     B^3+h_0D^i C^3=D R^3.
$$
To check this, write $s+27/a=2D^{i-2}w^3$, multiply the second
equation by $D^2$, use $2a(a^2-9)=D h_0$, and divide by $D$.
Then $p_0^2D$ is a cube and the right side is $-216 D$.
For $i=0,1,2$ these cubics are exactly the three coordinate plane
sections $Y=0,X=0,Z=0$ of the displayed Hesse form, respectively,
up to cube rescalings and signs. For $i=1,2$ divide by $D^i$
to see this. A point over a prime-to-three field on any one of these
smooth genus-one sections gives a rational point on that section,
by taking a divisor of degree one from its trace and the hyperplane
class, then applying Riemann–Roch. These shortcuts therefore already imply a rational point on a
coordinate plane section of the original surface.


## Checks and scope

The script tangent_obstruction_check.py checks the three rational points,
the residue obstructions and all available unit classes at the primes
in §§2 and 7. It also checks the rational identities of §§1 and 5 at
596 nonsingular input pairs. The preceding local obstruction allows the pure
surface term by §3. The global obstruction below treats the extra
requirement that these terms arise on the same global twist.

## 6. Global obstruction for the pure surface alternative only

Despite §3, the additional local surface readings cannot always be
made global. Set
$$
    \ell^2=-3,\quad \zeta=(-1+\ell)/2,\quad
    \Theta=(a+3\ell)/(a-3\ell),\qquad
    \Sigma=\sum_{\substack{P\ge5\\ v_P(H)>0}}
                    v_P(H)\frac{P-1}{3}\pmod3 .
$$
The indicated primes split in $\mathbf Q(\zeta)$. This is the same
tame expression as the one in C09/result.md for the positive
profile, now used in a different test.

**Theorem.** Suppose $v_3(a)\notin\{1,2\}$ and $\Sigma\ne0$.
There is no good specialization over any field of degree prime to
three with $W$ a sum of readings from the two elliptics and a
pure second reading of $F_T$. The obstruction still holds if
$T,D$ may be added freely, and if the first coordinate of the
surface reading is merely in their span. In particular this excludes
the entire sufficient test of C09/tangent.md under these hypotheses.

**Proof.** Let $k$ be the proposed field, $K=\mathbf Q(\zeta)$,
$L=kK$, and consider the cup of $\Theta$ with $W$ over $L$
using $\zeta$ to identify the coefficient modules. At a place
where $\Theta$ is a cube the invariant is zero. We first show
it would also vanish whenever $\Theta$ gives a nontrivial
unramified cubic extension of the local field $L_w$.

Use integral valuations of $L_w$. At such a place the following
valuations are all multiples of three:
$$
       v(D),\qquad v(a),\qquad v((a-3\ell)/2).
                                                               \tag{10}
$$
For residue characteristic at least five, $v(a)\ne0$ would make
$\Theta$ congruent to $1$ or $-1$, hence a cube. Otherwise at
most one of the factors $a\pm3\ell$ has positive valuation.
Their difference of valuations is divisible by three because
$\Theta$ is unramified. This proves (10) in this case. At two,
again $a$ must be a unit. Then both $a\pm3\ell$ have original
valuation one, since $v_2(H)=2$ and each is zero in residue
characteristic two for a rational unit $a$.

At three, if $v_3(a)<0$ or $v_3(a)>3$, then $\Theta$ or
$-\Theta$ differs from one by a term of valuation $>3/2$ in
the original normalization. It is a cube. If $v_3(a)=0$ or
$3$, the same difference has valuation $3/2$ and the character
is unramified. For these facts write the signed unit as
$1+3\ell c$ and take a cube root $1+\ell y$, giving
$y-y^3+\ell y^2=c$. The reduced equation is separable and has a
root in an unramified extension, already in the base residue field
if $c$ has positive valuation. In the case $v_3(a)=0$,
all terms in (10) are units. For $v_3(a)=3$ the normalized
valuations before passage to $K$ are $6,3,3/2$, all divisible
by three after passage to $K$.

The identity
$$
 H_a(x)=\frac{a-3\ell}{2}\left((x+\ell)^3+
                                    \Theta(x-\ell)^3\right)
$$
expresses the parenthesis as a norm from the unramified cubic
extension. Thus $v(T)$ is divisible by three. For $E(B)$
with $3\mid v(B)$, every reading has valuation divisible by three.
Indeed if $v(Y)\ne v(B)$, use the smaller valuation for $Y+B$
in $Y(Y+B)=X^3$, and equality already gives the claim. This
includes the regularized values. Both elliptics therefore contribute
only such classes.

On the surface factor write $r_1=(a+3)^3/27,\ r_2=(3-a)^3/27$
as in C09/tangent.md. These are cubes and their difference
$D/27$ has valuation divisible by three. Scale both and $z$
by a common cube so one is a unit and the other integral.
This preserves both readings modulo cubes. On a point over any
finite extension of $L_w$, outside the four special fibres, let
$$
          A=v(z),\quad B=v(z-r_1),\quad C=v(z-r_2).
$$
We have $B+C-A=0\bmod3$ by the curve equation. If both $r_i$
are units, then $B-C=0\bmod3$. For $A\ne0$ this follows from
equal valuations. For $A=0$ and unequal $B,C$, the smaller of
the two equals $v(r_1-r_2)$, a multiple of three, hence so is
the other. If $r_1$ has positive valuation and $r_2$ is a
unit, then $B-C=A\bmod3$. For $A>0$ use $C=0$; for $A=0$
use $B=0$; for $A<0$ use $B=C=A$, hence $3\mid A$.
Interchanging $r_i$ gives $B-C=-A\bmod3$.

These same implications hold on divisor classes, by taking norms
and sums over closed points. A divisor representative can be moved
off the special fibres by Riemann–Roch, and the rational point at
infinity permits representing rational Jacobian classes by rational
divisors. Consequently if the first surface reading has valuation
divisible by three so does the second. Under the proposed decomposition
this forces $3\mid v(W)$. The invariant of $\Theta$ with $W$
then vanishes by the norm criterion for an unramified cubic extension.

It remains to sum at the ramified places. They can only be above
primes $P\ge5$ with $n=v_P(H)>0$, $3\nmid n$. At either
split place of $K$, take the local degree $ef=[L_w:\mathbf Q_P]$.
If $3\mid e$ the character becomes unramified and the preceding
argument gives zero, which also equals the original invariant times
$ef$. Otherwise the argument of §1 applies unchanged since it uses
only $3\nmid en$ to locate the six residue discs. Thus
$W\sim W_0\bmod\langle D\rangle$ locally.

At the split place with $a\equiv3\ell$, one has
$\Theta D=2a(a+3\ell)^2\sim1$ and
$W_0\equiv\zeta^{-1}$. At the other split place
$\Theta/D\sim1$ and $W_0\equiv\zeta$. Therefore at either place
the local invariant equals the restriction of the invariant of
$D$ with $\zeta$, since the cup is alternating. By the tame
residue formula this is
$$
                    \pm ef\ n (P-1)/3
$$
in $\mathbf F_3$ with the same overall sign at both split places
and at every $P$. Equivalently the residue of the unramified
character of $\zeta$ on arithmetic Frobenius is exactly
$(P-1)/3$, using a cube root of $\zeta$. Summing over all $w$
and all $P$ gives $\pm2[L:K]\Sigma\ne0$, contradicting global
reciprocity. This proves the theorem.

## 7. A soluble counterexample to the elliptic and pure surface tests

Take $a=1/3$, so that
$$
 H=244/9,\qquad D=(2/3)^3\,61,\qquad h_0=-20/61.
$$
The Hesse form of §2 has the rational point
$$
                    (X,Y,Z,V)=(0,81/244,11,-16),
$$
because $9^3+61\cdot11^3-20\cdot16^3=0$.
The independent characters $D,\Theta$ again have valuation
vectors $(1,1),\pm(1,-1)$ above $61$, and $h_0$ has
valuation one at $5$, away from $D$. Here $v_3(a)=-1$
and $\Sigma=(61-1)/3\ne0\bmod3$.
Thus even with the pure surface alternative the sufficient test
cannot capture all soluble examples under these independence
hypotheses. This concerns the stated tangent construction only.
In particular it makes no inference about other twists, other ways
of obtaining the original mark, or any narrower subfamily from
which this parameter may already have been removed.

## 8. The pure surface obstruction at all valuations above three

**Extension of §6.** The same theorem holds for $v_3(a)=1,2$
as well. For this extension use the stated second elliptic point
$Q'$ in C09/tangent.md on the cover, and the ordinary good
specializations with that point defined. The comparison for
$v_3(a)=2$ below uses the local depth argument supplied by C09.

For these two cases write $E$ for the proposed second surface
reading, allowing first coordinate in $\langle D,T\rangle$.
Apply global reciprocity to the cup of $\Theta$ with **$E$**.
Away from three the proof of §6 is unchanged. In particular at
a tame ramified place the other contributions to $W$ are in
$\langle D\rangle$, which pairs trivially with $\Theta$.
In fact this last orthogonality holds identically since
$$
                    \Theta D\sim 1+\Theta^{-1}
$$
by $H=(a+3\ell)(a-3\ell)$, so it also follows from the Steinberg
relation. It remains to show the cup of $\Theta$ with $E$
vanishes at every place over three, including those with degree
divisible by three.

Write $K(B)$ for the local elliptic first readings on $E(B)$
over the local field containing $\zeta$, using valuations
normalized by $v(3)=1$. This space is isotropic for the cubic
Hilbert symbol by local duality for the self-dual isogeny up to
a unit. The explicit point $Q'$ of C09/tangent.md gives
$\Theta\in K(T/D)$ since the factor $\phi$ is a cube on the
parameter cover. Hence $\Theta$ pairs trivially with $T$ too.
We use that two principal units of depths adding to more than
$3/2$ pair trivially. For example the Steinberg relation applied
to $-A(1+B)$, divided by that for $-A$, expresses the symbol
of $1+B$ with $1+A$ by a symbol with $1+AB/(1+A)$, a cube
when $v(A)+v(B)>3/2$.

**Case $v_3(a)=1$.** Write $a=3b$ for a unit $b$. One of
$r_1,r_2$ is a unit cube and the other has valuation at least
three. Suppose the latter is $r_2$, interchanging them and
inverting the second reading if necessary. The signed class of
$\Theta$ has a representative of depth at least $1/2$.
Let $q_z=(z-r_1)/(z-r_2)$ at a curve point over any further
finite extension. Then
$$
       q_z z\sim T(1-r_2/z),\qquad
       q_z z=(z-r_1)^2/(T X^3).
$$
If $v(z)\le1$, the first identity gives zero pairing with
$\Theta$, since $v(r_2/z)\ge2$. If $v(z)>1$, the second
gives zero by $z-r_1\sim1-z/r_1$. Norms and sums therefore
give zero for the second surface reading as soon as the first
pairs trivially, as it does here.

**Case $v_3(a)=2$, projection.** By C09/wild.md the second
surface reading is in $K(TD)$. Explicitly, put $h=r_1-r_2$,
of valuation two. Here both $r_i$ are unit cubes. For a point
with $q_z=(z-r_1)/(z-r_2)$ one has
$$
             (T/h^2)X^3=\frac{q_z}{(1-q_z)(r_1-r_2q_z)}.
$$
If $v(1-q_z)\le0$, replace $r_1-r_2q_z$ by $r_2(1-q_z)$
modulo cubes. If $v(1-q_z)>3/2$, the reading is trivial.
Otherwise change $q_z$ to
$q'=1-(1-q_z)\sqrt{1+h/(r_2(1-q_z))}$, with the square root
reducing to one. This changes it by a term of valuation two and
preserves its class, and $r_2(1-q')^2=(1-q_z)(r_1-r_2q_z)$.
Thus in the nontrivial cases, taking $q'=q_z$ in the first,
$q'(1-q')\sim T/h^2$, yielding an elliptic point with ordinate
$-(T/h^2)q'$. Removing the torsion class and tracing gives the
assertion since $T/h^2\sim TD$.

**Case $v_3(a)=2$, comparison.** Use C09/tangent.md's parameters
$$
 \begin{gathered}
 b=a/9,\quad q=18(a^2+3)/D,\quad t=-p_0^2v^3/(Dq),\\
 G=-27(p_0/q^2)t/(t-1)^3,\qquad
 B=1-G,\qquad T\sim D^2 B.
 \end{gathered}
$$
In these displays $v$ in $v^3$ denotes the coordinate on the
cover. We have $v_3(p_0)=-4,\ v_3(q)=-2$, and
$$
                    t\sim D^2/2\sim (3/2)b^2,\qquad
                    D\sim 4t^2.                                 \tag{11}
$$
Indeed $Dq\sim2$ and $D=2\cdot3^5 b(1+3b^2)$, with
$2(1+3b^2)$ a cube since it is $-1\bmod9$.
In particular the extra $b^2$ in (11) is a principal unit of
depth at least one.

If $v(t)\ne0$, or $v(t)=0$ and $v(t-1)<1/2$, then
$v(G)>3/2$ and $B$ is a cube. Here $\Theta\in K(1)$
already over $\mathbf Q_3(\zeta)$. To recall the argument, the
rational readings of $E(1)$ over $\mathbf Q_3$ are trivial.
For $Y(Y+1)=X^3$, negative or positive $v(Y)$ forces it to be
a nonzero multiple of three, and the adjacent factor or ratio
then differs from one by a cube-trivial unit. If $Y$ is a unit
congruent to $-1$, then $v(Y+1)$ is a positive multiple of
three, with the same conclusion. If $Y\equiv1\bmod3$, the
product is $2\bmod9$, impossible. Thus the local Kummer space
over the sign field has zero invariant part by trace. Its dimension
is two by local duality, the full anti-invariant part of the cube
classes, which includes $\Theta$. Restriction proves the claim
over all larger local fields.

It remains to take $r=v(t-1)\ge1/2$. The local ramification
index is divisible by three by (11). Put $c=\min(r,1)$ and
$m=\max(1-r,1/3)$. The class of $D$ has a representative of
depth at least $c$. The class of $\Theta$ has a representative
of depth at least
$$
                       \min(1/2+c,7/6)=3/2-m.                  \tag{12}
$$
Here are details of the latter assertion. By (11) there is a
local $\xi$ with $3/\xi^3$ a unit of depth at least $c$,
using $2\sim-2$ and $-2\equiv1\bmod3$.
Set $\pi=\ell/\xi$, of valuation $1/6$, so
$\pi^3=-\ell(3/\xi^3)$. After changing its sign, $\Theta$
is a unit of the form $1+b_1\ell+b_2\ell^2+O(\ell^3)$ with
$b_i\in\mathbf Z_3$, by expanding $(1+a/(3\ell))/(1-a/(3\ell))$.
Choose $d_1,d_2$ in $\{0,\pm1\}$ so
$(1+d_1\pi+d_2\pi^2)^3$ agrees through the two displayed
coefficients modulo terms of depth (12). In fact
$d_1^3\equiv-b_1,\ d_2^3\equiv b_2\bmod3$ suffice, since every
cross term has depth at least $7/6$, and replacing
$\pi^3$ by $-\ell$ costs depth at least $1/2+c$.
This proves (12). Hence $\Theta$ kills units of depth $>m$.
It kills $2$ by restriction, since the local degree over the
original sign field is divisible by three, and it kills $B$
by the orthogonality to $T,D$.

For clarity, if two scalar representatives $B,B'$ satisfy
$v(B'/B-1)=\delta>2m$, and $\Theta$ kills $2,B$ and
$K(B')$, then it kills $K(B)$. Consider
$Y(Y+B)=X^3$ with $X\ne0$. If
$v((2Y+B)/B)>m$, use $Y\sim -B/2$ up to a unit of depth
$>m$. Otherwise set $j=v((2Y+B)/B)\le m$. Keeping $X$
fixed, change the square root $2Y+B$ to the nearby square root
of $(2Y+B)^2+B'^2-B^2$, whose ratio is within depth
$\delta-2j>0$ of one. Of the two corresponding ordinates
$Y,-Y-B$, choose the one of smaller valuation, at most
$v(B)+\min(0,j)$. Its change has valuation at least
$v(B)+\min(\delta,\delta-j)$, so its ratio changes by a unit
of depth $>m$. The other ordinate gives the inverse cube class
by the product formula. This proves the comparison, with torsion
handled by $B$.

For $1/2\le r\le2/3$, use $B'=1$, since
$v(G)=3(1-r)>2m$. For $r>2/3$, use $B'=BD'$ with
$D'\sim D$ of depth at least $c>2m$.
Its class is $T/D$, so the actual $Q'$ gives the required
orthogonality. This proves that $\Theta$ kills $K(TD)=K(B)$
in every case, finishing the extension.

## 9. C09 realizes the genuinely mixed pair $(U,1/W)$ for $a=24$

The example with $a=24$ in §2 admits the additional construction
pointed out by C09. At $x=-3/a,\ v=0$ normalize $T=D^2$.
The point $z=126,\ X=-1/72$ lies on the surface-factor curve.
Indeed $r_1=729,\ r_2=-343$ and both sides of its equation are
$-67^2/2$. Its ratio is $-9/7=W_0^{-1}$, precisely the unit
needed up to orientation. The other coordinate of its divisor
relative to infinity is $126/T$ modulo cubes. This is outside
$\langle D,T\rangle=\langle134\rangle$, since $126$ has
valuation one at seven and $134$ is a unit there. At this
specialization $U_0\sim126$ is also impossible as an elliptic
reading by §4 at seven. After adding the torsion adjustment $(T,1)$ to the pair
$(126/T,1/W_0)$ in multiplicative notation, C09 obtains exactly
$(U_0,1/W_0)$ from this single adjusted surface class. Hence the
genuinely mixed test succeeds here. The first coordinate cannot
be erased by the permitted torsion adjustment, which explains why
the pure second-coordinate test fails.
The general obstruction in §8 uses ordinary good specializations
only and does not require this boundary parameter to be among them.
