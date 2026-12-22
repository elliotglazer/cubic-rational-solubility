# Opposite exponents on a nine-branch curve

Let $K$ be a number field containing $\zeta$, with
$\mathcal O=\mathbf Z[\zeta]$ and $\lambda=\zeta^2-\zeta$.
Use $E=E_1$, $T=T_1$ and the degree normalization of
[nine-branch.md](nine-branch.md) §2. Suppose $t\in K(u)^\times$
has nine branch places, all with exponent one modulo three.
Write $C$ for the smooth projective curve $s^3=t$ and
$D:s\mapsto\zeta s$ for its deck action. Let $f,g:C_{\bar K}\to E$
be the normalized ordered divisions of two $K(u)$-points on
$E_t$ with independent constant first characters. Thus
$fD=\zeta f,\ gD=\zeta g$ and the Galois action over $K$
on each is by kernel translations. Assume their Hermitian
degree matrix $H_0$ has
$$
     (H_0)_{11},(H_0)_{22}\in3\mathbf Z,\qquad
                    v_\lambda((H_0)_{12})=1.                  \tag{1}
$$

**Proposition.** For any $c\in K^\times$, the curve $E_{c/t}$
cannot have two $K(u)$-points with independent constant first
characters. In particular the exponent hypothesis in §4 of
[pencils.md](pencils.md) is automatic under its other assumptions:
after identifying the four-pencil branch divisor with a line
section, the standard scalar satisfies (1) by nine-branch.md §4.
Exponents on the given divisor are constant by transitivity.
Exponent two would give $c/t$ up to a cube, by the degree-zero
Picard group of the line.

## 1. Labels for maps of both signs

The nine ramification points on $C$ are indexed by
$G=\mathbf F_3^2$ using the labels of $f,g$ in $E[\lambda]$.
The Galois group over $K$ acts by all translations by independence
of the characters. Write $\mathcal H^\pm$ for the modules of
morphisms $C_{\bar K}\to E$ with deck action $\zeta^{\pm1}$
modulo constants. Equivariance modulo constants is enough:
subtract the value at one fixed point to get exact equivariance.
These are free finite-rank $\mathcal O$-modules by injection
on integral first homology and the Euclidean property of
$\mathcal O$. Taking the label function on the fixed points
modulo constant functions gives a Galois-equivariant injection
$$
 \mathcal H^\pm/\lambda\mathcal H^\pm\ \hookrightarrow\
            \{L:G\to\mathbf F_3:\sum L=0\}/\mathbf F_3 .       \tag{2}
$$
The kernel assertion is the étale division argument of
[multiplier.md](multiplier.md) §1, valid with either deck sign.
For the sum assertion, if $\phi$ has sign $\epsilon=\pm1$,
its local degree at each fixed point is $\epsilon$ modulo
three by the local parameter action. Over each fixed target
value the other points in the fibre occur in triples. Hence
the three label counts are congruent modulo three, giving
sum zero. Constants also have sum zero.

For opposite signs the label functions are orthogonal under
the ordinary dot product. Indeed
$\psi_*\phi^*:E\to E$ for opposite $\phi,\psi$ intertwines
$\zeta$ with $\zeta^{-1}$, and must vanish as all endomorphisms
commute with $\zeta$. Apply this to $[T]-[0]$ in the Picard
group. The nonfixed source orbits of the two fibres give
zero on pushing forward, since $1+\zeta+\zeta^2=0$ on $E$.
Writing $L_\phi,L_\psi$ for the two label functions, the
remaining value is
$$
   \epsilon\sum_P
      \big(1_{L_\phi(P)=1}-1_{L_\phi(P)=0}\big)L_\psi(P)\,T
     =-\epsilon\sum_P L_\phi(P)L_\psi(P)\,T.
$$
Here the indicator difference is $2-L_\phi(P)$ in the field
of three elements, and $\sum L_\psi=0$. This proves orthogonality
without specifying a polarization on the space of functions.

## 2. Consequences of a pair for the opposite exponent

Suppose the asserted opposite pair exists. Trivialize by
$\sqrt[3]c/s$. Its two division maps have deck sign minus,
and their labels modulo constants span the linear functions
$L=\langle X,Y\rangle$ on $G$, with $(X,Y)$ the two coordinates.
Indeed any constant rotation from $\sqrt[3]c$ acts trivially on
the labels. For each of these maps, translating the source by
any element of $G$ therefore changes its label by a constant,
the value of its first character up to the common sign. Such
a function is affine, and independence of the two characters
implies independence modulo constants.

The two maps are independent over $\mathcal O$ by (2), and
span the whole negative eigenspace on differentials. To see
this, replace $t$ geometrically by a squarefree polynomial of
degree nine, removing cubes and placing infinity off the branch
set. The seven differentials
$$
              u^i du/s\quad(0\le i\le1),\qquad
              u^i du/s^2\quad(0\le i\le4)
$$
are regular by the ramification and infinity orders and give
a basis by genus seven. The negative sign occurs twice.
The two negative morphisms give a surjection of the Jacobian
onto $E^2$, since otherwise the image lies in a proper abelian
subvariety and there is an integral CM-linear relation. More
explicitly a one-dimensional image with a nonzero coordinate
projection is isogenous to $E$; composing the other projection
with its dual isogeny gives an endomorphism of $E$, yielding
the relation. Thus the pullbacks of the two differentials
are independent.

It follows that $\mathcal H^+$ has rank five. In detail the
connected kernel of that surjection is a five-dimensional
abelian variety with simultaneous scalar $\zeta$ acting on
its tangent space. Its period lattice is a torsion-free
$\mathcal O$-module of rank five, so choosing a basis identifies
it with $E^5$ over the complex numbers. The basis is complex
linearly independent because the lattice spans the whole real
tangent space. The complex homomorphisms are algebraic by
the projectivity of the tori, and descend to $\bar K$ since
their graphs have dense algebraic torsion points. To extend
projections to the whole Jacobian up to isogeny one may use
the polarization dual of the inclusion of this connected kernel:
its restriction to the kernel is a polarization, hence an
isogeny. The canonical polarization is preserved by the deck
action. Equivalently a complementary isogeny factor is given
by the pullbacks from the two negative morphisms, and their
tangent space is the negative eigenspace. These facts give
five independent positive morphisms, and no more are possible
by the differential dimension.

By (2) and the opposite orthogonality the positive label
space is now exactly
$$
             \langle X,Y,X^2,XY,Y^2\rangle .                  \tag{3}
$$
In fact the right side has dimension five modulo constants
by polynomial interpolation on $G$, and its elements have
sum zero and are orthogonal to both linear functions.
The sum-zero space modulo constants has dimension seven and
is nondegenerate for the induced dot product, giving equality.

## 3. The integral obstruction

Work over the completion $\mathcal O_\lambda$, retaining the
Hermitian degree pairing on $\mathcal H^+$. It has integral
entries by the period argument in nine-branch.md §2, and the
Galois action preserves it by invariance of every CM-linear
degree over $K$. The Galois image on the lattice is finite:
one can choose finitely many morphisms over a common finite
extension before completion. In the positive lattice let
$N$ be the span of $f,g$, fixed pointwise modulo constant
maps, and $\mathcal W$ the quotient. The reductions of $f,g$
are independent by their labels, so $N$ is a direct summand
as a module. The free quotient $\mathcal W$ has rank three.
By (3) it has trivial action modulo $\lambda$, since translating
a quadratic changes it only by an affine function.

The finite image on $\mathcal W$ is abelian of exponent dividing
three. Commutators and third powers belong to the congruence
subgroup at $\lambda^2$, which is torsion free. Indeed for
$I+\lambda^m U$ with $m\ge2$ and $U$ nonzero modulo $\lambda$,
cubing raises $m$ by exactly two and powering by an integer
prime to three leaves it unchanged. The action can be
diagonalized on an **integral** basis of $\mathcal W$.
For each operator $\rho$ use $(\rho-I)/\lambda$; its three
possible eigenvalues are $0,(\zeta-1)/\lambda,(\zeta^2-1)/\lambda$,
distinct modulo $\lambda$. The interpolation projectors are
therefore integral. Intersect the commuting decompositions
and take bases on the direct summands.

Lift a resulting basis to $u_1,u_2,u_3$ of the full lattice
modulo $N$. Write $\chi_i$ for the character of the $i$-th
quotient vector. None is trivial, because a trivial quotient
character would make that lift invariant: its translation
into the fixed $N$ would give a homomorphism from a finite
group to a torsion-free module. This would give an invariant
label of nonzero quadratic part, which is impossible by taking
all translations. Over the fraction field we may write
$$
                    u_i=w_i/\lambda+v_i,\qquad
                 w_i\in N,\quad \sigma v_i=\chi_i(\sigma)v_i .
$$
Indeed average to split the finite representation. The
invariant component has denominator at most $\lambda$ since
$(\sigma-\chi_i(\sigma))u_i$ belongs to $N$ and
$1-\chi_i(\sigma)$ has valuation one for some $\sigma$.

Let $q_i$ denote the homogeneous quadratic part of the label
of $u_i$. They are independent. On reducing the last equation,
every directional difference of $q_i$ modulo constants is
a multiple of the linear label $\ell_i$ of $w_i$:
$$
    (\sigma-1)q_i\equiv
          \frac{1-\chi_i(\sigma)}{\lambda}\ell_i
                           \pmod{\text{constants},\lambda}.
$$
The differences of a nonzero quadratic cannot all vanish,
so $\ell_i\ne0$. Their linear parts are the image of its
symmetric bilinear form. If that image is a line then
$q_i$ is a nonzero scalar multiple of $\ell_i^2$, by symmetry
and the invertibility of two. Thus the three $\ell_i$ are
pairwise nonproportional, and the three characters $\chi_i$
are distinct: equal characters in the displayed differences
would give the same kernel of the bilinear form in the
translation variable, hence proportional $\ell_i$.

Distinct character spaces are orthogonal for the invariant
Hermitian pairing. We conclude for $i\ne j$ that
$$
                      H(u_i,u_j)=H_0(w_i,w_j)/3 .
$$
But the right side is nonintegral. Indeed by (1) the reduction
of $H_0/\lambda$ modulo $\lambda$ is a nondegenerate alternating
matrix, since conjugation negates $\lambda$ and fixes the
residue field. The reductions of $w_i,w_j$ in $N/\lambda N$
are independent by their labels. Hence $H_0(w_i,w_j)$ has
valuation exactly one, and three has valuation two. This
contradiction proves the proposition.

The proof uses (1) essentially. For instance the degree
matrix in the tangent case can have off-diagonal coefficient
zero, and then the last argument does not apply.
