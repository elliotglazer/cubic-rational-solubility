# Joint graph elimination for the scalar pair

Calculation, 22 December 2026. The local dimension hypotheses
below are explicit. This does not establish their availability at all
three-adic places.

## 1. The reduced graph

Use a finite set of old places and work over the field of three
elements. Let $U$ be the direct sum of their additive scalar $H^1$,
and $U^*$ the odd scalar sum paired by Tate duality. Write $D$ for the
additive elliptic local condition, so its odd counterpart is $D^\perp$.
Write $n=\dim U$ and $d=\dim D$.

Let $H\subset U$ and $H^\perp\subset U^*$ be the relaxed global images
for the scalar problem, localization injective, imposing the scalar
conditions at all further sites. Assume these further sites also give
the direct sum of the scalar conditions on the graded modules of the
threefold (and that ordinary unramified conditions hold elsewhere).
Thus the global spaces of interest are intersections with
$$
        H^\perp\oplus (F\otimes H),\qquad
        H\oplus(F^*\otimes H^\perp),
$$
respectively, where $F$ is a two-space. Put $L\subset U^*\oplus(F\otimes U)$
for the old local condition in grade $B$ and use $L^\perp$ in grade $A$,
identifying the two-dimensional blocks by the actual residual pairing.
This requires a self-dual polarization at three.

Fix $R=\langle\alpha,\beta\rangle\subset D$ of dimension two. Let
$C\subset R^\perp$ have dimension $s$ and satisfy
$C\cap D^\perp=\langle\tau\rangle$ of dimension one. Include in $C$
any odd directions required in the relaxed space. For example
one can use $C=\langle\tau,\tau_*-\tau\rangle$ if the difference is
independent modulo $D^\perp$, or $C=\langle\tau\rangle$ if the
difference is zero. This choice only concerns the recorded local
spaces. See fano-grassmann.md for how elementary changes of the
relaxed group are implemented.

Define
$$
 U'=C^\perp/R,\quad V=(D\cap C^\perp)/R,\quad U'=V\oplus W.
$$
The dimensions are $v=d-s-1$ and $w=n-d-1$ on $V,W$. For any matrix
$M:W\to V$ take $H/R=\{(Mh,h): h\in W\}$. This gives
$$
      H\cap D=R,\qquad H^\perp\cap D^\perp=\langle\tau\rangle.
$$
Indeed $\dim H=w+2=n-d+1$, so the second equality follows by dimension.

Put
$$
 A_0=R\oplus(F^*\otimes C),\qquad B_0=C\oplus(F\otimes R),
\quad a_0=\dim(L^\perp\cap A_0),\quad b_0=\dim(L\cap B_0).
$$
Define $\mathscr L$ as the image of $L\cap A_0^\perp$ in
$$
 A_0^\perp/B_0= (U')^*\oplus(F\otimes U').
$$
It has dimension
$\ell=\dim L-(2+2s)+a_0-b_0$.
On the right write an element as $(c,z,x,y)$, with $c\in V^*$,
$z\in W^*$, $x=(x_1,x_2)\in V^2$, $y=(y_1,y_2)\in W^2$.
The additional global $B$ vectors, modulo $L\cap B_0$, correspond
exactly to solutions
$$
                       z=-cM,\qquad x_i=My_i .                \tag{1}
$$
Lifting from the quotient creates no obstruction because $B_0$
lies in the global relaxed intersection space before imposing $L$.
The global dimension difference $d_B=\dim B_P-\dim A_P$ obeys
$$
           \ell-2v-w=d_B+a_0-b_0.                            \tag{2}
$$
Indeed $d_B=\dim L-(n+\dim H^\perp)$ by duality.

## 2. A quantitative sufficient test

For each proper subspace $I$ of $F$, put $j=\dim I$ and define
$$
 \ell_I=\dim\big(\mathscr L\cap((U')^*\oplus(I\otimes U'))\big).
$$
For each nonzero subspace $I$ of $F$, including $F$, define
$$
              m_I=\dim\big(\mathscr L\cap(0\oplus(I\otimes U'))\big).
$$
Let $h$ be a lower bound for the ranks of all eight nontrivial
linear combinations of the quadratic forms on $\mathscr L$
$$
                   q_i(c,z,x,y)=c x_i+z y_i,\quad i=1,2.
$$
The following strict inequality suffices for $B_P=L\cap B_0$ with
some graph $M$.
$$
  (1+8\cdot3^{-h/2})3^{d_B+a_0-b_0}
    +\sum_{I\subsetneq F}3^{\ell_I-jv-w+j}
    +\sum_{0\ne I\subseteq F}3^{m_I-jv}<2.                 \tag{3}
$$
In particular $d_B+a_0-b_0\le0$, $h\ge6$, and every exponent
in the two sums at most $-3$ suffice.

Indeed take $M$ uniformly random. For a fixed candidate the vectors
$y_1,y_2$ span a space of dimension $j$. Their relations force the
same relations on $x_1,x_2$, so all four entries belong to the
corresponding $I$ tensor block. The probability of attaining the two
prescribed images, when consistent, is $3^{-jv}$. If $c=0$ then $z$
must vanish and a nonzero solution has $j>0$, giving the last sum.
For $c\ne0$ one must additionally impose $w-j$ independent scalar
conditions and $q_i=0$ must hold. For $j<2$ discard the latter two
equations, giving the first sum over proper subspaces.

For $j=2,c\ne0$ count all simultaneous zeros of the two quadratics.
Orthogonality of characters and the elementary one-variable Gaussian
sum after diagonalization give at most
$3^{\ell-2}(1+8\cdot3^{-h/2})$ zeros. This yields the first term
of (3) by (2). The resulting upper bound concerns the expected
number of *nonzero vectors*. A nonzero solution space contains at
least two, proving the criterion.

For simpler sufficient bounds the dimensions $\ell_I,m_I$ are bounded
above by
$$
 \dim(L\cap(U^*\oplus(I\otimes U)))+4,\qquad
 \dim(L\cap(0\oplus(I\otimes U)))+s+4
$$
respectively. This follows by allowing an arbitrary discarded
$F\otimes R$ component and, in the second bound, a discarded $C$.
Each of the original two quadratics is just evaluation of the odd
component on one additive component. They descend to the displayed
quotient because the discarded components annihilate the surviving
ones. Restriction to $A_0^\perp$ loses at most $2(2+2s)$ in rank.
Quotient by the discarded radical causes no further loss. Thus all
the needed estimates can be checked by adding local dimensions and
local ranks, at a cost independent of the number of places.

## 3. Coupled split places

Here is an explicit source of savings in both sums in (3).
At a sign-split place away from three suppose the additive elliptic
condition is a ramified line and use coordinates making it the
ramified axis. Write $(c,z)$ for the unramified and ramified odd
coefficients and $(y,x)$ for the analogous additive two-vectors.
Evaluation is $c x-z y$ up to scalar. Assume the $B$ condition is
$$
                  y=c p,\qquad z=l(x)+h_0 c,                 \tag{4}
$$
where $p\in F$, $l\in F^*$ are both nonzero. Then the local
dimension is three. With both $x,y$ restricted to a line $I$, the
dimension is two if $p\in I$ and one otherwise. The intersection
with the odd block alone is zero. With the odd block zero one
gets dimension one for $I=F$, and for a line one gets dimension
one if $I=\ker l$ and zero otherwise. Each such place supplies one
dimension to $d$ and one to $n-d$.

On (4) the quadratic belonging to $u\in F^*$ is, up to scalar,
$$
             c\big(u(x)-u(p)l(x)\big)-h_0u(p)c^2.
$$
Its rank is at least two whenever $u$ is not proportional to $l$.
Consequently many copies of two such places with distinct $p$
directions and distinct $l$ directions supply arbitrarily large
savings in every term of both sums in (3), and make $h$ arbitrarily
large. They do not affect $d_B$. This assumes all other growing
blocks have nonpositive contributions to the corresponding excesses.
Decoupled blocks $D_v^\perp\oplus(F\otimes D_v)$ have exactly
zero contribution to those excesses.

One local verification uses only torsion and orthogonality.
Identify the two grades at a split place. Suppose the Frobenius
digit of the threefold is zero on the chosen lift, and the
inertia digit is a block matrix
$$
            \begin{pmatrix}a&b\\ c_0&tI_2\end{pmatrix},
         \qquad t\ne0,\quad b\ne0,\quad c_0\ne0 ,
$$
self-adjoint for the orthogonal sum pairing of the two blocks.
The local Kummer space is a Lagrangian of dimension three. Dividing
the rational first-kernel points supplies the image of this matrix
as pure ramified vectors. If the matrix is invertible or the local
condition is entirely ramified, one gets the decoupled block.
Otherwise this image is a plane. Its orthogonal line has generator
$(1,-c_0/t)$, so orthogonality forces (4) with $p=-c_0/t$ and
$l=b/t$. The remaining scalar $h_0$ is immaterial. This argument
does not infer that the coupled alternative occurs merely from the
rank of the first digit.

## 4. A useful target

If $a_0=b_0=2$, $d_B=0$, and (3) holds, the two global dimensions
are exactly two each. If two classes of $A_P$ and one of $B_P$ are
already Kummer, then all classes in both grades are Kummer under
finiteness of the relevant Tate--Shafarevich groups and a
prime-to-three polarization. Indeed one isogeny kernel on those
groups is zero, and the opposite kernel has dimension at most one.
The three-kernel of the latter source is then at most one-dimensional
by composition in both orders. The alternating perfect pairing on the
three-primary part rules this out unless it is zero. The same argument
then gives zero on the other side. In contrast, dimensions one and
one after removing known Kummer classes need not imply this conclusion.

## 5. Duplication after splitting the sign

Assume the metric on $F$ is anisotropic. Identify the dual blocks
by the polarization. Consider many sign-split copies of each local
type, passing to the sign extension at negative places. Suppose their
multiplicities can be as large as needed relative to all other terms,
with $\dim R,s$ bounded. This argument is conditional on arranging
the field and retaining the graph freedom of §1.

At a split place the scalar space $U_0$ has a perfect alternating
pairing $\omega$ after choosing a cube root of unity, with dimension
$2d_0$ where $d_0$ is the local contribution to $d$. The two grades
coincide there and local duality makes the threefold image
$\Lambda$ a Lagrangian on $M\otimes U_0$, for the tensor product of
the metric on $M=\langle e\rangle\perp F$ with $\omega$.

For any nondegenerate summand $N\subset M$ one has
$$
         \dim(\Lambda\cap(N\otimes U_0))\le d_0\dim N .
$$
Equality is equivalent to $\Lambda$ splitting along $N\perp N^\perp$,
since the intersection in equality is Lagrangian on the first summand
and thus contains the projection. The local excesses in both sums of
(3) are therefore nonpositive, with equality only for splitting along
the corresponding axis. An axis here means $e$ or an axis in $F$.

Such a splitting over the sign extension implies the splitting
downstairs, because those projections commute with the signs and
a class Kummer after restriction is Kummer by corestriction.

For $0\ne u\in F^*$ the quadratic on the split copy is
$\omega(x_e,u(x_F))$ up to scalar. Its vanishing on $\Lambda$
is equivalent by polarization to preservation of $\Lambda$ by
the skew operator
$$
 \begin{pmatrix}0&g_e^{-1}u\\-G^{-1}u^t&0\end{pmatrix}
 \otimes 1
$$
with metric $\operatorname{diag}(g_e,G)$. Its square is a nonzero
multiple of projection onto $e\oplus\langle G^{-1}u^t\rangle$
by anisotropy. Thus if no common axis splits off on every type
of split copy, all ranks in (3) are arbitrarily large and all
the proper excess terms tend to minus infinity. Under that
hypothesis $d_B+a_0-b_0\le0$ suffices.

## 6. When there is a common splitting

Use a finest simultaneous orthogonal splitting along $e$ or axes
in $F$ on the split copies; this also splits all original places by
the preceding argument. Both the baseline spaces and the reduced
intersection split accordingly, with a **common** choice of $M$
in (1). For a block containing $m$ axes from $F$ and $\epsilon$
copies of $e$ ($\epsilon=0$ or $1$), let $l$ denote the dimension of
its part of $\mathscr L$. The ordinary dimension condition becomes
$$
                         l\le m v+\epsilon w                  \tag{5}
$$
on each block. It is necessary by dimension and is unchanged
under mere sign-split duplication, aside from changes to baseline
intersections.

A scalar block on a single axis has failure probability strictly
below $0.45$ under (5). To see this for an additive block, let
$t$ be the dimension of its projection to $W$. For the random graph
to have no intersection it suffices that a random map from this
$t$-space to $V$ modulo the intersection with $V$ be injective.
The target dimension is at least $t$ and the random map has
uniform entries by translation. The argument for an odd axis
uses the dual graph.
The probability of injectivity is at least
$\prod_{i\ge1}(1-3^{-i})>(1-1/3)(1-1/9)(1-1/18)>0.55$.

For a two-axis additive block, the rank-one terms in (3) are
arbitrarily small by absence of common splittings inside this
block. The remaining expected number of nonzero vectors is at most
$3^{l-2v}$, at most one by (5). This gives failure probability
at most $1/2+o(1)$ and is compatible with the scalar block.

In a mixed two-axis block the same proof using (1) and one quadratic
gives expected number at most
$$
                      (1+2\cdot3^{-h/2})3^{l-v-w}+o(1),
$$
with $h$ the rank of that quadratic. Again all terms of deficient
type tend to zero by the absence of further common splittings.
This suffices when the quadratic is nonzero on some split copy
or when the inequality (5) is strict.

The remaining mixed case is $l=v+w$ and the quadratic vanishes
on all split copies, hence also on the original local spaces by
restriction (the local invariant is multiplied by two). The reduced
block is then maximal totally singular for the quadratic evaluation
form on $(U')^*\oplus U'$. The random comparison space
$\operatorname{Ann}(H/R)\oplus(H/R)$ is also maximal totally
singular. Their intersection dimension has **fixed parity**. Here
is a direct proof. Write $P$ for the projection of the reduced
block onto $U'$. Its kernel is $\operatorname{Ann}(P)$ by dimension;
over $P$ the block is thus specified by an alternating form.
With $Q=H/R$, the projection of the intersection is the radical
of that form on $P\cap Q$, and the kernel of projection is
$\operatorname{Ann}(P+Q)$. Hence its dimension is congruent to
$v-\dim P$ modulo two. An odd parity makes avoidance impossible.
An even parity suffices, since the expected count is at most
$3+o(1)$ but failure contributes at least eight nonzero vectors.

## 7. Three scalar blocks

Under (5), avoiding three scalar blocks amounts to finding a
$w$-plane $Q$ avoiding four $v$-planes in $U'$. Indeed include
$V$ as the first plane, enlarge each additive block to dimension
$v$, and for the odd block take the annihilator after enlarging
to dimension $w$. One may choose the enlargements freely.

There is a common complement unless the four planes are the
four distinct members of a pencil (they all contain a common
$(v-1)$-plane and lie in a common $(v+1)$-plane). This exception
is real, since their union covers the latter space. In particular
it is excluded if two of the planes differ by at least two
dimensions, as occurs for repeated genuinely different scalar
local conditions of equal half dimension.

Here is a proof by induction on $v+w$. The cases $v w=0$ are
immediate. For $w=1$, failure means four hyperplanes cover
the space. They must all be distinct and form a pencil: after
one hyperplane is removed, the other three must cover the remaining
points with no overlap by counting, forcing their pairwise
intersections into the first. Use duality for $v=1$. In general,
if all pairwise intersections have codimension at most one inside
the planes, they all share a $(v-1)$-plane or lie together in a
$(v+1)$-plane. Indeed for a pair of distinct planes intersecting
in $P$, every other plane either contains $P$ or lies in the
sum of that pair, by intersecting it with both planes. A plane
of the first type outside the sum and one of the second type
not containing $P$ would intersect in dimension at most $v-2$.
Quotienting by the common intersection or dualizing reduces this
case to the preceding argument.

Otherwise choose two planes differing by $r\ge2$ dimensions.
If $r>2$ quotient by any line outside the four planes (by counting
there is one); their images still differ by at least two. If $r=2$
and $w>2$ one may also avoid their sum by counting, preserving this
difference. Apply induction and lift the resulting complement.
For $r=2$, $w=2$, $v>2$ use duality first.

In the last case $v=w=2$, the selected two planes are complementary.
A uniformly random graph of an invertible map between them misses
both. A third plane meets this graph with probability strictly less
than one half. Indeed each of its four lines meets it with probability
zero if on an axis and $1/8$ otherwise. If no line is on an axis,
the third plane is itself one of the graphs so the union bound
is strict. This treats both remaining planes simultaneously
and finishes the proof.
