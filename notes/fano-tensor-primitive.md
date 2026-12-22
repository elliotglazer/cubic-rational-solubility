# Two-digit completion for the scalar case

Calculation, 2026-12-22. The global step and its local cost
are given here. The mixed-block comparison is separate.

## 1. Coefficients

Use the signs of fano-two-primes-elliptic.md. Let $T$ be the rank-one
$\mathcal O=\mathbf Z_3[\zeta_3]$ elliptic Tate lattice with the sign
making $T/\lambda$ additive, taking the quadratic companion if necessary.
Use the ordinary elliptic local conditions
$A_v\subset H^1(k_v,\mathbf F_3)$ and $B_v\subset H^1(k_v,\chi)$.
They are exact annihilators. Assume globally
$$
 A=\langle\alpha,\beta\rangle,\qquad B=\langle\tau\rangle,
$$
where $\tau$ is the connecting class from the invariant generator in
$$
 0\longrightarrow\chi\longrightarrow T/\lambda^2
       \longrightarrow\mathbf F_3\longrightarrow0.
$$
In particular $B$ maps to zero in $H^1(k,T/\lambda^2)$.
The ordinary local three-Kummer image $L_v\subset H^1(k_v,T/\lambda^2)$
projects onto $A_v$, and its preimage in the bottom character is
$B_v$, by the Kummer sequences of the two isogenies. Use the principal
polarization to identify the dual with itself. The $L_v$ are
self-annihilating by local duality.

Write $g x=h_g\vartheta_g x$ on $T$, with $\vartheta_g$ conjugating
coefficients at negative elements and $h_g=1\bmod\lambda$.
Take $F=\bar T\otimes_{\mathcal O}\bar T$, with coefficient conjugation
of both actions. Its operator is $\bar h_g^2\vartheta_g$ and
$\bar h_g^2\equiv h_g\bmod\lambda^2$, since $-2\equiv1\bmod3$.
Thus $F/\lambda^2=T/\lambda^2=T/3$. A cubic twist changes both
operators by the same scalar since $\bar\zeta^2=\zeta$.

## 2. Completion from a low primitive

Let $S$ contain all old and twisting places, the infinite and 3-adic
places, and the ramification of the data. Assume $\chi$ is globally
nontrivial. Add two good inert primes $u_1,u_2$ at which the evaluations
of $\alpha,\beta$ are independent. Chebotarev permits these choices
since the additive field and the sign field are disjoint. No twist
is made there.

Take a two-cocycle $C$ with values in $F/\lambda^4$ and a global
one-cochain $Z_{01}$ with $d Z_{01}=C\bmod\lambda^2$, both on the
group unramified outside the original $S$. At every original place
require a local one-cochain $Z_v$ with $d Z_v=C$ through $\lambda^4$
and agreeing literally with $Z_{01}$ through $\lambda^2$.

**Claim.** There exists a global $Z$ through $\lambda^4$ with
$dZ=C$, unramified outside the enlarged set,
$Z\bmod\lambda^2=Z_{01}$, and
$$
                 (Z-Z_v)/\lambda^2\in L_v
$$
in cohomology at all original places. Its third digit therefore
agrees with the prescribed one modulo $A_v$ and is unramified at
both added inert primes. The fourth digit may ramify there.

**Proof.** Lift $Z_{01}$ to any cochain $Z_*$ on the original group,
and put $R=(C-dZ_*)/\lambda^2$ with coefficients $T/3$. This is a
two-cocycle since $\lambda^2=-3$ is rational. At original places
it has primitives $(Z_v-Z_*)/\lambda^2$. At the added primes it is
unramified and hence has unramified primitives.

The dual group to the local prescription $L_v$ at the original
places and free at the two added primes consists of ordinary
three-Selmer classes zero at these two primes. Any such class
projects into $A$ and hence projects to zero by independence.
Its preimage in $H^1(k,\chi)$ belongs to $B$ by local compatibility.
The connecting sequence then makes the original class zero.

Apply finite Poitou--Tate to $T/3$ over the enlarged set.
First, the kernel of the local maps in degree two is dual to the
strict kernel in degree one, a subgroup of the zero group just
computed. Thus $R$ is a differential. Second, any differences
between one global primitive and the local ones can be corrected
by a global cocycle modulo the prescribed images. Indeed the
annihilator of the global image plus these local images is exactly
the image of the same dual group. Taking the corrected primitive
$W$ gives $Z=Z_*+\lambda^2 W$. At a good inert prime the additive
$H^1$ is unramified because the residue order is $-1$ modulo three.
This proves the claim.

This proof works with any coefficient lattice stable under the
semilinear action and identified with $T/3$ through two digits.
The choice of $F$ above is useful for the specific cocycle
$C=X\cup Y$ of two genuine elliptic Kummer vectors with conjugated
coefficients.

## 3. The fourth local digit is a real condition

Suppose the two low digits are given literally. The obstruction
at $v$ to lifting them through four is $[R_v]\in H^2(k_v,T/3)$,
dual to the rational three-torsion. If $\chi_v$ is negative and
$\tau_v\ne0$, then the connecting sequence gives no invariants
in $T/3$, so there is no obstruction. If $\chi_v$ is negative
and $\tau_v=0$, there is an invariant additive line and this
argument does not apply. At a split place with $\tau_v\ne0$ the
only invariants are the bottom character. Consequently
$H^2(k_v,T/3)\to H^2(k_v,\mathbf F_3)$ is an isomorphism, so
existence of some local third digit suffices for existence of
some local full lift through four.

If the third digit is also prescribed modulo $A_v$, the situation
is finer. Given one full local solution, the possible differences
on that digit form the image of $H^1(k_v,T/3)$ on the additive
component, precisely
$$
          \ker\big(x\longmapsto \tau_v\cup x\big).
$$
This follows directly from the connecting sequence. In particular,
at a split place away from three with ramified $\tau_v$ this image is
the line $\langle\tau_v\rangle=A_v$. At negative places over three
with nonzero $\tau_v$ it has codimension one. Thus one cannot claim
arbitrary control of the third digit there. This restriction also
explains why solving a one-digit problem directly can impose the
additional global test $\tau$.

For completeness, at a split place away from three with ramified
$\tau_v$, write $U=(\bar h-1)/\lambda$ in the conjugated elliptic
lattice. Locally the characters on coefficients are linear.
Inertia acts through the nontrivial cubics, so all local integral
elliptic Kummer cocycles in $\bar T$ are $aU+du$ with $a$ an
integer and $u\in\bar T$: the local pro-three group is its
three-primary torsion and this is the single kernel line. For
$X=aU+du$, $Y=bU+dv$ in these coordinates one local integral
primitive of $X\cup Y$ is
$$
          Z^*=-ab\,U^2/2+u\cup Y-aU\cup v,
$$
where $U^2$ is pointwise. This is a direct differential calculation.
All integral $F$ primitives differ from it in cohomology by a
multiple of $(\bar h^2-1)/\lambda$. Indeed the inertia cohomology
of the rational lattice is zero and the invariant space vanishes,
so local cohomology of the integral lattice comes from invariants
of the divisible quotient, precisely one kernel line. Therefore
the residual primitive must agree with $Z^*$ modulo $\tau_v$.
An independent unramified central character would violate this
condition. It cannot be discarded without a separate correction.
