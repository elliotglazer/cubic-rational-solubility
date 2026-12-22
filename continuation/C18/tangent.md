# Nine branches on rational tangent sections

The smoothness qualification of [nine-branch.md](nine-branch.md)
is essential. Under the same field and character assumptions
there exist further one-parameter paired families with nine
geometric branch points. On a nonempty open in the construction
below none is a line section of either standard paired plane,
even after rational substitution and multiplication by cubes.
This distinction is visible from the branch points alone.

## 1. Construction and numerical class

Use the cubic surface $X$ of [real-norm.md](real-norm.md),
the blowup of the paired plane at the three row points and
three column points of
$$
                         l_{ij}=v_{i+1}-\zeta^j v_{i+2}=0,
                           \qquad i,j\in\mathbf F_3 .
$$
The $v_i$ are the geometric coordinates of (2) there. Take
the tangent section at a general $k$-point of $X$. In the plane
this is a cubic through the six centres with one ordinary node
at the chosen point. It is irreducible and meets each of the
nine lines in the row and column points and one further point.
All these intersections are transverse, and the nine further
points are distinct and avoid every intersection of the lines.
These open conditions, and the further rank conditions used
below, are simultaneously nonempty by §3. The plane is defined
over the infinite field $k$, so its $k$-points meet that open.

Projecting from the node gives the normalization $\mathbf P^1_k$.
Pull back the paired scalar polynomial along the cubic
parameterization. Each of the six base points occurs with
multiplicity three in this degree-27 divisor, and each further
point with multiplicity one. The six points give a rational
effective divisor of degree six, defined by a homogeneous
sextic over $k$. Dividing out its cube therefore leaves a
homogeneous degree-nine binary form over $k$, up to the fixed
scalar. This form is irreducible since its nine simple roots
are equivariantly indexed by the lines, a transitive orbit.
Transport by the removed cube gives both ordered divisions
with the original first characters. The scalar is also the
norm of a trace-zero element on the normalized tangent curve
of $X$, up to a cube and the fixed factor, by (1) of real-norm.md.

On the plane blown up at the twelve triple points, the strict
transform $\Gamma$ has square $3^2-6=3$. Using the maps
$\pi,p$ of nine-branch.md §4, its preimage $\pi^*\Gamma$
is irreducible by the nine simple branch points. Its square
is nine and it meets each of the nine contracted $D_i$ once.
Thus its image $Z$ on the elliptic product has
$$
              p^*Z=\pi^*\Gamma+\sum_i D_i,\qquad Z^2=18,
$$
where the coefficients follow by intersection with the $D_i$.
Its arithmetic genus is ten and its normalization has genus
seven. From (4) and (8) of nine-branch.md the degree form
satisfies $3ac-b^2=3$ and the saturation index is one.
The singularities here do not come from a common isogeny
applied to a smooth paired image.

## 2. A branch invariant distinguishing the families

Over $K=k(\zeta)$ the positive Galois action on the nine branch
points is the regular action of $G=\mathbf F_3^2$. Take the four
partitions into cosets of the four order-three subgroups. For
each partition form the three homogeneous binary cubics vanishing
on the three respective triples, unique up to individual scaling.
Record the dimension of their linear span. This unordered list
of four integers is invariant under $k$-projective change of
parameter and under multiplication of the scalar by a cube.
Indeed the partitions are the systems of orbits of the four
subgroups. One may use this description without choosing an
origin or a basis for the group.

For a line section with nine distinct branch points the list
is always
$$
                            (2,2,2,2).
$$
For the row partition, the three products are
$v_{i+1}^3-v_{i+2}^3$, which sum to zero. For columns the three
products $\prod_i(v_{i+1}-\zeta^j v_{i+2})$ also sum to zero:
the constant and cubic parts in $\zeta^j$ cancel, and the
other two powers sum to zero over $j$. For the two remaining
partitions use (4) of real-norm.md. These identities restrict
to every line. The products in a partition cannot be proportional
since their zero sets are disjoint. This argument applies to
both orientations.

For a general tangent section the list is
$$
                            (3,3,2,2).                         \tag{1}
$$
For either of the two diagonal partitions the products of
the three linear factors have one zero at each base point.
On the normalization remove that common sextic. The relation
of the three products still holds and gives dimension two.
The row and column ranks are at least three on a nonempty
open by §3, hence equal to three. In particular no reparameterization
of a line section can give the tangent scalar. This also rules
out any nonconstant rational substitution into a line section
having nine branch points. Such a substitution with scalar
ratio a cube induces a map of the two cyclic covers, both
of genus seven. Its degree equals the substitution degree
by the two degree-three quotient maps and is one by
Riemann–Hurwitz.

## 3. One split nonvanishing certificate

All the open conditions are geometric. We can work in the
normalized coordinates over $\mathbf Q(\zeta)$ and reduce at
$37$ with $\zeta=10$. Use the four basis cubics
$$
    G_{e,i}=v_i v_{i+e}^2-v_2v_{2+e}^2,\qquad
     (e,i)=(1,0),(1,1),(-1,0),(-1,1).
$$
They span the cubics through the six points, by independence
of the monomials and the dimension calculation of real-norm.md.
Take $P=(1,2,9)$. The signed maximal minors of the four by
three matrix of the gradients at $P$ give coefficients
$(34,3,6,11)$ at $37$, with the first minor positive. Denote
the resulting cubic by $G$. It is the unique cubic of this
system singular at $P$. For a direction $v=(0,1,T)$, also
allowing $(0,0,1)$ at infinity, put
$$
          A(v)=\nabla G(v)\cdot P,\qquad B(v)=G(v).
$$
On the line with coordinates $xP+yv$ the equation is
$y^2(x A(v)+y B(v))=0$, so the residual parameterization is
$B(v)P-A(v)v$. The two node directions are $5,27$ and $B$
is nonzero at each. This also proves irreducibility: in the
two direction variables $A,B$ are coprime, so the primitive
linear polynomial in the remaining coordinate is irreducible.

Here are the parameter values of the six base points and the
nine residual points in these coordinates. They are obtained
by substitution into the nine $l_{ij}$, each of which vanishes
at its row, column and displayed residual entry.
$$
  \begin{array}{c|c}
     \text{Row centres} &23,\ 0,\ \infty\\
     \text{Column centres} &8,\ 17,\ 16
  \end{array}
  \qquad
        (T_{ij})=
       \begin{pmatrix}13&35&28\\26&24&21\\4&3&19\end{pmatrix}.
$$
All fifteen are distinct, and the node is away from the nine
lines. For the monic cubics with roots on each row or column
of this array, the coefficient minors on $1,T,T^2$ are
$34$ for the row partition and $22$ for the column partition
modulo $37$. These nonzero minors prove the two required
rank assertions. The formulas use only arithmetic with good
reduction here. In particular, after removing the row and
column roots from each cubic line evaluation, the remaining
linear factor has nonzero leading coefficient in this reduction.
All nonvanishings therefore hold on a nonempty open in
characteristic zero. This certificate need not lift to a
prescribed $k$-point in these particular geometric coordinates.
Nonemptiness over the geometric plane suffices because the
original plane has Zariski-dense $k$-points.

[check_tangent.py](check_tangent.py) uses the rank and
determinant operations of [check_linear_charts.py](check_linear_charts.py)
and its own signed minors. It checks the displayed example
and additional ones at $43,67,73$. These checks are for the
geometric construction. No density or prime-value assertion
about its arithmetic specializations follows.
