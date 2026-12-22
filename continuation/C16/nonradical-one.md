# The nonradical length-two discriminant

Continue with C30/compressed.md §1 and repeatedmixed.tex, now with
$v_3(m')=1$. We record local restrictions independent of the
contact-curve construction. Use $\lambda^2=-3$, and normalize
the mod-$\lambda$ form on the three-space to the dot product.
Write $x=t u+\theta a$, with $u=(1,1,1)$,
$a=(1,-1,0)$, $b=(1,1,0)$, $c=e_3$.
Then $x_3=t,\ x_2-x_1=\theta$. The mark is
$$
                  \eta=-t a-\theta b\bmod Z .
$$
Take the repeated lifting $f$ of $z$ such that
$y=(f'-f)/\lambda$ reduces to $c$, with $f'$ the
singleton, and $g$ reducing to $u$. Scaling $z,f,f'$
or retaining a sign on $c$ allows this convention over the
positive group. Set $d=-t$, so the character ratio of the
singleton to the repeated scalar is $1+\lambda d$ modulo
$\lambda^2$. The rows of the complement $T_f$ are
$P=g^\dagger,\ Y=y^\dagger$ with $P\eta=\theta,Y\eta=0$.
All local conclusions below are on the field killing both
signs. A prime-to-three extension for the local mark preserves
the stated rotation dimensions.

## 1. The surface neighbor

On the minority space $W$, write $K$ for the saturated
lattice and split off an orthogonal basis $z_0,a_0$ reducing
to $z,a$, as in repeatedmixed:inertia. Put
$$
                 A=z_0/\lambda,\qquad
                 D=K+\lambda K^\sharp
                     =\mathcal O A+\mathcal O a_0 .
$$
The residual norms of both basis elements are $-1$.
This follows from the norm of $a$ and anisotropy of $W$.
The lattice $D$ is self-dual and stable. For any specified
scalar twist denote the repeated elliptic first digit by $\tau$.
On the positive pro-three group the action on $D$ is trivial
modulo $\lambda$, with first matrix
$$
               S=\begin{pmatrix}
                       \tau+d&\theta\\
                       \theta&\tau+l
                    \end{pmatrix}.                                      \tag{1}
$$
Indeed the discriminant character gives the upper left entry
modulo $\lambda^2$. The image of $a_0$ on $K/\lambda K$
is $a+\theta z$. Orthogonality gives the other off-diagonal
entry with the same sign, since the two norms agree modulo
three. The lower right difference $l$ is independent of
the twist. This calculation only needs the signs killed.
The lattice $D$ can be realized on an isogenous abelian surface
by quotienting by the stable order-three subgroup $D/K$.

Write $\pi$ for orthogonal projection onto $W$. On the
full lattice $T$ its image is $K^\sharp$. On $T_f$ the
image lies in $D$ since all pairings with $z_0$ are
divisible by $\lambda$, using $f\equiv z_0\bmod\lambda T$.
The kernel of $(P,Y)$ on $T_f$ is exactly $K$, and these
two rows jointly surject since their reductions are independent.
In these coordinates the image is precisely the lattice in
$D\oplus\mathcal O^2$ cut out by
$$
                         A\text{-coordinate}\equiv P-Y
                                            \pmod\lambda .               \tag{2}
$$
To verify the signs, choose a lift $G$ reducing to $-b$
with $P=1,Y=0$, and $C$ reducing to $u$ with $P=0,Y=1$.
Both projections to $D$ have zero $a_0$ coordinate modulo
$\lambda$ by orthogonality. If $\pi G=\alpha A\bmod\lambda D$,
subtract the repeated scalar action from that of an element
with $d\ne0$. The difference on $G$ lies in $K$ and
reduces to $\alpha d z$ by (1), whereas rotation sends
$-b$ to $-b+d z$. Thus $\alpha=1$.
The pairing of $G,C$ on the two pure factors is zero, and
$(-b)\cdot u=1$. The norm of $A$ therefore gives
$\pi C=-A\bmod\lambda D$. This proves (2) since the
surface kernel is $K$. In particular
$$
                          \pi\eta=(\theta,d)                              \tag{3}
$$
on reduction, with $z$ mapping to zero.

## 2. Full tame image

Suppose a place away from three has independent $d,\theta$
locally. Suppose also that the mark admits a length-two local
Kummer lift $X_2$ on a twist of the full fivefold, after
a further extension of degree prime to three if required.
This follows from the usual asymptotic tangent argument for
a locally soluble cubic. Then
$$
             \theta\ \text{is unramified},\qquad d\
             \text{is ramified},\qquad \tau=0 .
$$
In addition the minority inertia on the pro-three part is
scalar with character that of the singleton.

Here is the proof. The repeated local first line is spanned
by $\theta$ because $P\eta=\theta$, so $\tau$ is a
multiple of $\theta$. The singleton line contains
$\tau+d$, independent of it. The two projections
$f^\dagger X_2/\lambda,\ (f')^\dagger X_2/\lambda$
coincide since $Y\eta=0$, hence are zero. First kernels
are trivial modules over this local group so the vanishing
is literal. Thus $X_2$ has representatives in $T_f$
modulo $\lambda^2$. The globally integral local projection
$\lambda\pi:T\to D$ applied to $X_2$ has zero first entry
and shortens to (3). This is a first Kummer on $D$.
For this assertion one may clear prime-to-three denominators
in the algebraic isogeny projection, use the quotient lattice
$D$, and multiply by an inverse unit on the first kernel.
Shortening follows by the inclusion of first torsion into
second torsion, with no injectivity requirement on cohomology.

If $\theta$ ramifies, inertia has three-power eigenvalues
in $\mu_3$ on $W$, by the quasi-unipotence argument
in repeatedmixed:inertia. Hence the discriminant
$(d-l)^2+4\theta^2$ of the first matrix on an inertia
generator is a square. This forces $l=d$ there. The
eigenvalues are distinct, and Frobenius commutes with
inertia since the residue size is one modulo three.
The matrices (1) therefore commute with the nonscalar
inertial first matrix and $l=d$ holds on the local group.
If instead $\theta$ is unramified then $d$ ramifies.
The diagonal first inertia matrix must again have $l=d$,
since otherwise Frobenius would have zero off-diagonal
entry. In this latter case the actual inertia is scalar
on $W$. Indeed both eigenvalues are the same cube root
by the first digits, and a nontrivial unipotent isometry
would contradict anisotropy.

In the first case the two columns of (1) are independent
as local classes and span the local first Kummer on $D$.
In fact they are the Kummers of the two first torsions,
and away from three the first Kummer dimension is two.
In their linear combination giving (3), the coefficients
of $d$ force the second column alone, giving $\tau=0$.
This contradicts ramification of $\theta$, since the
standard elliptic with trivial first digit has full rational
three-torsion, good reduction and unramified first Kummer.
In the second case one still obtains $\tau=0$, as follows.
Write $l=d+e\theta$, $\tau=q\theta$. Again the two columns
are independent. Comparing $d$ then $\theta$ gives
$q+e=0$. Thus $\tau$ is unramified, but this last calculation
alone does not imply that it is trivial.


In the second case the scalar inertia character forces
every prime divisor other than three of the repeated
determinant to be the residue characteristic $p$.
Indeed on the potentially good special fibre of $W$
the inertial scalar equality is an equality of actual
endomorphisms, since it holds on the three-adic Tate module.
The argument of repeatedmixed:away therefore gives this
equality at all primes away from $p$. At $\ell\ne3,p$
the pure lattice is split between the characters, and the
scalar difference is a unit, so a repeated discriminant
summand is impossible by gluing. The repeated determinant
divided by three is $-1$ modulo three. Therefore $p$
is inert in the Eisenstein field. But $l-d$ transforms
by $\chi$ on the original sign kernel. Indeed each
diagonal entry of the relative first matrix is unchanged
by the two residual basis signs, and $\lambda$ transforms
by $\chi$. As $l-d$ is unramified locally on the sign
kernel, it vanishes there by conjugation by a lift of
rational Frobenius at this inert prime. This argument is
independent of the additional scalar twist or local
extension, since $l-d$ is a relative character and
restriction of inertia has prime-to-three index. Hence
$e=0$, which gives the claimed $\tau=0$.

With these restrictions, a local Kummer on $T_f$ itself
can be taken with zero $Y$ projection. For this last
statement take a scalar with $\tau=0$. The class
$(\theta,d)$ is the second torsion column of $D$, and
$\theta$ is a first Kummer on the untwisted elliptic.
Choose division vectors in the two rational Tate spaces
giving these torsion cocycles modulo $\lambda$, using
$a_0/\lambda$ on $D$. Their coboundary has values in
$T_f$ by (2), taking the singleton coordinate identically
zero. The residual difference from the desired mark has
values in $Z$. Every central character is a combination
of $\theta,d$ here, hence a coboundary using $a_0,G$.
Both corrections have zero $Y$ entry. The division-vector
description is valid away from three since the three-primary
torsion suffices for the local Kummer at every length.


## 3. Tame cyclic images for the same axis

Fix a local field away from three killing both signs. The following
description concerns $T_f$ with $Y\eta=0$. Write
$\mu$ for the second digit of the untwisted standard elliptic
character in the expansion $1+\lambda^2\mu$ modulo $\lambda^3$.
It is unramified. The scalar first digit is denoted $\tau$
as above. Every local scalar first digit may be prescribed.

A useful calculation is the gluing discrepancy. Represent a triple
of first Kummers on $D,P,Y$ by the coboundary of three vectors
in the rational Tate spaces. If its two elliptic entries are
$\theta,0$ and its surface entry is (3), then the coboundary
is integral on $T_f$ by (2). Its first class there differs
from $\eta$ by $jz$ for a local character $j$. Changing
the division vectors by $\lambda$ times any triple of
first-Kummer division vectors changes $j$ by
$$
                       k_{D,A}-k_P+k_Y.                                  \tag{4}
$$
This follows by reducing modulo $\lambda T_f$ and normalizing
with $\lambda A=z_0$. Differing scalar residuals in $j$
lying in $\langle\theta,d\rangle$ are also removable by
$a_0,G$ as before.

* If both characters vanish there is no mark to lift. If
  $\theta\ne0$ is unramified and $d$ is proportional to
  it the mark is unramified. Choose $\tau=0$. The inertia
  is trivial on the rational Tate spaces. Indeed (1) on inertia
  is $\operatorname{diag}(0,l)$. If its entries differ they
  contradict commutation with the nondiagonal Frobenius first
  matrix. Equal zero digits force the actual inertia to be
  trivial by the eigenvalue and anisotropy argument. Thus the
  unramified Kummers apply on $T_f$, and the third linear test
  $\theta\cup(YX_2/\lambda)$ is zero locally.

* If $d\ne0,\theta=0$, choose $\tau=d-l$. The second column
  of (1) gives (3), and both elliptic first entries may be
  taken zero. If $d,l$ are independent then $\tau,\tau+d$
  span the local character space and suffice in (4). If
  $d,l$ are dependent with $d$ unramified the previous
  argument gives trivial inertia. In the remaining ramified
  cases where one of $\tau,\tau+d$ is zero, its first line
  is the unramified line and again (4) suffices. This leaves
  $\tau=d,l=0$ with $d$ ramified. Take the division vector
  $a_0/\lambda$ on $D$. At a Frobenius $F$ adjusted to
  kill $d$, its relative matrix is $1\bmod\lambda^2$.
  Commuting with inertia, whose first diagonal entries differ,
  forces its digit in order two to be diagonal as well.
  Thus the central discrepancy is zero at $F$ and hence a
  multiple of $d$. There is no third linear test here.

* Suppose $\theta$ is ramified and $d=c_1\theta$, with
  $c_1=0,1,-1$. As in §2, $l=d$. The first elliptic
  projection forces $\tau$ to be a nonzero multiple of
  $\theta$. If $c_1=0$, the first matrix on $D$ has
  rank one on inertia. Only its image line can occur in
  the inertia of a local Kummer. To see this, the inertia
  eigenvalues have distinct first digits, so the eigenlines
  split the integral $D$ by the projectors formed from
  $(R-1)/\lambda$. The line with zero digit has trivial
  inertia and is stable under Frobenius. A torsion division
  vector contributes no inertia on that line. The required
  vector $(1,0)\theta$ lies outside the image line, so
  **the normalized compression fails in this case**.
  This is a local obstruction to this compression only.

  If $c_1\ne0$ and $\tau=d$, the sole ramified line is
  spanned by $(1,-c_1)$, which again excludes
  $(1,c_1)\theta$. Thus $\tau=-d$ is necessary. It
  also suffices. The matrix on $D$ is then
  $\theta\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$.
  Take division vector $(c_1 A+a_0)/\lambda$ on $D$
  and $-c_1/\lambda$ on $P$, with a compatible scalar
  basis, and zero on the singleton. At a Frobenius $F$
  killing $\theta$, the relative matrix on $D$ after
  removing the repeated scalar is $1\bmod\lambda^2$.
  Its order-two digit is skew by unitarity. It commutes with
  the displayed first matrix, so is zero. Consequently the
  discrepancy $j(F)$ equals
  $$
                   c_1\mu(F)-(-c_1)\mu(F)=-c_1\mu(F).
  $$
  Use the unramified line of $Y$ in (4) to remove it,
  then remove any remaining inertia discrepancy by $a_0,G$.
  The resulting local lift gives
  $$
          \operatorname{inv}(\theta\cup(YX_2/\lambda))
                          =\operatorname{inv}(d\cup\mu) .                 \tag{5}
  $$
  This value cannot be altered at this scalar. The first
  Kummer on $D$ has dimension two and is generated by
  the two torsion columns, and the first line of $P$ is
  ramified. Thus neither of these supplies an unramified
  Frobenius change to (4). More explicitly, any other
  division vector with the same first entries differs from
  the one chosen by $\lambda$ times a triple of first
  division vectors, by literal division of the difference
  of coboundaries. Its central discrepancy is zero since
  the mark itself is fixed, and so its $Y$ shift in (4)
  is zero on the adjusted Frobenius.

With descent of the signed scalar convention, the necessary
third-test contribution of the standard compression at all
the tame places is therefore the sum of (5) on the common
ramifications. This calculation assumes the exceptional case
$d=0,\theta$ ramified does not occur. It leaves a local
calculation at three and a global sum, as well as the choice
of an axis in the exceptional case.
