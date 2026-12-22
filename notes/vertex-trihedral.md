# Ordered vertices at trihedral Eckardts

Working note, 21 December 2026. This extends parts of [vertex-slice.md](vertex-slice.md), [vertex-pro3.md](vertex-pro3.md) and [vertex-special-cubics.md](vertex-special-cubics.md). Work geometrically over the complex numbers. The cases here have three or six Eckardt points. These are assertions about the modified geometric covers. They are not an arithmetic solution for their Galois groups.

## 1. The transverse model

Suppose every Eckardt lies on a trihedral line and $X$ is noncyclic. In count three or six the first assertion follows from the usual trihedral configuration. For count six one can also count incidences. The four trihedral lines are distinct triples from six points, sharing at most one point per pair. Their twelve incidences force each point to lie on two of them, since at most two lines through one point can be formed. Thus every point lies on a trihedral line. All three points in count three lie on the unique trihedral line. See [Dolgachev–Duncan, Lemma 13.2 and Table 5](https://arxiv.org/pdf/1712.01167).

At one Eckardt take the tangent section as $x^3+y^3=0$ in coordinates $x,y,t$, the Eckardt being the $t$-point. The transverse quadratic, after rescaling and translating the $t$-coordinate, is $t^2+Q(x,y)$, and $Q$ has nonzero $xy$ coefficient. Here is the argument for the last assertion. Use the reflection group on a trihedral line as in vertex-special-cubics. In coordinates $u,v$ on its two-dimensional standard summand and $z,w$ on the fixed summand the invariant equation is
$$
u^3+v^3+uv\,\ell(z,w)+h(z,w)=0.
$$
Indeed one can diagonalize the three-cycle with weights $1,-1$ modulo three and let a reflection interchange the two coordinates. Nonzero pure cubic coefficients follow from the three distinct points cut on the trihedral line. Set $s=u+v,\ t=u-v$. Multiplying the equation by four, the tangent-plane variable at $s=z=w=0$ is $r=3s-\ell$. The equation becomes
$$
r t^2 + (r^3+6 r^2\ell+9 r\ell^2+4\ell^3)/27+4h .
$$
The tangent binary cubic $4(\ell^3/27+h)$ is separable. Choose its diagonalizing coordinates $x,y$. The mixed coefficient could vanish only if $\ell$ depended on at most one of them. Then the whole surface is a single cube plus a ternary cubic, contrary to noncyclicity.

A transverse deformation of the section at the Eckardt is
$$
x^3+y^3+a t^3+3b x t^2+3c y t^2+6d xyt.
$$
The omitted degree-three monomials are precisely the coordinate orbit directions, so the analytic implicit function theorem gives this normal form. In the actual three parameters of plane displacement, $a,b,c$ are coordinates and $d=f(a,b,c)$, with $f_a(0)\ne0$ and $f_b(0)=f_c(0)=0$, by the preceding transverse quadratic. Write $a=A(d,b,c)$.

For a vertex $[u:v:1]$ the polar matrix is
$$
\begin{pmatrix}
u&d&dv+b\\
d&v&du+c\\
dv+b&du+c&bu+cv+a
\end{pmatrix}.
$$
On the dense chart $d\ne0$ rank one requires $uv=d^2$. Write $u=d\omega,\ v=d/\omega$. The remaining equations are
$$
d^2(\omega^3-1)+c\omega^2-b\omega=0,\qquad ad=bc+d^4 .
$$
Conversely these equations suffice. For example $u^3+(c/d)u^2-bu-d^3=0$ follows from the first two rows. Substitution into the last diagonal entry gives the second equation. Three distinct roots give a diagonal basis as before. The second equation defines the Aronhold hypersurface including multiplicity. Indeed as a polynomial in the four parameters it is irreducible of total degree four, the invariant has degree at most four, and the invariant is not identically zero on a transverse slice. On the actual plane family the equation is $d A(d,b,c)=bc+d^4$, an ordinary node. Its exceptional conic in the minimal resolution has square $-2$.

Away from the Eckardts the only extra singularities with smooth Fermat section are the disjoint ordinary nodes considered in vertex-special-cubics. Smooth these or resolve them simultaneously as in that note.

## 2. Hexagon and inertia

Normalize the resolved Aronhold surface in the ordering cover. Near one end of the exceptional conic use $d=b\xi$, $c=b\xi K$, where $K=A/b-b^2\xi^3$ is holomorphic in $(b,\xi)$ with $K(0,\xi)=\kappa\xi$, $\kappa=A_d(0)\ne0$. This follows either in the blowup chart or by solving $c=\xi(A-d^3)$. Putting $1/\omega=\xi Y$, the two roots in this chart near the end satisfy
$$
 b(1-\xi^3Y^3)+K Y-Y^2=0 .
$$
The third root is separated in the projective line. Thus the ordering cover there is locally three copies of this smooth double cover, obtained by specifying which label is the separated root and using the two finite roots in the chart in the other two positions. Its reduced exceptional divisor is the crossing of $Y=0$ and $Y=\kappa\xi$. The double-cover ramification is a smooth third branch through that crossing, tangent to $2Y=\kappa\xi$ and transverse to both branches. The other end is identical with $b,c$ and $\omega,1/\omega$ interchanged. Over the rest of the conic there are six separate sheets. Indeed with $b\to0$ and $\xi\ne0$ finite the three limits of $\omega$ are zero, infinity, and a finite nonzero value. In the vertex coordinates the corresponding limits consist of one point on the $y$-axis through the Eckardt, one on the $x$-axis through it, and the Eckardt itself. At one end the $x$-label and the Eckardt label can interchange, at the other the $y$-label and the Eckardt label can interchange. These two transpositions generate $S_3$.

Write $B$ for this smooth resolved ordering surface. Above each Eckardt it contains a hexagon of six rational curves indexed by assignments of the three labels to $x,y,O$, with $O$ the Eckardt. Each component has square $-4$ by intersecting the full pullback of the $-2$ conic with it. Each corner meets a third curve $\Gamma_c$ whose surviving label $c$ is that of the separated root. The cyclic permutation $\rho=(123)$ rotates by two steps, up to reversing the orientation. The ordinary tacnodes away from the hexagons number $54-3e$ for $e$ Eckardts, as each Eckardt absorbs one critical point on each of three lines.

On a component with Eckardt label $a$ the value of the corresponding vertex under the cubic has order one, and the other two have order zero, using regular frames at its generic point. Indeed the finite-root vertex has $u,v$ of order one in $d$, while $a$ in the displayed deformation equation (the scalar coefficient, as opposed to the label) has order one. The other two limit points give nonzero values. Thus the order vectors of $(\alpha,\beta)$ are, according to label $1,2,3$,
$$
 (1,0),\quad (-1,-1),\quad (0,1).
$$
These are the same vectors modulo three as those on $\Gamma_1,\Gamma_2,\Gamma_3$ respectively. Blow up all hexagon corners together with the remaining ordinary tacnodes, writing $B'$ for the result. The new exceptional curves have both orders zero modulo three. The older hexagon sides now have square $-6$ and are disjoint. The surviving-vertex curves are strict transforms throughout.

Let $U$ be $B$ with just the hexagons deleted. The five line-difference Kummer characters of vertex-slice §7 exist on $U$, since all codimension-one points there have the usual generic or cusp behaviour. Their local image around each hexagon is nonzero. To see this, take a transverse disk at a generic point of a hexagon side. Its plane cubic has three concurrent lines in the central fibre, and the total space is smooth there since the deformation parameter $a$ vanishes to order one. The special fibre is Kodaira IV. One can also check the Kummer statement directly after a cubic base change: on the diagonal model the coefficient of the Eckardt-label vertex has order one and the others are units. Multiplying that coordinate by a cube root gives good Fermat reduction. Choose two surface lines outside the tritangent triple which meet different members of the triple. Such lines exist since each line meets ten others, and a line outside this tritangent plane cannot meet two of its members (it would have to pass through the triple point). Their section points reduce to distinct smooth points on different components. In the good Fermat model they reduce to two different fixed flexes of the rotation. Their difference is a nonzero point of $E[\lambda]$. A $\lambda$-division over the unextended disk field would reduce to an inertia-fixed point, hence an element of $E[\lambda]$, an impossibility.

In a small link of the hexagon, a constant $\mathbf F_3$-character is determined by its values $d_j$ on the six component meridians and by one value on a loop once round the polygon. The meridians satisfy
$$
 -4d_j+d_{j-1}+d_{j+1}=0 \quad(\bmod\,3).
$$
Indeed the punctured regular neighborhood is obtained by the circle bundles of the six normal lines off their two attaching disks, plumbed by interchanging base and fibre at the crossings. The relation is the normal degree relation on each rational component, and the graph contributes the one remaining loop. The solutions are $d_j=(-1)^j(A+Bj)$. In particular a $\rho$-invariant character has alternating meridians $(-1)^j A$. A lift of $\rho$ to any global invariant triple torsor has order three after fixing one point over a surviving tacnode, as the cube is then a translation fixing a point. A path along two edges in the link from a general point to its translate under $\rho$, concatenated with its next two translates, makes a loop once around the hexagon. The character evaluates to zero on that loop: the initial path's lift differs from the chosen lift of $\rho$ by a translation, and repeating three times gives the identity. Consequently there is at most one dimension of restrictions of globally $\rho$-invariant characters to that link. The preceding Kummer calculation attains this dimension.

## 3. The punctured five-dimensional quotient

The parabolic curve is integral in these cases. Its only singularities are ordinary nodes at the Eckardts, by the local graph with leading binary term $x^3+y^3$, whose second derivative determinant has leading term proportional to $xy$. If a proper component has degree $m\le6$, its intersection with the remainder is at least $4m-m^2/3$ by Hodge index, and at most $e\le6$. This excludes $m\ge2$. A line would meet the remainder five times by its square $-1$ but can contain at most two Eckardts, since they must be ramification points of its tangent pencil. Thus each surviving-vertex curve is connected, and all the transposition arguments with fixed sections still apply.

Every $\rho$-invariant character of $U$ extends to a nearby generic smoothing of the Eckardts. Indeed remove small neighborhoods of the Eckardts downstairs. The exterior and its ordering cover are differentiably locally trivial with their boundary over a small smoothing disk. One can use invariant collars and ordinary transversality along the smooth discriminant branches. The part outside the balls on the central fibre retracts to the same homotopy type as $U$. In each local link the character is a multiple of the Kummer character of §2. Those characters on the exterior are the restrictions of the corresponding ones on the smoothing, by continuous variation of the line sections and the étale isogeny on a generating set of loops in the smooth locus. Use the corresponding multiple on the whole local filling of each nearby fibre. The boundary link of a hexagon is connected. Matching these characters gives a global character by Mayer–Vietoris. Additional disjoint nodes of smooth-section type can be resolved simultaneously as in vertex-special-cubics.

Restriction from a generic smoothing to the exterior is injective on first mod-three cohomology. Indeed the code of vertex-slice §7 on a smoothing is still detected at the remaining tacnodes. At most nine of the 27 lines can lose both tacnodes because $3e\le18$ individual tacnodes are lost. Every nonconstant affine word on the 27 directions of vertex-pro3 has at least 12 nonzero entries. For example the finite calculation uses the origin, the ten signed basis vectors and the sixteen sign vectors of prescribed parity in five coordinates. The following Python, with no external libraries, gives 72 nonzero linear forms of minimum affine weight 12 and 170 of minimum affine weight 18.

    from itertools import product
    from collections import Counter
    from math import prod
    directions = [(0,)*5]
    directions += [tuple(s*int(j == i) for j in range(5))
                   for i in range(5) for s in (-1,1)]
    directions += [z for z in product((-1,1),repeat=5) if prod(z) == -1]
    def weight(h):
        values = Counter(sum(x*y for x,y in zip(h,z)) % 3 for z in directions)
        return 27 - max(values.values())
    print(Counter(weight(h) for h in product(range(3),repeat=5) if any(h)))

Thus if a class is trivial on the exterior, its normalized lift has zero shifts at all the surviving fixed points, and the word must be zero. The argument also applies to any invariant class on the exterior with all those shifts zero, since its extension has the same shifts.

It follows that $H^1(U,\mathbf F_3)^\rho$ is exactly the five-dimensional space of Kummer characters. If there were any larger cohomology, nilpotence of $\rho-1$ would give a nonzero invariant $(\rho-1)a$. We rule this out separately. The formal evaluation of $(\rho-1)a$ on $\gamma-\rho\gamma$ would not by itself vanish, since $\gamma$ is a path rather than a loop.

Let $s=(23)$ be a vertex-ordering transposition. It negates all five Kummer characters, since on the first isogeny kernel it inverts the generator from the diagonal coordinates. If $(\rho-1)a=b$ were a nonzero invariant, then $(\rho-1)sa=b$ as well, using $s\rho s=\rho^{-1}$. We can replace $a$ by its $s$-average. Write $T$ for the image of these $s$-fixed preimages under $\rho-1$ in the invariant five-space. This construction is equivariant under automorphisms of $X$, which commute with permutations of the ordered vertices.

An $s$-fixed character has meridians on each hexagon, in a suitable order,
$$
 (r,r,0,-r,-r,0).
$$
Indeed $s$ reflects the polygon across the midpoints of two opposite edges. The recurrence in §2 then gives the formula. If every such $r$ is zero, the remaining graph character on each polygon is zero too since $s$ reverses the cycle. The character extends to the smoothing by zero on the local fillings. It is consequently a Kummer character and therefore zero by the sign under $s$. The meridian code on the $e$ hexagons is self-orthogonal for the standard dot product. To see this, take the integral combination of the six sides on each polygon with the displayed coefficients, using integer lifts of the $r$'s. Its class is divisible by three in the Picard group by localization and the Kummer sequence. Its square is $-12\sum r^2$ by the hexagon intersections, so $\sum r^2=0\bmod 3$. Polarizing proves the assertion. The dimension is at most one for $e=3$, at most two for $e=6$. In the latter case a totally isotropic three-space would imply determinant $(-1)^3$ modulo squares, whereas the determinant is $1$.

Each Eckardt reflection of $X$ acts on the five-space
$$
 (H_X^\perp\otimes\mathbf F_3)/\operatorname{rad}
$$
with fixed space exactly the line spanned by $d_P=L_1-L_2$, where $L_1,L_2,L_3$ are the three incident lines. Here the fixed space refers to the action on the Kummer characters, which is the action on the indicated line-difference lattice because the fixed generator of the isogeny kernel is defined by the ordered axes, independently of the labeling of the lines. The involution fixes precisely the Eckardt and the complementary plane cubic on $X$. The plane cubic is smooth: any singularity of the plane equation there would also be a singularity of the surface by reflection invariance. Its Euler characteristic is zero. The topological Lefschetz formula gives trace $-1$ on the seven-dimensional Picard lattice, so its fixed rank is three and the primitive fixed rank is two. Reduction modulo three preserves the ranks of the two eigenspaces. Quotient by the fixed radical of dimension one leaves the asserted rank one. The vector $d_P$ is fixed and nonzero by its square $-4$, and changing the pair changes at most its sign modulo the radical. Equivalently the involution acts as minus the orthogonal reflection in $d_P$.

For distinct Eckardts $P,Q$ the lines of these fixed vectors are distinct. If $PQ$ lies on $X$, use the two other incident lines at each point. There are no meetings between them, because otherwise a plane containing $PQ$ and one of the other lines through $P$ would contain a line through $Q$ not through $P$, contrary to the Eckardt tangent section. Thus the fixed vectors are orthogonal and nonisotropic. If $PQ$ is not contained, each reflection exchanges the other point with the third intersection, so $PQ$ is trihedral. The two tritangent line triples have intersection matrix a permutation matrix, as any line from one triple meets a unique member of the other. Align their labels accordingly. Then their vectors have pairing $-2$ for the positive root form. They cannot be proportional modulo the radical. Proportionality would require equality modulo the radical by the pairing $-2\equiv1$ and the norm $4\equiv1$. One must account for the radical, which pairs nontrivially with a line of degree one. The needed test therefore uses **two** degree-one lines. Choose $N,N'$ both meeting $L_1$, with $N$ meeting the second member of the second triple and $N'$ meeting the third. Both choices exist since the skew pair consisting of $L_1$ and the selected nonaligned second-triple line has five common transversal lines. Among these the only possible exception through $P$ is the aligned first-triple line for that selected member. The only possible exception through $Q$ is the aligned second-triple member for $L_1$. The counts follow immediately in a geometric blowup marking. Taking $N-N'$ now detects the difference in the radical quotient, as required.

Whenever the local coordinate $r$ is nonzero at $P$, the Eckardt reflection at $P$ fixes that coordinate rather than negating it. Indeed on the tangent section it fixes the two transverse directions and the singular vertex, hence preserves each side of the hexagon. The map $\rho-1$ is injective on the $s$-invariant subspace since its kernel there is zero. Averaging the given character with this reflection therefore gives a nonzero fixed vector in $T$, whence $d_P\in T$. Applying the other reflections gives $d_Q\in T$ whenever $PQ$ is trihedral, by their nonzero pairing. The graph of trihedral adjacencies is connected: for six points each vertex is on two trihedral lines and so has four neighbors, and for three it is complete. Thus a single nonzero $r$ forces $T$ to contain all $e$ distinct lines of fixed vectors. This is impossible in dimension one for three points, or dimension at most two for six points, since a plane over $\mathbf F_3$ has only four lines. We conclude
$$
 H^1(U,\mathbf F_3)=V,\qquad \dim V=5 .
$$

## 4. First cohomology on the compact elementary cover

Write $M=V^*$ for the elementary deck group, and take the full Kummer $M$-cover over $U$. Normalize $B'$ in its function field, obtaining $B^\sharp$. Over the strict transforms of the six sides of a hexagon its inertia is the same order-three subgroup with alternating generators by §§2–3. Elsewhere the cover is unramified, including along each new corner exceptional curve, whose meridian is the sum of two neighboring meridians. In particular this normalization is smooth, by the disjoint smooth branch loci.

We claim $H^1(B^\sharp,\mathbf F_3)=0$. Otherwise the finite 3-group $M$ has a nonzero invariant in that cohomology. Use a base point at a surviving tacnode in $U$, or a nearby point when blowing up. Removing the boundary and blowing up ordinary points as needed does not kill the character of the compact cover. With $\Pi=\pi_1(U)$ and $N=\ker(\Pi\to M)$, such a character on $N$ is invariant under $\Pi$. Quotient by its kernel to obtain a central extension
$$
 1\to\mathbf F_3\to G\to M\to1
$$
and a surjection $g:\Pi\to G$. It suffices to exclude this one invariant character; no higher steps are needed.

The space of these invariant characters is stable under $\rho$. We may choose one fixed also by $\rho$, by the same 3-group argument. This point is important since the dimension of the space need not be one. Normalize paths at a surviving fixed point. The action of $\rho$ then induces an automorphism of $G$ fixing both the centre in the displayed sequence and the quotient $M$, because $\rho$ acts trivially on $V$. Any such automorphism adds a homomorphism from $M$ into the central $\mathbf F_3$ to each element. This applies equally after changing the base point and the identification by an inner automorphism.

On a local link at an Eckardt the image in $M$ is cyclic of order three by §2. The preimage in $G$ of this cyclic subgroup is abelian. The image of any meridian has order three: its cube lifts to a meridian of the ramified cover, killed by extension of the character to $B^\sharp$. At each corner, the sum of two adjacent meridians vanishes in $G$ since this is the meridian of the exceptional curve of the blowup, unramified in $B^\sharp$ and again filled there. Thus the six images alternate between a fixed order-three element and its inverse. The graph loop also maps to zero in $G$. In detail the lift of $\rho$ on the $G$-cover fixing a point over a surviving tacnode has cube identity, and acts on deck transformations by an automorphism adding only central elements of exponent three. For the two-edge path used in §2, its transport differs from this lift over the starting point by some $g_0\in G$. The projection of $g_0$ to $M$ belongs to the local inertia line or may have an additional constant shift coming from the path to the global base point. In particular one needs exponent three in $G$ to conclude from the product of its three translates.

Here is a verification of that exponent. The cube map on the central extension gives a homomorphism $M\to\mathbf F_3$, since commutators are central of exponent three. If nonzero it yields a cyclic nine-lift of a nonzero character in $V$ after quotienting by commutators only when the commutator pairing vanishes. We do not use that implication. Instead, given a surviving fixed point $q$, express the shift of the pointed $\rho$-lift there by $g_q\in G$. Its three translates multiply to the identity. Since the automorphism of $G$ adds only a central homomorphism of exponent three, this product equals $g_q^3$. The projections of these shifts to $M$ span $M$ by the surviving code calculation in §3. Thus the cube map is zero on all of $M$. This proves the needed graph-loop assertion also.

The restriction of $g$ to every local link therefore factors through the local cyclic Kummer quotient, using alternating meridians and the zero graph value. It extends to the nearby local smoothing by composing the corresponding single Kummer character there with the indicated cyclic inclusion into $G$. Van Kampen, with paths fixed to the connected boundary links, gives a surjection from the fundamental group of a generic smoothing to $G$. Surjectivity follows already from the exterior image. The pro-three theorem of vertex-pro3 gives a contradiction, since $|G|=3^6$. This proves the claim.

The strict transforms of the three ordinary ramification curves $\Gamma_a$ of $B'$ split fully in $B^\sharp$. On their punctured versions the transposition fixing the curve acts as negation on $M$, so any local character restricts to zero; the conclusion persists on completing them. Their relative labels at the surviving ordinary tacnodes are exactly the usual code offsets. This follows by the same fixed-section calculation as in vertex-pro3 and restriction of the torsors from the smoothing. Those offsets continue to span the entire deck group.

Form $A^\sharp$ over $B^\sharp$ by adjoining the cube root of $\beta$, or by the binary twist in the arithmetic construction. The hexagon sides are already ramified to index three, so introduce no further ramification. The cyclic extension branches precisely on the disjoint strict lifts of $\Gamma_2,\Gamma_3$. The $\Gamma_1$ lifts split as before by the ratio of the coalescing vertex values. We have
$$
 H^1(A^\sharp,\mathbf F_3)=0.
$$
Indeed an invariant character for the cyclic deck action lifts with a chosen fixed point on a ramification component. Each surviving ordinary bridge is rational and joins a lift of $\Gamma_2$ with a lift of $\Gamma_3$, forcing the same fixed shift on those components. Their incidence graph is connected by the spanning of the surviving line offsets, so the torsor descends to the base $B^\sharp$. The base has zero first cohomology by the preceding argument. Taking invariants under a 3-group suffices to exclude any character.

Lastly the final cyclic cover $Z$ by a cube root of $\alpha$ ramifies exactly along the $3^6$ strict curves $R_{i,v}$ over $\Gamma_1$, again because every hexagon side has already acquired ramification index three. All the indicated smoothness statements concern the models after blowing up every corner and surviving ordinary tacnode downstairs. The supporting divisors of ordinary cyclic ramification are then disjoint. Normalizations in Kummer fields with a single smooth branch component in a local chart are smooth, also for the elementary abelian extensions used here.

## 5. The branch relations

A tacnode shift at a surviving line $L$ is denoted by $d_L\in M$, with a fixed surviving line for origin. The Kummer inertia line $I_P\subset M$ at a hexagon is spanned by $d_L-d_N$ for any two members of the Eckardt tritangent $L,N,W$. Here the $d$'s at lost lines mean the formal incidence vectors from the smoothing. To verify the assertion, normalize the identification with the dual line lattice by the Kummer pairing. Its scalar normalization relative to the code is immaterial since the generic Weyl endomorphism algebra is scalar. The three members have sum the hyperplane class, so the three difference vectors coincide up to sign and are nonzero. On lines outside that triple the evaluation by intersection with $L-N$ has the three values $1,-1,0$ according to which member they meet. The local Kummer calculation of §2 takes precisely the three distinct flex values in the same partition. Any permutation of these three values is affine, so on differences the evaluations agree up to scalar. The outside lines generate the full Picard lattice. Indeed one can use a tritangent entirely outside to write the hyperplane class, and another tritangent through a missing line to write that line. Their degree-zero differences consequently generate the primitive lattice.

We claim that the relation space
$$
 \sum_{i,v} a_{i,v} R_{i,v}=0\quad\text{in }\operatorname{Pic}(A^\sharp)/3
$$
is exactly the same seven-dimensional affine space as on the smoothing.

### The affine relations exist

One can use the simultaneous line maps of [vertex-theta.md](vertex-theta.md). Over the open of smooth plane sections form the common Fermat model on $Z$. The line maps $\phi_L$ extend to $Z$ by regularity of maps to an elliptic curve from smooth varieties. The line-difference maps $\phi_r$ have divisions $\psi_r$ by $\delta=1-\zeta_3$ because the Kummer characters were killed by the $M$-cover. Normalize each division by its value zero on one chosen ramification curve. It intertwines the cyclic deck action $\tau$ with the corresponding order-three scalar by uniqueness of the lift. Write the group origin on the Fermat model at a flex fixed by $\tau$.

For either $f=\phi_L$ or $f=\psi_r$, the triple torsor of $\delta$-divisions of $f$ on $Z$ admits the lift by the same order-three scalar. On the free open it descends to a character on $A^\sharp\setminus\bigcup R_{i,v}$. Its residue at each omitted curve is the translation weight of this scalar on the corresponding fibre, up to one common nonzero factor. This is exactly the value of $f$ in the scalar kernel, identified with $\mathbf F_3$ up to a scalar. The line maps give the sheet function $i$. The divisions give the linear characters on $v$ up to a possible affine function of $i$. For the last assertion the binary rotation $\sigma$ rotates each line map by the same affine scalar with the same linear part as $\tau$. On a difference map it acts by that scalar alone, and on its division by that scalar plus a constant kernel point, giving only a constant increment as $i$ increases. Finally the cover itself gives the constant relation. These characters and their restrictions away from the exceptional sets are compatible with smoothing, by the same continuous division argument as in §3. In particular all affine relations on the exterior can be extended across the nearby filling.

### The sheet-constant upper bound

The argument with ordinary tacnode bridges gives $\sum_i a_{i,v}=0$ as before, or $a_{i,v}=p(v)+i q(v)$. If $q=0$, linearization for the cyclic cover $A^\sharp\to B^\sharp$ as in vertex-pro3 applies since both compact surfaces have vanishing first mod-three cohomology. It gives two other coefficient functions $b,c$ with
$$
 \sum_v \big(p(v)\Gamma_{1,v}+b(v)\Gamma_{2,v}+c(v)\Gamma_{3,v}\big)=0
 \quad\text{in }\operatorname{Pic}(B^\sharp)/3.
$$
Testing against the ordinary tacnode bridges yields
$$
 p(v)+b(v+d_L)+c(v-d_L)=0
$$
at every surviving line. Each corner exceptional curve downstairs has degree-three preimages on $B^\sharp$, ramified at its two neighboring hexagon sides. Each such rational preimage meets three lifts of the remaining $\Gamma_j$, with labels precisely a coset of $I_P$. Intersecting the last divisor with these curves for all six corners therefore gives zero for every sum of $p$, $b$ or $c$ on a coset of $I_P$.

Every missing line $L$ passes through two Eckardts. Through each Eckardt $P$ at most one of its three lines contains another Eckardt, by the trihedral configuration in §1. Thus the other two lines $N,W$ there survive. Since $d_L,d_N,d_W$ form a whole coset of $I_P$, the sum of the three displayed direction equations is zero by the coset sums. The missing equation consequently holds too. We now have all 27 directions, so the signed-coordinate calculation in vertex-pro3 gives precisely affine $p$.

Applying $\sigma-1$ to a general relation gives affine $q$. Deck differences in $M$ then give affine first differences of $p$ on subtraction of the already known sheet relation. We will not need the resulting quadratic degree bound on $p$.

### Eliminating the mixed part by local smoothing

Write $q(v)=q_0+h(v)$ with $h$ linear. The two opposite hexagon corners whose third curve is $\Gamma_1$ have a special feature. On $A^\sharp$ their local inertia for the adjacent side with Eckardt label 2 is $(\pm w,-1)$ in $M\oplus\mathbf F_3$, where $w$ generates $I_P$. Here the sign changes between the two corners since their label-2 sides are opposite sides of the hexagon. The second entry is the value of the $\beta$-character, the same on both label-2 sides. The other side has negative of this inertia and $\Gamma_1$ has zero inertia. Thus a degree-three preimage of a corner exceptional curve meets precisely three $R_{i,v}$ at positions in a coset of this mixed inertia line. Intersecting with it and using all lifts gives
$$
 \sum_{r\in\mathbf F_3}\big(p(v+rw)+(i\pm r)q(v+rw)\big)=0
$$
for both signs. Subtraction yields $h(w)=0$ for each $P$.

Consider one small connected local piece of $A^\sharp$ over a resolved Eckardt. Its deck group over $B'$ is $I_P\oplus\langle\sigma\rangle$. Indeed the $M$-image on the link is $I_P$ by §2, and the ordinary $\Gamma_2,\Gamma_3$ meridians give the separate $\sigma$-direction. The Eckardt reflection at $P$ acts on the five-dimensional character space as minus the orthogonal reflection in the vector dual to $I_P$ (§§3,5). In particular it negates $h$. This automorphism acts on the ordering surface by transporting the same labeled vertices and on the binary ratio cover by transporting their frames. Its lift commutes with $\sigma$ and preserves the five-dimensional cover by functoriality of the Kummer characters. Adjust the lift by a deck transformation to preserve the local connected piece. It commutes on that piece with all local deck transformations, since it fixes $I_P$ pointwise. Its square belongs to the same odd-order local group, so by a final adjustment we may take the lift to have order two.

On the local piece it acts trivially on first cohomology even after removing the $R_{i,v}$. Here are the details. The compact exceptional set consists of the following curves.
* The hexagon sides have rational lifts, since each side is rational and after the corner blowups no branch divisor meets it.
* At a corner with third curve $\Gamma_1$ the lifts of the new exceptional line are rational, by the mixed inertia calculation.
* At the other four corners the two adjacent inertia vectors are independent in the local rank-two group. The third vector is the negative sum of the first two. The degree-nine cover of the exceptional line is branched to order three at exactly those three points and is elliptic by Riemann–Hurwitz.

The reflection preserves every component and every attaching point, since it does so downstairs and upstairs it commutes with the transitive action on the finite sets of lifts by a group of exponent three. Each elliptic component has six distinct attaching points over the two adjacent sides, all fixed, so the involution is the identity on it. The rational components contribute no first cohomology. Thus the involution acts trivially on the first cohomology of the exceptional set by its dual graph and normalization sequence, using that an order-two linear action in characteristic three is semisimple. A sufficiently small regular neighborhood retracts onto that set. The extra residues from deleting $R_{i,v}$ are likewise fixed since each of their local branches meets a fixed lift of an attaching point over $\Gamma_1$, and the normal orientation is complex. The localization sequence proves the assertion on the punctured local piece.

Any relation determines a unique character on the complement of the $R_{i,v}$, by the localization sequence, Kummer and $H^1(A^\sharp,\mathbf F_3)=0$. Average it with the chosen lift of the reflection. On the local piece its restriction is unchanged. On the global labels the lift acts on $i$ by a translation and on $v$ by the indicated linear involution followed by a translation. In particular the averaged character has $q$ constant, since $h$ is negated. By the sheet-constant result it is an affine relation. We have proved that on **each** local piece the given character agrees with the restriction of an affine one, possibly different on different pieces.

To pass to the smoothing, cut off small neighborhoods downstairs at the Eckardt planes before constructing the exterior. The exterior families and their branch complements are locally trivial by transversality. The $M$-cover on the nearby local ordering surface has the same component labels as on the link. Indeed before the ordinary tacnode blowups that local smoothing is a smooth finite normalization over the analytic surface cut out in a small ball, hence a Stein filling. The inclusion of its boundary surjects on fundamental groups: one may use a strictly plurisubharmonic Morse exhaustion with boundary a regular level and dualize the handle decomposition, whose original indices are at most two in complex dimension two. Alternatively use the lifted squared distance to the singular plane, adding a small positive strictly plurisubharmonic function in local finite-map embedding coordinates and perturbing to Morse; transversality keeps the boundary unchanged. All components meet the boundary because a compact positive-dimensional component inside would contradict finiteness over a Stein space. Blowups at smooth points do not change this statement. The extra $\sigma$ direction is already transitive on the boundary over each connected $M$-piece by its cusp meridians there. Thus the components on the nearby filling do not join different local label cosets from the exterior.

On each such filling use a smoothing of the corresponding affine character. Its restriction agrees with the original character on all collars by the preceding paragraphs. Mayer–Vietoris therefore extends the character to the nearby global branch complement. On each block the residue is still read at the smooth exterior points of that branch, with all labels transported by the actual isogeny and binary maps. The generic relation theorem of vertex-pro3 rules out any nonzero linear $h$. This completes the proposed proof of the affine relation assertion.

## 6. Retaining a prime-to-three initial incidence

The Hessian in vertex space still has finite rank-at-most-two locus. If that locus contained a curve it would meet $X$, hence an Eckardt. At an Eckardt its support is isolated, since the polar has rank two there and its two by two Schur complement has three independent linear terms. In the coordinates of §1 these are the two diagonal directions of $x^3+y^3$ and the transverse direction from the nonzero mixed coefficient of $Q$. The Hessian has an ordinary node there. The rank-three locus is smooth by the usual radical-derivative argument. Thus the Hessian is geometrically integral. The vertex maps extend on the hexagon charts. For example $u=b/Y$ is regular by the equation for $b$ in §2, as is $v=d^2/u$, and the separated root is regular in the chart with nonzero $y$ coordinate.

Let $V_1=B/\langle(23)\rangle$ be the smooth one-vertex surface, $H$ its plane class and $L$ the class of the first vertex. The incidence calculation of vertex-slice §3 is unchanged: $HL=16$ and $H^2=12$. In using a general plane section of the Hessian, isolated rank-two points are avoided, and the finitely many intersections with the new exceptional vertex lines impose no incidence with a general $x$. The Eckardt triple planes themselves must be **avoided** by the initial arithmetic curve. Merely using a positive-degree restriction on their exceptional curves would spoil the argument guaranteeing geometrically integral reductions away from finitely many places.

The quotient of a hexagon by $(23)$ is a chain $C_x,C_O,C_y$, according to the position of the first label on a side. The squares are $-3,-4,-3$: the end components have pullbacks equal to the sum of two adjacent sides, and the middle to a pair of opposite sides. Neighboring intersections in the chain are one. The vertex class $L$ has intersection numbers $1,0,1$ respectively, since each noncollapsed vertex varies projectively with degree one on the exceptional conic. It follows that
$$
 L'=5L+\sum_P (2C_{x,P}+C_{O,P}+2C_{y,P})
$$
has degree zero on each contracted curve over the Eckardts. The sum is defined over the ground field independently of the diagonalizing directions. The other contracted nodal exceptional curves have zero degree too, since their vertex is constant.

For $m$ sufficiently large take the complete system $L'+3mH$. It separates jets off the contracted curves and has sections avoiding them all. Indeed on each contracted tree it is trivial by the degrees, and restriction to the disjoint trees is onto by formal functions and Serre vanishing on the contracted model. In detail for the reduced sum $T$ of these trees the bundle $L'-T$ has strictly positive degree on each component and all successive twists by $-T$ have nonnegative degree on every component. Their restrictions have zero first cohomology by the rational tree normalization sequence, giving vanishing of the higher direct image for the restriction kernel. This also shows a nonvanishing section descends locally by trivialization near a contracted tree. The pushdown of $L'$ is locally free of rank one there by that local trivialization and normality. Hence sufficiently high twists by the ample hyperplane class on the finite model are very ample on that model. A general member is geometrically integral, smooth away from the trees and avoids them. Its incidence degree
$$
 H(L'+3mH)=80+36m
$$
is prime to three. It avoids ordinary tacnodes and meets the two ordinary cusp types transversely for general choice. This restores all the local-solubility and ordering-cover requirements of vertex-slice §§4 and 8.

On the final $A^\sharp$ one may instead choose an ample class invariant under the finite geometric deck group, defined over the ground field, by tensoring all translates of an ample class. Equivalently take pullback of an ample class through the finite normalization maps from the resolved base $B'$. A high multiple divisible by six and a marked-point condition give equally sized blocks divisible by six. The first-cohomology and affine relation results above are exactly the geometric inputs used in the relative-monodromy argument of vertex-pro3. The arithmetic Weyl-image, Selmer and local conditions are separate questions.

## 7. Scope

This argument is intended for audit. Its geometric hypotheses exclude cyclic surfaces, including the geometric Fermat case, and it does not make the smaller arithmetic Weyl subgroup act as the full Weyl group. It uses the full Weyl monodromy only on a generic smoothing. The exceptional local filling, the comparison of Kummer labels and all group actions above need to be checked independently before use in any final argument.
