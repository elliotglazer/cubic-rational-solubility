# Two cubic pencils on a regular nine-point array

Consider nine distinct points of a projective line over an
algebraically closed field of characteristic zero, indexed by
the affine plane $G=\mathbf F_3^2$. For each of the four directions
take the three homogeneous binary cubics with roots the respective
parallel triples. Their span has dimension two or three. Call a
direction of rank two a pencil. This is the branch invariant
of [tangent.md](tangent.md) with its affine labels retained.

**Theorem.** If at least two directions are pencils then there are
exactly two or exactly four. The four-pencil arrays are precisely
line sections of the nine-line arrangement of
[real-norm.md](real-norm.md), up to affine relabeling and
projective parameter change. A two-pencil array is obtained
from an irreducible singular plane section of the split cubic
surface there, using its normalization. Its points, with the two
pencil partitions as rows and columns, can be written
$$
                 T_{ij}=y_j/x_i,\qquad
    \sum_i x_i^{-1}=\sum_j y_j^{-1}=0,\qquad
    \prod_i x_i=\prod_j y_j\ne0 .                             \tag{1}
$$
Here we use geometric coordinates, and either a node or cusp is
allowed for the singularity. Section 4 gives an arithmetic
consequence for the four-pencil case.

## 1. The split surface has two alternatives

Take two pencil directions as rows and columns, and write $A_i$
and $B_j$ for their binary cubics. Rescale the individual forms
so that $\sum A_i=\sum B_j=0$. All coefficients of either
linear dependence are nonzero by disjointness of the three sets
of roots in that direction. The products have the same roots,
so after scaling one triple in common we also have
$\prod A_i=\prod B_j$. This gives a morphism
$$
  \mathbf P^1\longrightarrow X_0,\qquad
    X_0:\ \sum_i A_i=\sum_j B_j=0,\quad
                     \prod_i A_i=\prod_j B_j
$$
to the smooth split cubic of real-norm.md. There are no base
points since the row cubics have disjoint roots. The two
pencils are distinct since a row and column cubic share a root
but are not proportional. Two independent members of the same
base-free pencil cannot share a root. The span of the six forms
has dimension three or four. The degree of the image times the
degree of the map is three, hence the map is birational. In
dimension four the image is a twisted cubic by completeness
of the linear system of degree three. In dimension three the
image is a plane cubic, necessarily singular by its genus, so
the plane is tangent at a singular point. In either case the
image meets each of the nine lines $A_i=B_j=0$ once, at the
corresponding array point. Indeed the pulled-back ideal of
the two coordinates has just that simple zero.

## 2. The twisted cubic gives four pencils

Use the blowup presentation of $X_0$ from real-norm.md over
the geometric field. The nine lines are the strict transforms
of the nine joins of the coordinate and Fourier triples.
Indeed the two triples of surface coordinates there are the
products of the three line equations along the two diagonal
directions. Thus each line maps to the indicated boundary
line with its two product indices, an invertible linear
relabeling over $\mathbf F_3$.

The twisted cubic is not an exceptional line. Write its
plane degree as $d$, and its multiplicities at the two
triples as $m_i,n_j$. The intersection requirements above
say $d-m_i-n_j=1$ for all $i,j$, so these multiplicities
are respectively constant, say $m,n$. Its square on $X_0$
is one by adjunction, since its anticanonical degree is
three. Thus
$$
        d=m+n+1,\qquad
             m^2+n^2-mn-m-n=0 .
$$
The nonnegative solutions are
$(0,0),(1,0),(0,1),(2,1),(1,2),(2,2)$. This follows also
by translating both entries by one to get the equation
$p^2+q^2-pq=1$.

The plane quadratic transformation with the coordinate
triple as centres sends $(m,n)$ to $(1+n-m,n)$. Indeed the
new degree is $2d-3m$ and the first three multiplicities are
$d-2m$ by the lines joining pairs of centres. The Fourier
points are on none of those contracted lines. In the chart
of nonzero coordinates the map is entrywise inversion, which
preserves the nine-line arrangement and changes column
index $j$ to $-j$. Similarly the transformation centred at
the Fourier triple sends $(m,n)$ to $(m,1+m-n)$, by the
Fourier interchange of the two triples. These maps on the
six-point blowups are isomorphisms: blowing up the three
coordinate points resolves the usual quadratic transformation
in both directions, and the other three points and their
images are in the torus chart. In particular the marked line
intersections on the curve are preserved. The two operations
reduce every listed pair to $(0,0)$, and their relabelings
are affine. Thus the twisted case gives a line section and
has four pencils by tangent.md §2. Conversely any line section
with nine distinct points has those four pencils.

## 3. The plane case gives exactly two pencils

Here the row and column pencil spaces have a common form $H$,
unique up to scale. It is nonzero at every array point, since
otherwise a row and column cubic would both be proportional
to it. On the image plane with $H\ne0$ we can therefore use
coordinates $x,y$ in which the rows are $x=x_i$ and columns
$y=y_j$. For example divide a complementary member of each
pencil by $H$. The plane equation is
$$
           \prod_i(x-x_i)=\prod_j(y-y_j),
$$
after scaling $x,y$ over the geometric field. At infinity
it is smooth by the distinct linear factors of $x^3-y^3$.
Translate the unique singular point to $(0,0)$. The common
critical value is nonzero, since the two cubics are squarefree.
Their linear terms vanish and their constants are equal, so
the equation becomes
$$
                   x^2(x-a)=y^2(y-b),\qquad a^3\ne b^3.        \tag{2}
$$
Equality of cubes would yield a line component. The array
coordinates are all finite and nonzero, satisfy (1), and
the projection from the singularity is $T=y/x$. It is a
degree-one map on the normalization. This proves (1).

Put $X_i=1/x_i$ and $Y_j=1/y_j$. Write
$$
 X_i=A\zeta^i+B\zeta^{-i},\qquad Y_j=C\zeta^j+D\zeta^{-j},
          \qquad U=A^3+B^3=C^3+D^3\ne0 .
$$
This follows from the two vanishing sums and equality of
the products. The three monic cubics on the triples
$j=i+h$ all have constant coefficient $-1$. Their two other
nonleading coefficients are the negative of the sum and the
sum of inverses of the three $T_{i,i+h}$. These sums are
$$
 \begin{split}
 S_h&=\frac3U(AC^2\zeta^{-h}+BD^2\zeta^h),\\
 R_h&=\frac3U(B^2D\zeta^{-h}+A^2C\zeta^h).
 \end{split}
$$
Indeed $Y_i^{-1}=(C^2\zeta^{-i}+D^2\zeta^i-CD)/U$ and
similarly for $X_i^{-1}$. Both lists sum to zero. A rank
drop for the three cubics therefore requires
$(AC)^3=(BD)^3$. Since $U\ne0$ this says
$A^3=D^3,\ B^3=C^3$. But
$a=\sum_i x_i=-3AB/U$ and $b=\sum_j y_j=-3CD/U$,
contrary to (2). For the triples $j=-i+h$ interchange
$C,D$ and negate $h$ in the same calculation. Both diagonal
ranks are three. This proves the dichotomy, including when
one coefficient of (2) is zero.

## 4. Four pencils over the original ground field

Use the number field, ordered points and nine geometric branches
of nine-branch.md. Suppose all four pencil ranks are two and
the branch valuations are one modulo three. Then (2) of that
note holds **without** its smooth-image hypothesis. To see
this, first label the branches equivariantly by the nine lines
of the standard paired arrangement. Such a labeling exists:
on the positive group both actions are regular through the
two independent characters $y,\delta$. On the full group the
permutation quotient is $S_3\times C_3$, and the stabilizer
of a branch has order two. All order-two subgroups in this
quotient are conjugate, and the same holds for the stabilizer
of a line. This argument uses the first-pair labels of §1 of
nine-branch.md. In particular it identifies all four intrinsic
parallel partitions, independently of any affine origin.

Over geometric constants the four-pencil argument identifies
the branch divisor with the restriction of the arrangement
to a line, with some affine relabeling. We explain carefully
how to keep the initial labels. Choose as the two pencils
in §1 the two **diagonal** directions for the desired labels,
with their triples indexed exactly by the products (3) of
real-norm.md. In the blowup presentation each boundary line
then has its prescribed original pair of labels. In the two
quadratic transformations of §2 one can retain labels of
the row and column points: the unchanged rows are the
coordinate centres of the new plane, labelled by which old
row line pencil maps to them. The columns are just inverted
in the normalized coordinates. More explicitly the maps
send
$v_{i+1}=\zeta^{\epsilon j}v_{i+2}$ to
$v_{i+1}=\zeta^{-\epsilon j}v_{i+2}$ when the coordinate
triple is used. Using the column triple gives the transposed
operation after the Fourier interchange. Consequently the
result is a line in one of the two **labelled** arrangements
(5) of linear-charts.md. These are the arrangements coming
from the two allowed signs of $\delta$.

For a fixed such sign the linear map of the parameter line
into the paired plane with the prescribed preimages is unique.
Indeed in normalized coordinates each of the three ratios of
the two coordinate forms in one row is the unique projective
linear function taking the three designated parameter points
to $1,\zeta,\zeta^2$ in the required order. None of the
coordinate pairs can be proportional, since that would make
the row intersections coincide. The ratios determine the
map. As both systems of labels have the same Galois action,
uniqueness gives descent to $k$. Thus the branch patterns
agree by a $k$-line parameterization $\ell$.

The ratio $t_B(\ell(u))/t(u)$ now has divisor divisible by
three, including at infinity. On $\mathbf P^1_k$ this makes
it a cube up to a constant by vanishing of the degree-zero
Picard group. Over $K=k(\zeta)$ the two scalars have the
same independent constant first classes, negating the second
point if needed. Here the standard line inherits the ordered
divisions since the formulas are defined on a dense open:
no $k$-line is a coordinate line, and failure of distinct
conjugates on the norm-one parameter would force a vanishing
factor of the norm polynomial. The [multiplier test](multiplier.md)
therefore makes the constant a cube over $K$ and hence over
$k$. This proves the assertion for scalar classes. It does
not identify the given pair with the pair obtained by restricting
the standard points to that line.

The comparison in this section uses exponent one. The
[opposite exponent obstruction](opposite-exponent.md) shows
that under the other assumptions exponent two is impossible.
This does not classify configurations with at most one pencil
or descend a general two-pencil tangent model with its
prescribed scalar normalization.

[check_pencils.py](check_pencils.py) verifies the tangent
rank list for all 14,076 pairs of unordered reciprocal triples
with equal product, sum zero, nonzero distinct entries and nine
distinct ratios in the fields of $19,31,37,43,67,73$ elements.
The two triples are distinguished and each is taken in its
increasing residue order. The calculation also verifies the
five-dimensional label description and the nonzero alternating
pairings for each of the 192 ordered bases of rank-one
quadratics in the opposite-exponent argument.
