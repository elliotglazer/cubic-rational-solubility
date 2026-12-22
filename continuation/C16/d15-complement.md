# Removing the two excess directions in the determinant-15 case

This is an alternative to the prime-value criterion in C16/d15.md §5.
The latter remains available. The present route has an unresolved
local calculation at three. Use the geometric identifications of
that note, especially $H(f,g)=\lambda,\ y=(f'-g)/\lambda$.
We give a sufficient compression and a precise local test.

## Projection

Set $T_0=\ker f'{}^\dagger\cap\ker g^\dagger$.
It is the saturated lattice of the connected threefold with one
majority elliptic and the mixed surface. On $T_{f'}$ the map
$$
             Q_0=1+f\,g^\dagger/\lambda=1+f\,y^\dagger
$$
is integral, Galois-equivariant and projects to $T_0$. Indeed
$g^\dagger f=-\lambda$ and division by $\lambda$ corrects
the relative negative sign of the two axes. The identity on the
right uses the conjugate-first convention. Put $P=f^\dagger$
and $\eta_0=Q_0\eta$, where $\eta$ is the line cocycle based
in the 12-grid. Its residual projection to $f'{}^\dagger$
is zero. Write $x=-d u+\theta a$, with
$u=(1,1,1),a=(1,-1,0),b=(1,1,0),c=e_3$, and $v=b-c$.
With $\bar f=u,\bar g=\bar f'=z,\bar y=-v\bmod Z$, we have
$$
  \eta=d a-\theta b\bmod Z,\quad
  \eta_0=d a+\theta v\bmod Z,\qquad P\eta_0=\theta .
$$
In fact $\eta_0=\eta-f\theta$ on the first kernel.
Thus any Kummer realization of $\eta_0$ on $T_0$
makes $\eta$ Kummer on the original fivefold on the same
scalar, by applying $1+fP$. Conversely, any local contact
lift on $T_{f'}$ gives a local solution by $Q_0$.
On the first kernel $M_0=\langle a,v,z\rangle$
the rotations send $a\mapsto a+\theta z$,
$v\mapsto v+d z$, with signs $\chi,\chi\delta,\delta$
on $a,v,z$, respectively. This is a smaller space than
the one in C30/compressed.md. In particular the residual
characters of the rotation group on dual tests have only
the two independent symmetric tests $a^2,P^2$. The
polarization restricted to $M_0$ gives $a^2$ up to sign.
Both tests lift integrally. The calculation of that note
applies with the two-dimensional space $\langle a,v\rangle$
in place of its E and the full dual plane of rotations.
For example the residual cocycles $T:A\to E^\vee$
satisfying the symmetry condition and the two signs are
diagonal in the coordinates $d,\theta$, with d sent to
the dual of a and $\theta$ to P. The inclusion removed
by the coboundary from $z^\vee$ has sign $\delta$.
The affine alternating test is again the scalar coordinate
wedged with the a row, hence the third-layer obstruction.
The parity argument subtracts a single elliptic as in
prymparity:main. The other two elliptics are isogenous to
one another over the positive field and differ locally at
most by the sign twist globally, so have equal rank.

## The integral lattice

Denote the mixed lattice by K and its self-dual neighbor
$D_*=K+\lambda K^\sharp$ as in C16/nonradical-one.md.
Choose $A_*=z_0/\lambda,a_0$ reducing from $z,a$
respectively. On the positive group the relative first digit
of the singleton is
$\psi=x_3=-d$, because the divided vector
$h=y+f$ reduces to $-c$. This sign is important when
comparing C16/nonradical-one.md, which used a vector above
$+c$. In the coordinates of C30/parameter.md the ratio
of the singleton to the repeated axis has the cube-root
class $[D]$ in the convention $\zeta$ acts as $\zeta$
on the majority tangent. Indeed the coefficient $s=h-m$
of the distinguished differential in C30/parameter.md §3
transforms by the inverse character, since the adjoint
conjugates the scalar. Its multiple Z there has $Z^3=r$,
and $[r]=-[D]$. Thus the model $Y(Y+T)=X^3$ for the
repeated elliptic corresponds to $Y(Y+T/D)=X^3$ for
the singleton. This is independent of the choice of sign
on the generator of the order-three deck group.

In P and mixed projection coordinates the lattice of $T_0$
is
$$
       \{(p,\alpha A_*+c_0 a_0):\alpha\equiv-p\bmod\lambda\}.
                                                                  \tag{1}
$$
Indeed for $g^\dagger=0,\ f^\dagger=p$ the repeated
projection is $(2f/5+\lambda g/15)p$.
Its product by $\lambda$ has first value $pz$.
Consequently the remaining product by $\lambda$ has first
value $-pz$, giving the displayed congruence.
The projection P is onto because $P(v)=1$. Its kernel
is precisely K, proving equality. The norm of $A_*$
is $-1$ modulo three by comparing the norm of v with that
of its repeated projection $2/5\equiv1\bmod3$.
In particular on this polarized surface the first matrix
and projected mark are
$$
 \begin{pmatrix}\tau-d&\theta\\ \theta&\tau+l\end{pmatrix},
 \qquad
                       (-\theta,d).
$$
Here $\tau$ is the repeated first digit and l is the
relative second diagonal character. The proof is the
rotation and discriminant calculation in C16/nonradical-one.md.
In particular $l+d$ pairs trivially with $\theta$
locally by the off-diagonal second digit.

## A local test

For a fixed local scalar it suffices that P and $D_*$
admit the respective first Kummers $\theta,(-\theta,d)$,
and that the discrepancy in the last line Z be removable.
Indeed choose compatible Kummer cochains at all precisions on
the two factors. Their first readings are literal on the
subgroup killing the signs and can be made literal everywhere
by correcting coboundaries. Their pair lands in (1), hence
gives a local Kummer there by isogeny and the integral
preimage property. The remaining difference from $\eta_0$
is a Z character. Allowing a shift by $\lambda$ times
the opposite-sign Kummers of the two components gives the
two first reading spaces
$$
               K_P^{\rm opp}+\operatorname{pr}_{A_*}
                                     K_{D_*}^{\rm opp},        \tag{2}
$$
and changes of residual frame also allow d. This follows
by multiplying the failed congruence in (1) by $\lambda$.
When checking a scalar defined over the local ground field
one may perform these tests over the extension killing the
signs and average back. All such extensions have degree
prime to three.

At tame places with $d,\theta$ both unramified and
$\theta\ne0$, use $\tau=0$. Inertia on $D_*$
must be trivial by commutation with the first matrix of
Frobenius, followed by the finite inertia argument in
C16/nonradical-one.md. The unramified lifts work, and
unramified discrepancies are removable using the P line.
If both characters vanish there is no mark.

At $d$ ramified with $\theta=cd,\ c=\pm1$, use $\tau=-d$.
Here $l=-d$ by the same inertia comparison. The vector
$-a_0/\lambda$ gives exactly $(-\theta,d)$, and
$\theta$ is on the elliptic torsion line. Inertia on
$D_*$ has one zero and one nonzero first digit, so the
two lines split integrally by the projectors of
$(R(I)-1)/\lambda$. On the first line the unramified
reading spans the line $(-c,1)$ of the inertia kernel.
It has nonzero first coordinate. Thus (2) and d remove
the entire discrepancy. In the rational model at any
$p\ge7$ dividing D with valuation prime to three, this
is exactly the profile if local solubility holds. In fact
writing $m=ru$ we have $m+R/m=A$. Choose the unit
root m, then $m\equiv A=(2t+1)/(t+2)$ at D. Its
square is a cube in the residue field by
$(2t+1)^2=-5/3,\ t+2=3H$ and C30/d15local.md.
Thus the class of $u^2=m^2/R$ is the inverse of D up
to cubes. Either orientation gives the assertion.

At $d\ne0,\theta=0$ use $\tau=d-l$, the column
of $a_0$ on $D_*$, and zero on P. If $l,d$ are
independent the P torsion and d suffice in (2).
For proportional $l,d$ unramified the unramified lift
applies. For d ramified use either the unramified P line
when $l=d$, or the unramified first coordinate on
$D_*$ when $l=0$, by the same inertia splitting.
The last possibility $l=-d$ with d ramified forces
scalar inertia on the mixed space, of nonzero relative
digit. This can only happen at five by the repeated
discriminant at five. At $p=5,\ 5\mid D$, the rational
sign $\delta$ is ramified by $v_5(w-1)=1$.
Hence the Z discrepancy group is zero there, since neither
the unramified nor the tame degree-three characters
have this sign.

## A remaining wild question

At three write $t=1/(3s)$, $s=e+3s_1$, $e=\pm1$.
Here $\delta=\chi$ locally. There is a nonzero local
cup between d and $\theta$. Indeed over
$K=\mathbf Q_3(\lambda)$, $U=1+\lambda^3$,
the Kummer classes satisfy
$$
 u^2\sim\zeta^{-e} U^{-s_1-e-1},\qquad
 D\sim3^{-1}(1+3\beta),\qquad \beta=e s_1+e-1 .
$$
The first equality follows by taking
$x=A/\sqrt{A^2-4R}=-e\lambda(1+3(1-\beta)/2+O(9))$
and expanding $(1+x)/(1-x)$.
With the convention $(a,b)=\kappa_b(\operatorname{Art}_K a)$
using arithmetic Frobenius, one has $(3,U)=1$ by
$(1+\lambda X)^3=U$ and $X^3-X=1$ on reduction.
Also $(1+3a,\zeta)=a$ by inverse norm modulo nine,
and $(3,\zeta)=0$. Thus $(u^2,D)=e$.
The nonzero symbol itself does not obstruct (1).

A tempting argument is to take a local Kummer on the full
fivefold with **rational scalar**. Then P gives an additive
first reading $\theta$. The singleton first lower entry
$f'{}^\dagger X_2/\lambda$ belongs to both scalar first
spaces by comparison with the repeated $g^\dagger$ and
the known first reading $y^\dagger\eta=-\theta$.
That intersection is zero. Indeed a scalar $\tau$
admitting the ramified $\theta$ is either zero or has
one-dimensional additive space generated by $\theta$.
In the latter case the singleton excludes it by the symbol
just computed. In the former the singleton parameter has
valuation one modulo three, so its additive space is zero.
Consequently the projected mixed first class is
$(-\theta,d)$. For nonzero $\tau$, (2) is all by
independence of $\tau,d$. If $\tau=0$ but $l+d\ne0$,
the mixed first classes $(-\theta,d),(\theta,l)$
span the two-dimensional Kummer and have no nonzero
pure $A_*$ linear combination. By local duality (2)
is again all. This leaves the potential discrepancy at
$\tau=0,\ l=-d$.

However ordinary local points need not provide such a
rational scalar. C30 finds the tangent direction at this
wild place defined over an unramified quadratic extension
with nonrational scalar class. The contact section itself
also fails in several wild cases. Thus a calculation of
the mixed surface Kummer, or another local construction,
is still needed. Neither the alternate local path nor its
global interpolation is asserted here as a completed
replacement for the prime-value criterion.
