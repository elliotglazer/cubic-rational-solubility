# Paired quartics with exactly one pencil

In the paired parameter plane $B$ of [plane-degree.md](plane-degree.md),
take any nine of the twelve centres obtained by omitting one
of the two individually Galois-stable triples. Also consider
the version using all twelve.

**Theorem.** Given two further $k$-points in a dense open subset
of $B\times B$, there is an extension of $k$ of degree prime
to three on which the following exists.

* For the set of nine centres, a geometrically integral rational
  quartic through precisely those centres and the two prescribed
  points. Its paired scalar has nine geometric branches of order
  one modulo three, and **exactly one** cubic pencil in their
  four affine directions.
* For the set of twelve centres, a geometrically integral rational
  quintic through all the centres and the two prescribed points.
  Its paired scalar has nine geometric branches of order one
  modulo three.

The curve is smooth at all prescribed points, including the
centres. The extension degrees can be taken at most $620$ and
$87304$, respectively. The two versions can use different
extensions. The first characters remain independent over the
compositum with $K=k(\zeta)$. We do not assert that the auxiliary
extension itself avoids $\zeta$. In particular this does not
replace an arithmetic transfer over a fixed number field.

## 1. Specializing a count without losing the degree

The number $N_d$ of rational plane curves of degree $d$ through
$3d-1$ general points in characteristic zero satisfies
$$
                        N_4=620,\qquad N_5=87304 .
$$
These are the classical counts given with the recursion and
proof in [Fulton and Pandharipande, *Notes on Stable Maps and
Quantum Cohomology*, §0.6, (7), pp. 8–10](https://arxiv.org/pdf/alg-geom/9608011#page=8).
Both are prime to three. Only the general-position count is
used here. We explain the specialization argument for the
particular arithmetic configuration.

Choose coordinates making all the prescribed points finite.
Put $n=3d-1$. Deform the finite étale set of $n$ prescribed
points along an affine line of configurations to general
position, over $k(t)$, specializing back at $t=0$. Explicitly,
write the two coordinates as elements of the degree-$n$
étale algebra of the points. Add $t$ times two general
elements of that algebra. After splitting, all the coordinate
velocities are independent, and the $k$-points of their
affine space are Zariski dense. Thus the algebraic generic
fibre is general for the count. The count in characteristic
zero can be used after embedding the geometric fields of
definition into $\mathbf C$. Equivalently the general-position
locus of the incidence problem contains a dense open defined
over $\mathbf Q$ by the algebraic parameterization of plane
curves by triples of forms.

The $N_d$ geometric equations in the generic fibre are permuted
by Galois over $k(t)$ since the point set is preserved. One
equation, viewed projectively, is therefore over an extension
of degree prime to three and of degree at most $N_d$. Extend
the $t$-adic place to that field. Since the sum of ramification
index times residue degree is the degree of the extension,
one can keep the residue degree prime to three. This is the
degree formula for the finite normalization of the parameter
line in the function field. Scale the coefficients so that
the equation specializes nontrivially. Its specialization is
a degree-$d$ plane cycle over this residue field through all
the prescribed points. This incidence follows by substitution
on the finite étale set, after splitting if necessary.

Every geometric irreducible component of this cycle is
rational. Indeed pass to a further finite function-field
extension, only for this geometric assertion, to parameterize
the generic rational curve by $\mathbf P^1$. Resolve the
resulting rational map from the ruled surface over the
normalized base curve to the plane over that curve by point
blowups above the special fibre. This is ordinary elimination
of base points of a linear system on a nonsingular surface.
The image of the resulting proper morphism contains the
closure of the generic plane curve, and equals it by density.
The primitive equation defines that closure since it has
no vertical component. Every component above the special
place in the source is rational. Its nonconstant images
are rational by Riemann–Hurwitz on normalizations, proving
the assertion even when the cycle acquires multiplicities.

## 2. Why the limit is a single rational curve

Write $k'$ for the residue field just obtained. The action on
the arrangement lines over $Kk'$ still contains all nine
translations because $[k':k]$ is prime to three. No arrangement
line can be a component of the cycle since its degree is less
than nine. Its multiplicities at the centres are constant
on each of the four triples. Each arrangement line meets
one centre in each triple. Consequently the total strict
transform has intersection with each strict arrangement
line between zero and
$$
                       4-3=1 \quad\text{or}\quad 5-4=1 .
$$

No rational component can be disjoint from all nine strict lines.
Otherwise the pullback of the cyclic cover to its geometric
normalization is étale. It is trivial since the normalization
is $\mathbf P^1$. A component upstairs would be rational and
map nontrivially to $E^2$ under the contraction of
[the resolved plane](nine-branch.md), impossible since only
the preimages of the nine lines are contracted. Thus the common
intersection must be one. This also proves that all required
centres have multiplicity exactly one and the omitted centres
are missed.

At least one geometric component of the plane cycle has orbit
of size prime to three over $k'$, since the total degree is
prime to three. Individualizing that component by adjoining
its field of definition preserves transitivity on the nine
lines. Since it must meet at least one strict line it now meets
all nine. Each total intersection is only one, so its cycle
multiplicity is one and every other component would be disjoint
from the lines. Hence the cycle is a single geometrically
integral rational curve. It has the stated normalization and
scalar properties by plane-degree.md §4.

## 3. Smoothness at two additional general points

This condition may be imposed already in §1 by choosing the
two points in a dense open, as follows. The families of the
rational curves under discussion have dimension at most two
over the geometric field. Indeed a general parameterization
$f:\mathbf P^1\to\widehat B$ in such a family is birational
onto its image and
$$
                        \deg f^* T_{\widehat B}=3
$$
by the canonical calculation of plane-degree.md. The normal
sheaf, the cokernel of the differential from $T_{\mathbf P^1}$,
has degree one and rank one. Its quotient by torsion has at
most two independent sections.

For clarity the dimension bound is on **images**. Parameterize
the degree-$d$ maps to the plane by triples of binary forms
without common zeros, using the locally closed conditions of
birationality and the required multiplicities. One can restrict
to a smooth dense open of any irreducible family where the
parameterizations lift in families to the blowup, since the
centres on the image are simple and their inverse images on
the source are simple sections. Equivalently lift on the
generic fibre, then shrink the base using properness of the
source. In characteristic zero the differential to the
space of image equations has generic rank equal to the
dimension of the image family. Any tangent vector inducing
zero in the torsion-free normal sheaf varies the map only
tangentially along a dense open of the curve. Differentiating
the equation shows its variation vanishes there, hence is
a multiple of the same irreducible form. The tangent vector
therefore maps to zero in projective equation space, proving
the stated bound. Only finitely many families are involved
since the degrees are fixed.

The incidence pairs with one of the two additional points
singular lie in dimension at most $2+0+1=3$, since an integral
plane curve has only finitely many singularities. Their closure
does not fill $B\times B$. We can therefore require smoothness
at both additional points. By weak approximation they may
simultaneously be chosen as close as desired to two independent
lists of local parameter points over any finite set of places,
before extending the field. After extension the normalization
has individual rational points above each of them.

## 4. Comparing a pencil with an invariant degree-six map

We work over $Kk'$. Let $f,g$ be positive equivariant maps
on the cyclic cover with independent affine labels, fixed by
Galois modulo kernel translations, as in our paired family.
Suppose $g$ has degree six and its label defines a cubic
pencil. Write $u$ for the degree-three map of this pencil
after transporting the constant scalar, with its labels made
equal to those of $g$. Thus $u$ has Galois action by a
constant rotation character $\kappa$ and the same kernel
translations as $g$. See [cubic-pencils.md](cubic-pencils.md)
§§1–2. We record two facts valid over any number field containing
$\zeta$ with these nine branches and full translation action.

* If $\kappa\ne0$, then $H(g,f)$ is divisible by three. In
  fact $H(u,f)=0$ by the distinct Galois actions. The lift
  $m=(g-u)/\lambda$ exists by the étale criterion in
  [multiplier.md](multiplier.md) and its label is a quadratic
  polynomial of total degree at most two in the affine labels.
  This follows as in cubic-pencils.md §2 from the first
  differences and the proportionality of $\kappa$ to the
  character of $g$. Hence $H(m,f)$ is divisible by $\lambda$
  by the fixed-fibre pairing formula in
  [all-exponents.md](all-exponents.md) §1, since quadratics
  and linears are orthogonal. This proves the claim.
* If $\kappa=0$, then there are four pencils and
  $H(g,u)=0$. Indeed for $j=0,1,2$ take
  $m_j=(g-\zeta^j u)/\lambda$. Each exists and is fixed
  modulo kernel translations by Galois since all the
  rotations act trivially on the translations. Thus each
  has affine labels. For any such nonconstant map the
  degree is divisible by three: the numbers of fixed
  source points above the three fixed values are multiples
  of three, and all other fibre points occur in orbits of
  three. Each $m_j$ is nonconstant by the different degrees
  of $g,u$, and the sum of their degrees is
  $\deg g+\deg u=9$ by the Hermitian formula. So each has
  degree three. The equal degrees imply $H(g,u)=0$ by the
  three rotations. Each label is nonconstant by the
  degree-three fibre count. Modulo constants the three
  labels differ by all multiples of the label of $u$, by
  subtraction of their displayed formulas. Consequently
  they are in the other three directions, since otherwise
  one would be constant.

## 5. Exactly one pencil for the quartic

By plane-degree.md (4), one map in the list there, say $f$,
has degree three on the cover of the quartic, and the
other three have degree six. Their label directions are
the four distinct affine directions. Any pair in the list
is related to the original two generators by a matrix
of determinant a unit in $\mathbf Z[\zeta]$. For the last
pair this uses $-\zeta-\zeta^2=1$. Hence the degree matrix
for $f$ and any one of the other maps $g$ has determinant
$15$, and
$$
                          |H(g,f)|^2=3 .
$$
In particular $H(g,f)$ is not divisible by three.

The first map already gives a pencil. If the label of $g$
also gives a pencil, the first case of §4 is impossible by
this pairing. In the second case one of the $m_j$ of §4
has the same partition as $f$. It equals $f$ up to a unit
and a translation, by the uniqueness of ordered triples
in degree three. Thus $f,g$ are obtained from $f,u$ by a
matrix of unit determinant since $g=\lambda m_j+\zeta^j u$.
But the degree matrix of $f,u$ has determinant at most
$3\cdot 3=9$. This contradiction proves that the quartic
has exactly one pencil. The argument only used the Galois
group over $Kk'$.

## 6. A test on the quintic, and an extension of degree at most 16

For the quintic write $f,g$ for the two original ordered maps.
On the geometric cover they have degree six and
$H(f,g)=-2\lambda$ by (2) of plane-degree.md. Indeed the
four degrees from (4) there are six, and the degree formulas
for the two diagonal combinations determine both real
components of $H(f,g)$ even after an extension containing
$\zeta$. Then the following are equivalent.

* There is an affine cubic pencil.
* There are four affine cubic pencils.
* The map $f+g$ modulo constants is divisible by two in the
  geometric module of maps to $E$.

For the first implication compare the degree-six map in
the specified direction with any of the other three. Their
determinant is $24$, so their cross coefficient has squared
norm $36-24=12$, and is not divisible by three. The first
case of §4 is excluded. The second case gives four invariant
degree-three maps, one in each direction, all with the same
scalar.

In particular take $u$ of degree three matching $f$ as in
§4. The three maps $m_j=(f-\zeta^j u)/\lambda$ there and $u$
belong to $M=\langle m_0,u\rangle_{\mathcal O}$, where
$\mathcal O=\mathbf Z[\zeta]$. The determinant of their
two-generator degree form is six since $H(f,u)=0$ and
$f=\lambda m_0+u$. Likewise $g$ is in $M$ by applying the
same argument to its degree-three map and using uniqueness
in each direction. The determinant ratio $24/6=4$ makes
$\langle f,g\rangle$ of index four in $M$. In the field
$\mathcal O/2=\mathbf F_4$ this gives a nonzero projective
linear relation on $f,g$ modulo $2M$. Four directions
$f,g,f+\zeta^2 g,f-\zeta g$ are excluded because each map
has degree six, which is not divisible by four. The only
remaining direction is $f+g$. Conversely if $2h=f+g$ modulo
constants, $h$ is equivariant modulo constants, hence admits
an equivariant representative by subtracting its value at a
fixed point. It has affine label and degree $12/4=3$, hence
gives a pencil.

There is a direct construction of quintics passing this test
through two general prescribed points. This improves the degree
bound in the theorem for quintics to a power of two at most 16.
Use a paired plane for the opposite choice of the second
character. If its ordered pair is $f_0,g_0$, apply
$$
                f=f_0+\lambda g_0,\qquad g=\lambda f_0-g_0.   \tag{1}
$$
This is an isogeny of determinant two on $E^2$, of degree
four. It has the correct signed Galois laws by construction
and commutes with the scalar deck action, so on the two
paired quotient planes it induces a dominant rational map
over $k$ of degree four. This uses the birational inverse
of generic-points.md §1 and the same cancellation of the
affine Galois laws as in plane-degree.md §1. On a general
line of the source plane its matrix transforms
$$
  \begin{pmatrix}3&-\lambda\\\lambda&3\end{pmatrix}
        \longmapsto
  \begin{pmatrix}6&-2\lambda\\2\lambda&6\end{pmatrix}.
$$
Also $1+\lambda$ and $\lambda-1$ are divisible by two.
Thus the image is a quintic by plane-degree.md, with four
pencils. Here the original line and the resulting quintic
are birational by the nine distinct labels and the genus
argument of nine-branch.md §1.

After restricting the rational map to finite étale opens,
lift each of the two given points of the target successively
using a field extension of degree one, two or four. Such a
choice exists in each fibre of degree four by considering
the degrees of the closed points. For two general target
points the line through any two such lifts is general for
the construction: the bad pairs in the source product have
dimension below four, hence so does the closure of their
image. The two smoothness requirements are handled by §3.
This proves the improved bound. Neither construction here
forces a quintic failing the divisibility test.
