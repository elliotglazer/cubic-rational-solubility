# A second frame bound for paired linear factors

Use the two independent constant first classes over $K$ of
[C15, §§9–13](../C15/linear-norm.md). Write $n=9m$ for the number
of distinct geometric branch hyperplanes and suppose that their
equations have vector rank four. Then

* $m\ge16$,
* if a branch has order two modulo three, $m\ge23$.

Thus the first possible sizes are at least 144 and 207 respectively.
This argument allows nonlinear extra components of the three special
fibres of any quotient pencil. The bounds are necessary conditions.

## 1. Local exponents

The dual points have labels in $G=\mathbf F_3^2$ with each label
represented $m$ times. Galois over $K$ acts on the labels by all
translations, preserving the exponents $e_i\in\{1,2\}$. A mixed
line means a projective line of dual points on which not all
labels agree. By C15, §§10–11, it has $\ell\ge3$ points, with
$\sum e_i=0\bmod3$. The stronger relation
$\sum e_i a_i=0$ on the labels $a_i$ follows by taking the divisor
of $w$ on $w^3=\prod(x-x_i)^{e_i}$ over the exceptional line and
pushing to the elliptic curve. Each whole fibre over infinity
pushes to sum zero by equivariance.

On a mixed triple the common exponent must be one. Indeed the
exceptional cubic cover has genus one, and at least one divided
elliptic map on it is nonconstant as its three labels vary.
Such a map in characteristic zero is unramified. The deck action
on the elliptic target has derivative $\zeta$ at every fixed
point, whereas at a branch point of exponent two the source
derivative is $\zeta^2$. This contradicts equivariance. The
convention here is $w^3=t$ and $w\mapsto\zeta w$, under which
transport to $E_1$ multiplies the Weierstrass abscissa by $\zeta$.

## 2. First moment and order two

Use the exact normalization from C15, §11. For unit vectors in
$\mathbf C^4$ representing the normals let $P_i=v_i v_i^\dagger$,
$c_{ij}=\operatorname{tr}(P_iP_j)$, so
$\sum P_i=(n/4)I$ and $\sum c_{ij}=n^2/4$. Pairs are ordered
throughout. Relative to $1/4$ for each different-label pair, the
budget remaining off the diagonal is
$$
 B=\frac{n^2}{36}-n=\frac94m^2-9m.
$$
Let $s_a$ denote the counts on a mixed line, $S=\sum s_a^2$ and
$C=\ell^2-S$. This line costs at least
$$
 b_X=(\ell^2+S-4\ell)/4.                                      \tag{1}
$$
This uses the two-dimensional trace inequality
$\sum_{i,j\in X}c_{ij}\ge\ell^2/2$. Distinct lines use disjoint
off-diagonal pairs. All further same-label pairs have nonnegative
cost.

Suppose $q\ge1$ points per label have exponent two. We have
$$
 4B\ \ge\ \max\{24q^2,\ 72q(m-q),\
                    180q(m-q)-27q(9q-1)\}.                      \tag{2}
$$
For the first bound an ordered pair of exponent-two points with
different labels is on a line of size at least four, whose cost is
at least $\ell(\ell-1)/12$. The second bound is the opposite-exponent
charge of C15, §11. For the third, on a line with $u>0$ points
of exponent two and $v>0$ of exponent one, use
$$
 b_X\ge\ell(\ell-3)/4
     \ge 5uv/8-(3/2)\binom u2.
$$
For $u=1$ the congruence requires $v\ge4$. For $u\ge2$ the
second inequality after multiplying by eight reduces to
$8u^2-12u+2v^2-(u+6)v\ge0$. At $u=2$ this is $2(v-2)^2$.
For $u\ge3$ the unrestricted real minimum in $v$ is positive.
Now there are $72q(m-q)$ unordered opposite-exponent pairs with
different labels, and at most $\binom{9q}2$ same-exponent-two pairs
used on these lines. This gives the last bound.

For $1\le q\le m\le22$, substitution in (2) leaves only
$(m,q)=(22,1)$ with equality in its last bound. Equality forces
$S=\ell$ on every mixed line of both exponents, and all other
mixed lines to be triples. Hence every same-label pair is off
these lines and has $c_{ij}=0$, impossible with 22 distinct
points per label in dimension four.

## 3. Second moment

For a mixed line set
$$
 D_X=\sum_{a_i\ne a_j,\ i,j\in X}(c_{ij}-1/4),\qquad
 F_X=\frac83\sum_{a_i\ne a_j,\ i,j\in X}
                 (c_{ij}^2-\tfrac{13}4c_{ij}+\tfrac34).
$$
The second trace inequality on $v_i\otimes v_i$ in the symmetric
square gives $\sum c_{ij}^2\ge n^2/10$. Also
$\sum_X D_X\le0$ by subtracting the same-label contribution
$\sum_a\operatorname{tr}((\sum_{i:a_i=a}P_i)^2)\ge9m^2/4$
from $\sum c_{ij}$. Thus
$$
 \frac{2n^2}{45}\le\sum_X F_X.                                  \tag{3}
$$
In detail, for equal-label pairs use $c^2\le c$. On different-label
pairs write $c^2=c+\tfrac94(c-1/4)-3/16+
(c^2-\tfrac{13}4c+\tfrac34)$. This gives
$n^2/10\le n^2/4-(3/16)(8n^2/9)+(3/8)\sum_X F_X$.

A mixed triple contributes $F_X\le0$. In its two-dimensional span
identify the traceless projectors $\sqrt2(P_i-I/2)$ with real unit
vectors $u_i$ in dimension three, so $c_{ij}=(1+u_i\cdot u_j)/2$.
Put $s=\sum_{i=1}^3u_i$, $h=|s|$. For an unordered edge opposite
$i$ its $\delta=c-1/4$ equals $(h^2-2u_i\cdot s)/4$. If $h=0$
the three deltas vanish. Otherwise
$$
 \sum\delta=h^2/4,\qquad
 \frac{\sum\delta^2}{\sum\delta}
 =\sum_i(u_i\cdot s/h)^2-h^2/4\le 11/4.
$$
For $h\ge1$ this follows from the three unit bounds. For $h\le1$
the three scalars in $[-1,1]$ sum to $h$, so the sum of their
squares is at most $2+h^2$ by convexity. This proves the assertion
since the summand is $\delta^2-(11/4)\delta$. The same sign
$F_X\le0$ holds for three equal label counts $(b,b,b)$, by
averaging over the triples chosen one from each label.

On every other mixed line,
$$
 D_X\ge(\ell^2-3S)/4,\qquad
 F_X\le C/2-6D_X\le4S-\ell^2.                                 \tag{4}
$$
Indeed at most $S$ of the trace including the diagonal comes
from like labels, strictly less for any repeated label, and
$c^2\le c$. For profile $(4,1,1)$ we improve the last bound
from 36 to 24. Using the same real unit vectors as above, let
$w$ be the sum of the two singleton vectors and $z$ the sum of
the four others. The cross-label sum of the $c_{ij}$ is
$8+z\cdot w+|w|^2/2\ge8-4|w|+|w|^2/2\ge2$. Thus $D_X\ge-5/2$,
as claimed. This too is strict for distinct points.

## 4. The small packet count

Now assume $m\le11$. By §2 all exponents are one, and every mixed
line outside the triples has length divisible by three, at least
six, and zero sum of labels. The list of these lines, with label
counts only, is a union of packets consisting of all distinct
translates of one count vector. This holds even if several lines
have the same vector. A packet has size $d\in\{1,3,9\}$.

The following table gives total charges $4b$ and upper bounds $f$
for $\sum F_X$ in the packets of length six, including both
symmetry options for three equal counts. Rows that cannot arise
do not affect the inequalities.

| Profile | $d$ | $4b$ | $f$ |
| --- | ---: | ---: | ---: |
| $A=(3,3)$ | 9 | 270 | 324 |
| $B'=(4,1,1)$ | 9 | 270 | 216 |
| $C'=(3,1,1,1)$ | 9 | 216 | 108 |
| $D=(2,2,1,1)$ | 9 | 198 | 36 |
| $(2,1,1,1,1)$ | 9 | 180 | $-36$ |
| $(2,2,2)$ | 3 or 9 | $72$ or $216$ | 0 |
| $(1^6)$ | 3 or 9 | $54$ or $162$ | $-36$ or $-108$ |

For length nine and packet size nine we have $9(45+S)\le693$,
so $S\le32$, in fact $S\le31$ by parity. Thus $f\le387$ and
such a packet costs at least $9(45+9)=486$. If $S>81/4$ it
costs at least $594$, precluding another positive packet, or
is unaffordable for $m\le10$. If $S\le81/4$ the residual budget
at most $207$ permits at most the positive packet $D$ and cannot
meet (3). A larger length cannot have packet size nine.
For $d=1$ the counts are uniform. For $d=3$ they are constant on
each of three parallel affine triples. The bound
$3\ell(\ell-3)\le693$ implies $\ell\le15$. In lengths 9, 12,
15 these counts either give a single equally repeated triple or
satisfy $4S\le\ell^2$ by the partitions of 3, 4, 5 into three
parts. Thus none gives a positive packet at those lengths.

For clarity, the positive packet lists left by
$\sum4b\le9m^2-36m$ and $\sum f>2(9m)^2/45$ are

| $m$ | Positive packets |
| ---: | --- |
| $m\le7$ | none |
| $8,9$ | $A$ |
| $10$ | $AA,AB',B'B',AC'$ |
| $11$ | $AA,AB',AC'D$ |

The strict bound follows since any packet giving a positive
upper bound must include repeated labels in (4). The table uses
only the displayed costs. For $AA,AB'$ the extra budget is at
most $153$ in units of $4b$, for $AC'$ it is at most $54$, and
for $AC'D$ it is at most $9$. For a lone $A$ at $m\le9$ the
extra budget is at most $135$.

To discard lists containing $A$, fix a label $a$ and take a
direction $u$ of that packet. On a line through a point of label
$a$ its contribution to the partner difference in this direction
is $s_{a+u}-s_{a-u}$. At each such point the sum is zero, since
there are $m$ points of each partner label. Mixed triples give
zero by the sum rule. The packet $A$ has one line with three
points of label $a$ and contribution $+3$ at each, and one with
contribution $-3$ at each. Since another line meets either in
at most one point, the sum of positive contributions, counted
**once per line containing the label**, must be at least nine.
The negative total in absolute value must also be at least nine.

Each $A$ or $B'$ supplies at most three of each sign. For $C'$
the three singleton labels are an affine triple disjoint from
the repeated label. Thus for fixed $a,u$ the capacity is zero
or at most one of one sign and three of the other. For $D$ it
is at most four of either sign. Indeed after translating the two
doubled labels and the two singletons are $\pm v,\pm w$ where
$v,w$ are independent, by the zero sum. Count the steps parallel
to $v,w,v+w,v-w$ separately to obtain at most three of each
sign. In the residual budget just given, the only nonpositive
packets that can contribute are $(1^6)$ with $d=3$, giving at
most one per sign. The equally repeated affine triples and the
uniform nine give zero. At most two such $(1^6)$ packets fit.
Consequently $AA,AB'$ give at most eight per sign, $AC'D$ at
most eight for the smaller sign, and the shorter lists fail too.

Only $B'B'$ with $m=10$ remains. Its budget is exact. Thus all
same-label pairs outside its rich lines are orthogonal. For
any one label the two four-point sets account for at most eight
of its ten points. At least two points remain, orthogonal to one
another and to both sets. Hence both four-point sets lie in
the same vector two-space, contradicting the distinctness of
their projective lines. This proves the first bound $m\ge12$.

[check_rank_four.py](check_rank_four.py) independently lists all
translation packets and counts the lists satisfying the two
moment inequalities and the signed partner test. For $m=10,11$
it gives respectively 6 and 21 lists before that test, then
one and zero.

## 5. Keeping the same-label correction

In fact a refinement of §3 shortens the preceding calculation and
also excludes $m=12,13$. Continue with exponent one throughout, as
justified by §2. Call a mixed line rich if $\ell\ge6$. Put
$K_0=2n^2/45$. Let $U$ be the sum of $c_{ij}$ over off-diagonal
same-label pairs in the whole configuration. Then
$\sum_X D_X=B-U$. Keeping this term in the proof of (3) gives
$$
 K_0\le\sum_X F_X+6(B-U).
$$
For a rich line $X$, denote its own off-diagonal same-label sum
by $U_X$. Since $D_X+U_X\ge b_X$, we obtain
$$
 F_X-6U_X\le C/2-6b_X=-(\ell^2+2S-6\ell).
$$
A mixed triple has $F_X\le0$ and $U_X=0$. Therefore
$$
 \boxed{\displaystyle
 \sum_{X\ {\rm rich}}(\ell^2+2S-6\ell)\le 6B-K_0.}              \tag{5}
$$
Every summand here is positive. The correction in (4) also has a
useful exact form. Write $L_X=S-\ell-U_X\ge0$. Then
$$
 F_X\le 4S-\ell^2-6L_X.                                        \tag{6}
$$
Indeed $D_X\ge(\ell^2-3S)/4+L_X$. These inequalities allow
separate bounds for how often rich lines can occur and how close
their equal-label points must be.

Here are the full small counts. Apply (5) in addition to the two
moment tests, then use the weaker of the two line capacities as in
§4 whenever an $A$ packet occurs. The values are reproduced by
[check_loss.py](check_loss.py).

| $m$ | After (5) | After the weaker sign test |
| ---: | ---: | ---: |
| 5 through 11 | 0 | 0 |
| 12 | 15 | 1 |
| 13 | 33 | 9 |

For $m\le4$ the budget is nonpositive but (3) requires a rich
line. The enumeration amounts to the following integer loops.
For each $\ell=6,9,\ldots$ with $\ell(\ell-3)\le4B$ enumerate
the nine nonnegative integers summing to $\ell$, each at most
$m$, at least two positive, with zero sum of labels. If
$9\ell(\ell-3)>4B$ use just vectors constant on a parallel
partition, and if $3\ell(\ell-3)>4B$ use just uniform vectors.
Group translates into packets of size $d$, discard unaffordable
ones and retain distinct numerical rows. Each row records the
profile, $d$, the two charges from (1) and (5), the upper bound
on $\sum F_X$ from §3 and the two sign capacities. For those
capacities first sort the two sign sums in increasing order in
each direction and then take the two separate maxima over
directions. The weaker global sign is at most the sum of the
larger entries with one of them replaced by its smaller entry.
Choose the row giving the greatest decrease. This is valid even
if the orientations achieving the separate maxima are incompatible.
Enumerate multisets of rows bounded by (1), (3), (5).

Write $J$ for a size-three packet of six distinct labels, $I$ for
the uniform nine, and $T$ for a size-three packet of doubled
affine triples. The single list at $m=12$ is $AAJ^3$. Those at
$m=13$ are
$$
 (6,1,1,1),\qquad
 AA D\,Y\quad(Y=1,T,I,IT,J,JT,J^2),\qquad AA C'J^2.
$$
The first is a single size-nine packet. Its three singleton labels
form an affine line avoiding the majority label. At a fixed label
the six majority points each need compensation along a direction
to one of the singletons, and in that direction there is just
one line of opposite contribution. It cannot meet the majority
line at all six points.

For the remaining lists let $t=1$ or $2$ count the $A$ packets in
one of their directions. At each label there are $t$ positive and
$t$ negative $A$ lines in that direction, each contributing
$\pm3$ at three points. Thus the total of each sign is $9t$.
At most $3t^2$ of this cancels directly between the two sides,
as any two lines meet at most once. Consequently other packets
must supply at least $9t-3t^2=6$ of each sign, now counted
**once per incidence**. An $A$ packet in a different direction
contributes zero. Both $I,T$ give zero. The contributions per
sign of $J,C',D$ are at most $1,3,4$ respectively. The first
two follow by counting as in §4 with the repeated label weighted
by its multiplicity. For $D$, the two pairs $\pm v,\pm w$
give totals $4,1,4,4$ in their four directions. This eliminates
everything except $AA D J^2$ at $m=13$.

In this last case the two $A$ directions coincide. Otherwise
at a fixed label and direction there is just one positive line
with total nine, and negative lines can meet it with at most
$3+3+2=8$ by §4. The two positive and two negative three-point
sets at each label therefore have all four possible opposite
intersections by the aggregate equality above. In particular
their union is connected via shared points. It has at least
$12-\binom42=6$ distinct points. Join pairs sharing an $A$
line. Any two points in this union have a path of length at
most three, as the four lines have intersection graph containing
a four-cycle. Of the at least fifteen unordered pairs at most
twelve belong to these $A$ lines, and at most two belong to $D$.
The $J$ lines use none. Thus at each label at least one such
pair lies outside all rich lines.

The total upper bound on $\sum F_X$ before the $L_X$ correction
is $648+36-72=612$. As $K_0=608.4$, (6) gives
$\sum_{\rm rich} L_X\le0.6$. Also $\sum_{\rm rich}(S-\ell)=252$,
so $U\le B=263.25$ leaves at most $11.85$ for all off-diagonal
same-label pairs outside rich lines. But
$1-c_{ij}=\|P_i-P_j\|^2/2$ in Hilbert–Schmidt norm. For a
chosen unordered pair at each of the nine labels, the path just
constructed gives $1-c_{ij}$ at most three times the sum of
$1-c$ along its path. Counting both orders gives at least
$18-3(0.6)=16.2$ in total outside the rich lines, a contradiction.
This proves $m\ge14$.

## 6. An oriented count for $m=14$

This last extension uses a somewhat larger finite check.
Run [line_tests.py](line_tests.py), importing
[packet_tests.py](packet_tests.py), [check_loss.py](check_loss.py)
and [check_rank_four.py](check_rank_four.py). Only integer
arithmetic and the Python standard library are needed.

Keep the oriented count vectors in each packet. Here $B=315$,
$K_0=705.6$. The same bounds lead to 140 numerical rows of
packet multisets. Two useful pruning checks in the code are as
follows.

* Put $l=\ell^2+2S-6\ell$ and let $f$ be the upper bound on $F_X$
  used in §3. Then $l-f\ge0$. Indeed the largest possible $S$
  is at most $(\ell-2)^2+4$, and a two-label profile
  $(\ell-2,2)$ violates the zero-sum rule, giving in fact
  $S\le(\ell-2)^2+2\le\ell^2-3\ell$. A profile
  $(\ell-1,1)$ is excluded for the same reason.
  Also $l-f/2\ge3\ell(\ell-4)/2$. Thus the running totals of
  $l$, $l-f$ and $\ell(\ell-4)$ are bounded by $6B-K_0$,
  $6B-2K_0$ and $4B-K_0$ respectively.
* At a fixed label, discard all but one of the points in each
  repeated-label set on a rich line. If at least $h>4$ points
  remain using the sum of all such discard counts as an upper
  bound, then the trace inequality costs another $9h(h-4)/4$
  outside rich lines, over the nine labels. On a $(4,1,1)$ line
  set $a=|z|/2$ in the notation of §3. The extra trace cost
  above (1) is $|z+w|^2/2\ge2(a-1)_+^2$. For $a\ge1$,
  $D_X\ge 11/2-4a$ by minimizing $8-2a|w|+|w|^2/2-9/2$,
  and for $a\le1$ we have $D_X\ge7/2-2a^2$. Thus
  $F_X\le24(a-1)_+$. If $b$ such lines are present and the
  remaining budget is $B_*$, their total contribution is at
  most $24\sqrt{bB_*/2}$. This extra check discards none of
  the 140 lists here.

Enumerate orientations up to $\mathrm{GL}_2(\mathbf F_3)$ by
successively taking the least multiset of orientations for each
row under the remaining stabilizer. For each of the four linear
quotients there must be a line meeting multiple groups with
unequal counts, by the reflection argument of C15, §12.
There are 4,591 orientations after this test.

For a line with counts $s_a$ record at label $a$ the four-vector
$$
 w_a(s)=(s_{a+u}-s_{a-u})_{u=(1,0),(0,1),(1,1),(1,2)}.
$$
Only $s_a>0$ gives an incidence. At every point the incident
vectors sum to zero. The following explains the remaining filters
and the successive counts.

1. At $a=0$, the line through $s_0$ points which contributes
   $d\ne0$ in one coordinate needs $s_0|d|$ of the opposite
   sign. Another line contributes at most the lesser of $|d|$
   and the magnitude of its own opposite entry, since it meets
   that line at most once. This leaves 556 cases. The aggregate
   test of §5, applied to the lines with $s_0=3$ and contributions
   $\pm3$ when their two counts agree, leaves 354.
2. On a fixed line $X$ and for a linear combination of the four
   readings with coefficients $0,\pm1$, let $d_a$ be its entry at
   $a$. Sum the demand $s_a|d_a|$ over all labels. Each other
   line $Y$ supplies at most the **maximum over labels** where
   both occur and have opposite signs, of
   $\min(|d_a|,|d_a(Y)|)$. The same test works replacing
   nonzero magnitudes by one. Moreover if both count vectors
   are fixed by a common nonzero translation and each occurs
   at most twice, the two lines cannot share any point of the
   configuration. A Sylow three-subgroup of the finite Galois
   permutation group maps onto $G$ and a lift of this
   translation fixes each line, as it permutes at most two
   copies. A common point would be fixed but its label would
   move. These tests leave 160 cases.
3. At label zero take $s_0$ copies of the nonzero vector of
   each line. They must break up into zero-sum subsets, with
   no line twice in any subset, and no pair of lines together
   more than once. It suffices to try inclusion-minimal nonempty
   zero-sum subsets, since any larger subset can be split while
   preserving the prohibitions. The code lists these subsets
   by splitting the lines into two halves and matching opposite
   sums. It chooses a line still needing incidences and tries
   every available subset through it, decrementing its members'
   requirements and blocking every pair used. The separate count
   of points is relaxed. This leaves 32 cases.
4. For count vectors occurring at most twice, choose copy
   indices equivariantly for the Sylow three-subgroup. This is
   possible since the stabilizer of a count vector acts trivially
   on its copies. Any two rigidly indexed lines meeting at a
   labelled point therefore have nine distinct pair translates,
   one for each translation of that label. A pair with a
   nontrivial translation stabilizer is forbidden. Two pairs
   related by a nonzero translation cannot both be used at
   label zero. Adding this prohibition to the previous recursion
   leaves twelve cases.

The final assertions in the script check two simple descriptions
covering all twelve.

**Ten grid cases.** There are three $A$ packets in the same
direction, and all remaining packets have nonpositive upper
bound $f$. At any label the total contribution of other packets
of either sign along that direction is at most one. Hence it
cannot alter the balance of the multiples of three on the $A$
lines at any point. Each of the three positive lines needs all
three negative ones and meets each in one labelled point. The
nine meetings are distinct. Indeed two opposite lines meeting
one of the three lines at the same point would leave a point
of that line without a partner. This gives a $3$ by $3$ grid at
each of the nine labels.

Equation (6) gives $\sum_A L_X\le(27\cdot36-705.6)/6=44.4$.
For the nine projectors in a grid the sum of squared distances
over all ordered pairs is at most three times the sum over
ordered pairs within its rows and columns. Subtract the grand
mean and decompose the array orthogonally into the row means,
column means and remainder with row and column sums zero. The
sum of row and column within-group squared deviations counts
the first two parts once and the remainder twice. The pair
formula follows since the full group size is nine and each
row or column has size three. Consequently
$U\ge9\cdot72-3(44.4)>315$, impossible.

**Two triangle cases.** The packets are $AA C'D J^2$, in the
notation of §5. Their total $f$ is $720$ so (6) gives
$\sum L_X\le2.4$. At each label join pairs on rich lines.
The graph consists of five edge-disjoint triangles and two
extra edges. It has a two-edge path with endpoints not joined.
Otherwise it would be a disjoint union of complete graphs of
size at most six, since it has seventeen edges. A six-clique
requires at least three extra edges by degree parity, and a
five-clique would require exactly one by the edge count modulo
three, impossible by degree parity. A four-clique requires at
least two by parity but a multiple of three by the edge count.
Thus each triangle and each extra edge would be a separate
component, requiring nineteen vertices instead of fourteen.
Choosing one such path at each label gives
$$
 U\ge 9\cdot34-\sum L_X+18-2\sum L_X
     \ge316.8>315,
$$
as in §5. This proves the bound $m\ge15$. Further extensions
must control larger graphs of equal-label points on rich lines.

## 7. A polynomial ratio test

This further test removes $m=14$ without the last three filters in
§6 and also excludes $m=15$. It is independent of the degree of
any quotient pencil arising from the original elliptic maps.

Take either the three separate labels of an affine triple or the
three fibres of a linear quotient of $G$ as groups indexed by
$i\in\mathbf F_3$. Their common sizes are $M=m$ or $M=3m$.
Let $P_i$ be the degree-$M$ product of the hyperplane equations
in group $i$. For a point $p$ of group $i$ call it regular here if
every line through it has equal counts in groups $i+1$ and $i-1$.
Exactly at such a point the two products restrict to proportional
polynomials on its hyperplane. Indeed restrictions of two other
linear equations to that hyperplane have the same zero locus
precisely when their dual points are on one line with $p$.
Assign the resulting nonzero ratio to each regular point.

If a single ratio occurs at more than $M/2$ points of group
zero, a ratio also occurs at that many points of group one by
Galois translation. The numerical value may change, since field
automorphisms and normalizations of linear equations can change
the ratio. Equality of ratios is preserved. Choose three nonzero
coefficients so that the corresponding linear combination of the
$P_i$ vanishes on these planes of both groups. This imposes just
two ratios of the coefficients. The combination vanishes on
more than $M$ distinct planes and is identically zero. Therefore
on every line meeting more than one of the three groups their
counts are equal. In fact the three orders of vanishing transverse
to that flat are the three counts. If one order were larger than
the two smallest equal orders, the two leading products of
distinct linear factors would be proportional despite being
coprime. This proves the claim. In the quotient case such balance
is impossible by C15, §12. For an affine triple it excludes any
nonzero partner difference along that triple.

To apply this, sum over the rich lines with group counts $(x,y,z)$.
Let $p_+$ be the sum of $x$ for $y>z$, and $p_-$ the sum for
$y<z$. At every irregular point both signs occur because the
total partner difference is zero. The ordinary mixed triples
produce no partner differences for either choice of groups.
Thus there are at least $h=M-\min(p_+,p_-)$ regular points of
group zero. For a quotient round this lower bound up to a
multiple of three, since translations along the kernel permute
its labels transitively. Put
$$
       J=\sum_{y=z>0}\binom{x}{2},\qquad j=\lfloor M/2\rfloor .
$$
Here too only rich lines are needed. If two regular points
carry different ratios, their common line must contain points
of the two other groups. Otherwise restricting both ratios to
the intersection of their planes would equate them. Consequently
there are at most $J$ pairs with different ratios. If $h>j$ and
no ratio occurs more than $j$ times, then at least $j(h-j)$
pairs have different ratios. This follows by taking $h$ points
and filling the equality classes successively to the upper bound
$j$ to maximize the number of equal pairs. For $h>2j$ this
gives an even stronger bound. We must therefore have
$$
                 J\ \ge\ j(h-j)                                 \tag{7}
$$
for all four quotients and for every affine direction with
a nonzero partner difference. A representative affine triple
in each direction suffices by translation.

[ratio.py](ratio.py) evaluates (7) after the aggregate test in
step 1 of §6. For $m=14$ it leaves no orientations. For $m=15$
the successive counts are 732 numerical lists, 717 after the
optional extra trace costs, 106,399 oriented lists with
unequal-count witnesses for all four quotients, 25,026 passing
the individual line test and 21,188 passing the aggregate test.
The ratio test leaves 13, all with packets $AA C'D^3$.

These packets give $f=864$ against $K_0=810$, whence
$\sum L_X\le9$ by (6). At each label the rich same-label graph
of §6 has five edge-disjoint triangles and six additional edges,
so $21$ unordered edges. Their total ordered $c$ contribution
over the nine labels is at least $9\cdot42-9=369$. As $B=371.25$,
only $2.25$ remains outside these edges.

If the graph has a two-edge path $i,j,k$ with endpoints not
adjacent, then there is such a path at each label by Galois
translation. We have
$$
    c_{ij}+c_{jk}\le1+\sqrt{c_{ik}}
$$
by the largest eigenvalue of $P_i+P_k$. Summing across the nine
chosen paths, the sum of the nine square roots is at least
$9-(\sum L_X)/2\ge4.5$. By Cauchy the endpoints cost at least
$2(4.5)^2/9=4.5$ counting both orders, impossible. Thus the graph
is a union of complete components. Five components would allow
one to take five mutually nonadjacent points per label, costing
at least $9\cdot5/4$ by the frame inequality. There are at most
four components. With 15 vertices the least number of edges in
such a union is 21, attained only at sizes $3,4,4,4$. Each
component holds at most one edge-disjoint triangle, whereas five
are required. This proves $m\ge16$.
