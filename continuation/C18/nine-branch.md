# Smooth images for a scalar with nine branch points

Use the number fields, characters, elliptic curves and conventions
of [generic-points.md](generic-points.md). Write $B=\mathbf P_k(L)$
for the standard paired plane, with scalar $t_B=-F/2$ on any chosen
affine chart. Both choices of the constant additive character
$\delta$ and $-\delta$ are allowed, using $q_*$ and $q_*^{-1}$
respectively. The two choices give potentially different line
sections in the common scalar family.

Let $t\in k(u)^\times$ have exactly nine distinct geometric
places of $\mathbf P^1$ where its valuation is not divisible by
three. Assume there are points on the two signed elliptic curves
with ordered divisions $Q,R$ satisfying (1) of generic-points.md
for the same independent constant $y,\delta$. Let $C$ be the
smooth projective curve of $s^3=t$. On geometric constants
consider
$$
   f:C\longrightarrow A=E_1^2,\qquad
             f=(Q_0,R_0)=([s^{-1}]_{\rm sc}Q,[s^{-1}]_{\rm sc}R).
                                                               \tag{1}
$$
**Theorem.** The map is birational onto its image. If its image
is smooth, there is a $k$-line in one of the two paired planes
and a degree-one $k$-parameterization $\ell:\mathbf P^1\to B$ of
that line satisfying
$$
                       t_B(\ell(u))/t(u)\in k(u)^{\times3}.
                                                               \tag{2}
$$
In this case all nine branch valuations are one modulo three.
The smoothness is required of the image of the two **divisions**,
not just of the source. An equivalent numerical test for the
smoothness hypothesis is given in §2.

## 1. All nine fixed points and the normalization

The deck action $s\mapsto\zeta s$ acts on (1) by simultaneous
$\zeta$. Thus the nine ramification points go to $A[\lambda]$.
The positive absolute Galois group acts on their image labels
by translations through the entire $\mathbf F_3^2$. Indeed
extend a constant-field element $h$ by fixing $u,s$ in the
function field. The two functions in (1) are translated by
$(y(h),\delta(h))T_1$ for positive $h$, while the values at
fixed points are rational over the constants of the base
since $T_1$ is rational. Evaluation therefore gives the
opposite translation on the labels of the conjugate branch
points. Independence proves transitivity, so the nine labels
are all different and (1) is nonconstant. The image is
invariant under the deck group and its action there is nontrivial
because the fixed locus on $A$ is finite.

By Riemann–Hurwitz the source has genus seven. The normalization
of the image has at least nine fixed points, since the induced
map to the normalization is equivariant and the nine images
on $A$ are distinct. Its genus is at least seven by applying
the same formula to the order-three quotient. Applying the
formula to the map onto the normalization forces degree one.
If the image is smooth, this identifies $C$ with the image.
At a branch valuation $e\bmod3$ the multiplier on the source
tangent space is $\zeta^{e^{-1}}$, as is seen using a local
uniformizer. On the target tangent space it is $\zeta$ in both
directions. A smooth image requires nonzero differential at
this point, so $e=1$ in $\mathbf F_3$.

## 2. The numerical test

For $m,n\in\mathcal O$ write the degree of $mQ_0+nR_0:C\to E_1$
as
$$
                  (m,n) H\,\overline{(m,n)}^t.
$$
The Hermitian matrix and the associated binary form satisfy
$$
 H=\begin{pmatrix}3a&\lambda b\\-\lambda b&3c\end{pmatrix},
 \qquad
 q(i,j)=\frac{\deg(iQ_0+\lambda j R_0)}{3}
                =a i^2+2b i j+3c j^2,\qquad a,b,c\in\mathbf Z.
                                                               \tag{3}
$$
Writing $Z=f(C)$, one has
$$
              Z^2=2\det H,\qquad
       Z\text{ smooth}\ \Longleftrightarrow\ 3ac-b^2=2.        \tag{4}
$$

Here are details including the integrality of the entries.
Over the complex numbers identify $E_1$ with
$\mathbf C/\mathcal O$ and write $S$ for its lattice area.
In coordinates $z_1,z_2$ use
$$
             H_{ij}=\int_C f^*\bigl(i\,dz_i\wedge d\bar z_j/(2S)\bigr),
$$
with $i=\sqrt{-1}$ in the coefficient. This integrates the
normalized area form for each linear combination, proving the
degree rule. All entries lie in $\mathcal O$: on the curve one
may replace $d\bar z_j$ by $d\bar z_j-dz_j$, whose periods are
in $\lambda\mathbf Z$. The periods of $dz_i$ are in $\mathcal O$,
and $i\lambda/(2S)$ is a sign. The form is positive definite.
Otherwise the nullspace would have a nonzero $\mathcal O$-vector
by integrality, giving a constant elliptic combination. Its kernel
has elliptic connected component, contrary to the genus of the
normalization. Degree is unchanged by applying a negative Galois
element to any linear combination. By the signs in (1) this
replaces $m,n$ by $-\bar m,\bar n$ up to translation, proving
$H_{12}=-\overline{H_{12}}$.

Each of the two coordinate degrees is divisible by three.
Over any fixed target value in $E_1[\lambda]$, the nonfixed
source points occur in triples. Precisely three of the nine
fixed source points have the chosen target value. Their local
degrees are each congruent to $e$ modulo three by equivariance,
where $e$ is the common nonzero branch exponent, common by
transitivity. This proves (3).

Finally these integrals determine the numerical class of $Z$.
Indeed invariant two-forms span the cohomology in degree two of
the torus, and holomorphic and antiholomorphic two-forms restrict
to zero on a complex curve. In unitary coordinates diagonalizing
$H$ with diagonal entries $d_1,d_2$, use the two area forms
$\omega_i$ normalized as above. Their product integrates to one
on $A$. The dual class of $Z$ is $d_2\omega_1+d_1\omega_2$ by
its integrals and the vanishing of the cross terms. Hence
$Z^2=2d_1 d_2$. Adjunction on the abelian surface gives
arithmetic genus $1+\det H$, which equals the geometric genus
seven exactly for a smooth image. This gives (4).

## 3. Reducing the degree form with the signs fixed

Assume (4). The positive definite integral quadratic form $q$
has determinant two. A shortest nonzero vector is primitive.
Complete it to an oriented unimodular basis and reduce the
off-diagonal entry in absolute value to at most half the first
diagonal entry $m$. Since the second diagonal entry is at least
$m$, one has $3m^2/4\le2$ and hence $m=1$. Take the shortest
vector $(s,t_0)^t$ with $s\equiv1\bmod3$ after a possible sign
change. This is possible since $q(0,t_0)\equiv0\bmod3$.
Complete to a determinant-one matrix and add a multiple of the
first column so the second has the form $(-3u,v)^t$ with
$v\equiv1\bmod3$. In this basis the form is
$$
                     i^2+2b'ij+((b')^2+2)j^2 .
$$
Its last coefficient is zero modulo three, so $b'$ is nonzero
modulo three. Add an integral multiple of three times the first
column to the second, and if necessary negate the second
column. The resulting form is
$$
                        q_0(i,j)=i^2-2ij+3j^2 .                \tag{5}
$$
We keep the notation $(-3u,v)^t$ for the second column, now
with $v\equiv\pm1\bmod3$.

This is the substitution furnished by the automorphism
$$
    (Q_0,R_0)\longmapsto
      (s Q_0+\lambda t_0 R_0,\ \lambda u Q_0+v R_0)           \tag{6}
$$
of $A$, whose determinant is $\pm1$. It commutes with the deck
action. The same formula before trivialization preserves the
ordered division equations, except for replacing $\delta$ by
$v\delta$. Indeed $\lambda$ negates under the negative action
and kills $T_1$, and the diagonal coefficients reduce to $1,v$
modulo three. Thus we have a new smooth image of class (5) for
one of the two allowed choices of $\delta$.

## 4. The standard line has precisely this class

Use the paired plane of the chosen sign. We recall the geometric
plane arrangement in explicit form. The nine linear factors,
after diagonal coordinate changes over $\bar k$, are the lines
$v_{i+1}=\zeta^j v_{i+2}$, as in real-norm.md (2).
There are three coordinate triple points and nine further
triple points with all coordinates nonzero: in that case the
three ratios must multiply to one. These account for all
pairwise intersections. Each line contains four of the points.
Let $\pi:D\to \widehat B$ be the cyclic degree-three cover after
blowing up the twelve triple points in $B$. Denote by $H_B$
the class of a line on the blowup and set
$M_0=3H_B-\sum E_i=-K_{\widehat B}$, using the twelve exceptional
curves. The branch is a disjoint union of nine smooth curves
in $|3M_0|$. Removing the exceptional multiplicities three
does not change the cubic extension. The resulting cover is
smooth by the local equation at a point of one branch curve.
The reduced ramification curves $D_i$ are disjoint rational
curves of self-intersection $-1$, since their respective images
have self-intersection $-3$ and pull back to $3D_i$.

By (3) of generic-points.md the surface $D$ maps birationally
to $A$ via the two ordered divisions. This map $p$ is regular:
resolve its base points and use that $A$ contains no rational
curves, as in §2 of that note. It contracts exactly the nine
curves $D_i$, to the nine points of $A[\lambda]$. Here is a
verification. The canonical class of $D$ equals $\sum D_i$,
since the tautological radical section gives
$\sum D_i\sim\pi^*M_0$ and the ramification formula gives
$K_D\sim-\pi^*M_0+2\sum D_i$. Each $D_i$ is contracted by
rationality. The divisor of a pulled-back nowhere vanishing
two-form on $A$ thus contains all $D_i$ and equals their sum
by linear equivalence. No other curve is contracted and $p$
is an isomorphism off them and their images, by properness
and normality. Its fibres are connected by the Stein factorization
of a proper birational morphism to a normal variety. Hence the
nine image points are distinct, and are fixed by equivariance.

The preimage on $D$ of a general plane line is smooth, connected
and has genus seven, by its nine simple branch points. It
intersects each $D_i$ once. Its image $Z_0$ on $A$ is smooth.
Indeed the coefficient of $D_i$ in $p^* Z_0$ is one by intersecting
with $D_i$. This is at least the multiplicity of $Z_0$ at $p(D_i)$
since parameters there each pull back with order at least one.
In particular
$$
                    p^* Z_0\sim\pi^*H_B+\sum D_i .             \tag{7}
$$

The degrees of $Q_0$ and $Q_0+\lambda R_0$ on this line cover
are respectively three and six. To see this, project on $E_1$
to the projective ordered triple $[2/X(Q_0+iT_1)]_i$ or the
analogous triple at $Q_0+\lambda R_0$. This quotient has degree
three: a triple is reconstructed from the projective triple
by imposing product $-2$, with the three simultaneous scalings
acted on transitively by the deck action. The descended maps
on the line are therefore of the same degrees as the original
elliptic projections. Their coordinates are respectively
$$
        A_{i+1}-A_{i+2},\qquad
        A_i(A_{i+1}-A_{i+2}),\qquad
                    A_i=(\sigma^i q_*)a_i^3 .
$$
These are triples of cubics and sextics with no common zero
on a general line: a base point has all three $A_i$ equal or,
in the second case, at most one nonzero. Choose a general
line defined over $k$ so the signs also apply to (3). Thus
$q(1,0)=1,q(1,1)=2$, and $3c-b^2=2$ from smoothness. The
unique solution is $b=-1,c=1$, giving (5).

## 5. Recovering a line and its scalar over $k$

Apply (6) and write $Z$ for the new image. By §2 it is
numerically equivalent to $Z_0$, since the three entries in
(3) are the same. Each coefficient of $D_i$ in $p^* Z$ is
one. Indeed a local equation for $Z$ at $p(D_i)$ is a regular
parameter $x$, and the other parameter $y_0$ vanishes there.
If $p^*x$ vanished along $D_i$ to order at least two then
$p^*(dx\wedge dy_0)$ would have order at least two there,
contrary to the computed canonical divisor. The strict transform
$\widehat Z$ therefore satisfies
$$
                       \widehat Z\equiv\pi^*H_B
$$
by (7). It is invariant under the deck action. It is not a
ramification curve, and the quotient has degree three. Thus
$\widehat Z=\pi^*\Gamma$ as divisors for its image $\Gamma$
on $\widehat B$. Intersection and the projection formula give
$\Gamma\equiv H_B$. A curve on a blown-up plane with this class
is exactly the strict transform of a line missing all twelve
centres: its degree is one and its intersections with the
exceptional divisors are zero.

Finally the identification with the line and its scaling descend
over $k$. The inverse to the ordered maps of generic-points.md,
§1, applies at the generic point of $Z$ by the birational morphism
in §4. The map from $C$ into $D$ so obtained is defined over
$k$: the two ordered-division pairs transform by exactly the
same affine equations after (6), so the constant-field actions
cancel under the inverse. The map also commutes with the deck
actions. Therefore the induced quotient map
$\mathbf P^1\to \Gamma$ is over $k$ and birational since we
already proved degree one on the two covers. Its composition
with the plane blowdown gives the asserted $\ell$. The ratio
of the new radical $s_B$ pulled back to $C$ to the original
$s$ is deck invariant and defined over $k$, hence is in
$k(u)^\times$. Cubing this ratio gives (2). Use a coordinate
chart of $B$ defined and nonzero at the generic point of this
line throughout the computation. This proves the theorem.

## 6. A stronger test after removing common isogenies

There is an intrinsic variant which also treats singular images
of smooth curves by isogenies. Use morphisms $C_{\bar k}\to E_1$
modulo constants. Write $N$ for the $\mathcal O$-module spanned
by $Q_0,R_0$ in this group, and $\mathcal M$ for its saturation,
i.e. the intersection of the whole group with the rational
span of $N$. Put $n=[\mathcal M:N]$. Then $n$ is a square prime
to three, and the conclusion (2) holds as soon as
$$
                           3ac-b^2=2n .                       \tag{8}
$$
For arbitrary images one has $3ac-b^2\ge 2n$. All figures here
use the original $Q_0,R_0$ in (3).

To see this, the group modulo constants injects into the group
of integral maps on first homology over $\mathbf C$. Indeed a
map inducing zero on first homology lifts to the complex line
and is constant by compactness. Thus $\mathcal M$ is a lattice
and is free of rank two over the Euclidean ring $\mathcal O$.
Every element commutes with the deck action modulo constants
by rational linearity. By translating to zero at one fixed
point it commutes exactly. Such a representative takes all
fixed points to $E_1[\lambda]$. In particular if
$\lambda W=m Q_0+n_0 R_0$ modulo constants, the right side is
constant on all nine labels. By §1 this forces
$m,n_0\in(\lambda)$, so $W\in N$. Hence $\mathcal M/N$ has
order prime to three, since $3=-\lambda^2$.

The positive Galois group acts trivially on $\mathcal M$
modulo constants. A negative element acts by the semilinear
involution $h$ determined by $hQ_0=-Q_0,hR_0=R_0$. Use
superscripts $+,-$ for the integral eigenspaces. The two
lattices $N^+\subseteq\mathcal M^+$ have index prime to three,
and $N^+$ has basis $\lambda Q_0,R_0$. Choose a basis $U,V$
of $\mathcal M^+$ congruent to $\lambda Q_0,R_0$ modulo
$3\mathcal M^+$ respectively. This is possible since
$\mathrm{GL}_2(\mathbf Z)$ surjects onto
$\mathrm{GL}_2(\mathbf F_3)$ by elementary operations.
Then $Q'_0=U/\lambda$ belongs to $\mathcal M^-$ and
$R'_0=V$ belongs to $\mathcal M^+$. Their reductions modulo
$\lambda\mathcal M$ are those of $Q_0,R_0$. They form an
$\mathcal O$-basis. Indeed their span contains
$\mathcal O\mathcal M^+$, which contains $\lambda\mathcal M$
by using the two invariant elements
$W+hW,\ \zeta W+\bar\zeta hW$ for every $W\in\mathcal M$.
The reductions span the quotient because $[\mathcal M:N]$
is prime to three.

Take representatives of the new basis commuting exactly with
the deck action. All constant errors between such maps are
in $E_1[\lambda]$. On positive Galois elements their translation
characters equal those of $Q_0,R_0$: changing by $\lambda W$
kills the translation of $W$ and constant kernel translations
are rational. The remaining differences from (1) are cocycles
through the sign group of order two. They are coboundaries by
averaging, and adjusting each representative by a kernel
translation gives exactly (1). Consequently both maps after
inverse trivialization are ordered divisions for the same
two characters. This uses the chosen affine laws, without
requiring the image on $A$ to be fixed by every constant-field
automorphism.

The old pair is obtained from this basis up to translation by
an integral matrix $A_0$ of the form (5) in generic-points.md:
the signs give the diagonal and off-diagonal entries and
reduction modulo $\lambda$ gives the identity. Thus
$n=N_{K_{\rm CM}/\mathbf Q}(\det A_0)=(\det A_0)^2$ with
$K_{\rm CM}=\mathbf Q(\zeta)$. The determinant of the Hermitian
degree matrix is multiplied by $n$ in this change of basis.
The new pair still gives a birational map onto its image by §1.
Its arithmetic genus is at least seven, with equality exactly
when the image is smooth. Applying (4) to that basis gives the
claimed inequality and proves the sufficiency of (8).

## 7. Checks and strict inequality

[check_nine_branch.py](check_nine_branch.py) verifies the signed
reduction for all 2,760 integral forms with $1\le a\le500$,
$|b|\le500$ and $3ac-b^2=2$, with the two signs occurring 1,380
times each. The strict inequality in §6 really occurs in the
[tangent sections](tangent.md), which give
$3ac-b^2=3$, $n=1$. Their branch divisors supply an independent
test ruling out a change to any of the line sections, even when
one is allowed to change the ordered points.
