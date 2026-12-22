# The norm torus for the two scalar elliptic labels

This concerns the reflection and the split versions of the scalar-plane case.
It produces genuine rational Kummer points for both elliptic labels at one
varying twist and isolates an obstruction to using the construction as a
solution of the whole problem.

## 1. Simultaneous Kummer representatives

Let $k$ be a number field and let $\alpha=[a]\in H^1(k,\mu_3)$ and
$\beta\in H^1(k,\mathbf F_3)$ be nonzero with cup product zero. Let $L/k$
be the cyclic cubic cut out by $\beta$ and let $\tau$ generate its Galois
group with $\beta(\tau)=1$. Vanishing of the cyclic algebra is precisely
existence of $z\in L^\times$ with $Nz=1/a$. This hypothesis is automatic
when the pair comes from an exponent-three Heisenberg extension with
centre $\mu_3$, for its defining extension cocycle may be taken to be
$\alpha(g)\beta(h)$, up to swapping the two coordinates.

For $T\ne0$ write
\[
  E_T:y(y+T)=x^3,\qquad A=(0,0),\qquad
  \phi:E_T\longrightarrow E'_T=E_T/\langle A\rangle .
\]
Use $A$ as the unit of $\mathbf F_3$ and its dual to identify the other
kernel with $\mu_3$. As usual $E'_T$ is the quadratic $(-3)$-twist of $E_T$.
For the dual isogeny the Kummer coordinate on $E_T$ is $y$ modulo cubes,
up to inverting the chosen kernel identification, since its divisor is
$3(A)-3(O)$ and the leading coefficient at infinity is a cube.

With indices read modulo three, put
\[
 z_i=\tau^i z,\quad C=\sum_i z_i,\quad D=\sum_i z_i z_{i+1},\quad
 u_i=1-a z_i^3,\quad T=-\prod_i u_i .
\]
For $\rho^3=a$ we have
$\prod_i(1-\rho z_i)=-\rho C+\rho^2D$.
Taking the norm down the other cubic algebra gives
$T=a C^3-a^2 D^3$. Therefore
\[
                  P_0=(a CD,a^2 D^3)\in E_T(k)
\]
realizes $-\alpha$ for the dual Kummer map. Here and below we restrict to
the dense open $CDT\ne0$. For the other direction, write
\[
     b_i=u_i z_{i+1}/z_i=z_{i+1}/z_i-z_i/z_{i+2}.
\]
Then $\sum b_i=0$ and $b_0 b_1 b_2=-T$. If $r+s+h=0$ and $-rsh=T$,
put $P(r,s)=(-rs,-r^2s)$. This lies on $E_T$ and
$P(r,s)+A=P(h,r)$ by intersecting with $y=rx$. Consequently
$\tau P(b_1,b_2)=P(b_1,b_2)-A$. In particular
$\phi P(b_1,b_2)\in E'_T(k)$ realizes $-\beta$.
Negating the chosen points realizes the opposite signs independently.

Over $k$ containing $\mu_3$ this handles two simultaneous labels of the
same type too, by identifying the two curves and the kernels.
Everything just proved is a statement about the first Kummer maps.
It neither assumes nor proves compatibility at higher digits or through
an isogeny to a complementary abelian threefold.

## 2. The twist polynomial and its support

Fix $z_*$ of the required norm. Hilbert 90 parametrizes all $z$ by
$z=z_* r/\tau r$, with $r$ taken projectively in $L^\times$. On writing
$r_i=\tau^i r$, $z_{*,i}=\tau^i z_*$, the twist is represented modulo cubes by
\[
 T\sim-\prod_i\big(r_{i+1}^3-a z_{*,i}^3 r_i^3\big).
\]
All nonempty opens of the torus have weak approximation by this
parametrization. In particular old local conditions on $T$ can be imposed
if they can first be realized locally by the displayed family. The excluded
loci above are proper, as is seen over a splitting field where $z_0,z_1$ are
independent parameters and $z_2=(a z_0 z_1)^{-1}$.

Outside any fixed set containing the primes over three, those of
ramification and those where $a,z_*$ are not units, a prime $\mathfrak p$
with $\operatorname{ord}_{\mathfrak p}(T)$ nonzero modulo three must split in
$L$, since $-T$ is a norm of an element of $L$. At one place over it
$1-a z^3$ has order nonzero modulo three. Hence $z$ is a unit there and
$a$ is a cube modulo $\mathfrak p$, so also a local cube by Hensel's lemma.
Thus both projected characters vanish there.

If the two classes are independent over $k(\zeta)$, the nine geometric
linear factors form one orbit over that field. They are
$r_{i+1}-\zeta^j \rho z_{*,i}r_i$, with $i,j\in\mathbf Z/3$.
After rescaling coordinates by scalars $c_{i+1}=\rho z_{*,i} c_i$ they
become the dual Hesse arrangement $s_{i+1}=\zeta^j s_i$.
Their splitting field sees the two abelian characters only.

## 3. Exact obstacle at the centre

In the full Heisenberg case the central Frobenius is invisible to these
tests. At an unramified good prime of nonidentity central Frobenius over
$k(\zeta)$, choose $r$ reducing to a simple point of just one of the nine
lines and lift it so that this linear form has order one. Such an $r$ exists
at every sufficiently large such prime, by splitting, and can be chosen
globally by approximation. This gives $\operatorname{ord}_{\mathfrak p}T=1$
modulo three. The local mark of the full five-dimensional module is
unramified but nonzero there. Indeed the central difference on the linear
module maps into the fixed isotropic plane, whereas its affine displacement
has nonzero middle coordinate.

At a good split prime where the scalar cubic twist ramifies, an unramified
first Kummer class must be zero. Over the maximal unramified field 
the twist has inertia acting by a primitive cube root on all prime-to-residue
characteristic $3$-power torsion. Its inertia invariants there are therefore
killed by $\lambda$. To see the assertion directly, take the $3$-primary
torsion part of a local representative, which suffices since multiplication
by three is invertible on the remaining profinite part. If its Kummer image
is unramified it becomes $\lambda$-divisible over the maximal unramified
extension, so has an inertia-fixed $3$-power torsion preimage, forcing the
representative to be zero. Thus the two simultaneous projected solutions
do not suffice for the full problem. One would need additional support
control, among other steps.
