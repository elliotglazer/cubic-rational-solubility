# Prescribing a fixed auxiliary scalar ratio

This gives the initial arithmetic choice requested for the C22 and C14
auxiliary comparison. In the signed rational diagonal model write
$\tau$ for the first digit of the geometric scalar $E$, and
$\sigma=\tau+\rho$ for the middle torsion digit. We construct a
fixed odd character $\psi$ and a second scalar $E'$ with digit
$\sigma'=\tau+\psi$. The middle digit on the threefold is still
$\sigma$. Subsequent common switches act on $\tau$ and hence also on
$\sigma,\sigma'$, leaving $\psi$ fixed. The initial indices are
$$
                  d_E=1,\qquad d_B=0,\qquad d_{E'}=2 .           \tag{1}
$$
This construction does not presume any rational point on $E'$.

## 1. Initial field and old scalar

Use the local conditions and degree conventions of
[equal-one.md](equal-one.md), keeping the prescribed sign-split
original comparisons of total degree $4a$, $3\nmid a$. Replace its
single positive adjusted elliptic place at three by the following
three places.

* One negative-excess place of [C14/ordinary.md](../C14/ordinary.md)
  §3. For integral close pairs this is the degree $27$ place of
  [unit.md](unit.md), (3)–(4), with $l=9$, including the boundary
  adjustment. It has $d_{F}(E)=9$ and one missing plane direction
  on the external axis. For a pole take the degree $27$ place of the
  last section of that note, with $d_F(E)=8$. For one isolated
  integral pair take [donor.md](donor.md), (1)–(2), of degree
  $9$ with $d_F(E)=0$. In all cases $\Delta_F=-1$. The latter
  two have no missing plane direction. Denote the degree by $m$
  and the indicated local scalar index by $j$.
* Two copies of the explicit field of equal-one.md with $e=27$,
  $l$ an arbitrarily large odd multiple of three, and $t=1$.
  Each has adjusted elliptic contribution $l/2$, zero excess
  and both full scalar plane directions.

For the remaining degree at three use split copies of the sign
field of the first donor. For the two close pairs reset its
coefficient to zero in additive notation to give all three
scalar conditions. The same option is available for the pole by
the two rescaled pairs. For the integral isolated pair keep the
coefficient of donor.md, (1). These split copies have no deficits.
For a sufficiently large odd common supplementary degree $M$
divisible by $m$, $M-m-54l$ is divisible by $2m$. Use that many
remaining degrees at three. As in equal-one.md, also take $M$
divisible by the odd filler degrees at all other old places. Realize
one number field $k$ of degree $4a+M$ with one real place, disjoint
from the fixed line and sign fields and any other initially specified
finite extension. All constant fourth precautions of that schedule
are retained. The local comparison on the negative donor, including
any missing $g$ correction, is a separate condition of the graph.

With $s$ nonsplit tame fillers of index $-1$, the preliminary
geometric indices are
$$
  d_E=1+l+j-(m+1)/2-s,\qquad d_B=d_E-1 .
$$
Hence $l$ may be chosen in advance to leave at least one good
negative equal decrement. Use exactly $l+j-(m+1)/2-s$ decrements,
keeping one of them, denoted $r$, distinguished. Here and throughout,
choose negative decrements at good primes killing the line action,
so $\alpha_r=\beta_r=\rho_r=b_r=0$, while $\tau_r$ is nonzero
ramified. A finite list of desired direct positive primes may be
prescribed before the scalar approximation. At these primes take
$\alpha=\beta=0$, an unramified $\rho,b$ and ramified $\tau$.
Both geometric indices there are zero. The final positive ray
correction for the geometric scalar can kill $\rho,b$ as well as
the lines, by equal-one.md. This constructs $\tau$ globally before
choosing $\psi$.

## 2. Prescribing the auxiliary ratio

Choose a finite set $S$ containing the primes above three, all old
supports including the preceding scalar ray correction, all line
ramification, all bad places, and any desired additional unramified
recording places. Work with a chosen subset $D$ of the direct
positive primes of §1. Prescribe local Kummer classes
$$
 \psi_v=\begin{cases}
      \rho_v & v\in D,\\
      -\tau_v& v=r,\\
      0& v\in S\setminus(D\cup\{r\}).
     \end{cases}                                               \tag{2}
$$
At every place with a nonzero prescription both $\alpha,\beta$
vanish locally. There exists a global $\psi$ with exactly these
localizations, ramified outside $S$ at just one positive prime $u$,
where
$$
                  \alpha=\beta=\rho=b=\tau=0 .
$$
One may simultaneously require vanishing of any other fixed old odd
characters, including those whose ramification has been placed in
$S$. For additional additive characters the same holds provided
their total local pairing with (2) is zero.

Here is the ray argument with its compatibility condition. Choose
$z_0\in k^\times$ realizing (2) by approximation, and let
$I=(z_0)^S$ be its outside ideal. Use the exponent-three quotient
$R$ of the ray class field with modulus supported on $S$, deep enough
that its principal ray generators are cubes locally at $S$.
For each required additive character the Artin pairing with $I$
vanishes by reciprocity and (2). Enlarge the modulus to include
its conductor. Take the joint elementary character extension with
the sign, the required additive characters and the indicated odd
characters. Its maximal abelian exponent-three subextension comes
only from the additive characters. Indeed the positive subgroup
is elementary abelian, the sign fixes its additive quotient and
acts by inversion on its odd quotient. The latter therefore lies
in the commutator subgroup. Thus $\operatorname{Art}_R(I)$ acts
trivially on the intersection. Choose a fresh prime $u$ with this
Artin symbol in $R$ splitting completely in the joint character
extension. Chebotarev gives this condition, and $u$ may avoid any
other prescribed finite set. Then $uI^{-1}=(z_1)J^3$ outside $S$,
with $z_1$ a principal ray generator. The class $\psi=[z_0z_1]$
has the required localizations and outside valuation one modulo
three at $u$ and zero modulo three elsewhere. If one uses the
opposite coefficient convention for the scalar parameter, take
the inverse ratio to implement this same first digit.

The local index changes are now immediate. At $r$, $E$ has
nonzero ramified digit and additive condition zero, whereas $E'$
has zero digit and the full unramified additive line. The change
is $+1$. At $u$, $\sigma'_u=\psi_u$ is ramified, but the sign
splits, so both scalar indices are zero. At $D$ the two ramified
digits are $\tau,\tau+\rho$, and again both indices are zero.
Everywhere else in $S$ the scalars agree. At unrecorded places
both have unramified good conditions, even if their unramified
digits differ. The global kernel differences agree. This proves
(1). The two additive characters $\alpha,\beta$ remain first
classes on $E'$. At $r,u$ the prescribed comparison, $y,h$ and
other distinguished rows can be zero. On $D$ the auxiliary odd
line equals the threefold middle line $\langle\sigma\rangle$,
allowing a prescribed $h_v$ on that line. On original coupled sites
the auxiliary scalar remains the original scalar, so the analogous
entry $h_v=(\beta(I)/\alpha(I))\tau_v$ is again admissible.

## 3. Consequences and scope

The differential for the revised fixed primitive is
$$
 d\kappa'=(\psi-\rho)\cup\beta+b\cup\alpha+\alpha\cup y .
$$
The new product $\psi\cup\beta$ is locally zero at every place.
At $S$ this follows from (2), at $u$ from the imposed splitting,
and elsewhere from unramifiedness. Thus whenever the original
$\kappa$ exists one may choose $\kappa'$ by the same degree-two
injection, enlarging the old support if needed. For the actual
middle cochain this gives
$d(m-\kappa')=-(\tau+\psi)\cup\beta$.
Later common changes $\tau\mapsto\tau+\xi$ preserve that identity
with the new middle cochain and the fixed $\psi,\kappa'$.

If a later prime operation requires additional additive zeros at
$u$, those must satisfy the compatibility condition of §2 before
the ray construction. An arbitrary list of such zeros would not
follow from the two line-character tests. The argument proves the
initial indices, splitting and local first data. It does not prove
existence of a global $h$ with the indicated entries, exact scalar
or threefold first groups, or higher matching on the terminal twist.

## 4. If the auxiliary torsion itself supplies the odd middle

There is a useful variant when the proposed row has the form
$H=(\tau+\psi,-f\beta+k'g\beta)$. Now the desired initial entries
$h_v$ of its middle at the old sites prescribe $\psi_v=h_v-\tau_v$.
For instance use $h_v=r_v\tau_v$ on coupled places,
$r_v=\beta(I)/\alpha(I)$, and $h_v=\tau_v+\rho_v$ on the direct
sites with $\tau_v$ ramified. Use zero $h_v$ on a wild donor where
all marked first classes vanish. Assume each prescribed difference
pairs trivially with $\alpha_v,\beta_v$. This holds in the displayed
examples by cyclic isotropy or by the zero entries and whenever
$h_v=0$ by dual torsion on the original scalar. Then the same ray
construction produces $\psi$ with those localizations, with just
one additional positive ramification at $u$ as in §2. On a coupled
site the auxiliary scalar keeps $\beta$ in its first condition.
Indeed either $r_v\ne0$, so the two torsion lines agree, or
$\beta_v=0$. In the latter case $\alpha$ need not remain in the
auxiliary condition. At other changed sites retention of $\beta$
must be checked if needed. The primitive of §3 still exists.

The initial prescription $\tau_u=0$ of §2 by itself would be
inappropriate for this version. It would leave a ramified middle
on a good unramified threefold. Rectify it before globalizing any
further rows. Choose an odd character $\omega$ trivial at all
original sites in $S$ and equal to $\psi_u$ at $u$. Require just
one more positive ramified prime $v_0$ killing
$\alpha,\beta,\rho,b,\tau,\psi$. This is exactly the argument of
§2, since both additive characters vanish at $u$. Use
$\tau_1=\tau+\omega$ as the geometric scalar. At $u$ the geometric
middle line is generated by $\psi_u$ and the desired middle is
$2\psi_u$. At $v_0$ both are generated by $\omega_{v_0}$.
All marked characters vanish at both places, so these rows are
genuine local torsion multiples. The scalar and threefold
indices are unchanged since both new sites are positive. At an
unrecorded site with all data unramified the first conditions
are unramified. Thus no uncontrolled third ramification of either
scalar is involved. Equivalently choose the initial local data
first, globalize $\psi$ and then globalize the geometric scalar
with that prescribed value at $u$ and its final positive ray
correction killing $\psi$.

In this version only $d_E=1,d_B=0$ is asserted without further
conditions on the old $h_v$. The auxiliary index must be recomputed
if $\psi_v$ was changed on nonsplit or wild summands. In any
subsequent common switch with character $\xi$ the new row differs
from the genuine first torsion row by the **fixed** class
$$
 (\tau_1+\xi+\psi,-f\beta+k'g\beta)
       -(\tau_1+\xi+\rho,-f\alpha)
       =(\psi-\rho,f(\alpha-\beta)+k'g\beta).
$$
This identity uses the normalization $t_e=(\sigma,-f\alpha)$.
At subsequent direct ramified primes the imposed condition
$\psi=\rho$ suffices for the zero-plane first membership there.
It is compatible with prescriptions killing both odd characters.
