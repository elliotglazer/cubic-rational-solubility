# How many mixed fourth tests survive free last-letter corrections?

The following bound concerns an ordered odd scalar point, one active
tame place, and the non-affine coupled ranks. It is a restriction on
a proposed way of removing the unknown scalar pairing in
[C22/auxiliary-middle.md](../C22/auxiliary-middle.md), equation (3).
It makes no assumption that this pairing is arithmetically arbitrary.

## Statement

Write $B$ for the first group on the threefold in the signed $B$
grade. Its rows are $(m,fx+gz)$ with odd middle $m$ and additive
plane $x,z$. Use the normalization
$$
  t_e=(\sigma,-f\alpha),\quad \sigma=\tau+\rho,\qquad
  G_\alpha=(0,g\alpha).
$$
Take the following local hypotheses as in
[C14/auxiliary.md](../C14/auxiliary.md) and
[C14/single-active.md](../C14/single-active.md).

1. On a list of coupled sites, $\rho=0$, $\beta=r\alpha$,
   $y=s\tau$ and $\alpha,\tau$ are nonzero. Over the plane
   $u f\alpha+v g\alpha$ the unique first middle is $-u\tau$.
   The columns $1,r,s$ have rank three over $\mathbf F_3$.
2. A direct site has $\alpha=\beta=0$ and pure middle line
   $\langle\sigma\rangle$, with $\rho$ nonzero unramified and
   $\tau$ ramified. This site is unnecessary when $\rho=0$
   globally.
3. At one active site $\alpha=\tau=\rho=y=0$ and $\beta\ne0$.
   A pure $g\beta$ first row with zero middle is impossible.
4. The group $B$ contains $t_e,G_\alpha$ and a row
   $H=(h,-f\beta+k g\beta)$ with $k\ne0$.

Put
$$
  W=B/\langle t_e,G_\alpha\rangle,\qquad
  \mathcal L=\{(m,fx+gz)\in B:
   x\in\langle\alpha,\beta\rangle,\ z\in\langle\alpha\rangle\}
                      /\langle t_e,G_\alpha\rangle .
$$
These are precisely the candidate first rows for changing the third
letter by a global middle, the genuine scalar $\alpha$ in either
plane direction and the bottom coboundary on $f\beta$. This is the
situation after any ordered $Y$ change and active or donor correction
have been used. Enlarging the collection of permissible changes up
to this entire $\mathcal L$ can only help in the following bound.

Write $\pi:W\to H^1(k,\mu_3)/\langle\tau,y,\sigma\rangle$
for the middle coordinate modulo the original scalar first
characters and the middle torsion digit. Then
$$
    \dim\pi(W)\ge\dim\mathcal L+1.                             \tag{1}
$$
In particular for **any** linear map $c:\mathcal L\to W^*$, the
subspace $R=\bigcap_{l\in\mathcal L}\ker c(l)$ satisfies
$$
                       \dim\pi(R)\ge1.                         \tag{2}
$$
This includes the primary pairings against all the allowed
last-letter changes, even if the primary form is degenerate.

## Proof

Each class of $\mathcal L$ has a representative $(m,c f\beta)$
by subtracting $t_e$ and $G_\alpha$. If
$m=A\tau+B_0 y+C\sigma$, its coupled entries imply
$$
                      A+C+B_0s=-cr .
$$
Hence $c=B_0=0$, $A+C=0$. The row is now pure middle $C\rho$.
The direct site excludes nonzero $C$ by the independence of the
unramified and ramified lines. When $\rho=0$ the row is zero anyway.
Thus $\pi$ is injective on $\mathcal L$.

Suppose $\pi(H)\in\pi(\mathcal L)$. Subtracting the same kind of
representative yields a row
$$
                (A\tau+B_0 y+C\sigma,\ -(1+c)f\beta+k g\beta).
$$
The coupled entries say $A+C+B_0s=(1+c)r$, giving $c=-1$.
At the active place its middle is zero, while the plane is
$k g\beta$. This contradicts hypothesis 3. Thus $\pi(H)$ adds
one independent dimension, proving (1). The codimension of $R$
is at most $\dim\mathcal L$, proving (2).

## Why the mixed row is forced in one common strategy

Suppose the only remaining unprescribed local change in $gW_\alpha$
is the unramified direction at the active place and it must be
payable for every value there. Assume $g\beta$ is pure elsewhere
and $\alpha$ is genuine. If adding $f\beta$ to the last letter
together with an arbitrary global middle solves the change, its
unit difference gives a global row $(m,c f\beta+g\beta)$ in $B$.
Indeed outside the active site add the locally pure $g\beta$,
and at that site the proposed payment is exactly the first
membership. Global changes by $t_e,G_\alpha$ can be removed as
above. If $c\ne0$ this gives hypothesis 4 after scaling. If $c=0$,
use $H=(m,g\beta)$ instead. The same proof gives $c=0$ in the
subtraction step and the same contradiction. This argument is
conditional on the stated freedom of the active variation and the
absence of another unused change of the second letter.

Consequently adding arbitrary pure middle rows or first rows on
$f\beta$ cannot make all the surviving testers have middle in
$\langle y,\tau,\sigma\rangle$. The bound covers only this linear
remedy. A direct calculation of the mixed fourth value, a relation
between two unknown secondary values, a further genuine scalar
direction, or a method prescribing the active third letter need not
obey that proposed restriction.
