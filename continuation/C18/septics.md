# Nine branches with no cubic pencil

Keep the paired plane and first characters of
[plane-degree.md](plane-degree.md). Its twelve centres form
four triples indexed by the affine directions on the nine lines.
Assign multiplicity one to the two individually stable triples
and multiplicity two to the two triples interchanged by the
sign involution. Alternatively interchange the roles of the
two pairs of triples.

**Theorem.** Given two further $k$-points in a dense open of
$B\times B$, there is an extension $k'/k$ of degree prime to
three and at most $4\,974\,460$ over which a geometrically
integral rational septic has these prescribed multiplicities
at the twelve centres and contains the two further points as
smooth points. Its paired scalar has exactly nine geometric
branches, all of order one modulo cubes, and **none** of the
four parallel partitions is a cubic pencil.

In particular over number fields containing $\zeta$ and with
the two independent constant first characters, the possible
numbers of pencils on a nine-branch binary paired family are
precisely $0,1,2,4$. The one-pencil construction is in
[quartics.md](quartics.md), the two-pencil construction in
[tangent.md](tangent.md) and the four-pencil construction
comes from a general paired line. The geometric dichotomy
in [pencils.md](pencils.md) excludes three. All four examples
can be placed over one field by applying the constructions
successively, keeping the first characters independent by
the prime-to-three degrees and then adjoining $\zeta$.
There is no assertion here that the auxiliary field producing
the septic avoids $\zeta$ or that the construction gives a
prime-value theorem.

## 1. Specialization

For six general points of multiplicity two and eight more
general simple points the number of irreducible rational
plane septics is
$$
                       N_{7,(2^6)}=4\,974\,460 .
$$
See Göttsche and Pandharipande, *The quantum cohomology of
blow-ups of $\mathbf P^2$ and enumerative geometry*,
[Theorem 4.1, p. 12](https://arxiv.org/pdf/alg-geom/9611012#page=12)
and [the degree-seven table on p. 25](https://arxiv.org/pdf/alg-geom/9611012#page=25).
Here $n_{7,(2^6)}=21-12-1=8$. Their solutions are immersions
from a projective line on the six-point blowup. Each map is
birational onto its image since a higher-degree map to the
normalization of the image would ramify. Blowing down gives
exactly the stated plane equations since the strict transform
has intersection two with each exceptional curve.
The count is one modulo three.

Now apply the deformation of [quartics.md](quartics.md) §§1–2
with a separate étale set for the six double centres and for
the eight simple points. The multiplicity inequalities
specialize because vanishing of the first partials at the
six double centres is closed. We obtain a plane cycle of
degree seven over an extension of the stated degree, each
of whose geometric components is rational.

The action on the nine arrangement lines over $Kk'$ remains
transitive. There can be no line component among them by
degree. On the blowup the intersection of the strict cycle
with each strict line is nonnegative and at most
$$
                             7-1-1-2-2=1 .
$$
The cycle has no rational component disjoint from all nine
lines, by the étale lift to the elliptic product in quartics.md
§2. Choose a component with orbit of size prime to three,
possible by the total degree seven. Its defining field still
preserves transitivity. The component then intersects every
strict line, exhausting all intersections. Thus the cycle
consists of this single component with multiplicity one, and
the prescribed centre multiplicities are exact.

As in quartics.md §3, the family of integral rational images
of this class on the resolved plane has dimension at most
two since $(-K_{\widehat B})\cdot\Gamma=3$. The same
normal-sheaf proof applies with double centres: use the lift
of the generic normalization map to the blowup, and spread
it out over a dense open of the parametrizing base. The
differential argument takes place away from the exceptional
divisors and therefore does not require ordinary nodes at
the six double points. Consequently the two additional
prescribed points can be chosen in a dense open so that
both are smooth on the image. The normalization is rational
over the extension by the degree-nine divisor of intersections
with the strict lines. All branch and first-character assertions
now follow from plane-degree.md §4.

## 2. Four small degrees with determinant 33

Use the geometric module of positive maps to $E=E_1$ modulo
constants, with its Hermitian degree pairing, over the cover of
the septic. The two ordered maps $f,g$ inherited from the plane
and the two combinations
$$
                           f+\zeta^2 g,\qquad f-\zeta g
$$
are Galois-invariant modulo translations over $Kk'$. Their
affine labels give the four directions. By plane-degree.md
(4) the four degrees are $6,6,9,9$ in some order. The two
possible degree matrices in this order of generators $f,g$
are
$$
      \begin{pmatrix}6&-\lambda\\\lambda&6\end{pmatrix},
      \qquad
      \begin{pmatrix}9&-4\lambda\\4\lambda&9\end{pmatrix}.
$$
The four degrees determine the cross entry uniquely, also
if the extension contains $\zeta$. Any two maps from the
list are related to $f,g$ by a matrix with determinant a
unit in $\mathcal O=\mathbf Z[\zeta]$. Thus their degree
matrix has determinant $33$ and their Hermitian cross entry
is divisible by $\lambda$ but not by three. Indeed its
squared norm is the product of the degrees minus $33$,
which is divisible by three but not by nine.

Assume a pencil occurs in a direction of the list, represented
by the map $F$. Denote by $U$ the associated degree-three
map with the same labels from the trace-zero triple. It
has the same translation action, possibly with an additional
constant rotation character. A nontrivial rotation is excluded
by quartics.md §4 applied against any other map in the list.
That part of the argument only uses divisibility of $F-U$
by $\lambda$ and the quadratic label of its quotient, so
works also when $F$ has degree nine. Hence
$$
                        m_j=(F-\zeta^j U)/\lambda
                         \quad(j=0,1,2)
$$
are invariant modulo kernel translations and have affine
labels. Each is nonconstant, each degree is divisible by
three, and the sum of their degrees is $\deg F+3$. The
labels differ modulo constants by all multiples of the
linear label of $U$.

If $\deg F=9$, the degrees of the $m_j$ are $3,3,6$.
The two degree-three maps have nonconstant affine labels.
If either were in the direction of $U$, both would be
in that direction by their difference. By the uniqueness
in cubic-pencils.md §1 either degree-three map would then
be a unit multiple of $U$ modulo constants. Thus $F$
would be a multiple of $U$ by an element of norm three,
which is divisible by $\lambda$. Its label would be
constant, a contradiction. Consequently the two degree-three
maps and $U$ give three different directions, so at least
one of the two degree-six directions in the original list
is a pencil.

It remains to exclude the case that $\deg F=6$. By
quartics.md §4 all three $m_j$ have degree three and together
with $U$ supply all four directions. The lattice spanned
by $m_0,U$ has degree determinant six since $F$ and $U$
are orthogonal. Every degree-three map in these four
directions is in that lattice by uniqueness of the ordered
triple. In particular for the other degree-six map $F'$
in the original list take the degree-three map matching its
labels. This map has trivial rotation and the three resulting
quotients for $F'$ likewise have degree three. They all
belong to the same lattice, hence so does $F'$. The determinant
of $F,F'$ must be six times an integral norm. This contradicts
its value $33$ and proves the theorem.

## 3. Numerical checks

[check_plane_degree.py](check_plane_degree.py) checks the geometric
degree formulas for 93 reduced classes with $D\le32$ and recomputes
the three general-position counts in quartics.md and this note.
It uses [Göttsche–Pandharipande, Theorem 3.6, relation $R(m)$,
pp. 9–10](https://arxiv.org/pdf/alg-geom/9611012#page=9), splitting
each prescribed double multiplicity as $(2,0),(1,1)$ or $(0,2)$.
Each simple multiplicity in a summand is included among the
remaining simple points. For the needed range $d\le7$ with at
most six doubles, the only extra initial class of nonnegative
genus beyond the line is the quintic with six prescribed doubles.
Its count is one by two quadratic transformations, first to a
quartic with three prescribed doubles and then to a conic. The
computed numbers agree with all entries on p. 25 for degree
seven and up to six doubles, including the value used here.
