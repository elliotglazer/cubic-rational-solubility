# Exponent one for every paired binary family with nine branches

Let $K$ be a number field containing $\zeta$, a primitive cube
root of unity. Let $t\in K(u)^\times$ have exactly nine geometric
branch places modulo cubes, including the place at infinity if
appropriate. Suppose $E_t:Y^2=X^3+t^2$ has two points over $K(u)$
whose first $\lambda$-Kummer characters are constant and independent,
where $\lambda=\zeta^2-\zeta$. Then **every branch valuation of
$t$ is one modulo three**. This applies after adjoining $\zeta$
to the signed pairs of [nine-branch.md](nine-branch.md). There is
no condition on their degree form, the singularities of the image,
or the cubic pencils of the branch array.

The proof strengthens [opposite-exponent.md](opposite-exponent.md).
We use its elementary label and dimension arguments from §§1–2,
and replace the degree hypothesis in §3 by the polarization of
the full Jacobian.

## 1. Reduction to the two lattices

The labels of the ordered divisions of the points identify the
nine branch points with $G=\mathbf F_3^2$, with Galois acting by
all translations. Indeed the values at each fixed point lie in
$E[\lambda]$, where $E=E_1$, and their two translations run over
the full group. In particular all nine valuations have the same
residue. Suppose it is two. Write $C$ for the smooth projective
curve $s^3=1/t$ with deck action $D:s\mapsto\zeta s$. All nine
branch exponents for this equation are one. The ordered divisions
trivialized by $1/s$ give two negative maps $C_{\bar K}\to E$,
with deck action $\zeta^{-1}$, fixed modulo translations by Galois.

Let $\mathcal H^+$ and $\mathcal H^-$ be the modules of maps to
$E$ of the two deck signs modulo constants, as in the preceding
note. Use $\mathcal O=\mathbf Z[\zeta]$, and write $R$ for its
completion at $\lambda$. The conclusions of §§1–2 there apply
using the **negative** maps for the initial affine labels. Those
arguments require no pair of positive maps. In particular the
negative module has rank two and is fixed pointwise by Galois,
since the two given maps span it over the fraction field.
The positive module has rank five. To recall the dimension
step, the negative maps use the two-dimensional eigenspace
on differentials, so their common connected kernel in the
Jacobian has scalar deck action $\zeta$ on its tangent space.
Its period lattice is free over $\mathcal O$, giving a product
of five copies of $E$ over geometric constants. Complementary
projections up to isogeny give the five positive maps.

Put $L=\mathcal H^+\otimes R$. Taking labels modulo constants
identifies $L/\lambda L$ with
$$
           N_0\oplus Q_0
           =\langle X,Y\rangle\oplus\langle X^2,XY,Y^2\rangle
                                                               \tag{1}
$$
as a space of functions on $G$ modulo constants. In fact the
labels inject by the étale division argument, have sum zero
and are orthogonal to the two negative labels. These give
exactly the space on the right of (1). In column coordinates
the Galois action on it is
$$
          \begin{pmatrix} I&J_v\\0&I\end{pmatrix},\qquad
          J_v=\begin{pmatrix}2v_1&v_2&0\\0&v_1&2v_2\end{pmatrix}.
                                                               \tag{2}
$$
Here $v$ is the translation of the arguments on functions,
so all $v\in G$ occur.

Use the integral Hermitian pairing conjugate-linear in the first
variable, $H(\phi,\psi)=\psi_*\phi^*\in\mathrm{End}(E)=\mathcal O$,
with pullback and pushforward on degree-zero Picard varieties.
The fixed-fibre computation of opposite-exponent.md §1 gives
$$
             H(\phi,\psi)\equiv-\sum_{P\in G}
                  L_\phi(P)L_\psi(P)\pmod\lambda
$$
for positive maps, by applying the endomorphism to $T=(0,1)$.
The Gram matrix in (1) thus reduces to $0\oplus P$ with
$$
                  P=-\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix}.
                                                               \tag{3}
$$

## 2. The discriminant action is scalar

Write $L^\#$ for the dual of $L$ under $H$. We claim that each
Galois element acts on $L^\#/L$ as multiplication by a unit of $R$.
This is a statement about the whole finite module, including
the part killed by $\lambda^2$.

For the proof embed $\bar K$ in $\mathbf C$, put $J=\mathrm{Jac}(C)$,
and use the period lattice $\Lambda=H_1(J,\mathbf Z)$, with the
perfect integral alternating form from its principal polarization.
It is an $\mathcal O$-module via $D$ on $J$ induced by pushforward.
The deck trace vanishes since the quotient has genus zero.
Choose a generator $e$ of $H_1(E,\mathbf Z)$ over $\mathcal O$.
The maps $\phi\mapsto\phi^*e$ for the two signs identify their
integral modules with the two primitive sublattices
$\Lambda_+,\Lambda_-$ in the corresponding complex tangent
eigenspaces. Here we view periods as vectors in the tangent
space. Indeed $D\phi^*=\phi^*\zeta^{\pm1}$ by polarization
duality. Conversely if $w$ is a period in one eigenspace,
the complex line map sending $e$ to $w$ sends the other period
$\zeta e$ to $D^{\pm1}w$, so gives an elliptic homomorphism to
$J$. It is algebraic and defined over $\bar K$ by the graph and
torsion argument of opposite-exponent.md §2. Taking the polarized
dual and restricting along the Abel map gives the required
map modulo constants. The identifications are respectively
conjugate-linear and linear over $\mathcal O$.

The two lattices are orthogonal, since $\psi_*\phi^*=0$ for
opposite signs. Their ranks sum to the full rank. For each sign
the dual with respect to the alternating form corresponds to
the Hermitian dual. In fact the alternating form on
$\phi^*e,\psi^*e$ equals the elliptic alternating form on
$e,\phi_*\psi^*e$. Testing also with $\zeta\psi$ recovers
integrality in $\mathcal O$ by perfectness on the elliptic
periods. These statements persist upon completion at three.

After completion $\Lambda$ identifies with the Tate module
via the torsion points represented by periods divided by $3^n$.
Each Galois element acts by a similitude of the alternating form,
commutes with $D$ and preserves the two lattices. Indeed the
elliptic Tate module has rank one over $R$, so $\sigma e=r_\sigma e$
for a unit $r_\sigma\in R^\times$. Hence
$$
               \sigma(\phi^* e)=(\sigma\phi)^*(r_\sigma e).
$$
The right side differs from $(\sigma\phi)^*e$ by multiplication
by $r_\sigma$ or $\bar r_\sigma$ under the deck module structure,
according to sign. In particular the action on the entire
negative space is scalar since its maps are Galois-fixed.

By unimodularity, the discriminant modules of the two primitive
orthogonal lattices are equivariantly isomorphic over $R$. To
see this, project $\Lambda\otimes\mathbf Z_3$ to the two summands
over $\mathbf Q_3$. Each projection surjects onto the dual lattice:
a linear functional on a primitive summand extends to the full
lattice, where it is represented by an integral vector. The
quotient by the sum of the two lattices thus maps isomorphically
onto either discriminant module. The projections commute with
Galois and $D$. This transfers scalar action to the positive
discriminant. The unit factor $r_\sigma$ and the conjugation in
the identification with $L$ preserve scalarity, proving the claim.

## 3. Rescaling the linear and quadratic parts

Lift the decomposition (1) to free summands $L=N\oplus Q$,
orthogonal under $H$. This is possible by lifting a basis of
$Q_0$ and subtracting the projections onto $Q$ from lifts of
$N_0$, since (3) is invertible on $Q_0$. The Gram matrix is
$\mathrm{diag}(S,P')$, with $S\equiv0$ and $P'\equiv P$
modulo $\lambda$. The Galois image in $L$ is finite since a
basis of the original module is defined over a finite extension.

We will use the following congruence facts. In any finite
matrix group over $R$, an element congruent to the identity
modulo $\lambda^2$ is the identity. Indeed for $I+\lambda^m B$
with $m\ge2$ and $B$ nonzero modulo $\lambda$, cubing raises
$m$ by exactly two, and a power prime to three leaves it
unchanged. An element congruent to the identity modulo
$\lambda$ therefore has cube the identity. Its first digit
$B=(g-I)/\lambda\bmod\lambda$ satisfies $B^3=B$ by the
binomial formula and $\lambda^2=-3$. In particular a nonzero
nilpotent first digit is impossible.

We first prove $S\equiv0\bmod\lambda^2$. If this fails,
$A=S/\lambda\bmod\lambda$ is a nonzero two by two alternating
matrix, hence invertible. Use a Galois element $g$ with
$v=(1,0)$ in (2), and write its lower left block as
$\lambda B$ with $B$ integral. The upper right block of
$g^*\mathrm{diag}(S,P')g=\mathrm{diag}(S,P')$ gives, modulo
$\lambda$ after division by $\lambda$,
$$
                        B^t P=A J_v .
$$
Putting $T=g-I$, one has
$$
        \frac{g^3-I}{\lambda}\equiv\frac{T^3}{\lambda}
          \equiv\begin{pmatrix}0&J_v B J_v\\0&0\end{pmatrix}
                          \pmod\lambda.
$$
Here $T$ reduces to the strictly upper block in (2), so the
only order-one term in $T^3$ uses its lower left block once.
But $J_v B J_v=J_v P^{-1}J_v^t A^t J_v$ is nonzero:
$J_v P^{-1}J_v^t=\mathrm{diag}(0,-1)$ and $A^t J_v$ is
surjective. This gives an impossible first digit of $g^3$.

Thus $3$ divides $S$, and the same upper right equation shows
that every lower left block of $g$ is divisible by $\lambda^2$.
The sublattice
$$
                    L'=N\oplus\lambda Q
$$
is Galois-stable with action congruent to the identity modulo
$\lambda$. Its integral form $H/3$ has reduction
$\mathrm{diag}(h,P)$, where $h=S/3\bmod\lambda$ is symmetric,
possibly singular. Identify $L'/\lambda L'$ with $N_0\oplus Q_0$
using the scaled basis on the second summand.

In this basis every first digit has the shape
$$
         \frac{g-I}{\lambda}\bmod\lambda=
              \begin{pmatrix}\kappa_g I_2&J_v\\ *&*\end{pmatrix}.
                                                               \tag{4}
$$
For the scalar entry use §2. Since $3$ divides $S$,
$\lambda^{-2}N$ is contained in $L^\#$. Scalar action on the
discriminant implies $(g-c_g)N\subseteq\lambda^2 L$ for
some $c_g\in R^\times$, necessarily $1$ modulo $\lambda$
by (2). This proves the upper left assertion with
$\kappa_g=(c_g-1)/\lambda\bmod\lambda$. The upper right
assertion follows directly from (2) after rescaling.

## 4. Four lines cannot furnish five eigenvectors

The first digits in (4) commute. Indeed the Galois action
on $L'$ is congruent to the identity modulo $\lambda$, so
every commutator is congruent to the identity modulo
$\lambda^2$ and hence trivial by finiteness. The first digits
are diagonalizable over $\mathbf F_3$ by $B^3=B$. They are
self-adjoint for the reduced form $\mathrm{diag}(h,P)$ by
expanding the isometry equation to first order, since
$\bar\lambda=-\lambda$. In particular simultaneous eigenvectors
with distinct eigenvalue functions are orthogonal, even when
$h$ is singular.

Take a simultaneous eigenbasis $(n_i,q_i)$, $1\le i\le 5$.
By (4), writing $\rho_i(g)$ for its eigenvalues,
$$
                  J_v q_i=(\rho_i(g)-\kappa_g)n_i .            \tag{5}
$$
Interpret $n_i$ as a linear form and $q_i$ as a homogeneous
quadratic. If $q_i\ne0$ then $n_i\ne0$ and all the derivatives
of $q_i$ are multiples of $n_i$. By symmetry of the Hessian
and invertibility of two, $q_i=a_i n_i^2$ for $a_i\ne0$.
Here $\rho_i(g)-\kappa_g=2a_i n_i(v)$. Normalize $n_i$ by
scaling the eigenvector to use one fixed representative for
each projective direction.

At least three of the $q_i$ are nonzero since they span $Q_0$.
For different directions with $q_i,q_j\ne0$ the eigenvalue
functions differ. Orthogonality and (3) give
$$
             h(n_i,n_j)=-P(q_i,q_j)
                 =a_i a_j\det(n_i,n_j)^2=a_i a_j\ne0.         \tag{6}
$$
A direction cannot occur twice among the nonzero quadratics.
Otherwise the two normalized coefficients $a_i$ differ by
independence, contradicting (6) against any different direction.
Consequently either three or four of the quadratics are nonzero.

For each remaining eigenvector $q_i=0$, (5) gives
$\rho_i(g)=\kappa_g$. Thus $n_i$ is orthogonal under $h$ to all
directions of the nonzero quadratics. Those span $N_0$, so
$n_i$ lies in the radical of $h$. With three nonzero quadratics
the two remaining vectors force $h=0$, contrary to (6).
With four, every projective direction occurs, including the
line of the remaining radical vector, again contrary to (6).
This contradiction proves the exponent assertion.
