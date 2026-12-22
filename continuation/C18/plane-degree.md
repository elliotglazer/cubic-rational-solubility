# From the degree form of a paired curve to a plane curve

Use the signed pairs and the geometric pairing convention of
[nine-branch.md](nine-branch.md). Let the twist have nine geometric
branches and let the two constant first characters be independent
over $K=k(\zeta)$. We assume the paired plane for these characters
exists, as in [generic-points.md](generic-points.md). Take
$\lambda=\zeta^2-\zeta$. Write $Q,R$ for the ordered divisions
on the geometric cover $C$, viewed as maps to $E=E_1$, and put
$$
 H=\begin{pmatrix}3a&\lambda b\\-\lambda b&3c\end{pmatrix},
 \qquad D=\det(H)/3=3ac-b^2,
$$
so that the degree pairing is linear in its **first** variable.
By [all-exponents.md](all-exponents.md), all nine branch orders
are one modulo three.

Let $B$ be the paired parameter plane, $\widehat B$ its blowup
at the twelve triple points of the nine lines, and
$\pi:\widetilde A\to\widehat B$, $p:\widetilde A\to E^2$ the
geometric covers and contractions of nine-branch.md §4.
Use $L$ for the class of a line in this plane. The twelve centres
are grouped into four triples according to the parallel partitions
of the nine lines as in [pencils.md](pencils.md). Write
$\mathcal E_i$ for the sum of the three exceptional divisors
in the $i$-th group. Use the ordering by linear labels of
$$
                  Q,\quad R,\quad Q+\zeta^2 R,\quad Q-\zeta R.
                                                               \tag{1}
$$
More precisely a group comprises the three triple points whose
incident lines are the fibres of the corresponding linear label.
Over $K$ each group is transitive by the two first characters.
The sign involution fixes the first two groups and interchanges
the last two.

**Degree formula.** There is a $k$-rational curve $\Gamma$ on
$\widehat B$ whose normalization is the parameter line, such
that the paired scalar pulled back to this normalization is
the given twist modulo cubes. Write
$$
              [\Gamma]=dL-\sum_{i=1}^4 m_i\mathcal E_i .
$$
Each of the nine strict transforms of the arrangement lines
meets $\Gamma$ with total intersection number $m$, where
$m\ge1$ and $m\equiv1\bmod3$. The precise equalities are
$$
 \begin{split}
 (m_1,m_2,m_3,m_4)&=(a-m,c-m,a+c+b-m,a+c+b-m),\\
 d&=3(a+c-m)+2b,\qquad
 \Gamma^2=2D-3m^2,\qquad (-K_{\widehat B})\cdot\Gamma=3m .
 \end{split}                                                   \tag{2}
$$
There are always signed choices of the two generators,
allowing the second first character to change sign, for which
$$
   -\tfrac32\min(a,c)\le b\le0,\qquad
   3m_i\le d,\qquad d\le 2D/m-3m,\qquad D\ge2m^2 .             \tag{3}
$$
In particular $m=1$ for $D<32$, and then the arithmetic genus
of $\Gamma$ is $D-2$.

## 1. Descent and intersection numbers

The ordered divisions give a birational map of $C$ onto their
image $Z\subset E^2$ by nine-branch.md §1. At its generic point
we can use the inverse to $p$, whose exceptional image consists
of the nine fixed points. This uses the birational morphism on
the resolved plane, not a chosen affine formula at a possible
pole. The inverse is compatible with the Galois action because
the two ordered-division transformations on the standard plane
and on $C$ are identical, including translations. It also
intertwines the deck actions. Thus the quotient gives
$\Gamma$ over $k$, birational to the parameter line. The
radical on the paired plane pulled back to $C$ divided by
the original radical descends to a rational function on the
parameter line over $k$. This proves the scalar assertion
as in §5 there, without assuming smoothness of $Z$.

The curve $\Gamma$ cannot be exceptional for the plane blowup,
since none of the twelve centres is fixed by the positive
Galois group. It is not an arrangement line, as those lift
to curves contracted by $p$. Its multiplicities at the centres
are constant on each group. Each arrangement line passes through
one centre of each group, so its strict transform meets $\Gamma$
with intersection $m=d-\sum_i m_i$.

The strict transforms of the nine lines are disjoint. On the
normalization of $\Gamma$ the pullback of their sum, reduced
modulo three, gives exactly the branch divisor of the cyclic
cover. Indeed the exceptional multiplicities subtracted on
the plane blowup are three. By Galois transitivity on the
nine lines and the nine branches, each line accounts for
one branch, and all its other local intersection orders are
multiples of three. This gives the assertion on $m$.
The canonical class on the blowup is $-3L+\sum_i\mathcal E_i$,
giving the last intersection in (2).

## 2. Four degree-three maps on the plane

On the resolved plane the maps in (1) on the elliptic product
induce morphisms to the elliptic quotient line $E/\langle\zeta\rangle$.
Indeed on $\widetilde A$ compose $p$ with the stated homomorphism
to $E$ and the elliptic quotient. This is invariant under the
deck group and descends to $\widehat B$.

For each of the four maps, a fibre has class
$$
                         3L-\sum_{j\ne i}\mathcal E_j.        \tag{4}
$$
To see this, restrict to a general line. On its cyclic cover
the degree form of nine-branch.md §4 is $a=c=1,b=-1$. The
four degrees calculated with this form are all three. For
the diagonal pair the general formula for the degree is
$3(a+c+b)$ since
$\lambda(\zeta-\zeta^2)=3$. The quotient maps have the same
degrees, proving the coefficient of $L$ in (4).

Each special fibre over a fixed elliptic label contains the
three arrangement lines with that label since their preimages
are contracted to the corresponding points in $E[\lambda]^2$.
That uses up the entire plane degree. The three products of
the three line equations thus define the pencil on the plane.
Their common base consists exactly of the nine triple points
in the other groups, all simple since the three lines there
belong to distinct fibres. One blowup resolves each of them
and no blowup is needed at any other centre. This proves (4).

The degree of (4) on $\Gamma$ is $3(m+m_i)$. Equating this
with the degree of the corresponding map in (1) gives the
first two formulas of (2). Substitution in
$\Gamma^2=d^2-3\sum m_i^2$ gives $2D-3m^2$. The arithmetic
genus formula follows by adjunction.

## 3. Reduction over the given field

Apply the following changes as necessary. Each is an invertible
integral transformation on $E^2$. It respects the signed affine
laws with the second first character negated and leaves the
scalar unchanged. Pass to the paired plane of that sign in
each new presentation.

* If $b>0$, replace $(Q,R)$ by $(Q,-R)$. This negates $b$.
* If $2b<-3c$, use $(Q+\lambda R,-R)$. The new coefficients
  are $(a+2b+3c,-b-3c,c)$ in the order $a,b,c$.
* If $2b<-3a$, use $(Q,\lambda Q-R)$. The new coefficients
  are $(a,-b-3a,c+2b+3a)$.

In each case $m$ remains unchanged. Indeed it is the
multiplicity of $Z$ at any one of the fixed points. To see
this write $D_i$ for the exceptional curves of $p$, with
indices here ranging over the nine lines. The strict lift
of $Z$ is $\pi^*\Gamma$ since its degree over $\Gamma$ is
three. Intersecting it with $D_i$ gives $m$ by the projection
formula. This intersection is the multiplicity since $p$
contracts disjoint $(-1)$-curves to distinct smooth points.
All three changes permute those points.

By (2) each step strictly decreases $d$, respectively by
$4b,-(2b+3c),-(2b+3a)$. This terminates and proves the first
inequality of (3). The inequalities $3m_i\le d$ are exactly
those three stopping conditions. Now
$$
       2D-3m^2=d^2-3\sum m_i^2\ge d^2-d\sum m_i=dm,
       \qquad d\ge m ,
$$
proving the remaining bounds.

## 4. The first cases and the converse for $m=1$

For $D\le8$ the possibilities after the reduction are as follows.
Where $a\ne c$, exchanging the first two entries is a further
possibility, with $m_1,m_2$ exchanged as well.

| $D$ | $(a,c,b)$ | $d$ | $(m_1,m_2,m_3,m_4)$ |
|---:|---|---:|---|
| 2 | $(1,1,-1)$ | 1 | $(0,0,0,0)$ |
| 3 | $(1,1,0)$ | 3 | $(0,0,1,1)$ |
| 3 | $(2,2,-3)$ | 3 | $(1,1,0,0)$ |
| 5 | $(1,2,-1)$ | 4 | $(0,1,1,1)$ |
| 6 | $(1,2,0)$ | 6 | $(0,1,2,2)$ |
| 8 | $(1,3,-1)$ | 7 | $(0,2,2,2)$ |
| 8 | $(2,2,-2)$ | 5 | $(1,1,1,1)$ |

Indeed $D\ge 3ac/4$ by the bound on $b$ in (3), giving a
finite enumeration. When $m_i=0$ the associated affine
direction is necessarily a cubic pencil, by (4) or by
[cubic-pencils.md](cubic-pencils.md) §1.

Conversely take any geometrically integral geometrically
rational curve $\Gamma$ on the resolved plane with the stated
multiplicities, avoiding the arrangement lines as components
and with $m=1$. Suppose it is defined over $k$ or over an
extension $k'/k$ of degree prime to three. Then each strict
line meets the curve once, necessarily at a smooth point
transversely. These points are distinct because the lines
are disjoint. The normalization is rational over the field
of definition: it has a rational divisor of degree nine,
so adding four canonical divisors gives a divisor of degree
one, effective up to linear equivalence by Riemann–Roch.

The normalized scalar has exactly nine branches of order
one, with the original independent characters after base
change to $Kk'$. The cyclic cover is integral by those
branch orders. The two original maps on $\widetilde A$
restrict to this cover with their original affine Galois laws.
Equivalently these laws extend by the resolved morphism even
if some affine coordinate formula is undefined along the
curve. This supplies the paired divisions. The degree entries
follow from (4) as before. If $\zeta$ belongs to $k'$, the
two derived characters there are viewed without the sign
involution. The geometric morphisms still have the indicated
degree entries.

The rows $D=5$ and the second $D=8$ have an arithmetic
existence argument in [quartics.md](quartics.md). The further
case $D=11$ gives [examples with no pencil](septics.md).
The table alone does not imply any case is realized by a
curve over the original field with prescribed local conditions.
