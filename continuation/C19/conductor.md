# A degree-39 sieve with intrinsic ramification forms

This refines [bounded-support.md](bounded-support.md) and [local-points.md](local-points.md). It uses their large-prime approximation result but replaces the final high-degree sieve with one binary form of degree $39$. It also gives a way to avoid finite closed subsets in the reduction of a rational point at every unprescribed good prime.

**Theorem.** Given a smooth cubic surface $X/\mathbb Q$, there is an effective finite set $S$ of primes such that, if $X(\mathbb Q)\ne\varnothing$, one can meet arbitrary nonempty open subsets of $X(\mathbb Q_p)$ at any finite set $W$ of primes outside $S$ by a rational point $Y$ off the lines, with direction field a genuine quadratic field $H$ and cubic parameter represented by an algebraic integer $t$ with
$$
 \Omega_{p\notin S\cup W}
     \big(|\operatorname{disc}(H)N_{H/\mathbb Q}(t)|\big)
 \le 4(120\cdot39+6)\cdot40+6=749766.
$$
Here $\Omega$ counts rational prime factors with multiplicity. The indicated triple-contact direction gives an actual point of $S_t(H)$. At places of $W$ where only unramified quadratic data and unit cube classes are specified, the bound can include these places too. The last $+6$ is unnecessary for the support of the cubic class modulo cubes. The numerical constant is an elementary upper bound, with no optimality claim.

## 1. The quartic and the degree-nine form

Fix an integral vector space of coordinates and a volume form. Keep the notation $l_x(y)=\nabla F(x)\cdot y$. For a vector $Y$ representing a point of $X$ choose $U,V$ spanning $\ker l_Y$ modulo $Y$, and $R$ with $l_Y(R)=1$. Write
$$
 d=\det(Y,U,V,R),\qquad
 q(u,v)=l_{uU+vV}(Y)=Au^2+Buv+Cv^2,\qquad
 f(u,v)=F(uU+vV).
$$
Then the functions
$$
 h(Y)=\frac{B^2-4AC}{d^2}=\frac14\det\big(\mathrm{Hess} F(Y)\big),
 \qquad
 r(Y)=\frac{\operatorname{Res}(q,f)}{d^6}
$$
are intrinsic homogeneous sections on $X$ of degrees four and nine. The Hessian equality follows by writing it in the displayed basis. Its first row is $(0,0,0,2)$, with middle two-by-two matrix $\bigl(\begin{smallmatrix}2A&B\\B&2C\end{smallmatrix}\bigr)$.

Changing $U,V$ by a two-by-two matrix multiplies the two numerators by its determinant to powers two and six respectively. Changing representatives by adding multiples of $Y$ preserves $q$ and changes $f$ by a linear form times $q$. This preserves the resultant, as is seen by evaluating at the two roots of $q$ and then by polynomial identity. The choice of $R$ with the prescribed normalization does not affect $d$. Rescaling $Y$ by $a$ rescales $q$ by $a$ and $d$ by $a^{-1}$, giving the claimed degrees. These frames exist on open charts, so the sections are regular. They are represented by forms in four variables since the cubic exact sequence has vanishing intermediate cohomology on $\mathbb P^3$. One can find $r$ by solving for a homogeneous polynomial satisfying the identity on one dense frame chart, clearing denominators modulo $F$. Exclude denominator primes, primes at most three and any primes of failure of these identities, computably by finitely many charts. Alternatively the frame construction works integrally away from bad reduction, giving the same intrinsic sections there.

The zero divisor of $r$ consists precisely of the 27 geometric lines, each once. Indeed a common direction of $q$ and $f$ gives a line contained in $X$ and conversely. The section is generically nonzero, and its divisor has degree $9\cdot3=27$. The quartic section is nonzero generically by the tangent-plane calculation along a line in [the earlier proof](bounded-support.md). Hence $D=\{hr=0\}\subset X$ is a divisor of degree $39$, coming from an ambient form of degree $13$.

## 2. Ramification and an integral representative

For $Y$ primitive integral off $D$ the direction field is obtained by adjoining $\sqrt{h(Y)}$. In the frame above with $A\ne0$, take
$$
 t_+=f(-B+\sqrt{B^2-4AC},2A).
$$
The opposite value $t_-$ gives the conjugate direction. The root formula for the binary resultant gives
$$
 t_+t_-=(2A)^6 A^{-3}\operatorname{Res}(q,f)
        =(4A d^2)^3 r(Y).
$$
Thus the norm class is the value of the ninth-degree form modulo cubes. This norm equality alone would allow cancellation between the valuations at two split places. The following local inequality prevents that issue.

At $p\notin S$ choose a local integral frame with $d$ a unit by smooth reduction of primitive $Y$. Let $p^a$ be the content of the local $q$, and choose a change of basis in $\operatorname{GL}_2(\mathbb Z_p)$ making the leading coefficient of $p^{-a}q$ a unit. This is possible since the reduced quadratic is a nonzero polynomial over a field of more than two elements. Its two directions have integral primitive coordinates $(\theta,1)$ over the quadratic algebra. At each place $w\mid p$ of $H$, let $n_w$ be the valuation of $f(\theta,1)$ for the corresponding root, normalized on $H_w$. It is nonnegative. It agrees with $v_w(t_+)$ modulo three, since changing the representative of the direction rescales $F$ by a cube. By the local resultant formula,
$$
 v_p(r(Y))=3a+\sum_{w\mid p} f_w n_w,
 \qquad f_w=[\kappa(w):\mathbb F_p].
$$
In particular both ramification of the quadratic field and nonzero valuations modulo cubes of the cubic parameter are confined to primes dividing $h(Y)r(Y)$ away from $S$, and their total count with the indicated weights is at most $\Omega_{p\notin S}(|h(Y)r(Y)|)$. For rational numbers integral outside $S$, this notation uses the valuations away from $S$.

To control an actual integral norm, prescribe for every $w$ outside $S$ the least nonnegative residue $m_w$ of $v_w(t_+)$ modulo three. The fractional ideal $I$ with valuations $(m_w-v_w(t_+))/3$ there, and zero at places over $S$, is supported at finitely many primes. Choose a prime ideal $\mathfrak q$ outside all specified places and $S$, in the inverse ideal class of $I$, by Chebotarev in the Hilbert class field. If $I$ is principal the correction can be omitted. A generator of $I\mathfrak q$ cubed times $t_+$ now has the prescribed valuations plus three at $\mathfrak q$. It costs at most six rational prime factors of the norm since $H$ is quadratic. Clear any remaining denominators over $S$ using rational cubes supported there. All local cube classes are unchanged. This explains the additive constant in the theorem.

## 3. Avoiding a finite bad locus at every other prime

At $Q\in X$ the tangent parametrization is
$$
 T_Q(e)=F(e)Q-l_e(Q)e,\qquad l_Q(e)=0.
$$
Changing $e$ by a multiple of $Q$ leaves this vector unchanged. Let $B$ be the closed locus where $(hr)(T_Q(e))$ vanishes identically in the two direction coordinates of $e$. This is a finite algebraic condition on frame charts. We include primes where the frame description degenerates in the computable exclusions.

**Finiteness.** At a point on no line, the tangent plane cubic is irreducible and the tangent parametrization is dense in it. At a point on exactly one line the tangent plane section consists of that line and an irreducible conic, both passing through the point. The tangent parametrization is dense in the conic. A repeated line in a plane section is impossible by the nonconstant tangent-plane map along that line. Hence in these two cases membership in $B$ forces a degree at least two component of $D$ to span the tangent plane. There are finitely many such components and each plane section has finitely many singular points. Points on two or more lines are finite anyway. This gives a uniform bound for $|B(\bar{\mathbb F}_p)|$ at good reductions, for instance $\binom{27}{2}+3\lfloor39/2\rfloor=408$. The same argument works geometrically over characteristic zero.

**Avoidance lemma.** If $X(\mathbb Q)\ne\varnothing$, there is a rational $Q$ in arbitrary assigned $p$-adic neighborhoods for finitely many sufficiently large good primes, and outside $B$ on reduction at every remaining sufficiently large good prime. The bound on the excluded primes depends only on $X$. The argument also works with an arbitrary specified finite closed locus in place of $B$, after enlarging the exclusions for it.

Start with the integral vector map $W_0$ of Section 2 of [local-points.md](local-points.md), smooth-surjective on $\mathbb F_p$-points at the indicated primes, constructed from any unknown primitive representative of a rational point. Divide the four polynomials by their common polynomial factor over $\mathbb Q$, taking its primitive integral part by Gauss's lemma. The resulting integral vector $W_0'$ has base locus of codimension at least two in characteristic zero. At every originally nonvanishing residue value the removed factor is a local unit, so smooth-surjectivity is preserved there. Take a new independent secant
$$
 W_1(\mathbf u,\mathbf v)=s(W_0'(\mathbf u),W_0'(\mathbf v)).
$$
It again has smooth rational residue preimages of every residue point at the indicated primes, by the finite-field involution count in the preceding note. The image there is all points already before the new secant. Thus it also lifts arbitrary target neighborhoods.

The closed set in affine parameter space where the vector $W_1$ is zero or represents a point of $B$ has codimension at least two in characteristic zero. Indeed the set of pairs in $X\times X$ on which the secant is undefined or has a fixed value $z$ has dimension at most two. The undefined pairs lie on the diagonal or on a common line. For a defined pair and $x\ne z$, the second member is generically $i_z(x)$ and is uniquely determined by residual intersection on the line $xz$ whenever that line is not contained in $X$. For $x=z$ it is enough to bound the choices by the whole surface. On the product of the two smooth opens for $W_0'$ the inverse image thus has codimension at least two, since $B$ is finite. Any divisor disjoint from that product must be a divisor from one parameter factor times the whole other factor. At its generic point the first vector is still defined by the gcd removal, and for a fixed first point $x$, the map $i_x$ on the second factor is birational. Thus such a divisor cannot be bad either.

Use homogeneous equations for the cone over $B$ together with its origin to describe the bad parameter set, clearing denominators. They can be arranged to work at every nonexcluded prime by the frame description and elimination over a localization. For this particular $B$ a direct choice is to substitute $e=U\nabla F(Q)$ with $U$ an alternating matrix of six variables and take all coefficients in those variables of $(hr)(T_Q(e))$. At nonzero smooth $Q$ the vectors $e$ cover the tangent hyperplane. The coefficients are homogeneous in $Q$ of positive degree and vanish at the origin. Thus no effective spreading assertion is needed for these equations.

Choose an integral parameter vector $\mathbf a$ outside the characteristic-zero bad locus. It can simultaneously be chosen to meet the specified neighborhoods by local smooth lifts and CRT, avoiding the bad locus in characteristic zero by Zariski density of the progression. Only finitely many other primes see $\mathbf a$ as bad, by taking a nonzero integer coefficient value. At each of these primes choose a residue vector with good value, possible by the smooth coverage and the bound on $B$. Take a second integral vector $\mathbf b$ in these classes and in the same specified neighborhoods in parameter space as $\mathbf a$. We may require the entire affine line
$$
 \mathbf a+n(\mathbf b-\mathbf a)
$$
to miss the bad locus geometrically in characteristic zero. The union of lines through $\mathbf a$ meeting a fixed codimension-two closed subset has closure of codimension at least one by the dimension bound. The CRT progression for $\mathbf b$ is Zariski dense. The finitely many defining polynomials restricted to this line now generate the unit ideal in $\mathbb Q[n]$. Clearing a Bézout identity leaves only finitely many possible bad reduction primes for the entire line. At any such unprescribed prime at least one of $n=0,1$ works by construction. CRT gives a single integer $n$ working at all of them. This proves the avoidance lemma.

## 4. Local tangent contacts and the final binary sieve

For each sufficiently large good prime $p$ and each $Y\in X(\mathbb Q_p)$, there is a $Q\in X(\mathbb Q_p)$ with $Y$ in the image of the nonvanishing tangent parametrization at $Q$. We give the details to include reductions on lines. Work first with $\bar Y\in X(\mathbb F_p)$. Project from $\bar Y$. On directions $v$ in a plane complementary to $\bar Y$, residual intersection is the binary quadratic in $(a,b)$
$$
 a^2 l_{\bar Y}(v)+ab\,l_v(\bar Y)+b^2 F(v).
$$
Its discriminant is a plane quartic in $v$. A double residual root not at $\bar Y$ gives the required contact $Q$. Over the complement of the directions of lines through $\bar Y$, the quadratic defines the smooth blowup of $X$ at $\bar Y$ as a finite double cover. This follows immediately from the proper transform on the incidence of points and lines through $\bar Y$. The discriminant curve is smooth there since the total space is smooth and the characteristic is odd.

At each direction of a contained line the three coefficients vanish. Their linear parts in two local coordinates form a pencil of binary quadratics without a base point. Indeed these are the restrictions of the two normal partial derivatives of $F$ along that line. This follows by varying $v$ in the two normal directions in
$F(a\bar Y+bv)/b$, and smoothness gives the no-base-point assertion. The discriminant on that pencil has two distinct roots. A pencil tangent to the conic of squares would consist of quadratics divisible by the same linear form, which would give a base point. Thus the plane quartic has an ordinary node in each of these directions and no other singularities.

When at most two lines pass through $\bar Y$, this quartic is geometrically integral, since any nontrivial degree partition of four forces at least three intersections with multiplicities by Bézout, whereas ordinary nodes are transverse. If three lines pass through $\bar Y$ it is an Eckardt point. In coordinates there $F=x_0^2 L+x_0 Q_2+C_3$ with $Q_2$ divisible by $L$. Complete the square to obtain $F=x_0'^2 L+C_3'$. The quartic is a line and a smooth plane cubic $C_3'=0$, smooth by testing the derivatives of $F$ at $x_0'=0$. Use that cubic component.

In both cases a smooth rational point on the indicated geometrically integral component exists away from the finitely many forbidden directions for sufficiently large $p$, uniformly by the affine Lang–Weil bound for degrees three and four. Exclude the nodes, the tangent directions $l_{\bar Y}(v)=0$ to avoid a double residual root at $\bar Y$, and the contacts $Q$ on any of the 27 lines. A line not through $\bar Y$ has at most two such contacts, since its tangent-plane map to the pencil of planes containing that line has degree two. A line through $\bar Y$ can contribute only its own excluded direction. All bounds are absolute, so these exclusions are available with the previous large-prime cutoff. Hensel lift the smooth discriminant point for the actual $Y$, then use its double residual root to obtain $Q$ off the lines. The chord with $Y$ is simply tangent at $Q$, and $T_Q$ recovers $Y$. All nonvanishing and approximation requirements persist in sufficiently small open neighborhoods of the tangent pair.

For specified local neighborhoods choose such local tangent pencils and contacts. Include an auxiliary place requiring $G\ne0$ and a nonsquare unit direction discriminant as in Section 3 of [bounded-support.md](bounded-support.md). This ensures a genuine quadratic field. At the unramified data places one may require the stronger open condition $hr$ a unit as well, since $G$ a unit on a normalized point ensures $D,N$ units in the earlier frame, equivalently $h,r$ units where the frame determinant is a unit.

Use the avoidance lemma to choose a rational $Q$ close to all the local contacts and avoiding $B$ modulo every remaining prime outside $S$. Take primitive integral coordinates for $Q$ and a basis $e_1,e_2$ of the lattice $\ker(l_Q:\mathbb Z^4\to\mathbb Z)/\mathbb ZQ$, lifting it to the kernel. This quotient is free because $Q$ is primitive. At every good prime these vectors reduce to a basis of the direction space by smoothness of the primitive reduction. Thus
$$
 g(u,v)=(hr)\big(T_Q(u e_1+v e_2)\big)
$$
is a binary form of degree $39$ nonzero modulo every remaining prime. Here one can multiply by a fixed integer supported on $S$ to clear denominators. Approximate the local directions by CRT on $u,v$ modulo sufficiently high powers. Local directions are projective, so integral primitive representatives suffice. In the unramified prescription case the tangent output is primitive at the chosen place by the nonzero formula on reduction, and $hr$ stays a unit.

Apply Section 4 of [the earlier sieve](bounded-support.md) to this polynomial on the resulting progression, with $b=39$ and the specified places omitted. Dividing the resulting output vector by its gcd to obtain primitive $Y$ only decreases valuations of $hr$ away from $S$. The count in Section 2, including the one ideal-class correction, now proves the theorem.

## Limits

The count is independent of the auxiliary local specifications, of the height of the unknown starting point, and of the equation once the computable exclusions are made. The latter set includes the bad reduction places and an oversized effective uniform threshold. The bound is a count of prime factors and gives no upper bound on their norms. The method supplies a constrained necessary and sufficient family for rational solubility. Searching its individual members, even with finite Tate–Shafarevich groups available, gives no negative stopping rule on its own.
