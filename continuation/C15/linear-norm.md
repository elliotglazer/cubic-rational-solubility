# A restriction on linear norm parameters for paired scalar points

Use the fields of C18/real-norm.md. In particular $K=k(\zeta)$,
$M=LJ$, $F=KM$, with $[M:k]=9$ and
$\operatorname{Gal}(F/K)=\mathbf F_3^2$ acting regularly on the nine
embeddings of $M$ over $k$. The following argument only uses this
regular action. It strengthens the linear-space bound in §3 there by
allowing any rational construction of points with the indicated scalar.
It does not require the parameter to satisfy either determinant equation
of that section.

## 1. Statement

Let $V\subset M$ be a $k$-linear subspace of dimension $r$. In
coordinates on $V$ write $P(x)=N_{M/k}(x)$. Consider the generic
elliptic curve
$$
        E_t:\quad Y^2=X^3+t^2,\qquad
        t=c P(x)^e\pmod {K(V)^{\times3}},
            \qquad c\in K^\times,\quad e\in\{1,2\}.
$$
The arbitrary cube in this formula is harmless via scaling both
Weierstrass coordinates. Work over $K$ so both signs of the scalar
problem identify with this curve, with the corresponding identifications
of their first classes. We use $\lambda=\zeta^2-\zeta$.

* If $r\ge4$, every $K(V)$-point belongs to $E_t[\lambda]$.
  This also holds after any purely transcendental extension and after
  replacing $K$ by any algebraic extension of constants.
* For $r=3$ assume the scalar is nonconstant modulo cubes, and
  suppose there are two $K(V)$-points whose first
  $\lambda$-Kummer classes are the restrictions of two independent
  constant classes in $K^\times/K^{\times3}$. Then all nine
  geometric norm lines are distinct and every pair meets at an
  ordinary triple point. There are exactly twelve such points.
  In particular the nine-line incidence of C18/real-norm.md is
  forced, up to relabeling.
* In either assertion extra variables mapping linearly into $V$
  with image $V$ make no difference. In the first assertion one
  may also multiply $t$ by a rational function of independent
  variables by treating those variables as constants.

Thus replacing the degree-nine form in C18/paired-family.tex with a
linear norm of the same degree and field, but using more independent
coordinates to help a prime argument, cannot work by producing generic
paired rational sections. This does not address specializations having
extra points, nonlinear norm parameters or another extension field.

## 2. Incidence of the factors

Over an algebraic closure the nine linear forms defining the norm are
nonzero and span $V^*$, since the nine embeddings identify the ambient
space with nine independent coordinates. The indices are the affine
plane $G=\mathbf F_3^2$, with translations permuting them by Galois
action. All linear dependencies, and in particular all collinearities of
their projective normals $p_{ij}$, are invariant under translation of
the indices. If two forms are proportional the equivalence classes are
cosets of a nontrivial subgroup, giving at most three distinct normals.
For $r\ge4$ this is impossible. For $r=3$ there would be exactly
three, each repeated three times. The product would be a constant
times a cube. In that case $E_t$ is a constant curve up to
isomorphism, and all its points over a rational function field are
constant. The product divided by the cube of the product of the
three distinct forms, each normalized on a common rational vector,
is constant, and this normalized product is Galois invariant.
The varying-scalar hypothesis in §1 therefore excludes this case.

No four of the distinct normals can be collinear. Indeed a line
containing $m\ge4$ of them uses $\binom m2$ pairs out of 36, with
different lines using disjoint pairs. Its index subset has translation
orbit of length 9 if $3\nmid m$, already impossible. For $m=6$
the orbit has length at least 3, also impossible. Finally $m=9$
contradicts rank at least three. Thus the number of collinear triples
is at most 12 and is a multiple of three, since every triple has
translation orbit of size 3 or 9.

Suppose $r\ge4$. A collinear triple of normals must be indexed by a
coset of a subgroup of order three. Otherwise an affine relabeling puts
it at $(0,0),(1,0),(0,1)$. Translating this triple shows that each
row $j+1$ is in the linear span of row $j$, hence all forms span
at most three dimensions. Each direction giving a coset triple gives
all three parallel triples. If two such directions occur, call them
rows and columns. The four normals at the corners of a two-by-two
subgrid span every normal by the row and column dependencies. They
are independent, and $r=4$.

In the last case choose coordinates in the dual $\mathbf P^3$.
Any two row lines are skew since their vector span has dimension
four. The third row line is the graph of an invertible linear map
between the two complementary two-spaces, from its disjointness
from each. Identifying the two-spaces by this map gives the row
lines
$$
        [(v,0)],\quad [(0,v)],\quad [(v,v)] .
$$
Each column line meets all three and must therefore have the form
$[(a v_j,b v_j)]$ for some fixed $[v_j]\in\mathbf P^1$.
The grid lies on the smooth quadric of proportional pairs. A line
through three distinct points of a quadric lies on it, and here the
only lines on it are the two rulings. This last fact follows also by
adding two rank-one matrices with independent left and independent
right factors, which gives rank two. Hence there are exactly six
collinear triples in this case.

Restrict the forms to a general three-dimensional vector subspace.
In the resulting projective plane all the lines are distinct and
their triple points are exactly the collinear triples counted above.
Indeed each originally independent triple of linear forms remains
independent on a general three-space, a finite list of nonvanishing
conditions. When $r=4$ and there are six triples, the six points
are on a smooth conic. In primal coordinates each is the intersection
of the plane with the annihilator of the two-space of a ruling line.
Those annihilator lines form the two rulings of the corresponding
dual quadric, as one sees in the coordinates above, so a general
plane cuts them on a smooth conic. For $r>4$ there are at most
three triple points.

## 3. A surface computation

Take the resulting arrangement in a geometric projective plane,
write $S$ for its triple points, and blow up $S$ to obtain $B$.
With $H$ the pullback of a line and $D_i$ the exceptional curves
put
$$
       M_0=3H-\sum_i D_i,\qquad K_B=-M_0 .
$$
The reduced strict transform of the nine lines is linearly equivalent
to $3M_0$. It has at worst ordinary nodes. The cyclic triple cover
of $B$ given by this section of $3M_0$ is finite, with direct
image of the structure sheaf
$\mathcal O_B\oplus\mathcal O_B(-M_0)\oplus\mathcal O_B(-2M_0)$.
It has the function field of the cube root of the original norm,
since the exceptional multiplicities removed are three.

Let $D$ be its smooth model after blowing up the singular points.
For completeness these nodes of the branch divisor give surface
singularities $uv=w^3$, resolved by one blowup. In the $w$
chart the strict transform is $u'v'=w$, and in the $u$ or
$v$ chart one solves for the other variable. The local calculation
of higher direct images can be done inside the blowup of the smooth
ambient threefold. Its structure sheaf has zero higher direct images
(as in the blowup of affine three-space, the total space of
$\mathcal O_{\mathbf P^2}(-1)$). The same is true after adding the
exceptional divisor once or twice since $\mathcal O_{\mathbf P^2}(-1)$
and $\mathcal O_{\mathbf P^2}(-2)$ are acyclic. The strict transform
of the hypersurface has multiplicity correction two, so its ideal
sheaf has the latter description up to the pullback of an invertible
sheaf. The exact sequence gives zero first higher direct image for
its structure sheaf. The original hypersurface is normal, being
smooth outside isolated points. Thus the resolution does not change
$H^1(\mathcal O)$.

Serre duality, $K_B=-M_0$, and the blowup computation now give
$$
 \dim H^1(D,\mathcal O_D)
      =h^1(B,M_0)=h^1(\mathbf P^2,\mathcal I_S(3)).
                                                               \tag{1}
$$
Indeed $B$ is rational, the term $-M_0$ is canonical, and the
last equality follows by imposing single vanishing at each exceptional
point. The right side is exactly the deficiency of cubic interpolation
on $S$.

For $r\ge4$ this deficiency is zero. Up to three points always
give independent conditions. In the six-point case restrict to
the smooth conic, where degree three restricts to degree six on
$\mathbf P^1$; restriction is surjective by the conic equation.

In rank three with at most nine triple points the deficiency is at
most one. If there are nine each arrangement line carries exactly
three by transitivity. A line outside the arrangement can contain at
most three, by counting the incident arrangement lines. Take away
one arrangement line with its three points. Restriction to it gives
independent cubic conditions, leaving the quadratic interpolation
problem on the other six points as an upper bound for the deficiency.
Any five impose independent conditions on quadratics: to separate
one target, partition the other four into two pairs whose lines
avoid the target, possible since no four are collinear. In fact
the forbidden pairs through the target form a matching. The product
of the two lines separates. This gives the asserted bound for nine.
For six or fewer triple points there are again no four collinear,
so the same argument for quadratics, followed by multiplication by
a line missing the points, suffices. Finally if there are twelve
triple points, each arrangement line carries four, so a cubic through
all of them would contain all nine lines. The deficiency is then
$12-10=2$.

## 4. Why the two scalar classes require irregularity at least two

Use homogeneity of degree nine to pass to an affine slice of the
projective plane. The omitted scaling variable contributes a cube, and
a point of an elliptic curve over a pure rational extension is constant
along the new rational directions. Indeed a rational map from a smooth
rational curve to an elliptic curve extends across its missing points
and is constant by the genus formula. For $r\ge4$ it suffices to
restrict to general projective planes, since a rational point not
in the fixed finite kernel would remain outside it on a general
plane.

After adjoining a cube root of $t$, the map
$(X,Y)\mapsto(X/t^{2/3},Y/t)$ identifies $E_t$ with $E_1$.
Over the geometric constants the cube root gives the function field
of §3, also for $e=2$. Thus the points give rational maps
$D\dashrightarrow E_1$ equivariant for the deck action and a
nontrivial order-three automorphism fixing the origin. Any constant
map has value in its three-point fixed subgroup $E_1[\lambda]$.

Here are details of the dimension argument. Resolve the indeterminacy
of the maps by point blowups, which preserve $H^1(\mathcal O)$.
A nonconstant map to a curve gives an injection of that curve's
$H^1(\mathcal O)$ by restriction to a multisection and the trace
map for a finite map of curves. Thus (1) equal to zero rules out any
nonconstant map. If (1) is at most one, the combined map to $E_1^2$
cannot dominate: otherwise its finite Stein factor over $E_1^2$
has a split pullback on structure sheaves by normalized trace, and
the connected-fibre map from the smooth model to the Stein factor
has injective pullback on $H^1(\mathcal O)$ by Leray. This would
give dimension at least two. The normalization of any nonconstant
image curve therefore has genus one, by the same curve argument.

Two nonconstant maps from a genus-one curve to $E_1$ differ from
isogenies by translations. Composing one isogeny with the dual of
the other gives an endomorphism of $E_1$. Thus there is a
nontrivial linear relation between the two maps modulo constants
with coefficients in $\mathcal O=\mathbf Z[\zeta]$: the
endomorphism ring is this maximal order, also seen from complex
uniformization. Divide both coefficients by the common power of
$\lambda$ if necessary. The resulting map is still constant since
a fibre of a nonzero isogeny is finite. At least one coefficient
is now nonzero modulo $\lambda$. The same conclusion holds if
one map was constant from the start. The relation is defined over
$K(V)$ on the original twist, since its coefficients are the
standard endomorphisms there. Its constant value after trivializing
is fixed by the deck group, so on the twist the corresponding point
lies in $E_t[\lambda]$.

The first class of a nonzero point of $E_t[\lambda]$ is ramified
on every simple norm component. One can see this by dividing the
point by $\lambda$: the non-kernel three-torsion points have
$X^3=-4t^2$, by the duplication formula, so their inertia is
nontrivial at each of these components since $3\nmid2e$.
In contrast both prescribed constant first classes are unramified
there, and independent even over the rational function field since
the constants are relatively algebraically closed. Applying the
first Kummer map to the relation gives a contradiction whether its
value is zero or nonzero. This proves the two assertions.

## 5. Remaining distinction

The count twelve specifies the affine-plane incidence up to
relabeling. Indeed every pair belongs to a unique triple, and
the four triples through a fixed point pair the other eight. More
directly, the coset triples give all four directions, or there are
three coset triples in one direction and nine translates of a
noncoset triple. In the latter case choose coordinates with the
cosets vertical. Every other triple has one point in each column.
The common sum of its three indices is $(0,c)$ for a fixed
$c\in\mathbf F_3$: translating a triple does not change the sum.
Relabel $(i,j)\mapsto(i,j+c i^2)$. The vertical triples stay
vertical and the other sums become zero. This is only a combinatorial
relabeling. It need not identify the two Galois actions, so no
uniqueness of the parameter over $k$ is asserted.

## 6. The prescribed constant classes force the original labeling

In fact the two independent first classes in §1 remove the ambiguity
of §5. This also provides a direct geometric interpretation of the
two characters. We use the basis
$(i,j)\leftrightarrow\sigma^i\delta^j$ of the embeddings from
C18/real-norm.md and take $\iota$ fixing $M$, so it acts on
indices by $(i,j)\mapsto(-i,j)$.

Let $P_1,P_2$ be the points in §1 with independent characters
$\chi_1,\chi_2$. Because these are constant characters, each
division $Q_s$ with $\lambda Q_s=P_s$ is defined over a
constant field extension of $K(V)$. Indeed the three divisions
differ by the constant rational generator $T=(0,t)$ of the
kernel. The action on one division is the homomorphism representing
the first Kummer class and therefore factors through the Galois group
of the constants. Thus for a Galois element $a$ over $K$,
$$
                        a Q_s=Q_s+\chi_s(a)T.                  \tag{2}
$$
As in §4 a pure scaling variable is immaterial. On the smooth geometric
cover $D$ of §3, trivialization gives morphisms $q_s:D\to E_1$.
For regularity, point blowups resolving any indeterminacy have fibres
which are connected trees of rational curves, on which every morphism
to an elliptic curve is constant. Hence the resolved graph maps back
to $D$ with one point over each geometric point, and is an
isomorphism by properness and normality of $D$. In this argument
one takes the image graph of the resolved map, so its projection
to $D$ is finite and birational.

On the strict transform of each ramified line the value of $q_s$
is constant in $E_1[\lambda]$ by deck equivariance. Identify
this group with $\mathbf F_3$ using the image of $T$, and write
$b_s(i,j)$ for that value. Under a change of the cube root used
for trivialization the map may be acted on by a power of the deck
automorphism on $E_1$, which fixes this subgroup pointwise. Thus
(2) implies
$$
                b_s(a(i,j))=b_s(i,j)-\chi_s(a)               \tag{3}
$$
with the indicated action on points. In particular the characters
factor through $G$, since the subgroup fixing all the lines kills
both. They form a basis of its dual. Therefore
$(b_1,b_2)$ is an invertible affine-linear function of $(i,j)$.

At each original triple point the exceptional line of the blowup
downstairs meets the reduced branch divisor in three distinct points.
Its preimage $C$ upstairs is a smooth connected cyclic degree-three
cover of a projective line branched at these three points, hence has
genus one. It meets the three ramification curves in precisely the
three fixed points of the deck action on $C$. With any of the three
as origin, this action is an elliptic automorphism and the fixed points
are a subgroup of order three. Their images under each $q_s$ sum
to zero, since $q_s|_C$ is a homomorphism plus a translation by a
point of $E_1[\lambda]$. Consequently the three vectors of labels
sum to zero. By (3) the three original indices sum to zero in $G$.
For three distinct indices this is exactly the condition of being a
coset triple. All twelve triples are therefore the twelve cosets of
the four subgroups of order three in the **original** Galois labeling.

## 7. Recovering the linear family over the ground field

Assume the hypotheses of §6. Denote the concurrent centre of the
three lines with the same $i$ by $O_i$. The three $O_i$'s
are not collinear. Otherwise take their line as the line at infinity.
None of the nine lines could equal this line, since no four are
concurrent. In the affine plane take the first two triples as
$X=x_j$, $Y=y_j$, and the last triple as $Y=mX+c_j$ for
$m\ne0$. All nine points of the rectangular grid would lie on
the last three lines. Then for each $x_j$ the three-element sets
$\{y_i-mx_j\}_i$ coincide, impossible by translation in
characteristic zero.

The line through $O_1,O_2$ is defined over $L$, since it is
invariant under $\delta,\iota$. Take an equation $u$ for it
in $V^*\otimes_k L$, and put $u_i=\sigma^i u$. These are
independent coordinates by noncollinearity. Evaluation of the
linear form $u$ therefore gives an isomorphism $V\to L$
of $k$-spaces. Write $x$ for the original inclusion of $V$
in $M$, viewed as a linear form over $F$. It has kernel the
line indexed by $(0,0)$. Thus
$$
                  x=a(u_1-r u_2),\qquad a,r\in F^\times .
$$
Both coefficients are nonzero since that line contains just one
of the centres. Its conjugates have equations
$u_{i+1}-(\sigma^i\delta^j r)u_{i+2}=0$. The intersection of
one from each row is a triple point if and only if the product
of the three ratios is one. Taking $j=0$ throughout yields
$\prod_i\sigma^i r=1$. Divide out these row factors and write
$b_{ij}=\sigma^i\delta^j r/\sigma^i r$. The zero-sum condition
on triples says
$$
          b_{0j_0} b_{1j_1} b_{2j_2}=1
                     \qquad(j_0+j_1+j_2=0).
$$
Taking permutations of $0,1,-1$ gives a common value for the
$b_{i1}$, with all $b_{i,-1}$ its inverse. Taking $1,1,1$
makes this common value a cube root of unity, nontrivial by
distinctness of the lines. Finally $\iota x=x$ and
$\iota u_1=u_2$. Hence the necessary equations are
$$
    \prod_i\sigma^i r=1,\qquad
    \delta r=\zeta^{\epsilon}r,\quad \epsilon\in\{1,-1\},
    \qquad \iota r=r^{-1},\qquad \iota a=-ar.                 \tag{4}
$$
These recover the shape of C18/real-norm.md (2), without assuming
the two determinant equations on the linear space.

For precision, any two such spaces with the same $\epsilon$
differ by multiplication by one element of $M^\times$. Take
$R=r'/r$, fixed by $\delta$ and therefore in $KL$.
By the first and third relations of (4),
$N_{KL/K}(R)=1$ and $\iota R=R^{-1}$.
Cyclic Hilbert 90 gives $t\in(KL)^\times$ with
$R=\sigma^2 t/\sigma t$. Then $\iota t$ is another solution
of the same equation, so $\iota t/t\in K^\times$ has norm one
over $k$. Multiplying $t$ by a suitable element of $K^\times$
makes it fixed by $\iota$, again by Hilbert 90. Thus $t\in L^\times$.
As $u$ ranges through $L$,
$$
  a\{\sigma(tu)-r\sigma^2(tu)\}
      =a\,\sigma t\{\sigma u-r'\sigma^2u\}.
$$
The quotient $a'/(a\,\sigma t)$ is fixed by $\iota$ using
(4), so belongs to $M^\times$, proving the assertion. The two
signs correspond to the two orientations of the cyclic factor:
replacing $r$ by $r^{-1}$ and $a$ by $-ar$ reverses
$\epsilon$ in (4). This last operation need not preserve a
prescribed scalar multiplier. Thus the classification is up to
the stated orientation and a constant norm multiplier, not a
claim that they give the same twist or the same ordered sections.

## 8. Uniqueness of the scalar class

Fix an arrangement with two such independent sections. Then for this
same $P$ even a single further non-kernel generic point with multiplier
$c'$ and exponent $e'\in\{1,2\}$ forces
$$
                      e'=e,\qquad c'/c\in K^{\times3}.          \tag{5}
$$
Here both twists use the Weierstrass convention of §1.

Indeed work geometrically and write $f=(f_1,f_2):D\to E_1^2$ for
the maps from the two original points, before division. They are
dominant together, by the isogeny-relation argument in §4. Thus
$f$ is generically finite of degree $n>0$. By (1) the irregularity
is exactly two. Over the complex numbers the two invariant differentials
pulled back by $f_i$ are independent by generic finiteness and span
all regular one-forms on $D$, by Hodge symmetry for smooth projective
surfaces. One can also see the needed upper bound by integration:
a holomorphic one-form is closed since its exterior derivative paired
with its conjugate integrates to zero by Stokes. Conjugation then
maps the space of forms injectively to $H^{0,1}$, since pairing
an exact conjugate with the original form and a Kähler form gives
zero by Stokes, and the same integral tests the squared norm.

Let $u:D\to E_1$ come from the further point. It is nonconstant.
The deck generator acts on the pullback of the elliptic differential
by $\zeta^{e'}$, since it sends $X/t^{2/3}$ to
$\zeta^{-2e'}X/t^{2/3}$. The two basis forms have eigenvalue
$\zeta^e$, so $e'=e$.

There is a relation
$$
                    [n]u=A f_1+B f_2+\text{constant},
                       \qquad A,B\in\mathbf Z[\zeta].           \tag{6}
$$
To see it, sum $u$ over the $n$ points of a general fibre of
$f$, in the group law of the elliptic curve. This is a rational
map from $E_1^2$ to $E_1$, hence regular by the same graph
argument as in §6. It has the form $A x+B y+\text{constant}$:
a morphism between complex tori sending zero to zero lifts to an
additive linear map, since its derivative is periodic and bounded.
On a small open set with $n$ inverse branches, differentiate the
sum. The expression for the differential of $u$ in the pulled-back
basis has constant coefficients, giving the same coefficients on
each inverse branch. The pullback of the differential of the sum
is therefore $n$ times the differential of $u$, proving (6).

On choosing the common trivialization by $t$, the further point
uses in addition a cube root of $c'/c$. A Galois element over $K$
moving that root fixes $f_1,f_2$ in this trivialization and acts on
$u$ by a nonidentity cube-root automorphism. The coefficients in
(6) are defined over $K$. Subtracting (6) from its conjugate would
make a nonzero isogeny applied to $u$ constant, a contradiction.
This proves (5). The same argument also shows that every generic
point is a rational CM-linear combination of the two sections up to
a constant after trivialization.

For the situation of C18/paired-family.tex use the reference $q_*$
with connecting character $\delta$, and use $q_*^{-1}$ for
$-\delta$. The ratio $r$ of §7 and its inverse occur in these
two constructions. The scalar polynomials, in the letters of the
display labeled pair:polynomial there, satisfy
$$
          F_{q_*^{-1}}(u)
                  =-N_{L/k}(u)^6 F_{q_*}(u^{-1}).
$$
Indeed each $Q_i$ is replaced by its reciprocal, and the product
of the three original $Q_i$'s at $u^{-1}$ is $N(u)^{-3}$.
The sign and the sixth power are cubes. Both reference families have
independent constant first characters, so (5) applies to each.
Combining §7 with (5) proves that every varying rank-three *linear*
norm giving two independent constant first classes as in §1 is this
same scalar family modulo cubes, an invertible linear change of
coordinates over $k$, and possibly inversion in $L^\times$.
For scalars defined over $k$, a constant of $k^\times$ that is a
cube over $K$ is a cube over $k$ by the degree. Inversion is a
birational change of parameters. It need not preserve integral
coordinates or individual local ordered choices.

This restriction concerns only the existence of generic sections.
It does not replace the prime-value hypothesis for the remaining
family. It also leaves open the arithmetic of specializations with
points that do not arise from generic sections.

## 9. Lower bound on the degree for arbitrary rational parameters

Return to the prescribed opposite-sign pair. Over $K$ let the two
independent constant characters cut out $F/K$ as above, with
$\operatorname{Gal}(F/k)\simeq S_3\times C_3$. Allow any rational
function $t\in k(\mathbf x)^\times$ in any number of independent
variables and suppose the two sections over $K(\mathbf x)$ have
these first characters. Then **every irreducible moving branch factor
over $k$ has degree divisible by nine**. A branch factor here means an
irreducible polynomial whose valuation on $t$ is nonzero modulo
three. The hyperplane at infinity cannot be a branch divisor either.

To see this, let $D$ be any geometric component of the factor or the
hyperplane at infinity. At its generic valuation the cyclic cover
$w^3=t$ has total ramification and the deck action is trivial on the
residue field. The constant-field divisions $Q_s$ of §6 give points
of the constant curve $E_1$ over the cover by scaling coordinates
by $w^{-2},w^{-3}$, respectively. By properness each has a reduction
at the unique extension of this valuation, fixed by the cube-root
automorphism of $E_1$ by equivariance. This fixed locus consists
precisely of the three rational points $E_1[\lambda]$. Label $D$
by the two reductions in $\mathbf F_3^2$. As in (3), its label
translates under the two characters, independent of the choice of
$w$. Hence the stabilizer of $D$ over $K$ fixes $F$. In
particular it cannot be the whole group over $K$, which rules out
the hyperplane at infinity.

Normalize an equation of $D$ by a nonzero coefficient, and let $M_D$
be the extension of $k$ generated by the normalized coefficients.
Then $F\subset K M_D$, so $[K M_D:K]$ and therefore $[M_D:k]$
are divisible by nine. The geometric components of an irreducible
factor over $k$ form one orbit of length $[M_D:k]$ with common
degree and no repetitions, giving the bound.

If the total degree of the *distinct* moving branch factors is nine,
there is just one such factor, with nine linear geometric components.
Now $K M_D=F$, and every subgroup of order two of
$S_3\times C_3$ is conjugate to the subgroup fixing $M$. Thus
after choosing the conjugate component its field of definition is
$M$. The scalar is a constant times the norm of a single affine
linear form over $M$, to exponent one or two modulo cubes. Upon
homogenizing this form, the additional factor is a power of a ninth
power, harmless modulo cubes. The independent coordinates are those
on the image $V\subset M$ of this linear form. The homogeneous
change and discarding redundant variables preserve the first classes,
since rational maps from an affine space to an elliptic curve are
constant over its base field. Indeed restriction to generic affine
lines gives maps from the projective line, all constant. Consequently
§1 excludes dimension at least four. In dimension three §§6–8 give
the classified family and its allowed scalar multiplier. Dimension
two leaves a one-parameter family after taking ratios, and dimension
one would repeat the same hyperplane.

This applies in particular to any varying polynomial scalar of
degree at most nine. A numerator and denominator of degree nine
each can have a moving support of degree eighteen, for which the
single-orbit classification has not been used.

## 10. Many linear factors

Continue under the two-character hypotheses of §9. Suppose the entire
geometric branch divisor consists of $n>0$ distinct hyperplanes,
allowing both branch exponents. Let $r$ denote the rank of their
linear equations in homogeneous coordinates. Then
$$
                    r\ \le\ \frac{9n}{2n+9}.                  \tag{7}
$$
In particular $r\le3$ for $n<36$, and $r\le4$ without a bound
on the number of factors. No transitivity assumption on the components
is needed.

**Labels and ordinary lines.** The normals give a finite configuration
of $n$ distinct points in complex projective space. The labels of
§9 are equidistributed among the nine possibilities, even on each
orbit over $K$, by independence of the two characters. A projective
line containing exactly two normals must have them both of the same
label. Indeed at a general point of the corresponding intersection of
the two hyperplanes write $t=u^a v^b$ up to a cube and a local unit,
using the two linear equations as local coordinates transverse to the
intersection. On a transverse smooth surface pass to $u=U^3,v=V^3$
and take a cube root of the unit étale locally. This gives a smooth
surface with a rational map to the cover. Each divided section viewed
on $E_1$ extends across its centre by the graph argument of §6. Its
limits on $U=0$ and $V=0$ must agree. The reductions are constant
on the open smooth part of each branch component by the same fixed
point argument as at the generic point. This proves the assertion
for a general transverse surface. When the parameter space itself
has dimension one the rank is already at most two and (7) holds.

**Distribution in subspaces.** For any subset $S$ of the normals
let $r(S)$ denote its vector rank. Then
$$
                         |S|\le (n/r)r(S).
$$
In fact take the largest subset of maximum density
$d=|S|/r(S)$ among nonempty subsets. It exists uniquely because the
rank of a union plus that of the intersection is at most the sum of
the two ranks, so the union of two maximizers is a maximizer. It
contains every normal in its span and is invariant under the Galois
action, which preserves rank. Write $N=|S|,\ s=r(S)$. The labels
within $S$ are equidistributed and $s\ge2$.

For any point $p$ outside this span, the lines from $p$ to points
in $S$ of other labels are distinct. Each of these $8N/9$ lines
must contain an additional point and this point is outside the span.
All these additional points project to the same projective point as
$p$ modulo the span of $S$. Thus every nonempty projection fibre
contains at least $1+8N/9$ points. There are at least $r-s$ such
fibres since they span the quotient. If $s<r$, this gives
$$
              n\ge N+(r-s)(1+8N/9)>N+(r-s)N/s,
$$
contradicting $N/s\ge n/r$. This proves the distribution assertion.

**Normalization.** The vector with all coordinates $r/n$ is in
the convex hull of incidence vectors of bases of the configuration.
For any real weights in decreasing order, choose the greedy basis,
including an index whenever it increases rank. Its count through each
prefix of length $j$ is the prefix rank, at least $jr/n$. By
summing successive weight differences its total weight is at least
that assigned by the constant vector. Separation of convex sets gives
the claim.

Fix nonzero normal representatives $x_i$ in $\mathbf C^r$. For
invertible complex $A$ put
$$
  \Phi(A)=\sum_i\log\|A x_i\|^2
                 -(n/r)\log\det(A^\dagger A).
$$
This has a finite lower bound. Apply the determinant inequality to
each basis of columns $A x_i$ and average the logarithms with the
convex weights just obtained. Choose transformations approaching the
infimum. For the transformed unit vectors $v_i=A x_i/\|A x_i\|$
one then has
$$
                    \sum_i v_i v_i^\dagger\longrightarrow(n/r)I.
$$
Indeed the derivative along $e^{tH}A$, for traceless Hermitian
$H$ of Hilbert–Schmidt norm one, is
$2\operatorname{tr}(H\sum_i v_i v_i^\dagger)$ at zero. Its second
derivative is bounded by $4n$ uniformly, by diagonalizing $H$
and using the variance formula for the logarithm of the sum of the
weighted exponentials. Hence the largest absolute first derivative
tends to zero by Taylor's inequality. Since the trace is fixed, this
is exactly the claimed convergence.

**Line count.** The sum of $|\langle v_i,v_j\rangle|^2$ over ordered
distinct pairs tends to $n(n/r-1)$ by taking the trace of the square.
A single projective line with $\ell\ge3$ points contributes at least
$\ell^2/2-\ell$ by the same trace inequality in dimension two. This
is at least $\ell(\ell-1)/4$. Every ordered pair of different labels
is on such a line, and distinct lines use disjoint pairs. Since there
are $8n^2/9$ ordered pairs of different labels, this gives
$$
                    n(n/r-1)\ge 2n^2/9,
$$
proving (7).

### Checks

The script linear_norm_check.py enumerates all translation-invariant
partial triple systems on the nine distinct indices of §2. The counts
for $0,3,6,9,12$ triples are $1,4,6,12,9$. Exactly one full
system satisfies the two simultaneous label sums of §6. It also checks
the two ratio orientations of §7 and the rank-ten cubic evaluation at
the twelve triple points for each orientation modulo
$7,13,19,31,37$. These checks only concern the finite incidence and
interpolation calculations.

## 11. A sharper restriction on rank four

In fact $r=4$ in §10 requires $n\ge72$. If both exponents occur,
it requires $n\ge108$.

First in rank four the distribution inequality is strict for every
nonempty proper subset. Indeed a rank-one space has one normal at
most. For a projective line with $L$ normals take two outside points
with independent projections modulo it. Each of these two projection
fibres has size at least $1+L-n/9$, by the ordinary-line argument.
Thus $L\le 11n/27-2/3<n/2$. For a plane with $L$ normals, one
outside point gives $n-L\ge1+L-n/9$, so $L<3n/4$.

Consequently the normalization of §10 is attained by an invertible
transformation. To see this, take a minimizing sequence scaled to
absolute determinant one. Pass to a subsequence where the ordered
right singular vector bases converge. Assign each $x_i$ to the first
basis vector of the limit basis having nonzero Hermitian pairing with
it. With log singular values $d_1\ge\cdots\ge d_4$, each term
$\log\|A x_i\|^2$ is at least twice its assigned $d_j$ plus a
fixed lower bound. Strict distribution implies the cumulative counts
$N_j$ assigned to the first $j$ vectors are strictly greater than
$jn/4$ for $j=1,2,3$. Therefore $\Phi$ is bounded below by
a constant plus
$$
                   2\sum_{j=1}^3 (N_j-jn/4)(d_j-d_{j+1}).
$$
The log singular values are bounded, and compactness gives a minimum.
In what follows use this exact normalization.

Write $c_{ij}=|\langle v_i,v_j\rangle|^2$ and refer to a line as
mixed if the labels of its normals are not all equal. On a mixed
line the sum of the branch exponents is zero modulo three. Otherwise
blow up the corresponding transverse intersection as in §6. The
exceptional curve is itself ramified and meets each branch in an
ordinary crossing. The reduction argument of §10 would give them
all its label. When the exponents on a mixed line are equal, the sum
of its labels is also zero. Indeed the exceptional curve now has
preimage a connected cyclic cover of a projective line with branch
points the directions of the strict transforms. In an affine
coordinate avoiding a branch at infinity, this curve has equation
$w^3=\prod_j (x-a_j)$ after removing cubes and if necessary
inverting the covering coordinate. Its map to $E_1$ from either
divided section is regular. The divisor of $w$ is the sum of the
branch points upstairs minus $\ell/3$ copies of the fibre at
infinity. Its image under the group sum on $E_1$ is zero, since
the pushforward of a principal divisor is principal for nonconstant
maps, and this holds directly for constant maps as well. The three
points over infinity have sum zero by deck equivariance. This proves
the label assertion. In particular a mixed triple has one exponent
and three different labels on one affine line.

Put $m=n/9$. The excess allowed by §10 over the contribution
$1/4$ per ordered pair of distinct labels is
$$
                      B=n^2/36-n=9m^2/4-9m.
$$
If a mixed line has $\ell$ points with label counts $m_a$, the
trace inequality there uses at least
$$
             \frac{\ell(\ell-3)}4+\frac14\sum_a m_a(m_a-1)     \tag{8}
$$
of this excess. These charges are nonnegative. A mixed line with
both exponents has $\ell\ge4$. It has at most $\ell^2/2$ ordered
pairs of opposite exponents, so its first charge alone covers $1/8$
for each such pair. If the exponent populations are $9a,9(m-a)$,
each equidistributed over labels, this costs at least
$18a(m-a)\ge18(m-1)$ for the pairs of distinct labels. Comparing
with $B$ gives $m\ge12$.

It remains to consider equal exponents. Put $P_i=v_i v_i^\dagger$
and $A_a=\sum_{i\text{ of label }a}(P_i-I/4)$, so that $\sum A_a=0$.
The sum of $c_{ij}-1/4$ over ordered pairs of distinct labels equals
$-\sum_a\operatorname{tr}(A_a^2)\le0$. On a mixed line the same sum,
restricted to its pairs of distinct labels, is at least
$$
                       \frac{\ell^2-3\sum_a m_a^2}{4}.          \tag{9}
$$
Indeed the total including the diagonal is at least $\ell^2/2$
for $c_{ij}$, and the same-label contribution is at most
$\sum_a m_a^2$, strictly less if a label is repeated.

There must be a mixed line with $\sum_a m_a^2>\ell^2/3$. Otherwise
we have equality throughout and $A_a=0$ for all $a$. Then each
mixed line is a triple with distinct labels and every cross-label
pair has $c_{ij}=1/4$. For this last assertion the tight triple
has three row sums $3/2$ for $c_{ij}$ including its diagonal,
so each off-diagonal value is $1/4$. The nine real subspaces
spanned separately by $P_i-I/4$ of each label are then pairwise
orthogonal in the traceless Hermitian matrices. Each has dimension
at least three. Indeed $A_a=0$ implies its representatives span
$\mathbf C^4$ and four linearly independent representatives have
linearly independent projectors, whose traceless projections lose
at most one dimension. This contradicts dimension fifteen.

The label multiset on this line of strict inequality cannot be
invariant under translation by any nonzero label vector. Such
invariance distributes its counts in equal triples, giving
$\sum m_a^2\le\ell^2/3$. Hence its orbit over $K$ has at least
nine lines with the same cost (8). Their size $\ell$ is divisible
by three and at least six. At six the zero sum of the labels forces
the only possible multiplicities with $\sum m_a^2>12$ to be
$(4,1,1)$ or $(3,3)$. Indeed $(5,1),(4,2),(3,2,1)$ force two
of the purportedly different labels equal. Each such line costs at
least $15/2$ by (8), and larger sizes cost more. Thus
$B\ge 135/2$, forcing $m\ge8$.

## 12. Quotient labels and rank four through degree eighty-nine

A further incidence argument rules out $n=72,81$, so rank four
requires $n\ge90$.

Fix any nonzero linear functional on the two labels and call the
three values its groups. There must be a line meeting more than one
group with the group counts unequal. Suppose otherwise. The proof
of (9) with the groups instead of the nine labels gives equality
throughout. Indeed the three group sums of the traceless projectors
add to zero, and a line meeting several groups now has sum of squared
counts $\ell^2/3$. Each group is a tight frame, each line between
different groups has exactly one member of each group and
$c_{ij}=1/4$ on all cross-group pairs. In particular for a unit
vector $x$ from group one, the reflection $I-2xx^\dagger$
sends any point of group two to a point of group three. On their
line the reflected vector has inner product of modulus $1/2$ with
both, and is the unique third projective point forming such a triple.
For example take $x=(1,0)$ and the second vector
$(1/2,\sqrt3/2)$. The two modulus conditions fix the third
projective vector at $(-1/2,\sqrt3/2)$.

Choose two distinct nonorthogonal points $x,x'$ in group one,
possible since that group has size $n/3>4$. Choose orthonormal
coordinates in which $x=e_1,\ x'=c e_1+s e_2$ with $c,s>0$
and $c^2+s^2=1$. Scale each unit vector $v$ in group two to
have first entry $1/2$. Since the reflection in $x$ sends $v$
to group three, both
$$
                  |c/2+s v_2|=|-c/2+s v_2|=1/2.
$$
Thus $v_2=\pm i/2$ and its remaining two entries have combined
norm $1/\sqrt2$. For any two vectors of the same sign in group
two, the first two entries of one and of the reflection of the other
are orthogonal. Their full inner product has modulus $1/2$, forcing
their remaining two entries proportional by equality in Cauchy's
inequality. Consequently each sign lies on one projective line.
As group two spans four dimensions, both signs occur and these two
lines are skew. Any pair between them is an ordinary pair. Indeed
there cannot be a point of the other groups on its line by the
one-of-each conclusion, and the secant meets the two skew lines only
in its endpoints. By §10 all such pairs have the same full label.
This makes group two monochromatic in the full labels, a
contradiction. This proves the required unequal-count assertion.

Now suppose $n=72$ or $81$. By §11 the exponents are the same.
The orbit costing at least $135/2$ in §11 has exactly nine members,
all of size six, since the bound $B\le405/4$ allows neither
eighteen members nor size nine on this orbit. Its labels on every
line are contained in one affine line of a common direction $D$.
This follows from the patterns $(3,3)$ and $(4,1,1)$ and the zero
sum rule. All other mixed lines of size greater than three together
can cost at most
$$
                         405/4-135/2=135/4.
$$
Thus none has an orbit of size nine or more. Its label multiset must
be invariant under some nonzero translation. A line of size at least
nine already costs $27/2$ per member. Any orbit of size at most two has
uniform counts of all nine labels, and an orbit of size at least
three for such a line would exceed the bound. In particular the
only possible size at least nine is nine itself with the nine
different labels, since size eighteen alone costs too much.

Consider the quotient by $D$. Any line of size six with a nonzero
translation symmetry of its label counts has either a doubled
affine triple or two distinct parallel affine triples. Either gives
equal group counts or a single group, except when it consists of
two distinct triples parallel to $D$. The size-nine possibility
also gives equal counts. By the first part there must be a size-six
line of the exceptional type, containing the six different labels
of two groups. Call these lines exceptional for this paragraph.

For any fixed normal with label $a$, and any other two labels
$b,c$ on an affine triple with $a$, there are equal numbers of
partners of labels $b$ and $c$. Each mixed projective triple
through that normal contributes equally to those two counts by the
zero sum rule. A doubled affine triple contributes equally, as
does a line with all nine labels. Now take a normal on an exceptional
line, and take the direction from $a$ to $b,c$ to be transverse
to $D$. The exceptional line contributes one partner in just one
of those two labels. A rich line with labels entirely on a parallel
to $D$ makes no contribution. To see that some further exceptional
line must pass through this normal, sum the partner differences over
the three transverse directions, taking the labels $b$ in the
second group present on the chosen exceptional line and $c$ in
the missing group. Each union of two parallel affine triples
transverse to $D$ contributes equally in total, since it has two
points of each group. The chosen line contributes three and the
sum must vanish. Thus a second exceptional line is required at
each of its six normals. These six other lines are distinct.
Each exceptional orbit has size divisible by three, so at least
nine exceptional lines are needed. Their cost $9\cdot9/2$
exceeds $135/4$, a contradiction.

## 13. Fully reducible fibres rule out rank four at every degree

A different argument eliminates rank four with no degree bound if just
one of four natural pencils has all three special fibres completely
split into hyperplanes. Arbitrary multiplicities are allowed, even on
extra hyperplanes which are unramified for the scalar.

Over the geometric constants take a nonzero combination of the two
divided points of §9 with coefficients in $\mathbf F_3$, using
integer lifts and the group law of $E_1$. Its composition with the
quotient $E_1\to E_1/\mu_3=\mathbf P^1$ is deck invariant, so is
a rational function on the original parameter space. Here the
quotient coordinate can be taken to be the Weierstrass ordinate.
The three ramification images of the quotient are the values of
the three $\lambda$-fixed points. The corresponding three fibres
of the rational function contain all the branch hyperplanes,
partitioned by the chosen quotient of the labels. They are distinct
fibres since each full label occurs. Use homogeneous equations for
the pencil after cancellation of common factors.

Suppose all irreducible geometric components of these fibres are
hyperplanes. In the enlarged configuration each component has a
weight, its positive integer multiplicity. The three groups are
the three fibres, of equal total weight $W/3$ each. On every
projective line meeting more than one group, the total weights
there of all three groups are equal. Indeed the three fibre
equations satisfy a linear relation with three nonzero coefficients.
At the generic point of the corresponding codimension-two flat,
the order of vanishing of each is its total weight on the line.
The two smallest orders must agree. If the third were larger, the
two leading products of linear forms transverse to the flat would
be proportional. This is impossible by the disjointness of the
fibre components.

There is no loss in working on the projective span of the original
parameters of §10, of vector rank four in the case to be excluded.
In fact over this rational function field the scalar is independent
of redundant parameters up to cubes, and the divided points descend
after the same scaling. Constant-curve maps cannot depend on extra
rational variables. Equivalently, since the quotient depends only on
the essential variables, its three reduced fibre equations do also.

**Weighted normalization.** Any proper flat of vector rank $s$
has total weight strictly less than $sW/4$. For a point $p$ of
group one, the lines from it to group two split the entire second
group into disjoint subsets, each of weight at least the weight of
$p$. There must be at least three such lines, since they cover
groups two and three and the points of group one also lie in the
span of these two groups. Hence each individual weight is at most
$W/9$. A monochromatic line or plane has weight at most $W/3$.
If a plane contains components of several groups, write $a,b,c$
for their respective totals and choose an outside point $p$,
say in group one. Each line from $p$ to a component of group two
in the plane must have at least that component's weight of group
three outside the plane. The lines are distinct, so $b+c\le W/3$.
Thus $a+b+c\le 2W/3<3W/4$. For a line of weight $D$ meeting
several groups, each group has weight $D/3$ on it. Each outside
point $p$ forces at least $2D/3$ in its projection fibre modulo
that line by the same argument with the two groups other than that
of $p$. Two different projection fibres are present in rank four,
so $W\ge D+4D/3$, yielding $D<W/2$. This proves the assertion.

Apply §11 to these positive weights, replacing each normal by the
corresponding number of copies for normalization only. The resulting
unit representatives satisfy $\sum_i w_iP_i=(W/4)I$. Apply the
group sum proof of §12 with weights to the distinct points.
Specifically the three group sums of $w_i(P_i-I/4)$ add to
zero. On a line meeting multiple groups with weight $D$, the sum
of $w_iw_jc_{ij}$ over all its ordered pairs with diagonal is at
least $D^2/2$. The same-group part is at most $D^2/3$. The
cross-group sum after subtracting $w_iw_j/4$ is therefore
nonnegative. Since its global sum is nonpositive, equality holds
everywhere. Each group is tight and each mixed line of components has
exactly one point of each group, of equal weight. Thus each cross-group
inner product has modulus $1/2$ and the reflection rule of §12 holds.

**Returning to the branch components.** The ordinary-line rule of
§10 still applies to the original configuration. Hence for an original
cross-group pair the unique third point on its line is also original.
Every group contains $n/3>4$ original points. By the reflection
argument of §12, group two in the enlarged configuration lies on two
skew lines. But an original pair between these two lines would have
to share its full label, so all the original points in group two must
lie on just one of them, since that group has three different original
labels. These points thus span a two-space. Fix any original point of
group one. The reflection in it sends all original points of group
three into this two-space. Thus groups two and three of the original
configuration together span at most a three-space, contained in the
span of group two and this one point. Every original point of group
one belongs to the span of groups two and three by the same mixed
triple rule. This contradicts rank four.

It follows that any remaining rank-four example requires a nonlinear
extra component in at least one of the three special fibres of
**each** of the four quotient pencils. Such components automatically
occur with multiplicity divisible by three. Indeed their generic
points are unramified for the scalar. On the cyclic cover the map to
the quotient near a fixed point has ramification order three, and
at the generic point of such a component the divided map is regular
by properness. This argument does not rule out nonlinear extra
components with these multiplicities.
